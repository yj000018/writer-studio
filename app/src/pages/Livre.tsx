import { useEffect } from 'react';
import { Link, useParams } from 'react-router-dom';
import { useStudio } from '../store';
import { BookLadder } from './Piloter';
import { cleanTitle, OPEN } from '../data/canon';

/** Un livre : son échelle et ses chapitres, sans le reste de l'œuvre. */
export function Livre() {
  const canon = useStudio((s) => s.canon)!;
  const { id } = useParams();
  const book = canon.books.find((b) => b.id === id);
  const setCtx = useStudio((s) => s.setCtx);
  useEffect(() => setCtx({ view: 'livre', target: book?.id ?? '', targetTitle: book ? cleanTitle(book.title) : '' }), [book, setCtx]);
  if (!book) return <div className="page"><div className="empty">Livre introuvable. <Link to="/">Revenir à Piloter</Link></div></div>;
  const n = canon.nodes[book.id];
  const open = n ? n.sections.filter((s) => OPEN.test(s.t)) : [];
  return (
    <div className="page">
      <nav className="crumbs"><Link to="/">Piloter</Link> › <b>{cleanTitle(book.title)}</b></nav>
      {book.dilemma && <p style={{ fontFamily: 'var(--serif)', fontSize: 17, margin: 0 }}>{book.dilemma}</p>}
      <BookLadder book={book} />
      {open.length > 0 && (
        <div className="card">
          <b>{open.length} section{open.length > 1 ? 's' : ''} du livre à poser</b>
          <p className="small mute">{open.map((s) => s.l).join(' · ')}</p>
          <Link className="btn primary sm" to={`/maieute?cible=${book.id}`}>Poser dans la Maïeute</Link>
        </div>
      )}
    </div>
  );
}
