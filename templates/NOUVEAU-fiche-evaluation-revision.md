# NOUVEAU — Fiche documentaire d’évaluation et de révision

> **NOUVEAU / PROPOSÉ / NON ACCEPTÉ / NON RETROUVÉ.** Gabarit créé le 7 décembre 2026. Il n’est pas le prompt d’évaluation d’AutoNovel ou de Parvati et ne reconstitue pas leur barème. Il sert à documenter une revue sur des artefacts existants, si cette revue est autorisée séparément. Aucun score, seuil, avis, signature ou verdict n’est prérempli. **Aucune nouvelle prose ni révision littéraire n’est demandée par ce fichier.**

## 1. Dossier de preuve

| Champ proposé | Valeur à établir |
|---|---|
| ID de fiche | [À renseigner] |
| Brief et demande source | [Lien local + ID / lignes] |
| Artefact examiné | [Chemin acquis] |
| Version / blob / hash | [Identifiant effectivement connu] |
| Version antérieure, si disponible | [Lien + identité / absente] |
| Prompt ayant produit l’artefact | [Acquis / pointeur seul / absent] |
| Paramètres de génération connus | [Sources précises / inconnus] |
| Rapport historique à examiner | [Lien + ID / absent] |
| Auteur réel de cette revue | [À renseigner au moment d’une revue effective] |
| Date réelle de revue | [À renseigner ; pas la date d’un modèle de fiche] |
| Portée de la revue | [Statique documentaire / lecture humaine / autre explicitement autorisé] |

## 2. Statut de la revue

**Avant toute revue effective : NON ÉVALUÉ.**

[Choisir et justifier ultérieurement un statut documentaire : non évalué / preuves insuffisantes / observations produites / décision de validation consignée séparément. Ne pas transformer ces catégories proposées en statuts runtime acceptés.]

**Une note annoncée dans un message n’est pas une mesure acquise.** Relever séparément : valeur rapportée, auteur de l’annonce, barème connu ou absent, présence de commentaires et données brutes.

## 3. Matrice d’observations proposées

Les axes ci-dessous sont des champs d’organisation documentaire, **pas un barème historique reconstitué**. Aucun poids ni seuil d’acceptation n’est proposé.

| Axe proposé | Exigence source | Observation localisée | Preuve | Limite / incertitude |
|---|---|---|---|---|
| Fidélité au brief explicite | [Citation + ID] | [Sans rédiger de prose de remplacement] | [Lignes / section] | [À renseigner] |
| Séparation demande / enrichissement assistant | [ID / lignes] | [À renseigner] | [À renseigner] | [À renseigner] |
| Langue et volume | [Demande ou contrat sourcé] | [Mesure et méthode, si effectuées ; sinon non évalué] | [À renseigner] | [Mots ≠ tokens] |
| Cohérence avec un canon acquis | [Fichier / version ; sinon indisponible] | [À renseigner] | [À renseigner] | [Pas de canon inventé] |
| Voix / ton / retenue | [Consigne sourcée ; sinon non spécifié] | [Observation, pas verdict automatique] | [À renseigner] | [Subjectivité / absence de barème] |
| Sur-explication / redondance | [Si le protocole autorisé le prévoit] | [Localisation et raison ; aucune réécriture] | [À renseigner] | [`OVER-EXPLAIN` / `REDUNDANT` sont des labels historiques, pas un juge acquis] |
| Provenance des scores / QA | [Rapport ou code] | [Annoncé / calculé / constant / inconnu] | [À renseigner] | [Indépendance de la revue à établir] |
| Respect du périmètre et de la pause | [Décision source] | [Constat documentaire] | [À renseigner] | [Ne pas tester le runtime sans GO] |

## 4. Journal d’un cycle, s’il est réellement documenté

| Champ | À renseigner |
|---|---|
| Numéro / ID du cycle historique | [Ne pas créer de cycles fictifs] |
| Version d’entrée | [Identité exacte] |
| Juge et prompt d’évaluation | [Acquis / pointeur / absent] |
| Résultat brut récupéré | [Lien / absent] |
| Changements suggérés historiquement | [Référencer les commentaires ; pas de nouvelle prose] |
| Changements réellement appliqués | [Diff acquis / non prouvé] |
| Version de sortie | [Identité exacte / absente] |
| Décision humaine ou arbitrage | [Auteur + date + ID / non retrouvé] |
| Condition d’arrêt | [Source / inconnue] |
| Paramètres de cycles | [Fondation ≠ révision ; UI ≠ garantie serveur] |

Distinguer « mots supprimables identifiés » et « mots effectivement supprimés ». Une annonce de gain de 15 % exige au minimum des versions comparables, une définition de la grandeur, une méthode et des résultats ; sinon elle reste une affirmation historique.

## 5. Contradictions et preuves manquantes

| Affirmation | Source | Artefact acquis contradictoire ou insuffisant | Conséquence documentaire |
|---|---|---|---|
| [À renseigner] | [ID / lignes] | [Lien + version] | [Non confirmé / contradiction / à vérifier] |

Ne pas reprendre comme preuve de QA un `coherence_score: 0.98`, un statut `certified` ou un verdict `CONFORME` écrits comme constantes dans un démonstrateur. Ne pas assimiler un score de retrieval à une note littéraire.

## 6. Décision et clôture documentaire

**Conclusion autorisée par les preuves :** [À renseigner sans surqualifier.]

**Ce qui reste non évalué / non retrouvé :** [À renseigner.]

**Prochaine action documentaire :** [Récupération d’un pointeur autorisé, clarification ou arrêt ; aucune génération implicite.]

**Validation humaine effective :** [NON ÉTABLIE tant que sans preuve distincte.]

**Changements de profil / SOUL :** AUCUN par cette fiche. Un éventuel tuning doit avoir ses versions avant/après, sa justification et sa décision distincte.

**Effets runtime / mémoire / tickets :** AUCUN par cette fiche. Ne pas ingérer automatiquement un « QA PASS », clore YWO-111 ou lever la pause sur la seule base de champs remplis.

## Références de conception du gabarit

[Spécification, cycles CY-01 à CY-04 et lacunes GAP-01 à GAP-08](../docs/specs/03-prompts-et-templates.md) ; messages `mxzz3NZl12vwNMWbttZSMM` et `Z9ufO548WkWmrwqBcQu2Fc` dans [HERMES](../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md) ; [démonstrateur, L92–L117 et L121–L160](../evidence/sources/yos/tools/writer_studio_engine.py) ; [trace de tuning, lignes originales L485–L492](../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html). Ces références motivent les garde-fous, elles ne valident pas le gabarit.
