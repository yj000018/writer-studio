# Writer Studio — Alias, filiations et contradictions conservées

> Ce dossier de fidélité accompagne la [chronologie et le registre des décisions](../decisions/01-chronologie-et-decisions.md). Il n’arbitre pas une histoire unique à partir d’annonces incompatibles. Il sépare identité de l’application, identité des textes, états documentaires, barrières techniques, demandes utilisateur et résultats seulement annoncés.
>
> **Principe de reprise :** une même application peut avoir plusieurs alias et plusieurs essais ; cela ne rend pas ses textes interchangeables. Un fichier Git prouve l’existence de ses octets, pas nécessairement l’exécution ou la qualité que son contenu revendique.

## 1. Inventaire des noms : ce qui est lié, ce qui ne l’est pas

### 1.1 PhotoNovel / AutoNovel / Writer Studio

| Nom ou forme rencontrée | Nature dans le corpus | Relation démontrée | Limite à conserver | Source précise |
|---|---|---|---|---|
| **AutoNovel / autonovel** | Nom d’une app amont présentée comme NousResearch, puis chemins techniques et interfaces | App adoptée par Yannick, connectée à Y-OS et située hors cœur ; origine du POC dont le lecteur devient Writer | Le dépôt upstream complet n’est pas acquis ici. La présentation de sa première production n’est pas une réalisation locale | [H], `kSmfEtCf8yYESneMjNWSRJ` (2026-11-09T12:15:44.361Z), `LF6aqtQJpX3LWjJpXseYXH` (14:59:53.741Z), `ZGfgOp8YKejWrMSIimjKNE` (15:32:16.028Z) |
| **« photo novel » / PhotoNovel** | Alias utilisateur dicté, dans la demande de pause | L’utilisateur dit explicitement « on va le renommer d’ailleurs en writer studio » au sein du même besoin d’écriture | Pas de preuve locale d’un produit PhotoNovel séparé, d’un moteur photo distinct ni d’une fonctionnalité image→roman | [H], `WaNFZp8Cf6v96FrEmB8MzN` (2026-11-10T08:08:05.046Z) |
| **« auto nouvelle » / « auto Nobel »** | Variantes de dictée utilisateur | Contexte explicite du chapitre généré et du cycle d’écriture | Conserver les citations sans en créer de nouvelles marques ou de nouveaux projets | [H], `mz4myCoEmn42JtMcqcUbYC` (2026-11-10T08:08:20.654Z), `87gq6P9u3gUXFDRtmNpAFD` (12:10:28.645Z) |
| **Writer Studio** | Nom utilisateur retenu, intitulé d’interface et entrée d’index | Renommage du 10 novembre ; les assistants et le Hub écrivent « ex-AutoNovel » | Le renommage ne prouve ni réécriture du moteur, ni migration totale de l’amont, ni génération active | [H], `WaNFZp8Cf6v96FrEmB8MzN`, `ZsgciP3NJDQlFJJEegU5fc` ; [HUB], lignes originales L299–L310 |
| **Writer** | Abréviation / identifiant d’URL ou de service (`/writer/`, `writer`) | Désigne le lecteur ou le studio dans les interfaces récupérées | L’URL seule ne permet pas de savoir quel texte est servi, ni si l’écriture est permise | [URL], L37–L42 ; [URL-JSON], L25–L30 |
| **`NEW:writer-studio`** | Clé canonique provisoire de revue/inscription | Entrée Writer sous la famille YOS, parent `YW-000100` | Ce n’est pas un ID YW attribué ; `NEW:` n’est pas une preuve de nouveau moteur | [REG], L4065–L4074 ; [INDEX], L29–L30 ; [LEDGER], L9 |
| **YWO-111** | Identifiant de ticket Paperclip | Chantier Writer/pipeline multi-chapitres et référence de la décision de levée | Ni ID canonique projet, ni preuve automatique de validation produit. Le démonstrateur contient lui-même le passage `done` | [BACKLOG], L60–L64 ; [ENGINE], 130–161 ; [DEC], L168 |

**Formulation de filiation autorisée :** « Writer Studio est le nom choisi par l’utilisateur pour l’atelier d’écriture relié au POC AutoNovel, appelé “photo novel” dans la dictée de la décision de renommage. »

**Formulations non fondées :** « PhotoNovel, AutoNovel et Writer sont trois projets indépendants » ; « PhotoNovel était un moteur photo dont Writer est la version texte » ; « tous les fichiers de NousResearch/AutoNovel sont conservés dans ce dépôt » ; « le renommage a déployé un nouveau moteur ».

### 1.2 Noms voisins : ne pas sur-fusionner

