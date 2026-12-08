"""Propagateur — calcule ce qu'un changement rend périmé dans le canon (SPEC-v3, rôle Propagateur).

Usage :
  python3 tools/canon_propagate.py CHEMIN/VERS/canon ID_MODIFIÉ [ID_MODIFIÉ …] [--apply]

Lit le graphe des relations du canon et liste, par niveau, tous les nœuds qui dérivent
(directement ou transitivement) des nœuds modifiés.

Deux sortes de liens :
- liens forts `ws_derives_from` et `depends_on` (CONTRATS-v3 §2.1) : ils propagent, transitivement ;
- lien faible `ws_informed_by` : le nœud est seulement signalé « à relire », il ne passe
  pas en stale et la propagation ne continue pas au-delà.

Par défaut : simulation, rien n'est écrit.
Avec --apply : les nœuds `validated` ou `proposed` qui en dérivent passent en `ws_status: stale`,
  et `ws_stale_from` garde leur statut d'avant. Tout est vérifié avant la première écriture.
Un nœud `frozen` n'est jamais modifié : il est signalé, la décision revient à l'auteur.
Les nœuds modifiés eux-mêmes ne changent pas de statut.

Code de sortie : 0 si tout va bien, 1 si un identifiant est inconnu, si le canon est
illisible ou si un nœud a un frontmatter illisible ou un ws_id en double (rien n'est écrit dans ce cas :
un graphe incomplet cacherait des descendants).
Aucun réseau ; n'exécute aucun code de l'œuvre.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import CanonPathError, FrontmatterEditError, iter_nodes, level_rank, parse_node, set_field  # noqa: E402


EDGE_FIELDS = ("ws_derives_from", "depends_on")
WEAK_FIELDS = ("ws_informed_by",)


def _as_list(value):
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def load_graph(canon_dir):
    """Retourne (nœuds, enfants forts, enfants faibles, erreurs). Un nœud illisible ou sans ws_id est une erreur."""
    nodes, children, weak, errors = {}, {}, {}, []
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if err:
            errors.append(f"{path}: {err}")
            continue
        if not fm.get("ws_id"):
            errors.append(f"{path}: ws_id absent")
            continue
        nid = fm["ws_id"]
        if nid in nodes:
            errors.append(f"{path}: ws_id {nid} déjà utilisé par {nodes[nid][0]}")
            continue
        nodes[nid] = (path, fm)
        for field in EDGE_FIELDS:
            for parent in _as_list(fm.get(field)):
                children.setdefault(parent, set()).add(nid)
        for field in WEAK_FIELDS:
            for parent in _as_list(fm.get(field)):
                weak.setdefault(parent, set()).add(nid)
    return nodes, children, weak, errors


def impacted(changed, children):
    seen, stack = set(), list(changed)
    while stack:
        for child in children.get(stack.pop(), ()):
            if child not in seen and child not in changed:
                seen.add(child)
                stack.append(child)
    return seen


def stale_text(path, previous):
    """Texte du nœud passé en stale ; `ws_stale_from` garde le statut d'avant pour la revalidation."""
    text = path.read_text(encoding="utf-8")
    text = set_field(text, "ws_status", "stale")
    return set_field(text, "ws_stale_from", previous, add_after="ws_status")


def main(argv):
    apply = "--apply" in argv
    args = [a for a in argv if a != "--apply"]
    if len(args) < 2:
        print(__doc__)
        return 1
    canon_dir, changed = args[0], set(args[1:])
    try:
        nodes, children, weak, errors = load_graph(canon_dir)
    except CanonPathError as exc:
        print(f"ERREUR : {exc}")
        return 1
    if errors:
        print("ERREUR : graphe incomplet, rien n'est calculé ni écrit :")
        for line in errors:
            print(f"  {line}")
        return 1
    unknown = sorted(changed - nodes.keys())
    if unknown:
        print("ERREUR : identifiant(s) inconnu(s) : " + ", ".join(unknown))
        return 1

    hits = sorted(impacted(changed, children),
                  key=lambda i: (level_rank(nodes[i][1].get("ws_level", "")), i))
    hit_set = set(hits)
    soft = sorted({c for src in changed | hit_set for c in weak.get(src, ())} - hit_set - changed,
                  key=lambda i: (level_rank(nodes[i][1].get("ws_level", "")), i) if i in nodes else (99, i))
    print("Modifié(s) : " + ", ".join(sorted(changed)))
    if soft:
        print(f"{len(soft)} nœud(s) à relire (lien faible, statut inchangé) :")
        for nid in soft:
            if nid in nodes:
                path, fm = nodes[nid]
                print(f"  {fm.get('ws_level', '?')}  {nid}  [{fm.get('ws_status', '?')}]  {path.name}")
    if not hits:
        print("Aucun nœud ne dérive de ce changement (lien fort).")
        return 0
    planned = {}
    if apply:
        for nid in hits:
            path, fm = nodes[nid]
            if fm.get("ws_status") in {"validated", "proposed"}:
                try:
                    planned[nid] = stale_text(path, fm["ws_status"])
                except FrontmatterEditError as exc:
                    print(f"ERREUR : {path}: {exc} ; rien n'est écrit.")
                    return 1
    print(f"{len(hits)} nœud(s) dérivé(s) :")
    marked, frozen = 0, []
    for nid in hits:
        path, fm = nodes[nid]
        status = fm.get("ws_status", "?")
        action = ""
        if status == "frozen":
            frozen.append(nid)
            action = "  → figé : à l'auteur de décider"
        elif nid in planned:
            path.write_text(planned[nid], encoding="utf-8")
            marked += 1
            action = "  → stale"
        print(f"  {fm.get('ws_level', '?')}  {nid}  [{status}]  {path.name}{action}")
    if apply:
        print(f"Appliqué : {marked} nœud(s) passé(s) en stale.")
    else:
        print("Simulation : rien n'a été écrit (ajouter --apply pour marquer en stale).")
    if frozen:
        print("Nœud(s) figé(s) touché(s) : " + ", ".join(frozen))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
