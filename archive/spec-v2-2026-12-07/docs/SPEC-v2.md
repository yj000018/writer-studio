# Writer Studio — Spécification v2 (noyau)

Statut : DRAFT · 2026-12-07 · Propriétaire du sens : Yannick · Rédaction : Claude (propositions marquées `IA`)

---

## 0. Pourquoi une v2

Le test « L'Enfant et la Toile du Monde » (deux chapitres générés successivement) a montré le problème central : **le studio écrit sans ossature**. Le texte est fluide et continu, mais :

- il ignore le canon (héroïne « Maïa » au lieu de Ludivine, aucune Divine, gabarit de chapitre absent) ;
- le validateur l'a déclaré « conforme au canon Y-OS » : il vérifie la forme, pas l'œuvre ;
- l'épiphanie est complète dès le chapitre 1 : pas d'arc, pas de dilemme, chapitres répétitifs ;
- tics d'IA massifs (« non pas X : Y », énumérations par trois, adjectif sur chaque nom).

La v2 inverse la logique : **rien ne se génère sans les niveaux supérieurs**, et tout ce qui est généré est vérifié contre eux.

---

## 1. Principes

| # | Principe | Origine |
|---|---|---|
| P1 | **Top-down** : vision → méta-œuvre → livre → chapitre → association → storyboard → texte → production. Aucun saut de niveau. | Y |
| P2 | **Le texte est la dernière couche compilée.** L'humain garde le fond et la forme ; la phrase est produite. | Y |
| P3 | **Une œuvre = un graphe unique** ; livres, audio, cahier, cartes, communauté sont des projections. | Y |
| P4 | **Tout changement en amont se propage** jusqu'au texte déjà écrit, uniquement là où il a un impact. | Y |
| P5 | **Le coach peut être en désaccord.** La maïeutique vaut par sa friction. | Y + IA |
| P6 | **Chaque décision porte son origine** (`Y` canon / `IA` proposition) et son pourquoi. | IA (repris de My Magic Story Book) |
| P7 | **Chaque correction humaine devient une règle** (canon ou réglage de style). | IA |
| P8 | **Noyau générique, extensions par genre.** | IA, validé Y |
| P9 | **Un moteur, deux modes** : auteur (canon) et direct (génération à la demande sur le même canon). | IA, validé Y |
| P10 | **Juste assez de gouvernance.** Le studio produit ; il ne parque pas la création derrière des gates de provenance. | IA |

---

## 2. Niveaux

| Niveau | Contenu | Artefact figé | Porte de validation |
|---|---|---|---|
| **L0 Vision** | Mission, transformation visée chez le lecteur, public, credo, ton, interdits | `canon/L0-vision.md` | Yannick |
| **L1 Méta-œuvre** | Nombre de volumes, arc global, progression de conscience, révélation finale, numérologie, personnages transversaux, bible transversale | `canon/L1-oeuvre.md` + nœuds | Yannick |
| **L2 Volume** | Thème/élément, dilemme → résolution, joyau, identité visuelle et sonore | `canon/L2-<volume>.md` | Yannick |
| **L3 Arc des unités** | Les N unités (chapitres) placées, étape du dilemme, porte, clé, profondeur | nœuds `unit` | Yannick (survol) |
| **L4 Association** | Matrice : leçon × métaphore/forme × situation × article du credo | nœuds `binding` | Studio + revue échantillon |
| **L5 Storyboard** | Script télégraphique : scènes, beats, image clé, exergue, moment audio | `storyboard/<unit>.md` | Studio + revue échantillon |
| **L6 Texte** | Prose | `text/<unit>.md` | Studio (Critiques) → Yannick en fin de cycle |
| **L7 Production** | Illustrations, audio, mise en page, dérivés | `media/` | Studio |

Règle : une génération au niveau *n* reçoit **obligatoirement** le contexte compilé des niveaux 0…*n-1* qui la concernent (« canon pack »). Sans canon pack complet : refus de générer.

---

## 3. Modèle de données — le graphe de l'œuvre

### 3.1 Stockage (proposition `IA`, à trancher : WSQ « modèle de données »)

