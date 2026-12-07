# Templates — index de provenance et gabarits de reprise

> **Avertissement :** ce répertoire n’est pas une récupération des prompts upstream d’AutoNovel. Aucun prompt fournisseur complet, prompt de juge complet ou template de bible historique n’a été retrouvé dans le corpus acquis. Les supports historiques restent dans `evidence/sources/` ; les deux fichiers `NOUVEAU-*` ci-dessous sont des propositions documentaires, **NON ACCEPTÉES**, non exécutables et non historiques.

La spécification détaillée est [03 — Briefs, prompts, paramètres et templates retrouvés](../docs/specs/03-prompts-et-templates.md). Elle définit les IDs d’inventaire, les niveaux de preuve, les paramètres divergents et l’index des pointeurs absents. Les IDs `TP-*`, `PR-*` et `PTR-*` sont des IDs de cette consolidation ; les IDs de messages et SHA sont historiques.

## 1. Ce qui est effectivement récupéré

Les fichiers ci-dessous **ne sont pas copiés ni réécrits ici**. Leur présence dans les sources ne vaut pas validation runtime.

| ID | Support historique local | Ce qu’il contient | Ce qu’il ne contient pas |
|---|---|---|---|
| **TP-01** | [UI AutoNovel POC](../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html), L28–L68 | Concepts 1/3/5, phases `foundation/drafting/revision/export/full_auto`, révision par défaut 6 cycles, borne UI 1–10, `max_cycles`, libellé revue Opus. | Prompts envoyés au fournisseur, scripts de fondation, limites serveur et preuve d’arrêt sûr. |
| **TP-02** | [UI AutoNovel hub](../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html), L28–L69 | Concepts 1/5, phases dont `full`, limite UI 1–20 avec défaut 6, `cycles`, progression et scores affichés. | Contrat canonique identique au POC ; les paramètres divergent. La [copie dashboards](../evidence/sources/yos/YOS0/runtime/dashboards/autonovel.html) a le même blob, ce n’est pas un troisième template. |
| **TP-03** | [Hub Writer, extrait numéroté](../evidence/sources/yos/YOS0/runtime/ui/hub/index.html), lignes originales L307–L312 | Champ « nouveau thème », placeholder « détective temporelle à Venise 2089 », bouton désactivé en pause. | Brief utilisateur accepté, génération du thème d’exemple ou prompt LLM complet. |
| **TP-04** | [Démonstrateur Writer](../evidence/sources/yos/tools/writer_studio_engine.py), L76–L117 | Structure Python d’un manifeste et d’un statut, langue `fr`, un chapitre ; QA inscrite en dur. | Fichiers d’export historiques `manifest.json` / `writer_status.json` acquis indépendamment ; évaluation réelle. **Ne pas lancer** : le script écrit des fichiers, ingère un RETEX et tente de clore YWO-111, L121–L160. |
| **TP-05** | [Manuscrit anglais](../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md), L1–L6 ; [chapitre Lila](../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md), L1–L3 ; texte constant du moteur, L36–L42 | Formes Markdown existantes de titre et chapitre. | Gabarit éditorial unique, seed complet ou texte « Whispers of the Willow » prouvé par ces fichiers. Aucun nouveau texte littéraire n’est fourni dans ce répertoire. |
| **TP-06** | [Footer du rapport méga-prompt](../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md), L62–L71 | Champs auteurs, QA, rapporteur, approbateur, date, version, Run ID. | Preuve que les agents nommés ont réellement évalué les livrables. |

Identité des snapshots : [manifeste Git](../evidence/sources/git-manifest.json), révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Les lignes préfixées `L…` dans les extraits sont les lignes originales ; les fichiers complets utilisent leur numérotation physique.

## 2. Briefs et extraits de prompts réellement transcrits

La source principale est la [vue Markdown HERMES](../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), accompagnée du [JSON conservant les IDs](../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json).

| Élément | ID de message | État et usage documentaire |
|---|---|---|
| Pause, renommage Writer et plafond d’un chapitre | `WaNFZp8Cf6v96FrEmB8MzN` | Demande utilisateur explicite ; prime sur la lecture « livre complet » d’un ancien accord bref. |
| Brief du divin et de la fillette de sept ans contemplant la nature | `87gq6P9u3gUXFDRtmNpAFD` | Thème utilisateur retrouvé. La non-dualité et la formulation « Le divin est une petite fille » sont des enrichissements ultérieurs, pas la citation exacte du brief. |
| Phases AutoNovel et fichiers de fondation | `Nvzgz8OyflezGHeaHMzOt7` | Description assistant : monde, personnages, outline, canon, voix, premier jet, édition adversariale, panel et export ; prompts complets absents. |
| Évaluation initiale et coupes | `mxzz3NZl12vwNMWbttZSMM` | Scores 9/10 et 420 mots supprimables annoncés ; pas de grille, sortie de juge ni diff acquis. |
| Prompt de raccordement surface | `9W9BdMoVJTpuvsQpZkNrDj` | Texte utilisateur complet de `SURFACE REGISTRATION PIPELINE`, spécifique à Grok bots ; hors prose, non à exécuter ici. |
| Extrait de template ChatGPT broker | `bKInKHYMdB5IFjhRD4dBOW` | Payload historique avec `idempotency_key`, corrigé en `idem` par `MspVopeUkd8zUsfjzg4Jor`. Le fichier complet cité n’est pas acquis. |
| Handoffs et tuning Writer de décembre | `Z9ufO548WkWmrwqBcQu2Fc` | Labels et principes décrits, scores et amélioration de 15 % annoncés ; micro-prompt avant/après absent. |

