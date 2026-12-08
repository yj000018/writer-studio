# ADR-0001 — Noyau générique, extensions par genre, deux modes

Date : 2026-12-07 · Statut : **Accepté** (validé par Yannick en session : [DY-03, DY-05](JOURNAL-DECISIONS-Y.md))

## Contexte

Le Writer Studio doit produire la pentalogie Ludivine, des essais civilisationnels non romanesques, et alimenter des expériences interactives (communauté Ludivine, My Magic Story Book). Le premier test de génération a produit un texte hors canon, validé à tort.

## Décision

1. Un **noyau** commun : graphe de l'œuvre, niveaux L0–L7, décisions avec origine, questions en suspens, propagation, évaluation.
2. Des **extensions par genre** : Fiction initiatique, Essai / vision (d'autres plus tard).
3. **Deux modes** sur le même canon : auteur (lecture/écriture, validé) et direct (lecture seule, à la demande). Le mode direct est un objectif 2027.
4. Le studio vit dans un **dépôt dédié** `writer-studio`, distinct des dépôts d'œuvres, qui restent les sources de vérité de leur contenu.

## Conséquences

- Les dépôts d'œuvres (LUDIVINE, elysium-book…) sont lus, jamais normalisés par le studio.
- Le canon produit par le studio doit être stocké de façon lisible par le mode direct (Markdown + frontmatter + index).
- Toute génération exige un canon pack complet ; sinon refus.
