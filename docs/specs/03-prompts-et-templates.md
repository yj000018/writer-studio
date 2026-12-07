# 03 — Briefs, prompts, paramètres et templates retrouvés

> **Nature du document :** consolidation documentaire en français, à partir des seules sources locales acquises le 7 décembre 2026. Aucun moteur, test du projet, appel LLM, service ou pipeline n’a été exécuté pour cette consolidation. Aucun nouveau texte littéraire n’est produit.
>
> **Conclusion principale :** le corpus contient des demandes utilisateur, des descriptions de phases, deux formulaires historiques AutoNovel et un démonstrateur Writer à contenu constant. Il **ne contient pas les prompts complets upstream d’AutoNovel**, ni les prompts d’évaluation complets, ni un historique versionné des révisions littéraires. Les noms de fichiers et localisations annoncés sont indexés comme pointeurs, pas comme contenus récupérés.

## 1. Périmètre, vocabulaire et niveau de preuve

Les termes « AutoNovel », « photo novel » dans la dictée utilisateur, puis « Writer Studio » désignent ici la continuité d’un même chantier d’écriture connecté à Y-OS. Ils ne justifient ni trois projets indépendants, ni l’assimilation de tout le dépôt upstream à cette acquisition. Le renommage et le plafond d’un chapitre sont explicites dans le message utilisateur `WaNFZp8Cf6v96FrEmB8MzN` [H04].

L’exhaustivité revendiquée est **celle des éléments décrits dans le corpus local disponible**, non celle de tous les prompts ayant pu exister sur les machines, dans l’upstream, dans OpenViking ou dans les conversations brutes. La [couverture d’acquisition](../../evidence/sources/manus/coverage.json) indique pour HERMES : pagination complète de 3 210 événements / 1 863 messages visibles, puis sélection de **178 messages**, dont 52 correspondances directes et des voisins. Les exports bruts ne sont pas dans le dépôt. Les doublons de forks portant un suffixe d’événement ne constituent pas des essais indépendants. Les sept conversations acquises ne donnent pas sept corpus Writer positifs : cinq n’ont aucun message retenu, une n’a qu’une correspondance directe [C01].

### 1.1 Statuts employés

| Statut | Ce qu’il permet de dire | Ce qu’il ne permet pas de dire |
|---|---|---|
| **DEMANDE EXPLICITE** | Le texte utilisateur est conservé avec son ID. | Que la demande a été correctement exécutée. |
| **DESCRIPTION / PROPOSITION ASSISTANT** | Une mécanique, un prompt ou une adaptation est décrit dans un message. | Que le code, les appels ou les évaluations annoncés existent dans cette acquisition. |
| **RÉALISATION HISTORIQUE ANNONCÉE** | Un compte rendu affirme un résultat, un score, une modification. | Que le résultat a été revérifié aujourd’hui. |
| **ARTEFACT RÉCUPÉRÉ** | Les octets du snapshot local peuvent être lus ; son identité Git figure dans le manifeste. | Que l’artefact fonctionne, a été déployé, ou reproduit tous les effets annoncés. |
| **POINTEUR SEUL** | Un chemin, nom, URL ou identifiant est conservé. | Que le fichier pointé est présent ou que son contenu peut être reconstitué. |
| **NOUVEAU / PROPOSÉ / NON ACCEPTÉ** | Un gabarit documentaire est ajouté pour faciliter une reprise. | Qu’il a été retrouvé, approuvé par Yannick ou adopté comme contrat runtime. |

Les identifiants `BR-*`, `PR-*`, `CY-*`, `TP-*` et `GAP-*` ci-dessous sont des **identifiants d’inventaire créés pour ce document**, pas des IDs historiques du projet. Les IDs de messages, `YWO-111`, les clés mémoire et les identifiants Git restent ceux des sources.

### 1.2 État de sécurité à ne pas neutraliser par un prompt

La levée documentaire de quarantaine du 7 décembre n’est pas un GO de génération. L’entrée canonique est `NEW:writer-studio`, parent `YW-000100`, sans identité YW attribuée. Les barrières historiques HTTP 503 pour la génération, HTTP 409 pour le stop et les lanceurs en sortie 78 restent documentées. Le texte d’architecture exige un GO d’exécution distinct et un pipeline **réellement borné à un chapitre**, sûr pour les coûts et les effets Git ; les anciens lanceurs non bornés restent interdits [G05, lignes originales L1481–L1487 ; G06, L629–L631]. Les gabarits du présent dépôt ne retirent aucun de ces contrôles.

## 2. Registre des briefs et intentions retrouvés

### 2.1 Briefs directement imputables à l’utilisateur

| ID d’inventaire | Brief / instruction | Contenu conservé et limites | Source et statut |
|---|---|---|---|
| **BR-01 — capacité d’écriture** | Livres et nouvelles comme capacité créative connectée | L’utilisateur rappelle son intérêt pour un module de création de livres/nouvelles ; il précise ensuite qu’AutoNovel doit être branché comme application enrichissant Y-OS, hors du core. Aucun genre, voix, taille ou synopsis détaillé n’est fixé à ce stade. | `UMcnMus9xDsrMNGy5BJ9YK`, `LF6aqtQJpX3LWjJpXseYXH` [H00] — DEMANDE EXPLICITE. |
| **BR-02 — au-delà du générateur de concepts** | Compléter l’interface permettant de produire le livre | L’utilisateur explique qu’il ne pouvait que régénérer un ou cinq concepts, sans continuer vers le livre ; il demande de terminer via l’équipe, avec Lakshmi comme interlocutrice. Ce n’est pas un prompt littéraire détaillé. | `kvBDbRJga5Nimyhab8ogR8` [H01] — DEMANDE EXPLICITE. |
| **BR-03 — pause et un chapitre** | Lire l’existant ; nouveau thème jusqu’à un chapitre, puis pause | Préserver les crédits ; fournir un lien vers le chapitre ; permettre un nouveau thème et toute la chaîne **jusqu’à un chapitre seulement** ; renommer « photo novel » en Writer Studio. La poursuite d’un roman entier n’est pas le périmètre de cette demande. | `WaNFZp8Cf6v96FrEmB8MzN` [H04] — DEMANDE EXPLICITE. |
| **BR-04 — thème de la fillette** | Un seul chapitre sur le divin, l’enfance et la contemplation de la nature | Dictée exacte de la portion thématique : « Sur le thème suivant, du divin une petite fille de sept ans explore les mystères de la vie au travers de la contemplation de la nature. » Le message demande aussi de prouver la chaîne. Les accidents de dictée ne sont pas transformés en validation d’un synopsis plus précis. | `87gq6P9u3gUXFDRtmNpAFD`, 10 novembre 2026, 12:10 UTC [H06] — DEMANDE EXPLICITE. |
| **BR-05 — méga-prompt projet** | Faire progresser plusieurs projets en parallèle | L’utilisateur évoque un méga-prompt parcourant le registre pour terminer les projets, avec analyse, réalisation, tests et validation humaine ; il souhaite aussi comparer des agents pour améliorer leur routage. Il ne fournit pas à cette occasion un nouveau brief littéraire Writer. | `3q2p67cFq5ymmuDXwPSLJG`, `aVvBjR4vbx4amzP6vzB4LC`, puis accord « et en para; mega prompt oui » `mwsi7rKYSui4LtKZyXX2md` [H12] — DEMANDE / ACCORD de pilotage, non prompt complet récupéré. |

