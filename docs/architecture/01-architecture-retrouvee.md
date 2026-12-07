# Architecture retrouvée de Writer Studio

> **Analyse statique — 7 décembre 2026.** Ce document décrit un corpus historique récupéré, pas un service actuellement vérifié. Aucun code projet, test, moteur, serveur ou générateur n’a été exécuté pour cette analyse ; aucun appel MCP/API, déploiement, changement de statut ou commit n’a été effectué. Les contrats détaillés et les propositions nouvelles sont séparés dans [Interfaces et contrats](02-interfaces-et-contrats.md).

## 1. Conclusion de lecture

Writer Studio est la continuité de l’application d’écriture appelée AutoNovel dans le POC, et non une seconde plateforme d’orchestration. Le guide d’acquisition précise aussi que « photo novel » est un alias utilisateur rattaché à ce même périmètre ; ce n’est pas la preuve d’un produit photographique indépendant. Le corpus contient plusieurs interfaces de millésimes différents, une intention de pipeline long en quatre phases, un lecteur historique réellement codé, un lecteur de portail qui ne charge pas le manuscrit, des barrières de sécurité et leurs tests, ainsi qu’un démonstrateur Python à texte fixe. **Il ne contient pas une implémentation complète, acquise et vérifiable d’un moteur de roman multi-chapitres.** [A01, A02, A03, A04, A05, A09, A10]

La distinction structurante est la suivante :

| Niveau | Ce qui est retrouvé | Ce que cela ne prouve pas |
|---|---|---|
| Application connectée | Console HTML AutoNovel avec sélection de concept, lancement de phases, journal et exports | Que le serveur, le fournisseur LLM et les quatre phases sont présents ou opérationnels aujourd’hui |
| Lecture historique | `/writer/` demande un JSON d’état et un Markdown, puis les affiche comme texte inerte | Que le fichier servi correspond au thème ou au chapitre annoncé dans une conversation |
| Lecture portail | `/studios/writer/` affiche un statut et un lien de repli vers le Hub | Que le manuscrit est proxyfié ou disponible dans l’origine du portail |
| Refus de génération | Scripts à code de sortie 78 ; tests HTTP exigeant 503 pour génération et 409 pour stop | Que les barrières sont installées sur tous les hôtes, couvrent toutes les entrées ou contrôlent les processus déjà chargés |
| Démonstrateur | Écriture de trois fichiers, appel mémoire, tentative de clôture YWO-111 | Une rédaction par LLM, une revue QA indépendante ou une orchestration multi-agents |
| Gouvernance | `NEW:writer-studio`, sous-projet de `YW-000100`, levée documentaire de quarantaine | Un GO runtime ou l’attribution d’un ID YW propre |

**État à transmettre à un repreneur : documentation récupérée et surfaces analysables ; génération non autorisée par cette consolidation ; état hôte non inspecté.** La décision du 7 décembre dit expressément que les refus HTTP et les lanceurs en code 78 ne sont pas retirés par la levée documentaire de quarantaine. [A11, A12]

## 2. Périmètre, preuve et convention de citation

### 2.1. Corpus et intégrité documentaire

Le [manifeste Git](../../evidence/sources/git-manifest.json) identifie 38 sources de `yj000018/YOS` au SHA **`551cab7bf59be2cc0f047c7647948fc3a64cb324`**. Pour chaque entrée textuelle, il distingue le chemin amont, le SHA de blob, l’empreinte originale, le mode de copie et l’empreinte locale. Une copie `full-source-snapshot` peut être lue comme le fichier complet acquis ; un `line-numbered-writer-excerpt` est seulement un extrait, avec les lignes originales préfixées `L…`. Un fichier portant `.js`, `.html`, `.yaml` ou `.json` dans ce second cas n’est donc pas nécessairement du code ou JSON directement exploitable. [A01]

Le [rapport de couverture Manus](../../evidence/sources/manus/coverage.json) décrit une acquisition paginée complète des conversations, mais les fichiers publics sont des **sélections de messages**, pas les exports bruts. La principale contient les correspondances Writer et leurs voisins ; les forks avec suffixe d’événement sont conservés comme traces, pas comptés comme essais supplémentaires. Les conversations sans correspondance ne justifient aucune reconstruction positive. [A02]

### 2.2. Niveaux employés dans cette analyse

| Marqueur | Signification | Exemple |
|---|---|---|
| **U** | Demande utilisateur explicite dans un message identifié | Un seul chapitre sur un thème donné |
| **D** | Décision documentée dans un registre ou ledger | Levée documentaire de quarantaine, GO runtime distinct |
| **H** | Réalisation historique annoncée par un assistant ou un rapport | Fondation évaluée à 9/10, livre livré, tests « verts » |
| **C** | Comportement directement lisible dans le code acquis | `textContent`, `fetch`, écriture en mode `w`, `sys.exit(78)` |
| **T** | Comportement exigé par les assertions d’un test acquis | 503 et corps JSON précis, sans appel de processus |
| **P** | Proposition nouvelle issue de la consolidation | Schéma versionné, run borné à un chapitre |

