import { create } from 'zustand';
import { useMemo } from 'react';
import { answeredFromTraces } from './lib/traces';
import type { Backend, Envoi, Trace } from './backend';
import { saveLocalTraces, traceOf } from './backend';
import type { Canon } from './data/types';
import type { Answered } from './lib/maieute';

interface Ctx { view: string; target: string; targetTitle: string }

interface State {
  canon: Canon | null;
  error: string;
  backend: Backend | null;
  /** File des envois en attente d'issue GitHub (Vercel). Copies profondes. */
  pending: Envoi[];
  /** Réponses de la Maïeute dans la séance (histoire passée au modèle, sections masquées). */
  answered: Answered[];
  /** Contexte courant pour « Il me manque… » : l'objet affiché, quelle que soit la vue. */
  ctx: Ctx;
  paletteOpen: boolean;
  /** Envois de l'auteur, toutes séances (base claude.ai, ou ce navigateur ailleurs) : nourrit les retours visibles. */
  traces: Trace[];
  toast: string;
  setTraces(t: Trace[]): void;
  setToast(t: string): void;
  /** Envoie, garde la trace, et montre un retour ; rejette si l'envoi échoue. */
  send(e: Envoi, message?: string): Promise<void>;
  setCanon(c: Canon): void;
  setError(e: string): void;
  setBackend(b: Backend): void;
  enqueue(e: Envoi): void;
  dropPending(ids: Set<string>): void;
  answer(a: Answered): void;
  setCtx(c: Ctx): void;
  setPalette(open: boolean): void;
}

/** Réponses de la séance + réponses envoyées lors de séances passées (pas encore versées au canon). */
export function useAllAnswered(): Answered[] {
  const answered = useStudio((s) => s.answered);
  const traces = useStudio((s) => s.traces);
  return useMemo(() => [...answered, ...answeredFromTraces(traces)], [answered, traces]);
}

export const useStudio = create<State>((set, get) => ({
  canon: null,
  error: '',
  backend: null,
  pending: [],
  answered: [],
  ctx: { view: 'piloter', target: '', targetTitle: '' },
  paletteOpen: false,
  traces: [],
  toast: '',
  setTraces: (traces) => set({ traces }),
  setToast: (toast) => set({ toast }),
  send: async (e, message) => {
    const b = get().backend;
    if (!b) throw new Error('backend absent');
    await b.send(e);
    const traces = [traceOf(e), ...get().traces];
    if (b.kind !== 'claude') saveLocalTraces([...traces].reverse());
    set({ traces, toast: `${message ?? 'Envoyé.'} ${b.sentNote}` });
  },
  setCanon: (canon) => set({ canon }),
  setError: (error) => set({ error }),
  setBackend: (backend) => set({ backend }),
  enqueue: (e) => set((s) => ({ pending: [...s.pending, JSON.parse(JSON.stringify(e)) as Envoi] })),
  dropPending: (ids) => set((s) => ({ pending: s.pending.filter((x) => !ids.has(x.id)) })),
  answer: (a) => set((s) => ({ answered: [...s.answered, a] })),
  setCtx: (ctx) => set({ ctx }),
  setPalette: (paletteOpen) => set({ paletteOpen }),
}));
