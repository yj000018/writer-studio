import { useEffect, useMemo, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useAllAnswered, useStudio } from '../store';
import { CHAIN_MAX, openQuestions, parseAsk, promptFor, type Question } from '../lib/maieute';
import { reponse } from '../lib/envois';
import { cleanTitle } from '../data/canon';
import { Icon } from '../components/Icon';

/** Maïeute : une question par écran, pensée pour le pouce (STUDIO-APP-v2 §5.3). */
export function Maieute() {
  const canon = useStudio((s) => s.canon)!;
  const backend = useStudio((s) => s.backend);
  const allAnswered = useAllAnswered();
  const sendEnvoi = useStudio((s) => s.send);
  const tracesReady = useStudio((s) => s.tracesReady);
  const answer = useStudio((s) => s.answer);
  const setCtx = useStudio((s) => s.setCtx);
  const [params] = useSearchParams();
  const cible = params.get('cible');

  const all = useMemo(() => openQuestions(canon, allAnswered), [canon, allAnswered]);
  const queue = useMemo(() => (cible ? [...all.filter((q) => q.target === cible), ...all.filter((q) => q.target !== cible)] : all), [all, cible]);
  const total = useMemo(() => openQuestions(canon, []).length, [canon]);
  const base = queue[0];

  const [q, setQ] = useState<Question | null>(null);
  const [loading, setLoading] = useState(false);
  const [pick, setPick] = useState<number | null>(null);
  const [free, setFree] = useState('');
  const [streak, setStreak] = useState(0);
  const [paused, setPaused] = useState(false);
  const [note, setNote] = useState('');

  useEffect(() => {
    setPick(null); setFree(''); setQ(base ?? null);
    if (!base) { setCtx({ view: 'maieute', target: '', targetTitle: '' }); return; }
    setCtx({ view: 'maieute', target: base.target, targetTitle: cleanTitle(canon.nodes[base.target]?.title ?? base.target) });
    if (!backend?.ai) return;
    // L'historique des réponses passées fait partie du contexte : on attend qu'il soit chargé avant de demander la question.
    if (!tracesReady) { setLoading(true); return; }
    let live = true;
    setLoading(true);
    backend.ai.json(promptFor(canon, allAnswered, base))
      .then((r) => { if (live) setQ(parseAsk(r, base) ?? base); })
      .catch(() => { if (live) setQ(base); })
      .finally(() => { if (live) setLoading(false); });
    return () => { live = false; };
  }, [base?.target, base?.section, backend, tracesReady]); // eslint-disable-line react-hooks/exhaustive-deps

  const send = async () => {
    if (!q || !backend || (pick === null && !free.trim())) return;
    const e = reponse({ target: q.target, section: q.section, question: q.question, options: q.options, from: q.from }, pick, free.trim());
    try {
      await sendEnvoi(e, 'Réponse envoyée.');
      answer({ target: q.target, section: q.section, question: q.question, choice: pick !== null ? q.options[pick].label + (free.trim() ? ` — ${free.trim()}` : '') : free.trim() });
      const n = streak + 1; setStreak(n); if (n % CHAIN_MAX === 0) setPaused(true); setNote(backend.sentNote);
    } catch { setNote("L'envoi a échoué : réponds dans le chat."); }
  };

  const done = total - all.length;
  const node = q ? canon.nodes[q.target] : undefined;

  return (
    <div className="mai">
      <header>
        <Link to="/" className="btn sm" aria-label="Quitter la Maïeute"><Icon name="close" size={16} /></Link>
        <div style={{ flex: 1, minWidth: 0 }}>
          <b style={{ fontSize: 14 }}>Maïeute</b>
          <div className="small mute">{all.length ? `${done + 1} sur ${total} · ${all.length} ouverte${all.length > 1 ? 's' : ''}` : 'Tout est posé'}</div>
        </div>
      </header>
      <div className="progress" aria-hidden="true"><b style={{ width: `${total ? (done / total) * 100 : 100}%` }} /></div>

      {paused ? (
        <main>
          <p className="q">Pause. {streak} réponses envoyées.</p>
          <p className="mute">{note}</p>
          <p>Elles arrivent au canon en proposition : rien n'est validé sans toi. Tu continues ?</p>
          <footer>
            <Link to="/" className="btn" style={{ flex: 1 }}>Revenir à Piloter</Link>
            <button type="button" className="btn primary" style={{ flex: 1 }} onClick={() => setPaused(false)}>Continuer</button>
          </footer>
        </main>
      ) : !q ? (
        <main>
          <p className="q">Aucune section à poser.</p>
          <p className="mute">Toutes les sections ouvertes ont une réponse dans cette séance, ou le canon n'en a plus.</p>
          <footer><Link to="/" className="btn primary" style={{ flex: 1 }}>Revenir à Piloter</Link></footer>
        </main>
      ) : (
        <main>
          <span className="eyebrow">{q.section} · {node ? cleanTitle(node.title) : q.target}</span>
          <p className="q" aria-live="polite">{loading ? 'La Maïeute prépare la question…' : q.question}</p>
          {!loading && (
            <div role="radiogroup" aria-label="Options" style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {q.options.map((o, i) => (
                <button key={i} type="button" role="radio" aria-checked={pick === i} className="choice" onClick={() => setPick(pick === i ? null : i)}>
                  <b>{i === 0 && q.from === 'claude' ? '⭐ ' : ''}{o.label}</b>{o.description && <span>{o.description}</span>}
                </button>
              ))}
            </div>
          )}
          <label htmlFor="free" className="small mute">{q.options.length ? 'Ou dans tes mots (s\'ajoute à ton choix)' : 'Ta réponse'}</label>
          <textarea id="free" className="field" rows={3} value={free} onChange={(e) => setFree(e.target.value)} />
          {note && <p className="small mute" aria-live="polite">{note}</p>}
          <footer>
            <button type="button" className="btn" style={{ flex: 1 }} onClick={() => answer({ target: q.target, section: q.section, question: q.question, choice: '' })}>Passer</button>
            <button type="button" className="btn primary" style={{ flex: 2 }} disabled={loading || (pick === null && !free.trim())} onClick={send}>Envoyer</button>
          </footer>
        </main>
      )}
    </div>
  );
}
