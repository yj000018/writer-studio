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

*(à compléter au fil de la séance)*
