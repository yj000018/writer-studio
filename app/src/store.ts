import { create } from 'zustand';
import type { Backend, Envoi } from './backend';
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
  setCanon(c: Canon): void;
  setError(e: string): void;
  setBackend(b: Backend): void;
  enqueue(e: Envoi): void;
  dropPending(ids: Set<string>): void;
  answer(a: Answered): void;
  setCtx(c: Ctx): void;
  setPalette(open: boolean): void;
}

export const useStudio = create<State>((set) => ({
  canon: null,
  error: '',
  backend: null,
  pending: [],
  answered: [],
  ctx: { view: 'piloter', target: '', targetTitle: '' },
  paletteOpen: false,
  setCanon: (canon) => set({ canon }),
  setError: (error) => set({ error }),
  setBackend: (backend) => set({ backend }),
  enqueue: (e) => set((s) => ({ pending: [...s.pending, JSON.parse(JSON.stringify(e)) as Envoi] })),
  dropPending: (ids) => set((s) => ({ pending: s.pending.filter((x) => !ids.has(x.id)) })),
  answer: (a) => set((s) => ({ answered: [...s.answered, a] })),
  setCtx: (ctx) => set({ ctx }),
  setPalette: (paletteOpen) => set({ paletteOpen }),
}));
