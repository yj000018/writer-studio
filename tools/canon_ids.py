"""Identifiants sûrs — prochain ws_id libre d'une série, écriture sans écraser (M-12, DY-67).

Usage :
  python3 tools/canon_ids.py CHEMIN/VERS/canon PRÉFIXE [--n 3] [--largeur 2]

Exemple : `canon_ids.py canon LUD-C-EAU-` donne `LUD-C-EAU-06` si 01 à 05 existent.
On lit tous les `ws_id` du canon (frontmatter), on garde ceux qui sont « PRÉFIXE + chiffres » et on
propose les suivants, sans réutiliser un trou laissé par une suppression (le plus grand + 1).
Les fichiers illisibles sont signalés : on ne propose rien tant que le canon n'est pas lisible en entier,
car un identifiant caché dans un fichier illisible pourrait être donné deux fois.

Pour écrire un nouveau nœud, `write_new(chemin, texte)` refuse un fichier qui existe déjà
(ouverture en mode « x ») : un nœud existant ne peut pas être écrasé par erreur.
Lecture seule sur le canon, sauf `write_new` appelé explicitement.
"""
import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import CanonPathError, iter_nodes, parse_node  # noqa: E402


def taken(canon_dir):
    """{ws_id: fichier} de tout le canon ; lève ValueError si un nœud est illisible."""
    ids, unreadable = {}, []
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if err:
            unreadable.append(f"{path.name} : {err}")
        elif fm.get("ws_id"):
            ids[str(fm["ws_id"])] = path
    if unreadable:
        raise ValueError("nœud(s) illisible(s), aucun identifiant proposé : " + " ; ".join(unreadable))
    return ids


def next_ids(canon_dir, prefix, n=1, width=2):
    """Les n prochains identifiants libres de la série PRÉFIXE + chiffres."""
    if not prefix or not re.fullmatch(r"[\w.-]+", prefix):
        raise ValueError(f"préfixe invalide : « {prefix} »")
    pat = re.compile(re.escape(prefix) + r"(\d+)$")
    nums = [int(m.group(1)) for i in taken(canon_dir) if (m := pat.match(i))]
    start = max(nums, default=0) + 1
    return [f"{prefix}{k:0{width}d}" for k in range(start, start + n)]


def write_new(path, text):
    """Écrit un nouveau nœud ; FileExistsError si le fichier existe déjà (jamais d'écrasement)."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        f.write(text)
    return path


def main(argv):
    ap = argparse.ArgumentParser(description="Prochain ws_id libre d'une série.")
    ap.add_argument("canon")
    ap.add_argument("prefix")
    ap.add_argument("--n", type=int, default=1)
    ap.add_argument("--largeur", type=int, default=2)
    a = ap.parse_args(argv[1:])
    try:
        print("\n".join(next_ids(a.canon, a.prefix, a.n, a.largeur)))
    except (CanonPathError, ValueError) as e:
        print(f"ERREUR : {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
