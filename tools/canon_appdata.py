#!/usr/bin/env python3
"""Données de l'application v2 (spec STUDIO-APP-v2 §3.2) : écrit canon.json pour app/public/.

Usage : python3 tools/canon_appdata.py CHEMIN/canon -o app/public/canon.json [--titre "Titre"]

Contenu : l'export de canon_export.py, les chapitres à lire de canon_app.chapters(), et `schema` (contrat avec
app/src/data/types.ts). Lecture seule sur le canon ; aucun réseau ; n'écrit que le fichier -o.
Toute modification incompatible du contenu exige d'incrémenter SCHEMA ici et dans types.ts.
"""
import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_app import chapters  # noqa: E402
from canon_export import export  # noqa: E402
from canon_lib import CanonPathError  # noqa: E402

SCHEMA = 1


def build(canon_dir, title):
    data = export(canon_dir, title)
    data["chapters"] = chapters(canon_dir)
    # instant absolu (avec décalage horaire) : l'application compare les dates d'envoi (UTC) à l'instantané sans ambiguïté
    return {"schema": SCHEMA, "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), **data}


def main(argv):
    if len(argv) < 2 or "-o" not in argv:
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        data = build(argv[1], title)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    out = pathlib.Path(argv[argv.index("-o") + 1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Données écrites : {len(data['nodes'])} nœuds, {len(data['chapters'])} chapitre(s) à lire, schéma {SCHEMA}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
