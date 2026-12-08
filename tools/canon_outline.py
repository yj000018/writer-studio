"""La colonne et la Matrix — vues de l'ossature (spec/PLATEFORME-v1.md, étape 3 ; benchmark DY-27).

Usage :
  python3 tools/canon_outline.py CHEMIN/VERS/canon [-o ossature.md]

Pour chaque livre (`volume`, rangé par `ws_order` puis identifiant) :
- **la colonne** : une ligne par unité, dans l'ordre (rang, étape attendue par l'arc déclaré,
  titre, étape, leçon, visage, lieu, moment, statut) ; les rangs vides de l'arc apparaissent ;
- **la Matrix** : unités × visages, lieux, motifs et messages du credo, pour voir d'un coup
  d'œil qui apparaît où et quel message n'est porté nulle part.
Une vue générée : on ne l'édite pas. Code de sortie 1 si le canon est introuvable ou si un
nœud est illisible. Lecture seule hors `-o` ; aucun réseau.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_arcs import ARCS, expected_step  # noqa: E402
from canon_lib import CanonPathError, body_sections, credo_numbers, iter_nodes, parse_node, unit_links  # noqa: E402


def _int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def cell(text, limit=60):
    text = " ".join(str(text).split()).replace("|", "/")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def build(canon_dir):
    nodes, errors = {}, []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err:
            errors.append(f"{path}: {err}")
        elif fm.get("ws_id"):
            if fm["ws_id"] in nodes:
                errors.append(f"{path}: ws_id en double : {fm['ws_id']}")
            nodes[fm["ws_id"]] = (fm, body)
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))

    title = lambda i: nodes[i][0].get("title", i) if i in nodes else i  # noqa: E731
    volumes = sorted((i for i, (fm, _) in nodes.items() if fm.get("ws_type") == "volume"),
                     key=lambda i: (_int(nodes[i][0].get("ws_order")) or 999, i))
    out = ["# Ossature", "", "> Vue générée par `tools/canon_outline.py` — ne pas éditer.", ""]
    if not volumes:
        out += ["Aucun livre (`volume`) dans ce canon pour l'instant.", ""]
    for vol in volumes:
        vfm, _ = nodes[vol]
        arc = vfm.get("ws_arc")
        units = sorted(((_int(fm.get("ws_order")), i) for i, (fm, _) in nodes.items()
                        if fm.get("ws_type") == "unit" and fm.get("ws_volume") == vol),
                       key=lambda t: (t[0] is None, t[0] or 0, t[1]))
        size = len(ARCS[arc]["steps"]) if arc in ARCS else 0
        out += [f"## {title(vol)}", "", f"`{vol}` · arc : {arc or 'aucun (libre)'} · {len(units)} unité(s)" + (f" sur {size}" if size else ""), ""]

        out += ["### La colonne", "", "| Rang | Étape de l'arc | Unité | Étape | Leçon | Visage | Lieu | Moment | Statut |", "|---:|---|---|---|---|---|---|---|---|"]
        by_rank = {}
        for order, uid in units:
            by_rank.setdefault(order, []).append(uid)
        ranks = sorted(set(range(1, size + 1)) | {o for o, _ in units if o is not None}) + ([None] if None in by_rank else [])
        for r in ranks:
            exp = expected_step(arc, r) if arc in ARCS and r is not None else ""
            if r not in by_rank:
                out.append(f"| {r} | {cell(exp or '')} | *(à écrire)* |  |  |  |  |  |  |")
                continue
            for uid in by_rank[r]:
                fm, body = nodes[uid]
                sec, links = body_sections(body), unit_links(body)
                out.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
                    r if r is not None else "?", cell(exp or ""), cell(f"{title(uid)} (`{uid}`)"),
                    cell(sec.get("étape", "")), cell(sec.get("leçon", "")),
                    cell(", ".join(title(x) for x in links["Visage"]) or sec.get("visage", "")),
                    cell(", ".join(title(x) for x in links["Lieu"]) or sec.get("lieu", "")),
                    cell(sec.get("moment", "")), fm.get("ws_status", "?")))
        out.append("")

        cols = []
        for _, uid in units:
            for label in ("Visage", "Lieu", "Motifs"):
                for x in unit_links(nodes[uid][1])[label]:
                    if (label, x) not in cols:
                        cols.append((label, x))
        credo_total = _int(vfm.get("ws_credo_messages")) or 0
        credo = sorted(set().union(*(credo_numbers(nodes[u][1]) for _, u in units)) | set(range(1, credo_total + 1)))
        if units and (cols or credo):
            head = [f"{lab[0]} · {cell(title(x), 24)}" for lab, x in cols] + [f"Credo {n}" for n in credo]
            out += ["### La Matrix", "", "| Rang | " + " | ".join(head) + " |", "|---:|" + "---|" * len(head)]
            for order, uid in units:
                links, carried = unit_links(nodes[uid][1]), credo_numbers(nodes[uid][1])
                row = ["●" if x in links[lab] else "" for lab, x in cols] + ["●" if n in carried else "" for n in credo]
                out.append(f"| {order if order is not None else '?'} | " + " | ".join(row) + " |")
            orphan = [str(n) for n in credo if not any(n in credo_numbers(nodes[u][1]) for _, u in units)]
            out += ["", f"Messages du credo portés par aucune unité : {', '.join(orphan)}." if orphan else "Chaque message du credo est porté par au moins une unité.", ""]
    return "\n".join(out).rstrip() + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        text = build(argv[1])
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if "-o" in argv:
        pathlib.Path(argv[argv.index("-o") + 1]).write_text(text, encoding="utf-8")
        print("Ossature écrite.")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