- **Source de vérité** : fichiers Markdown + frontmatter YAML dans Git (lisibles par Obsidian et YOS Reader), un fichier par nœud.
- **Index dérivé** : graphe reconstruit à chaque commit (JSON), et index vectoriel pour la recherche sémantique (mémoire vectorielle Y-OS).
- Pas de base de graphe dédiée en V1 : Git + index suffit tant qu'on reste sous ~10⁴ nœuds.

### 3.2 Types de nœuds (noyau)

| Type | Rôle |
|---|---|
| `work` | L'œuvre (ex. pentalogie) |
| `volume` | Un livre |
| `unit` | Une unité (chapitre, section d'essai) |
| `beat` | Un temps à l'intérieur d'une unité (perle, phase, tempo) |
| `credo` | Un article de ce que l'auteur veut transmettre |
| `motif` | Métaphore, forme, image, allégorie |
| `situation` | Expérience vécue, scène possible |
| `character` | Personnage ou présence |
| `place` | Lieu |
| `rule` | Règle de bordure exécutable (ton, interdit, contrainte) |
| `decision` | Décision consignée (origine, pourquoi, date, statut) |
| `promise` | Ce qui est semé et doit être récolté (setup → payoff) |
| `question` | Question en suspens (miroir du registre Notion) |
| `exemplar` | Passage du diapason (validé par Yannick) |
| `artifact` | Texte, storyboard, image, audio produits |

### 3.3 Types de liens

`derives_from` · `incarnates` (motif → credo) · `prepares` · `resolves` · `pays_off` (→ promise) · `contradicts` · `depends_on` · `illustrates` · `voices` · `blocks` (question → nœud)

### 3.4 Frontmatter minimal d'un nœud

```yaml
id: LUD-L3-EAU-05
type: unit
level: L3
origin: Y | IA
status: proposed | validated | frozen | stale
derives_from: [LUD-L2-EAU, LUD-L1]
depends_on: [WSQ-013]
version: 3
updated: 2026-12-07
```

`stale` = un nœud amont a changé ; régénération ou revue requise.

---

## 4. Rôles (agents)

Ancrés sur les six modes déjà définis dans `LUDIVINE/_ARCHITECTURE_SERIE.md` (Exploration, Structure, Draft, Tissage, Révision, Credo-check), généralisés.

| Rôle | Mission | Écrit dans | Mode d'origine |
|---|---|---|---|
| **Maïeute** | Questionne l'auteur par protocole et par niveau, fait émerger, consigne les décisions avec leur pourquoi, ose contester | `decision`, `question`, L0–L2 | Exploration |
| **Architecte** | Structure, équilibre du graphe, progression de profondeur, couverture du credo, semis des promesses | L1–L4 | Structure |
| **Tisserand** | Construit la matrice d'association (L4), détecte doublons et trous, propose des motifs | `binding` | Tissage |
| **Scénariste** | Produit le storyboard télégraphique (L5) | L5 | — |
| **Générateur** | Produit plusieurs variantes de texte à partir du storyboard et du canon pack | L6 | Draft |
| **Critiques** | Évaluent selon des grilles explicites (§6) ; classent et motivent | rapports | Révision |
| **Gardien du canon** | Applique les `rule` ; rejette ; vérifie promesses et contradictions | verdicts | Credo-check |
| **Propagateur** | Calcule l'impact d'un changement amont, marque `stale`, planifie la régénération | statuts | — |
| **Producteur média** | Briefs et génération d'illustrations/audio après validation du texte | L7 | — |

Orchestration proposée : rôles Paperclip, exécution Hermes, mémoire vectorielle Y-OS, canon dans Git. *(Capacités exactes de ces outils non vérifiées ici.)*

---

## 5. Boucles

### 5.1 Boucle de conception (haut)

```mermaid
flowchart LR
    Q["Maïeute questionne"] --> R["Yannick répond"] --> D["Décision consignée<br/>(origine + pourquoi)"] --> A["Architecte propage dans le graphe"] --> C{"Contradiction ?"}
    C -- oui --> W["Question en suspens (Notion)"] --> Q
    C -- non --> F["Niveau figé"]
```

### 5.2 Boucle de production (bas)

```mermaid
flowchart LR
    CP["Canon pack"] --> G["Générateur : 3 variantes"] --> CR["Critiques : grilles"] --> GC{"Gardien du canon"}
    GC -- rejet motivé --> G
    GC -- ok --> Y["Yannick compare / choisit (échantillon)"] --> V["Texte validé"] --> M["Production média"]
    Y -- correction --> RU["Nouvelle règle ou réglage"] --> CP
```

### 5.3 Apprentissage

- Toute remarque (« trop solennel », « plus de silence ») est généralisée par le Gardien en `rule` ou en réglage de curseur, soumise à Yannick, puis injectée dans tous les canon packs suivants.
- Le **diapason** : 10–20 passages courts validés par Yannick pendant la calibration (T1 2027) ; servent d'exemples de génération et d'étalon d'évaluation.

---

## 6. Évaluation — grilles noyau

Chaque critère : note 1–5 + justification citée. Seuil de passage configurable par œuvre.

| Critère | Question |
|---|---|
| Conformité canon | Personnages, monde, gabarit, niveau amont respectés ? |
| Fonction | L'unité accomplit-elle sa porte / sa clé / sa leçon assignée ? |
| Progression | Plus profond que l'unité précédente ? Rien de répété ? |
| Promesses | Les promesses dues sont-elles semées / récoltées ? |
| Voix | Conforme au diapason et aux curseurs ? |
| Tics d'IA | Liste noire (§6.1) absente ? |
| Oralité | Se dit-il bien à voix haute (livre audio) ? |

### 6.1 Liste noire de départ (extensible)

« non pas X : Y » répété · énumérations par trois en série · « nul X, nul Y » · ouverture faussement profonde (« sept ans, ou peut-être sept mille ») · précisions inventées qui sonnent vrai · adjectif sur chaque nom · métaphores convenues (cathédrale, symphonie, pouls de la terre) · anglicismes de traduction (« expérimenter » pour *to experience*) · narrateur qui explique la leçon.

---

## 7. Propagation des changements

1. Un nœud amont change (nouvelle version).
2. Le Propagateur parcourt les liens `derives_from` / `depends_on` descendants et marque `stale`.
3. Il produit un **rapport d'impact** : nœuds touchés par niveau, coût estimé de régénération, textes validés concernés.
4. Yannick choisit : régénérer, réviser localement, ou accepter l'écart (décision consignée).
5. Seuls les nœuds `stale` sont régénérés.

---

## 8. Deux modes

| | Mode auteur | Mode direct |
|---|---|---|
| Rythme | Lent, cycles de validation | Temps réel |
| Sortie | Canon + livres + médias | Pages ou réponses à la demande |
| Lecture du canon | Lecture et écriture | Lecture seule |
| Exemples | Les 5 livres Ludivine, essais | « Demander à Ludivine », regard de Ludivine, My Magic Story Book |
| Composants communs | Bible, état narratif, générateur structuré, validateur, pipeline média | idem |

Exigence V1 (validée Y) : le mode direct est un objectif 2027, pas seulement un horizon. Il démarre après la calibration du canon (voir roadmap).

Garde-fous du mode direct : pas de profilage psychologique des lecteurs ; observations éventuelles = opt-in, agrégées, non diagnostiques (cf. *Story Insights* dans My Magic Story Book).

---

## 9. Interface d'influence (pour Yannick)

- **Navigation du graphe par zoom** : œuvre → volume → unité → beat.
- **Curseurs nommés** par œuvre (ex. solennité ↔ légèreté, image ↔ réflexion, silence ↔ densité), persistés comme paramètres du canon pack.
- **Comparaison A/B/C** de variantes avec les notes des Critiques.
- **Annotations** sur un texte ou un nœud → converties en règle ou en question.
- **Tableau d'impact** après chaque changement amont.

---

## 10. Paquet multimodal par unité (sortie du Générateur)

```yaml
unit: LUD-L3-EAU-05
text: "…"
exergue: ["…"]          # mots/phrases mis en exergue (cartes, mise en page)
image_briefs: [ { scene: "…", anchors: [ludivine-dos, divine-eau] } ]
audio: { tempo: lent, pauses: [ "après exergue" ], voix: narratrice }
state_delta: { promises_sown: [], promises_paid: [], questions_opened: [] }
self_check: { porte: ok, cle: ok, rules_violated: [] }
```

---

## 11. Hors périmètre V2

- Réécriture du corpus existant (le corpus Ludivine reste source, il est *lu*, pas normalisé).
- Publication, marketing, communauté : conçus comme projections, pas construits dans le studio en V1.
- Toute évaluation psychologique des lecteurs.