Une preuve **C** n’est pas une vérification runtime ; une assertion **T** n’est pas un test exécuté. Une déclaration **H** n’est pas promue en preuve **C** parce qu’elle porte une signature d’agent, un statut `done` ou le mot « certifié ».

### 2.3. Index des sources techniques

Les IDs ci-dessous sont des identifiants documentaires locaux à ces deux rapports. Les plages indiquent les lignes du fichier complet quand il est acquis entièrement, ou les lignes originales `L…` pour les extraits.

| ID | Source locale et localisation utile | Usage |
|---|---|---|
| A01 | [Manifeste Git](../../evidence/sources/git-manifest.json), entrées `source_path`, `copy_mode`, `revision` | Provenance et limites d’acquisition |
| A02 | [Conversation principale JSON](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json), [version lisible](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), [couverture](../../evidence/sources/manus/coverage.json) | Intentions et annonces, citées par ID de message |
| A03 | [AutoNovel POC](../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html), lignes 20–68 | Premier dialecte d’UI/API |
| A04 | [AutoNovel Hub UI](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html), lignes 23–69 ; [copie dashboard](../../evidence/sources/yos/YOS0/runtime/dashboards/autonovel.html) | Second dialecte ; les deux entrées ont le même blob SHA |
| A05 | [Lecteur historique Writer](../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html), lignes 22–37 | Lecture Markdown + état |
| A06 | [Hub runtime, extrait](../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html), L147 et L295–312 | Carte Writer et bouton suspendu |
| A07 | [Lecteur du portail](../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html), lignes 24–42 ; [contenu du portail](../../evidence/sources/yos/04_INTERFACES/cockpit/portal-content.js), L495–501 | Même origine, absence de manuscrit live |
| A08 | [Tests HTTP](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py), lignes 21–223 ; [tests du lecteur](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test-writer-reader.cjs), lignes 1–16 | Contrats attendus et sécurité de rendu |
| A09 | [Barrières README](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md), lignes 3–5 ; [pipeline](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/run_pipeline.py), lignes 1–7 ; [thème](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/writer_new_theme.py), lignes 1–7 ; [test](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/test_paused_entrypoints.py), lignes 13–27 | Refus CLI, limites de protection |
| A10 | [Démonstrateur `writer_studio_engine.py`](../../evidence/sources/yos/tools/writer_studio_engine.py), lignes 17–168 | Texte et QA fixes, fichiers, mémoire, Paperclip |
| A11 | [Delta architecture](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), L747–772, L1473–1488 | Archives, autorité Git, quarantaine et GO |
| A12 | [Decision Ledger](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), L3–17 ; [Decision Registry](../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml), L163–176 ; [Project Registry](../../evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml), L4064–4078 ; [index](../../evidence/sources/yos/ppm/views/PROJECT-INDEX.md), L29–30 | Identité et gouvernance |
| A13 | [Baseline historique détaillée](../../evidence/sources/yos/docs/status/CURRENT-OPERATING-BASELINE.md), L923, L940, L950–961 ; [baseline racine](../../evidence/sources/yos/CURRENT-OPERATING-BASELINE.md), L23–37 | Annonces de phases, lecteur et contexte |
| A14 | [Statut V1](../../evidence/sources/yos/docs/YOS-V1-STATUS-20261110.md), L75–77 | Fondation lente et mode d’exécution historique |
| A15 | [Registre d’URL humain](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/URL-REGISTRY.md), L33–42 ; [extrait machine](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/config/url-registry.json), L25–30 | Routes documentées, manuscrit et chapitre distincts |
| A16 | [Manuscrit AutoNovel](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md), lignes 1–13 ; [chapitre Lila](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md), lignes 1–5 | Octets littéraires acquis |
| A17 | [Backlog v0.4](../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md), lignes 22, 35, 60–64 ; [ticket enregistré](../../evidence/sources/yos/08_LOGS/session-ledger/2026-11/v04_backlog_paperclip.json), L88–91 | Intention multi-chapitres YWO-111 |
| A18 | [Cockpit intermédiaire](../../evidence/sources/yos/09_WEB/cockpit-hub/index.html), L311–324 ; [run-trace](../../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html), L487–492, L513–515 | Présentation et annonces non instrumentées |
| A19 | [Clôture 26 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/MANUS-SESSION-20261126-YOS-V1-CLOSURE.md), lignes 21–28 ; [clôture 10 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md), lignes 7, 20–23 | Historique de quarantaine et de durée |
| A20 | [Supervision v0.4](../../evidence/sources/yos/06_RUNBOOKS/v0.4/AUTONOMOUS-247-MONITORING.md), L78–85 ; [rapport d’orchestration](../../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md), lignes 19–33, 57 | Writer dans le Heavy Track ; YWO-111 restant |

## 3. Frontière de produit et architecture envisagée

### 3.1. Une capacité spécialisée autour de Y-OS

