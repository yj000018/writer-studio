# Writer Studio — Vision, usages et périmètre reconstitués

> **Nature du document :** consolidation documentaire au 7 décembre 2026, non spécification nouvellement approuvée et non autorisation d’exécution. Ce texte reconstitue les intentions à partir des messages utilisateur lus intégralement, des réponses voisines et des snapshots locaux. Il ne certifie aucun service actif. La [matrice fonctionnelle](02-exigences-fonctionnelles.md) distingue les exigences explicites des propositions de l’assistant.

## 1. Conclusion de cadrage

**Writer Studio est l’atelier littéraire connecté à Y-OS, historiquement issu du POC AutoNovel, permettant à Yannick de transformer une intention de livre ou de nouvelle en contenu lisible et récupérable.** L’application doit enrichir Y-OS sans appartenir à son cœur. L’utilisateur refuse qu’AutoNovel soit laissé comme simple option à installer plus tard et demande son branchement effectif comme application séparée [U01][U03].

La cible éditoriale large — produire des livres et des nouvelles — doit être distinguée du **périmètre d’usage explicitement borné le 10 novembre : voir le chapitre déjà produit, saisir un autre thème, parcourir la chaîne jusqu’à un seul chapitre, puis faire pause pour ne pas consommer les crédits**. Le même message adopte le nom « Writer Studio » à la place de l’alias dicté « photo novel » [U07]. Une demande ultérieure précise un thème d’essai et répète « un seul chapitre » [U10].

La suite multi-phases et les fonctions de rédaction longue sont des propositions historiques partiellement matérialisées dans des interfaces, pas la preuve d’une usine éditoriale autonome complète. Le 7 décembre, des choix numériques utilisateur répondent à des propositions de déploiement puis de continuation : ils constituent des traces d’accord contextuel, mais ne définissent ni une nouvelle limite de chapitres ni un budget et ne suffisent pas à certifier une levée des barrières. La décision canonique retrouvée précise séparément que **la levée de quarantaine est documentaire et que le runtime reste soumis à un GO distinct** [U13][U14][G01][G02].

## 2. Méthode et niveau de certitude

### 2.1 Corpus effectivement exploité

La [couverture d’acquisition](../../evidence/sources/manus/coverage.json) indique une acquisition paginée complète de la conversation HERMES : 3 210 événements, 1 863 messages visibles, mais **seulement 178 messages retenus dans le snapshot public**, autour de 52 correspondances directes. « Conversation acquise intégralement » ne signifie donc pas « transcript intégral présent dans ce dépôt ». Les messages utilisateur de cette sélection ont été lus dans leur texte entier, pas seulement dans les résultats de recherche. Les répétitions de forks sont traitées comme répétitions de preuves, non comme décisions ou essais supplémentaires.

