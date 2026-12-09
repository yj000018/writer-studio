"""Fidélité au storyboard — chaque texte renvoie à son bloc, et un oubli possible est signalé (DOC ;
ARCHITECTURE-v1 §3, ajout ⭐ validé DY-33).

Usage :
  python3 tools/canon_fidelite.py CHEMIN/VERS/canon [--seuil 0.6] [-o rapport.md]

Pour chaque texte des marches 5 et 6 (même sélection que le rapport de liaison), on suit
`ws_derives_from` jusqu'au bloc de storyboard dont il dérive. Pour chaque section porteuse du bloc
(Flux, Situation, Contexte, Visage, Métaphore ; Image est montrée sans être signalée, car
c'est le brief d'illustration), on relève ses mots pleins et on cherche s'ils
reviennent dans le texte (même racine de 5 lettres, sans accents ni casse). Une section dont la
part retrouvée passe sous le seuil (défaut 60 %) est signalée comme **oubli possible**, avec les
mots manquants. C'est une aide de lecture, pas un verdict : une image peut être rendue sans ses
mots. Ce qui est entre parenthèses est une note d'auteur et n'est pas compté (DY-44).
Contrôle C16 (dans canon_check) : un texte des marches 5 ou 6 doit dériver d'un bloc de
storyboard (avertissement sinon).
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import BACKTICK_REF, CanonPathError, body_sections, iter_nodes, parse_node  # noqa: E402
from canon_liaison import _fold, is_text, words  # noqa: E402

SECTIONS = ["Flux", "Situation", "Contexte", "Image", "Visage", "Métaphore"]
NOT_FLAGGED = {"Image"}  # brief d'illustration (L0-09, L7) : montré, jamais signalé
AUTHOR_NOTE = re.compile(r"\([^()]*\)")  # notes d'auteur entre parenthèses, non comptées (DY-44)
INBOX_LABEL = re.compile(r"(?im)^\s*Précision\s*:|⭐")  # étiquettes de la boîte d'arrivée (M-07), non comptées
NODE_ID = re.compile(r"\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b")
STORY = {"storyboard_block"}


def _list(value):
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def _root(word):
    return _fold(word)[:5]


def sources(nodes, ws_id):
    """Blocs de storyboard dont dérive un texte, en remontant `ws_derives_from` à travers les textes
    intermédiaires (marche 6 → marche 5 → storyboard), sans boucler."""
    found, seen, todo = [], {ws_id}, list(_list(nodes[ws_id].get("ws_derives_from")))
    while todo:
        p = todo.pop(0)
        if p in seen or p not in nodes:
            continue
        seen.add(p)
        if nodes[p].get("ws_type") in STORY:
            found.append(p)
        elif is_text(nodes[p]):
            todo += _list(nodes[p].get("ws_derives_from"))
    return found


def check_fidelite(nodes_rel):
    """C16. nodes_rel = {ws_id: (rel, fm)}."""
    nodes = {i: fm for i, (_, fm) in nodes_rel.items()}
    warnings = []
    for i, (rel, fm) in sorted(nodes_rel.items()):
        if is_text(fm) and not sources(nodes, i):
            warnings.append(f"C16 {rel}: texte sans bloc de storyboard source (ws_derives_from)")
    return warnings


def analyse(canon_dir, threshold=0.6):
    nodes, bodies, errors = {}, {}, []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in nodes:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        nodes[fm["ws_id"]], bodies[fm["ws_id"]] = fm, body
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))
    results = []
    for t in sorted(i for i, fm in nodes.items() if is_text(fm)):
        text_roots = {_root(w) for _, w in words(bodies[t])}
        for s in sources(nodes, t):
            secs = body_sections(bodies[s])
            rows = []
            for label in SECTIONS:
                raw = secs.get(label.lower(), "") or secs.get(label, "")
                raw = INBOX_LABEL.sub(" ", AUTHOR_NOTE.sub(" ", NODE_ID.sub(" ", BACKTICK_REF.sub(" ", raw))))
                key = sorted({w for _, w in words(raw) if len(w) >= 5})
                if not key:
                    continue
                found = [w for w in key if _root(w) in text_roots]
                share = len(found) / len(key)
                rows.append({"section": label, "share": round(share, 2), "missing": [w for w in key if w not in found],
                             "flag": share < threshold and label not in NOT_FLAGGED, "info": label in NOT_FLAGGED})
            results.append({"text": t, "source": s, "rows": rows})
        if not sources(nodes, t):
            results.append({"text": t, "source": None, "rows": []})
    return results


def report(canon_dir, threshold=0.6):
    res = analyse(canon_dir, threshold)
    out = ["# Fidélité au storyboard", "", "> Généré par `tools/canon_fidelite.py` — aide de lecture, l'auteur tranche.", ""]
    if not res:
        return "\n".join(out + ["Aucun texte des marches 5 ou 6 pour l'instant.", ""]), res
    for r in res:
        if not r["source"]:
            out += [f"## `{r['text']}`", "", "- Aucun bloc de storyboard source (C16).", ""]
            continue
        out += [f"## `{r['text']}` ← `{r['source']}`", ""]
        for row in r["rows"]:
            mark = "OUBLI POSSIBLE — " if row["flag"] else ""
            miss = f" ; manquent : {', '.join(row['missing'][:8])}" if row["missing"] else ""
            note = " (brief d'illustration, non signalé)" if row.get("info") else ""
            out.append(f"- {mark}{row['section']}{note} : {int(row['share'] * 100)} % des mots retrouvés{miss}")
        out.append("")
    return "\n".join(out), res


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    threshold = float(argv[argv.index("--seuil") + 1]) if "--seuil" in argv else 0.6
    try:
        text, _ = report(argv[1], threshold)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if "-o" in argv:
        pathlib.Path(argv[argv.index("-o") + 1]).write_text(text, encoding="utf-8")
        print("Rapport écrit.")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