La demande utilisateur **U**, message `LF6aqtQJpX3LWjJpXseYXH` [A02], exige de brancher AutoNovel maintenant comme **application connectée à Y-OS**, mais hors de son cœur. L’annonce **H** `ZGfgOp8YKejWrMSIimjKNE` décrit ensuite un clone de NousResearch sous `~/yos/apps/autonovel`, un environnement Python 3.12/uv et un modèle Claude. Ces éléments sont une description historique d’installation ; le manifeste acquis ne livre ni tout le clone amont, ni son environnement, ni ses dépendances verrouillées. [A01, A02]

La séparation recherchée se reconstitue ainsi :

```text
Yannick / surface d’entrée
          |
          v
Y-OS : canon, décisions, contexte et gouvernance
          |
          +--> Lakshmi : relation utilisateur et restitution
          +--> Ganesha : coordination des demandes complexes
          +--> Paperclip : tâches et exécution suivie, non registre canonique
          +--> Hermes : exécution des agents / LLM
          +--> OpenViking : mémoire et rappel sémantique
          |
          `--> Writer Studio : capacité éditoriale spécialisée
                    concept -> fondation -> rédaction -> révision -> export
```

Ce schéma est une **reconstitution de l’intention**, pas un graphe d’appels intégralement retrouvé dans les sources Writer. Le runbook place Writer dans le Heavy Track, avec issue, délégation, historique et RETEX. Mais les consoles AutoNovel visibles appellent directement une API du Hub, sans enveloppe broker, identité de projet, run ID, autorisation Paperclip ou contexte de mémoire dans leurs requêtes. [A03, A04, A20]

La règle de gouvernance plus récente est explicite : **YOS ARCHI et l’index Git sont l’autorité de portefeuille ; Paperclip est un outil d’exécution**, dont les projets doivent pointer vers l’index. Le vocabulaire antérieur présentant Paperclip comme « registre des projets » ou tableau unique ne doit pas être repris comme l’architecture canonique actuelle. [A11 L1473–1479, A12 L13–17]

### 3.2. Pipeline long envisagé

L’annonce **H** `Nvzgz8OyflezGHeaHMzOt7` détaille quatre phases et plusieurs scripts. Les UI confirment les quatre noms de phases, mais non l’implémentation des scripts. [A02, A03, A04]

| Phase envisagée | Artefacts et mécanismes annoncés | Support acquis |
|---|---|---|
| Concept | Génération de 1/3/5 idées, `seeds.txt`, choix d’une graine active | Contrôles et appels frontend ; fixtures de tests |
| `foundation` | `world.md`, `characters.md`, `outline.md`, `canon.md`, empreinte de voix ; évaluation de fondation | Libellés UI, descriptions historiques ; aucun moteur de fondation acquis |
| `drafting` | `draft_chapter.py X`, rédaction chapitre par chapitre, reprise et progression | Libellés UI, chiffres de statut attendus, un manuscrit acquis ; pas le script de rédaction |
| `revision` | Éditing adversaire, coupes `OVER-EXPLAIN`/`REDUNDANT`, panel, cycles | Sélecteur de phase, limite visuelle de cycles, annonce historique ; pas de boucle de révision acquise |
| `export` | Assemblage Markdown, LaTeX, EPUB via `export_book.py` et Pandoc ; PDF selon les écrans | Liste et liens d’exports codés ; Markdown acquis ; exporteur et EPUB/PDF non acquis dans ce lot |
| Tout-en-un | Parcours continu « from-scratch » sans arrêt | Valeur `full_auto` dans le POC, `full` dans l’autre UI ; aucun automate complet acquis |

Les phases séparées sont présentées comme soumises à validation entre deux étapes. Cette validation n’est pas matérialisée dans le code HTML par une preuve d’approbation, une transition signée ou un prérequis serveur : le frontend envoie seulement le nom de phase et le nombre de cycles. Le mode tout-en-un est en tension avec cette validation intermédiaire. [A03 lignes 35–48, 65 ; A04 lignes 40–46, 66]

### 3.3. Passage à un seul chapitre

Le message utilisateur **U** `87gq6P9u3gUXFDRtmNpAFD` demande explicitement **un seul chapitre**, sur le thème du divin et d’une petite fille de sept ans contemplant la nature. Les annonces ultérieures affirment le respect de cette pause, puis le nouveau thème « Whispers of the Willow ». Les deux consoles de génération acquises restent pourtant des contrôleurs de phases longues : elles ne transmettent aucun `chapter_limit=1`, aucun budget et aucun arrêt serveur démontré après le chapitre 1. [A02, A03, A04]

Ce déficit est confirmé par la carte Hub : bouton « Génération suspendue » désactivé, avec l’explication « limite d’un chapitre non garantie ». Le lecteur porte également l’avertissement que cette limite reste à vérifier. Il ne s’agit donc pas d’un mode « un chapitre » actuellement validé par les artefacts. [A05 lignes 27–37, A06 L309–312]

## 4. Les surfaces réellement récupérées

### 4.1. Console AutoNovel POC : contrôle direct de phases

Le fichier A03 est une page HTML autonome, style inline et JavaScript embarqué. Elle n’emploie aucun framework frontend ni client authentifié visible. Elle offre génération de concepts (+1/+3/+5), cartes avec aperçu, choix d’une graine, sélecteur de phase, limite de révision 1–10 avec valeur initiale 6, start/stop et journal. Les deux lectures initiales sont suivies d’un polling toutes les cinq secondes. [A03 lignes 28–68]

Elle attend un état plutôt **plat** (`phase_running`, `chapters`, `revision_rounds`, `has_seed`). La sélection transmet `idx` et le démarrage `max_cycles`. Elle présente Anthropic comme fournisseur de phases et OpenRouter/Claude pour les concepts. Ces textes ne constituent ni un routage effectif ni une preuve de fournisseur disponible. [A03 lignes 29, 36, 60–68]

### 4.2. Console AutoNovel Hub/runtime : même idée, contrat différent

A04 comporte un sélecteur de concepts, un aperçu, des étapes colorées, les scores et une liste d’exports. Elle attend un objet `state` imbriqué, une liste de PID, `chapters_drafted`, `chapters_total`, `novel_score` et `foundation_score`. La sélection transmet `i`, le démarrage `cycles`, et le tout-en-un vaut `full`. La limite visuelle de révision monte à 20, contre 10 dans le POC. [A04 lignes 43–69]

Le [manifeste](../../evidence/sources/git-manifest.json) attribue **le même blob `67929f9b3eb0729e9e4a056e9d480f20e5a0f101`** à `apps/autonovel/autonovel-hub-ui.html` et `runtime/dashboards/autonovel.html`. Ce sont deux placements d’un même artefact, pas deux implémentations indépendantes. [A01, A04]

Point architectural important : `loadList()` appelle `pickConcept()`, qui envoie une requête `action=select&i=…`. **Charger ou recharger cette interface peut donc modifier la graine active**, y compris sans clic de choix explicite. Les tests confirment que cette action peut écrire `seed.txt`. Le terme « lecture » ne doit pas être appliqué à toute la vieille API AutoNovel sans nuance. [A04 lignes 61–63 ; A08 lignes 154–176]

### 4.3. Lecteur historique : lecture brute, pas éditeur

A05, sous `/writer/`, contient deux `fetch` : `/api/writer-status` et `/autonovel-exports/manuscrit.md`. Les métadonnées et le Markdown sont déposés avec **`textContent`**, sans parseur Markdown ni rendu HTML du manuscrit. La mise en forme CSS des titres n’équivaut pas à un parseur de titres : le document Markdown reste du texte brut. [A05 lignes 24–37]

Il existe un téléchargement Markdown, un lien JSON d’état et un lien « Actualiser » pointant vers `/`, donc vers le cockpit, pas vers un rafraîchissement local du lecteur. Le badge de pause est fixe ; il n’est pas calculé depuis le JSON. Il n’y a dans ce fichier ni bouton de génération, ni éditeur, ni table des matières construite, ni commande de taille du texte, ni bascule de thème sombre. L’annonce **H** `cXvpyAAsCIMNaq8pmrykoU` décrivant ces derniers éléments n’est pas corroborée par ce lecteur acquis. [A02, A05]

### 4.4. Cartes Hub : accès rapide et statuts textuels

Les extraits A06 et A18 pointent vers `/writer/` et le Markdown, qualifient Writer d’« ex-AutoNovel » et désactivent le bouton de nouveau thème. Ils conservent aussi des textes promotionnels comme « 1 chapitre · pause », « ~2-3 min » et « coût très faible ». Dans les lignes acquises, ces mentions sont **littérales** et non calculées à partir du nombre de chapitres, d’un compteur de coût ou de la fraîcheur du manuscrit. [A06 L299–312, A18 L311–324]

L’existence d’un texte « nouveau thème en un clic » n’annule pas le bouton désactivé. De même, un badge `ok` ne suffit pas à prouver une chaîne opérationnelle.

### 4.5. Lecteur du portail : même origine pour la page, pas pour le manuscrit

A07 sert une page prévue sous `/studios/writer/`. Celle-ci demande seulement `/api/studios/writer-status`, attend `stage`, `generation` et `manuscript`, et ne fait **aucun** appel à `/api/writer-status` ni au Markdown. Le manuscrit n’est pas chargé : c’est un message fixe dans `#art`. Un lien absolu vers le lecteur historique sert de repli. [A07 lignes 24–42]

