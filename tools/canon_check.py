"""Vérificateur du canon d'une œuvre — moitié mécanique du Gardien du canon.

Usage : python3 tools/canon_check.py CHEMIN/VERS/canon [--strict]

Contrôles (règles issues de SPEC-v3, CONTRATS-v3 et du test T01) :
  C1  frontmatter présent et lisible
  C2  champs du vault : title, type, element, status, updated
  C3  champs du studio : ws_id, ws_type, ws_level, ws_origin, ws_status, ws_version
  C4  valeurs autorisées (ws_level, ws_origin, ws_status)
  C5  ws_id unique ; ws_derives_from, depends_on et ws_informed_by pointent vers des ws_id existants
  C6  cohérence status (vault) / ws_status (studio) : validated -> active, proposed -> draft
  C7  nœud validated d'origine Y : section « Source » avec citation « … » et horodatage HH:MM (T01, A3)
  C8  une section « Proposition » dans un nœud validated doit être marquée « non validée » (T01, A6)
  C9  liens [[wikilink]] et liens Markdown relatifs résolus
  C10 gabarits de la plateforme (spec/PLATEFORME-v1.md) : sections attendues par type
      (character, place, teacher, motif) — erreur si le nœud est validé, avertissement sinon ;
      renvois `ws_id` des sections Apparitions / Occurrences (avertissement s'ils sont inconnus
      ou ne visent pas une unité `unit` / `beat`) ;
      signature des visages (teacher) : la Question pose une question et ne dit pas « je »
      (avertissement, l'auteur tranche — décision du 2026-12-08)

Sortie : une ligne par constat, puis un résumé. Code de sortie 1 s'il y a au moins une erreur
(ou un avertissement avec --strict). Lecture seule : ne modifie aucun fichier, aucun réseau.
"""
import pathlib
import re
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import MDLINK, WIKILINK, CanonPathError, body_sections, iter_nodes, missing_sections, parse_node, require_canon_dir, section_refs  # noqa: E402

VAULT_FIELDS = ["title", "type", "element", "status", "updated"]
WS_FIELDS = ["ws_id", "ws_type", "ws_level", "ws_origin", "ws_status", "ws_version"]
LEVELS = {"L0", "L1", "L2", "L3", "L4", "L5", "L6", "L7"}
ORIGINS = {"Y", "IA"}
WS_STATUSES = {"proposed", "validated", "frozen", "stale"}
EXPECTED_VAULT_STATUS = {"validated": "active", "frozen": "active", "proposed": "draft"}
QUOTE = re.compile(r"«[^»]{2,}»")
TIME = re.compile(r"\b\d{1,2}:\d{2}\b")
UNIT_TYPES = {"unit", "beat"}  # cibles admises des sections Apparitions / Occurrences
FIRST_PERSON = re.compile(r"(?<![\w'’])(?:je\b|j['’])", re.IGNORECASE)


