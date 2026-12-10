import { useEffect } from 'react';
import { Link, useParams } from 'react-router-dom';
import { useStudio } from '../store';
import { cleanTitle, isValid, OPEN } from '../data/canon';
import { Prose } from '../components/Prose';

/** Fiche d'un nœud quelconque du canon (réglages, carnet, vision…). Lecture seule, liens vers le dessus et le dessous. */
export function Noeud() {
  const canon = useStudio((s) => s.canon)!;
  const setCtx = useStudio((s) => s.setCtx);
  const { id = '' } = useParams();
  const n = canon.nodes[id];
  useEffect(() => { setCtx({ view: 'noeud', target: n?.id ?? '', targetTitle: n ? cleanTitle(n.title) : '' }); }, [n, setCtx]);
  if (!n) return <div className="page"><div className="empty">Nœud introuvable : {id}</div></div>;
  const below = Object.values(canon.nodes).filter((x) => x.derives.includes(n.id));
  const link = (x: string) => canon.nodes[x] ? <Link key={x} className="chip" to={`/noeud/${x}`}>{cleanTitle(canon.nodes[x].title)}</Link> : <span key={x} className="chip">{x}</span>;
  return (
    <div className="page">
      <div className="between">
        <h1 className="h1" style={{ fontSize: 24 }}>{cleanTitle(n.title)}</h1>
        <span className={'tag ' + (isValid(n) ? 'ok' : 'prop')}>{isValid(n) ? 'validé' : n.status}</span>
      </div>
      <p className="small mute" style={{ margin: 0 }}><code>{n.id}</code> · {n.type} · niveau {n.level} · v{n.version} · <code>{n.rel}</code></p>
      {n.derives.length > 0 && <div className="row"><span className="small mute">Dérive de</span>{n.derives.map(link)}</div>}
      {below.length > 0 && <div className="row"><span className="small mute">En dessous</span>{below.map((x) => link(x.id))}</div>}
      {n.text && <article className="sheet"><Prose text={n.text} exergue={n.type === 'exergue'} /></article>}
      <div className="fields">
        {n.sections.map((s, i) => (
          <div key={i} className={'field-card' + (OPEN.test(s.t) ? ' open' : '')}>
            <div className="k">{s.l}</div><div className="v">{OPEN.test(s.t) ? <span className="tag todo">à poser</span> : s.t.replace(/`/g, '')}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