Le contenu du portail le dit également : les pages studios sont en même origine, mais les API live du Hub ne sont pas proxyfiées ici. **Même origine de la page HTML ne signifie donc pas parité fonctionnelle avec le Hub.** Même si la réponse de statut annonçait `manuscript: true`, ce JavaScript n’a aucun chemin pour charger ce manuscrit. [A07 `portal-content.js` L495–501]

## 5. Données, stockage et identité des livres

### 5.1. Modèle implicite, centré sur des fichiers globaux

Le modèle visible n’est pas une base de données de livres. Les UI, les fixtures HTTP et le démonstrateur convergent sur des fichiers à noms fixes. [A03, A04, A08, A10]

| Donnée | Source / chemin logique | Producteur ou consommateur visible | Limite |
|---|---|---|---|
| Catalogue de concepts | `seeds.txt` | UI `action=list`, fixture commençant par `TITLE: Synthetic` | Format complet de segmentation/parser non acquis |
| Concept courant | `seed.txt` | Test `action=select&i=0` | Écriture globale ; pas d’ID de livre ou de version visible |
| État de pipeline | `state.json` | `action=status`, fixture `phase`, `chapters_drafted` | Ne garantit pas le contenu du manuscrit |
| Journal | `run.log` | API de statut/logs | Aucun run ID ou cloisonnement multi-livre dans les UI |
| Statut Writer | `writer_status.json` | Lecteur historique ; démonstrateur | Emplacement serveur exact non confirmé ; divergences avec la fixture |
| Export principal | `exports/manuscrit.md` ou répertoire absolu d’exports du démonstrateur | Téléchargement et affichage | Nom fixe, risque de confusion entre essais |
| Manifeste | `manifest.json` | Démonstrateur ; cité dans annonces | Pas de manifeste réel multi-chapitres acquis |

