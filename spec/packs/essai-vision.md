# Extension — Essai / vision

Pour : essais civilisationnels et visions du futur (ELYSIUM, Civilizational Awakening), et tout ouvrage non romanesque argumenté.
Statut : CONCEPTION v3 · 2026-12-08 · Les sources de ces œuvres n'ont pas encore été lues pour cette spécification.

> **Note de fusion.** L'ancien studio excluait ELYSIUM et PRÉCIPITATION du corpus Writer « par simple proximité thématique ». Ce n'est plus le cas : le 7 décembre 2026, Yannick a demandé explicitement que le studio serve aussi ses essais civilisationnels. Ce qui reste vrai : les dépôts de ces œuvres restent leurs propres sources de vérité ; le studio les lit, il ne les absorbe pas.

## 1. Différence fondamentale avec la fiction

En fiction, la cohérence est interne (le canon). En essai, elle est aussi **externe** : chaque affirmation doit être traçable et son statut épistémique explicite.

## 2. Nœuds ajoutés au noyau

| Type | Rôle |
|---|---|
| `thesis` | Thèse centrale d'un volume ou d'une partie |
| `claim` | Affirmation, avec statut : `fait` · `consensus` · `débattu` · `projection` · `vision` |
| `evidence` | Donnée, étude, exemple, avec date |
| `source` | Référence (URL, ouvrage, rapport), date de consultation |
| `counterargument` | Objection sérieuse et réponse |
| `concept` | Terme défini (glossaire) |
| `scenario` | Futur possible, avec hypothèses explicites |

Liens ajoutés : `supports` · `refutes` · `assumes` · `defines` · `cites`

## 3. Arc par défaut d'un volume

Constat → diagnostic → principes → vision → chemins de transition → objections → appel.
*À remplacer par l'architecture propre d'ELYSIUM (3 échelles × 7 fondations × 38 facettes × matrice 12 étapes) quand elle sera ingérée.*

## 4. Règles de bordure par défaut

- Toute `claim` de statut `fait` ou `consensus` a au moins une `source` datée.
- Projection et vision sont signalées comme telles dans le texte.
- Chaque thèse affronte au moins une objection sérieuse.
- Aucun chiffre sans source ; aucun chiffre de mémoire.

## 5. Rôles spécifiques

| Rôle | Mission |
|---|---|
| **Vérificateur** | Recherche et date les sources, signale toute affirmation non étayée |
| **Avocat du diable** | Produit les meilleures objections contre chaque thèse |
| **Glossateur** | Maintient les définitions cohérentes sur toute l'œuvre |

## 6. Grilles ajoutées

| Critère | Question |
|---|---|
| Traçabilité | Chaque affirmation factuelle est-elle sourcée ? |
| Honnêteté épistémique | Fait, projection, vision sont-ils distingués ? |
| Force argumentative | Les objections sont-elles prises au sérieux ? |
| Clarté conceptuelle | Les termes sont-ils définis et constants ? |