Les descriptions assistant et les chiffres de score ne deviennent pas des consignes acceptées par simple présence dans une conversation. Pour le détail des cycles, voir les sections 3 à 5 de la [spécification](../docs/specs/03-prompts-et-templates.md).

## 3. Pointeurs à récupérer ultérieurement, pas templates retrouvés

| Famille | Pointeurs historiques | Preuve locale |
|---|---|---|
| **Upstream AutoNovel** | `https://github.com/NousResearch/autonovel` ; clone annoncé `~/yos/apps/autonovel` ; README annoncé. Aucune arborescence de prompts n’est inventée. | Message `ZGfgOp8YKejWrMSIimjKNE`, [HERMES](../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md). |
| **Seeds et bibles** | `seeds.txt`, `world.md`, `characters.md`, `outline.md`, `canon.md`. | `Nvzgz8OyflezGHeaHMzOt7`, `mxzz3NZl12vwNMWbttZSMM`, `cXvpyAAsCIMNaq8pmrykoU`. |
| **Scripts de prompts et de cycle** | `voice_fingerprint.py`, `draft_chapter.py`, `api_client.py`, `export_book.py`, implémentations originales `run_pipeline.py` / `writer_new_theme.py`. | `Nvzgz8OyflezGHeaHMzOt7` ; [README des barrières](../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md). Les lanceurs acquis en sortie 78 ne sont pas ces anciennes implémentations. |
| **Évaluation / tuning** | Prompts d’édition adversariale et de panel, bibles de style, versions SOUL, `yos-governance/JobProfiles/`, clés mémoire `roman_theme_nature_divin` et `sarasvati_style_guidelines`. | Messages `Nvzgz8OyflezGHeaHMzOt7`, `Z9ufO548WkWmrwqBcQu2Fc` ; [trace, lignes originales L485–L492](../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html). |
| **Exports narratifs annoncés** | Manifeste dix chapitres, `manifest.json`, `writer_status.json`, manuscrit à deux chapitres. | `Z9ufO548WkWmrwqBcQu2Fc`. Ne pas les substituer par les dictionnaires à un chapitre codés dans le démonstrateur. |
| **Templates de pilotage** | `CHATGPT-TASK-DROPOFF-TEMPLATE-20261110.md`, `SURFACE-REGISTRATION-PROMPT-20261109.md`, `new_surface_prompt.py` ; `mega_prompt_orchestrator.py` et son journal. | Messages `bKInKHYMdB5IFjhRD4dBOW`, `OdROoeo5Q6x5EgeBKmQeB7`, `cAbv1kuq5gyMKy8eINNo3b` ; [rapport méga-prompt](../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md), L45. |
| **Archive locale historique** | `autonovel.tar.gz`, HEAD annoncé `2898751`, sept fichiers modifiés ; archive mentionnée, non acquise ici. | [Delta architecture](../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), lignes originales L755–L758 et L772. |

L’index détaillé `PTR-01` à `PTR-15` de la [spécification](../docs/specs/03-prompts-et-templates.md) est le registre de référence. Aucun lien vers un fichier absent n’est présenté comme un lien local fonctionnel.

## 4. Gabarits ajoutés dans ce répertoire

| Fichier | Statut obligatoire | Finalité | Ce qu’il n’autorise pas |
|---|---|---|---|
| [NOUVEAU — Brief de reprise documentaire](NOUVEAU-brief-de-reprise.md) | **NOUVEAU / PROPOSÉ / NON ACCEPTÉ / NON RETROUVÉ** | Réunir une demande, sa provenance, les enrichissements, les paramètres connus/inconnus et les barrières. | Rédiger un nouveau chapitre, choisir un modèle à la place de Yannick, retirer la pause ou reconstruire les prompts upstream. |
| [NOUVEAU — Fiche d’évaluation et de révision](NOUVEAU-fiche-evaluation-revision.md) | **NOUVEAU / PROPOSÉ / NON ACCEPTÉ / NON RETROUVÉ** | Documenter des observations et décisions sur des versions précisément identifiées, sans verdict prérempli. | Affirmer une QA déjà faite, inventer des scores ou seuils, produire une révision littéraire, modifier automatiquement les profils. |

Ces gabarits ont été créés pendant la consolidation du 7 décembre 2026. Ils ne sont pas attribués à AutoNovel, à Sarasvati, à Parvati ou à Yannick. Leurs champs sont proposés pour éviter les confusions relevées ; ils ne constituent pas un schéma de données ou un workflow accepté.

## 5. Règles de reprise et d’acceptation

1. Lire le brief source avant de remplir un gabarit ; conserver les IDs, versions et références locales.
2. Séparer demande explicite, enrichissement assistant, réalisation annoncée et artefact réellement acquis. Un score écrit en dur n’est pas une évaluation.
3. Laisser « inconnu / non retrouvé » pour les paramètres absents : température, top-p, plafond tokens, seuil qualité, prompt complet, méthode de panel et politique d’arrêt.
4. Ne pas unifier silencieusement les variantes UI : `idx/i`, `max_cycles/cycles`, `full_auto/full`, bornes 10/20 et `phase/stage`.
5. La décision `DEC-2026-12-07-writer-studio-quarantaine-levee` est documentaire. Elle ne retire pas les barrières HTTP, ne restaure pas les lanceurs et ne donne pas un GO de génération. Voir [delta architecture, lignes originales L1481–L1487](../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md).
6. Aucune note, signature, case cochée ou mention « conforme » d’un gabarit ne vaut validation humaine ou test réellement accompli. La preuve doit être liée.
7. Toute éventuelle adoption de ces nouveaux gabarits doit être consignée séparément ; jusqu’alors, ils restent **NON ACCEPTÉS**. Ne pas les renommer en templates historiques.
