import { useEffect, useState } from 'react';
import { useStudio } from '../store';
import { WEB_REPO } from '../backend';
import { groupForUrls, issueOf, URLMAX } from '../lib/envois';

/** Hors claude.ai (Vercel) : chaque envoi prépare une issue GitHub que l'auteur valide lui-même (DY-53). */
export function IssueTray() {
  const pending = useStudio((s) => s.pending);
  const drop = useStudio((s) => s.dropPending);
  const confirm = useStudio((s) => s.confirmIssued);
  const generated = useStudio((s) => s.canon?.generated ?? '');
  const [hidden, setHidden] = useState(false);

  useEffect(() => { if (pending.length) setHidden(false); }, [pending.length]);
  useEffect(() => {
    const warn = (e: BeforeUnloadEvent) => { if (pending.length) { e.preventDefault(); e.returnValue = ''; } };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [pending.length]);

  if (!pending.length || hidden) return null;
  const groups = groupForUrls(pending, generated, WEB_REPO);
  return (
    <div className="tray" role="status">
      <b>À envoyer sur GitHub</b>
      {groups.map((g, i) => {
        const it = issueOf(g, generated, WEB_REPO);
        const done = () => { const ids = new Set(g.map((x) => x.id)); confirm(ids); drop(ids); };
        return it.url.length <= URLMAX ? (
          <p key={i} style={{ margin: '10px 0' }}>
            <a className="btn primary sm" href={it.url} target="_blank" rel="noopener noreferrer" onClick={done}>
              Créer l'issue{groups.length > 1 ? ` ${i + 1}` : ''} ({g.length} envoi{g.length > 1 ? 's' : ''})
            </a>
          </p>
        ) : (
          <div key={i} style={{ margin: '10px 0' }}>
            <p className="mute small">Envoi trop long pour un lien : copie le bloc, puis colle-le dans l'issue.</p>
            <textarea className="field" readOnly rows={4} value={it.body} />
            <a className="btn sm" href={`https://github.com/${WEB_REPO}/issues/new?title=${encodeURIComponent(it.title)}`} target="_blank" rel="noopener noreferrer" onClick={done}>Ouvrir l'issue vide</a>
          </div>
        );
      })}
      <p className="mute small">Envois en attente : {pending.length}. Ils restent ici jusqu'à ce que tu ouvres leur issue.</p>
      <button type="button" className="btn sm" onClick={() => setHidden(true)}>Masquer</button>
    </div>
  );
}