**Distinction décisive pour BR-04 :** « une petite fille explore… » est bien demandé. La formulation **« Le divin est une petite fille… »**, l’interdépendance, la non-dualité, le nom Maïa, les titres de livre et de chapitre ne figurent pas tous dans cette demande utilisateur. Ils apparaissent dans les élaborations assistant et le démonstrateur. Ils doivent donc être attribués à cette élaboration, pas réinjectés comme « directives exactes du CEO » [H06, H15, G03].

L’accord utilisateur très bref « tout » (`n6bazMaDbRQ8ToCYX6DHPP`) a été interprété par l’assistant comme lancement d’un livre complet (`fLWyVP8QZ5PXdfaIpLkYIG`). L’instruction ultérieure BR-03 est plus précise : pause et un chapitre. Cette succession ne constitue pas une autorisation perpétuelle de production multi-chapitres [H03, H04].

### 2.2 Concepts, titres et enrichissements décrits par l’assistant

| ID | Élément décrit | Paramètres / orientation réellement mentionnés | Attribution et preuve |
|---|---|---|---|
| **BR-06** | Concepts fantasy ; « The Cartography of Forgetting » | Deux concepts fantasy annoncés au premier test ; plus tard sélection parmi vingt concepts, fondation en quatre documents et plan de 25 chapitres. Aucun texte complet de seed n’est acquis. | `KuiHPvlc4KsplfxbRWWrmm`, puis `mxzz3NZl12vwNMWbttZSMM` [H02, H03] — annonces historiques. |
| **BR-07** | « Whispers of the Willow » | Concept annoncé de 1 126 caractères pour le nouveau thème ; fondation lente puis timeout autour de sept minutes ; reprise annoncée vers un seul chapitre. Une annonce ultérieure associe ce titre à « The House of Bells », 2 842 mots et une fondation scorée 8/10. | `hbbKWzmDskWqlTajLuNWbF`, `HtA5LAVEGjS4ZFMPSUFdhi`, `cXvpyAAsCIMNaq8pmrykoU` [H07–H09] — pas de seed, bible ni manuscrit correspondant récupéré sous ce titre. |
| **BR-08** | Chapitre de Lila | Petite fille de sept ans ; contemplation de la nature ; « style littéraire sensible, sans morale appuyée ». Titre annoncé : « Chapitre premier — Le temps des choses lentes ». Production directe Hermes / GLM-5.2 annoncée, pipeline AutoNovel alors consigné. | `KFGv5mRwX2qFkQMVhS3wSf` [H10] ; chapitre effectivement [récupéré](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md), titre L1. Le prompt envoyé au modèle n’est pas récupéré. |
| **BR-09** | « L’Enfant et la Toile du Monde » | Non-dualité, interdépendance, forêt et eau ; langue `fr` ; un chapitre dans le démonstrateur ; sous-titre « Une contemplation poétique de la non-dualité ». | Constantes du moteur [G03], L25–L34, métadonnées L76–L97. Texte et QA constants : ne prouvent pas une génération ni une revue. |
| **BR-10** | Variante annoncée à deux chapitres / dix chapitres planifiés | « La Toile Invisible », « Le Miroir d’Eau », 3 130 mots ; manifeste narratif de dix chapitres, thèmes, arcs et symboles. | `Z9ufO548WkWmrwqBcQu2Fc` [H16] — annonce non accompagnée du manifeste ou du manuscrit correspondant. Incompatible avec le moteur acquis à un chapitre et autre titre de chapitre. |
| **BR-11** | Exemple libre du formulaire nouveau thème | Placeholder : « détective temporelle à Venise 2089 ». | Snapshot du hub [G04], lignes originales L308–L312 ; exemple UI, **pas un brief utilisateur accepté**, ni un essai exécuté. |

Le [manuscrit anglais acquis](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md) est intitulé `Untitled Novel`, avec `Chapter One: Temporal Notation` (L1–L6). Il n’est pas renommé « Whispers of the Willow » et ne sert pas à combler les textes manquants de BR-07 ou BR-10. Son existence ne suffit pas non plus à reconstituer le seed de BR-06.

## 3. Inventaire des familles de prompts effectivement décrites

### 3.1 Chaîne AutoNovel : rôle connu, corps des prompts absent

Le compte rendu `Nvzgz8OyflezGHeaHMzOt7` expose la chaîne la plus précise ; les deux HTML récupérés corroborent les phases et quelques réglages, mais ne contiennent pas le prompt envoyé au fournisseur [H02, G01, G02].

