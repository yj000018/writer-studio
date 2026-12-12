import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAllAnswered, useStudio } from '../store';
import { cleanTitle, section, unitsOf } from '../data/canon';
import { openQuestions } from '../lib/maieute';
import { stateOf, unitProgress } from '../lib/progress';
import { routeOf } from '../components/CommandPalette';
import type { Book } from '../data/types';

export function Piloter() {
  const canon = useStudio((s) => s.canon)!;
  const answered = useAllAnswered();
  const traces = useStudio((s) => s.traces);
  const waiting = traces.filter((t) => t.status === 'nouveau');
  const merging = traces.filter((t) => t.status === 'versé');
  const setCtx = useStudio((s) => s.setCtx);
  useEffect(() => setCtx({ view: 'piloter', target: '', targetTitle: '' }), [setCtx]);

  const open = openQuestions(canon, answered);
  const toValidate = canon.agenda.filter((a) => a.kind === 'valider');
  const ready = canon.chapters;
  const firstOpen = open[0] && canon.nodes[open[0].target];
  const firstVal = toValidate[0]?.targets?.[0] && canon.nodes[toValidate[0].targets[0]];
  const date = new Date().toLocaleDateString('fr-CH', { weekday: 'long', day: 'numeric', month: 'long' });

  return (
    <div className="page">
      <header className="between" style={{ alignItems: 'flex-end' }}>
        <div>
          <div className="mute small">{date.charAt(0).toUpperCase() + date.slice(1)}</div>
          <h1 className="h1" style={{ marginTop: 4 }}>Où en est l'œuvre</h1>
        </div>
        <div className="row">
          <Link className="btn" to="/maieute">Répondre à la Maïeute</Link>
          <Link className="btn primary" to="/atelier">Reprendre l'écriture</Link>
        </div>
      </header>

      <section className="card" aria-labelledby="h-next">
        <div className="between">
          <h2 id="h-next" className="h2">À faire ensuite</h2>
          <span className="mute small">Ce qui débloque le plus d'abord</span>
        </div>
        <div className="grid3" style={{ marginTop: 14 }}>
          {open.length > 0 && (
            <Link className="todo-card" to="/maieute">
              <span className="eyebrow" style={{ color: 'var(--coral-text)' }}>Maïeute · {open.length} question{open.length > 1 ? 's' : ''}</span>
              <b style={{ fontSize: 15 }}>Poser ce qui reste ouvert</b>
              <span className="mute small">On commence par {firstOpen ? `« ${cleanTitle(firstOpen.title)} »` : 'le premier nœud ouvert'}.</span>
            </Link>
          )}
          {toValidate.length > 0 && firstVal && (
            <Link className="todo-card" to={routeOf(firstVal)}>
              <span className="eyebrow" style={{ color: 'var(--blue)' }}>Valider · {toValidate.length} proposition{toValidate.length > 1 ? 's' : ''}</span>
              <b style={{ fontSize: 15 }}>Relire les propositions</b>
              <span className="mute small">La première : « {cleanTitle(firstVal.title)} ».</span>
            </Link>
          )}
          {ready.map((c) => (
            <Link key={c.id} className="todo-card" to={`/lire/${c.id}`}>
              <span className="eyebrow" style={{ color: 'var(--green-text)' }}>Prêt · {c.blocks} bloc{c.blocks > 1 ? 's' : ''}</span>
              <b style={{ fontSize: 15 }}>Lire « {c.title} »</b>
              <span className="mute small">Le texte validé du chapitre, dans l'ordre.</span>
            </Link>
          ))}
          {(waiting.length > 0 || merging.length > 0) && (
            <div className="todo-card" role="status">
              <span className="eyebrow" style={{ color: 'var(--blue)' }}>Tes envois · {waiting.length + merging.length}</span>
              <b style={{ fontSize: 15 }}>{waiting.length ? `${waiting.length} en attente de la tâche du soir` : `${merging.length} dans une PR à fusionner`}</b>
              <span className="mute small">{[
                waiting.filter((t) => t.kind === 'validation').length && `${waiting.filter((t) => t.kind === 'validation').length} validation(s)`,
                waiting.filter((t) => t.kind === 'text').length && `${waiting.filter((t) => t.kind === 'text').length} variante(s)`,
                waiting.filter((t) => t.collection === 'reponses').length && `${waiting.filter((t) => t.collection === 'reponses').length} réponse(s)`,
                merging.length && waiting.length && `${merging.length} dans une PR à fusionner`,
              ].filter(Boolean).join(' · ') || 'Ils apparaîtront dans le canon après ta fusion.'}</span>
            </div>
          )}
          {!open.length && !toValidate.length && !ready.length && !waiting.length && !merging.length && <div className="empty">Rien d'urgent. Ouvre l'Atelier pour avancer un bloc.</div>}
        </div>
      </section>

      {canon.books.map((b) => <BookLadder key={b.id} book={b} />)}

      <section className="card" aria-labelledby="h-g">
        <h2 id="h-g" className="h2">Le Gardien</h2>
        <div className="row" style={{ gap: 24, marginTop: 12 }}>
          <span><b style={{ color: canon.counts.errors ? 'var(--coral-text)' : 'var(--green-text)' }}>{canon.counts.errors}</b> erreur{canon.counts.errors > 1 ? 's' : ''} dans le canon</span>
          <span><b style={{ color: 'var(--coral-text)' }}>{canon.counts.warnings}</b> avertissements (sections ouvertes comprises)</span>
          <span><b>{canon.counts.nodes}</b> nœuds</span>
        </div>
      </section>
    </div>
  );
}