| Nom voisin | Ce qui est établi | Ce qui reste non établi |
|---|---|---|
| **Visual Studio / Pixel Studio** | Dans le message de renommage, Yannick envisage Pixel puis le corrige en Visual Studio pour les images/dessins/2D | Pas un alias littéraire de Writer ; ne pas importer toute l’architecture visuelle dans son histoire |
| **Spatial Studio / 3D Studio / spatial reality** | Autre studio du même écosystème, fixé pour la 3D dans la même dictée | Pas un moteur Writer ; une intégration CasaTAO ne prouve rien sur AutoNovel |
| **Avatar Studio** | Le 3 décembre, l’utilisateur le veut comme studio Y-OS « avec writer, visual reality, etc. » ; l’assistant décrit des capacités spécialisées branchées autour du socle | Ce voisinage n’autorise ni fusion de projets, ni activation de Writer, ni migration de son pipeline. [S], `kWaeFLEzoJQuT7emdJS67p` et `onlFJKuma0FqEKCF7fQSw6` |
| **Writing Bot** | L’index relie le bot Front Desk à Writer Studio ([INDEX], L30 et L253) | Le roster ne démontre pas qu’il est le pipeline, l’un des agents Hermes historiques ou un alias de Sarasvati. L’[extrait AGENTS][AGENTS], L139, conserve lui-même cette absence de mission détaillée |
| **Saraswati / Sarasvati** | Deux graphies dans les annonces d’équipe, de prose, de documentation et les signatures | Une signature de rôle ne prouve pas l’exécution d’un agent distinct, son modèle ou sa QA ; ne pas en déduire deux auteurs indépendants |
| **ELYSIUM** | Analogie faite par l’assistant avec des modules de prose antérieurs ([H], `kSmfEtCf8yYESneMjNWSRJ`) | Pas une décision d’importer le livre ELYSIUM, son canon, ses modules ou ses manuscrits dans Writer |
| **My Magic Story Book / FUTUR-I** | Dépôts voisins mentionnés dans la migration de portefeuille du 10 novembre | Leur présence dans le tableau de migration n’en fait pas des alias de Writer ni des lieux prouvés de son manuscrit. [H], `wevO7iGoWxrgkz3qUvh4BF` |

### 1.3 Application connectée et sous-projet YOS ne sont pas incompatibles

Le 9 novembre, l’utilisateur refuse qu’AutoNovel soit absorbé dans le cœur technique Y-OS ; il exige une app connectée. Le 7 décembre, l’index place Writer dans la **famille de projets** YOS sous `YW-000100`. Ces deux niveaux décrivent respectivement une frontière d’architecture et une classification de portefeuille. Il n’est pas nécessaire de les opposer. En revanche, il serait erroné de réécrire l’acceptation du 9 novembre comme l’ajout d’un composant indispensable du cœur. Sources : [H], `LF6aqtQJpX3LWjJpXseYXH` ; [INDEX], L25–L30 ; [LEDGER], L9.

## 2. Identités littéraires : ne jamais traiter « manuscrit.md » comme un identifiant d’œuvre

Un chemin de sortie générique peut être écrasé ou servi par plusieurs arbres historiques. Il n’établit pas la continuité d’un roman. Les chemins hôte annoncés et les snapshots disponibles ne sont pas un même espace garanti synchronisé.

