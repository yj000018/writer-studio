# Idées écartées lors de la fusion v3

Date : 2026-12-08 · Rien n'est supprimé : chaque idée garde sa source. Si une idée revient, la sortir d'ici par une décision consignée.

| # | Idée écartée | Origine | Pourquoi elle sort | Remplacée par |
|---|---|---|---|---|
| X01 | **Partir d'un concept généré** (1/3/5 concepts → fondation → chapitres) comme entrée principale d'une œuvre | Ancien studio ([prompts §3.1](../docs/specs/03-prompts-et-templates.md), PR-01 à PR-05) | Approche *bottom-up* : le canon naît du concept tiré au sort, pas de la vision de l'auteur. Contraire au principe top-down validé par Yannick | Maïeute L0 → L3 ; l'entrée rapide reste possible pour une nouvelle courte ([SPEC-v3 §3](../spec/SPEC-v3.md)) |
| X02 | **Mode « tout en un / sans arrêt »** (`full`, `full_auto`) | Ancien studio ([prompts §4.1](../docs/specs/03-prompts-et-templates.md)) | Incompatible avec les portes de validation et la maîtrise des coûts | Modes `single_unit` / `volume` / `work` budgétés ([SPEC-v3 §7](../spec/SPEC-v3.md)) |
| X03 | **Scores et signatures QA comme preuve de qualité** (QA 98/100, signatures multi-agents, ticket `done`) | Ancien studio ([contradictions WS-C14, WS-C15](../docs/history/01-alias-et-contradictions.md)) | Valeurs constantes dans le démonstrateur ; auto-certification | `AuditReceipt` indépendant lié au hash ([CONTRATS-v3](../spec/CONTRATS-v3.md)) |
| X04 | **Démonstrateur à texte constant** (`writer_studio_engine.py`, chapitre Maïa) | Ancien studio ([source](../evidence/sources/yos/tools/writer_studio_engine.py), à lire sans exécuter) | Ne génère rien ; écrase des fichiers puis tente mémoire et clôture de ticket | Aucun : conservé uniquement comme preuve et contre-exemple |
| X05 | **Les deux chapitres « L'Enfant et la Toile du Monde »** comme base d'écriture | Ancien studio / test de décembre | Hors canon (Maïa au lieu de Ludivine, aucune Divine, gabarit ignoré), arc absent, tics d'IA | Contre-exemple pour les grilles et la liste noire |
| X06 | **Routes GET qui modifient l'état** et **deux dialectes d'API** (`idx`/`i`, `cycles`/`max_cycles`, `full`/`full_auto`, état plat/imbriqué) | Ancien studio ([interfaces §3](../docs/architecture/02-interfaces-et-contrats.md)) | Incohérent et dangereux (mutation au simple chargement) | Un seul contrat v3, frontières lecture / préparation / exécution |
| X07 | **Paramètres figés d'œuvre** : plan en deux parties, 25 chapitres, 6 cycles de révision par défaut, polling 5 s | Ancien studio ([prompts §4](../docs/specs/03-prompts-et-templates.md)) | Propres à un essai donné, pas des constantes du studio | Paramètres de l'œuvre dans son canon ; budgets décidés par Yannick |
| X08 | **Exclure ELYSIUM / PRÉCIPITATION du périmètre Writer** | Ancien studio ([vision §7.2](../docs/specs/01-vision-et-perimetre.md)) | Yannick veut désormais que le studio serve ses essais | Extension Essai / vision ([pack](../spec/packs/essai-vision.md)) |
| X09 | **Audiobook et illustration hors périmètre** | Ancien studio ([vision §7.2](../docs/specs/01-vision-et-perimetre.md)) | Yannick veut des livres audio illustrés | Writer produit les briefs ; Visual Studio et voix rendent les médias ([SPEC-v3 §1](../spec/SPEC-v3.md)) |
| X10 | **Gouvernance documentaire comme mode de travail principal** (quarantaine, levée documentaire, gates multiples avant toute création) | Ancien studio et dépôts voisins | Utile pour protéger le runtime, mais a bloqué la création | Principe P12 « juste assez de gouvernance » ; les barrières runtime restent jusqu'au GO |
| X11 | Spec v2 : **« pas de base de graphe en V1 » comme règle ferme** | Spec v2 ([§3.1](spec-v2-2026-12-07/docs/SPEC-v2.md)) | Prématuré : dépend du choix de stockage encore ouvert | Question en suspens « modèle de données » |

## Ce qui n'est pas écarté mais seulement historique

Le [dossier de récupération](../DOSSIER-RECUPERATION.md) et tous les documents sous `docs/` et `evidence/` restent en place, inchangés : ce sont les preuves de l'ancienne période.
