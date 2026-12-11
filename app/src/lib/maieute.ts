import type { Canon, CanonNode } from '../data/types';
import { OPEN, PASSIVE, cleanTitle } from '../data/canon';
import type { Choice } from './envois';

export interface Question { target: string; section: string; header: string; question: string; options: Choice[]; from: 'canon' | 'claude' }
export interface Answered { target: string; section: string; question: string; choice: string }

/** Tri des nœuds : unités dans l'ordre du livre d'abord, puis le reste par niveau et titre. */
function nodeOrder(a: CanonNode, b: CanonNode): number {
  const ua = a.type === 'unit' ? 0 : 1, ub = b.type === 'unit' ? 0 : 1;
  return ua - ub || (a.volume ?? '').localeCompare(b.volume ?? '') || Number(a.order || 0) - Number(b.order || 0)
    || a.level.localeCompare(b.level) || a.title.localeCompare(b.title);
}

/** Les sections encore « à poser » du canon, moins celles déjà répondues dans la séance (M-09). */
export function openQuestions(canon: Canon, answered: Answered[]): Question[] {
  const done = new Set(answered.filter((x) => x.section).map((x) => x.target + '|' + x.section));
  const out: Question[] = [];
  for (const n of Object.values(canon.nodes).filter((x) => !PASSIVE.has(x.type)).sort(nodeOrder)) {
    for (const s of n.sections) {
      if (OPEN.test(s.t) && !done.has(n.id + '|' + s.l)) {
        out.push({ target: n.id, section: s.l, header: s.l, question: `${s.l} — ${cleanTitle(n.title)} : qu'en décides-tu ?`, options: [], from: 'canon' });
      }
    }
  }
  return out;
}

export function contextOf(canon: Canon, id: string): string {
  const n = canon.nodes[id];
  if (!n) return '';
  const up = [...n.derives, n.unit, n.volume].filter(Boolean).map((i) => canon.nodes[i as string]).filter(Boolean) as CanonNode[];
  const show = (x: CanonNode) => `[${x.id}] ${x.title} (${x.type}, ${x.status}) : ` +
    x.sections.filter((s) => !/^Source|^Révision|^Revalidation|^Validation/.test(s.l)).map((s) => s.l + ' : ' + s.t).join(' | ').slice(0, 900);
  const vision = Object.values(canon.nodes).filter((x) => x.level === 'L0')
    .map((x) => x.title + ' : ' + (x.sections.find((s) => s.l === 'Décision')?.t ?? '')).join(' | ').slice(0, 1500);
  return `Vision (L0) : ${vision}\nNœud : ${show(n)}${n.text ? '\nTexte : ' + n.text.slice(0, 800) : ''}\nAu-dessus : ${up.map(show).join('\n')}`;
}

export function histOf(hist: Answered[], target: string): string {
  const seen = new Set<string>();
  const h = hist.filter((x) => x.target === target && x.choice && !seen.has(x.section + '|' + x.question) && seen.add(x.section + '|' + x.question)).slice(-12);
  return h.length
    ? `\nDéjà répondu dans cette séance (décisions de l'auteur, pas encore versées au canon : tiens-en compte, ne les repose pas, ne les contredis pas) :\n${h.map((x) => `- ${x.question} → ${x.choice}`).join('\n')}`
    : '';
}

export function promptFor(canon: Canon, hist: Answered[], q: Question): string {
  return `Tu es la Maïeute d'un studio d'écriture : tu fais accoucher l'auteur, tu ne décides jamais à sa place. Prépare UNE question pour décider la section « ${q.section} » du nœud ci-dessous, avec 3 options courtes et distinctes, la première étant ta recommandation. Ne propose rien qui contredise la vision ; jamais de morale énoncée, de solennité ni de consolation facile. Chaque option : un libellé de 1 à 5 mots et une description d'une ligne.\n\n${contextOf(canon, q.target)}${histOf(hist, q.target)}\n\nRéponds en JSON : {"question":"…","options":[{"label":"…","description":"…"}]}`;
}

/** Lit la réponse du modèle ; rend null si elle est inutilisable. */
export function parseAsk(r: unknown, q: Question): Question | null {
  const o = r as { question?: unknown; options?: unknown } | null;
  if (!o || typeof o.question !== 'string' || !Array.isArray(o.options)) return null;
  const options = o.options.slice(0, 4).map((x) => ({ label: String((x as Choice)?.label ?? ''), description: String((x as Choice)?.description ?? '') })).filter((x) => x.label);
  if (!o.question.trim() || options.length < 2) return null;
  return { ...q, question: o.question.trim(), options, from: 'claude' };
}

/** Pause toutes les CHAIN_MAX réponses (DY-55). */
export const CHAIN_MAX = 3;