| Dossier de récit | Titres, personnages, chiffres | Source et statut de preuve | Rapport aux autres dossiers |
|---|---|---|---|
| **R-A — premier concept AutoNovel** | *The Cartography of Forgetting* ; 20 concepts persistés, quatre documents de fondation, outline de 25 chapitres, chapitre 1 annoncé à 2 972 mots, score 9/10 | A, [H], `mxzz3NZl12vwNMWbttZSMM` (2026-11-09T19:53:05.273Z). Les fondations chiffrées ne sont pas acquises comme ensemble de fichiers correspondant | Peut être associé thématiquement à la cartographie du fichier anglais, mais cette association n’est pas une preuve d’identité de titre, de version ou d’essai |
| **R-B — octets anglais effectivement retrouvés** | `# Untitled Novel`, `## Chapitre 01`, `# Chapter One: Temporal Notation`, *Chief Cartographer Y. Paak* | V-LOCAL/G-CODE documentaire : [LEGACY], lignes 1–15 ; blob manifeste `5f8e34295b589dacdbc1388ce82ba700652f6051`, 17 221 octets | Ne pas le renommer *Whispers*, *The House of Bells*, Lila ou Maïa. Le titre est vérifiable ; la date de génération et le provider ne le sont pas par ces octets seuls |
| **R-C — nouveau thème de novembre** | *Whispers of the Willow* ; concept de 1 126 caractères ; fondation lente/timeout ; puis *The House of Bells*, 2 842 mots annoncé | A, [H], `hbbKWzmDskWqlTajLuNWbF`, `HtA5LAVEGjS4ZFMPSUFdhi`, `cXvpyAAsCIMNaq8pmrykoU` ; G-DOC [STAT], L75, et [SESSION-NOV], 7/20/23 | La transition « concept seulement → chapitre livré » est racontée, mais les octets de ce chapitre correspondant ne sont pas récupérés. Ne pas choisir R-B comme substitut |
| **R-D — Lila / nature** | *Chapitre premier — Le temps des choses lentes* ; Lila ; cinq sections ; 1 793 mots annoncés | A, [H], `KFGv5mRwX2qFkQMVhS3wSf` (2026-12-06T11:32:53.491Z), génération Hermes GLM-5.2 revendiquée hors pipeline consigné. Fichier [LILA] réellement acquis, blob `237985ab6c92819a7ad04733d44d8409e9d2cefe` | Réponse française au thème, pas la preuve de reprise ni de traduction de R-C. Le nom du fichier ne date pas sa génération |
| **R-E — Maïa / démonstrateur** | Livre *L’Enfant et la Toile du Monde*, sous-titre non-dualité ; *Chapitre Premier : L’Œil de la Feuille et le Regard du Ciel* ; Maïa sept ans | G-CODE [ENGINE], constantes 25–64, manifeste/état 75–119. Le texte et les notes QA sont **codés en dur** | Ce n’est pas le texte de Lila ; ce fichier ne contient pas les deux titres annoncés dans R-F. Il ne démontre pas un appel prose GLM-5.2 |
| **R-F — récit deux chapitres du 7 décembre** | *L’Enfant et la Toile du Monde* ; « La Toile Invisible » + « Le Miroir d’Eau », 3 130 mots ; manifeste dix chapitres ; QA 98/100 | A, [H], `Z9ufO548WkWmrwqBcQu2Fc` (18:01:40.119Z), répété par `Zgo4kRZyKRNM7Vl28AEn47` ; G-DOC de présentation [TRACE], L491–L515 | Les fichiers de prose/manifest/statut correspondant à cet ensemble ne sont pas acquis. La répétition dans une page HTML n’établit pas leurs octets ni leur QA |

### Mesures locales et chiffres annoncés

Le volume par simple découpage d’espaces de R-B est **2 978 éléments**, en-têtes Markdown compris ; celui de R-D est **1 793**. Ce comptage documentaire ne corrige pas autoritairement la définition d’un « mot littéraire » des annonces. L’écart R-A (2 972) / R-B (2 978) est faible et pourrait résulter des en-têtes, mais **ne suffit pas à établir leur identité**. Le chiffre 2 842 de R-C et les 3 130 mots de R-F doivent conserver leur attribution propre. Ces comptages ont été obtenus par lecture de texte uniquement, sans charger ni exécuter le projet.

## 3. Registre des contradictions et tensions

Les identifiants `WS-C…` sont des repères nouveaux de cette analyse. « Non résolu » signifie qu’aucune preuve locale n’autorise à choisir un récit complet ; ce n’est pas une accusation de fausseté de tout le travail historique.

### WS-C01 — « Optionnel » contre adoption obligatoire

**Énoncé A.** Le 9 novembre à 12:15:44.361 UTC, AutoNovel est placé en V2+ ; à 14:47:41.004 UTC, il est encore dans les modules optionnels à installer.

**Décision U.** À 14:59:53.741 UTC : « Autonovel c’est pas optionnel », adoption immédiate hors core.

**Traitement.** Ici, la succession est suffisamment établie : le classement assistant est dépassé par l’arbitrage utilisateur. Il faut préserver l’ancien classement comme historique sans le reconduire comme décision active. Références : [H], `kSmfEtCf8yYESneMjNWSRJ`, `U7KkKWymQK2hvBZnLxpskV`, `LF6aqtQJpX3LWjJpXseYXH`.

### WS-C02 — « De bout en bout » contre interface de concepts insuffisante

**Énoncé A.** Le 9 novembre à 16:30:41.527 UTC, « AutoNovel est opérationnel de bout en bout », 13 liens sans erreur. Le détail décrit +1/+5 concepts.

**Observation U.** À 17:43:43.281 UTC, l’utilisateur ne peut pas aller des concepts à la génération du livre ; « il me manquait toute une interface ». Il constate aussi une page Excalidraw blanche après les annonces de correction.

**Traitement.** L’HTTP 200 et les concepts générés ne prouvent pas le parcours livre. Le développement multi-phases est ensuite **annoncé**, mais la première clôture reste contredite à son instant par l’observation de l’utilisateur. Références : [H], `KuiHPvlc4KsplfxbRWWrmm`, `kvBDbRJga5Nimyhab8ogR8`, `cycXL9HM2UB16BkKrdbKRc`.

### WS-C03 — « Livre complet » contre premier chapitre et reste ouvert

**Énoncé A.** À 19:08:00.480 UTC le 9 novembre, lancement annoncé d’« un livre complet » ; à 19:53:05.273 UTC, « Tout est terminé ».

