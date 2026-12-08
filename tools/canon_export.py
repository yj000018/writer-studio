"""Export du canon en JSON pour l'application du studio (STUDIO-APP-v1, étape A0).

Usage :
  python3 tools/canon_export.py CHEMIN/VERS/canon -o canon.json [--titre "Nom de l'œuvre"]

Un instantané en lecture seule : nœuds (frontmatter utile, sections, texte), contrôles C1–C16,
carte maîtresse (marches, notes, alertes par livre et chapitre), ordre du jour et carnet, courbes,
réglages (validés et proposés). L'application ne lit que ce fichier ; elle ne modifie pas le canon.
"""
import datetime
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import canon_carnet  # noqa: E402
import canon_courbes  # noqa: E402
import canon_critiques as CR  # noqa: E402
import canon_master  # noqa: E402
from canon_lib import HTML_COMMENT, SECTION_HEAD, CanonPathError, iter_nodes, parse_node  # noqa: E402

KEEP = ("ws_type", "ws_level", "ws_status", "ws_version", "ws_origin", "element", "ws_volume", "ws_unit",
        "ws_order", "ws_variant_group", "ws_arc", "ws_target", "ws_role", "ws_kind", "ws_scope",
        "ws_evaluator", "ws_tension", "ws_message", "ws_metaphor", "ws_intensity")


def _list(value):
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def sections_in_order(body):
    """[(libellé, texte)] dans l'ordre du corps, plus le texte libre (hors sections, hors notes)."""
    body = HTML_COMMENT.sub("", body)
    out, free, label, buf = [], [], None, []
    for line in body.splitlines():
        m = SECTION_HEAD.match(line.strip())
        if m:
            if label:
                out.append((label, " ".join(" ".join(buf).split())))
            label, buf = m.group(1).strip(), [line.strip()[m.end():]]
        elif line.lstrip().startswith("#"):
            if label:
                out.append((label, " ".join(" ".join(buf).split())))
            label, buf = None, []
        elif label:
            buf.append(line)
        elif not line.lstrip().startswith(">"):
            free.append(line.rstrip())
    if label:
        out.append((label, " ".join(" ".join(buf).split())))
    notes = [l.lstrip()[1:].strip() for l in body.splitlines() if l.lstrip().startswith(">")]
    prose = re.sub(r"\n{3,}", "\n\n", "\n".join(free)).strip()  # paragraphes gardés
    return out, prose, " ".join(notes)


def export(canon_dir, title):
    root = pathlib.Path(canon_dir)
    nodes = {}
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            raise ValueError(f"{path}: {err or 'ws_id absent'}")
        if fm["ws_id"] in nodes:
            raise ValueError(f"{path}: ws_id en double {fm['ws_id']}")
        secs, free, notes = sections_in_order(body)
        nodes[fm["ws_id"]] = {
            "id": fm["ws_id"], "rel": str(path.relative_to(root)),
            "title": re.sub(r"^[A-Z0-9-]+\s+—\s+", "", str(fm.get("title", path.stem))),
            "marche": canon_master.marche(fm),
            "derives": _list(fm.get("ws_derives_from")) + _list(fm.get("depends_on")),
            "informed": _list(fm.get("ws_informed_by")),
            "fx": {k[3:]: fm[k] for k in fm if k.startswith("fx_")},
            "sc": {k[3:]: fm[k] for k in fm if k.startswith("sc_")},
            "sections": [{"l": l, "t": t} for l, t in secs], "text": free, "notes": notes[:600],
            **{k.replace("ws_", ""): fm.get(k) for k in KEEP if fm.get(k) not in (None, "")},
        }
    master = canon_master.model(canon_dir, title)
    crit_nodes = CR.load(canon_dir)
    scopes = sorted({str(fm.get("ws_scope")) for _, (r, fm) in crit_nodes.items() if fm.get("ws_type") == "settings"} | {"oeuvre"})
    effective = {i: {k: list(v) for k, v in CR.effective_settings(crit_nodes, i).items()}
                 for i, n in nodes.items() if n.get("type") in ("volume", "unit", "storyboard_block", "text_block")}
    effective["oeuvre"] = {k: list(v) for k, v in CR.effective_settings(crit_nodes, "__oeuvre__").items()}
    carnet = canon_carnet.model(canon_dir, title)
    return {
        "title": title, "generated": datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M"),
        "nodes": nodes, "books": master["books"], "foundations": master["foundations"],
        "alerts": master["alerts"], "counts": master["counts"], "messages": master["messages"],
        "agenda": carnet["agenda"], "notebook": carnet["notebook"],
        "curves": canon_courbes.model(canon_dir, title)["books"],
        "effects": CR.EFFECTS, "criteria": CR.CRITERIA, "effective": effective, "scopes": scopes,
        "marches": ["Vision", "Architecture", "Synopsis-trame", "Storyboard détaillé", "Texte synthétique", "Texte littéraire", "Production"],
    }


def main(argv):
    if len(argv) < 2 or "-o" not in argv:
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        data = export(argv[1], title)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    pathlib.Path(argv[argv.index("-o") + 1]).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Export écrit : {len(data['nodes'])} nœuds.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
