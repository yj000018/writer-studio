"""Rapports de liaison : échos et répétitions, du bloc au livre — spec/CRITIQUES-v1.md §3.

Usage :
  python3 tools/canon_liaison.py CHEMIN/VERS/canon [--fenetre 60] [--seuil 0.5] [-o rapport.md]

Lit les blocs de texte (`text_block` ou `storyboard_block` des marches 5 et 6 : `ws_marche` 5 ou 6,
ou `ws_level` L6 ; jamais les évaluations ni les réglages) et produit, sans
rien modifier :
- **échos** : un même mot plein revenu dans une fenêtre de N mots (défaut 60, tous mots comptés) ;
- **tics du livre** : un mot plein présent dans plus d'une part donnée des textes d'un livre
  (défaut la moitié), à partir de 3 textes ;
- **reprises** : une même suite de trois mots pleins dans deux textes différents.
Une répétition peut être voulue (refrain, anaphore) : le rapport signale, l'auteur tranche.
Les sections de commande (« **Libellé :** »), les notes éditoriales en citation (lignes « > ») et
les commentaires HTML sont ignorés.
"""
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import HTML_COMMENT, CanonPathError, iter_nodes, parse_node  # noqa: E402

STOP = set("""
alors aussi autre avant avec avoir bien cela celle celui cette ces chaque comme dans depuis des donc
elle elles encore entre être fait faire leur leurs lui mais même moins nous parce pendant peut plus
pour quand quel quelle quelque rien sans sera sont sous tout toute tous toutes très une vers vous
était étaient avait avaient puis où qui que quoi dont ainsi ici là tant trop peu bientôt jamais
toujours déjà enfin
""".split())
WORD = re.compile(r"[a-zàâäçéèêëîïôöùûüœæ'’-]+", re.IGNORECASE)
LABEL = re.compile(r"^\*\*[^*]+:\*\*\s*", re.MULTILINE)


def _fold(word):
    return unicodedata.normalize("NFKD", word.lower()).encode("ascii", "ignore").decode()


TEXT_TYPES = {"text_block", "storyboard_block"}


def words(text):
    """[(position dans le texte complet, mot plein)] : les positions comptent tous les mots."""
    text = HTML_COMMENT.sub(" ", text)
    text = re.sub(r"^#.*$", " ", text, flags=re.MULTILINE)
    text = re.sub(r"^>.*$", " ", text, flags=re.MULTILINE)  # notes éditoriales en citation (M-06)
    text = LABEL.sub(" ", text)
    out = []
    for pos, w in enumerate(WORD.findall(text)):
        w = re.sub(r"^[a-z]['’]", "", w.lower())
        if len(w) >= 4 and w not in STOP:
            out.append((pos, w))
    return out


def is_text(fm):
    if fm.get("ws_type") not in TEXT_TYPES:
        return False
    m = str(fm.get("ws_marche", "")).strip()
    return m in ("5", "6") or (not m and str(fm.get("ws_level")) == "L6")


def collect(canon_dir):
    nodes, texts, errors = {}, {}, []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in nodes:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        nodes[fm["ws_id"]] = fm
        if is_text(fm):
            texts[fm["ws_id"]] = words(body)
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))
    return nodes, texts


def book_of(nodes, ws_id):
    seen = set()
    cur = ws_id
    while cur in nodes and cur not in seen:
        seen.add(cur)
        fm = nodes[cur]
        if fm.get("ws_type") == "volume":
            return cur
        cur = fm.get("ws_volume") or fm.get("ws_unit")
    return None


def report(canon_dir, window=60, share=0.5):
    nodes, texts = collect(canon_dir)
    out = ["# Rapport de liaison", "", "> Généré par `tools/canon_liaison.py` — signale, ne corrige pas.", ""]
    if not texts:
        return "\n".join(out + ["Aucun texte des marches 5 ou 6 dans ce canon pour l'instant.", ""]), {}
    found = {"echoes": [], "tics": [], "reprises": []}
    for ws_id, ws in sorted(texts.items()):
        last = {}
        for pos, w in ws:
            k = _fold(w)
            if k in last and pos - last[k] <= window:
                found["echoes"].append((ws_id, w, pos - last[k]))
            last[k] = pos
    books = {}
    for ws_id in texts:
        books.setdefault(book_of(nodes, ws_id), []).append(ws_id)
    for book, ids in sorted(books.items(), key=lambda x: str(x[0])):
        if len(ids) < 3:
            continue
        df = {}
        for i in ids:
            for k in {_fold(w) for _, w in texts[i]}:
                df[k] = df.get(k, 0) + 1
        for k, n in sorted(df.items(), key=lambda x: (-x[1], x[0])):
            if n / len(ids) > share:
                found["tics"].append((book, k, n, len(ids)))
    grams = {}
    for ws_id, ws in texts.items():
        folded = [_fold(w) for _, w in ws]
        for g in {tuple(folded[i:i + 3]) for i in range(len(folded) - 2)}:
            grams.setdefault(g, set()).add(ws_id)
    for g, ids in sorted(grams.items()):
        if len(ids) > 1:
            found["reprises"].append((" ".join(g), sorted(ids)))

    out += ["## Échos (même mot dans une fenêtre de %d mots)" % window, ""]
    out += [f"- `{i}` : « {w} » revient après {d} mots" for i, w, d in found["echoes"]] or ["- Aucun."]
    out += ["", f"## Tics du livre (mot présent dans plus de {int(share * 100)} % des textes, à partir de 3)", ""]
    out += [f"- {b or '(sans livre)'} : « {k} » dans {n} textes sur {t}" for b, k, n, t in found["tics"]] or ["- Aucun."]
    out += ["", "## Reprises (trois mots pleins identiques dans deux textes)", ""]
    out += [f"- « {g} » : {', '.join(f'`{i}`' for i in ids)}" for g, ids in found["reprises"]] or ["- Aucune."]
    return "\n".join(out) + "\n", found


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    window = int(argv[argv.index("--fenetre") + 1]) if "--fenetre" in argv else 60
    share = float(argv[argv.index("--seuil") + 1]) if "--seuil" in argv else 0.5
    try:
        text, _ = report(argv[1], window, share)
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
