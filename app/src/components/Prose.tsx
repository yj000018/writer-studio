/** Texte du canon (Markdown léger) en paragraphes : *italique*, **gras**, `code` retiré. Rien n'est injecté en HTML brut. */
export function Prose({ text, exergue = false }: { text: string; exergue?: boolean }) {
  const paras = text.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean)
    .filter((p) => !/^\*\*(Source|Validation|Révision|Revalidation|Voix|Clôture|À reprendre)\b/.test(p) && !p.startsWith('>') && !p.startsWith('#'));
  return (
    <div className="prose">
      {paras.map((p, i) => (p === '* * *' ? <p key={i} className="sep">* * *</p> : <p key={i} className={exergue ? 'ex' : undefined}>{inline(p)}</p>))}
    </div>
  );
}

export function inline(s: string) {
  const parts: (string | JSX.Element)[] = [];
  const re = /\*\*(.+?)\*\*|\*(.+?)\*|`([^`]+)`/g;
  let last = 0, m: RegExpExecArray | null, k = 0;
  while ((m = re.exec(s))) {
    if (m.index > last) parts.push(s.slice(last, m.index));
    if (m[1]) parts.push(<b key={k++}>{m[1]}</b>);
    else if (m[2]) parts.push(<em key={k++}>{m[2]}</em>);
    else parts.push(m[3]);
    last = re.lastIndex;
  }
  if (last < s.length) parts.push(s.slice(last));
  return parts;
}
