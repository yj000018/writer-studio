# Writer Studio — Contrats v3

Statut : **NOUVEAU / PROPOSÉ / NON ACCEPTÉ / NON IMPLÉMENTÉ** · 2026-12-08

Fusion des contrats proposés par l'ancien studio ([interfaces et contrats §9](../docs/architecture/02-interfaces-et-contrats.md)) et du modèle de graphe de la [spec v2](../archive/spec-v2-2026-12-07/docs/SPEC-v2.md). Rien ici n'est implémenté ni n'autorise une exécution.

---

## 1. Trois frontières (PROP-BOUNDARY-01, conservé)

1. **Lecture pure** : statut, catalogue, artefacts, graphe. Aucune mutation, aucun appel fournisseur, aucune sélection implicite. Le mode direct lit le canon **uniquement** par cette frontière.
2. **Préparation** : décisions, nœuds du graphe, demandes de run. Chaque mutation porte l'identité de l'œuvre et la révision attendue.
3. **Exécution autorisée** : run borné avec limites, approbation, idempotence. Publication, mémoire, ticket et Git sont des étapes séparées avec reçu.

**Mode direct** : il génère (réponses, pages à la demande) via la frontière 3, en mode `direct` : requête unitaire plafonnée, sous une autorisation permanente bornée (plafonds par requête et par période), **sans aucune écriture dans le canon** ni dans le graphe. Ses sorties sont des `Artifact` de provenance `generated-run`, hors canon.

## 2. Objets

### 2.1 Graphe de l'œuvre (V2)

Un fichier Markdown + frontmatter par nœud. Types de nœuds et de liens : [SPEC v2 §3](../archive/spec-v2-2026-12-07/docs/SPEC-v2.md). Frontmatter minimal :

```yaml
id: LUD-L3-EAU-05
type: unit
level: L3
origin: Y | IA
status: proposed | validated | frozen | stale
derives_from: [LUD-L2-EAU]
depends_on: []
version: 3
```

### 2.2 Exécution et preuve (H, PROP-IDENTITY-01, adapté)

| Objet | Champs minimaux | Changement v3 |
|---|---|---|
| `WorkRef` | `work_id`, `repository`, `canon_version` | Remplace `Book` : une œuvre peut compter plusieurs volumes |
| `RunRequest` | `request_id`, `work_id`, `target_nodes[]`, `mode` (`single_unit` / `volume` / `work` / `direct`), `limits`, `effects`, `approval_ref` | `target_nodes` pointe des nœuds du graphe |
| `Run` | `run_id`, `request_id`, `state`, `consumed`, `canon_pack_hash` | Le hash du canon pack prouve le contexte utilisé |
| `Artifact` | `artifact_id`, `run_id`, `node_id`, `kind`, `media_type`, `sha256`, `provenance` | Lié à un nœud du graphe |
| `AuditReceipt` | `audit_id`, `artifact_sha256`, `criteria_version`, `reviewer`, `verdict`, `evidence_refs` | `reviewer` ≠ rôle générateur |
| `IntegrationReceipt` | `operation_id`, `run_id`, `target` (git, mémoire, ticket, publication), `state`, `error` | Inchangé |

Provenance : `generated-run` · `human-written` · `historical-recovered` · `fixture` · `static-demo`.

### 2.3 Exemple de demande (non exécutable)

```json
{
  "schema": "writer.run-request/v3",
  "request_id": "EXEMPLE",
  "work_id": "LUDIVINE",
  "mode": "single_unit",
  "target_nodes": ["LUD-L3-EAU-01"],
  "limits": {
    "max_units": 1,
    "max_variants": 3,
    "max_revision_cycles": "A_DECIDER",
    "max_duration_seconds": "A_DECIDER",
    "max_total_tokens": "A_DECIDER",
    "max_cost": "A_DECIDER"
  },
  "effects": { "git_write": false, "memory_ingest": false, "issue_close": false, "publish": false },
  "approval_ref": "A_DECIDER"
}
```

Une valeur `A_DECIDER` doit être **rejetée**, jamais traitée comme illimitée.

## 3. Machine d'états (PROP-STATE-01, conservé)

```text
draft_request → awaiting_approval → authorized → queued → running
running → completed_unpublished | blocked | failed | cancelled
completed_unpublished → awaiting_audit → approved_for_publication → published
```

Ajout v3 : un nœud dont l'amont change passe à `stale` ; seule une nouvelle `RunRequest` le régénère.

## 4. Façade de lecture (PROP-READ-01, adapté)

| Route illustrative | Fonction |
|---|---|
| `GET /api/writer/v1/status` | Capacités effectives, mode, fraîcheur ; inconnu = `null` |
| `GET /api/writer/v1/works` | Œuvres connues et version du canon |
| `GET /api/writer/v1/works/{work_id}/graph` | Nœuds et liens (lecture seule) |
| `GET /api/writer/v1/artifacts/{artifact_id}` | Octets immuables, hash vérifiable |
| `GET /api/writer/v1/runs/{run_id}` | État, consommation, reçus |

## 5. Ce qui n'est pas repris

Les deux dialectes historiques (`idx`/`i`, `cycles`/`max_cycles`, `full`/`full_auto`) et les routes GET qui modifient l'état : voir [idées écartées](../archive/IDEES-ECARTEES.md). Les barrières runtime historiques restent en place tant qu'aucun GO runtime n'est donné.
