import { useState } from 'react';
import type { CanonNode } from '../data/types';
import { isValid } from '../data/canon';
import { useStudio } from '../store';
import { validation } from '../lib/envois';
import { pendingValidation, stateLabel } from '../lib/traces';
import { Icon } from './Icon';

/** « Valider » avec retour visible : une fois cliqué, le bouton dit où en est la validation (toutes séances), au lieu de rester cliquable. */
export function ValidateButton({ node, label, blocked, blockedWhy, onNote }: { node: CanonNode; label: string; blocked?: boolean; blockedWhy?: string; onNote(t: string): void }) {
  const traces = useStudio((s) => s.traces);
  const send = useStudio((s) => s.send);
  const [busy, setBusy] = useState(false);
  const sent = pendingValidation(traces, node.id, node.version);
  if (isValid(node)) return <span className="tag ok"><Icon name="check" size={14} /> Validé · v{node.version}</span>;
  if (sent) {
    return (
      <span className="tag prop" role="status" title={`Clic du ${new Date(sent.at).toLocaleString('fr-CH')}`}>
        <Icon name="check" size={14} /> Validation envoyée · {stateLabel(sent)}
      </span>
    );
  }
  return (
    <button type="button" className="btn validate" disabled={busy || blocked} title={blocked ? blockedWhy : undefined}
      onClick={async () => {
        setBusy(true);
        try { await send(validation(node.id, node.title, node.version), `Validation de « ${node.title} » envoyée.`); onNote(''); }
        catch { onNote("L'envoi a échoué : dis « je valide » dans le chat."); }
        setBusy(false);
      }}>
      <Icon name="check" size={16} />{label}
    </button>
  );
}
