# Extension — Fiction initiatique

Pour : *Ludivine & les Divines*, et toute fiction dont le but est une transformation intérieure du lecteur.
Statut : CONCEPTION v3 · 2026-12-08 (repris de la spec v2, complété par la fusion)

## 1. Nœuds ajoutés au noyau

| Type | Rôle |
|---|---|
| `teacher` | Présence enseignante (Divine, guide, maître). Porte un dilemme. |
| `dilemma` | Blessure existentielle d'un élément / d'un volume, avec sa résolution |
| `revelation` | Joyau révélé (fin de volume, fin d'œuvre) |
| `gaze` | **Le regard** du personnage principal : ce qu'il remarque, comment il questionne, ce qu'il ne fait jamais. Partagé par le mode auteur et le mode direct. |
| `signature` | Trait commun semé chez plusieurs `teacher` pour préparer une révélation d'unité |
| `practice` | Exercice ou pratique (ex. pranayama) — germe du cahier de leçons |
| `visual_anchor` | Repères visuels invariants (ex. Ludivine de dos, robe bleue, nœud rose) |

## 2. Gabarits fournis

### 2.1 Arc de volume (12 unités) — par défaut

1–3 formes simples, émerveillement · 4–6 approfondissement, première tension du dilemme · 7–8 crise, chaos, peur · 9–10 subtil, intériorisation · 11 l'enseignant parle · 12 l'élément se reconnaît (résolution du dilemme).
*Dérivé des tables des matières existantes sur ludivine.manus.space.*

### 2.2 Gabarit d'unité — deux candidats à réconcilier (WSQ « gabarit de chapitre »)

| Canon site (3 phases × 2 tempos) | Canon Knowledge (9 perles) | Template d'histoire (repo) |
|---|---|---|
| Étincelle | Seuil d'entrée | Scène d'ouverture |
| Questionnement : question intérieure → question à la Divine | Éveil sensoriel · Confrontation | Rencontre / Question |
| Méditation : contemplation → imprégnation | Traversée · Révélation · Émerveillement | Réponse du guide (métaphore) |
| Réalisation : intégration → sagesse | Compréhension · Incarnation | Bascule intérieure |
| Mystère | Mystère d'ouverture | Clôture contemplative |

Proposition `IA` : un seul gabarit à 9 beats, compatible avec les trois, + **règles de variation** (§4) pour éviter 60 chapitres identiques.

### 2.3 Principe fractal (proposition `IA`, WSQ à créer)

Le même motif initiatique (seuil → 7 marches → ouverture) s'applique à l'unité, au volume et à l'œuvre. L'Architecte vérifie que chaque échelle en est une instance.

### 2.4 Artefacts de fondation (hérités de l'ancien studio)

| Artefact historique | Contenu dans la fiction initiatique | Niveau |
|---|---|---|
| `world.md` | Le monde : lieux, saisons, lois de la nature, ce qui est possible | L1 |
| `characters.md` | Personnage principal (`gaze`), enseignants (`teacher`), personnages secondaires | L1 |
| `canon.md` | Règles invariantes, signature commune des enseignants, révélations | L1 |
| `voice.md` + diapason | Voix narrative, curseurs, passages de référence validés | L1 |
| `outline.md` | Arc des 12 unités d'un volume | L3 |

### 2.5 Panel de lecteurs simulés (proposition)

Profils par défaut pour la révision adversariale : enfant de 8 ans (lisibilité, émerveillement) · adulte au cœur d'enfant (profondeur, double lecture) · lecteur sceptique (détecte le prêche et le kitsch) · auditeur (le texte lu à voix haute).

## 3. Règles de bordure par défaut (à valider)

- La leçon émerge d'une question, d'un étonnement ou d'un paradoxe ; jamais d'explication magistrale.
- L'enseignant répond par métaphore ou par expérience, pas par définition.
- Naïveté permise, infantilisme interdit ; humour léger autorisé.
- Le personnage principal ne nomme pas les concepts (non-dualité, conscience) avant que le lecteur les ait ressentis.
- Une seule phrase d'exergue par unité, au sommet de la leçon.
- Le dilemme du volume n'est résolu qu'à l'unité 12.

## 4. Règles de variation (contre la monotonie)

- Au moins 3 types d'ouverture différents par volume (action, dialogue, image, silence…).
- Au moins 2 unités par volume où le personnage échoue, a peur ou se trompe.
- Varier la longueur des unités (± 40 %).
- Au moins 1 unité par volume vue sous un autre angle (une forme de l'élément, un autre personnage).

## 5. Grilles d'évaluation ajoutées

| Critère | Question |
|---|---|
| Expérience avant concept | Le lecteur ressent-il avant qu'on lui nomme ? |
| Regard | Le `gaze` est-il respecté (questions, étonnement, jamais savant) ? |
| Dilemme | L'unité fait-elle avancer le dilemme d'un pas, ni plus ni moins ? |
| Puissance de transformation | Un lecteur adulte peut-il vivre un déplacement intérieur ? |
| Double lecture | Lisible enfant, bouleversant adulte ? |

## 6. Application Ludivine — état de départ

| Ossature | Contient | Source |
|---|---|---|
| **A — fond** | Credo (120 items, 12 clusters), 7 messages fondamentaux, ~34 histoires et fragments, guide « le Flocon » | `LUDIVINE/_CREDO_MATRIX.md`, `_MESSAGES_FONDAMENTAUX.md`, `_ARCHITECTURE_SERIE.md` |
| **B — forme** | 4 Divines (Prakriti) + Éther (Purusha), 5 dilemmes, 7 révélations, 60 chapitres titrés (4 volumes), canon narratif, numérologie 60 → 1 | site, `🗺️ MIND MAP — Ludivine.md`, Notion « Ludivine — Knowledge » |

Livre pilote : **l'Eau** (décision Y, 2026-12-07).

Le texte de test « L'Enfant et la Toile du Monde » (héroïne Maïa) ne fait pas partie du canon. Il sert de **contre-exemple** : ce que produit un studio sans canon pack (voir [idées écartées](../../archive/IDEES-ECARTEES.md)). Provenance, à ne pas confondre :

- **Chapitre « L'Œil de la Feuille et le Regard du Ciel »** : seul texte acquis dans ce dépôt, constante codée en dur dans le démonstrateur ([LIT-06](../../docs/research/02-catalogue-des-livrables.md)).
- **Chapitre « Le Miroir de l'Eau et le Souffle des Racines »** : présent seulement dans le manuscrit que Yannick a transmis à Claude le 2026-12-07 ; non versé dans ce dépôt, provenance non corroborée par le dossier de récupération.
- **« La Toile Invisible » / « Le Miroir d'Eau »** (deux chapitres, 3 130 mots) : annoncés, **non récupérés** ([LIT-07](../../docs/research/02-catalogue-des-livrables.md)).

Premier chantier : **fusionner A et B** au niveau L4 (chaque leçon de B rattachée à des items du credo de A ; chaque histoire de A placée dans une unité de B). Contradictions déjà relevées : registre Notion.