def check(canon_dir):
    canon_dir = require_canon_dir(canon_dir)
    errors, warnings = [], []
    nodes = {}
    refs_to_check = []
    stems = {p.stem for p in canon_dir.rglob("*.md")}

    for path in iter_nodes(canon_dir):
        rel = path.relative_to(canon_dir)
        fm, body, err = parse_node(path)
        if err:
            errors.append(f"C1 {rel}: {err}")
            continue
        for field in VAULT_FIELDS:
            if not fm.get(field):
                errors.append(f"C2 {rel}: champ du vault manquant : {field}")
        for field in WS_FIELDS:
            if not fm.get(field):
                errors.append(f"C3 {rel}: champ du studio manquant : {field}")
        level, origin, ws_status = fm.get("ws_level"), fm.get("ws_origin"), fm.get("ws_status")
        if level and level not in LEVELS:
            errors.append(f"C4 {rel}: ws_level inconnu : {level}")
        if origin and origin not in ORIGINS:
            errors.append(f"C4 {rel}: ws_origin inconnu : {origin}")
        if ws_status and ws_status not in WS_STATUSES:
            errors.append(f"C4 {rel}: ws_status inconnu : {ws_status}")
        ws_id = fm.get("ws_id")
        if ws_id:
            if ws_id in nodes:
                errors.append(f"C5 {rel}: ws_id en double : {ws_id} (déjà dans {nodes[ws_id][0]})")
            else:
                nodes[ws_id] = (rel, fm)
        expected = EXPECTED_VAULT_STATUS.get(ws_status)
        if expected and fm.get("status") != expected:
            errors.append(f"C6 {rel}: ws_status={ws_status} exige status={expected} (trouvé : {fm.get('status')})")

        if ws_status == "validated" and origin == "Y":
            source = next((block for block in body.split("\n\n") if block.lstrip().startswith("**Source")), None)
            if source is None:
                errors.append(f"C7 {rel}: nœud validé sans section **Source** citant l'auteur")
            else:
                if not QUOTE.search(source):
                    errors.append(f"C7 {rel}: la source ne cite pas les mots de l'auteur entre « »")
                if not TIME.search(source):
                    errors.append(f"C7 {rel}: la source n'a pas d'horodatage HH:MM")
        if ws_status == "validated":
            for block in body.split("\n\n"):
                head = block.lstrip()
                if head.startswith("**Proposition") and "non validée" not in head.split("\n", 1)[0]:
                    errors.append(f"C8 {rel}: section « Proposition » dans un nœud validé sans la mention « non validée »")

        ws_type = fm.get("ws_type")
        for label in missing_sections(ws_type, body):
            line = f"C10 {rel}: section du gabarit {ws_type} absente ou vide : {label}"
            (errors if ws_status == "validated" else warnings).append(line)
        refs_to_check += [(rel, ref) for ref in section_refs(body)]
        if ws_type == "teacher":
            question = body_sections(body).get("question", "")
            if question and "?" not in question:
                warnings.append(f"C10 {rel}: signature des visages : la Question ne pose pas de question")
            if question and FIRST_PERSON.search(question):
                warnings.append(f"C10 {rel}: signature des visages : le visage dit « je » dans sa Question")

        for target in WIKILINK.findall(body):
            if target.strip() not in stems:
                warnings.append(f"C9 {rel}: wikilink non résolu : [[{target}]]")
        for target in MDLINK.findall(body):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            if not (path.parent / urllib.parse.unquote(target.split("#")[0])).resolve().exists():
                errors.append(f"C9 {rel}: lien relatif cassé : {target}")

    for ws_id, (rel, fm) in nodes.items():
        for field in ("ws_derives_from", "depends_on", "ws_informed_by"):
            refs = fm.get(field) or []
            for parent in [refs] if isinstance(refs, str) else refs:
                if parent not in nodes:
                    errors.append(f"C5 {rel}: {field} pointe vers un ws_id inconnu : {parent}")
    for rel, ref in refs_to_check:
        if ref not in nodes:
            warnings.append(f"C10 {rel}: renvoi vers un ws_id inconnu : {ref}")
        elif nodes[ref][1].get("ws_type") not in UNIT_TYPES:
            warnings.append(f"C10 {rel}: le renvoi {ref} ne vise pas une unité (ws_type {nodes[ref][1].get('ws_type')})")
    return errors, warnings, len(nodes)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    strict = "--strict" in argv
    try:
        errors, warnings, count = check(argv[1])
    except CanonPathError as exc:
        print(f"ERREUR  C0 {exc}")
        print("FAIL: chemin du canon invalide")
        return 1
    for line in errors:
        print("ERREUR  " + line)
    for line in warnings:
        print("AVERT.  " + line)
    verdict = "FAIL" if errors or (strict and warnings) else "PASS"
    print(f"{verdict}: {count} nœuds, {len(errors)} erreur(s), {len(warnings)} avertissement(s)")
    return 1 if verdict == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