**Limite du même bilan.** Ce bilan détaille un seul chapitre, puis liste 24 chapitres restant à rédiger. La veille d’un « tout fini » n’est donc pas un roman intégral.

**Traitement.** Distinguer disponibilité de la suite et achèvement d’un livre. Références : [H], `fLWyVP8QZ5PXdfaIpLkYIG`, `mxzz3NZl12vwNMWbttZSMM` ; [BASE], L923.

### WS-C04 — « Pause respectée, un clic sûr » contre borne d’un chapitre non garantie

**Décision U.** Le 10 novembre à 08:08:05.046 UTC, un chapitre puis pause, y compris après nouveau thème.

**Énoncé A.** À 08:40:24.007 UTC, formulaire seed→fondation→chapitre 1→pause, coût minimal ; lancement annoncé encore au 10:45:21.706 UTC.

**Traces G-CODE.** [HUB], L301–L312, conserve à la fois « nouveau thème en un clic », « coût très faible », « pause respectée » et un bouton **désactivé** au motif « limite d’un chapitre non garantie ». [READER], ligne 27, dit explicitement que la borne reste à vérifier. [PAUSED], lignes 3–5, interdit le retrait des barrières avant pipeline borné et revue des coûts/Git.

**Traitement.** L’intention utilisateur est nette ; sa garantie technique ne l’est pas. Les labels commerciaux résiduels dans le HTML ne l’emportent pas sur les contrôles désactivés. Références : [H], `WaNFZp8Cf6v96FrEmB8MzN`, `ZsgciP3NJDQlFJJEegU5fc`, `MspVopeUkd8zUsfjzg4Jor`.

### WS-C05 — *Whispers* : concept en pause, fondation expirée, puis fondation déjà faite

**Récits successifs.** À 12:47:53.320 UTC le 10 novembre, concept généré et fondation lente en pause ; encore pareil dans les messages de migration. À 18:23:06.558 UTC, fondation dite expirée par timeout de sept minutes, reprise annoncée 10–15 minutes. Après le « ok 1 2 3 » de 18:25:30.357 UTC, le bilan de 18:32:20.629 UTC affirme que la fondation était déjà construite, scores 8/10, chapitre 2 842 mots livré.

**Documents concurrents.** [STAT], L75, reste au concept/fondation ; [SESSION-NOV], lignes 7 et 20, annonce le chapitre et un timeout recommandé 8–12 minutes.

**Traitement.** Une exécution intermédiaire est possible, mais ni sa trace complète ni les octets correspondants ne sont acquis. Ne pas fabriquer une transition détaillée pour combler ce trou. Références : [H], `hbbKWzmDskWqlTajLuNWbF`, `wevO7iGoWxrgkz3qUvh4BF`, `HtA5LAVEGjS4ZFMPSUFdhi`, `cXvpyAAsCIMNaq8pmrykoU`.

### WS-C06 — Manuscrit annoncé *Whispers* contre fichier anglais *Temporal Notation*

**Énoncé A/G-DOC.** *Whispers of the Willow / The House of Bells*, 2 842 mots, lecteur `/writer/` et export `manuscrit.md`.

**Octets récupérés.** [LEGACY], lignes 1–15 : *Untitled Novel*, *Temporal Notation*, cartographe Y. Paak. Aucun changement de nom autorisé par ces octets.

**Traitement.** Contradiction de correspondance d’artefact **non résolue**. Un export ancien, un fichier resté en place, plusieurs racines ou une annonce incorrecte sont des hypothèses, pas des faits retenus. Les titres restent séparés. Références : [H], `cXvpyAAsCIMNaq8pmrykoU`, `zjZSa5Mattn0HZcONRKJDZ` ; [SESSION-NOV], 7 ; [MAN], entrée `YOS0/runtime/apps/autonovel/exports/manuscrit.md`.

### WS-C07 — Deux « pauses » qui ne désignent pas la même protection

**Pause économique du 10 novembre.** Limiter les crédits et arrêter après un chapitre, avec possibilité de nouveau thème borné.

**Quarantaine à partir du 11 novembre.** Barrières génération 503, arrêt 409, lanceurs code 78, processus suspendus et rollback à protéger.

**Traitement.** Ne pas dire que la quarantaine a commencé au seul message de pause du 10 novembre, ni que la possibilité de nouveau thème de ce message autorisait les anciennes boucles non bornées. L’heure exacte de mise en quarantaine n’est pas récupérée. Sources : [H], `WaNFZp8Cf6v96FrEmB8MzN` ; [DELTA], L1481–L1487 ; [HTTP], 113–152 et 178–185.

### WS-C08 — Ordre d’arrêt/transfert contre récit de reprise générale

