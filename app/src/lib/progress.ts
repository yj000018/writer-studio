import type { Canon, CanonNode } from '../data/types';
import { isValid, OPEN } from '../data/canon';

export interface Progress { done: number; proposed: number; open: number }

/** Marche atteinte par une unité : la plus haute marche validée parmi elle et ses blocs ; la vision (L0) compte pour 1. */
export function unitProgress(canon: Canon, unit: CanonNode): Progress {
  const kids = Object.values(canon.nodes).filter((n) => n.unit === unit.id && n.type !== 'carnet');
  const vision = Object.values(canon.nodes).some((n) => n.level === 'L0' && isValid(n)) ? 1 : 0;
  const all = [unit, ...kids];
  const done = Math.max(vision, ...all.filter(isValid).map((n) => n.marche));
  const proposed = Math.max(0, ...all.filter((n) => n.status === 'proposed').map((n) => n.marche));
  const open = unit.sections.filter((s) => OPEN.test(s.t)).length;
  return { done, proposed: proposed > done ? proposed : 0, open };
}

export function stateOf(p: Progress, unit: CanonNode): { label: string; cls: 'ok' | 'prop' | 'todo' } {
  if (p.done >= 6) return { label: 'Prêt à lire', cls: 'ok' };
  if (p.open) return { label: `${p.open} à poser`, cls: 'todo' };
  if (unit.status === 'proposed' || p.proposed) return { label: 'Proposé', cls: 'prop' };
  return { label: `Marche ${p.done}`, cls: 'prop' };
}
