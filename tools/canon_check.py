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
  C10 gabarits de la plateforme (spec/PLATEFORME-v1.md) : sections attendues par type ; sections
      ouvertes (« non décidé ») en avertissement ; bloc de trame (marche 3) rattaché à une unité ;
      à la marche 4 (storyboard détaillé), sections Image et Visage en plus
  C13 variantes (ARCHITECTURE-v1, ajout ⭐ « variantes à chaque marche ») : les nœuds qui partagent
      `ws_variant_group` sont des alternatives ; au plus une validée (erreur), sinon « à choisir »
      (avertissement). Les variantes non choisies restent gardées, en proposition.
  C14 critiques (spec/CRITIQUES-v1.md) : réglages (`settings`, portée, effets fx_ 0..100, un seul
      validé par portée) et évaluations (`evaluation`, cible, notes sc_ 1..5) bien formés
  C15 carnet partagé (tools/canon_carnet.py) : entrées `carnet` avec rôle et genre connus, cible
      existante, jamais validées
  C16 fidélité (tools/canon_fidelite.py) : un texte des marches 5 ou 6 dérive d'un bloc de storyboard
      (character, place, teacher, motif) — erreur si le nœud est validé, avertissement sinon ;
      renvois `ws_id` des sections Apparitions / Occurrences (avertissement s'ils sont inconnus
      ou ne visent pas une unité `unit` / `beat`) ;
      signature des visages (teacher) : la Question pose une question et ne dit pas « je »
      (avertissement, l'auteur tranche — décision du 2026-12-08)
  C11 ossature (étape 3) : chaque unité (`unit`) a un livre `ws_volume` existant et un rang `ws_order`
      unique dans ce livre ; si le livre déclare un arc (`ws_arc`, voir tools/canon_arcs.py), le
      nombre d'unités, les rangs et l'étape de chaque unité suivent cet arc ; si le livre déclare
      `ws_credo_messages: N` et que son ossature est complète, chaque message 1..N est porté par une
      unité au moins ; renvois Visage / Lieu / Motifs vers des nœuds du bon type. Sans arc déclaré,
      aucun nombre d'unités n'est imposé (ADR-0001).
  C12 mapping L4 (spec/MAPPING-v1.md) : nœuds `binding` valides (erreurs) ; couverture, priorités,
      non-répétition, ascension, cohérence d'élément, équilibre (avertissements, DY-30)

Sortie : une ligne par constat, puis un résumé. Code de sortie 1 s'il y a au moins une erreur
(ou un avertissement avec --strict). Lecture seule : ne modifie aucun fichier, aucun réseau.
"""
import pathlib
import re
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_arcs import ARCS, expected_step, step_matches  # noqa: E402
import canon_mapping_rules  # noqa: E402
import canon_critiques  # noqa: E402
from canon_lib import open_sections, UNIT_LINKS, MDLINK, WIKILINK, CanonPathError, body_sections, credo_numbers, unit_links, iter_nodes, missing_sections, parse_node, require_canon_dir, section_refs  # noqa: E402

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
    blocks_to_check = []
    variants = {}
    bodies = {}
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
        for label in missing_sections(ws_type, body, fm.get("ws_marche")):
            line = f"C10 {rel}: section du gabarit {ws_type} absente ou vide : {label}"
            (errors if ws_status == "validated" else warnings).append(line)
        for label in open_sections(ws_type, body, fm.get("ws_marche")):
            warnings.append(f"C10 {rel}: section ouverte (non décidée) : {label}")
        if ws_type == "storyboard_block":
            blocks_to_check.append((rel, fm.get("ws_unit")))
        if fm.get("ws_variant_group"):
            variants.setdefault(str(fm["ws_variant_group"]), []).append((rel, ws_status))
        refs_to_check += [(rel, ref) for ref in section_refs(body)]
        if fm.get("ws_id"):
            bodies[fm["ws_id"]] = body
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
    for group, members in sorted(variants.items()):
        chosen = [r for r, st in members if st in ("validated", "frozen")]
        if len(chosen) > 1:
            errors.append(f"C13 variantes {group} : plusieurs variantes validées ({', '.join(str(r) for r in chosen)}) ; une seule peut l'être")
        elif not chosen and len(members) > 1:
            warnings.append(f"C13 variantes {group} : {len(members)} variantes en concurrence, aucune choisie ({', '.join(str(r) for r, _ in members)})")
    for rel, unit in blocks_to_check:
        if not unit or unit not in nodes or nodes[unit][1].get("ws_type") != "unit":
            errors.append(f"C10 {rel}: bloc de trame sans unité valide (ws_unit) : {unit}")
    for rel, ref in refs_to_check:
        if ref not in nodes:
            warnings.append(f"C10 {rel}: renvoi vers un ws_id inconnu : {ref}")
        elif nodes[ref][1].get("ws_type") not in UNIT_TYPES:
            warnings.append(f"C10 {rel}: le renvoi {ref} ne vise pas une unité (ws_type {nodes[ref][1].get('ws_type')})")
    check_ossature(nodes, bodies, errors, warnings)
    bindings, rules, map_errors = canon_mapping_rules.load(nodes)
    errors += map_errors
    warnings += canon_mapping_rules.warnings_for(nodes, bindings, rules)
    crit_errors, crit_warnings = canon_critiques.check(nodes)
    errors += crit_errors
    warnings += crit_warnings
    from canon_fidelite import check_fidelite  # noqa: E402
    warnings += check_fidelite(nodes)
    from canon_carnet import check_carnet  # import tardif : canon_carnet importe ce module
    carnet_errors, carnet_warnings = check_carnet(nodes)
    errors += carnet_errors
    warnings += carnet_warnings
    return errors, warnings, len(nodes)


def _order(fm):
    try:
        return int(str(fm.get("ws_order", "")).strip())
    except ValueError:
        return None


def check_ossature(nodes, bodies, errors, warnings):
    """C11 — livres, unités, arcs déclarés, couverture du credo, renvois des unités."""
    units_by_volume = {}
    for ws_id, (rel, fm) in nodes.items():
        if fm.get("ws_type") != "unit":
            continue
        vol = fm.get("ws_volume")
        if not vol:
            errors.append(f"C11 {rel}: unité sans livre (ws_volume)")
            continue
        if vol not in nodes or nodes[vol][1].get("ws_type") != "volume":
            errors.append(f"C11 {rel}: ws_volume ne vise pas un livre existant : {vol}")
            continue
        order = _order(fm)
        if order is None:
            errors.append(f"C11 {rel}: rang ws_order absent ou non entier")
            continue
        units_by_volume.setdefault(vol, []).append((order, ws_id, rel))
        if fm.get("ws_tension") not in (None, ""):
            t = _order({"ws_order": fm.get("ws_tension")})
            if t is None or not 1 <= t <= 5:
                warnings.append(f"C11 {rel}: ws_tension doit être un entier de 1 à 5 : {fm.get('ws_tension')}")
        for label, links in unit_links(bodies.get(ws_id, "")).items():
            for ref in links:
                if ref not in nodes:
                    warnings.append(f"C11 {rel}: {label} renvoie à un ws_id inconnu : {ref}")
                elif nodes[ref][1].get("ws_type") not in UNIT_LINKS[label]:
                    warnings.append(f"C11 {rel}: {label} renvoie à {ref}, qui n'est pas du type attendu ({nodes[ref][1].get('ws_type')})")

    for vol in sorted(i for i, (_, f) in nodes.items() if f.get("ws_type") == "volume"):
        units = units_by_volume.get(vol, [])
        vrel, vfm = nodes[vol]
        seen = {}
        for order, ws_id, rel in units:
            if order in seen:
                errors.append(f"C11 {rel}: rang {order} déjà pris dans {vol} par {seen[order]}")
            seen.setdefault(order, ws_id)
        arc = vfm.get("ws_arc")
        if not arc:
            continue
        if arc not in ARCS:
            errors.append(f"C11 {vrel}: arc inconnu : {arc} (connus : {', '.join(sorted(ARCS))})")
            continue
        size = len(ARCS[arc]["steps"])
        for order, ws_id, rel in sorted(units):
            if expected_step(arc, order) is None:
                errors.append(f"C11 {rel}: rang {order} hors de l'arc {arc} (1 à {size})")
            elif not step_matches(arc, order, body_sections(bodies.get(ws_id, "")).get("étape", "")):
                warnings.append(f"C11 {rel}: l'étape ne correspond pas à l'arc {arc} (attendu au rang {order} : « {expected_step(arc, order)} »)")
        filled = {o for o, _, _ in units if expected_step(arc, o) is not None}
        if len(filled) < size:
            warnings.append(f"C11 {vrel}: ossature incomplète : {len(filled)} unité(s) sur {size} pour l'arc {arc}")
        else:
            try:
                total = int(str(vfm.get("ws_credo_messages", "")).strip())
            except ValueError:
                total = 0
            if total:
                carried = set().union(*(credo_numbers(bodies.get(w, "")) for _, w, _ in units))
                missing = [str(n) for n in range(1, total + 1) if n not in carried]
                if missing:
                    warnings.append(f"C11 {vrel}: message(s) du credo porté(s) par aucune unité : {', '.join(missing)}")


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