export function BookLadder({ book }: { book: Book }) {
  const canon = useStudio((s) => s.canon)!;
  const [view, setView] = useState<'echelle' | 'liege'>('echelle');
  const units = unitsOf(canon, book.id);
  const vol = canon.nodes[book.id];
  return (
    <section className="card" aria-labelledby={`h-${book.id}`}>
      <div className="between" style={{ alignItems: 'flex-start' }}>
        <div style={{ flex: '1 1 360px' }}>
          <h2 id={`h-${book.id}`} style={{ fontSize: 18, fontWeight: 700 }}><Link to={`/livre/${book.id}`} style={{ color: 'inherit' }}>{cleanTitle(book.title)}</Link></h2>
          <p style={{ margin: '6px 0 0', fontFamily: 'var(--serif)', fontSize: 15, color: 'var(--ink-2)' }}>{section(vol, 'Dilemme') || book.dilemma}</p>
        </div>
        <div className="seg" role="tablist" aria-label="Affichage du livre">
          <button type="button" role="tab" aria-selected={view === 'echelle'} onClick={() => setView('echelle')}>Échelle</button>
          <button type="button" role="tab" aria-selected={view === 'liege'} onClick={() => setView('liege')}>Liège</button>
        </div>
      </div>
      {view === 'echelle' ? (
        <>
          <div className="scrollx" style={{ marginTop: 16 }}>
            <table className="ladder">
              <thead><tr><th scope="col">Chapitre</th><th scope="col">Étape de l'arc</th><th scope="col" style={{ width: '42%' }}>Marches 1 → 7</th><th scope="col">État</th></tr></thead>
              <tbody>
                {units.map((u) => {
                  const p = unitProgress(canon, u);
                  const st = stateOf(p, u);
                  return (
                    <tr key={u.id}>
                      <td><Link to={`/atelier/${u.id}`} style={{ color: 'var(--ink)', fontWeight: 500 }}>{u.order} · {cleanTitle(u.title)}</Link></td>
                      <td className="mute">{section(u, 'Étape').replace(/\s*\(rang.*$/, '').replace(/\.$/, '')}</td>
                      <td>
                        <div className="cells" aria-label={`Marches validées jusqu'à ${p.done}${p.proposed ? `, proposée jusqu'à ${p.proposed}` : ''}`}>
                          {[1, 2, 3, 4, 5, 6, 7].map((k) => <span key={k} className={k <= p.done ? 'v' : k <= p.proposed ? 'p' : ''} />)}
                        </div>
                      </td>
                      <td><span className={`tag ${st.cls}`}>{st.label}</span></td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
          <div className="legend" style={{ marginTop: 12 }}>
            <span><i style={{ background: 'var(--blue)' }} />validé</span>
            <span><i style={{ background: 'var(--blue-mid)' }} />proposé</span>
            <span><i style={{ background: 'var(--line)' }} />à faire</span>
          </div>
        </>
      ) : (
        <div className="grid3" style={{ marginTop: 16 }}>
          {units.map((u) => (
            <Link key={u.id} to={`/atelier/${u.id}`} className="todo-card">
              <span className="eyebrow mute">{u.order} · {section(u, 'Étape').split(' (')[0]}</span>
              <b>{cleanTitle(u.title)}</b>
              <span className="small" style={{ color: 'var(--ink-2)' }}>{section(u, 'Leçon')}</span>
              <span className="mute small">{section(u, 'Moment')}</span>
            </Link>
          ))}
        </div>
      )}
    </section>
  );
}

