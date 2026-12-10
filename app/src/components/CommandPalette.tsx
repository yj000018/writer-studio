import { useEffect, useMemo, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useStudio } from '../store';
import { cleanTitle, PASSIVE } from '../data/canon';
import type { CanonNode } from '../data/types';

interface Cmd { label: string; hint: string; go: string }

/** Où mène un nœud : l'unité ouvre l'Atelier sur son premier bloc ; un bloc ouvre l'Atelier sur sa marche. */
export function routeOf(n: CanonNode): string {
  if (n.type === 'unit') return `/atelier/${n.id}`;
  if (n.unit && n.order && n.order !== '0') return `/atelier/${n.unit}/${n.order}/${n.marche}?v=${encodeURIComponent(n.id)}`;
  if (n.type === 'volume') return `/livre/${n.id}`;
  return `/noeud/${n.id}`;
}

export function CommandPalette() {
  const canon = useStudio((s) => s.canon)!;
  const open = useStudio((s) => s.paletteOpen);
  const setOpen = useStudio((s) => s.setPalette);
  const nav = useNavigate();
  const [q, setQ] = useState('');
  const [sel, setSel] = useState(0);
  const input = useRef<HTMLInputElement>(null);

  const all = useMemo<Cmd[]>(() => {
    const base: Cmd[] = [
      { label: 'Piloter : où en est l\'œuvre', hint: 'Espace', go: '/' },
      { label: 'Répondre à la Maïeute', hint: 'Espace', go: '/maieute' },
      { label: 'Lire un chapitre', hint: 'Espace', go: '/lire' },
      { label: 'Atelier', hint: 'Espace', go: '/atelier' },
    ];
    const nodes = Object.values(canon.nodes).filter((n) => !PASSIVE.has(n.type))
      .map((n) => ({ label: cleanTitle(n.title), hint: `${n.level} · ${n.status === 'validated' ? 'validé' : n.status === 'proposed' ? 'proposé' : n.status}`, go: routeOf(n) }));
    return [...base, ...nodes];
  }, [canon]);

  const norm = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const list = useMemo(() => {
    const t = norm(q.trim());
    return (t ? all.filter((c) => norm(c.label + ' ' + c.hint).includes(t)) : all).slice(0, 40);
  }, [q, all]);

  useEffect(() => { if (open) { setQ(''); setSel(0); setTimeout(() => input.current?.focus(), 0); } }, [open]);
  if (!open) return null;

  const run = (c?: Cmd) => { if (!c) return; setOpen(false); nav(c.go); };
  return (
    <div className="overlay" role="presentation" onMouseDown={(e) => { if (e.target === e.currentTarget) setOpen(false); }}>
      <div className="palette" role="dialog" aria-modal="true" aria-label="Palette de commandes">
        <input ref={input} value={q} aria-label="Chercher un nœud ou une action" placeholder="Chercher un chapitre, un bloc, une action…"
          onChange={(e) => { setQ(e.target.value); setSel(0); }}
          onKeyDown={(e) => {
            if (e.key === 'Escape') setOpen(false);
            else if (e.key === 'ArrowDown') { e.preventDefault(); setSel((s) => Math.min(s + 1, list.length - 1)); }
            else if (e.key === 'ArrowUp') { e.preventDefault(); setSel((s) => Math.max(s - 1, 0)); }
            else if (e.key === 'Enter') run(list[sel]);
          }} />
        <ul role="listbox" aria-label="Résultats">
          {list.map((c, i) => (
            <li key={c.go + c.label}>
              <button type="button" role="option" aria-selected={i === sel} onMouseEnter={() => setSel(i)} onClick={() => run(c)}>
                <span>{c.label}</span><small>{c.hint}</small>
              </button>
            </li>
          ))}
          {!list.length && <li className="mute" style={{ padding: 12 }}>Rien ne correspond.</li>}
        </ul>
      </div>
    </div>
  );
}
