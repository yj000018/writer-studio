import type { Canon, CanonNode } from './types';
import { SCHEMA } from './types';

export async function loadCanon(url = './canon.json'): Promise<Canon> {
  const r = await fetch(url, { cache: 'no-cache' });
  if (!r.ok) throw new Error(`canon.json introuvable (${r.status})`);
  const c = (await r.json()) as Canon;
  if (c.schema !== SCHEMA) throw new Error(`canon.json : schéma ${c.schema}, l'app attend ${SCHEMA}`);
  return c;
}

export const OPEN = /^\s*(non\s+décidée?s?|à\s+décider|à\s+poser)/i;
/** Types qui ne portent pas de décision à poser (carnet, évaluations, réglages). */
export const PASSIVE = new Set(['carnet', 'evaluation', 'settings', 'mapping_rules']);

export const isValid = (n?: CanonNode) => !!n && (n.status === 'validated' || n.status === 'frozen');

/** Titre lisible : sans le préfixe d'identifiant (« L3-EAU-01 — »). */
export function cleanTitle(t: string): string {
  return t.replace(/^[A-Z0-9-]+\s+—\s+/, '').trim();
}

export function section(n: CanonNode | undefined, label: string): string {
  return n?.sections.find((s) => s.l === label)?.t ?? '';
}

export const MARCHE_LABEL: Record<number, string> = {
  1: 'Vision', 2: 'Architecture', 3: 'Trame', 4: 'Storyboard', 5: 'Texte court', 6: 'Littéraire', 7: 'Brief',
};

export interface BlockSlot {
  order: number;
  /** marche → nœuds de cette marche pour ce bloc (variantes comprises) */
  byMarche: Record<number, CanonNode[]>;
  title: string;
}

/** Les blocs d'une unité, rangés par ordre puis par marche (3 trame à 7 brief). */
export function blocksOf(canon: Canon, unitId: string): { exergues: CanonNode[]; blocks: BlockSlot[] } {
  const mine = Object.values(canon.nodes).filter((n) => n.unit === unitId);
  const exergues = mine.filter((n) => n.type === 'exergue');
  const slots = new Map<number, BlockSlot>();
  for (const n of mine) {
    if (n.type === 'exergue' || n.type === 'carnet') continue;
    const o = Number(n.order || 0);
    if (!o) continue;
    const slot = slots.get(o) ?? { order: o, byMarche: {}, title: '' };
    (slot.byMarche[n.marche] ??= []).push(n);
    slots.set(o, slot);
  }
  for (const s of slots.values()) {
    const named = [4, 3, 6, 5].flatMap((m) => s.byMarche[m] ?? []).find((n) => /—/.test(n.title));
    s.title = named ? named.title.split('—').slice(1).join('—').replace(/,?\s*variante.*$/i, '').trim() : `Bloc ${s.order}`;
    for (const k of Object.keys(s.byMarche)) s.byMarche[+k].sort(byChoice);
  }
  return { exergues: exergues.sort(byChoice), blocks: [...slots.values()].sort((a, b) => a.order - b.order) };
}

/** Validée d'abord, puis proposée, puis le reste ; à statut égal, par identifiant. */
export function byChoice(a: CanonNode, b: CanonNode): number {
  const rank = (n: CanonNode) => (isValid(n) ? 0 : n.status === 'proposed' ? 1 : 2);
  return rank(a) - rank(b) || a.id.localeCompare(b.id);
}

/** La marche la plus haute validée d'un bloc (0 si aucune). */
export function blockMarche(slot: BlockSlot): number {
  return Math.max(0, ...Object.entries(slot.byMarche).filter(([, ns]) => ns.some(isValid)).map(([m]) => +m));
}

export function unitsOf(canon: Canon, volumeId: string): CanonNode[] {
  return Object.values(canon.nodes)
    .filter((n) => n.type === 'unit' && n.volume === volumeId)
    .sort((a, b) => Number(a.order || 0) - Number(b.order || 0));
}