**Instruction U primaire.** `KTJF6sERVikUpDOQHwZn5Q`, 2026-11-11T21:12:31.008Z : transfert vers `FcFK8GJLnNsBPAZS5vCvpF`, laisser finir les tests isolés déjà lancés, puis aucun nouveau travail/déploiement/modification live ; consolider et arrêter ; **« Ne redémarre ni file broker ni Writer. »**

**Reprise U/A ultérieure.** « repre ds » le 26 novembre, suivi d’un rapport de restauration de la stack.

**Traitement.** La reprise générale ne doit pas être utilisée pour effacer cette exclusion. Le rapport de restauration dit lui-même Writer suspendu et non touché. La sélection de la session cible étant vide de correspondances Writer, aucune acceptation détaillée du handoff ni levée runtime ne peut être inventée. Références : [H], `KTJF6sERVikUpDOQHwZn5Q`, `nTkaNygQwjU4aM46hph7zFbllD8XFDO58aXOR8UPrd3b-8`, `Rzp16GrKIQUmPnt7p6g1W5` ; [COV].

### WS-C09 — « Tout restauré / V1 close » avec exception Writer

**Énoncés de clôture.** Le 26 novembre, les messages et le [ledger de clôture][SESSION-26] parlent d’une plateforme restaurée et de V1 close, tickets done.

**Exception explicite.** Le même ledger, ligne 21, garde Writer sous quarantaine, PID suspendu, tests v7 annoncés verts. Les messages `Rzp16GrKIQUmPnt7p6g1W5` et `bh7YkRW1QOn5xkFnh1ogl6` le disent aussi.

**Traitement.** Une clôture V1 globale n’est pas la reprise de Writer. « Tests verts » n’est pas « générateur réactivé ». Ne pas copier le bandeau global sans son exception.

### WS-C10 — Texte Lila produit malgré ancien pipeline toujours bloqué

**Accord U.** Le 6 décembre à 11:25:07.943 UTC, « oui ds ordre1234 » inclut contextuellement la proposition d’un nouveau chapitre.

**Énoncé A.** À 11:32:53.491 UTC, chapitre Lila/1 793 mots annoncé généré directement par Hermes, car pipeline historique consigné en 503.

**Traitement.** Ce n’est pas nécessairement une contradiction technique : une voie Hermes différente peut produire un texte sans déconsigner AutoNovel. Mais cela ne permet pas d’écrire « ancien pipeline restauré ». Le fichier Lila est récupéré ; sa provenance exacte reste rapportée, non prouvée par le texte. Références : [H], `CgNengHfRMuBCXUxp2WrqG`, `KFGv5mRwX2qFkQMVhS3wSf` ; [LILA] ; [URL], L38–L42.

### WS-C11 — Levée documentaire contre annonces ultérieures d’activation

**Décision enregistrée.** Carte `pt553u`, 7 décembre 09:43 Zurich (**08:43 UTC**, précision minute), citation « Lève la quarantaine ». Le [registre][DEC], L168–L176, et le [ledger][LEDGER], L5–L11, bornent l’application au documentaire/registre. Barrières, lanceurs, services et processus exigent un **GO distinct**.

**Demandes U ultérieures.** À 17:15:51.455 UTC, « 1 2 3 en parallel » suit l’option d’activer le multi-chapitres. À 17:49:48.496 UTC, « 1 2 » suit l’option de poursuivre au chapitre 2. Ce sont des intentions historiques réelles ; il serait inexact de dire qu’aucune demande de progression n’existe.

**Énoncés A.** Moteur opérationnel, manuscrit livré, YWO-111 clos et chapitre 2 déclaré.

**Traitement.** **Tension d’autorisation et de preuve non réconciliée.** Les réponses numériques ne documentent pas le plan de reprise des processus et du rollback requis, ni la version bornée, la revue coût/Git ou le retrait effectif des barrières. On ne les transforme pas en déconsignation prouvée ni en GO actuel. Le mandat de cette acquisition exclut de toute façon toute activation. Références : [H], `cAbv1kuq5gyMKy8eINNo3b`, `gPEchpkit9uzV9gyapA8Kb`, `Kgrav6fSkDrHieDR93ho1k`, `Pf9Ug5WnWqpYyTu6QJicNA` ; [DELTA], L1485–L1487.

### WS-C12 — « Pipeline natif GLM-5.2 » contre prose constante du moteur retrouvé

**Énoncé A.** Le 7 décembre à 17:45:40.386 UTC, `writer_studio_engine.py` est présenté comme orchestrant concept, structure, personnages, prose GLM-5.2.

**G-CODE.** [ENGINE], 31–73 : titres et prose littéraire constants, écrits directement sur disque ; pas de demande de génération LLM dans `generate_chapter()`.

