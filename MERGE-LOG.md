# Journal de fusion — Writer Studio v3

Date : 2026-12-08 · Mandat : Yannick, 2026-12-07 (« faire la fusion du meilleur des deux, ne rien perdre, archiver ce qui sort ») · Opérateur : Claude

## Sources

| Source | Période | Emplacement |
|---|---|---|
| **H** — Ancien studio (AutoNovel → Writer Studio), dossier récupéré par Manus | nov.–déc. 2026 | [DOSSIER-RECUPERATION.md](DOSSIER-RECUPERATION.md), `docs/`, `evidence/` (inchangés) |
| **V2** — Spec v2 rédigée avec Yannick | 2026-12-07 | [archive/spec-v2-2026-12-07/](archive/spec-v2-2026-12-07/README.md) (verbatim) |
| **G** — Travail GPT sur le rattachement du dépôt au canon Y-OS (PR #683 de `yj000018/YOS`) | 2026-12-07/08 | Audit transmis par Yannick ; PR non lue directement (dépôt YOS non accessible à cette session) |

Apport de G retenu dans la v3 : l'identité du projet. Writer Studio garde la clé `NEW:writer-studio`, le parent `YW-000100`, `project_id: null`, **sans nouvelle identité YW** ; son rattachement au registre Y-OS est proposé en `REVIEW_REQUIRED`, rôle `supporting` (décision soumise à Yannick dans la PR #683). G ne contient pas de contenu de conception du studio ; il n'y a donc rien à archiver de cette source.

Point d'attention : la PR #683 référence le commit `7ae55ae` de ce dépôt comme preuve d'inventaire. Pousser la v3 créera un nouveau commit ; il faudra vérifier que l'inventaire Y-OS accepte un HEAD plus récent ou actualiser la preuve.

Critère d'arbitrage : en cas de conflit, les décisions explicites les plus récentes de Yannick priment (top-down, graphe, deux modes, noyau + extensions, Yannick gardien du sens). Ce que H apporte de compatible entre dans la v3.

## Correspondances

| Thème | Ancien studio (H) | Spec v2 (V2) | Résultat v3 |
|---|---|---|---|
| Identité | App connectée hors cœur Y-OS ; famille Writer/Visual/Spatial/Avatar | Dépôt dédié, noyau générique | **Fusion** : les deux ([SPEC-v3 §1](spec/SPEC-v3.md)) |
| Entrée | Thème → concepts → fondation | Maïeute top-down L0 → L3 | **V2**, entrée rapide H conservée en mode secondaire ; X01 archivé |
| Fondation | `world`, `characters`, `outline`, `canon`, empreinte de voix | Bible, diapason | **Fusion** : artefacts H placés dans les niveaux V2 (§3) |
| Contexte de génération | CONTEXT-PACK | Canon pack | **Même idée** : nom « canon pack », alias historique cité |
| Rôles | Narada, Brahma, Sarasvati, Parvati, Lakshmi | Maïeute, Architecte, Tisserand, Scénariste, Générateur, Critiques, Gardien, Propagateur, Producteur | **Fusion** : rôles V2 rattachés aux agents H (§5) |
| Révision | Adversariale, panel, coupes `OVER-EXPLAIN` / `REDUNDANT` | Grilles, liste noire de tics | **Fusion** (§8) |
| Coûts | « Un chapitre puis pause » ; PROP-RUN-01 | Absent | **H**, généralisé en exécution bornée (§7) ; mode `full_auto` archivé (X02) |
| Preuve | Provenance, `AuditReceipt`, inconnu = `null` | Origine des décisions | **Fusion** ; QA constante archivée (X03) |
| Contrats | PROP-BOUNDARY, IDENTITY, READ, RUN, STATE | Frontmatter du graphe | **Fusion** ([CONTRATS-v3](spec/CONTRATS-v3.md)) ; dialectes et GET mutants archivés (X06) |
| Graphe et propagation | Absent | Complet | **V2** |
| Deux modes | Absent | Auteur + direct | **V2**, le mode direct utilise la frontière « lecture pure » de H |
| Interface | Lecteur, statuts honnêtes, suivi de run | Zoom du graphe, curseurs, A/B, annotations | **Fusion** (§11) |
| Exports | Markdown, LaTeX, EPUB, PDF | Paquet multimodal | **Fusion** (§3, §12) |
| Périmètre | ELYSIUM exclu ; audio et illustration hors périmètre | Essais inclus ; livres audio illustrés | **V2** (décisions Y récentes) ; X08, X09 archivés |
| Gouvernance | Quarantaine, levée documentaire, gates | « Juste assez » | **Fusion** : barrières runtime conservées, gouvernance allégée pour la conception (P12) ; X10 archivé |
| Feuille de route | Backlog de reprise documentaire | Roadmap 2027 | **V2** complétée : qualification de l'exécution bornée au T1, exports et audit au T3 |

## Fichiers

| Action | Fichier |
|---|---|
| Créé | [spec/SPEC-v3.md](spec/SPEC-v3.md), [spec/CONTRATS-v3.md](spec/CONTRATS-v3.md), [spec/decisions/ADR-0002-fusion-v3.md](spec/decisions/ADR-0002-fusion-v3.md), [archive/IDEES-ECARTEES.md](archive/IDEES-ECARTEES.md), [archive/README.md](archive/README.md), ce journal |
| Repris de V2 et complété | [spec/packs/fiction-initiatique.md](spec/packs/fiction-initiatique.md), [spec/packs/essai-vision.md](spec/packs/essai-vision.md), [spec/ROADMAP-2027.md](spec/ROADMAP-2027.md), [spec/decisions/ADR-0001-noyau-generique-deux-modes.md](spec/decisions/ADR-0001-noyau-generique-deux-modes.md) |
| Archivé verbatim | `archive/spec-v2-2026-12-07/` |
| Renommé sans modification | `README.md` (dossier de récupération) → [DOSSIER-RECUPERATION.md](DOSSIER-RECUPERATION.md) |
| Réécrit | [README.md](README.md) (nouveau point d'entrée) |
| Complété | [AGENTS.md](AGENTS.md) (§0 sur le mandat de conception v3 ; règles existantes inchangées) |
| Non modifiés | `docs/`, `evidence/`, `templates/`, `tools/`, `PROJECT.md` |

## Effets non produits

Aucune exécution de code historique, aucun appel à un endpoint, aucune génération de prose, aucune modification des barrières runtime, aucune écriture dans `evidence/`.

## Questions ouvertes nées de la fusion

Ajoutées au registre Notion *Writer Studio — Questions en suspens* : budgets par run ; sort du runtime historique (GO runtime ou remplacement) ; stockage du graphe.
