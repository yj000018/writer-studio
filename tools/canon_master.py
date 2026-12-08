"""La carte maîtresse — vue d'orchestration générée (ARCHITECTURE-v1 §4, décision DY-33).

Usage :
  python3 tools/canon_master.py CHEMIN/VERS/canon -o carte-maitresse.html [--titre "Nom de l'œuvre"]

Produit une page HTML autonome (aucune ressource externe, aucun réseau), en lecture seule :
- un **zoom** pentalogie → livre → chapitre → blocs ;
- pour chaque nœud, la **marche** atteinte sur l'échelle de raffinement (1 à 7, ARCHITECTURE-v1 §2) ;
- des **calques** qu'on allume ou éteint : credo, éléments, métaphores, visages, notes des Critiques, alertes.

Marche d'un nœud : déduite de `ws_level` (L0 → 1 ; L1–L4 → 2 ; L5 → 4 ; L6 → 6 ; L7 → 7), ou
du champ facultatif `ws_marche` (3 = synopsis-trame, 4 = storyboard détaillé, 5 = texte
synthétique, 6 = texte littéraire). Marche atteinte par un chapitre ou un livre : la plus haute
marche d'un nœud **validé** ou figé qui en dépend (unité, cellule, bloc rattaché par `ws_unit`).
On ne modifie pas le canon dans la carte : elle se régénère depuis Git. Code de sortie 1 si le
canon est introuvable ou si un nœud est illisible ou en double.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_arcs import ARCS  # noqa: E402
from canon_check import check  # noqa: E402
import canon_critiques as CR  # noqa: E402
from canon_lib import CanonPathError, body_sections, iter_nodes, open_sections, parse_node, unit_links  # noqa: E402

LEVEL_MARCHE = {"L0": 1, "L1": 2, "L2": 2, "L3": 2, "L4": 2, "L5": 4, "L6": 6, "L7": 7}
DONE = {"validated", "frozen"}


def _int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def marche(fm):
    m = _int(fm.get("ws_marche"))
    return m if m and 1 <= m <= 7 else LEVEL_MARCHE.get(str(fm.get("ws_level", "")), 0)


def collect(canon_dir):
    root = pathlib.Path(canon_dir)
    nodes, bodies, rels, errors = {}, {}, {}, []
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in nodes:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        nodes[fm["ws_id"]] = fm
        bodies[fm["ws_id"]] = body
        rels[fm["ws_id"]] = str(path.relative_to(root))
    if errors:
        raise ValueError("canon incomplet :\n  " + "\n  ".join(errors))
    errs, warns, _ = check(canon_dir)
    return nodes, bodies, rels, errs, warns


def _alerts_for(ws_id, rel, errs, warns):
    token = re.compile(r"(?<![\w-])" + re.escape(ws_id) + r"(?![\w-])")
    pick = lambda lines, kind: [{"k": kind, "t": l} for l in lines if rel in l or token.search(l)]  # noqa: E731
    return pick(errs, "erreur") + pick(warns, "avertissement")


def model(canon_dir, title):
    nodes, bodies, rels, errs, warns = collect(canon_dir)
    t = lambda i: str(nodes[i].get("title", i)) if i in nodes else i  # noqa: E731
    of_type = lambda *ts: sorted(i for i, fm in nodes.items() if fm.get("ws_type") in ts)  # noqa: E731
    attached = {}  # ws_unit -> [ws_id]
    for i, fm in nodes.items():
        if fm.get("ws_unit"):
            attached.setdefault(fm["ws_unit"], []).append(i)

    crit_nodes = {i: (rels[i], fm) for i, fm in nodes.items()}
    _, per_unit, per_book = CR.notes(crit_nodes)

    def scores(agg):
        return {"mean": CR.mean([x for vs in agg.values() for x in vs]),
                "by": [{"c": CR.CRITERIA[c], "m": CR.mean(vs), "n": len(vs)} for c, vs in sorted(agg.items())]}

    def reached(ids):
        done = [marche(nodes[i]) for i in ids if i in nodes and nodes[i].get("ws_status") in DONE]
        return max(done or [0])

    def binding(b):
        fm = nodes[b]
        return {"id": b, "message": _int(fm.get("ws_message")), "intensity": _int(fm.get("ws_intensity")),
                "role": fm.get("ws_role", ""), "metaphor": fm.get("ws_metaphor"), "metaphor_t": t(fm.get("ws_metaphor")),
                "metaphor_el": nodes.get(fm.get("ws_metaphor"), {}).get("element"),
                "visage": fm.get("ws_visage"), "visage_t": t(fm.get("ws_visage")) if fm.get("ws_visage") else "",
                "status": fm.get("ws_status", "?")}

    volumes = sorted(of_type("volume"), key=lambda v: (_int(nodes[v].get("ws_order")) or 999, v))
    books = []
    for v in volumes:
        units = sorted((u for u in of_type("unit") if nodes[u].get("ws_volume") == v),
                       key=lambda u: (_int(nodes[u].get("ws_order")) or 999, u))
        arc = nodes[v].get("ws_arc")
        size = len(ARCS[arc]["steps"]) if arc in ARCS else 0
        chapters = []
        for u in units:
            secs = body_sections(bodies[u])
            links = unit_links(bodies[u])
            kids = attached.get(u, [])
            binds = [binding(b) for b in kids if nodes[b].get("ws_type") == "binding"]
            blocks = [{"id": k, "title": t(k), "marche": marche(nodes[k]), "status": nodes[k].get("ws_status", "?"),
                       "open": open_sections(nodes[k].get("ws_type"), bodies[k], nodes[k].get("ws_marche")),
                       "group": str(nodes[k].get("ws_variant_group") or ""),
                       "flux": " ".join(body_sections(bodies[k]).get("flux", "").split())[:140]}
                      for k in kids if nodes[k].get("ws_type") != "binding"]
            visages = sorted(set(links.get("Visage", [])) | {b["visage"] for b in binds if b["visage"]})
            chapters.append({
                "id": u, "title": t(u), "order": _int(nodes[u].get("ws_order")), "status": nodes[u].get("ws_status", "?"),
                "element": nodes[u].get("element"), "marche": reached([u] + kids),
                "lesson": " ".join(secs.get("leçon", "").split())[:240], "step": " ".join(secs.get("étape", "").split())[:80],
                "visages": [{"id": x, "title": t(x)} for x in visages],
                "places": [{"id": x, "title": t(x)} for x in links.get("Lieu", [])],
                "bindings": binds, "blocks": blocks, "open": open_sections("unit", bodies[u]),
                "passeur": " ".join(secs.get("passeur", "").split())[:160], "scores": scores(per_unit.get(u, {})),
                "alerts": list({a["t"]: a for i in [u] + kids for a in _alerts_for(i, rels[i], errs, warns)}.values()),
            })
        books.append({
            "id": v, "title": t(v), "element": nodes[v].get("element"), "status": nodes[v].get("ws_status", "?"),
            "arc": arc or "", "size": size, "credo": _int(nodes[v].get("ws_credo_messages")) or 0,
            "dilemma": " ".join(body_sections(bodies[v]).get("dilemme", "").split())[:200],
            "marche": max([reached([v])] + [c["marche"] for c in chapters]),
            "chapters": chapters, "alerts": _alerts_for(v, rels[v], errs, warns), "scores": scores(per_book.get(v, {})),
        })
    rules = of_type("mapping_rules")
    total = max([_int(nodes[r].get("ws_messages")) or 0 for r in rules] +
                [b["message"] or 0 for bk in books for c in bk["chapters"] for b in c["bindings"]] + [0])
    found = [{"id": i, "title": t(i), "level": nodes[i].get("ws_level"), "type": nodes[i].get("ws_type"),
              "status": nodes[i].get("ws_status", "?"), "marche": marche(nodes[i])}
             for i in sorted(nodes) if str(nodes[i].get("ws_level")) in ("L0", "L1")]
    tree_ids = {b["id"] for b in books} | {c["id"] for b in books for c in b["chapters"]}
    tree_ids |= {k for c in tree_ids & set(attached) for k in attached[c]}
    other_alerts = [{"k": "erreur", "t": l} for l in errs] + [{"k": "avertissement", "t": l} for l in warns]
    other_alerts = [a for a in other_alerts if not any(
        re.search(r"(?<![\w-])" + re.escape(i) + r"(?![\w-])", a["t"]) or rels[i] in a["t"] for i in tree_ids)]
    return {"title": title, "messages": total, "books": books, "foundations": found,
            "alerts": other_alerts, "counts": {"nodes": len(nodes), "errors": len(errs), "warnings": len(warns)}}


PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Carte maîtresse — __TITLE__</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#f7fafc,#08131f);--ink:light-dark(#0e1b2a,#e6eef6);--mute:light-dark(#4d6075,#9fb2c6);--deep:light-dark(#0d3b66,#2f6ea5);--ice:light-dark(#e3eef7,#12273b);--line:light-dark(#c6d6e4,#24405a);--coral:#e4572e;--gold:light-dark(#9a6f0c,#e3b54a)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif;overflow-x:clip}
header{background:var(--deep);color:#eef5fb;padding:20px max(4vw,14px) 14px}h1{font:600 clamp(24px,3.6vw,34px)/1.1 Georgia,serif;margin:0}
header p{margin:6px 0 0;color:#bcd2e6;max-width:75ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:12px max(4vw,14px);border-bottom:1px solid var(--line);position:sticky;top:0;background:var(--bg);z-index:2}
.crumb{display:flex;gap:6px;flex-wrap:wrap;align-items:center;flex:1 1 280px}.crumb button{border:0;background:none;color:var(--deep);font:inherit;font-weight:600;cursor:pointer;min-height:44px;padding:0 4px}
:root .crumb button{color:light-dark(#0d3b66,#8fb9e0)}.crumb span{color:var(--mute)}
.layers{display:flex;gap:6px;flex-wrap:wrap}.layers button{min-height:40px;padding:6px 12px;border-radius:99px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:14px;cursor:pointer}
.layers button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
button:focus-visible,.card:focus-visible{outline:3px solid var(--coral);outline-offset:2px}
main{padding:16px max(4vw,14px) 32px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.card{background:var(--ice);border:1px solid var(--line);border-radius:14px;padding:14px;cursor:pointer;text-align:left;font:inherit;color:inherit;display:block;width:100%}
.card.empty{background:transparent;border-style:dashed;cursor:default;color:var(--mute)}
.card h3{font:600 18px/1.2 Georgia,serif;margin:4px 0 6px}.card p{margin:4px 0;font-size:14px;color:var(--mute)}
.tag{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--bg);color:var(--mute);margin:2px 4px 2px 0}
.tag.el{background:var(--deep);color:#fff}.tag.err{background:var(--coral);color:#fff}.tag.warn{background:light-dark(#fff1d6,#3a2c0a);color:var(--gold)}
.steps{display:flex;gap:3px;margin:8px 0 2px}.steps i{flex:1;height:7px;border-radius:4px;background:var(--line)}.steps i.on{background:var(--coral)}
.steps+small{font-size:12px;color:var(--mute)}
.credo{display:flex;gap:3px;margin-top:6px;flex-wrap:wrap}.credo b{font:600 11px system-ui;min-width:22px;height:22px;border-radius:5px;display:grid;place-items:center;background:var(--bg);color:var(--mute)}
.credo b.i1{background:light-dark(#fde3da,#4a2016);color:var(--ink)}.credo b.i2{background:light-dark(#f9c3b0,#6a2a19)}.credo b.i3{background:#f19a7c;color:#1a0d08}.credo b.i4{background:#e9734f;color:#fff}.credo b.i5{background:var(--coral);color:#fff}
h2{font:600 22px/1.2 Georgia,serif;margin:20px 0 10px}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}@media(max-width:820px){.cols{grid-template-columns:1fr}}
.box{background:var(--ice);border-radius:14px;padding:14px}.box h4{margin:0 0 8px;font-size:15px}
table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;padding:6px 4px;border-bottom:1px solid var(--line)}th{color:var(--mute);font-weight:600}
ul.al{margin:0;padding-left:18px;font-size:14px}ul.al li{margin:3px 0}.k-erreur{color:var(--coral)}.k-avertissement{color:var(--gold)}
.legend{font-size:13px;color:var(--mute);margin-top:18px}
.hidden{display:none!important}
</style></head><body>
<header><h1>Carte maîtresse — __TITLE__</h1><p>Vue d'orchestration générée depuis Git par <code>canon_master.py</code>, en lecture seule. Zoome d'un livre à un chapitre, allume les calques. La barre de marches montre jusqu'où chaque nœud validé est descendu : vision, architecture, synopsis-trame, storyboard, texte synthétique, texte littéraire, production.</p></header>
<div class="bar"><nav class="crumb" id="crumb" aria-label="Zoom"></nav>
<div class="layers" id="layers" role="group" aria-label="Calques"></div></div>
<main id="main" aria-live="polite"></main>
<script>
{
const D=__DATA__;
const MARCHES=['Vision','Architecture','Synopsis-trame','Storyboard détaillé','Texte synthétique','Texte littéraire','Production'];
const LAYERS=[['credo','Credo'],['element','Éléments'],['meta','Métaphores'],['visage','Visages'],['notes','Notes'],['alert','Alertes']];
const scoreTag=sc=>on.notes&&sc&&sc.mean!=null?`<span class="tag" title="Moyenne des notes des Critiques (1 à 5)">note ${sc.mean}/5</span>`:'';
const on=Object.fromEntries(LAYERS.map(l=>[l[0],true]));
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let path=[];
document.getElementById('layers').innerHTML=LAYERS.map(([k,n])=>`<button type="button" data-l="${k}" aria-pressed="true">${n}</button>`).join('');
document.getElementById('layers').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;on[b.dataset.l]=!on[b.dataset.l];b.setAttribute('aria-pressed',on[b.dataset.l]);render()});
const steps=m=>`<div class="steps" aria-hidden="true">${MARCHES.map((_,i)=>`<i class="${i<m?'on':''}"></i>`).join('')}</div><small>Marche ${m||0}/7${m?' · '+MARCHES[m-1]:' · rien de validé'}</small>`;
const alertTags=al=>{if(!on.alert||!al.length)return'';const e=al.filter(a=>a.k==='erreur').length,w=al.length-e;return(e?`<span class="tag err">${e} erreur(s)</span>`:'')+(w?`<span class="tag warn">${w} avert.</span>`:'')};
function credoRow(binds){if(!on.credo||!D.messages)return'';let h='<div class="credo" aria-label="Messages du credo">';
 for(let m=1;m<=D.messages;m++){const bs=binds.filter(b=>b.message===m);const mx=Math.max(0,...bs.map(b=>b.intensity||0));h+=`<b class="${mx?'i'+mx:''}" title="Message ${m}${mx?' · intensité '+mx:''}">${m}</b>`}return h+'</div>'}
function card(attrs,inner){return `<button type="button" class="card" ${attrs}>${inner}</button>`}
function vOverview(){let h=`<div class="grid">`;
 for(const b of D.books){const binds=b.chapters.flatMap(c=>c.bindings);
  h+=card(`data-go="${esc(b.id)}" aria-label="Ouvrir ${esc(b.title)}"`,`${on.element&&b.element?`<span class="tag el">${esc(b.element)}</span>`:''}<span class="tag">${esc(b.status)}</span>${alertTags(b.alerts.concat(b.chapters.flatMap(c=>c.alerts)))}${scoreTag(b.scores)}<h3>${esc(b.title)}</h3><p>${esc(b.dilemma||'')}</p><p>${b.chapters.length} chapitre(s)${b.size?` sur ${b.size} (arc ${esc(b.arc)})`:''}</p>${steps(b.marche)}${credoRow(binds)}`)}
 if(!D.books.length)h+=`<div class="card empty">Aucun livre (volume) dans ce canon pour l'instant.</div>`;
 h+='</div>';
 if(D.foundations.length){h+=`<h2>Fondations (vision et méta-œuvre)</h2><div class="grid">`+D.foundations.map(f=>`<div class="card empty" style="cursor:default;color:inherit;border-style:solid"><span class="tag">${esc(f.level)}</span><span class="tag">${esc(f.type)}</span><span class="tag">${esc(f.status)}</span><h3 style="font-size:16px">${esc(f.title)}</h3></div>`).join('')+'</div>'}
 if(on.alert&&D.alerts.length)h+=`<h2>Alertes hors livres</h2><ul class="al">${D.alerts.map(a=>`<li class="k-${a.k}">${esc(a.t)}</li>`).join('')}</ul>`;
 return h}
function vBook(b){let h=`<h2>${esc(b.title)}</h2>${steps(b.marche)}`;
 if(on.alert&&b.alerts.length)h+=`<div class="box" style="margin-top:12px"><h4>Alertes du livre</h4><ul class="al">${b.alerts.map(a=>`<li class="k-${a.k}">${esc(a.t)}</li>`).join('')}</ul></div>`;
 h+=`<div class="grid" style="margin-top:12px">`;
 const by={};for(const c of b.chapters)if(c.order)(by[c.order]=by[c.order]||[]).push(c);const n=Math.max(b.size,...b.chapters.map(c=>c.order||0),0);
 const extra=b.chapters.filter(c=>!c.order);
 for(let o=1;o<=n;o++){const cs=by[o];if(!cs){h+=`<div class="card empty"><h3>Rang ${o}</h3><p>Pas encore de chapitre.</p></div>`;continue}for(const c of cs)h+=chap(c)}
 for(const c of extra)h+=chap(c);
 return h+'</div>'}
function chap(c){const metas=[...new Set(c.bindings.map(b=>b.metaphor_t))];
 return card(`data-go="${esc(c.id)}" aria-label="Ouvrir ${esc(c.title)}"`,`<span class="tag">ch. ${c.order??'?'}</span>${on.element&&c.element?`<span class="tag el">${esc(c.element)}</span>`:''}<span class="tag">${esc(c.status)}</span>${alertTags(c.alerts)}${scoreTag(c.scores)}${c.open.length?`<span class="tag warn">${c.open.length} ouverte(s)</span>`:''}<h3>${esc(c.title)}</h3><p>${esc(c.lesson)}</p>${steps(c.marche)}${credoRow(c.bindings)}`+
  (on.meta&&metas.length?`<p>Métaphores : ${metas.map(esc).join(', ')}</p>`:'')+(on.visage&&c.visages.length?`<p>Visages : ${c.visages.map(v=>esc(v.title)).join(', ')}</p>`:''))}
function vChapter(b,c){let h=`<h2>${esc(c.title)}</h2><p>${esc(b.title)} · chapitre ${c.order??'?'}${c.step?' · étape : '+esc(c.step):''}</p>${steps(c.marche)}<p>${esc(c.lesson)}</p>${c.open.length?`<p>Sections encore ouvertes : ${c.open.map(esc).join(', ')}</p>`:''}${c.passeur&&on.visage?`<p>Passeur : ${esc(c.passeur)}</p>`:''}<div class="cols">`;
 if(on.credo||on.meta||on.visage)h+=`<div class="box"><h4>Cellules de mapping</h4>`+(c.bindings.length?`<table><tr>${on.credo?'<th>Message</th><th>Intensité</th><th>Rôle</th>':''}${on.meta?'<th>Métaphore</th>':''}${on.visage?'<th>Visage</th>':''}<th>Statut</th></tr>`+c.bindings.map(x=>`<tr>${on.credo?`<td>${x.message??'?'}</td><td>${x.intensity??'?'}</td><td>${esc(x.role)}</td>`:''}${on.meta?`<td>${esc(x.metaphor_t)}${on.element&&x.metaphor_el?` <span class="tag">${esc(x.metaphor_el)}</span>`:''}</td>`:''}${on.visage?`<td>${esc(x.visage_t)}</td>`:''}<td>${esc(x.status)}</td></tr>`).join('')+'</table>':'<p>Aucune cellule.</p>')+'</div>';
 h+=`<div class="box"><h4>Blocs (marches 3 à 6)</h4>`+(c.blocks.length?`<table><tr><th>Bloc</th><th>Marche</th><th>Statut</th></tr>`+c.blocks.map(x=>`<tr><td>${esc(x.title)}${x.group?` <span class="tag">variante · ${esc(x.group)}</span>`:''}${x.flux?`<br><small>${esc(x.flux)}</small>`:''}${x.open.length?` <span class="tag warn">ouvert : ${x.open.map(esc).join(', ')}</span>`:''}</td><td>${x.marche} · ${esc(MARCHES[x.marche-1]||'?')}</td><td>${esc(x.status)}</td></tr>`).join('')+'</table>':'<p>Pas encore de bloc : la marche 3 (synopsis-trame) commence ici.</p>')+'</div>';
 if(on.visage)h+=`<div class="box"><h4>Visages et lieux</h4><p>${c.visages.map(v=>esc(v.title)).join(', ')||'Aucun visage.'}</p><p>${c.places.map(v=>esc(v.title)).join(', ')||'Aucun lieu.'}</p></div>`;
 if(on.notes)h+=`<div class="box"><h4>Notes des Critiques</h4>`+(c.scores.by.length?`<table><tr><th>Critère</th><th>Moyenne</th><th>Notes</th></tr>`+c.scores.by.map(x=>`<tr><td>${esc(x.c)}</td><td>${x.m}/5</td><td>${x.n}</td></tr>`).join('')+'</table>':'<p>Aucune évaluation.</p>')+'</div>';
 if(on.alert)h+=`<div class="box"><h4>Alertes</h4>`+(c.alerts.length?`<ul class="al">${c.alerts.map(a=>`<li class="k-${a.k}">${esc(a.t)}</li>`).join('')}</ul>`:'<p>Aucune.</p>')+'</div>';
 return h+'</div>'}
function render(){const m=document.getElementById('main'),cr=document.getElementById('crumb');
 const b=path[0]&&D.books.find(x=>x.id===path[0]),c=b&&path[1]&&b.chapters.find(x=>x.id===path[1]);
 cr.innerHTML=`<button type="button" data-up="0">${esc(D.title)}</button>`+(b?`<span>›</span><button type="button" data-up="1">${esc(b.title)}</button>`:'')+(c?`<span>›</span><span>${esc(c.title)}</span>`:'');
 m.innerHTML=c?vChapter(b,c):b?vBook(b):vOverview();
 m.insertAdjacentHTML('beforeend',`<p class="legend">${D.counts.nodes} nœuds · vérificateur : ${D.counts.errors} erreur(s), ${D.counts.warnings} avertissement(s). Carte en lecture seule : on modifie le canon par le dialogue et les nœuds.</p>`)}
document.getElementById('main').addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(!g)return;path.push(g.dataset.go);render();document.getElementById('crumb').querySelector('button:last-of-type')?.focus()});
document.getElementById('crumb').addEventListener('click',e=>{const g=e.target.closest('[data-up]');if(!g)return;path=path.slice(0,+g.dataset.up);render()});
render();
}
</script></body></html>
"""


def render(data):
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return PAGE.replace("__TITLE__", html.escape(data["title"])).replace("__DATA__", payload)


def main(argv):
    if len(argv) < 2 or "-o" not in argv:
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        data = model(argv[1], title)
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    pathlib.Path(argv[argv.index("-o") + 1]).write_text(render(data), encoding="utf-8")
    print(f"Carte maîtresse écrite : {data['counts']['nodes']} nœuds, {len(data['books'])} livre(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