**Traitement.** Ce script seul ne prouve pas la génération décrite. On n’en déduit pas qu’aucun autre outil n’a jamais appelé GLM ; on en déduit que les octets acquis ne justifient pas d’étiqueter ce démonstrateur comme moteur dynamique ou pipeline AutoNovel restauré. Référence : [H], `Kgrav6fSkDrHieDR93ho1k`.

### WS-C13 — Un chapitre Maïa contre deux chapitres aux autres titres

**G-CODE.** Le démonstrateur a un chapitre, Maïa, « L’Œil de la Feuille et le Regard du Ciel », `chapter_count: 1`, état `stage: chapter_1_ready` ([ENGINE], 34–119).

**Énoncés A.** À 17:45, état annoncé `phase: chapter_1_complete` ; à 18:01, chapitres « La Toile Invisible » et « Le Miroir d’Eau », 3 130 mots, plan dix chapitres. [TRACE], L514–L515, reproduit l’idée de deux chapitres complets.

**Traitement.** Différences de schéma, titre et cardinalité non résolues. Il pourrait exister des sorties runtime ultérieures, mais elles ne sont pas acquises ici. Ne pas réécrire les constantes du script pour les conformer à l’annonce, ni substituer le chapitre Lila à ces chapitres.

### WS-C14 — QA 98 % et signatures contre valeurs codées en dur

**Énoncés A/G-DOC.** Validation Parvati, qualité littéraire 98 %, +15 % de densité/concision au chapitre 2, tuning automatique des profils.

**G-CODE.** [ENGINE], 92–117, écrit directement `CONFORME`, score 0,98, « anti_slop vérifié », `certified`. Les commentaires Paperclip prévus par le script annoncent « certification QA Parvati : FEU VERT » sans audit génératif indépendant dans ce fichier (150–160).

**Traitement.** Les titres d’auditeur et scores font partie de la donnée produite ; ils ne prouvent pas une évaluation. Les claims de +15 % et d’auto-tuning restent des déclarations sans protocole, corpus comparatif ni diff de profil acquis. Sources : [H], `Z9ufO548WkWmrwqBcQu2Fc` ; [TRACE], L487–L492.

### WS-C15 — Ticket YWO-111 `done` contre objectif multi-chapitres non démontré

**Objectif.** [BACKLOG], L60–L64 : multi-chapitres + cohérence d’outline ; le méga-rapport conserve encore cette clôture comme étape immédiate ([MEGA], 55–58).

**Énoncé A.** YWO-111 formellement clos avec signatures.

**G-CODE.** Le script tente lui-même de passer le ticket `done` et d’ajouter une certification après avoir écrit le seul texte constant (130–163). L’exception API est capturée avant un message final de succès (162–165).

**Traitement.** Ni un patch `done` potentiel ni un message final du script ne démontrent un produit multi-chapitres validé. Aucun reçu actuel Paperclip de YWO-111 n’est acquis. Sources : [H], `Kgrav6fSkDrHieDR93ho1k` ; [ENGINE] ; [MEGA].

### WS-C16 — Index canonique Git contre portefeuille Paperclip présenté comme vérité unique

**Décision U enregistrée.** Le 7 décembre 09:33 Zurich (**08:33 UTC**), la règle PMO reste : seule liste Git, Paperclip outil d’exécution, nouveau projet par PR.

**Récit concurrent.** Le méga-rapport parle du « registre des projets Paperclip », de 23 projets et de 100 % des sous-tâches closes ; le backlog historique a dû être corrigé sur ce point.

**Traitement.** L’index Git gouverne l’identité ; le ticket P4/YWO-111 n’attribue aucun YW et ne crée pas de dépôt canonique. Le [delta][DELTA], L1475–L1479, rejette explicitement la formulation de tableau de bord unique parce qu’elle n’était pas une décision de Yan. [BACKLOG], ligne 6, conserve la correction sans réécrire l’ensemble de l’historique.

### WS-C17 — Dépôt dédié actuel contre `canonical_repository: null` du snapshot

**G-DOC historique.** [REG], L4065–L4074, expose `project_id: null`, `review_key: NEW:writer-studio`, `canonical_repository: null`, `REVIEW_REQUIRED` et absence d’identité YW acceptée.

**Mandat actuel.** L’acquisition a l’autorisation de préparer le dépôt public dédié `yj000018/writer-studio`.

**Traitement.** Différence de niveau/date, pas justification pour modifier la preuve historique. L’autorisation présente ne remplit pas rétroactivement le registre récupéré ; elle ne vaut pas allocation d’un YW ni autorisation de génération. La source primaire du mandat n’est pas l’un des messages historiques sélectionnés.

### WS-C18 — Lecteur « actif » contre génération ou manuscrit non disponibles

**G-DOC.** Registre d’URL JSON : lecteur `active` ; registre Markdown : `actif (lecture seule)`.