| ID | Famille / étape | Entrées et sorties décrites | Évaluation / révision mentionnée | État du prompt |
|---|---|---|---|---|
| **PR-01** | Générer des concepts | Création d’un ou plusieurs concepts ; sélection d’un concept actif ; persistance annoncée dans `seeds.txt`. La structure UI expose `title` et `preview`. | Déduplication annoncée ; pas de grille d’évaluation des seeds récupérée. | Corps absent. HTML de sélection et pointeurs seulement. |
| **PR-02** | Fondation : monde | À partir du concept choisi, produire la bible du monde `world.md`. | Score de fondation / lore mentionné, sans prompt ni rubric. | Fichier cible nommé ; prompt et bible absents de cette acquisition. |
| **PR-03** | Fondation : personnages | Produire `characters.md`. | Contrôle de fondation global annoncé. | Prompt, fiches et schéma des personnages absents. |
| **PR-04** | Fondation : structure | Produire `outline.md`, décrit comme un plan en deux parties ; un essai est annoncé à 25 chapitres. | Cohérence d’outline réapparaissant au backlog S4.1 / YWO-111. | Prompt, plan et règles de cohérence absents ; le nombre de chapitres n’est pas une constante universelle. |
| **PR-05** | Fondation : canon | Produire `canon.md`. | Préserver un canon du récit est décrit, sans tests détaillés. | Corps absent ; ne pas confondre ce canon fictionnel avec l’index de gouvernance Y-OS. |
| **PR-06** | Voix | `voice_fingerprint.py` est nommé pour l’empreinte de voix. | Maintien de la voix implicitement visé par cette phase ; aucune métrique acquise. | Script nommé, non récupéré ; ne pas inventer son format de sortie ou ses instructions. |
| **PR-07** | Premier jet | Rédaction chapitre par chapitre, invocation historique décrite comme `draft_chapter.py X`, reprise automatique et score de progression. | Une passe d’édition adversariale est annoncée pour le premier chapitre. | Prompt complet, assemblage du contexte et fichier de script absents. La notation est un pointeur, pas une commande à exécuter. |
| **PR-08** | Évaluation de fondation | Apprécier la fondation et le lore. | 9/10 annoncé sur le premier essai ; 8/10 annoncé sur une fondation ultérieure. | Pas de critères pondérés, de juge identifié par appel ou de seuil d’arrêt récupéré. |
| **PR-09** | Révision adversariale | Éditer les chapitres ; repérer les coupes `OVER-EXPLAIN` et `REDUNDANT`. | Panel de lecteurs ; revue Opus affichée dans une variante UI ; cycles automatiques. | Ni prompt adversarial, ni identité des lecteurs, ni protocole de désaccord, ni sorties de revue récupérés. |
| **PR-10** | Export | Assemblage Markdown, LaTeX, EPUB ; PDF également affiché dans une variante UI ; `export_book.py`, pandoc cité. | Pas de jugement littéraire prouvé par l’export. | Un export n’est pas nécessairement un appel LLM. Aucun template LaTeX/EPUB, CSS ou commande d’export complète acquis. |

**Références de cette matrice :** [H02] pour les noms de fichiers, les coupes et le panel ; [H03] pour les résultats et scores annoncés ; [G01, L28–L55] et [G02, L28–L46] pour les libellés UI ; [G07, L35–L36 et L60–L64] pour le backlog multi-chapitres / cohérence. Les sources n’autorisent pas à écrire un prompt « officiel AutoNovel » de substitution.

### 3.2 Chaîne Writer décrite en décembre

Le message `Kgrav6fSkDrHieDR93ho1k` présente le moteur comme une orchestration « concept, structure, personnages, prose littéraire GLM-5.2 » [H15]. Le fichier effectivement acquis ne réalise pas cette chaîne : `generate_chapter()` écrit `CHAPTER_1_TEXT`, qui est une constante. Il n’invoque aucun modèle littéraire [G03, L36–L73].

Le message `Z9ufO548WkWmrwqBcQu2Fc` donne une nomenclature de handoffs : `CONTEXT-PACK` → `MANIFEST-ARCS` → `STUDIO-ENGINE` → `CH1-CH2-DRAFT` → `QA-AND-TUNING` → `CANONICAL-STORAGE` [H16]. Ces labels sont conservables comme **contrats narrés**, pas comme schémas JSON ni prompts récupérés :

| ID | Objet narré | Contenu décrit | Ce qui manque |
|---|---|---|---|
| **PR-11** | `CONTEXT-PACK` | Narada rappellerait les principes de contemplation, présence, interconnexion et non-dualité. | Contenu du paquet, résultats bruts du recall, provenance des guidelines. |
| **PR-12** | `MANIFEST-ARCS` | Brahma structurerait dix chapitres, avec symbolique de la toile et de l’eau. | Manifeste réel, prompt de structuration, règles de validation. |
| **PR-13** | `CH1-CH2-DRAFT` | Sarasvati produirait deux chapitres, 3 130 mots. | Prompt exact, réponses modèle, artefact à deux chapitres correspondant. |
| **PR-14** | `QA-AND-TUNING` | Parvati auditerait conformité et non-régression, puis extrairait les patterns gagnants. | Prompt d’audit, observations localisées, barème, comparaison avant/après. |
| **PR-15** | Micro-prompt d’initialisation Sarasvati | Ajustement annoncé vers sobriété poétique, rythme contemplatif et retenue narrative. | Texte avant et après, diff, version SOUL et approbation. |

Les clés mémoire citées sont `roman_theme_nature_divin`, `sarasvati_style_guidelines`, `manuscrit_ch1_ch2` et `agent_profile_calibration` [H16]. Ce sont des **pointeurs de rappel historiques**, pas des instructions récupérées. Les scores de recherche 0,94 / 0,96 ne sont pas des scores de qualité littéraire.

### 3.3 Prompts et templates de pilotage voisins, à ne pas prendre pour des prompts littéraires

Le corpus conserve des éléments d’orchestration utiles pour comprendre la transmission d’un brief Writer. Ils sont indexés de façon bornée ; la présente spécification n’importe pas toute l’infrastructure HERMES.

