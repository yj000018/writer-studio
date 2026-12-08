# Writer Studio — Spécification v3 (fusion)

Statut : **CONCEPTION — PROPOSÉE, NON IMPLÉMENTÉE** · 2026-12-08
Propriétaire du sens : Yannick · Rédaction de la fusion : Claude
Sources fusionnées : l'**ancien studio** (AutoNovel → Writer Studio, nov.–déc. 2026, voir [dossier de récupération](../DOSSIER-RECUPERATION.md)) et la **spec v2** du 7 décembre 2026 ([archivée telle quelle](../archive/spec-v2-2026-12-07/docs/SPEC-v2.md)). Le détail de ce qui vient d'où est dans le [journal de fusion](../MERGE-LOG.md).

Convention d'origine dans les tableaux : **Y** = demande ou décision de Yannick · **H** = ancien studio (proposition historique) · **V2** = spec v2 (proposition) · **G** = travail GPT sur le rattachement Y-OS (PR #683) · **F** = apport de la fusion.

> Ce document est une **spécification de conception**. Il n'autorise aucune exécution : les barrières runtime de l'ancien studio (HTTP 503/409, lanceurs 78) restent en place jusqu'à un GO runtime distinct (voir [AGENTS.md](../AGENTS.md)).

---

## 0. Ce que la fusion retient des deux périodes

