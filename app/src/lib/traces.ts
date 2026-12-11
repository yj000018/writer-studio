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

/** Réponses de la Maïeute envoyées mais pas encore visibles dans ce canon : la Maïeute ne les repose pas et les garde en contexte.
 *  Une réponse antérieure à l'instantané du canon (`generated_at`, ISO avec décalage) est déjà intégrée ou
 *  dépassée : elle ne masque plus rien, et c'est le canon qui fait foi (section rouverte, décision révisée). */
export function answeredFromTraces(traces: Trace[], generatedAt = ''): Answered[] {
  // generatedAt porte son décalage horaire (canon_appdata) : comparaison d'instants absolus, quel que soit le fuseau du navigateur.
  // Sans lui (anciennes données), on ne retire rien : mieux vaut garder une réponse que masquer une section à tort.
  const since = /([+-]\d{2}:?\d{2}|Z)$/.test(generatedAt) ? new Date(generatedAt).getTime() : NaN;
  const current = (t: Trace) => t.status === 'nouveau' || t.status === 'préparé'
    || (t.status === 'versé' && (Number.isNaN(since) || new Date(t.at).getTime() > since));
  return traces.filter((t) => t.collection === 'reponses' && t.section && current(t))
    .map((t) => ({ target: t.target, section: t.section, question: t.question ?? '', choice: t.choice ?? '' }));
}

export function pendingCount(traces: Trace[]): number {
  return traces.filter((t) => t.status === 'nouveau' || t.status === 'préparé').length;
}