Les tests HTTP substituent explicitement `AN_DIR`, `RUN_LOG`, `STATE`, `SEEDS`, `SEED_CUR`. Ils placent `writer_status.json` à la racine de leur répertoire synthétique et `manuscrit.md` sous `exports/`. Le démonstrateur place au contraire **statut, manifeste et manuscrit dans le même répertoire absolu `autonovel-exports`**. Sans serveur acquis, il serait incorrect de déclarer ces deux conventions raccordées. [A08 lignes 54–66 ; A10 lignes 17–20]

### 5.2. Trois ensembles littéraires à ne pas fusionner

| Ensemble acquis | Identité dans les octets | Relation au service |
|---|---|---|
| `YOS0/runtime/apps/autonovel/exports/manuscrit.md` | `Untitled Novel`, `Chapitre 01`, `Chapter One: Temporal Notation`, Ysolde/cartographie | Candidat historique au chemin d’export ; pas la preuve d’un manuscrit « Whispers » |
| `06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md` | `Chapitre premier — Le temps des choses lentes`, Lila | Export distinct documenté dans le registre d’URL |
| `CHAPTER_1_TEXT` du démonstrateur | `L’Enfant et la Toile du Monde`, Maïa, `L’Œil de la Feuille et le Regard du Ciel` | Littéral embarqué dans le Python, pas résultat d’un appel LLM de ce script |

Les messages **H** `cXvpyAAsCIMNaq8pmrykoU`, `Kgrav6fSkDrHieDR93ho1kTgwcjSIDHYVJqNA8J3tXO3-11` et `Z9ufO548WkWmrwqBcQu2Fc` parlent successivement de « Whispers », d’un moteur GLM-5.2, puis de deux chapitres et dix arcs. Ces annonces ne désignent pas automatiquement les octets acquis. Un lien `/autonovel-exports/manuscrit.md` est une **adresse mutable**, pas un identifiant de livre. [A02, A10, A15, A16]

### 5.3. Identité de projet et autorité

L’entrée acquise du registre conserve `project_id: null`, `review_key: NEW:writer-studio`, `canonical_repository: null` et `repository_status: REVIEW_REQUIRED`. L’index la rattache à la famille YOS ; le guide de consolidation précise le parent `YW-000100`. Ce sont les métadonnées du snapshot amont, pas une interdiction de créer le dépôt dédié autorisé dans la mission présente. Aucun ID YW Writer ne doit être inventé. [A12]

L’index mentionne `Writing Bot` comme agent associé ; l’extrait AGENTS prévient que sa mission n’est pas écrite et que son identité avec Writer n’est pas établie. La présence d’un nom dans une liste ne prouve donc ni un profil d’exécution, ni une délégation raccordée. [A12 index L30, L253 ; [AGENTS](../../evidence/sources/yos/AGENTS.md), L139]

## 6. Flux de bout en bout reconstitués

### 6.1. Contrôle historique de génération — flux exprimé par les UI

```text
Ouverture AutoNovel
  -> GET /api-autonovel/run?action=list
  -> affichage catalogue
  -> sélection (automatique au chargement dans l’UI runtime)
       -> GET ...?action=select&i=N [ou idx=N dans le POC]
  -> GET ...?action=status, puis toutes les 5 s

Clic Générer concept
  -> POST /api-autonovel/generate?n=N
  -> réponse texte -> rechargement catalogue

Clic Lancer
  -> GET ...?action=start&phase=PHASE&cycles=N
       [POC : max_cycles=N ; full_auto au lieu de full]
  -> rafraîchissement d’état

Clic Arrêter
  -> GET ...?action=stop
  -> rafraîchissement d’état

Afficher les exports [UI runtime]
  -> GET ...?action=outputs
  -> liens /autonovel-exports/{name}
```

