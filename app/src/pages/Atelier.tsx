import { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom';
import { useStudio } from '../store';
import { blockMarche, blocksOf, cleanTitle, isValid, MARCHE_LABEL, OPEN, section, unitsOf } from '../data/canon';
import type { CanonNode } from '../data/types';
import { Prose } from '../components/Prose';
import { Icon } from '../components/Icon';
import { fidelite, SEUIL } from '../lib/fidelite';
import { validation, variante } from '../lib/envois';

const HIDDEN = /^(Source|Validation|Révision|Revalidation)\b/;
const MARCHES = [3, 4, 5, 6, 7];

export function Atelier() {
  const canon = useStudio((s) => s.canon)!;
  const setCtx = useStudio((s) => s.setCtx);
  const params = useParams();
  const [search] = useSearchParams();
  const wanted = search.get('v'); // variante nommée par le lien (palette, « Relire les propositions »)
  const nav = useNavigate();

  const units = useMemo(() => canon.books.flatMap((b) => unitsOf(canon, b.id)), [canon]);
  const unit = canon.nodes[params.unit ?? ''] ?? units.find((u) => blocksOf(canon, u.id).blocks.length) ?? units[0];
  const { exergues, blocks } = useMemo(() => (unit ? blocksOf(canon, unit.id) : { exergues: [], blocks: [] }), [canon, unit]);
  // /atelier : reprendre l'écriture au premier bloc ; /atelier/:unit : la vue d'ensemble du chapitre (ses sections, « Valider »).
  const order = params.order ? Number(params.order) : params.unit ? 0 : blocks[0]?.order ?? 0;
  const slot = blocks.find((b) => b.order === order);
  const marche = params.marche ? Number(params.marche) : slot ? Math.max(3, blockMarche(slot) || 3) : 0;

  const variants = slot ? slot.byMarche[marche] ?? [] : [];
  const [vid, setVid] = useState('');
  useEffect(() => setVid(variants.find((v) => v.id === wanted)?.id ?? pickDefault(variants)?.id ?? ''), [unit?.id, order, marche, wanted]); // eslint-disable-line react-hooks/exhaustive-deps
  const selected = variants.find((v) => v.id === vid) ?? pickDefault(variants);

  useEffect(() => {
    if (!unit) setCtx({ view: 'atelier', target: '', targetTitle: '' });
    else setCtx({ view: 'atelier', target: slot ? (selected?.id ?? unit.id) : unit.id, targetTitle: slot ? slot.title : cleanTitle(unit.title) });
  }, [unit, slot, selected, setCtx]);

  if (!unit) return <div className="page"><div className="empty">Aucun chapitre dans le canon.</div></div>;
  const go = (o: number, m?: number) => nav(`/atelier/${unit.id}/${o}${m ? `/${m}` : ''}`);
  const book = canon.nodes[unit.volume ?? ''];

  return (
    <div className="atelier">
      <aside aria-label="Plan">
        <div className="navlabel" style={{ paddingTop: 0 }}>{book ? cleanTitle(book.title) : 'Chapitres'}</div>
        <nav className="outline" aria-label="Chapitres et blocs">
          {units.map((u) => {
            const isCur = u.id === unit.id;
            const bl = isCur ? blocks : [];
            return (
              <div key={u.id}>
                <Link to={`/atelier/${u.id}`} className={isCur && !slot ? 'on' : isCur ? '' : 'dim'} style={isCur ? { fontWeight: 600 } : undefined}>{u.order} · {cleanTitle(u.title)}</Link>
                {isCur && exergues.length > 0 && <span className="mute" style={{ display: 'block', padding: '4px 8px 4px 20px', fontStyle: 'italic' }}>Exergue</span>}
                {bl.map((b) => (
                  <Link key={b.order} to={`/atelier/${u.id}/${b.order}`} className={b.order === order && slot ? 'on' : ''} style={{ paddingLeft: 20 }}>
                    {b.order} · {b.title}
                  </Link>
                ))}
              </div>
            );
          })}
        </nav>
      </aside>

      <main>
        <div className="between">
          <nav className="crumbs" aria-label="Fil d'Ariane">
            {book && <>{cleanTitle(book.title)} › </>}Ch. {unit.order} · {cleanTitle(unit.title)}{slot && <> › <b>Bloc {slot.order} · {slot.title}</b></>}
          </nav>
          <Link to="/" className="btn sm" aria-label="Retour à Piloter"><Icon name="back" size={14} />Piloter</Link>
        </div>
        {slot ? <BlockEditor key={`${unit.id}-${order}-${marche}`} slot={slot} marche={marche} node={selected} onPick={setVid} onMarche={(m) => go(order, m)} /> : <UnitView unit={unit} blocks={blocks} />}
      </main>

      <Inspector node={slot ? selected : unit} />
    </div>
  );
}

function pickDefault(ns: CanonNode[]): CanonNode | undefined { return ns.find(isValid) ?? ns[0]; }

function BlockEditor({ slot, marche, node, onPick, onMarche }: { slot: ReturnType<typeof blocksOf>['blocks'][number]; marche: number; node?: CanonNode; onPick(id: string): void; onMarche(m: number): void }) {
  const variants = slot.byMarche[marche] ?? [];
  const [compare, setCompare] = useState(false);
  // Le brouillon reste lié au nœud d'où il part : changer de variante ou de marche l'abandonne (jamais envoyé ailleurs).
  const [draftOf, setDraftOf] = useState<{ id: string; text: string } | null>(null);
  const draft = draftOf && draftOf.id === node?.id ? draftOf.text : null;
  const setDraft = (t: string | null) => setDraftOf(t === null || !node ? null : { id: node.id, text: t });
  const backend = useStudio((s) => s.backend);
  const [note, setNote] = useState('');

  const isProse = (n?: CanonNode) => !!n && (n.type === 'text_block' || n.type === 'exergue');
  const letter = (n: CanonNode) => (n.id.match(/-([A-Z])$/)?.[1] ?? `v${n.version}`);

  const startDraft = () => {
    if (!node) return;
    setDraft(isProse(node) ? node.text : node.sections.filter((s) => !HIDDEN.test(s.l)).map((s) => `${s.l} : ${s.t}`).join('\n'));
    setNote('');
  };
  const sendDraft = async () => {
    if (!node || !backend || !draftOf || draftOf.id !== node.id || !draftOf.text.trim()) return;
    try { await backend.send(variante(draftOf.id, draftOf.text)); setDraft(null); setNote(backend.sentNote); }
    catch { setNote("L'envoi a échoué : copie ton texte dans le chat."); }
  };
  const validate = async () => {
    if (!node || !backend) return;
    try { await backend.send(validation(node.id, node.title, node.version)); setNote(`Validation envoyée. ${backend.sentNote}`); }
    catch { setNote("L'envoi a échoué : dis « je valide » dans le chat."); }
  };

  return (
    <>
      <div className="marches" role="tablist" aria-label="Marches du bloc">
        {MARCHES.map((m) => {
          const ns = slot.byMarche[m] ?? [];
          const v = ns.find(isValid);
          const state = v ? (ns.length > 1 ? `validé · ${letter(v)}` : `validé${v.version !== '1' ? ' v' + v.version : ''}`) : ns.length ? `${ns.length} proposé${ns.length > 1 ? 's' : ''}` : 'à faire';
          return (
            <button key={m} type="button" role="tab" aria-selected={m === marche} className={'marche' + (ns.length ? '' : ' none')} onClick={() => onMarche(m)}>
              <small>MARCHE {m}</small><b>{MARCHE_LABEL[m]}</b><span>{state}</span>
            </button>
          );
        })}
      </div>

      {variants.length > 1 && (
        <div className="row">
          <span className="mute small">Variantes</span>
          {variants.map((v) => (
            <button key={v.id} type="button" className={'chip' + (v.id === node?.id ? ' on' : '')} onClick={() => onPick(v.id)}>
              {letter(v)}{isValid(v) ? ' · retenue ✓' : ''}
            </button>
          ))}
          <button type="button" className="btn sm" style={{ marginLeft: 'auto' }} onClick={() => setCompare((c) => !c)}>{compare ? 'Une seule' : 'Comparer côte à côte'}</button>
        </div>
      )}

      {!node ? (
        <div className="empty">
          Rien à la marche {marche} pour ce bloc.<br />
          {slot.byMarche[marche - 1]?.some(isValid) ? 'La marche du dessous est validée : demande une proposition dans le chat ou depuis l\'onglet IA.' : 'Valide d\'abord la marche du dessous.'}
        </div>
      ) : draft !== null ? (
        <div className="sheet">
          <label htmlFor="draft" className="h2" style={{ display: 'block', marginBottom: 8 }}>Ta variante de « {cleanTitle(node.title)} »</label>
          <textarea id="draft" className="field" rows={16} value={draft} onChange={(e) => setDraft(e.target.value)} style={{ fontFamily: isProse(node) ? 'var(--serif)' : undefined, fontSize: isProse(node) ? 17 : 14, lineHeight: 1.6 }} />
          <div className="row" style={{ marginTop: 10 }}>
            <button type="button" className="btn primary" onClick={sendDraft}>Envoyer comme variante</button>
            <button type="button" className="btn" onClick={() => setDraft(null)}>Annuler</button>
            <span className="mute small">Elle arrive au canon en proposition, à côté de l'actuelle.</span>
          </div>
        </div>
      ) : compare && variants.length > 1 ? (
        <div style={{ display: 'grid', gridTemplateColumns: `repeat(${Math.min(variants.length, 2)}, minmax(0, 1fr))`, gap: 12 }}>
          {variants.map((v) => (
            <div key={v.id} className="sheet" style={{ padding: 20 }}>
              <div className="row" style={{ marginBottom: 8 }}><b>{letter(v)}</b>{isValid(v) && <span className="tag ok">retenue</span>}</div>
              {isProse(v) ? <div style={{ fontSize: 15 }}><Prose text={v.text} /></div> : <Fields node={v} />}
            </div>
          ))}
        </div>
      ) : isProse(node) ? (
        <article className="sheet"><Prose text={node.text} exergue={node.type === 'exergue'} /></article>
      ) : (
        <Fields node={node} />
      )}

      {node && draft === null && (
        <div className="vbar">
          <span className="mute small" aria-live="polite">
            {note || (isValid(node) ? `Validée · v${node.version}` : `Proposée · v${node.version} · en attente de ta validation`)}
          </span>
          <button type="button" className="btn" onClick={startDraft}>Proposer une variante</button>
          <button type="button" className="btn validate" disabled={isValid(node)} onClick={validate}>
            <Icon name="check" size={16} />{isValid(node) ? 'Validée' : 'Valider cette version'}
          </button>
        </div>
      )}
    </>
  );
}

function Fields({ node }: { node: CanonNode }) {
  const fs = node.sections.filter((s) => !HIDDEN.test(s.l));
  if (!fs.length) return <div className="empty">Ce nœud n'a pas de sections.</div>;
  return (
    <div className="fields">
      {fs.map((s, i) => (
        <div key={s.l + i} className={'field-card' + (OPEN.test(s.t) ? ' open' : '')}>
          <div className="k">{s.l}</div>
          <div className="v">{OPEN.test(s.t) ? <span className="tag todo">à poser</span> : s.t.replace(/`/g, '')}</div>
        </div>
      ))}
    </div>
  );
}

function UnitView({ unit, blocks }: { unit: CanonNode; blocks: ReturnType<typeof blocksOf>['blocks'] }) {
  const backend = useStudio((s) => s.backend);
  const [note, setNote] = useState('');
  const open = unit.sections.filter((s) => OPEN.test(s.t)).length;
  return (
    <>
      <div className="sheet" style={{ padding: 24 }}>
        <div className="between">
          <h1 className="h1" style={{ fontSize: 24 }}>{cleanTitle(unit.title)}</h1>
          <span className={'tag ' + (isValid(unit) ? 'ok' : 'prop')}>{isValid(unit) ? 'validé' : 'proposé'}</span>
        </div>
        <p style={{ fontFamily: 'var(--serif)', fontSize: 16, color: 'var(--ink-2)', margin: '10px 0 0' }}>{section(unit, 'Leçon')}</p>
      </div>
      {blocks.length > 0 && (
        <div className="row" aria-label="Blocs du chapitre">
          <span className="small mute">Blocs</span>
          {blocks.map((b) => <Link key={b.order} className="chip" to={`/atelier/${unit.id}/${b.order}`}>{b.order} · {b.title} · marche {blockMarche(b) || '—'}</Link>)}
        </div>
      )}
      <Fields node={unit} />
      <div className="vbar">
        <span className="mute small" aria-live="polite">{note || (open ? `${open} section${open > 1 ? 's' : ''} à poser : la Maïeute te les présente une à une.` : 'Ossature complète.')}</span>
        {open > 0 && <Link className="btn primary" to={`/maieute?cible=${unit.id}`}>Poser dans la Maïeute</Link>}
        <button type="button" className="btn validate" disabled={isValid(unit) || open > 0}
          title={open > 0 ? 'Pose d\'abord les sections ouvertes' : undefined}
          onClick={async () => { if (!backend) return; await backend.send(validation(unit.id, unit.title, unit.version)); setNote(`Validation envoyée. ${backend.sentNote}`); }}>
          <Icon name="check" size={16} />{isValid(unit) ? 'Validé' : 'Valider ce chapitre'}
        </button>
      </div>
    </>
  );
}

/** Le storyboard source d'un nœud, en remontant les textes intermédiaires (marche 6 → marche 5 → storyboard), comme canon_fidelite.sources(). */
export function storyOf(canon: { nodes: Record<string, CanonNode> }, node: CanonNode): CanonNode | undefined {
  const seen = new Set<string>([node.id]);
  let frontier = [...node.derives];
  for (let depth = 0; depth < 4 && frontier.length; depth++) {
    const next: string[] = [];
    for (const id of frontier) {
      const n = canon.nodes[id];
      if (!n || seen.has(id)) continue;
      seen.add(id);
      if (n.type === 'storyboard_block') return n;
      next.push(...n.derives);
    }
    frontier = next;
  }
  return undefined;
}

function Inspector({ node }: { node?: CanonNode }) {
  const canon = useStudio((s) => s.canon)!;
  const backend = useStudio((s) => s.backend);
  const [tab, setTab] = useState<'ctx' | 'fid' | 'style' | 'ia'>('ctx');
  const parent = node ? storyOf(canon, node) ?? canon.nodes[node.derives[0] ?? ''] : undefined;
  const fid = node && parent && node.text ? fidelite(parent.sections, node.text) : [];
  const eff = node ? canon.effective[node.id] ?? canon.effective[node.unit ?? ''] ?? {} : {};
  const [ask, setAsk] = useState('');
  const [aiOut, setAiOut] = useState('');
  const [busy, setBusy] = useState(false);

  const runAi = async () => {
    if (!backend?.ai || !node || !ask.trim()) return;
    setBusy(true); setAiOut('');
    try {
      const r = await backend.ai.json(`Tu aides un auteur français sur un bloc de son livre. Tu proposes, tu ne décides jamais. Profil de style : ${Object.entries(eff).map(([k, v]) => `${canon.effects[k] ?? k} ${v[0]}`).join(', ') || 'non réglé'}. Jamais de morale énoncée ni de solennité.\n\nBloc : ${node.title}\n${node.text || node.sections.map((s) => s.l + ' : ' + s.t).join('\n')}\n\nDemande de l'auteur : ${ask}\n\nRéponds en JSON : {"text":"…la proposition…","why":"…une phrase…"}`) as { text?: string; why?: string };
      setAiOut(r?.text ? `${r.text}${r.why ? `\n\n— ${r.why}` : ''}` : 'Pas de proposition utilisable.');
    } catch { setAiOut("L'assistant n'a pas répondu."); }
    setBusy(false);
  };

  return (
    <aside className="ctx" aria-label="Inspecteur">
      <div className="seg" role="tablist" aria-label="Panneaux" style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)' }}>
        {([['ctx', 'Contexte'], ['fid', 'Fidélité'], ['style', 'Style'], ['ia', 'IA']] as const).map(([k, l]) => (
          <button key={k} type="button" role="tab" aria-selected={tab === k} onClick={() => setTab(k)}>{l}</button>
        ))}
      </div>
      {!node ? <p className="mute small">Choisis un bloc ou un chapitre.</p> : tab === 'ctx' ? (
        <>
          {parent && (
            <section>
              <h2 className="h2" style={{ fontSize: 13, marginBottom: 8 }}>Au-dessus : {cleanTitle(parent.title)}</h2>
              {parent.sections.filter((s) => !HIDDEN.test(s.l)).slice(0, 8).map((s, i) => (
                <p key={i} className="small" style={{ margin: '0 0 6px', color: 'var(--ink-2)' }}><b>{s.l} :</b> {s.t.replace(/`/g, '')}</p>
              ))}
            </section>
          )}
          <section>
            <h2 className="h2" style={{ fontSize: 13, marginBottom: 8 }}>Provenance</h2>
            <p className="small mute" style={{ margin: 0 }}>{node.notes || 'Pas de note.'}</p>
            <p className="small mute">Fichier : <code>{node.rel}</code> · v{node.version} · origine {node.origin === 'Y' ? 'Yannick' : 'assistant'}</p>
          </section>
        </>
      ) : tab === 'fid' ? (
        <section>
          <h2 className="h2" style={{ fontSize: 13, marginBottom: 8 }}>Fidélité au storyboard</h2>
          {fid.length ? fid.map((r) => (
            <div key={r.label} className="meter" title={r.missing.length ? 'Manquent : ' + r.missing.join(', ') : ''}>
              <span className="small">{r.label}</span><i><b className={r.part < SEUIL ? 'low' : ''} style={{ width: `${Math.round(r.part * 100)}%` }} /></i>
              <span className="small mute" style={{ textAlign: 'right' }}>{Math.round(r.part * 100)} %</span>
            </div>
          )) : <p className="small mute">Pour un texte (marches 5 et 6) qui dérive d'un storyboard.</p>}
          <p className="small mute">Estimation par mots : sous 60 %, l'image a peut-être été rendue autrement. Tu tranches.</p>
        </section>
      ) : tab === 'style' ? (
        <section>
          <h2 className="h2" style={{ fontSize: 13, marginBottom: 8 }}>Profil de style effectif</h2>
          {Object.keys(eff).length ? (
            <div className="pills">{Object.entries(eff).map(([k, [v, scope]]) => <span key={k} title={`réglé sur : ${scope}`}>{canon.effects[k] ?? k} {v}</span>)}</div>
          ) : <p className="small mute">Aucun réglage validé ne s'applique ici.</p>}
        </section>
      ) : (
        <section style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          <label htmlFor="ask" className="h2" style={{ fontSize: 13 }}>Demander à l'assistant</label>
          {backend?.ai ? (
            <>
              <textarea id="ask" className="field" rows={3} value={ask} onChange={(e) => setAsk(e.target.value)} placeholder="Ex. : resserre le deuxième paragraphe, garde « un pied dans chaque monde »" />
              <button type="button" className="btn primary" disabled={busy || !ask.trim()} onClick={runAi}>{busy ? 'L\'assistant écrit…' : 'Proposer'}</button>
              {aiOut && <div className="small" style={{ whiteSpace: 'pre-wrap', background: 'var(--sunk)', padding: 10, borderRadius: 8 }}>{aiOut}</div>}
              <p className="small mute">Il propose ; rien n'entre au canon sans ta validation.</p>
            </>
          ) : <p className="small mute">L'assistant n'est disponible que dans l'app ouverte depuis claude.ai.</p>}
        </section>
      )}
    </aside>
  );
}
