"""Revalidation — le Gardien remet en `validated` un nœud `stale` que l'auteur confirme.

Usage :
  python3 tools/canon_revalidate.py CHEMIN/VERS/canon --list
  python3 tools/canon_revalidate.py CHEMIN/VERS/canon ID --source "« mot de l'auteur » (AAAA-MM-JJ HH:MM)"

--list affiche les nœuds `stale`, avec la question à poser à l'auteur : « toujours vrai ? ».
Avec un ID, le nœud repasse de `stale` à `validated` et reçoit une ligne
« **Revalidation :** » qui cite la réponse de l'auteur. La source est obligatoire :
pas de revalidation sans les mots de l'auteur, citée entre « » avec date et heure.
Un nœud qui n'est pas `stale` est refusé. Si l'auteur répond « à revoir », on ne lance
pas cet outil : le nœud reste `stale` et repart en maïeutique.

Code de sortie : 0 si tout va bien, 1 sinon. Aucun réseau ; n'exécute aucun code de l'œuvre.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import CanonPathError, iter_nodes, level_rank, parse_node  # noqa: E402

SOURCE_OK = re.compile(r"«[^»]+».*\d{4}-\d{2}-\d{2} \d{2}:\d{2}")


def stale_nodes(canon_dir):
    out = []
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if not err and fm.get("ws_status") == "stale":
            out.append((level_rank(fm.get("ws_level", "")), fm.get("ws_id", path.stem), path, fm))
    return sorted(out, key=lambda t: (t[0], t[1]))


def main(argv):
    if len(argv) >= 2 and argv[1] == "--list":
        try:
            nodes = stale_nodes(argv[0])
        except CanonPathError as exc:
            print(f"ERREUR : {exc}")
            return 1
        if not nodes:
            print("Aucun nœud stale.")
        for _, nid, path, fm in nodes:
            print(f"{fm.get('ws_level', '?')}  {nid}  « {fm.get('title', path.stem)} » — toujours vrai ?")
        return 0
    if len(argv) != 4 or argv[2] != "--source":
        print(__doc__)
        return 1
    canon_dir, nid, source = argv[0], argv[1], argv[3]
    if not SOURCE_OK.search(source):
        print("ERREUR : la source doit citer l'auteur entre « » avec date et heure (AAAA-MM-JJ HH:MM).")
        return 1
    try:
        matches = [n for n in stale_nodes(canon_dir) if n[1] == nid]
        known = any(parse_node(p)[0].get("ws_id") == nid for p in iter_nodes(canon_dir))
    except CanonPathError as exc:
        print(f"ERREUR : {exc}")
        return 1
    if not matches:
        print(f"ERREUR : {nid} " + ("n'est pas stale." if known else "est inconnu."))
        return 1
    path = matches[0][2]
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 4)
    head, body = text[:end], text[end:]
    head = re.sub(r"^ws_status:.*$", "ws_status: validated", head, count=1, flags=re.MULTILINE)
    body = body.rstrip("\n") + f"\n\n**Revalidation :** {source}.\n"
    path.write_text(head + body, encoding="utf-8")
    print(f"{nid} : stale → validated ({path.name}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
