// Formes des envois : identiques à l'app v1, pour que canon_inbox.py et canon_issues.py les lisent sans changement
// (sauf « validation », nouvelle en v2).
import type { Envoi } from '../backend';
import { newId } from '../backend';

const now = () => new Date().toISOString();

export interface Choice { label: string; description: string }

export function reponse(q: { target: string; section: string; question: string; options: Choice[]; from: string }, pick: number | null, free: string): Envoi {
  const o = pick !== null ? q.options[pick] : null;
  const picked = o ? o.label + (o.description ? ' : ' + o.description : '') : '';
  // Le texte libre s'ajoute au choix (la Maïeute le dit à l'auteur) ; seul, il est la réponse.
  const choice = picked && free.trim() ? `${picked} — ${free.trim()}` : picked || free.trim();
  return {
    collection: 'reponses',
    id: newId(),
    data: {
      target: q.target, section: q.section || '', question: q.question,
      options: q.options.map((x, j) => (j === 0 ? '⭐ ' : '') + x.label),
      choice, free: !!free.trim(), from: q.from, at: now(), status: 'nouveau',
    },
  };
}

export function manque(ctx: { view: string; target: string; targetTitle: string }, text: string, snapshot: string): Envoi {
  return { collection: 'manques', id: newId(), data: { ...ctx, text: text.trim(), at: now(), status: 'nouveau', snapshot } };
}

export function variante(target: string, text: string): Envoi {
  return { collection: 'propositions', id: newId(), data: { kind: 'text', target, text, at: now(), status: 'nouveau' } };
}

/** Validation d'une version par l'auteur, d'un clic (v2) : canon_inbox.py la verse avec la source citée et datée. */
export function validation(target: string, title: string, version: string): Envoi {
  return { collection: 'propositions', id: newId(), data: { kind: 'validation', target, title, version, at: now(), status: 'nouveau' } };
}

export const URLMAX = 7000;

export function issueOf(items: Envoi[], generated: string, repo: string) {
  const kinds = [...new Set(items.map((x) => x.collection))].join(', ');
  const title = `[app] ${items.length} envoi(s) : ${kinds}`;
  const lines = items.map((x) => {
    const d = x.data as Record<string, unknown>;
    const what = String(d.text ?? d.choice ?? d.kind ?? '').slice(0, 120).replace(/\s+/g, ' ');
    return `- ${x.collection} · ${String(d.target ?? d.scope ?? d.view ?? '')} · ${what}`;
  }).join('\n');
  const body = `Envoi depuis l'application Writer Studio (instantané du ${generated}).\n\n${lines}\n\n<!-- ws-app -->\n\`\`\`json\n${JSON.stringify(items, null, 1)}\n\`\`\`\n`;
  return { title, body, url: `https://github.com/${repo}/issues/new?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}` };
}

/** Coupe la file en groupes dont le lien tient sous URLMAX (un envoi seul trop long garde son groupe). */
export function groupForUrls(items: Envoi[], generated: string, repo: string): Envoi[][] {
  const groups: Envoi[][] = [];
  let g: Envoi[] = [];
  for (const x of items) {
    const t = [...g, x];
    if (g.length && issueOf(t, generated, repo).url.length > URLMAX) { groups.push(g); g = [x]; } else g = t;
  }
  if (g.length) groups.push(g);
  return groups;
}
