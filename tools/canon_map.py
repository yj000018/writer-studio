"""La carte du canon — vue interactive générée (décision DY du 2026-12-08 : « vue permanente »).

Usage :
  python3 tools/canon_map.py CHEMIN/VERS/canon -o carte.html [--titre "Nom de l'œuvre"]

Produit une page HTML autonome (aucune ressource externe, aucun réseau) : les nœuds rangés
par niveau (L0 à L7), les liens forts (`ws_derives_from`, `depends_on`) et faibles
(`ws_informed_by`), et, au clic sur un nœud, sa fiche et la **simulation de propagation** :
ce qui deviendrait périmé (lien fort, transitif) et ce qui serait à relire (lien faible),
exactement comme `canon_propagate.py`, sans rien écrire.
Une vue : elle se régénère depuis Git, on ne l'édite pas. Code de sortie 1 si le canon est
introuvable ou si un nœud est illisible ou en double.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import LEVEL_ORDER, CanonPathError, iter_nodes, parse_node, split_proposals  # noqa: E402


def _list(value):
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def collect(canon_dir):
    nodes, errors, seen = [], [], set()
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in seen:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        seen.add(fm["ws_id"])
        kept, props = split_proposals(body)
        m = re.search(r"\*\*Décision[^*]*:\*\*\s*(.+)", kept)
        summary = re.sub(r"[*_`]", "", (m.group(1) if m else re.sub(r"^#.*\n", "", kept.strip())).strip())
        nodes.append({
            "id": fm["ws_id"], "title": re.sub(r"^[A-Z0-9-]+\s+—\s+", "", fm.get("title", path.stem)),
            "level": fm.get("ws_level", "?"), "type": fm.get("ws_type", "?"), "status": fm.get("ws_status", "?"),
            "version": str(fm.get("ws_version", "")), "text": summary[:600], "props": len(props),
            "strong": _list(fm.get("ws_derives_from")) + _list(fm.get("depends_on")),
            "weak": _list(fm.get("ws_informed_by")),
        })
    if errors:
        raise ValueError("canon incomplet :\n  " + "\n  ".join(errors))
    return nodes


PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Carte du canon — __TITLE__</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#f7fafc,#08131f);--ink:light-dark(#0e1b2a,#e6eef6);--mute:light-dark(#4d6075,#9fb2c6);--deep:light-dark(#0d3b66,#2f6ea5);--ice:light-dark(#e3eef7,#12273b);--line:light-dark(#b9cbdb,#2a4862);--coral:#e4572e;--gold:light-dark(#a87a10,#e3b54a)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}
header{padding:20px max(4vw,14px) 6px}h1{font:600 26px/1.15 Georgia,serif;margin:0 0 4px}header p{margin:0;color:var(--mute)}
main{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(0,1fr);gap:18px;padding:14px max(4vw,14px) 28px}
@media(max-width:900px){main{grid-template-columns:1fr}}
.g{background:var(--ice);border-radius:12px;padding:10px;overflow-x:auto}svg{display:block}
.n rect{fill:var(--bg);stroke:var(--line);stroke-width:1.2;cursor:pointer}.n text{fill:var(--ink);font:500 12px system-ui;pointer-events:none}.n .k{fill:var(--mute);font-size:10.5px}
.n.sel rect{fill:var(--deep);stroke:var(--deep)}.n.sel text{fill:#fff}.n.hit rect{stroke:var(--coral);stroke-width:2.4}.n.soft rect{stroke:var(--gold);stroke-width:2;stroke-dasharray:5 3}
.n.st rect{fill:light-dark(#fff1ec,#3a1a12)}.n:focus{outline:none}.n:focus rect{stroke-width:3;stroke:var(--deep)}
.e{fill:none;stroke:var(--line);stroke-width:1.2}.e.w{stroke-dasharray:5 4}.e.on{stroke:var(--coral);stroke-width:2.2}.e.w.on{stroke:var(--gold)}
.h{fill:var(--mute);font:600 12px system-ui}.lg{font-size:13px;color:var(--mute);margin-top:8px;display:flex;gap:14px;flex-wrap:wrap}
.lg i{display:inline-block;width:20px;border-top:2.4px solid var(--coral);vertical-align:middle;margin-right:5px}.lg i.w{border-top:2px dashed var(--gold)}
aside{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:16px}aside h2{font:600 21px/1.2 Georgia,serif;margin:6px 0}
.t{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--ice);color:var(--mute);margin-right:5px}
.i{border-top:1px solid var(--line);margin-top:12px;padding-top:10px}.i b{color:var(--coral)}.i em{color:var(--gold);font-style:normal;font-weight:600}.i ul{margin:6px 0 0;padding-left:18px;font-size:14px;color:var(--mute)}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body>
<header><h1>Carte du canon — __TITLE__</h1><p>__COUNT__ nœuds · générée depuis Git par <code>canon_map.py</code>. Clique un nœud pour simuler ce qu'une modification ferait bouger.</p></header>
<main><div class="g"><svg id="g" role="img" aria-label="Graphe du canon"></svg>
<div class="lg"><span><i></i>deviendrait périmé (lien fort)</span><span><i class="w"></i>à relire (lien faible)</span><span>fond rosé : déjà périmé</span></div></div>
<aside id="f" aria-live="polite"></aside></main>
<script>
{
const N=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const by=Object.fromEntries(N.map(n=>[n.id,n])),S={},W={};
for(const n of N){for(const p of n.strong)(S[p]=S[p]||[]).push(n.id);for(const p of n.weak)(W[p]=W[p]||[]).push(n.id)}
function imp(id){const hit=new Set(),st=[id];while(st.length)for(const c of S[st.pop()]||[])if(!hit.has(c)&&c!==id){hit.add(c);st.push(c)}
 const soft=new Set();for(const s of [id,...hit])for(const c of W[s]||[])if(!hit.has(c)&&c!==id)soft.add(c);return{hit,soft}}
const LV=__LEVELS__.filter(l=>N.some(n=>n.level===l));const svg=document.getElementById('g');let sel=N[0]&&N[0].id;
function draw(){const avail=Math.max(svg.parentElement.clientWidth-20,300),cw=Math.max(avail/LV.length,170),W_=cw*LV.length,bw=cw-26,bh=34,gap=9,top=28;
 const pos={};let rows=0;LV.forEach((l,ci)=>{const col=N.filter(n=>n.level===l);rows=Math.max(rows,col.length);col.forEach((n,i)=>pos[n.id]={x:ci*cw+4,y:top+i*(bh+gap)})});
 const H=top+rows*(bh+gap)+8;svg.setAttribute('width',W_);svg.setAttribute('height',H);svg.setAttribute('viewBox',`0 0 ${W_} ${H}`);
 const {hit,soft}=sel?imp(sel):{hit:new Set,soft:new Set},k=Math.floor(bw/7);let e='';
 for(const n of N)for(const [L,c] of [[n.strong,''],[n.weak,' w']])for(const p of L){if(!pos[p])continue;const a=pos[p],b=pos[n.id],x1=a.x+bw,y1=a.y+bh/2,x2=b.x,y2=b.y+bh/2;
  const d=Math.abs(a.x-b.x)<2?`M${x1} ${y1}C${x1+16} ${y1} ${x1+16} ${y2} ${x1} ${y2}`:`M${x1} ${y1}C${(x1+x2)/2} ${y1} ${(x1+x2)/2} ${y2} ${x2} ${y2}`;
  const on=(p===sel||hit.has(p))&&(hit.has(n.id)||soft.has(n.id));e+=`<path class="e${c}${on?' on':''}" d="${d}"/>`}
 const hd=LV.map((l,i)=>`<text class="h" x="${i*cw+4}" y="17">${esc(l)}</text>`).join('');
 const nd=N.map(n=>{const p=pos[n.id],c=(n.id===sel?' sel':hit.has(n.id)?' hit':soft.has(n.id)?' soft':'')+(n.status==='stale'?' st':''),t=n.title.length>k-6?n.title.slice(0,k-7)+'…':n.title;
  return `<g class="n${c}" tabindex="0" role="button" data-id="${esc(n.id)}" aria-label="${esc(n.title)}"><rect x="${p.x}" y="${p.y}" width="${bw}" height="${bh}" rx="7"/><text x="${p.x+8}" y="${p.y+bh/2+4}"><tspan class="k">${esc(n.id.split('-').slice(1).join('-'))}</tspan>  ${esc(t)}</text></g>`}).join('');
 svg.innerHTML=hd+e+nd;card()}
function card(){const f=document.getElementById('f');if(!sel){f.textContent='Canon vide.';return}const n=by[sel],{hit,soft}=imp(sel);
 const li=s=>[...s].map(i=>`<li>${esc(i)} — ${esc(by[i].title)}</li>`).join('');
 f.innerHTML=`<span class="t">${esc(n.id)}</span><span class="t">${esc(n.type)}</span><span class="t">${esc(n.status)}${n.version?' · v'+esc(n.version):''}</span><h2>${esc(n.title)}</h2><p>${esc(n.text)}</p>`+
 (n.props?`<p style="color:var(--mute);font-size:14px">${n.props} proposition(s) non validée(s) gardée(s) à part.</p>`:'')+
 `<div class="i">Si tu modifies ce nœud : <b>${hit.size} périmé(s)</b>, <em>${soft.size} à relire</em>.${hit.size?`<ul>${li(hit)}</ul>`:''}${soft.size?`<ul style="color:var(--gold)">${li(soft)}</ul>`:''}</div>`}
svg.addEventListener('click',ev=>{const g=ev.target.closest('.n');if(g){sel=g.dataset.id;draw()}});
svg.addEventListener('keydown',ev=>{const g=ev.target.closest('.n');if(g&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();sel=g.dataset.id;draw();svg.querySelector(`[data-id="${CSS.escape(sel)}"]`)?.focus()}});
new ResizeObserver(draw).observe(svg.parentElement);
}
</script></body></html>
"""


def render(nodes, title):
    data = json.dumps(nodes, ensure_ascii=False).replace("</", "<\\/")
    return (PAGE.replace("__TITLE__", html.escape(title)).replace("__COUNT__", str(len(nodes)))
            .replace("__LEVELS__", json.dumps(LEVEL_ORDER)).replace("__DATA__", data))


def main(argv):
    if len(argv) < 2 or "-o" not in argv:
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        nodes = collect(argv[1])
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    pathlib.Path(argv[argv.index("-o") + 1]).write_text(render(nodes, title), encoding="utf-8")
    print(f"Carte écrite : {len(nodes)} nœuds.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