| Période | Apport central | Limite constatée |
|---|---|---|
| **Ancien studio** | Une chaîne concrète idée → fondation (monde, personnages, plan, canon, voix) → premier jet → révision adversariale → export ; la maîtrise des coûts (« un chapitre puis pause ») ; un lecteur ; des contrats proposés (frontières, provenance, états) ; une discipline de preuve | Approche *bottom-up* (on part d'un concept généré) ; aucun canon d'œuvre injecté ; succès annoncés sans preuve (texte et QA constants dans le démonstrateur) |
| **Spec v2** | Approche *top-down* (vision → méta-œuvre → … → texte) ; une œuvre = un graphe ; propagation des changements ; Maïeute ; noyau générique + extensions ; deux modes | Pas de mécanique d'exécution bornée, pas de contrats de provenance, pas de chaîne de fondation détaillée, pas d'export |

**La v3 = la colonne vertébrale top-down de la v2, équipée des organes concrets de l'ancien studio, et protégée par sa discipline de preuve.**

---

## 1. Identité et frontière

| # | Règle | Origine |
|---|---|---|
| I1 | Writer Studio est **l'atelier littéraire de Y-OS** : une application connectée qui enrichit Y-OS **sans appartenir à son cœur**. | Y (via H) |
| I2 | Il conçoit et produit des **livres et des nouvelles**, de la fiction comme de l'essai. | Y |
| I3 | Il fait partie d'une **famille de studios** : Writer (écriture), Visual (images 2D), Spatial (3D), Avatar. Writer **produit les briefs** d'illustration et de voix ; les médias sont rendus par les studios concernés. | Y (H) + F |
| I4 | Ce dépôt porte la **conception** du studio ; la gouvernance et le runtime restent dans `yj000018/YOS`. Les œuvres ont leurs propres dépôts (ex. `yj000018/LUDIVINE`), que le studio **lit** sans les normaliser. | H + V2 |
| I5 | Identité : clé `NEW:writer-studio`, parent `YW-000100`, **aucune nouvelle identité YW**. Rattachement au registre Y-OS proposé en `REVIEW_REQUIRED`, rôle `supporting` (PR #683 de `yj000018/YOS`, en attente de décision). | H + G |

---

## 2. Principes

| # | Principe | Origine |
|---|---|---|
| P1 | **Top-down** : aucun texte sans les niveaux supérieurs. | Y (V2) |
| P2 | **Le texte est la dernière couche compilée.** Yannick garde le fond et la forme ; la phrase est produite. | Y (V2) |
| P3 | **Une œuvre = un graphe** ; livres, audio, cahier, cartes, communauté sont des projections. | Y (V2) |
| P4 | **Tout changement en amont se propage**, uniquement là où il a un impact. | Y (V2) |
| P5 | **Le coach peut être en désaccord** (maïeutique avec friction). | Y + V2 |
| P6 | **Chaque décision porte son origine** et son pourquoi. | V2 + H (séparation demande / proposition) |
| P7 | **Chaque correction devient une règle.** | V2 |
| P8 | **Noyau générique, extensions par genre.** | V2, validé Y |
| P9 | **Un moteur, deux modes** : auteur et direct, sur le même canon. | V2, validé Y |
| P10 | **Toute exécution est bornée et budgétée**, et les bornes sont contrôlées par l'exécuteur, pas par l'interface. | Y (« ne pas manger le crédit ») + H |
| P11 | **Pas de fausse réussite.** Un générateur ne s'auto-certifie pas ; un statut inconnu reste inconnu ; un score sans audit traçable n'est pas un score. | H (leçon du démonstrateur) + F |
| P12 | **Juste assez de gouvernance** : la discipline de preuve protège la création, elle ne la remplace pas. | V2 + F |

---

## 3. Niveaux et artefacts

Les niveaux v2 sont conservés ; les **artefacts de fondation** de l'ancien studio y trouvent leur place.

| Niveau | Contenu | Artefacts (dont hérités) | Porte |
|---|---|---|---|
| **L0 Vision** | Mission, transformation visée, public, credo, ton, interdits | `L0-vision.md` | Yannick |
| **L1 Méta-œuvre** | Arc global, progression, révélation finale, personnages et monde transversaux, bible | `world.md` (H), `characters.md` (H), `canon.md` (H), `voice.md` + diapason (H « voice fingerprint » + V2) | Yannick |
| **L2 Volume** | Thème/élément, dilemme → résolution, joyau, identité visuelle et sonore | `L2-<volume>.md` | Yannick |
| **L3 Arc des unités** | Unités placées, étape du dilemme, porte, clé | `outline.md` par volume (H) = nœuds `unit` (V2) | Yannick (survol) |
| **L4 Association** | Leçon × motif × situation × credo | nœuds `binding` | Studio + échantillon |
| **L5 Storyboard** | Script télégraphique | `storyboard/<unit>.md` | Studio + échantillon |
| **L6 Texte** | Prose | `text/<unit>.md` | Critiques → Yannick |
| **L7 Production** | Briefs d'illustration et de voix, exports | `media/` · exports Markdown, PDF, EPUB, LaTeX (H) | Studio |

**Canon pack** (V2) = **CONTEXT-PACK** (H) : le contexte compilé des niveaux supérieurs, obligatoire pour toute génération. Les deux périodes avaient trouvé la même idée sous deux noms ; la v3 garde **canon pack** et cite CONTEXT-PACK comme alias historique.

**Entrée rapide** (H, conservée comme mode secondaire) : pour une nouvelle courte ou un test, partir d'un thème → générer 1 à 5 concepts → choisir → fondation minimale. Le studio fabrique alors un L0–L3 minimal *explicitement marqué « provisoire »* avant toute prose. Pour une œuvre majeure, l'entrée normale reste la maïeutique.

---

## 4. Modèle de données

Le graphe v2 (fichiers Markdown + frontmatter dans Git, index dérivé, index vectoriel) est conservé : voir [SPEC v2 §3](../archive/spec-v2-2026-12-07/docs/SPEC-v2.md). La v3 y ajoute les **objets d'exécution et de preuve** de l'ancien studio, détaillés dans [CONTRATS-v3.md](CONTRATS-v3.md) :

| Couche | Objets | Origine |
|---|---|---|
| Œuvre (graphe) | `work`, `volume`, `unit`, `beat`, `credo`, `motif`, `situation`, `character`, `place`, `rule`, `decision`, `promise`, `question`, `exemplar` | V2 |
| Exécution | `RunRequest`, `Run` (avec `limits`, `approval_ref`, `state`) | H (PROP-RUN-01, PROP-IDENTITY-01) |
| Preuve | `Artifact` (hash SHA-256, provenance), `AuditReceipt`, `IntegrationReceipt` | H (PROP-IDENTITY-01) |

Provenance d'un artefact (H) : `generated-run` · `human-written` · `historical-recovered` · `fixture` · `static-demo`. Seul `generated-run` peut porter un reçu d'exécution ; un texte constant ne devient jamais `generated-run`.

---

## 5. Rôles

Les rôles v2 sont conservés et rattachés aux **agents nommés de l'ancien studio** (Y-OS).

| Rôle v3 | Mission | Agent historique (H) | Étape historique |
|---|---|---|---|
| **Maïeute** | Questionne, fait émerger, consigne les décisions, conteste | — (nouveau, V2) ; interlocutrice de reporting : Lakshmi | — |
| **Mémoire / contexte** | Assemble le canon pack depuis le graphe et la mémoire | Narada (rappel) | CONTEXT-PACK |
| **Architecte** | Structure, équilibre, progression, promesses | Brahma (structuration) | MANIFEST-ARCS |
| **Tisserand** | Matrice d'association, doublons, trous | — (V2) | — |
| **Scénariste** | Storyboard télégraphique | — (V2) | — |
| **Générateur** | Variantes de prose depuis storyboard + canon pack | Sarasvati / Writing Bot | CH-DRAFT |
| **Critiques** | Évaluation par grilles ; **édition adversariale, panel de lecteurs, coupes** | Parvati (audit) + panel AutoNovel | QA-AND-TUNING |
| **Gardien du canon** | Règles exécutables, rejets, promesses, contradictions | — (V2) | — |
| **Propagateur** | Impact d'un changement amont | — (V2) | — |
| **Producteur** | Briefs média, exports, dépôt canonique | Visual/voix (studios voisins) | CANONICAL-STORAGE |

Règle (H, renforcée) : **le rôle qui produit n'évalue pas son propre texte**, et l'audit produit un `AuditReceipt` lié au hash de l'artefact.

---

## 6. Boucles

### 6.1 Conception (haut) — V2

Maïeute → réponse de Yannick → décision consignée → Architecte propage → contradiction ? → question en suspens (registre Notion) → niveau figé.

### 6.2 Production (bas) — fusion

```mermaid
flowchart LR
    RQ["RunRequest<br/>(limites + approbation)"] --> CP["Canon pack"] --> G["Générateur : N variantes"]
    G --> CR["Critiques : grilles + édition adversariale"] --> GC{"Gardien du canon"}
    GC -- rejet motivé --> G
    GC -- ok --> AU["Audit indépendant → AuditReceipt"] --> Y["Yannick compare / choisit (échantillon)"]
    Y --> V["Artefact validé (hash)"] --> P["Production : briefs média, exports"]
    Y -- correction --> RU["Nouvelle règle / réglage"] --> CP
```

Toutes les flèches de génération et de révision consomment le budget du `Run` ; l'atteinte d'une borne arrête le run proprement (état `blocked`), sans continuer au chapitre suivant.

### 6.3 Apprentissage — V2

Corrections → règles ; diapason de 10–20 passages validés (calibration T1 2027).

---

## 7. Exécution bornée et budget

Issu du besoin explicite de Yannick (« s'arrêter à un chapitre, pour ne pas manger le crédit ») et du contrat proposé PROP-RUN-01.

| Règle | Origine |
|---|---|
| Chaque run déclare ses limites : unités max, cycles de révision max, durée, tokens, coût. **Une limite absente = refus**, jamais « illimité ». | H |
| Les limites sont vérifiées **avant chaque appel** par l'exécuteur ; retry ou modèle de repli ne contournent pas le plafond. | H |
| Modes d'exécution : `single_unit` (calibration, tests), `volume` (après gel L3), `work` (après gel de tous les L3), `direct` (requête unitaire du mode direct, sans écriture dans le canon). Le mode « tout en un sans arrêt » n'existe pas par défaut. | H + F |
| Un seul écrivain par unité ; idempotence ; écritures atomiques ; aucun écrasement d'un texte validé. | H |
| Publication, ingestion mémoire, clôture de ticket et commit Git sont des **effets séparés**, chacun avec son reçu. | H |
| Rapport de coût par run (consommé vs plafond) visible dans l'interface. | F |

Valeurs de budget : **à décider par Yannick** (question en suspens). Aucune valeur par défaut n'est fixée ici.

---

## 8. Évaluation

Grilles noyau v2 (conformité canon, fonction, progression, promesses, voix, tics d'IA, oralité) **+ apports de l'ancien studio** :

| Ajout | Origine |
|---|---|
| Étiquettes de coupe localisées : `OVER-EXPLAIN` (sur-explication), `REDUNDANT` (redondance) | H |
| Édition adversariale : un critique cherche activement les faiblesses, un autre défend | H |
| Panel de lecteurs simulés (profils définis par œuvre, ex. enfant / adulte au cœur d'enfant) | H + F |
| Score de fondation (L1–L3) distinct du score de prose (L6) | H |
| Fiche d'évaluation avec preuve : artefact + hash, version précédente, paramètres connus, auteur réel, observations localisées | H (gabarit proposé) |

Liste noire des tics d'IA : [SPEC v2 §6.1](../archive/spec-v2-2026-12-07/docs/SPEC-v2.md), reprise intégralement.

---

## 9. Propagation — V2

Changement amont → nœuds aval marqués `stale` → rapport d'impact (niveaux, coût estimé, textes validés touchés) → choix de Yannick → régénération des seuls nœuds `stale`, **dans un run budgété** (§7).

---

## 10. Deux modes — V2, précisé

| | Mode auteur | Mode direct |
|---|---|---|
| Canon | Lecture et écriture | **Lecture seule** (frontière « lecture pure » de H) ; la génération passe par des runs `direct` plafonnés, sans écriture dans le canon ([CONTRATS-v3 §1](CONTRATS-v3.md)) |
| Exécution | Runs budgétés, validés | Requêtes unitaires plafonnées |
| Exemples | Pentalogie Ludivine, essais | « Demander à Ludivine », My Magic Story Book |
| Objectif | 2027 | T4 2027 (validé Y) |

---

## 11. Interface

| Fonction | Origine |
|---|---|
| **Lecteur** : lire l'existant, lien direct vers le bon texte, téléchargement ; métadonnées réelles ou `null`, jamais inventées ; pas de page vide trompeuse | Y (H) |
| Navigation du graphe par zoom ; curseurs nommés ; comparaison A/B/C ; annotations → règles ; tableau d'impact | V2 |
| **Statuts honnêtes** : opérationnel / pending / indisponible, cliquable vs informatif | Y (H) |
| Suivi d'un run : phase, unités produites, budget consommé, arrêt demandé | H |
| Point d'entrée depuis le portail Y-OS | Y (H) |

---

## 12. Paquet multimodal par unité — V2

Texte, exergues, briefs d'illustration (avec ancres visuelles), indications audio, delta d'état (promesses semées/récoltées), auto-contrôle. Le paquet est un `Artifact` avec hash et provenance (§4).

---

## 13. Hors périmètre

- Exécuter, réactiver ou tester le runtime historique (voir [AGENTS.md](../AGENTS.md)).
- Rendre les images et l'audio (studios Visual / voix) ; Writer fournit les briefs.
- SaaS multi-utilisateur, facturation, marketplace, publication automatique (non demandés ; non interdits pour toujours).
- Évaluation psychologique des lecteurs.
