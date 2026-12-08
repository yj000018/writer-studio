"""La Bible assemblée — vue générée depuis le canon (spec/PLATEFORME-v1.md, étape 2).

Usage :
  python3 tools/canon_bible.py CHEMIN/VERS/canon [-o bible.md]

Assemble en une page Markdown : la vision (L0), l'arc (L1), puis les personnages, les lieux,
les visages de la Vie et les motifs, quel que soit leur niveau. Ne contient que les nœuds
`validated` ou `frozen`. Les sections « Proposition » de ces nœuds, les nœuds `proposed` et les
nœuds `stale` (périmés, à revalider) vont dans une annexe marquée NON CANON.
Les unités, scènes et textes (L3 et plus, hors Bible) n'y figurent pas.

C'est une vue : elle se régénère, on ne l'édite pas. Son empreinte SHA-256 porte sur les
octets des nœuds canon inclus (triés par chemin), comme le canon pack.
Code de sortie 1 si le canon est introuvable ou si un nœud est illisible (une Bible tirée
d'un canon incomplet serait trompeuse). Lecture seule hors `-o` ; aucun réseau.
"""
import hashlib
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import MDLINK, CanonPathError, iter_nodes, level_rank, parse_node, require_canon_dir, section_refs, split_proposals  # noqa: E402

CANON_STATUSES = {"validated", "frozen"}
CHAPTERS = [
    ("Vision", lambda fm: fm.get("ws_level") == "L0" and fm.get("ws_type") not in BIBLE_TYPES),
    ("Arc", lambda fm: fm.get("ws_level") == "L1" and fm.get("ws_type") not in BIBLE_TYPES),
    ("Personnages", lambda fm: fm.get("ws_type") in {"character", "gaze"}),
    ("Lieux", lambda fm: fm.get("ws_type") == "place"),
    ("Visages de la Vie", lambda fm: fm.get("ws_type") == "teacher"),
    ("Motifs", lambda fm: fm.get("ws_type") in {"motif", "visual_anchor"}),
]
BIBLE_TYPES = {"character", "gaze", "place", "teacher", "motif", "visual_anchor"}
TITLE_LINE = re.compile(r"^#\s+.*\n+")
HEADING = re.compile(r"^(#{1,4})\s", re.MULTILINE)


def rebase_links(text, node_dir, out_dir):
    """Réécrit les liens Markdown relatifs d'un nœud pour qu'ils restent valides depuis la Bible."""
    def fix(m):
        target = m.group(1)
        if target.startswith(("http://", "https://", "#", "mailto:", "/")):
            return m.group(0)
        path, _, anchor = target.partition("#")
        new = os.path.relpath((node_dir / path).resolve(), out_dir.resolve()).replace(os.sep, "/")
        return "](" + new + ("#" + anchor if anchor else "") + ")"
    return MDLINK.sub(fix, text)


def chapter_of(fm):
    return next((name for name, test in CHAPTERS if test(fm)), None)


def tidy(body):
    """Retire le titre H1 du nœud (déjà repris en en-tête) et abaisse les autres titres de 3 crans."""
    body = TITLE_LINE.sub("", body.lstrip(), count=1)
    return HEADING.sub(lambda m: "#" * min(len(m.group(1)) + 3, 6) + " ", body).strip()


def build(canon_dir, out_dir=None):
    """Assemble la Bible. `out_dir` : dossier où elle sera écrite (liens relatifs réécrits pour lui)."""
    canon_dir = require_canon_dir(canon_dir)
    out_dir = pathlib.Path(out_dir) if out_dir is not None else pathlib.Path.cwd()
    canon, annex, errors = [], [], []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err:
            errors.append(f"{path}: {err}")
            continue
        chapter = chapter_of(fm)
        if chapter is None:
            continue
        entry = (level_rank(fm.get("ws_level", "")), fm.get("ws_id", path.stem), path, fm, body, chapter)
        if fm.get("ws_status") in CANON_STATUSES:
            canon.append(entry)
        else:
            annex.append(entry)
    if errors:
        raise ValueError("nœud(s) illisible(s) :\n  " + "\n  ".join(errors))

    order = {name: i for i, (name, _) in enumerate(CHAPTERS)}
    key = lambda e: (order[e[5]], e[0], e[1])  # noqa: E731
    canon.sort(key=key)
    annex.sort(key=key)

    digest = hashlib.sha256()
    for entry in sorted(canon, key=lambda e: str(e[2])):
        digest.update(str(entry[2].relative_to(canon_dir)).encode("utf-8") + b"\0" + entry[2].read_bytes())
    bible_hash = digest.hexdigest()

    out = [
        "# Bible",
        "",
        "> Vue générée par `tools/canon_bible.py` depuis le canon — ne pas éditer : modifier les nœuds, puis régénérer.",
        "",
        f"- Nœuds canon inclus : {len(canon)}",
        f"- Empreinte : `{bible_hash}`",
        "",
    ]
    counts = {name: sum(1 for e in canon if e[5] == name) for name, _ in CHAPTERS}
    out += ["| Chapitre | Nœuds |", "|---|---|"] + [f"| {n} | {c} |" for n, c in counts.items()] + [""]

    embedded = []
    current = None
    for _, ws_id, path, fm, body, chapter in canon:
        if chapter != current:
            out += [f"## {chapter}", ""]
            current = chapter
        kept, props = split_proposals(rebase_links(body, path.parent, out_dir))
        embedded += [(ws_id, fm.get("title", path.stem), p) for p in props]
        out += [f"### {fm.get('title', path.stem)}", "", f"<sub>`{ws_id}` · {fm.get('ws_level', '?')} · {fm.get('ws_status')}</sub>", "", tidy(kept), ""]

    refs = [(e[1], e[3].get("title", e[2].stem), section_refs(e[4])) for e in canon if e[5] not in {"Vision", "Arc"}]
    refs = [r for r in refs if r[2]]
    if refs:
        out += ["## Index des apparitions", "", "| Élément | Unités |", "|---|---|"]
        out += [f"| {title} (`{ws_id}`) | {', '.join(f'`{r}`' for r in rs)} |" for ws_id, title, rs in refs] + [""]

    if embedded or annex:
        out += ["## Annexe — NON CANON", "", "Rien de ce qui suit n'engage l'œuvre : propositions non validées et nœuds à revalider.", ""]
        for ws_id, title, prop in embedded:
            out += [f"### {title} — proposition dans un nœud validé", "", f"<sub>`{ws_id}`</sub>", "", prop, ""]
        for _, ws_id, path, fm, body, chapter in annex:
            label = "périmé, à revalider" if fm.get("ws_status") == "stale" else f"nœud {fm.get('ws_status')}"
            out += [f"### {fm.get('title', path.stem)} — {label}", "", f"<sub>`{ws_id}` · {chapter}</sub>", "", tidy(rebase_links(body, path.parent, out_dir)), ""]
    return "\n".join(out).rstrip() + "\n", bible_hash


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        target = pathlib.Path(argv[argv.index("-o") + 1]) if "-o" in argv else None
        text, bible_hash = build(argv[1], target.parent if target else None)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if "-o" in argv:
        pathlib.Path(argv[argv.index("-o") + 1]).write_text(text, encoding="utf-8")
        print(f"Bible écrite ; empreinte {bible_hash}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
