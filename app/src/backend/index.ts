// Une seule interface d'envoi pour toutes les vues (STUDIO-APP-v2 §3.3). Les vues ne savent pas où partent les envois.
export type Collection = 'manques' | 'propositions' | 'reponses';
export interface Envoi { collection: Collection; id: string; data: Record<string, unknown> }
export interface Mine { text: string; status: string; at: string }
/** Trace d'un envoi de l'auteur : ce que l'app sait de son devenir (nouveau → versé dans une PR → fusionné, visible au canon). */
export interface Trace { id: string; collection: Collection; kind: string; target: string; section: string; version: string; status: string; at: string; question?: string; choice?: string }

export function traceOf(e: Envoi): Trace {
  const d = e.data as Record<string, unknown>;
  return { id: e.id, collection: e.collection, kind: String(d.kind ?? e.collection), target: String(d.target ?? ''), section: String(d.section ?? ''),
    version: String(d.version ?? ''), status: String(d.status ?? 'nouveau'), at: String(d.at ?? ''),
    question: d.question === undefined ? undefined : String(d.question), choice: d.choice === undefined ? undefined : String(d.choice) };
}

const LOCAL_KEY = 'ws-traces-v1';
export function localTraces(): Trace[] {
  try { const v = JSON.parse(localStorage.getItem(LOCAL_KEY) ?? '[]'); return Array.isArray(v) ? v : []; } catch { return []; }
}
export function saveLocalTraces(t: Trace[]) {
  try { localStorage.setItem(LOCAL_KEY, JSON.stringify(t.slice(-300))); } catch { /* stockage indisponible : la trace reste pour la séance */ }
}

export interface Backend {
  kind: 'claude' | 'github' | 'local';
  /** Ce que l'auteur doit savoir après un envoi réussi. */
  sentNote: string;
  send(e: Envoi): Promise<void>;
  mine(): Promise<Mine[] | { href: string }>;
  /** Les envois déjà faits (toutes séances), avec leur état. */
  traces(): Promise<Trace[]>;
  ai?: { json(prompt: string): Promise<unknown> };
}

interface ClaudeDb {
  collection(n: string): {
    doc(id: string): { set(d: unknown): Promise<void> };
    orderBy(f: string, dir: string): { limit(n: number): { get(): Promise<{ docs: { id?: string; data(): Record<string, unknown> }[] }> } };
  };
}
interface ClaudeHost { use(cap: 'db' | 'sample'): Promise<unknown> }

declare global { interface Window { claude?: ClaudeHost } }

export const WEB_REPO = 'yj000018/writer-studio';

export function newId(): string {
  return new Date().toISOString().replace(/[:.]/g, '-') + '-' + Math.random().toString(36).slice(2, 7);
}

export async function detectBackend(enqueue: (e: Envoi) => void): Promise<Backend> {
  if (window.claude) {
    let db: ClaudeDb | null = null;
    let sample: { json(p: string): Promise<unknown> } | null = null;
    try { db = (await window.claude.use('db')) as ClaudeDb; } catch { db = null; }
    try { sample = (await window.claude.use('sample')) as typeof sample; } catch { sample = null; }
    if (db) {
      const d = db;
      return {
        kind: 'claude',
        sentNote: "Envoyé. L'assistant le versera au canon à la prochaine séance, au plus tard à la tâche du soir.",
        send: (e) => d.collection(e.collection).doc(e.id).set(e.data),
        mine: async () => {
          const snap = await d.collection('manques').orderBy('at', 'desc').limit(20).get();
          return snap.docs.map((x) => { const v = x.data(); return { text: String(v.text ?? ''), status: String(v.status ?? ''), at: String(v.at ?? '') }; });
        },
        traces: async () => {
          const out: Trace[] = [];
          for (const c of ['propositions', 'reponses'] as const) {
            try {
              const snap = await d.collection(c).orderBy('at', 'desc').limit(300).get();
              snap.docs.forEach((x, i) => out.push(traceOf({ collection: c, id: x.id ?? `${c}-${String(x.data().at ?? i)}`, data: x.data() })));
            } catch { /* collection vide ou illisible : rien à montrer */ }
          }
          return out;
        },
        ai: sample ?? undefined,
      };
    }
  }
  if (location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {
    return {
      kind: 'github',
      sentNote: "Préparé : ouvre « Créer l'issue » en bas de l'écran, puis valide-la sur GitHub.",
      send: async (e) => enqueue(e),
      mine: async () => ({ href: `https://github.com/${WEB_REPO}/issues?q=is%3Aissue+%5Bapp%5D+in%3Atitle` }),
      traces: async () => localTraces(),
    };
  }
  const local: Envoi[] = [];
  return {
    kind: 'local',
    sentNote: 'Gardé en local (développement) : rien ne part.',
    send: async (e) => { local.push(e); },
    traces: async () => localTraces(),
    mine: async () => local.filter((e) => e.collection === 'manques').map((e) => ({ text: String(e.data.text), status: 'local', at: String(e.data.at) })),
  };
}
