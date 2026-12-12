import { describe, expect, it } from 'vitest';
import type { Canon, CanonNode } from '../data/types';
import { blockMarche, blocksOf, cleanTitle, unitsOf } from '../data/canon';
import { openQuestions, parseAsk, promptFor } from '../lib/maieute';
import { fidelite } from '../lib/fidelite';
import { groupForUrls, issueOf, reponse, validation, variante } from '../lib/envois';
import { unitProgress } from '../lib/progress';
import { storyOf } from '../pages/Atelier';
import { answeredFromTraces, pendingCount, pendingValidation, stateLabel } from '../lib/traces';
import { traceOf } from '../backend';

function node(p: Partial<CanonNode> & { id: string }): CanonNode {
  return { rel: p.id + '.md', title: p.id, marche: 1, derives: [], informed: [], fx: {}, sc: {}, sections: [], text: '', notes: '', type: 'decision', level: 'L1', status: 'proposed', version: '1', origin: 'C', element: 'EAU', ...p } as CanonNode;
}

const nodes = [
  node({ id: 'V', level: 'L0', status: 'validated', title: 'Vision', sections: [{ l: 'Décision', t: 'oui' }] }),
  node({ id: 'BK', type: 'volume', title: "L'Eau" }),
  node({ id: 'U1', type: 'unit', volume: 'BK', order: '1', marche: 3, status: 'validated', title: 'U1 — La source', sections: [{ l: 'Leçon', t: 'garder' }] }),
  node({ id: 'U2', type: 'unit', volume: 'BK', order: '2', marche: 3, title: 'La pluie', sections: [{ l: 'Leçon', t: 'à poser' }, { l: 'Rythme', t: 'non décidé' }] }),
  node({ id: 'S1', type: 'storyboard_block', unit: 'U1', order: '1', marche: 4, status: 'validated', title: 'S1 — La glace', sections: [{ l: 'Flux', t: 'Ludivine ramasse la glace fondante près du torrent' }] }),
  node({ id: 'T1-A', type: 'text_block', unit: 'U1', order: '1', marche: 6, derives: ['S1'], title: 'Texte — variante A' }),
  node({ id: 'T1-D', type: 'text_block', unit: 'U1', order: '1', marche: 6, derives: ['S1'], status: 'validated', title: 'Texte', text: 'Ludivine ramassa la glace. Elle fondait.' }),
  node({ id: 'X1', type: 'exergue', unit: 'U1', marche: 6, title: 'Exergue' }),
  node({ id: 'CN', type: 'carnet', unit: 'U1', order: '1', marche: 6 }),
];
const canon = { schema: 1, title: 'T', generated: 'g', nodes: Object.fromEntries(nodes.map((n) => [n.id, n])), books: [], agenda: [], counts: {}, marches: [], effects: {}, effective: {}, chapters: [] } as unknown as Canon;

describe('canon', () => {
  it('range les blocs par ordre et par marche, sans carnet ni exergue', () => {
    const { exergues, blocks } = blocksOf(canon, 'U1');
    expect(exergues.map((n) => n.id)).toEqual(['X1']);
    expect(blocks).toHaveLength(1);
    expect(blocks[0].title).toBe('La glace');
    expect(blocks[0].byMarche[6].map((n) => n.id)).toEqual(['T1-D', 'T1-A']);
    expect(blockMarche(blocks[0])).toBe(6);
  });
  it('ordonne les unités du livre', () => {
    expect(unitsOf(canon, 'BK').map((n) => n.id)).toEqual(['U1', 'U2']);
    expect(cleanTitle('U1 — La source')).toBe('La source');
  });
  it('calcule la marche atteinte et les sections ouvertes', () => {
    expect(unitProgress(canon, canon.nodes.U1).done).toBe(6);
    expect(unitProgress(canon, canon.nodes.U2)).toMatchObject({ done: 1, open: 2 });
  });
});

describe('maïeute', () => {
  it('liste les sections à poser moins celles répondues dans la séance', () => {
    expect(openQuestions(canon, []).map((q) => q.section)).toEqual(['Leçon', 'Rythme']);
    expect(openQuestions(canon, [{ target: 'U2', section: 'Leçon', question: 'q', choice: 'x' }]).map((q) => q.section)).toEqual(['Rythme']);
  });
  it('refuse une réponse du modèle inutilisable', () => {
    const q = openQuestions(canon, [])[0];
    expect(parseAsk({ question: 'Q ?', options: [{ label: 'a' }] }, q)).toBeNull();
    expect(parseAsk({ question: 'Q ?', options: [{ label: 'a', description: 'x' }, { label: 'b' }] }, q)?.from).toBe('claude');
  });
});

describe('fidélité', () => {
  it('mesure les mots du storyboard retrouvés', () => {
    const [r] = fidelite(canon.nodes.S1.sections, canon.nodes['T1-D'].text);
    expect(r.label).toBe('Flux');
    expect(r.part).toBeGreaterThan(0.5);
    expect(r.missing).toContain('torre');
  });
});

