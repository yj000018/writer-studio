import { useEffect, useRef, useState } from 'react';
import { useStudio } from '../store';
import { manque } from '../lib/envois';
import type { Mine } from '../backend';

const VIEW: Record<string, string> = { piloter: 'Piloter', atelier: 'Atelier', maieute: 'Maïeute', lire: 'Lire', livre: 'Livre', noeud: 'Nœud' };

export function ManqueDialog({ open, onClose }: { open: boolean; onClose(): void }) {
  const ref = useRef<HTMLDialogElement>(null);
  const backend = useStudio((s) => s.backend);
  const sendEnvoi = useStudio((s) => s.send);
  const ctx = useStudio((s) => s.ctx);
  const generated = useStudio((s) => s.canon?.generated ?? '');
  const [text, setText] = useState('');
  const [msg, setMsg] = useState('');
  const [mine, setMine] = useState<Mine[] | { href: string } | null>(null);

  useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (open && !d.open) { d.showModal(); setMsg(''); backend?.mine().then(setMine).catch(() => setMine(null)); }
    if (!open && d.open) d.close();
  }, [open, backend]);

  const send = async () => {
    if (!text.trim()) { setMsg("Écris d'abord ce qui manque."); return; }
    if (!backend) return;
    try { await sendEnvoi(manque(ctx, text, generated), 'Demande envoyée.'); setText(''); setMsg(backend.sentNote); }
    catch { setMsg("L'envoi a échoué : copie ton texte dans le chat."); }
  };

  return (
    <dialog ref={ref} onClose={onClose} aria-labelledby="dlg-t">
      <h2 id="dlg-t" className="h2" style={{ fontSize: 20 }}>Il me manque…</h2>
      <p className="mute small">Vue : {VIEW[ctx.view] ?? ctx.view}{ctx.targetTitle ? ` · élément : ${ctx.targetTitle}` : ''}</p>
      <label htmlFor="dlg-text" className="mute small">Ce qui est difficile, ou la fonction qui te manque :</label>
      <textarea id="dlg-text" className="field" rows={4} value={text} onChange={(e) => setText(e.target.value)} />
      <p className="small" aria-live="polite">{msg}</p>
      <div className="row">
        <button type="button" className="btn primary" onClick={send}>Envoyer</button>
        <button type="button" className="btn" onClick={onClose}>Fermer</button>
      </div>
      <h3 className="h2" style={{ marginTop: 16, fontSize: 14 }}>Tes demandes</h3>
      {mine && 'href' in mine ? <p className="small"><a href={mine.href} target="_blank" rel="noopener noreferrer">Tes envois sur GitHub</a></p>
        : <ul className="small" style={{ paddingLeft: 18 }}>{(mine ?? []).map((m, i) => <li key={i}><span className="tag prop">{m.status}</span> {m.text}</li>)}{mine && !mine.length && <li className="mute">Aucune demande pour l'instant.</li>}</ul>}
    </dialog>
  );
}
