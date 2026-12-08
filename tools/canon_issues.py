"""Envois de l'application publiée (Vercel) → ENVOIS.json pour `canon_inbox.py` (décision DY-53).

Usage :
  gh issue list -R yj000018/writer-studio --state open --search "[app] in:title" \
      --json number,author,title,body > issues.json
  python3 tools/canon_issues.py issues.json --auteur yj000018 -o envois.json

Hors de claude.ai, l'application n'a pas de base : chaque envoi (« Il me manque… », proposition,
réponse de la Maïeute) prépare une issue GitHub que Yannick valide lui-même. Le corps porte, après
le marqueur `<!-- ws-app -->`, un bloc ```json : la liste des envois {collection, id, data}.
Le dépôt est public : seules les issues de l'auteur donné (--auteur) sont lues ; les autres sont
signalées et ignorées. Les id deviennent `gh<numéro>-<id>` ; la liste des issues lues est rendue
(clé `issues`) pour que la PR les ferme à la fusion (« Closes #n »), jamais avant.
"""
import json
import pathlib
import re
import sys

COLLECTIONS = ("manques", "propositions", "reponses")
BLOCK = re.compile(r"<!-- ws-app -->\s*```json\s*\n(.*?)\n```", re.S)


def convert(issues, author):
    out = {c: [] for c in COLLECTIONS}
    read, ignored = [], []
    for it in issues:
        num = it.get("number")
        login = ((it.get("author") or {}).get("login") or "").lower()
        if login != author.lower():
            ignored.append((num, f"auteur {login or '?'} (seul {author} est lu)"))
            continue
        m = BLOCK.search(it.get("body") or "")
        if not m:
            ignored.append((num, "pas de bloc ws-app"))
            continue
        try:
            items = json.loads(m.group(1))
        except json.JSONDecodeError as exc:
            ignored.append((num, f"JSON illisible ({exc.msg})"))
            continue
        if not isinstance(items, list):
            ignored.append((num, "le bloc n'est pas une liste"))
            continue
        kept = 0
        for x in items:
            if not isinstance(x, dict) or x.get("collection") not in COLLECTIONS or not isinstance(x.get("data"), dict):
                continue
            rid = re.sub(r"[^\w-]", "-", str(x.get("id") or kept))
            out[x["collection"]].append({"id": f"gh{num}-{rid}", "data": x["data"]})
            kept += 1
        if kept:
            read.append(num)
        else:
            ignored.append((num, "aucun envoi valable"))
    out["issues"] = read
    return out, ignored


def main(argv):
    if len(argv) < 2 or "--auteur" not in argv or "-o" not in argv:
        print(__doc__)
        return 2
    try:
        issues = json.loads(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if not isinstance(issues, list):
        print("ERREUR : la liste d'issues attendue (sortie de gh issue list --json)")
        return 1
    out, ignored = convert(issues, argv[argv.index("--auteur") + 1])
    pathlib.Path(argv[argv.index("-o") + 1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, why in ignored:
        print(f"ignorée : #{n} ({why})")
    counts = ", ".join(f"{c} {len(out[c])}" for c in COLLECTIONS)
    print(f"Issues lues : {', '.join('#' + str(n) for n in out['issues']) or 'aucune'} ({counts}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
