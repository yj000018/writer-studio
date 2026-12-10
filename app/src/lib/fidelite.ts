// Fidélité au storyboard, version légère de tools/canon_fidelite.py pour l'inspecteur : pour chaque section porteuse
// du bloc, part des mots pleins retrouvés dans le texte (même racine de 5 lettres, sans accents ni casse ;
// ce qui est entre parenthèses ne compte pas). Aide de lecture : l'auteur tranche.
export const FID_SECTIONS = ['Flux', 'Situation', 'Contexte', 'Visage', 'Métaphore'];
export const SEUIL = 0.6;

const STOP = new Set(['avant', 'apres', 'aussi', 'autre', 'comme', 'contre', 'depuis', 'encore', 'entre', 'leurs', 'meme', 'mais', 'parce', 'pendant', 'quand', 'quelque', 'rien', 'sans', 'selon', 'seulement', 'sous', 'toute', 'toutes', 'tous', 'trop', 'cette', 'celle', 'celui', 'ceux', 'elles', 'nous', 'vous', 'dont', 'chaque', 'votre', 'notre']);

function roots(text: string): Set<string> {
  const plain = text.replace(/\([^)]*\)/g, ' ').replace(/`[^`]*`/g, ' ').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const out = new Set<string>();
  for (const w of plain.split(/[^a-z]+/)) if (w.length >= 5 && !STOP.has(w)) out.add(w.slice(0, 5));
  return out;
}

export interface FidRow { label: string; part: number; missing: string[] }

export function fidelite(sections: { l: string; t: string }[], text: string): FidRow[] {
  const have = roots(text);
  return FID_SECTIONS.flatMap((label) => {
    const s = sections.find((x) => x.l === label);
    if (!s || !s.t.trim()) return [];
    const words = [...roots(s.t)];
    if (!words.length) return [];
    const missing = words.filter((w) => !have.has(w));
    return [{ label, part: (words.length - missing.length) / words.length, missing }];
  });
}
