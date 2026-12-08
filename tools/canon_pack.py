"""Assembleur de canon pack — le contexte obligatoire de toute génération (SPEC-v3 §3).

Usage :
  python3 tools/canon_pack.py CHEMIN/VERS/canon [--max-level L2] [--include-proposed] [-o pack.md]

Produit un document Markdown qui contient, par niveau croissant, le corps de chaque nœud
validé (ou figé) jusqu'au niveau demandé. Les nœuds proposés ne sont jamais présentés comme
canon : avec --include-proposed, ils figurent dans une annexe marquée NON CANON.
L'empreinte SHA-256 du pack (sur les octets des nœuds inclus, triés par chemin) sert de
canon_pack_hash dans un Run (CONTRATS-v3 §2.2). Lecture seule, aucun réseau.
"""
import hashlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import LEVEL_ORDER, CanonPathError, iter_nodes, level_rank, parse_node, require_canon_dir, split_proposals  # noqa: E402

CANON_STATUSES = {"validated", "frozen"}


def build(canon_dir, max_level="L7", include_proposed=False):
    canon_dir = require_canon_dir(canon_dir)
    limit = level_rank(max_level)
    canon, proposed = [], []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or level_rank(fm.get("ws_level", "")) > limit:
            continue
        entry = (level_rank(fm.get("ws_level", "")), fm.get("ws_id", path.stem), path, fm, body)
        if fm.get("ws_status") in CANON_STATUSES:
            canon.append(entry)
        elif fm.get("ws_status") == "proposed":
            proposed.append(entry)
    canon.sort(key=lambda e: (e[0], e[1]))
    proposed.sort(key=lambda e: (e[0], e[1]))

    digest = hashlib.sha256()
    for _, _, path, _, _ in sorted(canon, key=lambda e: str(e[2])):
        digest.update(str(path.relative_to(canon_dir)).encode("utf-8") + b"\0" + path.read_bytes())
    pack_hash = digest.hexdigest()

    out = [
        "# Canon pack",
        "",
        f"- Source : `{canon_dir}`",
        f"- Niveau maximal : {max_level}",
        f"- Nœuds canon inclus : {len(canon)}",
        f"- canon_pack_hash : `{pack_hash}`",
        "",
        "Règle : les sections L0 à L7 ci-dessous sont canon. Ne rien contredire, ne rien ajouter qui",
        "n'y soit pas, signaler toute lacune au lieu de la combler. L'annexe NON CANON, si elle existe,",
        "n'engage rien : ce sont des propositions que l'auteur n'a pas validées.",
        "",
    ]
    current = None
    embedded = []
    for rank, ws_id, path, fm, body in canon:
        level = fm.get("ws_level", "?")
        if level != current:
            out += [f"## {level}", ""]
            current = level
        kept, props = split_proposals(body)
        embedded += [(ws_id, fm.get("title", path.stem), p) for p in props]
        out += [f"### {ws_id} — {fm.get('title', path.stem)}", "", kept, ""]
    if embedded or (include_proposed and proposed):
        out += ["## Annexe — NON CANON (propositions non validées par l'auteur)", ""]
        for ws_id, title, prop in embedded:
            out += [f"### {ws_id} — {title} (proposition incluse dans un nœud validé)", "", prop, ""]
        if include_proposed:
            for rank, ws_id, path, fm, body in proposed:
                out += [f"### {ws_id} — {fm.get('title', path.stem)} (nœud proposé)", "", body.strip(), ""]
    return "\n".join(out).rstrip() + "\n", pack_hash


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    max_level = argv[argv.index("--max-level") + 1] if "--max-level" in argv else "L7"
    if max_level not in LEVEL_ORDER:
        print(f"Niveau inconnu : {max_level}")
        return 2
    try:
        text, pack_hash = build(argv[1], max_level, "--include-proposed" in argv)
    except CanonPathError as exc:
        print(f"ERREUR {exc}")
        return 1
    if "-o" in argv:
        pathlib.Path(argv[argv.index("-o") + 1]).write_text(text, encoding="utf-8")
        print(f"canon_pack_hash {pack_hash}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