| ID | Élément réellement transcrit ou décrit | Contenu et statut | Limite de reprise |
|---|---|---|---|
| **PR-16** | `SURFACE REGISTRATION PIPELINE` | Prompt utilisateur complet transcrit dans `9W9BdMoVJTpuvsQpZkNrDj` [H05] : surface Grok bots, input/output activés, adapter entrant vers broker, adapter sortant push, credentials en mémoire, enregistrement/toggles, QA Parvati et docs Saraswati. | Prompt de raccordement d’une surface, non de création d’un roman. N’active aucune surface aujourd’hui. |
| **PR-17** | Template ChatGPT de dépôt de travail | Extrait exact conservé dans `bKInKHYMdB5IFjhRD4dBOW` [H11] : POST broker avec `origin_ref`, `author`, `intent`, `description`, `idempotency_key`. Fichier annoncé : `CHATGPT-TASK-DROPOFF-TEMPLATE-20261110.md`. | Un message ultérieur corrige la clé en **`idem`** (`MspVopeUkd8zUsfjzg4Jor`) [H11]. Document complet non acquis ; exemple historique, pas recette API actuelle. |
| **PR-18** | Brief exécutif Lakshmi grounded | Persona Hermes recevant des faits live du cockpit ; signalement des indisponibilités et incertitudes ; briefs archivés et actualisables. | `KL7urWRsKqZMRIFdf6K0TA` [H13] et baseline L938–L942 [G08]. Pas de prompt complet ni JSON du brief récupéré. Ne pas confondre ce « brief » avec le brief d’écriture. |
| **PR-19** | Méga-prompt d’avancement de projets | Intention utilisateur BR-05 ; l’assistant propose un pilote sur P1 Broker, P2 Surfaces et P4 Writer, puis annonce un run et des clôtures. | `RUNBOOK-v0.4-MEGA-PROMPT-ORCHESTRATION-20261207` est une **référence de rapport**, pas le corps du prompt ; `mega_prompt_orchestrator.py` et son journal ne sont pas récupérés [H12, H14, G09]. |
| **PR-20** | Signature multi-agents | Footer historique indiquant auteurs, QA, rapporteur, autorité, date, dépôt, version et Run ID, présent dans le rapport acquis [G09, L62–L71]. | Ce footer est récupéré en tant que forme documentaire ; il ne prouve pas que les agents ont lu le document ou exécuté une revue indépendante. La norme complète citée n’est pas acquise. |

Un message voisin de la conversation `HafrgZRYXoSZNHpbc6xnyV` contient un prompt d’export des artefacts de l’audit Goldie, explicitement gardé en réserve et non envoyé (`8K9EmqgGfW7WDmNwTqd3m3`, `onlFJKuma0FqEKCF7fQSw6`) [C02]. Il est **hors du périmètre des templates Writer**. De même, la fiche `knowledge_precipitation_writing` évoque un livre sur 12 piliers et 7 chakras, mais ne contient aucun prompt Writer ni preuve de raccordement à ce pipeline [G10, L26–L34]. Aucune consigne ELYSIUM n’est importée à partir d’une simple analogie faite dans `kSmfEtCf8yYESneMjNWSRJ` [H00].

## 4. Paramètres et variantes effectivement observables

### 4.1 Réglages visibles dans les HTML récupérés

Ces valeurs sont des **valeurs de formulaires et du JavaScript historique**, pas des réglages backend testés. Le HTML hérité reste une preuve de ce qui était présenté à l’utilisateur, non une interface à relancer.

| Paramètre | Variante POC `autonovel.html` [G01] | Variante hub `autonovel-hub-ui.html` [G02] | Interprétation fidèle |
|---|---|---|---|
| Génération de concepts | Boutons 1, 3, 5 ; requête `n` ; POST de génération, L30/L63 | Boutons 1, 5 ; requête `n`, L36/L63 | Le prompt de génération lui-même est absent. |
| Concept sélectionné | Variable locale `selIdx = 0` ; requête `idx`, L59/L62 | Sélecteur ; requête `i`, L61–L62 | Deux conventions différentes ; aucun contrat unique ne doit être déduit des seuls clients. |
| Phases | `foundation`, `drafting`, `revision`, `export`, `full_auto`, L38–L43 | `foundation`, `drafting`, `revision`, `export`, `full`, L43 | `full_auto` et `full` ne sont pas silencieusement normalisés. |
| Cycles de révision | Défaut **6**, minimum **1**, maximum **10**, L48 | Défaut **6**, minimum **1**, maximum **20**, L46 | La borne haute diffère ; aucune limite serveur n’est prouvée. |
| Nom du paramètre cycles | `max_cycles`, L65 | `cycles`, L66 | Différence de version ou d’adaptation, à conserver. |
| Validation entre phases | Mention explicite, L36 | Mention explicite, L41 | Coexiste avec une option « tout en un / sans arrêt » ; ce n’est pas une validation humaine techniquement démontrée. |
| Révision | « cycles auto + revue Opus », L41 | « éditing adversaire, panel, coupes », L30 | Le modèle Opus n’est pas confirmé par des appels récupérés. |
| État / progression | `chapters`, `revision_rounds`, `has_seed`, `phase_running`, L64 | `state.phase`, `chapters_drafted`, `chapters_total`, `novel_score`, `foundation_score`, L64 | Contrats d’affichage distincts, pas schéma canonique accepté. |
| Rafraîchissement | Toutes les **5 000 ms**, L68 | Toutes les **5 000 ms**, L69 | Fréquence de polling UI, pas cadence des appels LLM. |
| Arrêt | `action=stop`, L66 | `action=stop`, L67 | Présence d’un bouton non équivalente à un arrêt sûr des processus chargés en mémoire. |

Les fichiers `YOS0/runtime/apps/autonovel/autonovel-hub-ui.html` et `YOS0/runtime/dashboards/autonovel.html` ont le même blob `67929f9b3eb0729e9e4a056e9d480f20e5a0f101` selon le [manifeste Git](../../evidence/sources/git-manifest.json). Ils ne doivent pas être comptés comme deux templates de génération indépendants.

### 4.2 Bornes et réglages annoncés dans les messages

| Réglage | Valeur / description conservée | Source et qualité de preuve |
|---|---|---|
| Fondation bornée | **1 cycle au lieu de 20 itérations payantes** | `Nvzgz8OyflezGHeaHMzOt7` [H02] ; adaptation annoncée, code de fondation absent. Ne pas confondre avec la limite de cycles de révision. |
| Périmètre de production | Nouveau thème → seed → fondation → **chapitre 1 seul**, puis pause | Demande [H04], réalisation annoncée `ZsgciP3NJDQlFJJEegU5fc` [H04], baseline L940 [G08]. Le snapshot de sécurité rappelle que la garantie reste à vérifier [G04]. |
| Délais affichés | Concepts ≈30–60 s dans le POC ; nouveau thème ≈2–3 min dans le hub ; fondation lente ≈7 min puis estimation de reprise ≈10–15 min dans les messages | [G01, L63], [G04, L312], [H07–H08]. Ce sont des indications historiques, non SLA ou timeouts de configuration prouvés. |
| Nombre de chapitres visé | 25 pour un essai ancien ; reprises « 2–24 » ; dix dans une annonce tardive | [H03, H09, H16]. Ne pas en déduire un paramètre fixe ou une architecture de roman unifiée. |
| Langue | Demande thématique en français ; langue `fr` dans le démonstrateur | [H06], [G03, L81]. Le manuscrit anglais acquis montre qu’une langue globale française n’est pas garantie par l’ancien corpus. |

