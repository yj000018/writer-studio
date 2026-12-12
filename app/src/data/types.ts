// Contrat de données entre canon_export.py (via tools/canon_appdata.py) et l'app (STUDIO-APP-v2 §3.2).
export const SCHEMA = 1;

export interface Section { l: string; t: string }

export interface CanonNode {
  id: string;
  rel: string;
  title: string;
  marche: number;
  derives: string[];
  informed: string[];
  fx: Record<string, number>;
  sc: Record<string, number>;
  sections: Section[];
  text: string;
  notes: string;
  type: string;
  level: string;
  status: 'validated' | 'proposed' | 'frozen' | 'stale' | string;
  version: string;
  origin: string;
  element: string;
  unit?: string;
  volume?: string;
  order?: string;
  variant_group?: string;
}

export interface AgendaItem { kind: string; title: string; items: string[]; targets?: string[] }

export interface BookChapter { id: string; title: string; order: number; status: string; marche: number; lesson?: string; step?: string }
export interface Book { id: string; title: string; element: string; status: string; arc?: string; size?: number; dilemma?: string; marche: number; chapters: BookChapter[] }

export interface ReadChapter { id: string; title: string; md: string; blocks: number }

export interface Canon {
  schema: number;
  title: string;
  generated: string;
  /** Instant de l'instantané avec décalage horaire (ISO 8601) ; absent des données antérieures. */
  generated_at?: string;
  nodes: Record<string, CanonNode>;
  books: Book[];
  agenda: AgendaItem[];
  counts: { nodes: number; errors: number; warnings: number };
  marches: string[];
  effects: Record<string, string>;
  effective: Record<string, Record<string, [number, string]>>;
  chapters: ReadChapter[];
}