Une autre conversation contient la demande de rattacher Avatar Studio à la famille des studios Y-OS [U16]. Les autres conversations couvertes sans correspondance ne prouvent aucune exigence Writer absente. Les snapshots Git sont identifiés dans le [manifest d’acquisition](../../evidence/sources/git-manifest.json), au SHA YOS `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Les documents généraux sont des extraits : leurs préfixes `L…` désignent les lignes **originales**, non les numéros de lignes locaux.

### 2.2 Convention de preuve

| Niveau | Ce que ce document peut affirmer | Ce qu’il ne peut pas en déduire |
|---|---|---|
| **U — demande explicite** | Yannick a exprimé le besoin cité, dans son contexte et à sa date. | Le besoin est réalisé, testé ou encore autorisé sans condition. |
| **A — proposition ou annonce assistant** | Une fonction, une interprétation ou un résultat a été proposé/annoncé. | L’annonce vaut validation indépendante, ou tous ses détails ont été acceptés. |
| **G — artefact Git récupéré** | Des octets d’interface, de test, de texte ou de décision sont présents localement. | Les endpoints répondent aujourd’hui, un test a été exécuté ici, ou le pipeline upstream est complet. |
| **V — vérification actuelle** | Dans cette mission : lecture et rapprochement statiques des fichiers uniquement. | Aucun lancement, appel fournisseur, test de produit, mutation de tickets, déploiement ou contrôle d’hôte. |

Les critères d’acceptation et questions de reprise de ces deux fichiers sont des **formalisations proposées par cette consolidation**, pas des citations utilisateur ni une recette passée. Les contraintes du mandat documentaire actuel — dépôt public dédié autorisé, documentation seulement — ne sont pas transformées en nouvelles fonctions du produit.

## 3. Identité et positionnement

### 3.1 Un atelier, plusieurs appellations historiques

| Appellation | Sens attesté | Conséquence de périmètre |
|---|---|---|
| **AutoNovel** | Projet tiers proposé par l’assistant, puis explicitement demandé comme app connectée [A01][U03]. | Origine du POC et nom de chemins historiques ; ne pas prétendre avoir acquis tout son upstream. |
| **« photo novel » / PhotoNovel** | Alias utilisateur dans le message de renommage [U07]. | Ce corpus ne décrit pas un produit de roman-photo, de BD ou d’association texte/photos. |
| **Writer Studio** | Nom choisi explicitement par Yannick [U07]. | Nom de l’atelier à employer dans les documents et points d’entrée contemporains. |
| **Writing Bot** | Agent associé à Writer dans l’index canonique [G03, L253]. | Liaison documentaire ; pas preuve d’un bot fonctionnel ni d’une architecture exclusive de rédaction. |

Le registre YOS conserve `NEW:writer-studio`, parent `YW-000100`, ticket historique YWO-111, **sans identifiant YW attribué** [G02][G03]. Le registre acquis indique encore un dépôt à confirmer ; le dépôt public dédié autorisé pour la consolidation est un contexte ultérieur du mandat, pas une mise à jour à inventer dans le snapshot ni un GO runtime.

### 3.2 Une capacité autour du socle, pas un second socle

Yannick exprime d’abord l’intérêt pour des modules de livres et nouvelles « pas partie du core », puis impose AutoNovel comme app « connecté[e] à YOS » qui « enrichi[t] sa fonctionnalité » sans faire partie de YOS [U01][U03]. Le point d’entrée utilisateur reste le portail supérieur, qui doit conserver les bons liens quand changent modules, URL et sécurité [U02][U12].

Les fonctions d’orchestration, de mémoire et de portefeuille doivent être distinguées du produit d’écriture. Les demandes générales sur Lakshmi, Ganesha, Hermes, OpenViking, les LLM et la traçabilité éclairent la manière dont l’atelier s’insère dans Y-OS ; elles n’étendent pas automatiquement Writer à tous les canaux, toutes les tâches et tous les outils de Y-OS [U05][U11]. La correction de gouvernance du 7 décembre conserve l’index Git comme liste canonique et Paperclip comme outil d’exécution, non portefeuille unique [G01, L13–L17].

## 4. Vision utilisateur et problèmes à résoudre

### 4.1 Passer d’un intérêt créatif à une chaîne exploitable

L’intention initiale porte sur la **création de livres et de nouvelles**, et non uniquement sur une démo de génération de titres [U01]. Le retour d’usage du 9 novembre est concret : Yannick pouvait régénérer un ou cinq concepts mais ne pouvait « pas avancer […] pour générer le livre » ; « il me manquait toute une interface » [U05]. La valeur recherchée est donc la continuité entre l’idée, les étapes d’écriture et un résultat qu’il peut réellement consulter.

L’assistant répond par une suite fondation → premier jet → révision → export, avec choix de concept, journal, lancement/arrêt et exports [A02][A03]. La formulation des quatre phases et le détail des artefacts de fondation viennent de l’assistant ; la demande utilisateur porte sur l’accès à la chaîne et au résultat, sans imposer ces noms de phases ni ces scripts.

### 4.2 Garder la maîtrise de la consommation

Le 10 novembre, Yannick ne demande pas d’abandonner l’atelier. Il demande de **s’arrêter à un chapitre**, de pouvoir le voir et de garder une relance sur nouveau thème avec la même borne [U07]. La pause a une finalité explicite : « pour pas manger le crédit ». C’est un besoin de contrôle, pas une simple couleur de badge.

Les annonces « pause active » et « nouveau thème en un clic » répondent à cette intention [A05], mais le lecteur historique dit encore que « la limite d’un chapitre reste à vérifier » [G05, L27]. Les barrières ultérieures exigent un pipeline réellement borné, une revue des coûts et des effets Git avant toute remise en route [G07]. La spécification doit donc traiter la borne comme **exigence non démontrée**, et non comme fonctionnalité acquise.

### 4.3 Lire simplement, sans reconstruire l’infrastructure

Yannick réclame deux fois un lien vers le chapitre produit [U07][U08]. Il souhaite aussi un seul portail hiérarchique et des accès maintenus [U02][U12]. Un chemin existe dans les interfaces historiques (`/writer/`), avec téléchargement Markdown et JSON d’état [G05]. Une autre page, servie en même origine dans le portail, annonce au contraire qu’aucun manuscrit live n’y est chargé et fournit un lien de repli [G06].

La valeur d’usage reste : **un lien utilisable donnant le bon texte**, pas une page décorative dont la présence serait assimilée à une livraison. Le signalement « liens cassés […] page vide ou rien » est un défaut utilisateur explicite [U04]. Les statuts d’indisponibilité doivent rester honnêtes.

## 5. Usages et parcours reconstitués

### UC-01 — Retrouver et lire un chapitre déjà produit

**Acteur :** Yannick. **Départ :** portail supérieur Y-OS ou lien fourni en conversation. **But :** ouvrir le chapitre, l’identifier, le lire et le récupérer sans nouvel appel de rédaction [U02][U07][U08].

Le parcours cible reconstitué est : portail → Writer Studio → texte du chapitre → éventuel téléchargement. L’interface peut exposer le thème, le nombre de chapitres, le nombre de mots et la date si ces données existent [G05, L24–L37]. Ces métadonnées sont des propositions matérialisées, pas des champs explicitement imposés par Yannick. L’absence d’état ou de manuscrit doit être visible ; aucune valeur par défaut ne doit fabriquer une réussite [G08, L201–L215].

**Limite actuelle :** deux surfaces de lecture distinctes existent dans les snapshots ; la disponibilité du manuscrit sur l’hôte et le choix du texte de référence ne sont pas certifiés.

### UC-02 — Partir d’un nouveau thème et obtenir un seul chapitre

**Acteur :** Yannick. **Entrée :** un thème libre. **Sortie attendue :** chaîne de préparation et d’écriture jusqu’à un chapitre, puis pause, sans poursuivre un livre entier [U07].

Le cas fourni est : « du divin une petite fille de sept ans explore les mystères de la vie au travers de la contemplation de la nature » [U10]. Les éléments certains sont le divin, une petite fille, l’âge de sept ans, l’exploration des mystères de la vie et la contemplation de la nature. La syntaxe dictée ne permet pas de trancher si « le divin est la petite fille » est la formulation voulue. La non-dualité, l’interdépendance, les noms Maïa/Lila et les titres des textes sont des élaborations assistant/artefact, pas des contraintes verbatim de ce message [G09][G13].

**Limite actuelle :** aucun pipeline paramétrable sûr n’est démontré par les sources acquises. Le moteur appelé « natif » écrit un texte constant ; ce n’est pas la preuve qu’un thème différent produirait un chapitre différent [G09, L25–L36, L66–L73].

### UC-03 — Piloter les étapes d’un ouvrage

**Acteur :** Yannick, avec coordination Y-OS. **But :** ne pas rester bloqué à l’étape des concepts [U05]. L’assistant propose concepts persistés → sélection → fondation → rédaction → révision → export, par phase ou en continu [A02][A03]. L’UI récupérée montre ces contrôles [G04].

**Statut :** usage large accepté dans son intention historique ; le mode continu et la rédaction de tous les chapitres ne sont pas le périmètre opérationnel sûr de référence. Les choix numériques du 7 décembre doivent être conservés comme contexte d’évolution, sans effacer la borne et les barrières non levées [U13][U14][G02].

### UC-04 — Suivre un travail d’écriture dans l’écosystème Y-OS

**Acteurs :** Yannick ; Lakshmi comme interlocutrice ; autres agents si coordination complexe. **But :** transmettre le besoin, savoir ce qui a été fait, voir le résultat et les preuves [U05][U11]. Les demandes générales incluent rattachement au bon projet, contexte Git/Viking et traçabilité [U11].

**Frontière :** Writer fournit une intention et des artefacts éditoriaux identifiables ; la gouvernance et les preuves d’exécution appartiennent aux contrats Y-OS. Un statut `done` de YWO-111 ne peut pas remplacer le texte, les traces et la validation de la fonction. Le démonstrateur contient précisément une clôture de ticket et une ingestion mémoire après écriture d’un texte constant [G09, L121–L163].

### UC-05 — Se repérer entre les studios

Yannick nomme trois studios : **Writer** pour l’écriture, **Visual** pour images/dessins 2D et **Spatial** pour la 3D, en corrigeant « Pixel Studio » en « Visual Studio » dans le même message [U07]. Il veut une zone de liens dédiée et une distinction visible entre opérationnel, pending, cliquable et informatif [U09]. L’ajout ultérieur d’Avatar Studio est une extension de la famille, pas une fonctionnalité de Writer [U16].

## 6. Périmètre par couches

| Couche | Inclus dans la vision reconstituée | Origine / statut | Frontière à conserver |
|---|---|---|---|
| **Identité** | Nom Writer Studio, continuité avec AutoNovel et l’alias dicté. | Explicite [U07]. | Ni trois projets indépendants, ni nouveau produit photo/BD inféré. |
| **Création littéraire** | Livres, nouvelles, parcours allant au-delà des concepts. | Explicite [U01][U05]. | Genres multiples et tous formats éditoriaux non spécifiés. |
| **Usage borné** | Lire l’existant ; nouveau thème → un chapitre → pause. | Explicite [U07][U10]. | La sécurité de cette borne reste à démontrer. |
| **Pilotage éditorial** | Sélection, fondation, premier jet, révision, exports, état et logs. | Proposition assistant + UI [A03][G04]. | Présence d’un contrôle ≠ fonctionnement backend ; continu non sûr par défaut. |
| **Accès** | Point d’entrée par le portail, liens maintenus, pas de pages vides trompeuses. | Explicite [U02][U04][U09][U12]. | Ne pas engager une refonte intégrale du cockpit dans une reprise Writer. |
| **Écosystème agents** | Coordination via Lakshmi et rattachement au projet, preuves. | Explicite transversal [U05][U11]. | Pas de nouvel orchestrateur, mémoire ou portefeuille canonique dans Writer. |
| **Qualité littéraire** | Relecture, cohérence, coupes et évaluations. | Propositions [A01][A03][G04]. | Ni seuil de 98 %, ni certification automatique approuvés par l’utilisateur. |
| **Gouvernance actuelle** | Inscription documentaire à l’index, maintien des barrières. | Décision canonique récupérée [G01][G02][G03]. | Pas de retrait HTTP, restauration de lanceurs ou redémarrage sans GO distinct. |

## 7. Non-objectifs et exclusions

### 7.1 Exclusions explicites ou directement bornées

1. **Ne pas intégrer l’app dans le cœur de Y-OS.** Elle l’enrichit comme app connectée [U03].
2. **Ne pas continuer automatiquement au-delà d’un chapitre dans le mode demandé le 10 novembre.** La pause sert à préserver les crédits [U07][U10]. Les accords contextuels ultérieurs sont à clarifier, pas à effacer.
3. **Ne pas confondre écriture et création visuelle/spatiale.** Les images 2D et la 3D ont leurs ateliers nommés [U07].
4. **Ne pas masquer les capacités pending comme des accès prêts.** La distinction fonctionnel/pending et action/information est demandée [U09].
5. **Ne pas assimiler la levée documentaire de quarantaine à une remise en production.** Le registre requiert un GO d’exécution distinct [G02].

### 7.2 Fonctions non demandées dans le corpus acquis

Les points suivants ne sont pas établis comme exigences : SaaS multi-utilisateur, comptes auteurs et rôles collaboratifs, abonnement ou facturation client, marketplace, vente de livres, publication Amazon/KDP, diffusion sociale automatique, synchronisation avec un éditeur externe, gestion de droits d’auteur, détection de plagiat, génération d’illustrations ou de couvertures, roman-photo, traitement de manuscrits importés et coédition temps réel.

L’audiobook est mentionné dans la présentation initiale d’AutoNovel [A01], pas demandé comme fonction Writer par Yannick. La voix de Lakshmi/Ganesha appartient au reporting Y-OS dans les échanges tardifs, pas à une demande de narration du livre. PDF et EPUB apparaissent comme cibles assistant/backlog/UI ; seul le besoin de consulter et récupérer le chapitre est explicite côté utilisateur [U07][U08][G04][G11]. **« Non demandé » ne signifie pas « interdit pour toujours » : ces éléments restent hors engagement tant qu’ils ne sont pas décidés.**

Les projets ELYSIUM et PRÉCIPITATION ne deviennent pas des catalogues ou jeux de données Writer par simple proximité thématique. Le snapshot PRÉCIPITATION parle d’un autre projet d’écriture ; il ne définit pas Writer [G12].

## 8. Ce qui existe localement et ce que cela ne prouve pas

| Élément récupéré | Constat statique précis | Risque de surinterprétation |
|---|---|---|
| Suite AutoNovel [G04] | UI quatre phases, sélection/génération de concepts, logs, cycles, exports. | Le mode « tous les chapitres » et « tout en un » contredit le mode borné s’il est utilisé sans adaptation. Aucun backend complet upstream n’est acquis ici. |
| Lecteur historique [G05] | Texte brut, téléchargement MD, état, avertissement de pause. | La limite d’un chapitre est explicitement « à vérifier ». |
| Page cockpit [G06] | Lecture seule, aucun manuscrit live local, repli historique. | Un lien de studio existe sans que le contenu soit servi en même origine. |
| Tests de refus et lecteur [G08] | Contrats de refus 503/409, valeurs inconnues honnêtes, texte inerte. | Tests présents ≠ tests exécutés aujourd’hui ou hôte protégé. |
| Démonstrateur [G09] | Prose et notes QA constantes, manifest, état, effets mémoire et ticket. | Ni génération LLM paramétrable ni audit indépendant ; une mention « certified » n’est pas une preuve. |
| Manuscrit exporté [G10] | `Untitled Novel`, `Temporal Notation`, texte anglais. | Ne pas l’étiqueter comme le chapitre nature/divin demandé, ni comme « Whispers of the Willow ». |
| Chapitre nature [G13] | Texte français `Le temps des choses lentes`, personnage Lila. | La conformité littéraire, le nombre de mots et la filiation à un run ne sont pas certifiés par son seul contenu. |

Les annonces `Whispers of the Willow`, `L’Enfant et la Toile du Monde`, deux chapitres, plans à dix ou vingt-cinq chapitres et scores de qualité sont des traces différentes. Elles ne définissent pas un seul ouvrage prouvé. Le catalogue des livrables doit conserver ces distinctions ; la vision ne choisit pas arbitrairement un manuscrit « final » [A04][A06][A07][G09][G10][G13].

## 9. Décisions encore nécessaires avant une spécification exécutable

| Question | Pourquoi elle reste ouverte | Preuve / origine |
|---|---|---|
| Quel mode est autorisé à la reprise : un chapitre ou rédaction longue ? | Borne explicite de novembre, options numériques de décembre et barrières canoniques coexistent. | [U07][U10][U13][U14][G02]. |
| Quel texte est le résultat de référence à montrer à Yannick ? | Plusieurs textes, titres et filiations annoncées ne correspondent pas. | [G09][G10][G13][A06][A07]. |
| Quelles étapes sont nécessaires pour le mode un chapitre ? | Les quatre phases, leurs validations et artefacts détaillés sont proposés, pas spécifiés un à un par Yannick. | [U05][U07][A03][G04]. |
| Que veut dire « pause » techniquement ? | UI, arrêt d’un run, plafond chapitre, suspension d’hôte et refus HTTP sont des mécanismes distincts. | [G05][G07][G08][G02]. |
| Quel budget et quelle qualité minimale ? | « Ne pas manger le crédit » est explicite ; aucun plafond chiffré ni grille littéraire utilisateur n’est retrouvé. | [U07][G09]. |
| Quelle langue, quel lectorat, quelle longueur ? | Le thème est donné en français ; ni langue générale de tous les livres, ni lectorat enfant/adulte, ni mots par chapitre ne sont fixés. | [U10][G10][G13]. |
| Quel lien canonique de lecture et quels exports ? | Repli historique et portail même origine n’ont pas la même couverture ; formats variables selon UI/annonces. | [G04][G05][G06]. |
| Qui valide quoi, et à quel moment ? | Validation humaine par phase et audit adversarial proposés ; aucune procédure Writer acceptée et démontrée bout en bout. | [A03][G04][G09]. |

**Résultat de cette reconstitution :** la vision et les exigences historiques sont récupérables et peuvent nourrir une reprise. La génération sûre, la provenance du bon manuscrit, la politique de coûts et le contrat de validation restent des lacunes. Aucun de ces trous ne doit être comblé par une annonce de succès ou par l’exécution du démonstrateur.

## 10. Registre des références

### Messages utilisateur, lus intégralement

| Réf. | Date UTC / ID | Apport |
|---|---|---|
| [U01] | 09.11 — `UMcnMus9xDsrMNGy5BJ9YK` | Intérêt livres/nouvelles hors core. |
| [U02] | 09.11 — `kiRR3oqw44sv6euEw4pc2q` | Point d’entrée unique, liens toujours corrects. |
| [U03] | 09.11 — `LF6aqtQJpX3LWjJpXseYXH` | AutoNovel imposé comme app connectée hors core. |
| [U04] | 09.11 — `ZtArA56BCf6YPWV7eMKFHX` | Liens cassés, pages vides. |
| [U05] | 09.11 — `kvBDbRJga5Nimyhab8ogR8` | Interface complète au-delà des concepts, besoin reçu par Lakshmi. |
| [U06] | 09.11 — `n6bazMaDbRQ8ToCYX6DHPP` | « tout », réponse aux quatre propositions voisines ; accord contextuel non détaillé. |
| [U07] | 10.11 — `WaNFZp8Cf6v96FrEmB8MzN` | Renommage, lecture, nouveau thème → un chapitre, pause crédits, trois studios. |
| [U08] | 10.11 — `mz4myCoEmn42JtMcqcUbYC` | Lien chapitre 1 réitéré. |
| [U09] | 10.11 — `n6UnDAMMLDqsSx8ETGyf7e` | Portail structuré, repliable, statuts et actions distingués. |
| [U10] | 10.11 — `87gq6P9u3gUXFDRtmNpAFD` | Essai divin/petite fille de sept ans/nature, un chapitre. |
| [U11] | 10.11 — `JeKDowDAXjfL2bbwpGijvP` ; `R8mBVHvS5EqG7wiyKvaWSa` | Traçabilité et rattachement projet, contexte Git/Viking ; demandes Y-OS transversales. |
| [U12] | 06.12 — `QRsvGdquTJoBpHiWTdYqdc` | Portail unique hiérarchique et mapping des liens. |
| [U13] | 07.12 — `gPEchpkit9uzV9gyapA8Kb` | « 1 2 3 en parallel » après proposition de déployer Writer/multi-chapitres. |
| [U14] | 07.12 — `Pf9Ug5WnWqpYyTu6QJicNA` | « 1 2 » après proposition de poursuivre au chapitre 2 et d’activer le vocal. |
| [U15] | 07.12 — `LBGji6dzxp5f5mBrUQc8Gt` | « 2 3 » après proposition chapitre 3 / voix Ganesha / test vocal : pas sélection de l’option chapitre 3. |
| [U16] | 03.12 — `kWaeFLEzoJQuT7emdJS67p` | Avatar comme autre studio Y-OS. |

### Réponses assistant et artefacts

| Réf. | Source et précision |
|---|---|
| [A01] | `kSmfEtCf8yYESneMjNWSRJ` — présentation AutoNovel, PDF/ePub/audiobook, boucle critique ; annonce non vérifiée ici. |
| [A02] | `cycXL9HM2UB16BkKrdbKRc` — suite multi-phases, contrôles et anti-doublon annoncés. |
| [A03] | `Nvzgz8OyflezGHeaHMzOt7` — fondation, rédaction, révision, export et limites reconnues. |
| [A04] | `mxzz3NZl12vwNMWbttZSMM` — annonce premier chapitre, 25 chapitres et scores. |
| [A05] | `ZsgciP3NJDQlFJJEegU5fc` — interprétation pause et nouveau thème en un clic. |
| [A06] | `Kgrav6fSkDrHieDR93ho1k` — annonce moteur natif et chapitre français. |
| [A07] | `Z9ufO548WkWmrwqBcQu2Fc` — annonce deux chapitres, plan dix chapitres, scores 98 %. |
| [G01] | Ledger : lignes originales L3–L17, levée documentaire et règle PMO. |
| [G02] | Registre décisions : L163–L176 ; delta de chaîne §42 L1481–L1488. |
| [G03] | Index projets : L29–L30, L253. |
| [G04] | Suite AutoNovel complète, L23–L69. |
| [G05] | Lecteur historique, L22–L37. |
| [G06] | Page cockpit Writer, L24–L42. |
| [G07] | Barrières des lanceurs, L3–L5. |
| [G08] | Tests HTTP, L113–L215 ; contrats lus seulement. |
| [G09] | Démonstrateur : constantes L25–L64 ; écriture L66–L119 ; mémoire/ticket L121–L163. |
| [G10] | Export `Untitled Novel / Temporal Notation`, L1–L15. |
| [G11] | Backlog v0.4 : L35, L60–L64, multi-chapitres comme cible proposée. |
| [G12] | PRÉCIPITATION, autre projet d’écriture, L24–L34. |
| [G13] | Chapitre français `Le temps des choses lentes`, L1 et suivantes. |

[U01]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L25-L31
[U02]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L88-L94
[U03]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L133-L139
[U04]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L151-L157
[U05]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L187-L193
[U06]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L273-L279
[U07]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L498-L504
[U08]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L507-L513
[U09]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L516-L522
[U10]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L624-L630
[U11]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md
[U12]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1155-L1161
[U13]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1479-L1485
[U14]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1533-L1539
[U15]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1596-L1602
[U16]: ../../evidence/sources/manus/HafrgZRYXoSZNHpbc6xnyV.json#L15-L22
[A01]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L34-L40
[A02]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L232-L238
[A03]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L264-L270
[A04]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L291-L297
[A05]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L525-L531
[A06]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1524-L1530
[A07]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1587-L1593
[G01]: ../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md
[G02]: ../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml
[G03]: ../../evidence/sources/yos/ppm/views/PROJECT-INDEX.md
[G04]: ../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html
[G05]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html
[G06]: ../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html
[G07]: ../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md
[G08]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py
[G09]: ../../evidence/sources/yos/tools/writer_studio_engine.py
[G10]: ../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md
[G11]: ../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md
[G12]: ../../evidence/sources/yos/05_KNOWLEDGE_DOMAINS/yos/distilled/precipitation_writing.md
[G13]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md