### 4.3 Fournisseurs et modèles : identifiants historiques, pas prescription actuelle

| Contexte | Identifiant / indication | Ce qui est réellement acquis |
|---|---|---|
| Premiers concepts AutoNovel | `anthropic/claude-3.5-sonnet` via OpenRouter | Annonce `KuiHPvlc4KsplfxbRWWrmm` [H02] ; pas de log de requête. |
| Suite AutoNovel ultérieure | `anthropic/claude-sonnet-4.6` via OpenRouter ; `api_client.py` partagé, retour Anthropic automatique annoncé si disponible | [H02] et baseline L923 [G08]. Wrapper et configuration fournisseur non récupérés. |
| Revue finale | « Opus » | Libellé de l’UI POC [G01, L41] ; ni identifiant exact ni usage vérifié. |
| Chapitre Lila | Hermes / GLM-5.2 | Annonce de génération directe [H10] ; fichier de chapitre acquis, pas le payload modèle. |
| Démonstrateur de décembre | GLM-5.2 présenté dans le compte rendu | [H15] ; **aucun appel de génération LLM dans le moteur récupéré** [G03]. |

**Non retrouvés :** `temperature`, `top_p`, `top_k`, `max_tokens` / plafond de sortie par phase, seed d’échantillonnage, pénalités, fenêtres de contexte par prompt, modèle de juge exact, paramètres de cache, stop sequences, budget tokens contractuel par chapitre. Les valeurs générales d’Hermes ou d’OpenViking décrites ailleurs ne deviennent pas des paramètres de génération littéraire par association.

## 5. Cycles d’évaluation et de révision

### 5.1 CY-01 — Boucle AutoNovel générale

L’assistant décrit dès `kSmfEtCf8yYESneMjNWSRJ` une boucle **rédiger → évaluer → réviser → relire**, avec jugement critique et mise en page ; les chiffres d’un premier roman upstream sont présentés comme contexte, pas comme résultat de Writer Studio [H00]. Le détail ultérieur distingue fondation, rédaction, révision et export [H02].

La boucle récupérable au niveau spécification est donc :

1. Sélectionner un concept existant ou en générer un.
2. Produire les éléments de fondation : monde, personnages, outline, canon et travail sur la voix.
3. Évaluer la fondation ; une adaptation à un cycle est annoncée pour réduire les coûts.
4. Rédiger les chapitres selon le plan, avec reprise et indicateur de progression annoncés.
5. Exécuter une édition adversariale et identifier les sur-explications / redondances.
6. Faire intervenir un panel de lecteurs, avec revue Opus annoncée dans une interface.
7. Réviser jusqu’à une limite de cycles affichée, puis exporter.

**Non spécifié dans les sources acquises :** la condition de passage exacte d’une étape à l’autre, le seuil de qualité minimal, le traitement d’une fondation refusée, la politique de désaccord des juges, le nombre de lecteurs, la règle de conservation d’une version antérieure, les contraintes de tokenisation et les critères d’arrêt anticipé. La phrase « validation entre deux phases » ne remplit pas ces trous [G01–G02].

### 5.2 CY-02 — Évaluations historiques annoncées, sans procès-verbal acquis

| Essai / artefact annoncé | Valeurs rapportées | Ce qui peut être conservé | Ce qui ne peut pas être conclu |
|---|---|---|---|
| Fondation de « The Cartography of Forgetting » | Fondation **9/10**, lore **9/10** ; world 31k, characters 30k, outline 102k, canon 46k ; 25 chapitres ; chapitre 1 **2 972 mots** ; **420 mots supprimables identifiés** | Valeurs textuelles du compte rendu `mxzz3NZl12vwNMWbttZSMM` [H03]. Les unités des quatre valeurs « k » ne sont pas précisées dans la phrase. | Que les 420 mots ont effectivement été supprimés, qu’un diff a été approuvé, ou que les scores suivent un barème reproductible. |
| Fondation / « Whispers of the Willow » | World **4 178 mots**, personnages **4 271**, outline **21 681**, canon **4 657**, scores **8/10** ; chapitre **2 842 mots** | Annonce `cXvpyAAsCIMNaq8pmrykoU` [H09]. | Que les fichiers de fondation ou le manuscrit annoncé ont été récupérés ; que le seed littéraire correspond au manuscrit anglais présent. |
| Chapitre Lila | **1 793 mots**, style sensible, sans morale appuyée | Attribution annoncée à Hermes et existence du fichier local [H10]. | Une évaluation indépendante, une note ou une passe adversariale : aucune n’est acquise pour ce fichier. |
| « L’Enfant et la Toile du Monde » | QA conforme, cohérence **0,98**, anti-slop « vérifié » | Ces valeurs sont lisibles dans le **code** [G03, L92–L97]. | Une mesure de qualité réelle ; le code ne calcule pas ces valeurs. |
| Deux chapitres tardifs | **98/100**, « qualité 98 % », **+15 %** de concision / densité | Annonces [H16] et carte HTML [G11, L485–L492]. | Une amélioration mesurée : ni versions comparées, ni méthode de calcul, ni données d’évaluation acquises. |

### 5.3 CY-03 — Audit et tuning Writer annoncés en décembre

Le message [H16] décrit : audit de fidélité au prompt du CEO, ratio tokens/mots, respect du ton ; extraction de RETEX ; ajustement du micro-prompt Sarasvati ; persistance incrémentale des profils dans `yos-governance/JobProfiles/`, puis déploiement nocturne par Sentinel. La carte de trace précise contemplation métaphorique accrue et réduction des adjectifs superflus [G11].

