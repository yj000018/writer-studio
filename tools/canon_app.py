"""L'application du studio, étapes A0 + A1 (STUDIO-APP-v1, décision DY-47).

Usage :
  python3 tools/canon_app.py CHEMIN/VERS/canon -o studio.html [--titre "Nom de l'œuvre"] [--web PROPRIÉTAIRE/DÉPÔT]

--web (DY-53, version publiée sur Vercel) : hors de claude.ai, sans base ni Claude, chaque envoi
prépare une issue GitHub sur ce dépôt (titre « [app] … », bloc ```json après `<!-- ws-app -->`) ;
l'auteur la valide lui-même ; `canon_issues.py` la relit pour `canon_inbox.py`.

Une page autonome qui embarque l'export du canon (`canon_export.py`) et réunit les vues :
classeur et tableau de liège (à la manière de Scrivener), carte mentale, niveaux de détail d'un
chapitre (marches 2 à 6), réglages hérités, ordre du jour du Coach, et « Lire » : le texte validé
de chaque chapitre (`canon_chapitre.py`). Lecture seule sur le canon.
A3 : vue Éditeur — un bloc, synonymes et réécriture selon le profil (capacité `sample`), variantes
côte à côte, rapports en marge (échos, fidélité au storyboard, notes, profil effectif) ; une version
proposée va dans `propositions` (jamais une validation).
Maïeute (DY-51) : questions à boutons comme dans le chat — les sections ouvertes du canon, et trois
questions de Claude sur un nœud, recommandation marquée ⭐, réponse libre possible ; chaque réponse
est gardée (collection `reponses`) avec la question, les options et l'heure, puis versée au canon
par `canon_inbox.py` comme décision sourcée.
A1 : un bouton « Il me manque… » dans chaque vue garde la demande (vue, élément, texte) dans la
base de la page (capacité `db`, collection `manques`) ; l'assistant la lit et la construit.
Les réglages proposés sont gardés de même (collection `propositions`) : ce sont des propositions,
jamais des validations.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_export import export  # noqa: E402
from canon_chapitre import build as build_chapitre  # noqa: E402
from canon_lib import iter_nodes, parse_node  # noqa: E402
from canon_lib import CanonPathError  # noqa: E402

PAGE = r"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Writer Studio — __TITLE__</title>
<meta name="claude:search" content="Application du Writer Studio : classeur et tableau de liège à la Scrivener, carte mentale de l'œuvre, niveaux de détail d'un chapitre de la vision au texte, réglages de style hérités par curseurs, ordre du jour, et bouton « Il me manque » pour demander une fonction. Ressemble à un logiciel d'écriture avec un arbre à gauche et des cartes à droite.">
<style>
/* VOICE: atelier calme, outil d'auteur ; IDEA: l'œuvre comme un classeur vivant ; PICTURE: arbre à gauche, liège ou carte au centre ;
   COLOUR and TYPE: bleu d'eau profonde, glace, corail pour l'action ; Georgia pour les titres, système pour l'outil ; LAYOUT: barre de vues, panneau, contenu */
:root{color-scheme:light dark;--bg:light-dark(#f7fafc,#08131f);--ink:light-dark(#0e1b2a,#e6eef6);--mute:light-dark(#4d6075,#9fb2c6);--deep:light-dark(#0d3b66,#2f6ea5);--ice:light-dark(#e3eef7,#12273b);--card:light-dark(#fffdf7,#10202f);--line:light-dark(#c6d6e4,#24405a);--coral:#e4572e;--cork:light-dark(#e9dcc3,#2a2318);--gold:light-dark(#9a6f0c,#e3b54a)}
[hidden]{display:none!important}.ghbox{position:fixed;left:12px;bottom:12px;z-index:30;max-width:min(420px,calc(100vw - 24px));background:var(--card);border:2px solid var(--coral);border-radius:10px;padding:12px;box-shadow:0 6px 24px #0004}.ghbox textarea{width:100%}*{box-sizing:border-box;min-width:0}html,body{margin:0;height:100%}body{display:flex;flex-direction:column;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:Georgia,serif;font-weight:600;line-height:1.15;margin:0}
button{font:inherit;cursor:pointer;color:inherit}button:focus-visible,select:focus-visible,textarea:focus-visible,input:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--coral);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
header{background:var(--deep);color:#eef5fb;padding:10px max(3vw,12px);display:flex;gap:12px;align-items:center;flex-wrap:wrap}
header h1{font-size:20px;flex:1 1 200px}header small{color:#bcd2e6}
nav.tabs{display:flex;gap:4px;flex-wrap:wrap}nav.tabs button{background:transparent;border:1px solid #5e8db8;color:#fff;border-radius:99px;padding:6px 14px;min-height:40px}
nav.tabs button[aria-selected=true]{background:#fff;color:var(--deep);border-color:#fff}
main{flex:1 1 auto;min-height:0}header{flex:0 0 auto}@media(max-width:760px){header{padding:8px 10px}header h1{font-size:17px}header small{display:none}nav.tabs button{padding:4px 10px;min-height:36px;font-size:14px}}
.view{height:100%;display:none}.view.on{display:block}
/* Classeur */
.binder{display:grid;grid-template-columns:minmax(220px,300px) minmax(0,1fr);height:100%}
.tree{border-right:1px solid var(--line);overflow:auto;padding:10px 6px;background:var(--ice)}
.tree ul{list-style:none;margin:0;padding-left:14px}.tree>ul{padding-left:0}
.tree li>div{display:flex;align-items:center;gap:6px;padding:4px 6px;border-radius:6px;cursor:pointer;min-height:34px}
.tree li>div:hover{background:var(--bg)}.tree li>div[aria-current=true]{background:var(--deep);color:#fff}
.tree .tw{width:18px;flex:0 0 18px;text-align:center;color:var(--mute);border:0;background:none;padding:0}
.tree .dot{width:8px;height:8px;border-radius:50%;flex:0 0 8px;background:var(--line)}.dot.validated,.dot.frozen{background:#00b894}.dot.proposed{background:var(--gold)}.dot.stale{background:var(--coral)}
.pane{overflow:auto;padding:16px max(2vw,14px) 40px}
.pane-head{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px}.pane-head h2{font-size:22px;flex:1 1 240px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:99px;overflow:hidden}.seg button{border:0;background:none;padding:6px 14px;min-height:38px}.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.tag{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--ice);color:var(--mute);margin:2px 4px 2px 0}
.tag.validated,.tag.frozen{background:#d6f5ec;color:#00684f}.tag.proposed{background:light-dark(#fff1d6,#3a2c0a);color:var(--gold)}.tag.stale{background:var(--coral);color:#fff}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .tag.validated{background:#0c3a2f;color:#7fe0c4}}
.cork{background:var(--cork);border-radius:14px;padding:14px;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}
.idx{background:var(--card);border-radius:4px;box-shadow:0 2px 6px rgba(0,0,0,.18);padding:10px 12px 12px;border-top:6px solid var(--line);cursor:pointer;text-align:left;border-left:0;border-right:0;border-bottom:0;display:block;width:100%}
.idx.validated,.idx.frozen{border-top-color:#00b894}.idx.proposed{border-top-color:var(--gold)}.idx.stale{border-top-color:var(--coral)}
.idx h3{font-size:16px;margin:4px 0}.idx p{margin:4px 0 0;font-size:13.5px;color:var(--mute);display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.steps{display:flex;gap:2px;margin-top:8px}.steps i{flex:1;height:5px;border-radius:3px;background:var(--line)}.steps i.on{background:var(--coral)}
.doc{max-width:760px}.doc dl{margin:0}.doc dt{font-weight:600;margin-top:12px;color:var(--deep)}:root .doc dt{color:light-dark(#0d3b66,#8fb9e0)}.doc dd{margin:2px 0 0}
.doc .prose{font:17px/1.7 Georgia,serif;margin:14px 0;white-space:pre-wrap}.doc .note{color:var(--mute);font-size:13.5px;border-left:3px solid var(--line);padding-left:10px;margin:10px 0}
.meta{font-size:13px;color:var(--mute);margin-top:18px}
@media(max-width:760px){.binder{grid-template-columns:1fr;grid-template-rows:auto 1fr}.tree{max-height:34vh;border-right:0;border-bottom:1px solid var(--line)}}
/* Carte mentale */
.mm{height:100%;position:relative;overflow:hidden}.mm svg{width:100%;height:100%;display:block;touch-action:none}
.mm .n circle{stroke:var(--bg);stroke-width:2;cursor:pointer}.mm .n text{font:12px system-ui;fill:var(--ink);pointer-events:none}.mm .e{stroke:var(--line);fill:none}
.mm .hint{position:absolute;left:12px;bottom:10px;font-size:13px;color:var(--mute);background:var(--bg);padding:4px 8px;border-radius:8px}
/* Niveaux */
.levels{padding:14px max(2vw,14px) 40px;overflow:auto;height:100%}.levels select,.settings select{min-height:40px;font:inherit;padding:4px 8px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
.cols{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(240px,1fr);gap:12px;overflow-x:auto;margin-top:12px;padding-bottom:8px}
.col{background:var(--ice);border-radius:12px;padding:10px}.col h3{font-size:15px;margin-bottom:8px}.col .idx{margin-bottom:10px;cursor:default}
.col .empty{color:var(--mute);font-size:14px;border:1px dashed var(--line);border-radius:8px;padding:10px}
/* Réglages */
.settings{padding:14px max(2vw,14px) 40px;overflow:auto;height:100%;max-width:900px}
.fx{display:grid;grid-template-columns:minmax(0,1fr) 60px;gap:2px 10px;padding:8px 0;border-bottom:1px solid var(--line)}.fx label{font-weight:600}.fx small{grid-column:1/3;color:var(--mute);font-size:13px}
.fx input{grid-column:1/3;width:100%;accent-color:var(--coral);height:28px}.fx output{text-align:right;font-variant-numeric:tabular-nums}
pre{background:var(--ice);border-radius:10px;padding:12px;font-size:13px;overflow-x:auto}
.btn{min-height:44px;padding:9px 18px;border-radius:10px;border:0;background:var(--coral);color:#fff;font-weight:600}.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
/* Éditeur (A3) */
.editor{height:100%;overflow:auto;padding:14px max(2vw,14px) 90px;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(260px,1fr);gap:16px;align-content:start}
@media(max-width:900px){.editor{grid-template-columns:1fr}}
.editor select{min-height:40px;font:inherit;padding:4px 8px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);max-width:100%}
.editor textarea#ed-text{width:100%;min-height:300px;font:17px/1.7 Georgia,serif;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);margin-top:10px}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.tools .btn{min-height:40px;padding:7px 14px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.chips button{border:1px solid var(--line);background:var(--card);border-radius:99px;padding:5px 12px;min-height:36px}
.side .box{background:var(--ice);border-radius:12px;padding:12px;margin-bottom:12px}.side h3{font-size:15px;margin-bottom:6px}.side ul{margin:0;padding-left:18px;font-size:14px}
.vs{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-top:10px}.vs .v{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px;font:15px/1.6 Georgia,serif;white-space:pre-wrap}
.vs .v h4{font:600 13px system-ui;margin:0 0 6px;color:var(--mute)}
/* Maïeute */
.mai{height:100%;overflow:auto;padding:14px max(2vw,14px) 90px;max-width:860px}
.mai select{min-height:40px;font:inherit;padding:4px 8px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);max-width:100%}
.q{background:var(--ice);border-radius:14px;padding:14px;margin:12px 0}.q h3{font-size:17px;margin-bottom:4px}.q .hdr{font-size:12px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
.opts{display:grid;gap:8px;margin-top:10px}.opt{text-align:left;border:1px solid var(--line);background:var(--card);border-radius:10px;padding:10px 12px;min-height:48px}
.opt b{display:block}.opt span{font-size:13.5px;color:var(--mute)}.opt[aria-pressed=true]{border:2px solid var(--coral);background:light-dark(#fff1ec,#3a1a12)}
.q input[type=text]{width:100%;min-height:44px;font:inherit;padding:8px 10px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);margin-top:8px}
/* Ordre du jour */
.agenda{padding:14px max(2vw,14px) 40px;overflow:auto;height:100%;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;align-content:start}@media(max-width:860px){.agenda{grid-template-columns:1fr}}
.agenda ol{padding-left:22px}.agenda li{margin-bottom:10px}.agenda li ul{color:var(--mute);font-size:14px;padding-left:18px}
.entry{border-left:4px solid var(--line);padding:4px 0 4px 10px;margin:8px 0;font-size:14px}.entry b{display:block;font-size:12px;color:var(--mute)}
/* Il me manque */
.fab{position:fixed;right:16px;bottom:16px;z-index:5;background:var(--coral);color:#fff;border:0;border-radius:99px;padding:12px 18px;min-height:48px;font-weight:600;box-shadow:0 4px 14px rgba(0,0,0,.25)}
dialog{border:1px solid var(--line);border-radius:14px;background:var(--bg);color:var(--ink);max-width:min(560px,92vw);width:100%;padding:18px}
dialog::backdrop{background:rgba(0,0,0,.35)}dialog textarea{width:100%;min-height:120px;font:inherit;padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:10px}.mute{color:var(--mute);font-size:13.5px}
.mine li{font-size:14px;margin:4px 0}
.read{max-width:38em;margin:0 auto;padding:18px 20px 80px;overflow:auto;height:100%;box-sizing:border-box}.read .txt{font-family:Georgia,"Times New Roman",serif;font-size:18px;line-height:1.65}.read .txt p{margin:0 0 .8em}.read .sep{text-align:center;color:var(--mute);letter-spacing:.4em}.read .ex{text-align:center;margin:1.2em 0 1.6em}
</style></head><body>
<header><h1>Writer Studio · __TITLE__ <small>instantané du __GEN__</small></h1>
<nav class="tabs" role="tablist" aria-label="Vues">
<button role="tab" data-v="maieute" aria-selected="false">Maïeute</button>
<button role="tab" data-v="binder" aria-selected="true">Classeur</button>
<button role="tab" data-v="mind" aria-selected="false">Carte mentale</button>
<button role="tab" data-v="levels" aria-selected="false">Niveaux</button>
<button role="tab" data-v="editor" aria-selected="false">Éditeur</button>
<button role="tab" data-v="read" aria-selected="false">Lire</button>
<button role="tab" data-v="settings" aria-selected="false">Réglages</button>
<button role="tab" data-v="agenda" aria-selected="false">Ordre du jour</button>
</nav></header>
<main>
<section class="view on" id="v-binder" role="tabpanel"><div class="binder"><div class="tree" id="tree" aria-label="Classeur de l'œuvre"></div><div class="pane" id="pane" aria-live="polite"></div></div></section>
<section class="view" id="v-mind" role="tabpanel"><div class="mm"><svg id="mm" role="img" aria-label="Carte mentale de l'œuvre"></svg><div class="hint">Clique un nœud pour l'ouvrir dans le classeur · glisse pour déplacer · molette ou pincement pour zoomer</div></div></section>
<section class="view" id="v-levels" role="tabpanel"><div class="levels" id="levels"></div></section>
<section class="view" id="v-maieute" role="tabpanel"><div class="mai" id="mai"></div></section>
<section class="view" id="v-editor" role="tabpanel"><div class="editor" id="editor"></div></section>
<section class="view" id="v-read" role="tabpanel"><div class="read" id="read"></div></section>
<section class="view" id="v-settings" role="tabpanel"><div class="settings" id="settings"></div></section>
<section class="view" id="v-agenda" role="tabpanel"><div class="agenda" id="agenda"></div></section>
</main>
<button class="fab" id="fab" type="button">Il me manque…</button>
<dialog id="dlg" aria-labelledby="dlg-t"><h2 id="dlg-t" style="font-size:20px">Il me manque…</h2>
<p class="mute" id="dlg-ctx"></p>
<label for="dlg-text" class="mute">Ce qui est difficile, ou la fonction qui te manque :</label>
<textarea id="dlg-text" placeholder="Par exemple : trouver vite un synonyme quand je relis un bloc."></textarea>
<div class="row"><button class="btn" id="dlg-send" type="button">Envoyer</button><button class="btn ghost" id="dlg-close" type="button">Fermer</button><span class="mute" id="dlg-msg" aria-live="polite"></span></div>
<h3 style="font-size:15px;margin-top:16px">Mes demandes</h3><ul class="mine" id="mine"><li class="mute">Chargement…</li></ul></dialog>
<script id="canon" type="application/json">__DATA__</script>
<script>
{
const D=JSON.parse(document.getElementById('canon').textContent);
const N=D.nodes;const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const M=D.marches;let cur=null,view='binder',mode='cork';
const ST={validated:'validé',frozen:'figé',proposed:'proposé',stale:'périmé'};
const stat=s=>`<span class="tag ${esc(s)}">${esc(ST[s]||s||'?')}</span>`;
const steps=m=>`<div class="steps" aria-label="Marche ${m||0} sur 7">${M.map((_,i)=>`<i class="${i<m?'on':''}"></i>`).join('')}</div>`;
const ord=id=>parseInt(N[id]?.order)||999;
const PASSIVE=new Set(['carnet','evaluation','settings','mapping_rules']);
/* ---------- l'arbre de l'œuvre ---------- */
function kidsOf(id){return Object.keys(N).filter(k=>N[k].unit===id&&!PASSIVE.has(N[k].type)).sort((a,b)=>(N[a].marche-N[b].marche)||ord(a)-ord(b)||a.localeCompare(b))}
function buildTree(){
 const root={id:'__root',title:D.title,kids:[]};
 const grp=(id,title,ids)=>({id,title,kids:ids.map(i=>({id:i,kids:[]}))});
 const lvl=l=>Object.keys(N).filter(k=>N[k].level===l&&!['volume','unit'].includes(N[k].type)&&!N[k].unit&&!PASSIVE.has(N[k].type)).sort();
 root.kids.push(grp('__L0','Vision (L0)',lvl('L0')));
 root.kids.push(grp('__L1','Méta-œuvre (L1)',lvl('L1')));
 const books=Object.keys(N).filter(k=>N[k].type==='volume').sort((a,b)=>ord(a)-ord(b));
 for(const b of books){
  const units=Object.keys(N).filter(k=>N[k].type==='unit'&&N[k].volume===b).sort((x,y)=>ord(x)-ord(y));
  const bible=Object.keys(N).filter(k=>N[k].level==='L2'&&N[k].type!=='volume'&&N[k].element===N[b].element&&!PASSIVE.has(N[k].type)).sort();
  root.kids.push({id:b,kids:[{id:'__bible_'+b,title:'Bible du livre',kids:bible.map(i=>({id:i,kids:[]}))},...units.map(u=>({id:u,kids:kidsOf(u).map(k=>({id:k,kids:[]}))}))]});
 }
 return root}
const TREE=buildTree();const BYID={};(function walk(n,p){n.parent=p;BYID[n.id]=n;n.kids.forEach(k=>walk(k,n))})(TREE,null);
const titleOf=n=>n.title||N[n.id]?.title||n.id;
const open=new Set(['__root',...TREE.kids.map(k=>k.id)]);
function renderTree(){const li=n=>{const has=n.kids.length,o=open.has(n.id),st=N[n.id]?.status;
  return `<li><div data-id="${esc(n.id)}" tabindex="0" aria-current="${cur===n.id}">${has?`<button class="tw" data-tw="${esc(n.id)}" aria-label="${o?'Replier':'Déplier'}">${o?'▾':'▸'}</button>`:'<span class="tw"></span>'}${st?`<span class="dot ${esc(st)}"></span>`:''}<span>${esc(titleOf(n))}</span></div>${has&&o?`<ul>${n.kids.map(li).join('')}</ul>`:''}</li>`};
 document.getElementById('tree').innerHTML=`<ul>${li(TREE)}</ul>`}
document.getElementById('tree').addEventListener('click',e=>{const t=e.target.closest('[data-tw]');if(t){const id=t.dataset.tw;open.has(id)?open.delete(id):open.add(id);renderTree();return}
 const d=e.target.closest('[data-id]');if(d)select(d.dataset.id)});
document.getElementById('tree').addEventListener('keydown',e=>{const d=e.target.closest('[data-id]');if(d&&(e.key==='Enter'||e.key===' ')){e.preventDefault();select(d.dataset.id)}});
function select(id){cur=id;let p=BYID[id]?.parent;while(p){open.add(p.id);p=p.parent}renderTree();renderPane()}
function synopsis(id){const n=N[id];if(!n)return'';const pick=['Décision','Leçon','Situation','Dilemme','Ce qu\'il est','Question','Moment','Flux','Élément'];
 for(const p of pick){const s=n.sections.find(x=>x.l===p);if(s&&s.t)return s.t}return n.text||n.sections[0]?.t||''}
function card(id){const n=N[id],bn=BYID[id];const t=n?n.title:titleOf(bn);const st=n?.status||'';
 return `<button type="button" class="idx ${esc(st)}" data-open="${esc(id)}"><span class="tag">${esc(n?(n.type+' · '+(n.level||'')):'dossier')}</span>${st?stat(st):''}<h3>${esc(t)}</h3><p>${esc(n?synopsis(id):(bn.kids.length+' élément(s)'))}</p>${n?steps(n.marche):''}</button>`}
function renderPane(){const p=document.getElementById('pane');const bn=BYID[cur]||TREE;const n=N[bn.id];
 const head=`<div class="pane-head"><h2>${esc(n?n.title:titleOf(bn))}</h2>${bn.kids.length&&n?`<div class="seg" role="group" aria-label="Affichage"><button type="button" data-mode="cork" aria-pressed="${mode==='cork'}">Liège</button><button type="button" data-mode="doc" aria-pressed="${mode==='doc'}">Document</button></div>`:''}</div>`;
 if(bn.kids.length&&(!n||mode==='cork')){p.innerHTML=head+(n?docMeta(n):'')+`<div class="cork">${bn.kids.map(k=>card(k.id)).join('')}</div>`;return}
 p.innerHTML=head+docView(n)}
function docMeta(n){return `<p class="mute">${stat(n.status)} ${esc(n.type)} · ${esc(n.level||'')} · marche ${n.marche||0} (${esc(M[(n.marche||1)-1]||'')})${n.version?' · v'+esc(n.version):''}</p>`}
function docView(n){if(!n)return'<p class="mute">Choisis un élément dans le classeur.</p>';
 const secs=n.sections.filter(s=>!/^Source|^Révision|^Revalidation/.test(s.l));
 return `<div class="doc">${docMeta(n)}${n.notes?`<div class="note">${esc(n.notes)}</div>`:''}${n.text?`<div class="prose">${esc(n.text)}</div>`:''}<dl>${secs.map(s=>`<dt>${esc(s.l)}</dt><dd>${esc(s.t)}</dd>`).join('')}</dl>`+
  `<p class="meta">${esc(n.id)} · ${esc(n.rel)}${n.derives.length?' · dérive de '+n.derives.map(esc).join(', '):''}</p>`+
  `<details class="meta"><summary>Sources</summary>${n.sections.filter(s=>/^Source|^Révision|^Revalidation/.test(s.l)).map(s=>`<p>${esc(s.t)}</p>`).join('')||'<p>Aucune.</p>'}</details></div>`}
document.getElementById('pane').addEventListener('click',e=>{const m=e.target.closest('[data-mode]');if(m){mode=m.dataset.mode;renderPane();return}const o=e.target.closest('[data-open]');if(o)select(o.dataset.open)});
/* ---------- carte mentale ---------- */
const mm=document.getElementById('mm');let tf={x:0,y:0,k:1};
function leaves(n){return n.kids.length?n.kids.reduce((a,k)=>a+leaves(k),0):1}
function drawMind(){const W=mm.clientWidth||800,H=mm.clientHeight||600,R=Math.min(W,H)/2-60,depth=4;const nodes=[];
 (function lay(n,a0,a1,d){const a=(a0+a1)/2,r=d*R/depth;nodes.push({n,a,r,d});let s=a0;const tot=leaves(n);if(d<depth)n.kids.forEach(k=>{const w=(a1-a0)*leaves(k)/tot;lay(k,s,s+w,d+1);s+=w})})(TREE,0,2*Math.PI,0);
 const pos=o=>[W/2+Math.cos(o.a)*o.r,H/2+Math.sin(o.a)*o.r];const by=new Map(nodes.map(o=>[o.n,o]));
 const col=o=>{const st=N[o.n.id]?.status;return st==='validated'||st==='frozen'?'#00b894':st==='proposed'?'#e3b54a':st==='stale'?'#e4572e':o.d===0?'#0d3b66':'#7f9bb5'};
 let g=`<g transform="translate(${tf.x} ${tf.y}) scale(${tf.k})">`;
 for(const o of nodes)if(o.n.parent&&by.get(o.n.parent)){const [x1,y1]=pos(by.get(o.n.parent)),[x2,y2]=pos(o);g+=`<path class="e" d="M${x1} ${y1}L${x2} ${y2}"/>`}
 for(const o of nodes){const [x,y]=pos(o),r=o.d===0?16:o.d===1?10:o.d===2?7:5;const lab=titleOf(o.n);const short=lab.length>(o.d<2?26:18)?lab.slice(0,(o.d<2?25:17))+'…':lab;
  const right=Math.cos(o.a)>=0||o.d===0;g+=`<g class="n" data-id="${esc(o.n.id)}" tabindex="0" role="button" aria-label="${esc(lab)}"><circle cx="${x}" cy="${y}" r="${r}" fill="${col(o)}"/><text x="${x+(o.d===0?0:right?r+4:-r-4)}" y="${o.d===0?y+30:y+4}" text-anchor="${o.d===0?'middle':right?'start':'end'}">${esc(short)}</text></g>`}
 mm.innerHTML=g+'</g>'}
let drag=null;
mm.addEventListener('pointerdown',e=>{if(e.target.closest('.n'))return;drag={x:e.clientX-tf.x,y:e.clientY-tf.y};mm.setPointerCapture(e.pointerId)});
mm.addEventListener('pointermove',e=>{if(!drag)return;tf.x=e.clientX-drag.x;tf.y=e.clientY-drag.y;drawMind()});
mm.addEventListener('pointerup',()=>drag=null);
mm.addEventListener('wheel',e=>{e.preventDefault();const k=Math.min(4,Math.max(.4,tf.k*(e.deltaY<0?1.1:.9)));const bx=mm.getBoundingClientRect(),px=e.clientX-bx.left,py=e.clientY-bx.top;tf.x=px-(px-tf.x)*k/tf.k;tf.y=py-(py-tf.y)*k/tf.k;tf.k=k;drawMind()},{passive:false});
mm.addEventListener('click',e=>{const g=e.target.closest('.n');if(g){showView('binder');select(g.dataset.id)}});
mm.addEventListener('keydown',e=>{const g=e.target.closest('.n');if(g&&e.key==='Enter'){showView('binder');select(g.dataset.id)}});
/* ---------- niveaux de détail ---------- */
let lvUnit=Object.keys(N).find(k=>N[k].type==='unit');
function renderLevels(){const el=document.getElementById('levels');const units=Object.keys(N).filter(k=>N[k].type==='unit').sort((a,b)=>(N[a].volume||'').localeCompare(N[b].volume||'')||ord(a)-ord(b));
 if(!units.length){el.innerHTML='<p class="mute">Aucun chapitre pour l\'instant.</p>';return}
 const kids=Object.keys(N).filter(k=>N[k].unit===lvUnit&&!PASSIVE.has(N[k].type));
 const col=(m,label,ids)=>`<div class="col"><h3>${m} · ${esc(label)}</h3>${ids.length?ids.map(i=>{const n=N[i];return `<div class="idx ${esc(n.status)}"><span class="tag">${esc(n.variant_group?'variante':n.type)}</span>${stat(n.status)}<h3>${esc(n.title)}</h3><p style="-webkit-line-clamp:12">${esc(n.text||n.sections.filter(s=>!/^Source|^Révision/.test(s.l)).map(s=>s.l+' : '+s.t).join(' · '))}</p></div>`}).join(''):'<div class="empty">Rien encore à cette marche.</div>'}</div>`;
 el.innerHTML=`<label for="lv-u" class="mute">Chapitre :</label> <select id="lv-u">${units.map(u=>`<option value="${esc(u)}" ${u===lvUnit?'selected':''}>${esc(N[N[u].volume]?.title||'')} · ${esc(N[u].title)}</option>`).join('')}</select>
 <div class="cols">${col(2,M[1],[lvUnit])}${col(3,M[2],kids.filter(k=>N[k].marche===3))}${col(4,M[3],kids.filter(k=>N[k].marche===4))}${col(5,M[4],kids.filter(k=>N[k].marche===5))}${col(6,M[5],kids.filter(k=>N[k].marche===6))}</div>`;
 document.getElementById('lv-u').onchange=e=>{lvUnit=e.target.value;renderLevels()}}
/* ---------- réglages ---------- */
let scope='oeuvre';const draft={};
function inherited(sc){const eff=D.effective[sc]||D.effective.oeuvre||{};return eff}
function renderSettings(){const el=document.getElementById('settings');const opts=['oeuvre',...Object.keys(N).filter(k=>['volume','unit','storyboard_block','text_block'].includes(N[k].type))];
 const eff=inherited(scope);draft[scope]=draft[scope]||{};
 el.innerHTML=`<h2 style="font-size:22px">Réglages hérités</h2><p class="mute">Le profil d'un nœud hérite de l'œuvre, puis du livre, du chapitre et du bloc. Un réglage modifié ici devient une <b>proposition</b> : il n'agit qu'une fois validé.</p>
 <label for="sc" class="mute">Portée :</label> <select id="sc">${opts.map(o=>`<option value="${esc(o)}" ${o===scope?'selected':''}>${esc(o==='oeuvre'?'Toute l\'œuvre':(N[o].type+' · '+N[o].title))}</option>`).join('')}</select>
 <div>${Object.entries(D.effects).map(([k,label])=>{const inh=eff[k];const v=draft[scope][k]??(inh?inh[0]:'');return `<div class="fx"><label for="fx-${k}">${esc(label)}</label><output id="o-${k}">${v===''?'—':v}</output><input type="range" min="0" max="100" step="5" id="fx-${k}" data-k="${k}" value="${v===''?50:v}"><small>${inh?`hérité : ${inh[0]} (de ${esc(inh[1]==='oeuvre'?'l\'œuvre':N[inh[1]]?.title||inh[1])})`:'rien d\'hérité'}${draft[scope][k]!=null?' · <b>modifié</b>':''}</small></div>`}).join('')}</div>
 <div class="row"><button class="btn" id="propose" type="button">Proposer ce réglage</button><button class="btn ghost" id="reset" type="button">Annuler mes changements</button><span class="mute" id="pmsg" aria-live="polite"></span></div><pre id="pnode"></pre>`;
 document.getElementById('sc').onchange=e=>{scope=e.target.value;renderSettings()};
 el.querySelectorAll('input[type=range]').forEach(i=>i.oninput=e=>{draft[scope][e.target.dataset.k]=+e.target.value;document.getElementById('o-'+e.target.dataset.k).textContent=e.target.value;showNode()});
 document.getElementById('reset').onclick=()=>{draft[scope]={};renderSettings()};
 document.getElementById('propose').onclick=propose;showNode()}
function nodeText(){const d=draft[scope]||{};return ['---',`title: "Réglage — ${scope==='oeuvre'?'œuvre':N[scope].title}"`,'ws_id: À_DÉFINIR','ws_type: settings',`ws_scope: ${scope}`,'ws_origin: Y','ws_status: proposed',...Object.entries(d).map(([k,v])=>`fx_${k}: ${v}`),'ws_version: 1','---'].join('\n')}
function showNode(){const d=draft[scope]||{};document.getElementById('pnode').textContent=Object.keys(d).length?nodeText():'Déplace un curseur pour préparer une proposition.'}
/* ---------- ordre du jour ---------- */
function renderAgenda(){const el=document.getElementById('agenda');
 el.innerHTML=`<section><h2 style="font-size:21px;margin-bottom:8px">Ordre du jour du Coach</h2>${D.agenda.length?'<ol>'+D.agenda.map(a=>`<li><b>${esc(a.title)}</b><ul>${a.items.slice(0,6).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></li>`).join('')+'</ol>':'<p class="mute">Rien à trancher.</p>'}</section>
 <section><h2 style="font-size:21px;margin-bottom:8px">Carnet des rôles</h2>${D.notebook.map(g=>`<h3 style="font-size:16px;margin-top:10px">${esc(g.title)}</h3>${g.entries.map(e=>`<div class="entry"><b>${esc(e.role_t)} · ${esc(e.kind)}</b>${esc(e.text)}</div>`).join('')}`).join('')||'<p class="mute">Aucune entrée.</p>'}</section>`}
/* ---------- éditeur (A3) ---------- */
let sample=null,edId=null,edBase='',edCtrl=null;const edDraft={},VAR={};const vlist=id=>(VAR[id]=VAR[id]||[]);
const STOP=new Set('alors aussi autre avant avec avoir bien cela celle celui cette ces chaque comme dans depuis des donc elle elles encore entre être fait faire leur leurs lui mais même moins nous parce pendant peut plus pour quand quel quelle quelque rien sans sera sont sous tout toute tous toutes très une vers vous était étaient avait avaient puis où qui que quoi dont ainsi ici là tant trop peu bientôt jamais toujours déjà enfin'.split(' '));
const fold=w=>w.normalize('NFKD').replace(/[̀-ͯ]/g,'').toLowerCase();
function wordsOf(t){const out=[];let pos=0;for(const m of String(t).matchAll(/[A-Za-zÀ-ÿœæ'’-]+/g)){let w=m[0].toLowerCase().replace(/^[a-z]['’]/,'');if(w.length>=4&&!STOP.has(w))out.push([pos,w]);pos++}return out}
function echoes(t,win=60){const last={},out=[];for(const [p,w] of wordsOf(t)){const k=fold(w);if(k in last&&p-last[k]<=win)out.push([w,p-last[k]]);last[k]=p}return out}
function sourceStory(id){const seen=new Set([id]);const todo=[...(N[id]?.derives||[])];while(todo.length){const p=todo.shift();if(seen.has(p)||!N[p])continue;seen.add(p);if(N[p].type==='storyboard_block')return p;if(['text_block'].includes(N[p].type))todo.push(...N[p].derives)}return null}
function fidelity(t,sid){if(!sid)return[];const roots=new Set(wordsOf(t).map(([,w])=>fold(w).slice(0,5)));const out=[];
 for(const s of N[sid].sections){if(!['Flux','Situation','Contexte','Visage','Métaphore'].includes(s.l))continue;const raw=s.t.replace(/`[^`]*`/g,' ').replace(/\([^()]*\)/g,' ').replace(/\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b/g,' ');
  const key=[...new Set(wordsOf(raw).map(([,w])=>w).filter(w=>w.length>=5))];if(!key.length)continue;const miss=key.filter(w=>!roots.has(fold(w).slice(0,5)));out.push({l:s.l,share:Math.round(100*(key.length-miss.length)/key.length),miss})}return out}
function evalsFor(id){return Object.values(N).filter(n=>n.type==='evaluation'&&n.target===id)}
function profileOf(id){/* réglages validés seulement : un brouillon de curseur n'agit pas (CRITIQUES-v1 §1) */const eff=D.effective[id]||D.effective.oeuvre||{};const out={};for(const [k,label] of Object.entries(D.effects)){if(eff[k])out[label]=eff[k][0]}return out}
function editables(){return Object.keys(N).filter(k=>['text_block','storyboard_block'].includes(N[k].type)).sort((a,b)=>(N[b].marche-N[a].marche)||a.localeCompare(b))}
function edText(){return document.getElementById('ed-text')?.value??''}
function renderEditor(){const el=document.getElementById('editor');const ids=editables();if(!ids.length){el.innerHTML='<p class="mute">Aucun bloc à éditer pour l\'instant.</p>';return}
 if(!edId||!N[edId])edId=ids[0];const n=N[edId];edBase=n.text||n.sections.filter(x=>!/^Source|^Révision/.test(x.l)).map(x=>x.l+' : '+x.t).join('\n\n');
 const cur=edDraft[edId]??edBase;const prof=profileOf(edId);
 el.innerHTML=`<div><label for="ed-sel" class="mute">Bloc :</label> <select id="ed-sel">${ids.map(i=>`<option value="${esc(i)}" ${i===edId?'selected':''}>marche ${N[i].marche} · ${esc(N[i].title)}</option>`).join('')}</select>
 <p class="mute" style="margin:6px 0 0">${stat(n.status)} Les modifications restent ici tant que tu ne les proposes pas ; rien n'est écrit dans le canon sans ta validation.</p>
 <textarea id="ed-text" aria-label="Texte du bloc">${esc(cur)}</textarea>
 <div class="tools"><button class="btn ghost" id="ed-syn" type="button">Synonymes du mot sélectionné</button><button class="btn" id="ed-rw" type="button">Réécrire selon le profil</button><button class="btn ghost" id="ed-keep" type="button">Garder comme variante</button><button class="btn ghost" id="ed-stop" type="button" hidden>Arrêter</button></div>
 <div id="ed-out" aria-live="polite"></div>
 <h3 style="font-size:16px;margin-top:14px">Variantes de cette séance</h3><div class="vs" id="ed-vs"></div>
 <div class="tools"><button class="btn" id="ed-prop" type="button">Proposer la version en cours</button><span class="mute" id="ed-msg" aria-live="polite"></span></div></div>
 <aside class="side" id="ed-side"></aside>`;
 document.getElementById('ed-sel').onchange=e=>{if(edCtrl)edCtrl.abort();edId=e.target.value;renderEditor()};
 const ta=document.getElementById('ed-text');ta.oninput=()=>{edDraft[edId]=ta.value;renderSide()};
 document.getElementById('ed-syn').onclick=synonyms;document.getElementById('ed-rw').onclick=rewrite;
 document.getElementById('ed-keep').onclick=()=>{const v=vlist(edId);v.push({label:'Version '+(v.length+1),text:edText()});renderVariants()};
 document.getElementById('ed-stop').onclick=()=>edCtrl&&edCtrl.abort();document.getElementById('ed-prop').onclick=proposeText;
 renderVariants();renderSide();if(!sample)document.getElementById('ed-out').innerHTML='<p class="mute">Synonymes et réécriture demandent Claude : indisponibles dans cette vue. Les rapports en marge fonctionnent.</p>'}
function renderSide(){const side=document.getElementById('ed-side');if(!side)return;const t=edText();const ec=echoes(t);const sid=sourceStory(edId);const fid=fidelity(t,sid);const ev=evalsFor(edId);const prof=profileOf(edId);
 side.innerHTML=`<div class="box"><h3>Profil de style effectif (validé)</h3>${Object.keys(prof).length?'<ul>'+Object.entries(prof).map(([k,v])=>`<li>${esc(k)} : ${v}</li>`).join('')+'</ul>':'<p class="mute">Aucun réglage validé ici : le ton suit la vision (L0-10).</p>'}</div>
 <div class="box"><h3>Échos (60 mots)</h3>${ec.length?'<ul>'+ec.map(([w,d])=>`<li>« ${esc(w)} » revient après ${d} mots</li>`).join('')+'</ul>':'<p class="mute">Aucun.</p>'}</div>
 <div class="box"><h3>Fidélité au storyboard</h3>${sid?(fid.length?'<ul>'+fid.map(f=>`<li>${f.share<60?'<b>oubli possible</b> — ':''}${esc(f.l)} : ${f.share} %${f.miss.length?' ; manquent : '+f.miss.slice(0,6).map(esc).join(', '):''}</li>`).join('')+'</ul>':'<p class="mute">Rien à comparer.</p>')+`<p class="mute">Source : ${esc(N[sid].title)}</p>`:'<p class="mute">Pas de storyboard source.</p>'}</div>
 <div class="box"><h3>Notes des Critiques</h3>${ev.length?ev.map(e=>'<ul>'+Object.entries(e.sc).map(([k,v])=>`<li>${esc(D.criteria[k]||k)} : ${esc(v)}/5</li>`).join('')+'</ul>').join(''):'<p class="mute">Aucune évaluation.</p>'}</div>`}
function renderVariants(){const vs=document.getElementById('ed-vs');if(!vs)return;const variants=vlist(edId);vs.innerHTML=variants.length?variants.map((v,i)=>`<div class="v"><h4>${esc(v.label)}</h4>${esc(v.text)}<div class="tools"><button class="btn ghost" data-use="${i}" type="button">Reprendre</button></div></div>`).join(''):'<p class="mute">Garde une version, ou réécris, pour comparer côte à côte.</p>';
 vs.querySelectorAll('[data-use]').forEach(b=>b.onclick=()=>{const ta=document.getElementById('ed-text');ta.value=vlist(edId)[+b.dataset.use].text;edDraft[edId]=ta.value;renderSide()})}
function guard(){return "Garde-fous absolus : aucune morale énoncée ; pas de solennité ni de ton de chaire ; aucune consolation facile, la mort n'est ni expliquée ni réparée ; ni jargon spirituel ni majuscules sacrées. N'ajoute aucun événement. Ne cite aucune œuvre existante."}
async function synonyms(){const out=document.getElementById('ed-out');const ta=document.getElementById('ed-text');const a=ta.selectionStart,b=ta.selectionEnd;const w=ta.value.slice(a,b).trim();
 if(!w){out.innerHTML='<p class="mute">Sélectionne d\'abord un mot ou une courte expression dans le texte.</p>';return}if(!sample){out.innerHTML='<p class="mute">Indisponible ici.</p>';return}
 out.innerHTML='<p class="mute">Recherche de synonymes…</p>';const ctxt=ta.value.slice(Math.max(0,a-200),Math.min(ta.value.length,b+200));
 try{const r=await sample.json(`Tu aides un auteur français. Propose 8 remplaçants pour « ${w} » dans ce contexte, du plus simple au plus imagé, adaptés à un récit sobre et poétique (profil : ${JSON.stringify(profileOf(edId))}). Contexte : « ${ctxt} ». Réponds en JSON : {"synonymes":["…"]}.`);
  const list=(r&&Array.isArray(r.synonymes)?r.synonymes:[]).map(String).slice(0,10);
  out.innerHTML=list.length?`<p class="mute">Remplacer « ${esc(w)} » par :</p><div class="chips">${list.map((x,i)=>`<button type="button" data-s="${i}">${esc(x)}</button>`).join('')}</div>`:'<p class="mute">Aucun synonyme reçu.</p>';
  out.querySelectorAll('[data-s]').forEach(btn=>btn.onclick=()=>{const v=list[+btn.dataset.s];ta.setRangeText(v,a,b,'select');edDraft[edId]=ta.value;renderSide();out.innerHTML=`<p class="mute">« ${esc(w)} » → « ${esc(v)} ».</p>`})}
 catch(e){out.innerHTML=`<p class="mute">${e&&e.code==='rate_limited'?'Trop de demandes : réessaie dans un moment.':e&&e.code==='not_granted'?'Claude n\'est pas autorisé ici.':'La recherche a échoué.'}</p>`}}
async function rewrite(){const out=document.getElementById('ed-out');const origin=edId;if(!sample){out.innerHTML='<p class="mute">Indisponible ici.</p>';return}
 const ta=document.getElementById('ed-text');const a=ta.selectionStart,b=ta.selectionEnd;const part=a!==b?ta.value.slice(a,b):ta.value;const sid=sourceStory(edId);
 const story=sid?N[sid].sections.filter(x=>!/^Source|^Révision/.test(x.l)).map(x=>x.l+' : '+x.t).join('\n'):'';
 edCtrl=new AbortController();document.getElementById('ed-stop').hidden=false;out.innerHTML='<div class="vs"><div class="v"><h4>Avant</h4></div><div class="v"><h4>Après</h4><span id="ed-live">…</span></div></div>';out.querySelector('.v').append(document.createTextNode(part));
 try{const r=await sample(`Tu es l'atelier de réécriture d'un studio d'écriture. Réécris en français le passage ci-dessous selon ce profil de style (0 = absent, 100 = très marqué) : ${JSON.stringify(profileOf(edId))}.\n${guard()}\n${story?'Respecte le storyboard dont il dérive :\n'+story+'\n':''}Garde les faits et les personnages. Réponds uniquement par le passage réécrit.\n\nPassage :\n${part}`,{signal:edCtrl.signal,cache:false,onText:({text})=>{const l=document.getElementById('ed-live');if(l)l.textContent=text}});
  const full=a!==b?ta.value.slice(0,a)+r.text+ta.value.slice(b):r.text;const vv=vlist(origin);vv.push({label:'Réécriture '+(vv.length+1),text:full});
  if(origin!==edId)return;renderVariants();
  out.insertAdjacentHTML('beforeend','<p class="mute">Gardée dans les variantes : « Reprendre » pour l\'utiliser.</p>')}
 catch(e){out.innerHTML=`<p class="mute">${edCtrl.signal.aborted?'Réécriture arrêtée.':e&&e.code==='rate_limited'?'Trop de demandes : réessaie dans un moment.':e&&e.code==='not_granted'?'Claude n\'est pas autorisé ici.':'La réécriture a échoué.'}</p>`}
 finally{document.getElementById('ed-stop').hidden=true;edCtrl=null}}
async function proposeText(){const m=document.getElementById('ed-msg');const t=edText();if(t===edBase){m.textContent='Rien de modifié.';return}
 if(!db){m.textContent='Pas de sauvegarde ici : copie le texte dans le chat.';return}
 try{await db.collection('propositions').doc(new Date().toISOString().replace(/[:.]/g,'-')).set({kind:'text',target:edId,text:t,at:new Date().toISOString(),status:'nouveau'});m.textContent=sentMsg('Proposition envoyée : l\'assistant la versera au canon comme variante, à valider.')}
 catch(e){m.textContent='L\'envoi a échoué : copie le texte dans le chat.'}}
(async()=>{try{sample=window.claude?await window.claude.use('sample'):null}catch(e){sample=null}if(view==='editor')renderEditor();if(view==='maieute')renderMai()})();
/* ---------- Maïeute (questions à boutons) ---------- */
const OPEN=/^\s*(non\s+décidée?s?|à\s+décider|à\s+poser)/i;let maiTarget=null,maiQs=[],maiBusy=false,maiChain=true,maiRounds=0,maiPending=null,maiSeq=0;const MAI_HIST=[],MAI_DONE=new Set();const CHAIN_MAX=3;
function openQuestions(){const done=new Set(MAI_HIST.filter(x=>x.section).map(x=>x.target+'|'+x.section));const out=[];for(const n of Object.values(N)){if(PASSIVE.has(n.type))continue;for(const sct of n.sections){if(OPEN.test(sct.t)&&!done.has(n.id+'|'+sct.l))out.push({target:n.id,section:sct.l,question:`${sct.l} — ${n.title} : qu'en décides-tu ?`,header:sct.l,options:[],from:'canon'})}}return out}
function contextOf(id){const n=N[id];if(!n)return'';const up=[...n.derives,n.unit,n.volume].filter(Boolean).map(i=>N[i]).filter(Boolean);
 const show=x=>`[${x.id}] ${x.title} (${x.type}, ${x.status}) : `+x.sections.filter(s=>!/^Source|^Révision|^Revalidation/.test(s.l)).map(s=>s.l+' : '+s.t).join(' | ').slice(0,900);
 const vision=Object.values(N).filter(x=>x.level==='L0').map(x=>x.title+' : '+(x.sections.find(s=>s.l==='Décision')?.t||'')).join(' | ').slice(0,1500);
 return `Vision (L0) : ${vision}\nNœud : ${show(n)}${n.text?'\nTexte : '+n.text.slice(0,800):''}\nAu-dessus : ${up.map(show).join('\n')}`}
function histOf(target){const h=MAI_HIST.filter(x=>x.target===target).slice(-12);return h.length?`\nDéjà répondu dans cette séance (décisions de l'auteur, pas encore versées au canon : tiens-en compte, ne les repose pas, ne les contredis pas) :\n${h.map(x=>`- ${x.question} → ${x.choice}`).join('\n')}`:''}
async function askClaude(target,openOne,next){const r=await sample.json(`Tu es la Maïeute d'un studio d'écriture : tu fais accoucher l'auteur, tu ne décides jamais à sa place. ${openOne?`Prépare UNE question pour décider la section « ${openOne} » du nœud ci-dessous`:next?'L\'auteur vient de répondre : pose les TROIS questions suivantes les plus utiles pour avancer le nœud ci-dessous, en t\'appuyant sur ses réponses (creuser, préciser, ou passer à ce qui reste ouvert) ; si le nœud n\'a plus rien d\'utile à décider, réponds {"questions":[]}':'Pose les TROIS questions les plus utiles pour avancer le nœud ci-dessous'}, chacune avec 2 ou 3 options courtes et distinctes, la première étant ta recommandation. Ne propose rien qui contredise la vision ; jamais de morale énoncée, de solennité ni de consolation facile. Chaque option : un libellé de 1 à 5 mots et une description d'une ligne. Indique pour chaque question la section du nœud qu'elle remplit (son libellé exact) si elle en remplit une, sinon une chaîne vide.\n\n${contextOf(target)}${histOf(target)}\n\nRéponds en JSON : {"questions":[{"header":"…","question":"…","section":"…","options":[{"label":"…","description":"…"}]}]}`);
 return (r&&Array.isArray(r.questions)?r.questions:[]).slice(0,3).map(q=>({target,section:String(q.section||openOne||''),header:String(q.header||'Question').slice(0,24),question:String(q.question||''),options:(Array.isArray(q.options)?q.options:[]).slice(0,4).map(o=>({label:String(o.label||''),description:String(o.description||'')})),from:'claude'})).filter(q=>q.question&&q.options.length)}
function renderMai(){const el=document.getElementById('mai');const nodesList=Object.values(N).filter(n=>!PASSIVE.has(n.type)).sort((a,b)=>(a.level||'').localeCompare(b.level||'')||a.title.localeCompare(b.title));
 if(!maiTarget)maiTarget=(Object.values(N).find(n=>n.type==='unit')||nodesList[0]||{}).id;const open=openQuestions();
 el.innerHTML=`<h2 style="font-size:22px">Maïeute</h2><p class="mute">Comme dans le chat : trois questions à la fois, la recommandation marquée ⭐, un clic pour répondre ou ta propre réponse. Tes réponses sont gardées avec la question et l'heure ; elles entrent au canon comme décisions sourcées (ta réponse fait foi), au plus tard à la tâche du soir.</p>
 ${open.length?`<h3 style="font-size:16px;margin-top:14px">Ce qui reste ouvert dans le canon</h3>${open.map((q,i)=>`<div class="q"><div class="hdr">${esc(q.header)}</div><h3>${esc(q.question)}</h3><div class="row"><button class="btn ghost" type="button" data-prep="${i}">Proposer des réponses</button></div></div>`).join('')}`:''}
 <h3 style="font-size:16px;margin-top:18px">Avancer un nœud</h3><label for="mai-sel" class="mute">Nœud :</label> <select id="mai-sel">${nodesList.map(n=>`<option value="${esc(n.id)}" ${n.id===maiTarget?'selected':''}>${esc((n.level||'')+' · '+n.title)}</option>`).join('')}</select>
 <div class="row"><button class="btn" id="mai-ask" type="button" ${maiBusy?'disabled':''}>Trois questions sur ce nœud</button><span class="mute" id="mai-msg" aria-live="polite">${sample?'':'Les questions de Claude sont indisponibles dans cette vue ; les questions ouvertes du canon restent, à remplir en texte libre.'}</span></div>
 <div id="mai-qs"></div><div class="row" id="mai-send-row" hidden><button class="btn" id="mai-send" type="button">Envoyer mes réponses</button><label class="mute"><input type="checkbox" id="mai-chain" ${maiChain?'checked':''} ${sample?'':'disabled'}> Enchaîner trois nouvelles questions</label><span class="mute" id="mai-sent" aria-live="polite"></span></div>
 <div id="mai-next"></div><div id="mai-hist"></div>`;
 document.getElementById('mai-chain').onchange=e=>{maiChain=e.target.checked};renderHist();if(maiPending)(maiPending.kind==='pause'?offerPause:offerNext)(maiPending.target);
 document.getElementById('mai-sel').onchange=e=>{maiTarget=e.target.value};
 document.getElementById('mai-ask').onclick=async()=>{if(!sample){return}const my=++maiSeq;maiRounds=0;maiPending=null;const nb=document.getElementById('mai-next');if(nb)nb.innerHTML='';maiBusy=true;const m=document.getElementById('mai-msg');m.textContent='La Maïeute prépare ses questions…';document.getElementById('mai-ask').disabled=true;
  try{const got=await askClaude(maiTarget,null);if(my===maiSeq){maiQs=got;maiRounds=maiQs.length?1:0;m.textContent=maiQs.length?'':'Aucune question reçue.'}}catch(e){m.textContent=e&&e.code==='rate_limited'?'Trop de demandes : réessaie dans un moment.':'La Maïeute n\'a pas répondu.'}maiBusy=false;document.getElementById('mai-ask').disabled=false;renderQs()};
 el.querySelectorAll('[data-prep]').forEach(b=>b.onclick=async()=>{const q=open[+b.dataset.prep];const my=++maiSeq;maiRounds=0;maiPending=null;const nb=document.getElementById('mai-next');if(nb)nb.innerHTML='';if(!sample){maiQs=[{...q,options:[]}];renderQs();return}b.disabled=true;b.textContent='Préparation…';
  try{const got=await askClaude(q.target,q.section);if(my!==maiSeq)return;maiQs=got.length?got:[{...q,options:[]}];maiRounds=got.length?1:0}catch(e){if(my!==maiSeq)return;maiQs=[{...q,options:[]}]}renderQs();document.getElementById('mai-qs').scrollIntoView({behavior:'smooth'})});
 renderQs()}
function nextNode(cur){const seen=new Set([cur,...MAI_DONE]);
 for(const a of D.agenda)for(const id of (a.targets||[]))if(N[id]&&!seen.has(id)&&!PASSIVE.has(N[id].type))return id
 for(const q of openQuestions())if(!seen.has(q.target))return q.target;return null}
async function chainAsk(target,next,m){const ask=document.getElementById('mai-ask');maiBusy=true;maiTarget=target;const sel=document.getElementById('mai-sel');if(sel)sel.value=target;if(ask)ask.disabled=true;
 const my=++maiSeq;maiPending=null;const box=document.getElementById('mai-next');if(box)box.innerHTML='';const tail=' La Maïeute prépare les trois suivantes…';m.textContent=(m.textContent||'')+tail;
 try{const got=await askClaude(target,null,next);m.textContent=m.textContent.replace(tail,'');if(my===maiSeq){if(got.length){maiQs=got;maiRounds++}else{MAI_DONE.add(target);offerNext(target)}}}
 catch(err){if(my===maiSeq)m.textContent=m.textContent.replace(tail,' La Maïeute n\'a pas répondu ; « Trois questions sur ce nœud » pour relancer.')}
 maiBusy=false;if(ask)ask.disabled=false;renderQs()}
function offerNext(cur){maiPending={kind:'next',target:cur};const box=document.getElementById('mai-next');if(!box)return;const nn=nextNode(cur);
 box.innerHTML=`<div class="q"><h3>Plus rien d'utile à demander sur « ${esc(N[cur]?.title||cur)} ».</h3>${nn?`<div class="row"><button class="btn" type="button" id="mai-go">⭐ Passer à « ${esc(N[nn].title)} »</button><button class="btn ghost" type="button" id="mai-stop">M'arrêter là</button></div>`:'<p class="mute">Rien d\'autre d\'ouvert dans l\'ordre du jour.</p>'}</div>`;
 if(nn){document.getElementById('mai-go').onclick=()=>{maiPending=null;maiRounds=0;chainAsk(nn,false,document.getElementById('mai-sent'))};document.getElementById('mai-stop').onclick=()=>{maiPending=null;box.innerHTML=''}}}
function offerPause(target){maiPending={kind:'pause',target};const box=document.getElementById('mai-next');if(!box)return;
 box.innerHTML=`<div class="q"><h3>${CHAIN_MAX} séries d'affilée sur ce nœud. On continue ?</h3><div class="row"><button class="btn" type="button" id="mai-more">⭐ Continuer (3 questions)</button><button class="btn ghost" type="button" id="mai-stop">Faire une pause</button></div></div>`;
 document.getElementById('mai-more').onclick=()=>{maiPending=null;maiRounds=0;chainAsk(target,true,document.getElementById('mai-sent'))};document.getElementById('mai-stop').onclick=()=>{maiPending=null;box.innerHTML=''}}
function renderHist(){const el=document.getElementById('mai-hist');if(!el)return;el.innerHTML=MAI_HIST.length?`<h3 style="font-size:16px;margin-top:18px">Fil de la séance (${MAI_HIST.length})</h3><ol class="mute">${MAI_HIST.map(x=>`<li><b>${esc(x.question)}</b> → ${esc(x.choice)} <span>(${esc(N[x.target]?.title||x.target)})</span></li>`).join('')}</ol>`:''}
function renderQs(){const box=document.getElementById('mai-qs');if(!box)return;box.innerHTML=maiQs.map((q,i)=>`<div class="q" data-q="${i}"><div class="hdr">${esc(q.header)} · ${esc(N[q.target]?.title||q.target)}${q.section?' · section '+esc(q.section):''}</div><h3>${esc(q.question)}</h3>
 <div class="opts">${q.options.map((o,j)=>`<button type="button" class="opt" data-o="${j}" aria-pressed="${q.choice===j}"><b>${j===0?'⭐ ':''}${esc(o.label)}</b><span>${esc(o.description)}</span></button>`).join('')}</div>
 <input type="text" data-free="${i}" placeholder="Ta propre réponse (facultatif)" value="${esc(q.free||'')}"></div>`).join('');
 box.querySelectorAll('.q').forEach(d=>{const q=maiQs[+d.dataset.q];d.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{q.choice=+b.dataset.o;q.free='';renderQs()});d.querySelector('[data-free]').oninput=e=>{q.free=e.target.value;if(q.free)q.choice=null;d.querySelectorAll('.opt').forEach(b=>b.setAttribute('aria-pressed','false'))}});
 document.getElementById('mai-send-row').hidden=!maiQs.length}
document.addEventListener('click',async e=>{if(e.target.id!=='mai-send')return;const m=document.getElementById('mai-sent');const ans=maiQs.filter(q=>q.free||q.choice!=null);
 if(!ans.length){m.textContent='Choisis au moins une réponse.';return}if(!db){m.textContent='Pas de sauvegarde ici : recopie tes réponses dans le chat.';return}
 let ok=0;for(const q of ans){const label=q.free?q.free:(q.choice===0?'⭐ ':'')+q.options[q.choice].label;const desc=q.free?'':q.options[q.choice].description;
  try{await db.collection('reponses').doc(new Date().toISOString().replace(/[:.]/g,'-')+'-'+Math.random().toString(36).slice(2,7)).set({target:q.target,section:q.section||'',question:q.question,options:q.options.map((o,j)=>(j===0?'⭐ ':'')+o.label),choice:q.free?q.free:(label+(desc?' : '+desc:'')),free:!!q.free,from:q.from,at:new Date().toISOString(),status:'nouveau'});q.sent=true;ok++;MAI_HIST.push({target:q.target,section:q.section||'',question:q.question,choice:q.free?q.free:(label+(desc?' : '+desc:''))})}catch(err){q.sent=false}}
 const failed=ans.filter(q=>!q.sent).length;maiQs=maiQs.filter(q=>!q.sent);renderQs();
 m.textContent=failed?`${ok} réponse(s) envoyée(s) ; ${failed} n'ont pas pu l'être et restent affichées : réessaie, ou recopie-les dans le chat.`:sentMsg(`${ok} réponse(s) envoyée(s). Elles entreront au canon, sourcées et datées.`);renderHist();
 const next=ans.filter(q=>q.sent).map(q=>q.target).pop();
 if(ok&&!failed&&maiChain&&sample&&next&&!maiBusy){if(maiRounds>=CHAIN_MAX){maiQs=[];renderQs();offerPause(next)}else await chainAsk(next,true,m)}});
/* ---------- Lire (M-11, DY-66) : le texte validé d'un chapitre, assemblé par canon_chapitre.py ---------- */
let rdId=null;
function mdRead(md){let first=true;return md.split(/\n\s*\n/).map(b=>b.trim()).filter(Boolean).map(b=>{
 if(b.startsWith('# '))return '';if(b==='* * *')return '<p class="sep">* * *</p>';if(b.startsWith('> '))return `<p class="mute">${esc(b.slice(2))}</p>`;
 const h=esc(b).replace(/\*(.+?)\*/g,'<em>$1</em>').replace(/\n/g,'<br>');const ex=first&&/^\*.*\*$/.test(b);first=false;return `<p${ex?' class="ex"':''}>${h}</p>`}).join('')}
function renderRead(){const el=document.getElementById('read');const ch=D.chapters||[];
 if(!ch.length){el.innerHTML='<p class="mute">Aucun chapitre n\'a encore de texte validé (marches 5 ou 6).</p>';return}
 if(!rdId||!ch.some(c=>c.id===rdId))rdId=ch[0].id;const c=ch.find(x=>x.id===rdId);
 el.innerHTML=`<div class="row"><label class="mute" for="rd-sel">Chapitre</label><select id="rd-sel">${ch.map(x=>`<option value="${esc(x.id)}"${x.id===rdId?' selected':''}>${esc(x.title)}</option>`).join('')}</select><span class="mute">${c.blocks} bloc(s) · seul le texte validé</span></div><h2>${esc(c.title)}</h2><div class="txt">${mdRead(c.md)}</div>`;
 document.getElementById('rd-sel').onchange=e=>{rdId=e.target.value;renderRead()}}
/* ---------- vues ---------- */
function showView(v){view=v;document.querySelectorAll('nav.tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.v===v));document.querySelectorAll('.view').forEach(s=>s.classList.toggle('on',s.id==='v-'+v));
 if(v==='mind')drawMind();if(v==='levels')renderLevels();if(v==='settings')renderSettings();if(v==='editor')renderEditor();if(v==='maieute')renderMai();if(v==='agenda')renderAgenda();if(v==='read')renderRead()}
document.querySelector('nav.tabs').addEventListener('click',e=>{const b=e.target.closest('button');if(b)showView(b.dataset.v)});
new ResizeObserver(()=>{if(view==='mind')drawMind()}).observe(mm);
renderTree();renderPane();
/* ---------- Hors claude.ai (Vercel, DY-53) : chaque envoi prépare une issue GitHub que l'auteur valide ---------- */
const WEB_REPO='__WEB__';let WEB_ON=false,PEND=[],outT=null;const URLMAX=7000;
const sentMsg=t=>WEB_ON?'Préparé, pas encore envoyé : clique « Créer l\'issue » en bas de l\'écran, puis valide-la sur GitHub.':t;
function issueShim(){const coll=n=>({doc:id=>({set:async data=>{PEND.push({collection:n,id,data:JSON.parse(JSON.stringify(data))});clearTimeout(outT);outT=setTimeout(showIssues,0)}}),orderBy:()=>({limit:()=>({get:async()=>({docs:[]})})})});return {collection:coll}}
function issueUrl(items){const kinds=[...new Set(items.map(x=>x.collection))].join(', ');const title=`[app] ${items.length} envoi(s) : ${kinds}`;
 const lines=items.map(x=>{const d=x.data;return `- ${x.collection} · ${d.target||d.scope||d.view||''} · ${String(d.text||d.choice||d.kind||'').slice(0,120).replace(/\s+/g,' ')}`}).join('\n');
 const body=`Envoi depuis l'application Writer Studio (instantané du ${D.generated}).\n\n${lines}\n\n<!-- ws-app -->\n\`\`\`json\n${JSON.stringify(items,null,1)}\n\`\`\`\n`;
 return {title,body,url:`https://github.com/${WEB_REPO}/issues/new?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`}}
function showIssues(){const items=PEND.slice();let box=document.getElementById('gh');if(!items.length){if(box)box.remove();return}const groups=[];let g=[];
 for(const x of items){const t=[...g,x];if(g.length&&issueUrl(t).url.length>URLMAX){groups.push(g);g=[x]}else g=t}if(g.length)groups.push(g);
 if(!box){box=document.createElement('div');box.id='gh';box.className='ghbox';box.setAttribute('role','status')}(document.querySelector('dialog[open]')||document.body).appendChild(box);
 box.innerHTML=`<b>À envoyer sur GitHub</b>`+groups.map((gr,i)=>{const it=issueUrl(gr);return it.url.length<=URLMAX
  ?`<p><a class="btn" data-g="${i}" href="${esc(it.url)}" target="_blank" rel="noopener">Créer l'issue${groups.length>1?' '+(i+1):''} (${gr.length} envoi(s))</a></p>`
  :`<p class="mute">Envoi trop long pour un lien : copie le bloc, puis colle-le dans l'issue.</p><textarea readonly rows="4" data-big="${i}">${esc(it.body)}</textarea><p><a class="btn" data-g="${i}" href="https://github.com/${WEB_REPO}/issues/new?title=${encodeURIComponent(it.title)}" target="_blank" rel="noopener">Ouvrir l'issue vide</a></p>`}).join('')
  +`<p class="mute">Envois en attente : ${items.length}. Ils restent ici jusqu'à ce que tu ouvres leur issue. Seules tes issues sont lues, chaque soir ; la PR qui les verse au canon les ferme à la fusion.</p><button type="button" class="btn" id="gh-close">Masquer</button>`;
 box.hidden=false;document.getElementById('gh-close').onclick=()=>{box.hidden=true};
 box.querySelectorAll('[data-g]').forEach(a=>a.onclick=()=>{const done=new Set(groups[+a.dataset.g]);PEND=PEND.filter(x=>!done.has(x));setTimeout(showIssues,0)})}
window.addEventListener('beforeunload',e=>{if(PEND.length){e.preventDefault();e.returnValue=''}});
/* ---------- A1 : « Il me manque… » et propositions (db) ---------- */
let db=null,uid=null;const VIEWNAME={maieute:'Maïeute',editor:'Éditeur',read:'Lire',binder:'Classeur',mind:'Carte mentale',levels:'Niveaux',settings:'Réglages',agenda:'Ordre du jour'};
const dlg=document.getElementById('dlg'),msg=document.getElementById('dlg-msg');
function ctx(){const target=view==='levels'?lvUnit:view==='settings'?scope:view==='editor'?edId:view==='read'?rdId:cur;return {view,target:target||'',targetTitle:target&&N[target]?N[target].title:(target||'')}}
document.getElementById('fab').onclick=()=>{const c=ctx();document.getElementById('dlg-ctx').textContent=`Vue : ${VIEWNAME[c.view]}${c.targetTitle?' · élément : '+c.targetTitle:''}`;msg.textContent=db?'':'La sauvegarde n\'est pas disponible dans cette vue : copie ton texte dans le chat.';dlg.showModal();loadMine()};
document.getElementById('dlg-close').onclick=()=>dlg.close();
dlg.addEventListener('close',()=>{const g=document.getElementById('gh');if(g&&dlg.contains(g))document.body.appendChild(g)});
document.getElementById('dlg-send').onclick=async()=>{const t=document.getElementById('dlg-text').value.trim();if(!t){msg.textContent='Écris d\'abord ce qui manque.';return}
 if(!db){msg.textContent='Pas de sauvegarde ici : copie ton texte dans le chat.';return}
 const c=ctx();const id=new Date().toISOString().replace(/[:.]/g,'-');
 try{await db.collection('manques').doc(id).set({...c,text:t,at:new Date().toISOString(),status:'nouveau',snapshot:D.generated});document.getElementById('dlg-text').value='';msg.textContent=sentMsg('Envoyé. L\'assistant le lira et l\'ajoutera au journal des manques.');loadMine()}
 catch(e){msg.textContent='L\'envoi a échoué : copie ton texte dans le chat.'}};
async function loadMine(){const ul=document.getElementById('mine');if(WEB_ON){ul.innerHTML=`<li><a href="https://github.com/${WEB_REPO}/issues?q=is%3Aissue+%5Bapp%5D+in%3Atitle" target="_blank" rel="noopener">Tes envois sur GitHub</a></li>`;return}if(!db){ul.innerHTML='<li class="mute">Indisponible ici.</li>';return}
 try{const snap=await db.collection('manques').orderBy('at','desc').limit(20).get();ul.innerHTML=snap.docs.length?snap.docs.map(d=>{const x=d.data();return `<li><span class="tag">${esc(x.status)}</span>${esc(x.text)} <span class="mute">(${esc(VIEWNAME[x.view]||x.view)})</span></li>`}).join(''):'<li class="mute">Aucune demande pour l\'instant.</li>'}
 catch(e){ul.innerHTML='<li class="mute">Lecture impossible pour l\'instant.</li>'}}
async function propose(){const pm=document.getElementById('pmsg');const d=draft[scope]||{};if(!Object.keys(d).length){pm.textContent='Rien de modifié.';return}
 if(!db){pm.textContent='Pas de sauvegarde ici : copie le bloc ci-dessous dans le chat.';return}
 try{await db.collection('propositions').doc(new Date().toISOString().replace(/[:.]/g,'-')).set({kind:'settings',scope,fx:d,node:nodeText(),at:new Date().toISOString(),status:'nouveau'});pm.textContent=sentMsg('Proposition envoyée : l\'assistant la versera au canon, à valider.')}
 catch(e){pm.textContent='L\'envoi a échoué : copie le bloc ci-dessous dans le chat.'}}
(async()=>{try{db=window.claude?await window.claude.use('db'):null}catch(e){db=null}if(!window.claude&&WEB_REPO){db=issueShim();WEB_ON=true}})();
}
</script></body></html>
"""


