import type { Trace } from '../backend';
import type { Answered } from './maieute';

/** Libellé de l'état d'un envoi, pour l'auteur. */
export function stateLabel(t: Trace): string {
  if (t.status === 'préparé') return 'préparé · ouvre son issue en bas de l\'écran';
  if (t.status === 'nouveau') return 'envoyé · versé à la tâche du soir (20:55)';
  if (t.status === 'versé') return 'versé dans une PR · à fusionner';
  return t.status;
}

/** La validation en cours pour ce nœud à cette version (la plus récente), s'il y en a une. */
export function pendingValidation(traces: Trace[], target: string, version: string): Trace | undefined {
  return traces.find((t) => t.kind === 'validation' && t.target === target && t.version === version);
}

/** Les variantes envoyées pour ce nœud et pas encore visibles au canon. */
export function pendingVariants(traces: Trace[], target: string): Trace[] {
  return traces.filter((t) => t.kind === 'text' && t.target === target && t.status === 'nouveau');
}

/** Réponses de la Maïeute déjà envoyées (séances passées comprises) : la Maïeute ne les repose pas avant le versement. */
export function answeredFromTraces(traces: Trace[]): Answered[] {
  return traces.filter((t) => t.collection === 'reponses' && t.section && t.status !== 'rejeté')
    .map((t) => ({ target: t.target, section: t.section, question: t.question ?? '', choice: t.choice ?? '' }));
}

export function pendingCount(traces: Trace[]): number {
  return traces.filter((t) => t.status === 'nouveau' || t.status === 'préparé').length;
}