Cette chaîne est **décrite**, mais aucun profil SOUL avant/après, micro-prompt complet, diff Git de tuning, échantillon de jugement ou rapport détaillé n’est acquis. Les formulations varient : « +15 % de concision », « densité métaphorique accrue » dans le message et « +15 % de densité poétique » dans l’HTML. Elles ne constituent pas une métrique unique normalisée. Il est donc impossible d’en dériver une recette de calibration fiable ou une garantie de meilleure prose.

### 5.4 CY-04 — Compétition et apprentissage des agents, contexte transversal

Le souhait utilisateur est de comparer les réponses de plusieurs agents pour mieux les affecter à l’avenir (`aVvBjR4vbx4amzP6vzB4LC`) [H12]. L’assistant propose une évaluation à l’aveugle par Parvati suivant rigueur, exhaustivité, coût en tokens et vitesse (`n55fR83zSDBHrbnUaMreb1`) [H12]. Un autre message décrit une revue différée des 50 ou 100 dernières actions, toutes les deux à quatre heures, par Sentinel / Parvati, avec raffinements de SOUL, outils et KPIs (`xg5LDfxQAeqFUjIQQvlUpu`) [H17].

Le rapport méga-prompt mentionne aussi context packs avec score sémantique >0,45 et boucle asynchrone hors ligne [G09, L27–L29]. **Ce seuil est un critère de retrieval annoncé, pas un seuil d’acceptation littéraire.** Aucun tournoi Writer concret, jeu d’essai, sortie anonymisée, formule d’agrégation ou décision de routage issue d’un tel tournoi n’a été retrouvé. Cette logique reste une description/proposition transversale, distincte de CY-01.

## 6. Templates et structures de livrables réellement acquis

### 6.1 Registre des supports historiques

| ID | Support | Nature de la récupération | Réutilisation documentaire possible |
|---|---|---|---|
| **TP-01** | Formulaire AutoNovel POC | HTML complet [G01], blob `179aa1fac199b7da0ecc254997878d3e1012c277`. | Libellés des étapes, champs et bornes UI ; pas un prompt fournisseur. |
| **TP-02** | Formulaire AutoNovel hub | HTML complet [G02], blob `67929f9b3eb0729e9e4a056e9d480f20e5a0f101`, dupliqué dans dashboards. | États de progression, scores affichés, exports ; pas un contrat backend accepté. |
| **TP-03** | Formulaire nouveau thème | Extrait numéroté du hub [G04], L307–L312 ; bouton désactivé pour pause de sécurité. | Champ texte libre et avertissement ; aucune instruction complète au LLM. |
| **TP-04** | Métadonnées du démonstrateur | Dictionnaires Python de manifest et de statut [G03, L76–L117]. | Forme de données récupérée **dans le code**, pas fichier `manifest.json` historique exporté. |
| **TP-05** | Mise en forme de manuscrits | Markdown acquis : titre générique et chapitre numéroté anglais ; titre et sous-sections pour Lila ; texte constant avec titre/sous-titre/byline dans le moteur. | Constater trois formes de livraison existantes. Ne pas en déduire un template éditorial unique ou accepté. |
| **TP-06** | Signature et traçabilité multi-agents | Footer du rapport acquis [G09, L62–L71]. | Champs documentaires d’attribution ; aucune certification technique implicite. |

### 6.2 TP-04 : champs observables, et non schéma certifié

Le manifeste construit par le moteur comporte `title`, `subtitle`, `theme`, `author`, `language`, `created_at`, `chapter_count` et `chapters[]` avec `number`, `title`, `words`, `status`. Il inclut `qa_audit` avec `auditor`, `verdict`, `coherence_score`, `anti_slop` [G03, L76–L98].

L’état construit comporte `ok`, `stage`, `theme`, `title`, `chapter_count`, `words`, `reader_url`, `export_urls`, `updated`, `qa_status`. La valeur du code est `stage: chapter_1_ready` ; l’annonce assistant parle au contraire de `phase: chapter_1_complete` [G03, L103–L117 ; H15]. Les deux ne doivent pas être fusionnés comme s’ils étaient le même contrat.

Le calcul `len(CHAPTER_1_TEXT.split())` fournit seulement un comptage séparé par espaces ; il ne mesure ni qualité, ni cohérence, ni budget token. Les valeurs `CONFORME`, `0.98`, `certified` et l’affirmation anti-slop sont constantes. L’inscription « Révision : Sarasvati & Parvati » dans la byline ne prouve pas leur intervention [G03, L38, L88–L97, L109–L116].

**Effets à connaître pour la reprise :** le même script ingère un RETEX dans OpenViking et tente la clôture de YWO-111 avec commentaire affirmant un feu vert QA [G03, L121–L160]. Ce n’est donc pas un générateur de template inoffensif à lancer pour « voir la sortie ». La consolidation s’est limitée à sa lecture statique.

## 7. Index des pointeurs non récupérés

Les localisations ci-dessous sont du **texte historique**, non des liens locaux prétendant mener à des artefacts acquis. Le lien de preuve renvoie à la source locale qui les mentionne. Le dépôt upstream `https://github.com/NousResearch/autonovel` n’a pas été interrogé pour ce travail ; son URL est conservée comme pointeur public [H00].

