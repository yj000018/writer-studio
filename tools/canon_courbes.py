"""Courbes du livre — tension, credo, notes et rythme, chapitre par chapitre (BENCHMARK §3 ajout 5, §4).

Usage :
  python3 tools/canon_courbes.py CHEMIN/VERS/canon -o courbes.html [--titre "Nom de l'œuvre"]

Page HTML autonome (aucun réseau), en lecture seule. Pour chaque livre, l'axe horizontal suit les
rangs de l'arc (1..N) ; une seule échelle verticale, de 1 à 5, pour :
- **tension déclarée** : champ facultatif `ws_tension: 1..5` d'une unité (proposition, à poser) ;
- **tension attendue** : profil de l'arc déclaré (`ARC_TENSION`, proposition de l'assistant) ;
- **credo** : la plus forte intensité de mapping (cellules `binding`) du chapitre ;
- **notes** : moyenne des fiches d'évaluation du chapitre et de ses blocs (CRITIQUES-v1).
Un second graphique donne le **rythme** des textes des marches 5 et 6 : mots par phrase.
Un trou dans une courbe = rien de déclaré ou de mesuré pour ce chapitre : on ne l'invente pas.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import canon_critiques as CR  # noqa: E402
from canon_arcs import ARCS  # noqa: E402
from canon_lib import CanonPathError, HTML_COMMENT, iter_nodes, parse_node  # noqa: E402
from canon_liaison import is_text  # noqa: E402  (même sélection des textes que le rapport de liaison)

# Profils de tension attendus (1 calme … 5 sommet). initiatique-12 validé par Yannick (DY-42) ;
# les autres restent des propositions de l'assistant.
ARC_TENSION = {
    "initiatique-12": [1, 1, 2, 2, 3, 3, 4, 5, 3, 3, 4, 2],
    "trois-actes": [2, 4, 3],
    "voyage-du-heros-12": [1, 2, 2, 2, 3, 3, 4, 5, 4, 4, 5, 2],
}


def _int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def counts(body):
    """(mots, phrases) d'un texte, hors titres, notes en citation et sections de commande."""
    text = HTML_COMMENT.sub(" ", body)
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith((">", "#", "**")))
    sentences = [s for s in re.split(r"[.!?…]+", text) if re.search(r"\w", s)]
    return sum(len(re.findall(r"[\w'’-]+", s)) for s in sentences), len(sentences)


def model(canon_dir, title):
    nodes, bodies, errors = {}, {}, []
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
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))
    _, per_unit, _ = CR.notes({i: (i, fm) for i, fm in nodes.items()})
    books = []
    vols = sorted((v for v, fm in nodes.items() if fm.get("ws_type") == "volume"),
                  key=lambda v: (_int(nodes[v].get("ws_order")) or 999, v))
    for v in vols:
        arc = nodes[v].get("ws_arc")
        units = [u for u, fm in nodes.items() if fm.get("ws_type") == "unit" and fm.get("ws_volume") == v]
        size = max([len(ARCS[arc]["steps"]) if arc in ARCS else 0] + [_int(nodes[u].get("ws_order")) or 0 for u in units])
        rows = []
        for rank in range(1, size + 1):
            here = [u for u in units if _int(nodes[u].get("ws_order")) == rank]
            kids = [k for k, fm in nodes.items() if fm.get("ws_unit") in here]
            tension = [t for t in (_int(nodes[u].get("ws_tension")) for u in here) if t and 1 <= t <= 5]
            credo = [_int(nodes[k].get("ws_intensity")) for k in kids if nodes[k].get("ws_type") == "binding"]
            credo = [c for c in credo if c and 1 <= c <= 5]
            marks = [x for u in here for vs in per_unit.get(u, {}).values() for x in vs]
            tw = [counts(bodies[k]) for k in kids if is_text(nodes[k])]
            words_n, sent_n = sum(w for w, _ in tw), sum(n for _, n in tw)
            expected = ARC_TENSION.get(arc, [])
            rows.append({
                "rank": rank, "title": " / ".join(str(nodes[u].get("title", u)) for u in here) or "",
                "step": ARCS[arc]["steps"][rank - 1] if arc in ARCS and rank <= len(ARCS[arc]["steps"]) else "",
                "tension": max(tension) if tension else None,
                "expected": expected[rank - 1] if rank <= len(expected) else None,
                "credo": max(credo) if credo else None,
                "notes": CR.mean(marks),
                "wps": round(words_n / sent_n, 1) if sent_n else None,
            })
        books.append({"id": v, "title": str(nodes[v].get("title", v)), "arc": arc or "", "rows": rows})
    return {"title": title, "books": books}


PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Courbes du livre — __TITLE__</title>
<style>
.viz-root{color-scheme:light;--surface-1:#ffffff;--text-primary:#191919;--text-secondary:#666666;--grid:#e6e6e6;--series-1:#257de0;--series-2:#f47230;--series-3:#00b894}
@media (prefers-color-scheme: dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-1:#191919;--text-primary:#efefef;--text-secondary:#9c9c9c;--grid:#333333;--series-1:#338ced;--series-2:#e76624;--series-3:#00a888}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-1:#191919;--text-primary:#efefef;--text-secondary:#9c9c9c;--grid:#333333;--series-1:#338ced;--series-2:#e76624;--series-3:#00a888}
*{box-sizing:border-box;min-width:0}body{margin:0}
.viz-root{background:var(--surface-1);color:var(--text-primary);font:15px/1.5 system-ui,sans-serif;padding:20px max(4vw,14px) 32px;min-height:100vh}
h1{font:600 clamp(22px,3.4vw,30px)/1.15 Georgia,serif;margin:0 0 4px}h2{font:600 20px/1.2 Georgia,serif;margin:26px 0 4px}
p.sub{margin:0 0 6px;color:var(--text-secondary);max-width:80ch}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--text-secondary);margin:8px 0}
.legend span{display:inline-flex;align-items:center;gap:6px}.legend i{width:18px;height:0;border-top:2px solid}
.fig{position:relative}svg{display:block;width:100%;overflow:visible}
.tip{position:absolute;pointer-events:none;background:var(--surface-1);border:1px solid var(--grid);border-radius:8px;padding:8px 10px;font-size:13px;box-shadow:0 2px 8px rgba(0,0,0,.12);white-space:nowrap}
.tip b{display:block;margin-bottom:2px}
details{margin-top:8px}summary{cursor:pointer;color:var(--text-secondary);font-size:14px;min-height:32px}
table{border-collapse:collapse;font-size:13px;margin-top:6px}td,th{padding:4px 8px;border-bottom:1px solid var(--grid);text-align:right}th:first-child,td:first-child{text-align:left}
.empty{color:var(--text-secondary)}
</style></head><body><div class="viz-root">
<h1>Courbes du livre — __TITLE__</h1>
<p class="sub">Généré depuis le canon par <code>canon_courbes.py</code>, en lecture seule. Échelle 1 à 5. Un trou dans une courbe signifie que rien n'est déclaré ni mesuré pour ce chapitre : on ne l'invente pas. La tension attendue de l'arc initiatique-12 est validée (DY-42) ; celle des autres arcs reste une proposition.</p>
<div id="books"></div>
<script>
{
const D=__DATA__;
const S=[['tension','Tension déclarée','var(--series-1)',''],['credo','Credo (intensité max.)','var(--series-2)',''],['notes','Notes des Critiques','var(--series-3)',''],['expected','Tension attendue (arc)','var(--text-secondary)','5 4']];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const root=document.getElementById('books');
D.books.forEach((b,bi)=>{
 const has=k=>b.rows.some(r=>r[k]!=null);const shown=S.filter(s=>has(s[0]));
 let h=`<h2>${esc(b.title)}</h2><p class="sub">${b.rows.length} rang(s)${b.arc?' · arc '+esc(b.arc):''}</p>`;
 if(!b.rows.length){root.insertAdjacentHTML('beforeend',h+'<p class="empty">Aucun rang à tracer.</p>');return}
 h+=`<div class="legend">${shown.map(s=>`<span><i style="border-color:${s[2]};${s[3]?'border-top-style:dashed':''}"></i>${s[1]}</span>`).join('')}</div>`;
 h+=`<div class="fig" id="f${bi}"><svg id="s${bi}" role="img" aria-label="Courbes de ${esc(b.title)}"></svg><div class="tip" id="t${bi}" hidden></div></div>`;
 if(has('wps'))h+=`<h2 style="font-size:16px">Rythme des textes : mots par phrase</h2><div class="fig" id="g${bi}"><svg id="w${bi}" role="img" aria-label="Rythme des textes de ${esc(b.title)}"></svg><div class="tip" id="u${bi}" hidden></div></div>`;
 h+=`<details><summary>Voir le tableau</summary><table><tr><th>Rang</th><th>Étape</th><th>Chapitre</th>${S.map(s=>`<th>${s[1]}</th>`).join('')}<th>Mots par phrase</th></tr>`+
  b.rows.map(r=>`<tr><td>${r.rank}</td><td>${esc(r.step)}</td><td>${esc(r.title)}</td>${S.map(s=>`<td>${r[s[0]]??'—'}</td>`).join('')}<td>${r.wps??'—'}</td></tr>`).join('')+'</table></details>';
 root.insertAdjacentHTML('beforeend',h);
 const draw=()=>{plot(b,bi,'s','t','f',shown,1,5,v=>v);if(has('wps')){const mx=Math.max(...b.rows.map(r=>r.wps||0));plot(b,bi,'w','u','g',[['wps','Mots par phrase','var(--series-1)','']],0,Math.ceil((mx*1.2)/5)*5||10,v=>v)}};
 draw();new ResizeObserver(draw).observe(document.getElementById('f'+bi));
});
function plot(b,bi,sid,tid,fid,series,lo,hi){
 const svg=document.getElementById(sid+bi),tip=document.getElementById(tid+bi),fig=document.getElementById(fid+bi);
 const W=fig.clientWidth||600,H=sid==='s'?260:170,L=34,R=16,T=12,B=30,n=b.rows.length;
 const x=i=>L+(n<2?(W-L-R)/2:i*(W-L-R)/(n-1)),y=v=>T+(hi-v)*(H-T-B)/(hi-lo);
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);
 let g='';const ticks=sid==='s'?[1,2,3,4,5]:[lo,(lo+hi)/2,hi];
 for(const t of ticks)g+=`<line x1="${L}" x2="${W-R}" y1="${y(t)}" y2="${y(t)}" stroke="var(--grid)"/><text x="${L-8}" y="${y(t)+4}" text-anchor="end" font-size="11" fill="var(--text-secondary)">${t}</text>`;
 const every=Math.ceil(n/12);b.rows.forEach((r,i)=>{if(i%every===0)g+=`<text x="${x(i)}" y="${H-10}" text-anchor="middle" font-size="11" fill="var(--text-secondary)">${r.rank}</text>`});
 for(const [k,,c,dash] of series){let d='',pen=false;b.rows.forEach((r,i)=>{if(r[k]==null){pen=false;return}d+=(pen?'L':'M')+x(i)+' '+y(r[k]);pen=true});
  g+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="2" stroke-dasharray="${dash}" stroke-linejoin="round" stroke-linecap="round"/>`;
  b.rows.forEach((r,i)=>{if(r[k]!=null&&!dash)g+=`<circle cx="${x(i)}" cy="${y(r[k])}" r="4.5" fill="${c}" stroke="var(--surface-1)" stroke-width="2"/>`})}
 g+=`<line id="x${sid}${bi}" y1="${T}" y2="${H-B}" stroke="var(--text-secondary)" stroke-width="1" visibility="hidden"/><rect x="${L}" y="0" width="${W-L-R}" height="${H}" fill="transparent" id="h${sid}${bi}"/>`;
 svg.innerHTML=g;const hit=svg.getElementById('h'+sid+bi),cross=svg.getElementById('x'+sid+bi);
 hit.addEventListener('pointermove',e=>{const bx=svg.getBoundingClientRect(),px=(e.clientX-bx.left)*(W/bx.width);const i=Math.max(0,Math.min(n-1,Math.round(n<2?0:(px-L)/((W-L-R)/(n-1)))));const r=b.rows[i];
  cross.setAttribute('x1',x(i));cross.setAttribute('x2',x(i));cross.setAttribute('visibility','visible');
  tip.innerHTML=`<b>Rang ${r.rank}${r.step?' · '+esc(r.step):''}</b>${r.title?esc(r.title)+'<br>':''}`+series.map(([k,l])=>`${l} : ${r[k]??'—'}`).join('<br>');
  tip.hidden=false;const tx=x(i)*bx.width/W;tip.style.left=Math.min(Math.max(tx+12,0),bx.width-tip.offsetWidth)+'px';tip.style.top='8px'});
 hit.addEventListener('pointerleave',()=>{tip.hidden=true;cross.setAttribute('visibility','hidden')});
}
}
</script></div></body></html>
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
    print(f"Courbes écrites : {len(data['books'])} livre(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