Le serveur qui traduirait ces requêtes en lancement Python, choix de fournisseur, contrôle de doublon, écriture d’état et annulation n’est pas livré dans le manifeste. Les fichiers `api_client.py`, `draft_chapter.py`, `export_book.py` et le lanceur amont original ne sont pas acquis dans ce lot. Les deux lanceurs acquis sous `paused-entrypoints/` sont des **remplacements de refus**, pas le pipeline originel. [A01, A03, A04, A09]

### 6.2. Lecture historique — flux directement visible

```text
Hub -> /writer/
          +-> GET /api/writer-status -> métadonnées via textContent
          `-> GET /autonovel-exports/manuscrit.md -> texte via textContent
                  +-> lien download Markdown
```

Les deux lectures sont indépendantes ; le client ne compare ni hash, ni run ID, ni horodatage commun. Un statut récent peut donc être affiché à côté d’un ancien manuscrit si le serveur les désynchronise. Cette incohérence est **possible architecturalement**, non constatée sur un service par cette analyse. [A05]

### 6.3. Lecture portail — flux réduit

```text
Portail -> /studios/writer/
              -> GET /api/studios/writer-status -> texte d’état
              -> manuscrit : message fixe, aucun fetch
              `-> lien de repli -> autre origine /writer/ historique
```

Aucune consommation LLM n’est déclenchée par ce JavaScript. Cela n’atteste pas à soi seul l’absence de tout effet côté serveur de l’endpoint, dont l’implémentation manque. [A07]

### 6.4. Génération malgré consignation : annonce d’une autre voie

Le message **H** `KFGv5mRwX2qFkQMVhS3wSf` reconnaît que le pipeline AutoNovel est consigné en 503 et annonce la production directe du chapitre Lila via Hermes/GLM-5.2. L’existence d’un chapitre français acquis est une preuve d’artefact, pas la preuve que le refus AutoNovel a été levé. Une voie Hermes directe peut produire du contenu en dehors de la vieille route HTTP : **les barrières AutoNovel ne sont pas une interdiction technique globale de tout appel à un LLM par l’écosystème.** [A02, A09, A16]

## 7. Le démonstrateur natif : ce qu’il fait réellement

### 7.1. Séquence lisible

`writer_studio_engine.py` charge un module `hermes_memory_tools` depuis un chemin absolu ajouté à `sys.path`, puis, quand `generate_chapter()` est appelé :

1. crée le répertoire d’exports ;
2. **écrase** `manuscrit.md` avec le littéral `CHAPTER_1_TEXT` ;
3. écrit `manifest.json`, un seul chapitre, mots comptés par `split()` et QA prédéfinie ;
4. écrit `writer_status.json` avec `ok: true`, `stage: chapter_1_ready`, `chapter_count: 1`, `qa_status: certified` ;
5. appelle `hmem.ingest` avec un RETEX affirmant que le texte est validé ;
6. consulte les issues de la société Paperclip, cherche `YWO-111`, puis tente un `PATCH status=done` et un commentaire ;
7. affiche une phrase de succès finale. [A10 lignes 66–168]

Il n’y a dans ce script **aucun appel à un modèle de génération**, aucune conception de personnages exécutée, aucun rappel mémoire, aucune boucle de chapitres, aucun dialogue entre agents et aucune évaluation stylistique calculée. Les noms d’agents sont dans des chaînes et des métadonnées. `coherence_score: 0.98`, `CONFORME` et l’anti-slop « vérifié » sont des valeurs fixes, pas des résultats d’audit. [A10 lignes 25–64, 92–97]

### 7.2. Couplage et effets de bord

Les écritures locales précèdent l’ingestion mémoire et la clôture du ticket ; il n’y a pas de transaction couvrant ces opérations. L’ingestion mémoire n’est pas entourée par le `try` réservé à Paperclip : si elle échoue, des fichiers peuvent déjà avoir été publiés avec `ok: true` sans ticket réconcilié. À l’inverse, une erreur Paperclip est seulement imprimée, puis le script affiche quand même son message de succès. Si YWO-111 est introuvable, aucune erreur explicite n’est produite. [A10 lignes 118–165]

Les requêtes Paperclip visibles passent par HTTP loopback, avec `Origin` et `Content-Type`, sans en-tête `Authorization` ni timeout explicite dans ce code. L’analyse ne conclut pas que l’API est publiquement ouverte : elle constate uniquement l’absence de ces mécanismes dans le client acquis. Le module mémoire n’étant pas livré, ses propres secrets, fournisseurs, coûts ou garanties ne peuvent pas être audités ici. [A10 lignes 22–23, 127, 131–160]

Le titre « Native Engine » et la docstring disant « garantit » sont donc à classer comme présentation, non comme contrat réalisé. Ce démonstrateur doit rester une **preuve de structure et de risques**, jamais un raccourci de reprise.