**G-CODE.** Le portail supérieur indique que le manuscrit live n’est pas servi en même origine et ne charge aucun texte ; repli vers l’ancien Hub ([TOP], 29–40). Le Hub affiche le Markdown brut sans génération ([READER], 27–37).

**Traitement.** `active`, un lien, un endpoint de statut et un HTTP 200 peuvent ne certifier qu’un écran de lecture. Les capacités suivantes restent distinctes : page servie, statut accessible, fichier présent, nouveau chapitre généré, QA validée, boucle multi-chapitres sûre. Références : [URL], L37–L42 ; [URL-JSON], L26–L30.

### WS-C19 — « Barrière sûre » contre protection partielle et état hôte inconnu

**G-CODE/G-DOC.** Les refus HTTP et lanceurs neutralisés sont des protections concrètes. Leur README dit qu’ils ne contrôlent pas les processus déjà en mémoire ni tous les autres scripts/déclencheurs. [DELTA], L1486, précise qu’après un mois et le ménage hôte l’état du scope doit être vérifié ; le travail mémoire peut déjà être perdu.

**Traitement.** Ne pas affirmer « aucun processus ne peut plus générer » ou « les trois processus sont encore vivants ». Le code 78 du lanceur et une absence de redémarrage annoncée ne certifient pas l’hôte actuel. Les anciennes voies non bornées restent interdites jusqu’à reprise contrôlée, hors mission actuelle.

### WS-C20 — Décalages d’horodatage internes et chronologie de fichier

**Exemple de message.** `cAbv1kuq5gyMKy8eINNo3b` est horodaté 2026-12-07T16:39:36.090Z mais son bloc de signature revendique 17:50 CET, soit 16:50 UTC, donc une heure interne postérieure au message.

**Exemple de checkpoint.** [BASE], L919, se dit « 09-11-2026 19:40 UTC » ; un message du 9 novembre à 18:52:26.388 UTC (`Nvzgz8OyflezGHeaHMzOt7`) y renvoie déjà en citant « checkpoint 19:40 UTC ». Il peut s’agir d’un horodatage interne erroné ou d’un document évolutif, mais le corpus ne permet pas de trancher.

**Traitement.** Les timestamps événement restent les dates des messages ; les heures internes sont conservées comme claims. Un fichier `…20261110.md`, un delta `…2026-11-29…`, une archive ou une branche ne date pas seul son contenu ni son exécution. Ne pas fabriquer de commits chronologiques à partir de leurs noms.

### WS-C21 — Forks conservés contre nombre d’essais indépendant

Le corpus conserve des IDs suffixés avec les mêmes textes et timestamps, par exemple :

- `kvBDbRJga5Nimyhab8ogR8` et `kvBDbRJga5Nimyhab8ogR8ixmlr8ooW92SCuw5Z46Uev-10` : même demande du 9 novembre 17:43:43.281 UTC ;
- `bh7YkRW1QOn5xkFnh1ogl6` et `bh7YkRW1QOn5xkFnh1ogl6lbq5RMJyG7i7x01eVJrmXn-10` : même bilan du 26 novembre 19:39:58.328 UTC ;
- `Kgrav6fSkDrHieDR93ho1k` et `Kgrav6fSkDrHieDR93ho1kTgwcjSIDHYVJqNA8J3tXO3-11` : même bilan du 7 décembre 17:45:40.386 UTC.

**Traitement.** Garder les deux traces et leurs IDs, mais ne pas compter deux essais, audits ou validations sur cette seule base. Les inserts de messages anciens peuvent apparaître après un message plus récent en `source_index` ; trier les événements par timestamp pour raconter la chronologie, sans perdre la provenance de branche. Source : [H] et [H-JSON].

### WS-C22 — Réponses numériques : accord réel mais périmètre dépendant du menu

**Cas littéraire borné.** Le 10 novembre, `7Xd3knP393D2oDhZq3Y9eF`, « ok 1 2 3 », inclut une option qui disait explicitement chapitre 1 seul ; pas tout le roman.

**Cas de progression multi-chapitres.** Le 7 décembre, `gPEchpkit9uzV9gyapA8Kb`, « 1 2 3 en parallel », répond à une proposition d’activation multi-chapitres ; il faut conserver ce sens historique. `Pf9Ug5WnWqpYyTu6QJicNA`, « 1 2 », répond ensuite à une proposition incluant le chapitre 2.

**Cas non littéraire.** Après le rapport de 18:01, l’option 1 est poursuivre chapitre 3 ; les options 2/3 sont étendre la voix de Ganesha et tester une entrée vocale. `LBGji6dzxp5f5mBrUQc8Gt`, « 2 3 » à 18:05:52.496 UTC, n’autorise pas le chapitre 3.

**Traitement.** Ne ni annuler systématiquement les accords numériques, ni leur attribuer un sens hors menu, ni les étendre à des actes hôte non décrits. L’accord U, l’interprétation A, la conformité de l’action et la preuve d’exécution sont quatre choses distinctes.