describe('lignée', () => {
  it('remonte un texte littéraire au storyboard par le texte court', () => {
    const m5 = node({ id: 'M5', type: 'text_block', marche: 5, derives: ['S1'] });
    const m6 = node({ id: 'M6', type: 'text_block', marche: 6, derives: ['M5'] });
    const c = { nodes: { ...canon.nodes, M5: m5, M6: m6 } };
    expect(storyOf(c, m6)?.id).toBe('S1');
    expect(storyOf(c, canon.nodes.V)).toBeUndefined();
  });
});

describe('envois', () => {
  it('garde les formes lues par canon_inbox', () => {
    const r = reponse({ target: 'U2', section: 'Leçon', question: 'Q', options: [{ label: 'a', description: 'd' }, { label: 'b', description: '' }], from: 'claude' }, 0, '');
    expect(r.collection).toBe('reponses');
    expect(r.data).toMatchObject({ target: 'U2', choice: 'a : d', options: ['⭐ a', 'b'], free: false, status: 'nouveau' });
    const both = reponse({ target: 'U2', section: 'Leçon', question: 'Q', options: [{ label: 'a', description: 'd' }], from: 'claude' }, 0, 'en hiver');
    expect(both.data).toMatchObject({ choice: 'a : d — en hiver', free: true });
    expect(variante('T1-A', 'x').data).toMatchObject({ kind: 'text', target: 'T1-A' });
    expect(validation('T1-A', 'Texte', '2').data).toMatchObject({ kind: 'validation', target: 'T1-A', version: '2' });
  });
  it('découpe les issues sous la longueur d\'URL', () => {
    const many = Array.from({ length: 40 }, () => variante('T', 'mot '.repeat(80)));
    const groups = groupForUrls(many, 'g', 'o/r');
    expect(groups.length).toBeGreaterThan(1);
    expect(groups.flat()).toHaveLength(40);
    expect(issueOf(groups[0], 'g', 'o/r').body).toContain('<!-- ws-app -->');
  });
});

describe('retours d\'envoi', () => {
  it('suit une validation, ses états et les réponses déjà envoyées', () => {
    const v = traceOf(validation('U2', 'La pluie', '3'));
    const r = traceOf(reponse({ target: 'U2', section: 'Leçon', question: 'Q', options: [], from: 'canon' }, null, 'garder'));
    const t = [v, r];
    expect(pendingValidation(t, 'U2', '3')?.kind).toBe('validation');
    expect(pendingValidation(t, 'U2', '4')).toBeUndefined();
    expect(stateLabel(v)).toContain('tâche du soir');
    expect(stateLabel({ ...v, status: 'versé' })).toContain('PR');
    expect(pendingCount(t)).toBe(2);
    expect(openQuestions(canon, answeredFromTraces(t)).map((q) => q.section)).toEqual(['Rythme']);
    expect(answeredFromTraces(t)[0]).toMatchObject({ question: 'Q', choice: 'garder' });
    const old = { ...r, status: 'versé', at: '2026-12-01T10:00:00Z' };
    expect(answeredFromTraces([old], '2026-12-11T20:34:00+01:00')).toHaveLength(0);
    expect(answeredFromTraces([{ ...old, at: '2026-12-11T19:40:00Z' }], '2026-12-11T20:34:00+01:00')).toHaveLength(1);
    expect(answeredFromTraces([{ ...old, at: '2026-12-11T19:20:00Z' }], '2026-12-11T20:34:00+01:00')).toHaveLength(0);
    expect(answeredFromTraces([old], '2026-12-11 20:34')).toHaveLength(1);
    expect(answeredFromTraces([{ ...old, status: 'nouveau' }], '2026-12-11T20:34:00+01:00')).toHaveLength(1);
    expect(promptFor(canon, answeredFromTraces(t), openQuestions(canon, [])[1])).toContain('Q → garder');
  });
});

describe('traces dans le magasin', () => {
  it('fusionne l\'historique sans écraser un envoi récent, et ne garde un envoi GitHub qu\'une fois l\'issue ouverte', async () => {
    const { useStudio } = await import('../store');
    const recent = traceOf(validation('U2', 'La pluie', '3'));
    useStudio.setState({ traces: [recent] });
    useStudio.getState().mergeTraces([{ ...recent, status: 'versé' }, traceOf(variante('T1-A', 'x'))]);
    expect(useStudio.getState().traces).toHaveLength(2);
    expect(useStudio.getState().traces[0].status).toBe('nouveau');
    useStudio.setState({ traces: [{ ...recent, status: 'préparé' }] });
    useStudio.getState().confirmIssued(new Set([recent.id]));
    expect(useStudio.getState().traces[0].status).toBe('nouveau');
  });
});
