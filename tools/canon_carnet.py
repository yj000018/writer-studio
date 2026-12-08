"""Le carnet partagé et l'ordre du jour du Coach (ARCHITECTURE-v1 §5, ajout ⭐ Agents' Room, DY-42).

Usage :
  python3 tools/canon_carnet.py CHEMIN/VERS/canon -o carnet.html [--titre "Nom"]   # page
  python3 tools/canon_carnet.py CHEMIN/VERS/canon --md                             # texte

Deux choses, en lecture seule :
1. **L'ordre du jour** que le Coach propose à l'auteur, calculé depuis le canon (validation par
   exception, ARCHITECTURE-v1 §2.2) : variantes à choisir, propositions qui attendent une décision,
   sections ouvertes de nœuds validés, erreurs et autres écarts du vérificateur.
2. **Le carnet des rôles** : les entrées `ws_type: carnet` que les rôles écrivent pendant le travail
   (`ws_role` : maieute, mentor, generateur, critiques, gardien, coach ; `ws_target` : le nœud
   concerné ; `ws_kind` : question, proposition, critique, alerte, note), groupées par nœud et
   marquées par rôle. Une entrée de carnet n'est jamais une décision : elle reste un brouillon.
Contrôle C15 (dans canon_check) : rôle et genre connus, cible existante.
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_check import check  # noqa: E402
from canon_lib import CanonPathError, iter_nodes, open_sections, parse_node  # noqa: E402

ROLES = {"maieute": "Maïeute", "mentor": "Mentor", "generateur": "Générateur",
         "critiques": "Critiques", "gardien": "Gardien", "coach": "Coach"}
KINDS = {"question", "proposition", "critique", "alerte", "note"}
DONE = {"validated", "frozen"}
PASSIVE = {"carnet", "evaluation"}  # brouillons et notes : jamais à valider


def check_carnet(nodes):
    """C15. nodes = {ws_id: (rel, fm)}. Retourne (erreurs, avertissements)."""
    errors, warnings = [], []
    for ws_id, (rel, fm) in sorted(nodes.items()):
        if fm.get("ws_type") != "carnet":
            continue
        if fm.get("ws_role") not in ROLES:
            errors.append(f"C15 {rel}: ws_role inconnu : {fm.get('ws_role')} (attendu : {', '.join(ROLES)})")
        if fm.get("ws_kind") not in KINDS:
            warnings.append(f"C15 {rel}: ws_kind inconnu : {fm.get('ws_kind')} (attendu : {', '.join(sorted(KINDS))})")
        if fm.get("ws_target") not in nodes:
            errors.append(f"C15 {rel}: ws_target ne vise pas un nœud existant : {fm.get('ws_target')}")
        if fm.get("ws_status") in DONE:
            errors.append(f"C15 {rel}: une entrée de carnet ne peut pas être validée (c'est un brouillon)")
    return errors, warnings


def model(canon_dir, title):
    nodes, bodies, rels, errors = {}, {}, {}, []
    root = pathlib.Path(canon_dir)
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in nodes:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        nodes[fm["ws_id"]], bodies[fm["ws_id"]], rels[fm["ws_id"]] = fm, body, str(path.relative_to(root))
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))
    errs, warns, _ = check(canon_dir)
    t = lambda i: str(nodes[i].get("title", i)) if i in nodes else str(i)  # noqa: E731

    agenda = []
    groups = {}
    for i, fm in nodes.items():
        if fm.get("ws_variant_group"):
            groups.setdefault(str(fm["ws_variant_group"]), []).append(i)
    for g, ids in sorted(groups.items()):
        if len(ids) > 1 and not any(nodes[i].get("ws_status") in DONE for i in ids):
            agenda.append({"kind": "choisir", "title": f"Choisir une variante ({g})", "items": [t(i) for i in sorted(ids)], "targets": sorted(ids)})
    # Retirés des « valider » : seulement les membres d'un groupe déjà à choisir ou déjà tranché.
    grouped = {i for ids in groups.values() if len(ids) > 1 or any(nodes[x].get("ws_status") in DONE for x in ids) for i in ids}
    for i, fm in sorted(nodes.items()):
        if fm.get("ws_status") == "proposed" and fm.get("ws_type") not in PASSIVE and i not in grouped:
            agenda.append({"kind": "valider", "title": f"Valider ou corriger : {t(i)}", "items": [rels[i]], "targets": [i]})
    for i, fm in sorted(nodes.items()):
        if fm.get("ws_status") in DONE:
            gaps = open_sections(fm.get("ws_type"), bodies[i], fm.get("ws_marche"))
            if gaps:
                agenda.append({"kind": "poser", "title": f"À poser en Maïeute : {t(i)}", "items": gaps, "targets": [i]})
    if errs:
        agenda.append({"kind": "corriger", "title": f"Corriger {len(errs)} erreur(s) du vérificateur", "items": errs})
    rest = [w for w in warns if "section ouverte" not in w and not w.startswith("C13")]
    if rest:
        agenda.append({"kind": "lire", "title": f"Lire {len(rest)} écart(s) signalé(s)", "items": rest})

    entries = {}
    for i, fm in sorted(nodes.items()):
        if fm.get("ws_type") == "carnet":
            text = " ".join(bodies[i].replace("#", " ").split())
            entries.setdefault(fm.get("ws_target"), []).append({
                "id": i, "role": fm.get("ws_role"), "role_t": ROLES.get(fm.get("ws_role"), str(fm.get("ws_role"))),
                "kind": fm.get("ws_kind", "note"), "marche": fm.get("ws_marche", ""), "text": text[:600]})
    notebook = [{"target": k, "title": t(k), "entries": v} for k, v in sorted(entries.items(), key=lambda x: str(x[0]))]
    return {"title": title, "agenda": agenda, "notebook": notebook}


def markdown(data):
    out = [f"# Carnet partagé — {data['title']}", "", "## Ordre du jour du Coach", ""]
    out += [f"{n}. **{a['title']}** — " + " ; ".join(map(str, a["items"][:6])) for n, a in enumerate(data["agenda"], 1)] or ["Rien à trancher."]
    out += ["", "## Carnet des rôles", ""]
    for g in data["notebook"]:
        out += [f"### {g['title']}", ""] + [f"- [{e['role_t']} · {e['kind']}] {e['text']}" for e in g["entries"]] + [""]
    if not data["notebook"]:
        out.append("Aucune entrée.")
    return "\n".join(out) + "\n"


PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Carnet partagé — __TITLE__</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#f7fafc,#08131f);--ink:light-dark(#0e1b2a,#e6eef6);--mute:light-dark(#4d6075,#9fb2c6);--deep:light-dark(#0d3b66,#2f6ea5);--ice:light-dark(#e3eef7,#12273b);--line:light-dark(#c6d6e4,#24405a);--coral:#e4572e}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,sans-serif}
header{background:var(--deep);color:#eef5fb;padding:20px max(4vw,14px) 14px}h1{font:600 clamp(24px,3.6vw,32px)/1.1 Georgia,serif;margin:0}header p{margin:6px 0 0;color:#bcd2e6;max-width:75ch}
main{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;padding:18px max(4vw,14px) 32px}@media(max-width:860px){main{grid-template-columns:1fr}}
h2{font:600 21px/1.2 Georgia,serif;margin:0 0 10px}
ol{margin:0;padding-left:22px}ol li{margin:0 0 12px}ol li b{display:block}ol li ul{margin:4px 0 0;padding-left:18px;color:var(--mute);font-size:14px}
.k{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--ice);color:var(--mute);margin-right:6px}
.k.corriger{background:var(--coral);color:#fff}
.g{background:var(--ice);border-radius:14px;padding:12px 14px;margin-bottom:12px}.g h3{font:600 16px/1.3 Georgia,serif;margin:0 0 8px}
.e{border-left:4px solid var(--line);padding:4px 0 4px 10px;margin:8px 0;font-size:14px}.e b{font-size:12px;color:var(--mute);display:block}
.e.maieute{border-color:#257de0}.e.mentor{border-color:#00b894}.e.generateur{border-color:#f2a600}.e.critiques{border-color:#e4572e}.e.gardien{border-color:#6a4ce2}.e.coach{border-color:#0d3b66}
.empty{color:var(--mute)}
</style></head><body>
<header><h1>Carnet partagé — __TITLE__</h1><p>Généré depuis le canon par <code>canon_carnet.py</code>, en lecture seule. À gauche, ce que le Coach te propose de trancher (validation par exception) ; à droite, ce que les rôles ont écrit, chaque entrée marquée par son rôle. Une entrée de carnet n'est jamais une décision.</p></header>
<main><section><h2>Ordre du jour du Coach</h2><div id="a"></div></section><section><h2>Carnet des rôles</h2><div id="n"></div></section></main>
<script>
{
const D=__DATA__;const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LBL={choisir:'choisir',valider:'valider',poser:'poser',corriger:'corriger',lire:'lire'};
document.getElementById('a').innerHTML=D.agenda.length?'<ol>'+D.agenda.map(a=>`<li><b><span class="k ${a.kind}">${LBL[a.kind]||esc(a.kind)}</span>${esc(a.title)}</b><ul>${a.items.slice(0,8).map(x=>`<li>${esc(x)}</li>`).join('')}${a.items.length>8?`<li>… ${a.items.length-8} de plus</li>`:''}</ul></li>`).join('')+'</ol>':'<p class="empty">Rien à trancher.</p>';
document.getElementById('n').innerHTML=D.notebook.length?D.notebook.map(g=>`<div class="g"><h3>${esc(g.title)}</h3>${g.entries.map(e=>`<div class="e ${esc(e.role)}"><b>${esc(e.role_t)} · ${esc(e.kind)}${e.marche?' · marche '+esc(e.marche):''}</b>${esc(e.text)}</div>`).join('')}</div>`).join(''):'<p class="empty">Aucune entrée pour l\\'instant.</p>';
}
</script></body></html>
"""


def render(data):
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return PAGE.replace("__TITLE__", html.escape(data["title"])).replace("__DATA__", payload)


def main(argv):
    if len(argv) < 2 or ("-o" not in argv and "--md" not in argv):
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        data = model(argv[1], title)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if "--md" in argv:
        sys.stdout.write(markdown(data))
    else:
        pathlib.Path(argv[argv.index("-o") + 1]).write_text(render(data), encoding="utf-8")
        print(f"Carnet écrit : {len(data['agenda'])} point(s) à l'ordre du jour.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
