# Writer Studio — Mapping v1 : orchestrer credo, éléments, chapitres, histoires, métaphores et visages

> Statut : **modèle validé par Yannick le 2026-12-08, réponse reçue entre 15:49 et 15:51** (boutons « ⭐ Oui, valider » pour la cellule `binding`, « ⭐ Avertissements » pour les règles, « ⭐ Mapping puis curseurs » ; journal DY-30). Les seuils N et K restent à fixer. Demande de Yannick du 2026-12-08 (15:48), texte original en annexe « Source de la demande » : un module dédié pour **choisir, définir, prioriser et mapper** les éléments du credo avec les éléments, les chapitres, les histoires, les métaphores et les visages ; varier les métaphores et les éléments pour **ne pas se répéter** ; garder la **cohérence** et l'**ascension** d'un chapitre à l'autre.
> Place dans la spécification : c'est le niveau **L4 Association** de SPEC-v3 §3 (nœuds `binding` : leçon × motif × situation × credo), entre l'ossature (L3) et le storyboard (L5).

## 1. Les inventaires (ce qu'on mappe)

Chaque inventaire est fait de nœuds canon déjà validés, ou à créer par la Maïeute :

| Inventaire | Nœuds | Exemple Ludivine |
|---|---|---|
| Messages du credo | décision L0-08 (7 messages), un poids par message | « Tu es l'eau qui se souvient… » |
| Éléments / livres | `volume` (L2) | Eau, Terre, Feu, Air, Éther |
| Chapitres | `unit` (L3), rangés par l'arc | 12 par livre |
| Histoires / situations | `situation` | le flocon serré dans le poing |
| Métaphores / motifs | `motif` (bibliothèque par élément, plus des motifs universels) | la main, la goutte, la braise |
| Visages | `teacher` | le Flocon |

## 2. La cellule de mapping : le nœud `binding` (L4)

Un `binding` dit : **dans ce chapitre, tel message du credo est porté par telle histoire, à travers telle métaphore, avec tel visage, à telle intensité.**

| Champ | Sens |
|---|---|
| `ws_unit` | le chapitre |
| Message | numéro du message du credo |
| Situation | `situation` (l'histoire concrète) |
| Métaphore | `motif` |
| Visage | `teacher` (facultatif) |
| Rôle | **introduit** · **approfondit** · **culmine** · **écho** |
| Intensité | 1 à 5 : la marche d'ascension du message |

Comme tout nœud : proposé par le studio, validé par l'auteur, propagé s'il change.

## 3. Les règles d'orchestration (contrôle C12 : avertissements, l'auteur tranche)

| Règle | Contrôle |
|---|---|
| **Couverture** | chaque message apparaît au moins N fois dans l'œuvre, et chaque livre fait **culminer** au moins un message |
| **Priorités** | le nombre d'apparitions d'un message suit son poids (un message majeur revient plus souvent) |
| **Non-répétition** | une même métaphore ne porte pas deux fois le même message ; une métaphore n'est pas utilisée plus de K fois ; jamais deux chapitres de suite sur le même couple message × métaphore |
| **Économie par la variation** | un même message est exprimé par des métaphores **différentes** d'un élément à l'autre (indice de diversité par message) |
| **Ascension** | pour chaque message, l'intensité ne redescend pas au fil des chapitres d'un livre (sauf rôle « écho »), et la culmination arrive tard dans l'arc |
| **Cohérence d'élément** | une métaphore appartient à l'élément du livre, ou est marquée universelle (la main, le souffle) |
| **Équilibre** | au plus 2 messages portés par chapitre ; pas de chapitre sans message |

## 4. Les vues et l'aide au choix

- **La grille** : messages × chapitres, colorée par intensité ; on voit les trous, les doublons et les fils qui montent.
- **Les fils** : pour un message, la suite de ses métaphores et intensités à travers les cinq livres (l'ascension se lit d'un coup d'œil).
- **Les alertes** : chaque règle violée, avec la cellule en cause.
- **Les suggestions** : le studio propose des cellules qui comblent un trou en respectant les règles (métaphore encore inutilisée pour ce message, intensité juste au-dessus de la précédente). Ce sont des **propositions** : l'auteur choisit.

## 5. Ordre de travail proposé (maïeutique)

1. **Prioriser les messages** : poids de chacun (majeur, moyen, discret).
2. **Affinités** message × élément : quel élément porte le mieux quel message (proposition déjà notée dans L0-08), et quel livre fait culminer quoi.
3. **Bibliothèque de métaphores** par élément, plus les universelles.
4. **Fils d'ascension** : pour chaque message, ses marches d'un livre à l'autre.
5. **Remplir les chapitres** : une à deux cellules par chapitre, avec suggestions et alertes.

## 6. Outils à construire

`canon_mapping.py` (grille, fils, alertes C12, suggestions), gabarit `templates/mapping/binding.md`, jeu d'essai fictif. Tout reste local, sans réseau ni prose générée.

## Annexe — Source de la demande

Message de Yannick, session `session_01FjaTHV2aZ8zrejhUzuSss3`, 2026-12-08 à 15:48 (heure de Zurich), reproduit tel quel, fautes de frappe comprises :

> « Pour les mapping on a un modulE dédié / Map elements de credo avec elements et chapitre et histoire et métaphore et visage etc / But choisir et définir ces. Risques les prioritkser et les mapper au mieux...une économie peut etre donnee par diff métaphore ou elements il faudra bien orchestrer ca pour ne pas se répéter et garder cohérence elements t et Ascension entre cbapitre »

Lecture de l'assistant, que Yannick a validée par le modèle (DY-30) : « Risques » lu comme « ceux-ci » (les éléments du credo) ; « économie » lu comme variation des métaphores et des éléments. Tout le reste de ce document (inventaires, cellule `binding`, règles, seuils) est une proposition de l'assistant ; seuls le modèle de cellule, le choix des avertissements et l'ordre « mapping puis curseurs » sont validés (DY-30).
