# ADR-0002 — Fusion de l'ancien studio et de la spec v2 en v3

Date : 2026-12-08 · Statut : **Proposé** (mandat de fusion donné par Yannick le 2026-12-07 ; contenu à valider)

## Contexte

Deux conceptions du Writer Studio existent, issues de deux périodes : l'ancien studio (AutoNovel → Writer Studio, novembre–décembre 2026, récupéré dans ce dépôt) et la spec v2 rédigée avec Yannick le 7 décembre 2026. Yannick demande d'en faire la meilleure fusion, sans rien perdre, en archivant ce qui est écarté.

## Décision

1. **Colonne vertébrale** : celle de la v2 (top-down, graphe, propagation, Maïeute, noyau + extensions, deux modes), parce qu'elle reflète les décisions les plus récentes et explicites de Yannick.
2. **Organes repris de l'ancien studio** : chaîne de fondation (monde, personnages, plan, canon, voix), révision adversariale et panel, étiquettes de coupe, exports, lecteur et statuts honnêtes, famille de studios, agents nommés Y-OS, contrats de frontières, de provenance et d'états, exécution bornée et budgétée.
3. **Leçons reprises** : pas d'auto-certification, inconnu = `null`, effets séparés avec reçus.
4. **Écarts** : voir [archive/IDEES-ECARTEES.md](../../archive/IDEES-ECARTEES.md). Rien n'est supprimé : la spec v2 est archivée telle quelle et le dossier de récupération reste en place.
5. **Barrières runtime inchangées** : la v3 est une conception ; aucune exécution n'est autorisée par elle.

## Conséquences

- Le point d'entrée du dépôt devient [spec/SPEC-v3.md](../SPEC-v3.md) ; le dossier de récupération devient la référence historique ([DOSSIER-RECUPERATION.md](../../DOSSIER-RECUPERATION.md)).
- Les budgets (`A_DECIDER`) et le sort du runtime historique sont des décisions de Yannick, inscrites au registre des questions.
