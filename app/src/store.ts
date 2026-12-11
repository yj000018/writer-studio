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
  /** L'historique des envois est chargé (ou son chargement a échoué) : la Maïeute peut préparer sa question. */
  tracesReady: boolean;
  setTracesReady(): void;
  toast: string;
  /** Fusionne l'historique chargé avec les envois faits pendant le chargement (par id ; le plus récent en mémoire l'emporte). */
  mergeTraces(t: Trace[]): void;
  /** Hors claude.ai : l'auteur a ouvert l'issue de ces envois ; leurs traces deviennent durables. */
  confirmIssued(ids: Set<string>): void;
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
  const generated = useStudio((s) => s.canon?.generated_at ?? '');
  return useMemo(() => [...answered, ...answeredFromTraces(traces, generated)], [answered, traces, generated]);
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
  tracesReady: false,
  setTracesReady: () => set({ tracesReady: true }),
  toast: '',
  mergeTraces: (loaded) => set((s) => {
    const have = new Set(s.traces.map((t) => t.id));
    return { traces: [...s.traces, ...loaded.filter((t) => !have.has(t.id))] };
  }),
  confirmIssued: (ids) => {
    const traces = get().traces.map((t) => (ids.has(t.id) && t.status === 'préparé' ? { ...t, status: 'nouveau' } : t));
    saveLocalTraces(traces.filter((t) => t.status !== 'préparé').reverse());
    set({ traces });
  },
  setToast: (toast) => set({ toast }),
  send: async (e, message) => {
    const b = get().backend;
    if (!b) throw new Error('backend absent');
    await b.send(e);
    // Sur GitHub (Vercel), l'envoi n'est que préparé tant que l'issue n'est pas ouverte : rien n'est gardé au rechargement.
    const tr = traceOf(e);
    const traces = [b.kind === 'github' ? { ...tr, status: 'préparé' } : tr, ...get().traces];
    if (b.kind === 'local') saveLocalTraces(traces.filter((t) => t.status !== 'préparé').reverse());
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