| ID | Pointeur historique | Contenu potentiellement utile | Preuve locale et état |
|---|---|---|---|
| **PTR-01** | Upstream `NousResearch/autonovel` ; clone annoncé `~/yos/apps/autonovel` ; README annoncé `/home/ubuntu/yos/apps/autonovel/README.md` | Documentation et prompts d’origine éventuels. | `ZGfgOp8YKejWrMSIimjKNE` [H00] — upstream non acquis intégralement ; ne pas affirmer connaître son arborescence de prompts. |
| **PTR-02** | `seeds.txt` | Seeds complets, concept actif et historique. | [H02], [G01, L55] — fichier absent. |
| **PTR-03** | `world.md`, `characters.md`, `outline.md`, `canon.md` | Bibles et plan des essais annoncés. | [H02–H03, H09] — noms et volumes annoncés, fichiers absents. |
| **PTR-04** | `voice_fingerprint.py` | Construction/contrôle de la voix. | [H02] — script absent, prompt inconnu. |
| **PTR-05** | `draft_chapter.py`, `api_client.py`, `export_book.py` | Assemblage des prompts, fournisseur et export. | [H02] — scripts absents ; ne pas reconstituer leur comportement à partir des noms seuls. |
| **PTR-06** | `run_pipeline.py`, `writer_new_theme.py` d’origine | Bornes, transitions, budget et reprise. | Les seuls lanceurs acquis sous `paused-entrypoints/` sont des **barrières de refus**, non les implémentations d’origine [G12]. Sauvegarde historique `writer-entrypoints-20261111` citée dans [G05, L1486]. |
| **PTR-07** | `state.json` et journaux AutoNovel | Cycles réellement parcourus, scores et progression. | [G01, L55] et annonces UI ; états réels absents. |
| **PTR-08** | Révisions adversariales / panel / cuts | Prompts des juges, commentaires localisés, versions avant/après. | [H02–H03] — aucun fichier de revue ni diff littéraire acquis. |
| **PTR-09** | `manifest.json`, `writer_status.json` des exports de décembre | Manifeste annoncé de dix chapitres et statut des deux chapitres. | [H16] — fichiers absents ; seuls les dictionnaires du démonstrateur sont acquis [G03]. |
| **PTR-10** | Clés `roman_theme_nature_divin`, `sarasvati_style_guidelines` ; mémoire `manuscrit_ch1_ch2` annoncée sous `20261207-175216-464557088e3f4798` | Guidelines stylistiques, contexte et provenance du manuscrit annoncé. | [H16] — aucun contenu mémoire récupéré. |
| **PTR-11** | `yos-governance/JobProfiles/`, SOULs v0.4.3, micro-prompt Sarasvati | Instructions agent avant/après tuning. | [H16] — pas de fichiers ni diffs de ces profils dans l’acquisition. |
| **PTR-12** | `CHATGPT-TASK-DROPOFF-TEMPLATE-20261110.md`, `SURFACE-REGISTRATION-PROMPT-20261109.md`, `new_surface_prompt.py` | Templates d’enveloppe et d’enregistrement. | [H05, H11], baseline L931/L965 [G08] — extraits et annonces seulement ; pas les fichiers complets. |
| **PTR-13** | `mega_prompt_orchestrator.py`, `/home/ubuntu/yos/logs/mega_prompt_execution.json` | Prompt opérationnel, délégations et traces réelles du run méga-prompt. | [H14], [G09, L45] — rapport acquis, orchestrateur et journal absents. |
| **PTR-14** | Normes de signature / double régime / organisation autonome citées | Protocole de signature, révision des profils, tournois et gouvernance. | [H12, H14, H17] — pointeurs généraux ; ne pas inventer un template Writer à partir de leur titre. |
| **PTR-15** | Archive `autonovel.tar.gz`, HEAD annoncé `2898751`, sept fichiers modifiés | Éventuelle récupération future des adaptations locales, hors secrets. | [G05, lignes originales L755–L758/L772] — archive mentionnée avec hash dans la source, **non acquise ici**. L’archive exclut `.env` ; aucune donnée de secret ne doit être réintroduite. |

## 8. Lacunes bloquant une reprise fidèle des prompts

| ID | Lacune | Conséquence pour la reprise |
|---|---|---|
| **GAP-01** | Prompts upstream et versions exactes des adaptations non acquis. | Impossible de prétendre reproduire AutoNovel avec fidélité ; indexer les pointeurs et récupérer ultérieurement les fichiers autorisés, sans les fabriquer. |
| **GAP-02** | Seeds et bibles des essais absents. | Impossible de reconstruire les personnages, le canon ou le plan à partir des annonces de volumes. Ne pas substituer le manuscrit anglais au récit de la fillette. |
| **GAP-03** | Payloads LLM et paramètres d’échantillonnage absents. | Identifiants de modèles historiques insuffisants pour une reproduction ; garder inconnus température, plafonds et réglages. |
| **GAP-04** | Barème, prompts de juge, critères d’arrêt et décisions humaines absents. | Les scores 9/10, 8/10 et 98 % ne peuvent être utilisés comme seuils normatifs. |
| **GAP-05** | Révisions et tuning sans versions avant/après. | Aucune démonstration des coupes effectuées, de l’amélioration de 15 % ni du calibrage SOUL. |
| **GAP-06** | Schémas et paramètres UI divergents. | Distinguer `idx/i`, `max_cycles/cycles`, `full_auto/full`, `phase/stage` avant tout futur contrat ; aucune normalisation silencieuse. |
| **GAP-07** | Garantie « un chapitre puis pause » non certifiée par les artefacts acquis. | Le GO documentaire ne permet pas de relancer les anciens pipelines ; exigence de borne sûre toujours ouverte. |
| **GAP-08** | QA codée en dur dans le démonstrateur, distincte d’une évaluation. | Ne jamais exporter ses notes comme preuve de qualité ou fermer un ticket sur leur seule présence. |

## 9. Gabarits de reprise ajoutés, explicitement non historiques

Le [registre des templates](../../templates/README.md) sépare les supports historiques TP-01 à TP-06 des deux gabarits documentaires ajoutés :

- [NOUVEAU — Brief de reprise documentaire](../../templates/NOUVEAU-brief-de-reprise.md) : champs de provenance, séparation de la demande et des enrichissements, paramètres connus/inconnus et barrières.
- [NOUVEAU — Fiche d’évaluation et de révision](../../templates/NOUVEAU-fiche-evaluation-revision.md) : identification des versions, observations localisées, statut de revue et journal de décisions, **sans note, seuil ni verdict prérempli**.

Ils sont **NOUVEAUX / PROPOSÉS / NON ACCEPTÉS**. Ils ne sont ni des prompts retrouvés, ni une reconstruction upstream, ni une autorisation de produire de la prose. Les choix de champs sont une proposition d’organisation documentaire ; ils n’ajoutent aucun canon fictionnel et ne rendent pas normative une métrique historique.

## 10. Références locales et identifiants

Les liens sont relatifs à ce fichier. Pour les extraits Git, les numéros `L…` indiqués dans les sections précédentes sont les **lignes originales** inscrites dans le snapshot, non les numéros physiques du fichier d’extrait. Les fichiers complets utilisent leur numérotation physique. Le [manifeste Git](../../evidence/sources/git-manifest.json) donne pour chaque snapshot le chemin original, le blob, les hash et le mode de copie ; révision commune : `551cab7bf59be2cc0f047c7647948fc3a64cb324`.

### 10.1 Messages HERMES