## 8. Barrières : architecture de refus et portée

### 8.1. Quatre couches distinctes

| Couche | Contrôle retrouvé | Portée et limite |
|---|---|---|
| UI Hub | Bouton de nouveau thème désactivé | Empêche ce clic, pas les appels HTTP directs ; anciennes pages AutoNovel encore munies de boutons |
| HTTP | Tests exigeant 503 pour thème, concepts et start ; 409 pour stop | Contrat du serveur candidat référencé, pas implémentation serveur acquise |
| CLI | Deux scripts refusent et sortent 78 | Vérifiable statiquement dans ces scripts ; installation effective ailleurs non prouvée |
| Hôte | Scope de quarantaine et processus SIGSTOP décrits | État historique externe au dépôt ; non inspecté ; ne pas présumer les processus encore récupérables |

Les tests HTTP exigent le refus **avant** `ps`, lancement de processus, appel réseau ou signal OS. Ils couvrent corps invalides, phases invalides, préfixes de route et répétitions de paramètres. Le stop en 409 est intentionnel : il évite de signaler arbitrairement des processus pendant la quarantaine ; ce n’est pas la preuve d’une capacité normale d’annulation. [A08 lignes 113–185]

Le README des barrières précise qu’elles ne protègent ni les processus déjà chargés en mémoire, ni les autres scripts, ni les déclencheurs externes. Leur retrait attend un pipeline borné à un chapitre et une revue des coûts/effets Git. [A09]

### 8.2. Levée documentaire ≠ reprise des processus

Le delta du 7 décembre, §42, conserve les barrières issues des PRs #578/#579/#581 et exige un GO d’exécution distinct avant inspection de récupération, retrait HTTP/UI ou restauration de lanceurs. Il décrit trois processus retenus dans un scope utilisateur au 11 novembre et un rollback des anciens lanceurs ; après un mois et les changements d’hôte, leur état est à revérifier. Ce document ne propose aucune commande de reprise et ne recommande pas d’envoyer de signal. [A11 L1481–1488]

L’archive AutoNovel du 1er décembre est, elle aussi, décrite comme **archive seulement**, sans service, port ou Serve relancé ; le lanceur archivé refusait encore en code 78. Cette migration de fichiers ne vaut pas activation sur le N100. [A11 L755–772]

## 9. Dépendances et responsabilités : ce qui est connu et ce qui manque

| Dépendance | Rôle retrouvé | Niveau de preuve / manque |
|---|---|---|
| Navigateur, HTML/CSS/JS natif, `fetch` | Toutes les UI complètes | C ; pas de bundle/framework requis dans ces fichiers |
| Font Awesome CDN | Icônes AutoNovel 6.4.0, lecteur historique 6.5.1 | C ; dépendance réseau de présentation ; portail Writer sans CDN dans le fichier acquis |
| Serveur Hub Python `server.py` | Dispatch API, fichiers, barrières | T/H ; référencé par les tests, non livré dans le manifeste |
| Système de fichiers AutoNovel | Graines, état, journal, exports | C/T ; formats et atomicité serveur incomplets |
| Processus OS / `ps` | Statut historique de génération | T ; les tests permettent uniquement un faux `ps` pour les lectures concernées |
| AutoNovel amont Python/uv | Fondation, rédaction, révision | H ; clone annoncé, source complète non acquise |
| Anthropic / OpenRouter, modèles Claude | Génération historique | Textes C/H ; configuration et appels réels non acquis |
| Pandoc / LaTeX | EPUB et mise en page | H ; pas d’exporteur ni d’artefact EPUB/PDF acquis dans ce lot |
| Hermes gateway / profils d’agents | Voie d’exécution ou rédaction directe annoncée | H ; absence de raccordement Writer complet dans les sources techniques acquises |
| OpenViking / `hermes_memory_tools` | Mémoire, RETEX | C pour l’appel du démonstrateur ; module et garantie de recall non acquis |
| Paperclip | YWO-111 et historique d’exécution | C pour les requêtes du démonstrateur ; aucun schéma complet ni contrôle de rattachement Git |
| Tailscale, systemd, hôtes opérateur/N100 | Exposition et supervision historiques | D/H ; aucune accessibilité actuelle certifiée par cette analyse |

Le fournisseur est historiquement mouvant : le POC affiche Anthropic pour les phases ; la seconde UI affirme OpenRouter ; les annonces citent Claude 3.5 Sonnet puis Claude Sonnet 4.6 ; les échanges de décembre attribuent des productions à GLM-5.2. Sans lockfile, configuration ni reçus de run acquis, **aucun modèle unique n’est déclaré comme dépendance runtime certifiée de Writer Studio**. [A03, A04, A02 messages `KuiHPvlc4KsplfxbRWWrmm`, `Nvzgz8OyflezGHeaHMzOt7`, `KFGv5mRwX2qFkQMVhS3wSf`]

## 10. Écarts entre architecture envisagée et code acquis

