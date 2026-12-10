"""Chapitre à lire — assemble le texte validé d'une unité, dans l'ordre (M-11, DY-65).

Usage :
  python3 tools/canon_chapitre.py CHEMIN/VERS/canon ID-UNITÉ [-o chapitre.md] [--briefs]

Lecture seule sur le canon. Pour l'unité donnée (`ws_type: unit`), on prend :
- l'exergue validée (`ws_type: exergue`, `ws_unit` = l'unité), en tête, en italique ;
- pour chaque rang de bloc (`ws_order`), le texte validé de la marche la plus haute (6, sinon 5),
  la marche 5 étant signalée comme version courte ;
- avec --briefs, en annexe, les briefs de production validés (`ws_type: media_brief`).
Seul ce qui est validé entre ; une proposition ou une variante non choisie reste dehors, de même
qu'un paragraphe « Proposition » inclus dans un nœud validé. Un nœud illisible fait échouer l'assemblage.
Les notes d'en-tête (« > ») et les sections de provenance (Source, Validation…) ne sont pas lues.
"""
import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import CanonPathError, iter_nodes, parse_node, split_proposals  # noqa: E402

VALID = ("validated", "frozen")
PROVENANCE = re.compile(r"^\*\*(Source|Validation|Révision|Revalidation)\b")
# Dans un texte ou une exergue, ces sections sont des notes de travail, pas du texte à lire.
TEXT_NOTES = re.compile(r"^\*\*(Voix|Clôture|À reprendre)\b")


def _marche(fm):
    try:
        return int(str(fm.get("ws_marche", "")).strip())
    except ValueError:
        return 0


def _order(fm):
    try:
        return int(str(fm.get("ws_order", "")).strip())
    except ValueError:
        return 0


def _prose(body, notes=True):
    """Paragraphes à lire : sans titre, note d'en-tête ni provenance ; sans notes de travail si notes."""
    out = []
    body, _ = split_proposals(body)  # une « Proposition » incluse dans un nœud validé reste dehors
    for block in re.split(r"\n\s*\n", body):
        b = block.strip()
        if not b or b.startswith(("#", ">")) or PROVENANCE.match(b) or (notes and TEXT_NOTES.match(b)):
            continue
        out.append(b)
    return out


def _title(body, fm):
    m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    return (m.group(1) if m else str(fm.get("title", ""))).strip()


def collect(canon_dir, unit_id):
    nodes, unreadable = {}, []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err:
            unreadable.append(f"{path.name} : {err}")
        elif fm.get("ws_id"):
            nodes[fm["ws_id"]] = (fm, body)
    if unreadable:  # un bloc illisible pourrait être la version validée : on refuse plutôt que d'assembler à moitié
        raise ValueError("nœud(s) illisible(s) : " + " ; ".join(unreadable))
    if unit_id not in nodes or nodes[unit_id][0].get("ws_type") != "unit":
        raise ValueError(f"unité introuvable : {unit_id}")
    mine = [(fm, body) for fm, body in nodes.values() if fm.get("ws_unit") == unit_id and fm.get("ws_status") in VALID]
    exergues = [b for fm, b in mine if fm.get("ws_type") == "exergue"]
    blocks = {}
    for fm, body in mine:
        if fm.get("ws_type") == "text_block" and _marche(fm) in (5, 6):
            best = blocks.get(_order(fm))
            if best is None or _marche(fm) > _marche(best[0]):
                blocks[_order(fm)] = (fm, body)
    briefs = sorted(((fm, b) for fm, b in mine if fm.get("ws_type") == "media_brief"), key=lambda x: _order(x[0]))
    return nodes[unit_id], exergues, [blocks[k] for k in sorted(blocks)], briefs


def build(canon_dir, unit_id, briefs=False):
    (ufm, ubody), exergues, blocks, brief_nodes = collect(canon_dir, unit_id)
    lines = [f"# {_title(ubody, ufm)}", ""]
    for body in exergues[:1]:
        for p in _prose(body):
            lines += [p if p.startswith("*") else f"*{p}*", ""]
    for i, (fm, body) in enumerate(blocks):
        if i:
            lines += ["* * *", ""]
        if _marche(fm) == 5:
            lines += [f"> Bloc {_order(fm)} : texte court (marche 5), la version littéraire n'est pas encore validée.", ""]
        for p in _prose(body):
            lines += [p, ""]
    if briefs and brief_nodes:
        lines += ["---", "", "## Annexe — briefs de production", ""]
        for fm, body in brief_nodes:
            lines += [f"### {_title(body, fm)}", ""] + [p + "\n" for p in _prose(body, notes=False)]
    return "\n".join(lines).rstrip() + "\n", len(blocks)


def main(argv):
    ap = argparse.ArgumentParser(description="Assemble le texte validé d'un chapitre.")
    ap.add_argument("canon")
    ap.add_argument("unit")
    ap.add_argument("-o", "--out")
    ap.add_argument("--briefs", action="store_true")
    a = ap.parse_args(argv[1:])
    try:
        text, n = build(a.canon, a.unit, a.briefs)
    except (CanonPathError, ValueError) as e:
        print(f"ERREUR : {e}")
        return 1
    if a.out:
        pathlib.Path(a.out).write_text(text, encoding="utf-8")
        print(f"Chapitre écrit : {n} bloc(s).")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
