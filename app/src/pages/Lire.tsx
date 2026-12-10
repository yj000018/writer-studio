import { useEffect } from 'react';
import { Link, useParams } from 'react-router-dom';
import { useStudio } from '../store';
import { inline } from '../components/Prose';

/** Lire : le chapitre assemblé (outil canon_chapitre) en page de livre. Lecture seule. */
export function Lire() {
  const canon = useStudio((s) => s.canon)!;
  const setCtx = useStudio((s) => s.setCtx);
  const { id } = useParams();
  const ch = canon.chapters.find((c) => c.id === id) ?? canon.chapters[0];
  useEffect(() => { setCtx({ view: 'lire', target: ch?.id ?? '', targetTitle: ch?.title ?? '' }); }, [ch, setCtx]);

  if (!ch) return <div className="page"><div className="empty">Aucun chapitre n'a encore tous ses blocs validés en marche 6.</div></div>;
  return (
    <div className="page">
      {canon.chapters.length > 1 && (
        <div className="row" role="tablist" aria-label="Chapitres">
          {canon.chapters.map((c) => <Link key={c.id} to={`/lire/${c.id}`} className={'chip' + (c.id === ch.id ? ' on' : '')}>{c.title}</Link>)}
        </div>
      )}
      <article className="sheet" style={{ maxWidth: 760, margin: '0 auto', padding: '48px 40px' }}>
        <Markdown md={ch.md} />
      </article>
      <p className="small mute" style={{ textAlign: 'center' }}>{ch.blocks} bloc{ch.blocks > 1 ? 's' : ''} · assemblé depuis le canon validé · <Link to={`/atelier/${ch.id}`}>ouvrir dans l'Atelier</Link></p>
    </div>
  );
}

export function Markdown({ md }: { md: string }) {
  const parts = md.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
  return (
    <div className="prose">
      {parts.map((p, i) => {
        const h = p.match(/^(#{1,3})\s+(.*)$/s);
        if (h) { const L = (`h${h[1].length + 1}`) as 'h2'; return <L key={i} style={{ fontFamily: 'var(--serif)', textAlign: 'center', margin: '8px 0 24px' }}>{inline(h[2])}</L>; }
        if (p.startsWith('>')) return <p key={i} className="ex">{inline(p.replace(/^>\s?/gm, ''))}</p>;
        if (/^(\* \* \*|---|\*\*\*)$/.test(p)) return <p key={i} className="sep">* * *</p>;
        return <p key={i}>{inline(p.replace(/\n/g, ' '))}</p>;
      })}
    </div>
  );
}