| ID d’écart | Intention / annonce | Présent dans le corpus | Conséquence pour une reprise |
|---|---|---|---|
| GAP-A01 | Pipeline roman complet | UI et descriptions ; pas les moteurs amont | Ne pas promettre une relance fonctionnelle à partir du seul dépôt de récupération |
| GAP-A02 | Un seul chapitre et coût maîtrisé | Pas de limite de chapitre ni budget dans les requêtes UI ; bouton suspendu | Contrôle obligatoire côté exécuteur avant tout GO |
| GAP-A03 | Contrat API uniforme | Deux dialectes : `idx/i`, `max_cycles/cycles`, `full_auto/full`, état plat/imbriqué | Choisir un contrat versionné ; ne pas renommer silencieusement les champs historiques |
| GAP-A04 | Lecteur riche, thème sombre, sommaire | Lecteur historique brut, clair, sans commandes annoncées | Séparer promesse UI et artefact récupéré |
| GAP-A05 | Studios unifiés en même origine | Page portail locale, manuscrit non servi, repli externe | Même origine incomplète ; besoin d’une vraie façade de lecture |
| GAP-A06 | État et contenu cohérents | Deux lectures indépendantes et noms fixes | Introduire identité de livre/run et empreinte de contenu |
| GAP-A07 | Génération « native multi-agents » | Démonstrateur à prose et QA fixes | Ne pas interpréter `certified` comme preuve QA |
| GAP-A08 | Audit indépendant | Scores et verdicts codés en dur ; graphiques affirmatifs | Exiger un reçu d’audit lié aux octets, distinct du générateur |
| GAP-A09 | Multi-chapitres YWO-111 | Script fixe à un chapitre tentant `done` | Écriture de statut de ticket non équivalente à satisfaction du périmètre |
| GAP-A10 | Reprise après quarantaine | Barrières HTTP/CLI conservées, scope seulement décrit | Pas de retrait ni restauration sans GO et plan de récupération |
| GAP-A11 | Contrôle de doublon et concurrence | Mention UI et annonces, pas de verrou acquis | Pas de garantie actuelle contre doubles runs/écrasements |
| GAP-A12 | Tests « verts » de bout en bout | Sources de tests, serveur candidat absent ; aucun reçu actuel | Qualifier précisément ce qu’ils vérifient ; ne pas déclarer la suite passée |
| GAP-A13 | Registre central dérivant tous les liens | Registre extrait + URLs littérales dans les lecteurs et cartes | Dérivation automatique non démontrée ; risque de liens périmés |
| GAP-A14 | Mémoire et clôture fiables | Écriture locale puis effets mémoire/ticket non transactionnels | Séparer production, publication, mémoire et décision de clôture |
| GAP-A15 | Chapitres 1–2 et manifeste à 10 arcs | Annonces et run-trace ; démonstrateur à 1 chapitre | Ne pas reconstruire un chapitre 2 absent des octets acquis |

Sources de ces écarts : GAP-A01/02/03 [A03, A04, A06, A09] ; A04/05 [A05, A07, A02 `cXvpyAAsCIMNaq8pmrykoU`] ; A06/07/08/09/14/15 [A05, A10, A17, A18, A02 `Z9ufO548WkWmrwqBcQu2Fc`] ; A10 [A11, A12] ; A11 [A03, A04, A08] ; A12 [A08, A19] ; A13 [A05, A07, A15, A02 `L1K40EzeqxdMv4MzZJVnDA`].

## 11. Socle de reprise documentaire, sans activation

La reprise peut s’appuyer immédiatement sur les **artefacts** : UI complètes, lecteur sûr par texte inerte, exemples de fichiers, barrières de refus et tests à reprendre comme spécification. Elle ne doit pas s’appuyer sur les proclamations « tous fonctionnels », les badges verts, une clôture Paperclip ou une signature QA sans reçu indépendant.

Les prochaines décisions techniques à prendre, **sans qu’elles soient acceptées ou exécutées ici**, sont : définir une façade de lecture versionnée ; choisir une seule identité de livre/run ; conserver les endpoints dangereux fermés ; acquérir séparément le serveur et l’amont AutoNovel nécessaires ; faire du chapitre borné, du budget, de l’idempotence et du contrôle des effets Git des critères bloquants ; puis documenter une vraie preuve de génération et d’audit avant toute ouverture runtime. Les schémas et routes illustratifs correspondants sont volontairement isolés comme **propositions nouvelles non acceptées** dans [le second document](02-interfaces-et-contrats.md#9-contrats-proposés--nouveaux-non-acceptés-non-implémentés).

### Limites finales

Cette analyse n’a ni inspecté les hôtes, ni vérifié un processus suspendu, ni interrogé une URL, ni testé un endpoint, ni appelé un fournisseur, ni validé une publication. La seule vérification actuelle revendiquée est **la lecture statique du corpus fourni**. Les éléments absents sont dits absents du lot ou du manifeste, non déclarés inexistants dans tout l’historique Y-OS.
