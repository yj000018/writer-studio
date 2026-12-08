"""Le module de mapping (L4) — grille, fils d'ascension, alertes et suggestions (spec/MAPPING-v1.md).

Usage :
  python3 tools/canon_mapping.py CHEMIN/VERS/canon [-o mapping.md]

- **La grille** : pour chaque livre, messages du credo × chapitres ; chaque case donne
  l'intensité et l'initiale du rôle (i introduit, a approfondit, c culmine, e écho).
- **Les fils** : pour chaque message, la suite de ses métaphores et intensités, livre après livre.
- **Les alertes** : les avertissements C12 (couverture, priorités, répétition, ascension,
  cohérence d'élément, équilibre) et les erreurs de structure.
- **Les suggestions** : pour chaque trou de couverture ou chapitre vide, des métaphores encore
  jamais utilisées pour ce message, de l'élément du livre ou universelles, les moins employées
  d'abord. Ce sont des propositions : l'auteur choisit, rien n'est écrit dans le canon.
Code de sortie 1 si le canon est introuvable ou si un nœud est illisible. Aucun réseau.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import canon_mapping_rules as R  # noqa: E402
from canon_lib import CanonPathError, iter_nodes, parse_node  # noqa: E402

ROLE_MARK = {"introduit": "i", "approfondit": "a", "culmine": "c", "echo": "e"}


def build(canon_dir):
    nodes, errors = {}, []
    root = pathlib.Path(canon_dir)
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if err:
            errors.append(f"{path}: {err}")
        elif fm.get("ws_id"):
            nodes[fm["ws_id"]] = (path.relative_to(root), fm)
    if errors:
        raise ValueError("nœud(s) illisible(s) :\n  " + "\n  ".join(errors))
    bindings, rules, errs = R.load(nodes)
    warns = R.warnings_for(nodes, bindings, rules)
    total = R._int(rules.get("ws_messages")) or max([b["message"] for b in bindings] or [0])
    title = lambda i: nodes[i][1].get("title", i) if i in nodes else i  # noqa: E731

    out = ["# Mapping du credo", "", "> Vue générée par `tools/canon_mapping.py` — ne pas éditer. Les suggestions sont des propositions.", ""]
    if not bindings and not rules:
        out += ["Aucune cellule de mapping (`binding`) ni règle (`mapping_rules`) dans ce canon pour l'instant.", ""]
        return "\n".join(out) + "\n"

    volumes = sorted({b["volume"] for b in bindings}, key=lambda v: (R._int(nodes[v][1].get("ws_order")) or 999, v))
    out += ["## La grille", ""]
    for vol in volumes:
        units = sorted((fm for _, (r, fm) in nodes.items() if fm.get("ws_type") == "unit" and fm.get("ws_volume") == vol),
                       key=lambda fm: R._int(fm.get("ws_order")) or 999)
        head = [str(R._int(fm.get("ws_order")) or "?") for fm in units]
        out += [f"### {title(vol)}", "", "| Message | " + " | ".join(head) + " |", "|---|" + "---|" * len(head)]
        for m in range(1, total + 1):
            row = []
            for fm in units:
                cells = [b for b in bindings if b["unit"] == fm["ws_id"] and b["message"] == m]
                row.append(" ".join(f"{b['intensity']}{ROLE_MARK[b['role']]}" for b in cells))
            out.append(f"| {m} | " + " | ".join(row) + " |")
        out.append("")

    out += ["## Les fils d'ascension", ""]
    for m in range(1, total + 1):
        thread = sorted((b for b in bindings if b["message"] == m),
                        key=lambda b: (volumes.index(b["volume"]) if b["volume"] in volumes else 99, b["order"] or 0))
        steps = " → ".join(f"{title(b['metaphor'])} ({b['intensity']}{ROLE_MARK[b['role']]}, ch. {b['order']})" for b in thread)
        metas = {b["metaphor"] for b in thread}
        out.append(f"- **Message {m}** : {steps or '*aucune cellule*'}" + (f" — {len(metas)} métaphore(s) pour {len(thread)} cellule(s)" if thread else ""))
    out.append("")

    out += ["## Les alertes", ""]
    out += [f"- ERREUR — {e}" for e in errs] + [f"- {w}" for w in warns] or ["- Aucune."]
    out.append("")

    motifs = [i for i, (r, fm) in sorted(nodes.items()) if fm.get("ws_type") in ("motif", "visual_anchor")]
    uses = {}
    for b in bindings:
        uses[b["metaphor"]] = uses.get(b["metaphor"], 0) + 1

    def candidates(message, element):
        used = {b["metaphor"] for b in bindings if b["message"] == message}
        pool = [i for i in motifs if i not in used and nodes[i][1].get("element") in ({element} | R.UNIVERSAL)]
        return sorted(pool, key=lambda i: (uses.get(i, 0), i))[:3]

    min_per = R._int(rules.get("ws_min_per_message")) or 1
    sugg = []
    count = {m: sum(1 for b in bindings if b["message"] == m) for m in range(1, total + 1)}
    for m in range(1, total + 1):
        if count[m] < min_per:
            for vol in volumes:
                el = nodes[vol][1].get("element")
                c = candidates(m, el)
                if c:
                    sugg.append(f"- Message {m} (porté {count[m]} fois) dans {title(vol)} : " + ", ".join(f"{title(i)} (`{i}`)" for i in c))
    per_unit = {b["unit"] for b in bindings}
    for vol in volumes:
        el = nodes[vol][1].get("element")
        for i, (r, fm) in sorted(nodes.items()):
            if fm.get("ws_type") == "unit" and fm.get("ws_volume") == vol and i not in per_unit:
                low = min(range(1, total + 1), key=lambda m: (count.get(m, 0), m)) if total else None
                c = candidates(low, el) if low else []
                sugg.append(f"- Chapitre {title(i)} (vide) : message {low} (le moins porté)" + (", avec " + ", ".join(f"{title(x)} (`{x}`)" for x in c) if c else ""))
    out += ["## Les suggestions", ""] + (sugg or ["- Rien à proposer : pas de trou de couverture ni de chapitre vide."]) + [""]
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
        print("Mapping écrit.")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