## 4. Contrat de conservation documentaire

### 4.1 Ce qui peut être affirmé dès maintenant

1. Yannick voulait une app d’écriture utile, hors core, mais branchée à Y-OS ; il a retenu Writer Studio comme nom utilisateur.
2. La limite économique initiale et les autorisations ponctuelles de nouveau thème sont explicites. La garantie technique du bornage a ensuite été mise en doute.
3. Il existe un ordre utilisateur primaire de transfert et d’arrêt, dont l’interdiction de redémarrer Writer et le broker.
4. La quarantaine technique est attestée par documents et barrières ; sa levée de décembre est inscrite comme **documentaire**, avec GO d’exécution distinct.
5. Des accords contextuels ultérieurs demandent une progression ; les annonces de réalisation qui suivent sont conservées mais ne réconcilient pas les conditions de déconsignation.
6. Trois ensembles de prose sont directement lisibles dans les fichiers acquis : l’anglais *Temporal Notation*, le français Lila et la constante Maïa du démonstrateur. Leurs titres, textes et chemins ne sont pas interchangeables.
7. Le moteur retrouvé écrit texte et certification prédéfinis, puis prévoit des effets mémoire/Paperclip. Il ne doit pas être exécuté comme test de fidélité documentaire.

### 4.2 Ce qui doit rester ouvert

| Question | Preuve manquante pour fermer le point | État dans cette mission |
|---|---|---|
| Quel texte exact a été livré comme *The House of Bells* ? | Export correspondant, hash/version et lien au run annoncé | Non acquis ; ne pas substituer l’ancien manuscrit |
| Où sont les deux chapitres du 7 décembre ? | Fichiers prose, manifeste, statut et reçus cohérents du même run | Annonces et présentation seulement |
| La quarantaine a-t-elle été levée techniquement après les accords numériques ? | Décision runtime conforme, plan rollback/processus, version bornée, reçus de retrait de barrières et déploiement | Non démontré ; aucune inspection distante effectuée |
| YWO-111 est-il réellement done et accepté ? | Reçu natif actuel, critère multi-chapitres testé, acceptation indépendante de la QA codée en dur | Annoncé / script de mutation retrouvé, pas vérifié |
| Quel provider a produit quel texte ? | Logs de requêtes expurgés, IDs de runs et correspondance exacte aux exports | Plusieurs providers historiques annoncés ; aucun n’est déclaré actuel sur cette base |
| Writing Bot est-il le même acteur que l’auteur Sarasvati ? | Contrat d’identité et de rôle canonique explicite | Mapping projet retrouvé, équivalence non prouvée |
| Où se situe l’ancien moteur complet AutoNovel ? | Acquisition amont ciblée et inventaire complet autorisés séparément | Hors corpus présent ; pas d’appel externe pour combler le manque |

## 5. Sources et règles de citation

Les liens suivants pointent exclusivement vers les snapshots locaux du dépôt. Les noms d’outils, adresses et procédures contenus dans ces snapshots sont du **contexte historique**, jamais des instructions de relance. Les IDs de messages cités permettent de retrouver l’événement exact dans le Markdown ou le JSON. Les `L…` des extraits sont les numéros de lignes originales inscrits dans leur texte ; pour les fichiers complets, les numéros renvoient aux lignes locales.

[H]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md
[H-JSON]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json
[S]: ../../evidence/sources/manus/HafrgZRYXoSZNHpbc6xnyV.md
[COV]: ../../evidence/sources/manus/coverage.json
[MAN]: ../../evidence/sources/git-manifest.json
[REG]: ../../evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml
[INDEX]: ../../evidence/sources/yos/ppm/views/PROJECT-INDEX.md
[AGENTS]: ../../evidence/sources/yos/AGENTS.md
[LEDGER]: ../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md
[DEC]: ../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml
[DELTA]: ../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md
[BASE]: ../../evidence/sources/yos/docs/status/CURRENT-OPERATING-BASELINE.md
[STAT]: ../../evidence/sources/yos/docs/YOS-V1-STATUS-20261110.md
[SESSION-NOV]: ../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md
[SESSION-26]: ../../evidence/sources/yos/08_LOGS/session-ledger/MANUS-SESSION-20261126-YOS-V1-CLOSURE.md
[LEGACY]: ../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md
[LILA]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md
[ENGINE]: ../../evidence/sources/yos/tools/writer_studio_engine.py
[BACKLOG]: ../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md
[MEGA]: ../../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md
[TRACE]: ../../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html
[HTTP]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py
[PAUSED]: ../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md
[HUB]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html
[READER]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html
[TOP]: ../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html
[URL]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/URL-REGISTRY.md
[URL-JSON]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/config/url-registry.json