def chapters(canon_dir):
    """Chapitres à lire (vue « Lire ») : texte validé assemblé par canon_chapitre.py, unités sans texte omises."""
    out = []
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if err or fm.get("ws_type") != "unit":
            continue
        md, n = build_chapitre(canon_dir, fm["ws_id"])
        if n:
            out.append({"id": fm["ws_id"], "title": md.splitlines()[0].lstrip("# ").strip(), "md": md, "blocks": n})
    return out


def main(argv):
    if len(argv) < 2 or "-o" not in argv:
        print(__doc__)
        return 2
    title = argv[argv.index("--titre") + 1] if "--titre" in argv else pathlib.Path(argv[1]).resolve().parent.name
    try:
        data = export(argv[1], title)
        data["chapters"] = chapters(argv[1])
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    web = argv[argv.index("--web") + 1] if "--web" in argv else ""
    if web and not re.fullmatch(r"[\w.-]+/[\w.-]+", web):
        print(f"ERREUR : --web attend PROPRIÉTAIRE/DÉPÔT, pas « {web} »")
        return 1
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    page = PAGE.replace("__TITLE__", title.replace("<", "&lt;")).replace("__GEN__", data["generated"]).replace("__WEB__", web).replace("__DATA__", payload)
    pathlib.Path(argv[argv.index("-o") + 1]).write_text(page, encoding="utf-8")
    print(f"Application écrite : {len(data['nodes'])} nœuds.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
