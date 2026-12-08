# Journal des décisions de Yannick (sessions de conception)

Preuve locale des décisions **Y** citées dans `spec/`. Chaque ligne donne la source, l'horodatage du message (heure de Zurich, UTC+1) et les mots de Yannick tels qu'écrits (fautes de frappe comprises), puis la portée retenue. Ce journal ne reproduit pas la conversation entière.

Source commune : session Claude `session_01FjaTHV2aZ8zrejhUzuSss3` (https://claude.ai/code/session_01FjaTHV2aZ8zrejhUzuSss3), conversation entre Yannick et Claude des 7 et 8 décembre 2026.

| Réf. | Horodatage (Zurich) | Mots de Yannick | Portée retenue | Utilisée dans |
|---|---|---|---|---|
| DY-01 | 2026-12-07 19:44 | « Je cherche une approche complètement à l'inverse, top-down, de partir depuis la vision, la mission, l'architecture globale » | Principe top-down | SPEC-v3 P1 |
| DY-02 | 2026-12-07 19:50 | « je ne cherche pas à écrire le premier des livres, je cherche à écrire l'ensemble de l'œuvre d'un coup » | Une œuvre = un graphe, projections multiples | SPEC-v3 P3 |
| DY-03 | 2026-12-07 20:00 | « faisons un méta-système pour écrire des livres. Tous les livres de l'univers, mais aussi n'importe quel autre livre » ; « en parallèle, on fera un projet civilisationnel d'écriture de livres sur le futur, donc non-roman » | Noyau générique ; extension Essai ; essais dans le périmètre | ADR-0001, pack Essai |
| DY-04 | 2026-12-07 20:00 | « parquer les listes de questions dans un tableau Notion » | Registre Notion des questions en suspens | README, SPEC-v3 §6.1 |
| DY-05 | 2026-12-07 22:04 | « 1 oui / 2 oui / 3 new depot » (réponse à : un moteur à deux modes ? mode direct objectif V1 ? spec dans un nouveau dépôt ?) | Deux modes ; mode direct objectif 2027 ; dépôt dédié | ADR-0001, SPEC-v3 §10 |
| DY-06 | 2026-12-07 22:33 | « L'idée est de faire la fusion du meilleur des deux, de ne rien perdre. S'il y a des mauvaises idées ou des choses que tu élimines, mets-le dans quelque chose qui s'appelle archive » | Mandat de fusion v3, archive des idées écartées | ADR-0002, MERGE-LOG, archive/ |
| DY-07 | 2026-12-07 22:34 | « c'est l'eau qui est le livre le plus mûr, oui, qui sera le pilote » | Livre pilote : Eau | ROADMAP-2027, pack Fiction |
| DY-08 | 2026-12-08 01:18 | « Attention gpt aussi a travaukke dessus […] Donc 3 sources!!! » | Troisième source (PR #683 de YOS) intégrée | MERGE-LOG |
| DY-09 | 2026-12-08 03:05 | « 1 2 oui » (réponse à : verser le manuscrit de test dans le dépôt ?) | Manuscrit de test versé comme contre-exemple | archive/contre-exemples/ |
| DY-10 | 2026-12-08 03:13 | « On travaille pas le livre même de suite mais on paufine le studio (garde te à bonnes q maïeutique ludi on your répondra en testant step by step le studio » | Pas de réponses en conversation aux questions L0 Ludivine ; elles sont gardées comme scénario de test du studio | PROTOCOLE-L0 |
| DY-11 | 2026-12-08 03:16 | « 2 les 2 serait le mieux non? 3 je sais pas ... reco » | Nœuds de l'œuvre dans le dépôt de l'œuvre, comptes rendus de test dans `writer-studio` | tests/, LUDIVINE ADR-0003 |
| DY-12 | 2026-12-08 03:20 | « Q3 ok » (réponse à la recommandation : stockage Markdown + frontmatter dans Git) | Stockage du graphe tranché | SPEC-v3 §4 |
| DY-13 | 2026-12-08 03:20–03:24 | Réponses L0 et « 1oui. » | L0-01 à L0-03 validés | [T01](../../tests/T01-maieute-L0-ludivine.md) |
| DY-14 | 2026-12-08 03:30 | « 1ok w je pense elle parle au lecteur .mieux non?3oui wxactement » | L0-04 validé ; maître unique = la Vie, les Divines sont ses visages (L0-05) | T01 |
| DY-15 | 2026-12-08 03:33 | « 1 oui:3 » ; « 2 1 des visage de la eau oui il apparaît aussi sœur / S autres formes a divers chapitre goutte rosée glace etc » | Voix narrative option 3 (L0-06) ; le Flocon, un des visages de l'Eau (proposé) | T01 |

Les besoins plus anciens repris par la v3 (lecteur, budget « un chapitre puis pause », famille de studios) ont leurs preuves dans le dossier de récupération ([DOSSIER-RECUPERATION.md](../../DOSSIER-RECUPERATION.md)).
