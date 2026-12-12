import { useEffect, useState } from 'react';
import { NavLink, Outlet, useLocation } from 'react-router-dom';
import { useAllAnswered, useStudio } from '../store';
import { pendingCount } from '../lib/traces';
import { openQuestions } from '../lib/maieute';
import { cleanTitle } from '../data/canon';
import { CommandPalette } from './CommandPalette';
import { IssueTray } from './IssueTray';
import { ManqueDialog } from './ManqueDialog';
import { Icon } from './Icon';

const ELEMENTS = [
  ['EAU', "L'Eau", 1], ['TERRE', 'La Terre', 2], ['FEU', 'Le Feu', 3], ['AIR', "L'Air", 4], ['ETHER', "L'Éther", 5],
] as const;

export function Shell() {
  const canon = useStudio((s) => s.canon)!;
  const answered = useAllAnswered();
  const traces = useStudio((s) => s.traces);
  const toast = useStudio((s) => s.toast);
  const setToast = useStudio((s) => s.setToast);
  const pending = pendingCount(traces);
  useEffect(() => { if (!toast) return; const t = setTimeout(() => setToast(''), 6000); return () => clearTimeout(t); }, [toast, setToast]);
  const setPalette = useStudio((s) => s.setPalette);
  const loc = useLocation();
  const open = openQuestions(canon, answered).length;
  const [dlg, setDlg] = useState(false);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); setPalette(true); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [setPalette]);

  const focus = loc.pathname.startsWith('/maieute');
  const books = new Map(canon.books.map((b) => [b.element, b]));

  return (
    <div className="shell">
      {!focus && (
        <nav className="side" aria-label="Navigation de l'œuvre">
          <div className="brand">
            <Icon name="drop" size={26} />
            <div><b>Writer Studio</b><small>{canon.title}</small></div>
          </div>
          <button type="button" className="search" onClick={() => setPalette(true)}>
            <Icon name="search" size={15} /> Chercher, aller à, faire…<span className="kbd">⌘K</span>
          </button>
          <div className="navlabel">Espace</div>
          <NavLink className={({ isActive }) => 'navlink' + (isActive ? ' on' : '')} to="/" end><Icon name="home" />Piloter</NavLink>
          <NavLink className={({ isActive }) => 'navlink' + (isActive ? ' on' : '')} to="/atelier"><Icon name="pen" />Atelier</NavLink>
          <NavLink className={({ isActive }) => 'navlink' + (isActive ? ' on' : '')} to="/maieute"><Icon name="chat" />Maïeute{open > 0 && <span className="count">{open}</span>}</NavLink>
          <NavLink className={({ isActive }) => 'navlink' + (isActive ? ' on' : '')} to="/lire"><Icon name="book" />Lire</NavLink>
          <a className="navlink" href="./v1/"><Icon name="grid" />App v1 (classeur, carte…)</a>
          <div className="navlabel">Livres</div>
          {ELEMENTS.map(([el, name, n]) => {
            const b = books.get(el);
            return b ? (
              <NavLink key={el} className={({ isActive }) => 'navlink' + (isActive ? ' on' : '')} to={`/livre/${b.id}`}>
                <span className="dot" style={{ background: 'var(--blue)' }} />{n} · {name}
              </NavLink>
            ) : (
              <span key={el} className="navlink mute" title="Pas encore posé dans le canon">
                <span className="dot" style={{ border: '1.5px solid var(--mute)' }} />{n} · {name}
              </span>
            );
          })}
          <div className="foot">
            Canon : {canon.counts.nodes} nœuds · {canon.counts.errors} erreur{canon.counts.errors > 1 ? 's' : ''}<br />
            Instantané du {canon.generated}
            {pending > 0 && <><br /><b style={{ color: 'var(--blue)' }}>{pending} envoi{pending > 1 ? 's' : ''} en attente</b> · versé{pending > 1 ? 's' : ''} à la tâche du soir</>}
          </div>
        </nav>
      )}
      <div className="content"><Outlet /></div>
      {!focus && (
        <nav className="tabbar" aria-label="Espaces">
          <NavLink to="/" end className={({ isActive }) => (isActive ? 'on' : '')}><Icon name="home" />Piloter</NavLink>
          <NavLink to="/atelier" className={({ isActive }) => (isActive ? 'on' : '')}><Icon name="pen" />Atelier</NavLink>
          <NavLink to="/maieute" className={({ isActive }) => (isActive ? 'on' : '')}><Icon name="chat" />Maïeute</NavLink>
          <NavLink to="/lire" className={({ isActive }) => (isActive ? 'on' : '')}><Icon name="book" />Lire</NavLink>
        </nav>
      )}
      {!focus && <button type="button" className="btn fab" onClick={() => setDlg(true)}>Il me manque…</button>}
      <ManqueDialog open={dlg} onClose={() => setDlg(false)} />
      <CommandPalette />
      <IssueTray />
      {toast && <div className="toast" role="status" aria-live="polite"><Icon name="check" size={15} /> {toast}</div>}
    </div>
  );
}

export function pageTitle(t: string) { return cleanTitle(t); }