Tous les messages HERMES ci-dessous se lisent dans le [JSON local](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json) ou sa [vue Markdown avec IDs et liens originaux](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md). L’ID est le localisateur précis ; un compte rendu assistant reste une affirmation historique.

| Référence | ID(s) de message | Contenu utile |
|---|---|---|
| **H00** | `UMcnMus9xDsrMNGy5BJ9YK`, `kSmfEtCf8yYESneMjNWSRJ`, `LF6aqtQJpX3LWjJpXseYXH`, `ZGfgOp8YKejWrMSIimjKNE` | Intérêt livres/nouvelles, boucle générale, app hors core, upstream et clone. |
| **H01** | `kvBDbRJga5Nimyhab8ogR8` | Interface insuffisante, au-delà des concepts. |
| **H02** | `KuiHPvlc4KsplfxbRWWrmm`, `Nvzgz8OyflezGHeaHMzOt7` | Concepts/modèle, détail des phases, fichiers cibles, cycle de fondation, révision et export. |
| **H03** | `n6bazMaDbRQ8ToCYX6DHPP`, `fLWyVP8QZ5PXdfaIpLkYIG`, `mxzz3NZl12vwNMWbttZSMM` | Interprétation « tout », premier chapitre, volumes et scores. |
| **H04** | `WaNFZp8Cf6v96FrEmB8MzN`, `ZsgciP3NJDQlFJJEegU5fc` | Pause, un chapitre, renommage Writer, formulaire nouveau thème. |
| **H05** | `9W9BdMoVJTpuvsQpZkNrDj`, `OdROoeo5Q6x5EgeBKmQeB7` | Prompt d’enregistrement surface et pointeur de template. |
| **H06** | `87gq6P9u3gUXFDRtmNpAFD` | Brief utilisateur thématique et chapitre unique. |
| **H07** | `hbbKWzmDskWqlTajLuNWbF` | Concept Whispers 1 126 caractères, fondation lente en pause. |
| **H08** | `HtA5LAVEGjS4ZFMPSUFdhi` | Timeout fondation, reprise proposée à un chapitre. |
| **H09** | `cXvpyAAsCIMNaq8pmrykoU` | Whispers / House of Bells annoncés, fondation 8/10 et volumes. |
| **H10** | `KFGv5mRwX2qFkQMVhS3wSf` | Chapitre Lila, GLM-5.2, style, pipeline consigné. |
| **H11** | `bKInKHYMdB5IFjhRD4dBOW`, `MspVopeUkd8zUsfjzg4Jor` | Template ChatGPT et correction `idem`. |
| **H12** | `3q2p67cFq5ymmuDXwPSLJG`, `aVvBjR4vbx4amzP6vzB4LC`, `n55fR83zSDBHrbnUaMreb1`, `mwsi7rKYSui4LtKZyXX2md` | Méga-prompt, compétition d’agents, pilote proposé. |
| **H13** | `KL7urWRsKqZMRIFdf6K0TA` | Brief exécutif Lakshmi contextualisé par faits live. |
| **H14** | `cAbv1kuq5gyMKy8eINNo3b` | Rapport méga-prompt, orchestrateur et journaux cités. |
| **H15** | `Kgrav6fSkDrHieDR93ho1k` | Génération Writer présentée comme GLM-5.2 et clôture YWO-111. |
| **H16** | `Z9ufO548WkWmrwqBcQu2Fc` | Handoffs, deux chapitres, manifeste, guidelines, tuning et scores. |
| **H17** | `xg5LDfxQAeqFUjIQQvlUpu` | Évolution asynchrone des profils et métriques générales. |

### 10.2 Snapshots Git et corpus complémentaire

| Référence | Source locale | Identifiants / repères |
|---|---|---|
| **C01** | [Couverture Manus](../../evidence/sources/manus/coverage.json) | HERMES, 178 messages retenus ; acquisition complète mais sélection publiée. |
| **C02** | [Conversation voisine](../../evidence/sources/manus/HafrgZRYXoSZNHpbc6xnyV.md) | `kWaeFLEzoJQuT7emdJS67p` pour Writer parmi les studios ; prompt Goldie voisin hors périmètre. |
| **G01** | [UI AutoNovel POC](../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html) | Blob `179aa1fac199b7da0ecc254997878d3e1012c277`, fichier complet. |
| **G02** | [UI AutoNovel hub](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html) | Blob `67929f9b3eb0729e9e4a056e9d480f20e5a0f101`, fichier complet ; [copie dashboards](../../evidence/sources/yos/YOS0/runtime/dashboards/autonovel.html) identique. |
| **G03** | [Démonstrateur Writer](../../evidence/sources/yos/tools/writer_studio_engine.py) | Blob `0fb71965453feec1d43b8e8dc0443c121b2569f8`, L25–L168 ; lecture seulement. |
| **G04** | [Hub, extrait UI Writer](../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html) | Lignes originales L297–L312. |
| **G05** | [Delta architecture](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md) | Lignes originales L755–L758, L772, L1481–L1487 ; `DEC-2026-12-07-writer-studio-quarantaine-levee`. |
| **G06** | [Overview](../../evidence/sources/yos/docs/architecture/OVERVIEW.md) | Lignes originales L629–L631, génération bloquée jusqu’au GO distinct. |
| **G07** | [Backlog v0.4](../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md) | S4.1, multi-chapitres et cohérence d’outline, L60–L64. |
| **G08** | [Baseline historique](../../evidence/sources/yos/docs/status/CURRENT-OPERATING-BASELINE.md) | Lignes originales L923, L931, L938–L942, L963–L965. |
| **G09** | [Rapport méga-prompt](../../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md) | `RUNBOOK-v0.4-MEGA-PROMPT-ORCHESTRATION-20261207`, L27–L29/L45/L62–L71. |
| **G10** | [PRÉCIPITATION, fiche de connaissance](../../evidence/sources/yos/05_KNOWLEDGE_DOMAINS/yos/distilled/precipitation_writing.md) | `knowledge_precipitation_writing`, pas un template Writer. |
| **G11** | [Trace historique, auto-learning](../../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html) | Lignes originales L485–L492/L513–L515. |
| **G12** | [Lanceurs en pause, README](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md) | Refus sans génération, exit 78 ; ne pas traiter ces barrières comme les anciens moteurs. |
