# Test T02 — Maïeute, suite du niveau L0, Ludivine (avec les outils)

Date : 2026-12-08 · Statut : **en cours** · Décision Y : DY-18 (T02 sur un bout de L0, pour mesurer l'écart avec T01 ; pas d'essai par un autre modèle).

## Différence avec T01

| | T01 | T02 |
|---|---|---|
| Conduite | Claude, en suivant le protocole | Claude, en suivant **strictement** la fiche [agents/MAIEUTE.md](../agents/MAIEUTE.md) |
| Contexte | Lecture libre des sources | **Canon pack L0** (`tools/canon_pack.py --max-level L0`, 6 nœuds, `canon_pack_hash` `528eab93…`) + sources |
| Contrôle des nœuds | Revue Codex a posteriori | `tools/canon_check.py` avant toute poussée, puis revue Codex |
| Questions | Q1–Q3 du protocole L0 | Q4–Q7 du protocole L0 (lecteur, credo, formes, ton) |

## Mesure prévue

Pour chaque défaut trouvé : qui l'a trouvé (vérificateur, Gardien, Codex, Yannick) et à quel moment. Objectif : que Codex ne trouve plus rien que le studio n'ait déjà attrapé.

## Observations

- Le vérificateur a refusé de tourner sur une copie de LUDIVINE où `canon/` n'existe pas encore (branche `main`) : contrôle C0, correct. En T01, l'outil aurait répondu « PASS : 0 nœud ».

- **Défaut de la fiche trouvé par Codex (P1)** : l'étape 1 disait que ce que la Maïeute « sait déjà » deviendrait décision si l'auteur ne corrigeait pas. Or ce savoir vient en partie des sources, pas du canon : un silence aurait pu transformer une interprétation de la Maïeute en décision. La Maïeute l'a d'ailleurs appliqué au premier tour de T02 (lecteur, credo). Corrigé : les points tirés des sources restent des propositions jusqu'à validation explicite. Ni le vérificateur ni le Gardien ne pouvaient l'attraper : c'est un défaut de la fiche elle-même.

## Déroulé

| Étape | Ce qui s'est passé | Qui a attrapé quoi |
|---|---|---|
| Tour 1 | Rappel du canon, propositions (lecteur, credo), Q6 forme en options rédigées, Q7 ton | Codex : l'étape 1 de la fiche transformait un silence en validation → fiche corrigée |
| Tour 1 bis | Lecteur et credo redemandés explicitement | — |
| Réponses | « 1o / 2:3 / 3 ton sagesse d Anna. Intemporalité poétique petit prince … Messie récalcitrant de bach … » (05:27) | — |
| Écriture | L0-07 lecteur, L0-08 credo, L0-09 forme : validés ; L0-10 ton : proposé | **Vérificateur** : PASS 11 nœuds avant poussée |
| Relecture Gardien (sémantique) | La Maïeute avait glissé dans la **Décision** de L0-10 une précision à elle (« de courtes sentences… ») | **Gardien, avant poussée** : déplacée en « Proposition, non validée » (règle A6) |
| Relecture Gardien (sémantique) | L0-08 : l'élément porteur de chaque message (dans le corpus) n'est pas validé par « 1o » | **Gardien, avant poussée** : laissé en « Proposition, non validée », renvoyé à L1 |

## Bilan provisoire

- Défauts de nœuds attrapés **avant** Codex : 2 sur 2 (Gardien).
- Défaut de **conception** attrapé par Codex seulement : 1 (fiche Maïeute, étape 1). Un outil ne peut pas trouver une faille dans sa propre règle ; la revue externe reste nécessaire pour les fiches.
