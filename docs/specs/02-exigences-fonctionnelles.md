# Writer Studio — Exigences fonctionnelles reconstituées

> **État : consolidation documentaire, 7 décembre 2026.** Ce document décrit les demandes historiques et les propositions retrouvées ; il n’est ni une spécification nouvellement acceptée, ni une autorisation de développer, relancer ou déployer. Les messages utilisateur pertinents ont été lus intégralement, avec leur contexte voisin. Voir [vision et périmètre](01-vision-et-perimetre.md) pour les usages, les frontières et les réserves d’acquisition.

## 1. Règles de lecture de la matrice

### 1.1 Les cinq dimensions ne doivent pas être fusionnées

Chaque ligne indique une **exigence ou proposition**, sa **source**, son **statut de décision**, la **preuve effectivement acquise** et la **lacune restante**. « Explicite » qualifie l’origine du besoin, pas son implémentation. « Artefact récupéré » prouve des octets, pas un service actif. Un message assistant « opérationnel et testé » ne vaut pas une recette.

| Code | Nature et portée |
|---|---|
| **EU** | Exigence utilisateur explicite. La formulation consolidée est rattachée à un message identifié. |
| **AC** | Accord utilisateur contextuel, notamment « tout » ou choix numériques : l’accord existe mais dépend de la liste assistant voisine. |
| **PA** | Proposition fonctionnelle ou interprétation de l’assistant. Ne devient pas automatiquement une exigence détaillée acceptée. |
| **GC** | Garde-fou ou décision canonique retrouvé dans Git. Le message source original peut ne pas être présent. |
| **AR** | Artefact local récupéré et lu statiquement. Peut matérialiser une proposition sans en prouver le fonctionnement. |
| **NV** | Fonctionnement ou résultat non vérifié actuellement. Tous les comportements runtime de ce document sont NV. |

Les IDs `WS-U-*`, `WS-P-*` et `WS-G-*` sont **nouveaux identifiants documentaires**, introduits uniquement pour suivre la présente reconstitution. Ils ne sont ni des tickets existants ni des décisions utilisateur. Les références `U…`, `A…` et `G…` renvoient au registre de sources en fin de fichier.

### 1.2 Base d’acceptation et évolutions contradictoires

La base la plus détaillée exprimée par l’utilisateur est : lire l’existant ; un nouveau thème ; chaîne jusqu’à un chapitre ; pause pour les crédits [U07][U10]. L’intention plus large de produire des livres/nouvelles et de disposer de toute l’interface est également explicite [U01][U05].

Les accords du 7 décembre ne sont pas ignorés : `gPEchpkit9uzV9gyapA8Kb` sélectionne les trois options après proposition de déployer le pipeline multi-chapitres ; `Pf9Ug5WnWqpYyTu6QJicNA` sélectionne la continuation au chapitre 2 et le vocal [U13][U14]. En revanche, ces messages ne fixent pas les modalités de coûts, les bornes ni le retrait des barrières. La décision canonique sur la levée de quarantaine précise un GO runtime distinct [G01][G02]. Le présent mandat interdit toute exécution. **Aucun statut de ces matrices ne permet à lui seul de passer à l’action.**

## 2. Matrice des exigences utilisateur explicites

### 2.1 Identité, finalité et intégration

| ID / exigence reconstituée | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-U-01 — Disposer d’une capacité de création de livres et de nouvelles.** | [U01] `UMcnMus9xDsrMNGy5BJ9YK`. | EU ; vision large. | Message complet : intérêt pour un module de livres/nouvelles ; présentation AutoNovel voisine [A01]. | Genres, lectorat, volumes et typologie des ouvrages non définis ; pas preuve d’un livre complet local. |
| **WS-U-02 — Brancher AutoNovel effectivement, sans le reléguer à une simple option.** | [U03] `LF6aqtQJpX3LWjJpXseYXH`. | EU ; décision historique d’intégration, pas GO courant. | « Autonovel c’est pas optionnel […] on le plug maintenant ». UI récupérée [G04]. | Installation et fonctionnement présents non contrôlés ; upstream complet non acquis. |
| **WS-U-03 — Garder l’app connectée à Y-OS, hors de son core.** | [U01][U03]. | EU ; frontière stable de vision. | Message distingue « apps connecté[es] à YOS » et « Ça fait pas partie de […] YOS ». La suite UI se présente comme app connectée [G04, L23]. | Contrat d’isolation backend et responsabilité des effets mémoire/Git/tickets non défini par l’utilisateur. |
| **WS-U-04 — Employer le nom Writer Studio pour l’atelier auparavant désigné « photo novel ».** | [U07] `WaNFZp8Cf6v96FrEmB8MzN`. | EU ; nom adopté. | Renommage explicite ; lecteur et portail affichent Writer Studio [G05][G06]. | Des chemins/UI portent encore AutoNovel ; aucune exigence de migration exhaustive d’URL n’est exprimée. |
| **WS-U-05 — Distinguer Writer des studios Visual (2D) et Spatial (3D).** | [U07] ; contexte famille complété par [U16]. | EU ; délimitation fonctionnelle. | L’utilisateur renomme Pixel en Visual et sépare la 3D. Le portail affiche les ateliers séparément [G14, L495–L503]. | Aucune exigence d’illustration ou d’assets 3D intégrés aux romans ; Avatar est un autre atelier, pas une dépendance Writer. |
| **WS-U-06 — Rendre Writer/AutoNovel accessible depuis le portail supérieur, dont les liens restent corrects.** | [U02][U04][U12]. | EU transversal ; accès Writer explicitement concerné. | Demande point d’entrée unique et plainte AutoNovel non lié ; liens de lecteur historique et de studio récupérés [G05][G06]. | Disponibilité live non testée ; liens historiques ne sont pas une adresse canonique future certifiée. |

### 2.2 Parcours d’écriture et consultation

| ID / exigence reconstituée | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-U-07 — Permettre d’avancer au-delà de la génération d’un ou cinq concepts vers la production du livre.** | [U05] `kvBDbRJga5Nimyhab8ogR8`. | EU ; besoin d’interface complète historique, ensuite borné pour l’usage courant. | Retour d’usage entier : concepts possibles, progression impossible, interface manquante. Suite quatre phases récupérée [G04]. | Ce retour ne spécifie pas les noms des phases, les formats, ni une obligation de génération complète sans arrêt. Backend non démontré. |
| **WS-U-08 — Donner un lien pour voir le chapitre déjà généré.** | [U07][U08]. | EU ; besoin répété. | Deux messages demandent le chapitre 1 ; lecteur historique récupéré [G05]. | Quel fichier est le bon chapitre ? Plusieurs textes et titres coexistent [G09][G10][G13] ; aucun résultat unique certifié. |
| **WS-U-09 — Pouvoir fournir un nouveau thème.** | [U07]. | EU ; capacité d’entrée distincte de la lecture. | « pouvoir […] donner un nouveau thème ». Le hub historique décrit un formulaire mais le snapshot le désactive [G15, L309–L312]. | Schéma d’entrée, longueur, langue, validation du thème, persistance et gestion d’un thème vide non décidés. |
| **WS-U-10 — Enchaîner la préparation et l’écriture jusqu’à un seul chapitre sur ce nouveau thème.** | [U07][U10]. | EU ; borne explicite à démontrer, tension avec AC tardifs [U13][U14]. | « générer toute la chaîne jusqu’à un chapitre » ; demande d’essai « un seul chapitre ». | Aucun contrat sur les sous-phases ni preuve que les anciens lanceurs respectent le plafond ; mode drafting UI vise tous les chapitres [G04, L43]. |
| **WS-U-11 — Faire pause après ce résultat et éviter de consommer inutilement les crédits.** | [U07] ; rappel de la borne [U10]. | EU ; objectif de contrôle des ressources. | « faire la pause […] pour pas manger le crédit » ; barrières HTTP/lanceurs matérialisées [G07][G08]. | Aucun plafond monétaire/token/cycle utilisateur chiffré ; pas de preuve de stop automatique sûr ou de récupération de run. |
| **WS-U-12 — Conserver la possibilité de consulter ce qui existe pendant la pause.** | [U07][U08], demande conjointe de pause et de lecture. | EU ; lecture sans relance, non arrêt de tout accès. | Lecteur texte + téléchargement MD ; page portail lecture seule [G05][G06]. | Le portail même origine ne sert pas encore le manuscrit live ; persistance des fichiers/hôte non vérifiée. |
| **WS-U-13 — Essayer le thème : divin, petite fille de sept ans, mystères de la vie, contemplation de la nature.** | [U10] `87gq6P9u3gUXFDRtmNpAFD`. | EU ; brief d’essai concret, non thème obligatoire de tous les ouvrages. | Message complet ; textes français apparentés récupérés [G09][G13]. | Syntaxe dictée ambiguë sur « du divin » ; pas de titre, nom d’enfant, non-dualité, longueur, lectorat ou grille stylistique explicites. |
| **WS-U-14 — Prouver par un essai que la chaîne fonctionne, plutôt que l’annoncer seulement.** | [U10], contexte renforcé [U11]. | EU ; démonstration demandée. | L’utilisateur demande « fais le test […] toi-même prouve-moi que toute la chaîne fonctionne ». Tests et démos présents à distinguer [G08][G09]. | La portée exacte du test dans le message mixte concerne aussi Y-OS ; aucune preuve acquise complète thème libre → bon texte → borne → pause → lecture. |

### 2.3 Expérience de portail et orchestration transverse

Ces exigences sont pertinentes pour la surface Writer, mais ne constituent pas une demande de reconstruire tout Y-OS dans Writer.

| ID / exigence reconstituée | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-U-15 — Proposer une zone de liens vers les grands studios.** | [U09] `n6UnDAMMLDqsSx8ETGyf7e`. | EU de portail. | Demande Writer/Visual/Spatial ; cartes studios dans [G14]. | Placement final et navigation canonique non arrêtés dans une spécification Writer autonome. |
| **WS-U-16 — Organiser le portail en sections dépliables/repliables.** | [U09]. | EU de portail, non obligation d’accordéons dans l’éditeur lui-même. | Demande « expandable collapsible » ; réponse annonce cinq blocs [A05]. | Vérification visuelle/runtime du portail non réalisée ; pas de nombre de sections imposé par Yannick. |
| **WS-U-17 — Distinguer clairement fonctionnel, pending, cliquable et informatif.** | [U09] ; défaut concret [U04]. | EU ; vérité d’interface. | Grisé/demi-ton demandé pour pending ; cartes et avertissements récupérés [G05][G06][G14]. | Pas de code couleur exact validé ; une carte doit refléter la vraie couverture, pas un simple HTTP 200. |
| **WS-U-18 — Faire recevoir le besoin par Lakshmi et dialoguer avec l’équipe.** | [U05] ; organisation précisée dans `Tym7TFbBAHPtQ4bFgNb3dj`, source index 566 [U17]. | EU transverse. | L’utilisateur nomme Lakshmi comme réceptrice du besoin ; autres messages lui donnent le rôle d’assistante exécutive. | Pas de workflow Writer spécifique accepté : qui choisit le thème, révise la prose, valide ou peut engager un coût reste ouvert. |
| **WS-U-19 — Rattacher le travail au bon projet et utiliser le contexte Git/Viking, avec traçabilité des échanges.** | [U11] `JeKDowDAXjfL2bbwpGijvP` et `R8mBVHvS5EqG7wiyKvaWSa`. | EU transverse Y-OS ; applicabilité Writer à spécifier. | Requêtes complètes sur identification projet, mémoire et représentation du flow. Index Writer retrouvé [G03]. | Aucun run Writer complet rattaché et audité de façon indépendante dans les artefacts acquis. `done` ne vaut pas preuve de livraison. |
| **WS-U-20 — Ne pas dépendre d’un fournisseur bloqué par quota ; pouvoir rerouter l’exécution.** | [U03] ; `XkZVyRiAj4uTUQKWxhk4at`, source index 540 [U18]. | EU transverse ; pas modèle Writer imposé. | OpenRouter demandé pour Hermes lorsque l’API OpenAI est bloquée, « en backup […] nous ». Réponse applique ensuite OpenRouter à AutoNovel [A03]. | Aucun contrat de fallback Writer approuvé, coût plafond, modèle exact ou équivalence de qualité fixé. La transcription « OpenWater » ne doit pas devenir une API inventée. |

## 3. Matrice des accords contextuels et des limites de leur portée

| ID / accord reconstitué | Source et contexte intégral utile | Statut | Preuve acquise | Lacune / arbitrage |
|---|---|---|---|---|
| **WS-U-21 — Traiter tous les chantiers proposés, dont un premier livre AutoNovel.** | [U06] « tout », après [A03] proposant un premier livre, Lakshmi, une surface et Mem0. | AC du 09.11 ; antérieur à la borne du 10.11. | Messages voisins lus ; réponse lance les quatre puis annonce un premier chapitre [A04]. | « Tout » n’approuve pas les modalités détaillées de chaque script ; la demande suivante limite explicitement Writer. |
| **WS-U-22 — Sélectionner les options de déploiement Writer, test vocal et veille.** | [U13] « 1 2 3 en parallel », après [A08] dont l’option 1 propose génération multi-chapitres/cohérence stylistique. | AC du 07.12 ; évolution historique à préserver. | Association explicite de la réponse numérique avec la liste précédente. | Pas de nombre maximal de chapitres ni budget ; pas de mention des barrières 503/409/78 ou de leur restauration. Le mandat actuel n’autorise aucune exécution. |
| **WS-U-23 — Sélectionner la poursuite au chapitre 2 parmi les options suivantes.** | [U14] « 1 2 », après [A06] proposant chapitre 2 et vocal. | AC du 07.12 ; permet de constater une intention de continuation ponctuelle, non une usine illimitée. | Contexte voisin complet lu ; [A07] annonce ensuite deux chapitres. | Aucun manuscrit deux chapitres correspondant n’est prouvé localement ; l’accord ne valide pas les scores ou l’architecture annoncés. |
| **WS-U-24 — Ne pas interpréter la dernière sélection comme un ordre de chapitre 3.** | [U15] « 2 3 », après [A07] : option 1 = chapitre 3 ; 2 = voix Ganesha ; 3 = test vocal. | Limite d’AC, pas nouvelle exigence éditoriale. | La sélection ne contient pas l’option chapitre 3. | Ne pas déduire un refus définitif de chapitre 3 ; simplement absence d’ordre à cette étape. |

**Interprétation prudente :** le corpus ne permet pas de déclarer que la borne d’un chapitre est éternelle, ni qu’elle a été remplacée par un blanc-seing illimité. Une reprise exécutable doit formuler explicitement la borne voulue, les budgets, le périmètre du GO runtime et la procédure de récupération. La documentation peut décrire toutes ces intentions sans les exécuter.

## 4. Matrice des propositions fonctionnelles assistant

Ces fonctions sont importantes pour comprendre le produit envisagé. Elles ne doivent pas être supprimées au motif qu’elles ne sont pas des citations utilisateur ; elles doivent être **classées correctement**.

### 4.1 Préparation éditoriale et écriture

| ID / proposition | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-P-01 — Générer des concepts par lots (+1/+5, voire +3).** | [A02][A03] ; UI POC [G16, L28–L31] et suite [G04, L34–L37]. | PA + AR ; usage initial confirmé par le retour utilisateur [U05]. | Contrôles présents, appels `generate` décrits dans le JS. | Yannick ne demande pas un nombre particulier de concepts ni une obligation de batch ; génération aujourd’hui bloquée. |
| **WS-P-02 — Persister et dédupliquer les concepts.** | [A02]. | PA ; persistance affichée dans UI. | Interface liste/sélection/aperçu ; annonce `seeds.txt` [G04][G16]. | Fichiers seeds et algorithme de déduplication non acquis ; gestion des doublons non démontrée. |
| **WS-P-03 — Choisir un concept actif et consulter son aperçu.** | [A02][A03][G04, L34–L37, L61–L62]. | PA + AR. | Sélecteur et aperçu présents ; test HTTP conserve l’action select [G08, L154–L175]. | Sélection est une mutation locale, même sans génération ; aucune gestion de versions/projets multiples spécifiée. |
| **WS-P-04 — Produire une fondation structurée : monde, personnages, plan, canon et empreinte de voix.** | [A03]. | PA ; quatre documents affichés dans UI [G04, L28]. | Annonce de `world.md`, `characters.md`, `outline.md`, `canon.md`, `voice_fingerprint.py`. | Aucun ensemble de ces fichiers récupéré pour attester une fondation complète ; rôle de chacun et critères de cohérence non approuvés. |
| **WS-P-05 — Rédiger chapitre par chapitre avec reprise et progression.** | [A03]. | PA + UI partielle. | `drafting` et compteurs présents [G04, L29, L64]. | Code de reprise non acquis ; invariants d’un chapitre, non-écrasement et checkpoint non démontrés. |
| **WS-P-06 — Exécuter les phases séparément avec validation humaine entre elles.** | [A03][A04][G04, L40–L46]. | PA + AR. | UI et annonces décrivent fondation, premier jet, révision, export. | Aucun mécanisme prouvé d’approbation humaine ; « lancer » ne démontre pas un gate externe. Nombre et identité des validateurs non fixés. |
| **WS-P-07 — Proposer un mode continu/tout-en-un.** | [A02][A04][G04, L43]. | PA + AR historique ; incompatible avec un défaut non borné dans le mode [U07]. | Option `full` affichée « from-scratch, sans arrêt ». | Aucun mode continu autorisé actuellement ; un bouton historique ne constitue pas un GO. |
| **WS-P-08 — Réviser de manière adversariale, effectuer des coupes mécaniques et consulter un panel de lecteurs.** | [A01][A03][G04, L30]. | PA + AR d’interface. | Annonces `OVER-EXPLAIN`, `REDUNDANT`, panel. | Prompts/grille/panel effectif non démontrés dans cette matrice ; aucun seuil utilisateur d’acceptation littéraire. |
| **WS-P-09 — Contrôler cohérence du plan, style et voix sur plusieurs chapitres.** | [G11, L35, L61] ; [A08]. | PA / backlog ; AC global tardif [U13]. | Libellé pipeline multi-chapitres/cohérence ; assertions du moteur [G09]. | Aucun évaluateur réel de cohérence dans le moteur constant ; pas de test multi-chapitres acquis. |
| **WS-P-10 — Obtenir des scores de fondation, lore et qualité finale.** | [A04][A07][G04, L26, L64]. | PA/annonces chiffrées, non évaluations acceptées. | UI expose un score ; démonstrateur écrit `coherence_score: 0.98` [G09, L92–L97]. | Scores statiques ou annoncés ne prouvent aucune mesure ; corpus de jugement, modèle, date, rationale et contre-revue manquent. |

### 4.2 Contrôle, lecture, exports et suivi

| ID / proposition | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-P-11 — Afficher état, phase active, chapitres et progression.** | [A02][G04, L26–L31, L64–L65]. | PA + AR. | KPI, badges et étapes dans l’UI ; lecteur expose stade, thème, chapitres/mots/date [G05]. | Schémas varient (`stage`, `phase`, compteurs), données possiblement absentes ; leur présence n’atteste pas la livraison. |
| **WS-P-12 — Exposer un journal d’exécution actualisé.** | [A02][A03][G04, L49–L50, L64–L69]. | PA + AR. | Zone logs et rafraîchissement périodique dans le JS. | Pas de logs de run complets acquis ; visibilité des erreurs, coûts et arrêt réel à spécifier. |
| **WS-P-13 — Empêcher les doubles lancements.** | [A02][A03][G16, L48]. | PA/annonce. | Mention « protection doublon active ». | Backend et preuve de concurrence/idempotence Writer non acquis ; ne pas importer des tests broker généraux comme preuve Writer. |
| **WS-P-14 — Permettre l’arrêt d’une phase depuis l’UI.** | [A02][G04, L45, L67]. | PA + AR historique ; refus actuel documenté. | Bouton Arrêter dans la suite ; tests de quarantaine attendent HTTP 409 sans signal [G08, L178–L185]. | Arrêt propre et reprise non démontrés ; ne pas cliquer/retirer le refus pour « tester ». |
| **WS-P-15 — Régler le nombre maximal de cycles de révision.** | [A03][G04, L46]. | PA + AR. | Champ cycles (valeur 6, borne UI 1–20) ; POC différent (1–10) [G16, L48]. | Pas de plafond validé côté serveur, pas plafond coût ; variantes UI contradictoires. Les chiffres ne sont pas des demandes utilisateur. |
| **WS-P-16 — Fournir un lecteur de manuscrit et un export Markdown.** | [A05][G05, L24–L37]. | PA concrétisant le besoin explicite de lecture [U07][U08] ; AR. | Lien MD, affichage en texte brut, gestion d’indisponibilité. | Pas de véritable rendu Markdown dans le lecteur sécurisé ; bon manuscrit et disponibilité non établis. |
| **WS-P-17 — Exporter EPUB, LaTeX et/ou PDF.** | [A01][A03] ; [G04, L31] ; [G16, L42] ; [G11, L35]. | PA ; formats variables selon source. | Contrôles et libellés : suite MD/EPUB/LaTeX ; POC manuscrit/PDF/ePub ; annonce EPUB conditionné à pandoc. | Aucun EPUB/PDF/LaTeX récupéré dans ce corpus ; pas d’engagement utilisateur par format ni preuve de mise en page. |
| **WS-P-18 — Produire un audiobook.** | [A01]. | PA de présentation upstream seulement. | Mention initiale idée → PDF/ePub/audiobook. | Aucun pipeline audio Writer, voix, consentement ni demande utilisateur d’audiobook retrouvés. Voix du reporting Y-OS distincte. |
| **WS-P-19 — Proposer un nouveau thème « en un clic » puis repasser en pause.** | [A05] ; besoin sous-jacent [U07]. | PA sur la modalité UX ; borne EU. | Formulaire historique désactivé dans [G15, L309–L312]. | « Un clic » n’est pas imposé par Yannick ; enchaînement borné et sûreté non démontrés. |
| **WS-P-20 — Exposer un JSON d’état et un manifest du manuscrit.** | [A05][A06][A07][G05][G09]. | PA + AR. | Le moteur écrit titre, thème, langue, chapitre, URLs, QA ; lecteur offre JSON. | Les fichiers d’état/manifest annoncés pour deux chapitres ne sont pas récupérés ici ; version du schéma et provenance non définies. |
| **WS-P-21 — Publier un RETEX en mémoire et clôturer YWO-111 à la livraison.** | [A06][G09, L121–L163]. | PA + code à effets ; pas exigence d’auto-certification. | Le démonstrateur ingère une déclaration de succès puis tente la clôture/commentaire du ticket. | Sans génération réelle et audit indépendant, ces effets propagent un succès non démontré. Leur automatisation nécessite un contrat de preuve distinct. |
| **WS-P-22 — Employer un thème philosophique non-dualiste, une prose sobre/poétique et des symboles déterminés.** | [A06][A07][G09, L25–L34]. | Élaboration assistant/artefact du thème [U10]. | Maïa, toile, forêt, eau, non-dualité sont dans le texte constant ; autres variantes [G13]. | Aucune acceptation explicite de ces ajouts comme canon ; ni style global Writer, ni identité de tous les livres. |

## 5. Matrice des garde-fous et contrats documentés

| ID / exigence de garde-fou | Source | Statut | Preuve acquise | Lacune / limite |
|---|---|---|---|---|
| **WS-G-01 — Ne pas retirer les barrières de génération sans GO runtime distinct.** | [G01, L3–L11][G02, L163–L176] ; [G17, L1481–L1488]. | GC ; levée de quarantaine documentaire seulement. | Registre et ledger explicites ; barrières source/test récupérées. | Message original carte `pt553u` non présent, citation conservée via Git ; état hôte non vérifié. Les AC tardifs ne prouvent pas le retrait contrôlé. |
| **WS-G-02 — Ne pas restaurer les anciens lanceurs non bornés ; exiger borne un chapitre, contrôle des coûts et des effets Git.** | [G07, L3–L5][G17, L1487]. | GC corroborant [U07][U10]. | README des refus code 78 et delta canonique. | Borne backend et effets exacts de l’upstream non prouvés ; plan de récupération absent dans les sources acquises. |
| **WS-G-03 — Pendant le gel, refuser les routes de génération et ne pas signaler les processus suspendus.** | [G08, L128–L152, L178–L185][G07]. | GC + AR de test. | Contrats 503 `writer_generation_disabled`, 409 stop désactivé ; lanceurs code 78. | Les tests sont lus, non exécutés ; les garde-fous ne couvrent pas tous les scripts ou processus externes. |
| **WS-G-04 — Garder le contenu affiché inerte, sans exécuter du HTML issu du manuscrit ou des métadonnées.** | [G05, L30–L37][G18, L5–L16]. | Contrat de sécurité AR ; pas demande littéraire utilisateur. | `textContent`, tests de charge hostile et gestion d’erreur. | Tests présents non rejoués ; sécurité globale du serveur et des téléchargements non auditée. |
| **WS-G-05 — Si l’état manque, afficher inconnu et ne pas inventer mots/chapitres/succès.** | [G08, L201–L215][G05]. | Contrat AR, cohérent avec preuve demandée [U10]. | Test prévoit `ok:false`, `stage:unknown`, compteurs null et exports vides. | Déploiement hôte et couverture de tous les cas d’erreur non vérifiés. |
| **WS-G-06 — Identifier Writer dans l’index Git ; Paperclip ne constitue pas sa seule identité ni preuve canonique.** | [G01, L13–L17][G03, L29–L30]. | GC ; `NEW:writer-studio`, parent `YW-000100`. | Index récupéré et correction PMO. | Pas d’identité YW attribuée ; le dépôt public dédié est autorisé par le mandat d’acquisition, pas encore enregistré dans le snapshot. |
| **WS-G-07 — Ne pas traiter le démonstrateur comme une évaluation ou une génération LLM réelle.** | [G09, L36–L73, L92–L97, L116]. | Constat statique actuel. | Prose `CHAPTER_1_TEXT` constante, scores/mentions QA codés en dur. | Aucun raisonnement de juge ou appel LLM de rédaction dans ce fichier ; des imports mémoire/API ne changent pas ce constat. |

## 6. Décomposition fonctionnelle reconstituée, sans nouvelle architecture imposée

### 6.1 Entrées

L’entrée explicitement demandée est un **nouveau thème** [WS-U-09]. Le thème d’essai [WS-U-13] doit être conservé tel qu’exprimé, en séparant ses éléments sûrs des interprétations. La sélection parmi des concepts générés est un autre mode proposé [WS-P-01 à 03], pas une obligation de reformuler ou remplacer l’intention utilisateur.

Le corpus ne fixe pas : formulaire obligatoire, prompt de longueur minimale, import de fichiers, dictionnaire de genres, nombre de personnages, langue de sortie globale, audience ou niveau de lecture. Un francophone qui dicte le brief n’a pas nécessairement demandé un livre destiné aux enfants : **l’âge de la protagoniste n’est pas le lectorat**. De même, un texte anglais récupéré ne prouve pas que l’anglais est la langue voulue pour le thème nature/divin.

### 6.2 Préparation et rédaction

La préparation proposée comprend univers, personnages, plan, canon et voix [WS-P-04]. Son rôle est de permettre la progression au-delà du concept et de maintenir la cohérence ; aucune obligation utilisateur d’écrire ces cinq artefacts sous les noms de fichiers historiques n’est démontrée.

La rédaction doit, dans le mode explicitement borné, s’arrêter au premier chapitre autorisé. Une restriction uniquement visuelle ne satisfait pas cette intention : l’UI historique propose « tous les chapitres » et « sans arrêt », alors que le lecteur admet que la borne reste à vérifier [G04, L43][G05, L27]. La consolidation ne propose pas de code pour résoudre cet écart ; elle le classe comme lacune bloquante avant réactivation.

### 6.3 Révision et approbation

La boucle critique, les panels et les coupes sont des propositions pertinentes [WS-P-08]. L’utilisateur demande un résultat et une preuve de fonctionnement, sans donner de grille d’évaluation littéraire. Le score de 98 % et le verdict « Zéro cliché » du démonstrateur ne constituent donc ni une exigence ni une validation.

Avant une recette future, il faudra distinguer : (a) présence d’un texte ; (b) fidélité au thème ; (c) cohérence interne ; (d) qualité stylistique appréciée ; (e) accord de Yannick ; (f) publication ou clôture administrative. Une seule étiquette `certified` ne couvre pas ces six dimensions.

### 6.4 Livraison et consultation

Le besoin ferme est de **pouvoir voir le bon chapitre depuis un lien** [WS-U-08]. Le téléchargement MD, l’EPUB, le PDF et le LaTeX sont des modalités proposées de récupération, à ne pas présenter toutes comme réalisées [WS-P-16/17]. Le lecteur historique expose du texte brut de façon sûre ; le portail même origine annonce l’absence du manuscrit live [G05][G06].

La livraison doit aussi préserver l’identité du contenu. Les trois pièces suivantes sont distinctes :

| Pièce locale | Identité observable | Ce qu’elle peut prouver |
|---|---|---|
| [Export AutoNovel][G10] | `Untitled Novel / Chapter One: Temporal Notation`, anglais, cartographe Y. Paak. | Un export manuscrit textuel existe ; pas le thème nature/divin ni un roman français deux chapitres. |
| [Chapitre nature][G13] | `Le temps des choses lentes`, français, Lila. | Un texte français sur la nature est récupéré ; filiation run/QA et satisfaction utilisateur à établir. |
| [Constante du démonstrateur][G09] | `L’Enfant et la Toile du Monde`, Maïa, `L’Œil de la Feuille et le Regard du Ciel`. | Une prose française embarquée existe ; pas une génération dynamique ni les chapitres 1/2 annoncés sous d’autres titres. |

`Whispers of the Willow` est annoncé dans les échanges/documents historiques mais ne doit pas être attribué par convenance à l’un de ces fichiers. Un plan annoncé à dix chapitres ne remplace pas le plan à vingt-cinq chapitres d’un autre état [A04][A07][G19].

### 6.5 État, coûts et mémoire

Le statut doit répondre à une question d’usage : est-ce disponible, en cours, bloqué, en pause, ou inconnu ? Les scores et compteurs sont des informations secondaires qui doivent provenir d’un artefact identifiable [WS-G-05].

Le besoin budgétaire est qualitatif mais explicite. Les nombres de cycles UI (6 par défaut), le choix d’OpenRouter, un prix global Y-OS ou la rapidité annoncée d’une génération ne prouvent pas la maîtrise du coût Writer. Il manque notamment les limites par demande, les dépassements acceptables et les conditions du fallback [WS-U-11/20].

La mémoire peut conserver contexte et RETEX dans l’écosystème Y-OS [WS-U-19] ; ce n’est pas une permission d’écrire une certification fausse. Le code constant montre pourquoi l’évaluation doit être séparée des effets administratifs [WS-P-21][WS-G-07].

## 7. Critères de recette proposés pour une reprise future

> **NOUVEAUX — NON ACCEPTÉS — NON EXÉCUTÉS.** Les critères ci-dessous traduisent les besoins reconstitués en contrôles observables. Ils ne remplacent pas le GO runtime, la clarification des contradictions, ni une future décision utilisateur. Aucun essai n’a été lancé dans cette mission.

| Critère documentaire proposé | Exigences couvertes | Résultat observable attendu | Preuve à obtenir plus tard |
|---|---|---|---|
| **CA-01 — Lecture sans rédaction.** Ouvrir le bon lien Writer en mode lecture ne déclenche aucun travail payant. | WS-U-06/08/11/12. | Texte identifié ou message d’indisponibilité honnête ; aucun lancement implicite. | Reçu d’accès, identification/hash du texte, trace d’absence d’appel fournisseur et de mutation. |
| **CA-02 — Thème d’essai fidèle.** Définir ce qui est obligatoire dans le brief de [U10] avant rédaction. | WS-U-13. | Petite fille de sept ans, mystères de la vie, contemplation de la nature et place du divin reconnaissables, sans faire passer les ajouts assistant pour demandes. | Brief accepté ; texte et revue indépendante reliés au même run. |
| **CA-03 — Borne effective.** Sur une autorisation limitée à un chapitre, la chaîne termine puis reste arrêtée. | WS-U-09/10/11 ; WS-G-02. | Pas de chapitre 2, pas de continuation cachée, pas de relance à l’ouverture de l’UI. | Traces de phases, compteur cohérent avec les fichiers, absence de worker résiduel et limites côté exécuteur. |
| **CA-04 — Résultat réellement paramétrable.** Un autre thème autorisé ne réécrit pas la même constante. | WS-U-09/10 ; WS-G-07. | Nouvelle entrée et résultat attribuables, sans substitution du texte préembarqué. | Entrée horodatée, provenance de rédaction et comparaison des artefacts, sans nécessiter une longue génération. |
| **CA-05 — Pause et refus conservés tant que le GO manque.** | WS-G-01/02/03. | Lecture documentaire possible ; aucune restauration/lancement/signal non autorisé. | Revue des barrières/hôte dans un périmètre d’inspection autorisé distinct ; pas une exécution déduite de ce fichier. |
| **CA-06 — Coûts bornés et visibles.** | WS-U-11/20 ; WS-P-15. | Budget préalablement fixé, arrêt/dégradation explicites, coûts ou inconnues rapportés. | Limites acceptées ; traces fournisseur et total par run, pas un prix global Y-OS extrapolé. |
| **CA-07 — Aucun succès inventé.** | WS-U-14/17 ; WS-G-05/07. | État inconnu si données absentes ; scores issus d’une évaluation identifiée ; ticket non clos sur simple constante. | Cas d’erreur et de données absentes, audit indépendant, lien livrable → évaluation → éventuelle clôture. |
| **CA-08 — Bonne navigation et bonnes capacités.** | WS-U-06/15/17. | Portail → atelier → bon contenu ; actions disponibles distinguées du pending ; repli explicite. | Vérification du parcours réel, non simple capture ni code HTTP isolé. |
| **CA-09 — Texte sûr dans le lecteur.** | WS-G-04. | Manuscrit et thème hostiles restent du texte, sans script interprété. | Résultat de tests isolés et revue de rendu ; la présence des tests acquis n’est pas ce résultat. |
| **CA-10 — Traçabilité au bon projet.** | WS-U-18/19 ; WS-G-06. | Intention, agents éventuellement mobilisés, artefacts et décisions reliés à Writer sans nouvelle identité inventée. | Référence `NEW:writer-studio`, mapping index/tâches, traces de contexte et preuve de livraison ; aucune création de YW sans accord. |

## 8. Lacunes prioritaires, sans backlog de développement implicite

### 8.1 Bloquants pour savoir ce qui est autorisé

**L-01 — Borne et GO à réconcilier.** Le mode un chapitre est précis ; des accords ultérieurs de continuation existent ; la levée de quarantaine retrouvée est documentaire. Il manque une décision de reprise exprimant explicitement le périmètre, la limite et le traitement des barrières [U07][U10][U13][U14][G02].

**L-02 — État des travaux suspendus inconnu.** Le delta historique rapporte trois processus sous SIGSTOP et avertit qu’après redémarrage le travail peut être perdu. Ce n’est pas une observation actuelle. Rien ne doit être relancé ou signalé sur cette base [G17, L1486–L1487].

### 8.2 Bloquants pour certifier la fonction

**L-03 — Chaîne paramétrable non acquise de bout en bout.** L’interface existe ; le démonstrateur constant ne remplace pas la génération. Les fichiers upstream détaillés ne sont pas tous présents. Aucune preuve actuelle d’un autre thème menant à un chapitre différent avec la bonne borne.

**L-04 — Manuscrit de référence et provenance manquants.** Textes anglais/français, titres et nombres de chapitres divergent. Il faut identifier quel résultat doit être montré et relier les octets à l’entrée et au run, sans renommer rétrospectivement un texte.

**L-05 — Coûts et arrêt non spécifiés.** Aucun plafond utilisateur par run, aucun contrat de dépassement/retry/fallback Writer et aucune démonstration d’arrêt propre borné.

**L-06 — Qualité non définie et non auditée.** Ni grille utilisateur, ni seuil minimal, ni approbation indépendante des chiffres annoncés. Les constantes `0.98`, `CONFORME`, `certified` sont impropres à prouver une revue.

### 8.3 À décider pour compléter la fiche fonctionnelle

**L-07 — Politique des projets/concepts et des versions.** Nouveau thème : nouvel ouvrage ou remplacement ? Que devient le manuscrit précédent ? Faut-il plusieurs travaux simultanés ? Le corpus ne tranche pas.

**L-08 — Langue, longueur et lectorat.** Le brief français et la protagoniste de sept ans ne fixent pas tout le produit. Les mots par chapitre et le nombre total de chapitres ne sont pas spécifiés.

**L-09 — Phases, approbations et formats.** Confirmer ce qui est obligatoire, ce qui est optionnel, qui valide et quels exports doivent réellement être livrés. Ne pas promettre EPUB/PDF/audiobook sur la base d’un libellé.

**L-10 — Surface canonique de lecture.** Choisir le lien de référence et le comportement en cas d’absence du Hub ; ne pas confondre page même origine et API/manuscrit disponibles.

**L-11 — Attribution des rôles.** Writing Bot, Saraswati/Sarasvati, Parvati, Lakshmi et les autres noms apparaissent à des niveaux différents. Aucun workflow Writer complet n’est accepté par la seule existence de ces profils.

**L-12 — Couverture de preuve limitée.** Le snapshot est une sélection autour des alias ; les messages source de certaines décisions canoniques et les preuves brutes annoncées ne sont pas tous acquis. Une absence dans ce corpus n’est pas une preuve d’absence absolue.

## 9. Index des sources

### 9.1 Messages utilisateur

Toutes les références de la conversation principale renvoient au snapshot local `ZUU5AMMznXF4YKNXbsc572`, qui conserve ID, rôle, horodatage UTC, texte et `source_index`. Les lignes pointées incluent le texte intégral du message JSON ; les liens d’origine sont également conservés dans la [sélection Markdown](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md).

| Réf. | ID / source_index | Date UTC | Rôle dans les matrices |
|---|---|---|---|
| [U01] | `UMcnMus9xDsrMNGy5BJ9YK` / 536 | 09.11.2026 12:15 | Livres/nouvelles, hors core. |
| [U02] | `kiRR3oqw44sv6euEw4pc2q` / 543 | 09.11.2026 14:38 | Portail et liens maintenus. |
| [U03] | `LF6aqtQJpX3LWjJpXseYXH` / 548 | 09.11.2026 14:59 | App imposée, hors core ; routage Hermes. |
| [U04] | `ZtArA56BCf6YPWV7eMKFHX` / 550 | 09.11.2026 16:17 | Défauts de liens et pages vides. |
| [U05] | `kvBDbRJga5Nimyhab8ogR8` / 554 | 09.11.2026 17:43 | Interface complète, Lakshmi. |
| [U06] | `n6bazMaDbRQ8ToCYX6DHPP` / 563 | 09.11.2026 19:07 | Accord « tout ». |
| [U07] | `WaNFZp8Cf6v96FrEmB8MzN` / 595 | 10.11.2026 08:08 | Renommage et borne d’un chapitre. |
| [U08] | `mz4myCoEmn42JtMcqcUbYC` / 596 | 10.11.2026 08:08 | Lien chapitre réitéré. |
| [U09] | `n6UnDAMMLDqsSx8ETGyf7e` / 597 | 10.11.2026 08:33 | Ergonomie du portail. |
| [U10] | `87gq6P9u3gUXFDRtmNpAFD` / 609 | 10.11.2026 12:10 | Thème d’essai et un chapitre. |
| [U11] | `JeKDowDAXjfL2bbwpGijvP` / 611 ; `R8mBVHvS5EqG7wiyKvaWSa` / 640 | 10.11.2026 | Demandes Y-OS transversales contexte/projet/flow. |
| [U12] | `QRsvGdquTJoBpHiWTdYqdc` / 1793 | 06.12.2026 14:22 | Portail unique et mapping. |
| [U13] | `gPEchpkit9uzV9gyapA8Kb` / 1848 | 07.12.2026 17:15 | Accord options 1/2/3. |
| [U14] | `Pf9Ug5WnWqpYyTu6QJicNA` / 1854 | 07.12.2026 17:49 | Accord options 1/2. |
| [U15] | `LBGji6dzxp5f5mBrUQc8Gt` / 1861 | 07.12.2026 18:05 | Options vocales 2/3, pas chapitre 3. |
| [U16] | `kWaeFLEzoJQuT7emdJS67p`, conversation `HafrgZRYXoSZNHpbc6xnyV` / 1121 | 03.12.2026 | Avatar dans la famille des studios. |
| [U17] | `Tym7TFbBAHPtQ4bFgNb3dj` / 566 | 09.11.2026 | Rôle transversal Lakshmi et équipe. |
| [U18] | `XkZVyRiAj4uTUQKWxhk4at` / 540 | 09.11.2026 | Alternatives aux fournisseurs bloqués. |

### 9.2 Propositions et annonces assistant

| Réf. | ID | Contribution, à ne pas transformer en preuve d’exécution |
|---|---|---|
| [A01] | `kSmfEtCf8yYESneMjNWSRJ` | Présentation upstream AutoNovel, boucle critique et formats. |
| [A02] | `cycXL9HM2UB16BkKrdbKRc` | Suite quatre phases, sélection, anti-doublon, arrêt. |
| [A03] | `Nvzgz8OyflezGHeaHMzOt7` | Détail fondation/rédaction/révision/export, fallback et limites reconnues. |
| [A04] | `mxzz3NZl12vwNMWbttZSMM` | Premier chapitre, scores, plan 25 chapitres annoncés. |
| [A05] | `ZsgciP3NJDQlFJJEegU5fc` | Lecteur, un clic thème, pause, studios. |
| [A06] | `Kgrav6fSkDrHieDR93ho1k` | Moteur natif et chapitre français annoncés ; suite propose chapitre 2. |
| [A07] | `Z9ufO548WkWmrwqBcQu2Fc` | Deux chapitres, manifest dix chapitres, scores et auto-learning annoncés. |
| [A08] | `cAbv1kuq5gyMKy8eINNo3b` | Option 1 déployer pipeline multi-chapitres et cohérence stylistique, avant [U13]. |

### 9.3 Artefacts et décisions récupérés

Les `L…` des extraits généraux sont les lignes originales conservées dans le fichier, et non des numéros locaux. La provenance détaillée et les hashes figurent au [manifest Git](../../evidence/sources/git-manifest.json).

| Réf. | Source / passages utiles |
|---|---|
| [G01] | `docs/decisions/DECISION-LEDGER.md`, L3–L17. |
| [G02] | `ppm/registries/DECISION-REGISTRY.yaml`, L163–L176. |
| [G03] | `ppm/views/PROJECT-INDEX.md`, L29–L30, L253. |
| [G04] | `autonovel-hub-ui.html`, L23–L69 ; copie dashboard identique identifiée au manifest. |
| [G05] | `YOS0/runtime/ui/hub/writer/index.html`, L22–L37. |
| [G06] | `04_INTERFACES/cockpit/studios/writer/index.html`, L24–L42. |
| [G07] | `paused-entrypoints/README.md`, L3–L5. |
| [G08] | `test_writer_http.py`, L113–L215 ; lecture statique seulement. |
| [G09] | `writer_studio_engine.py`, L25–L168 ; démonstrateur constant et effets. |
| [G10] | `YOS0/runtime/apps/autonovel/exports/manuscrit.md`, titre/incipit L1–L15. |
| [G11] | `BACKLOG-V0.4.md`, L35, L60–L64. |
| [G13] | `chapitre-01-la-nature.md`, texte français L1 et suivantes. |
| [G14] | `portal-content.js`, L495–L503, fiches studios. |
| [G15] | `YOS0/runtime/ui/hub/index.html`, lignes originales L309–L312, nouveau thème désactivé. |
| [G16] | `YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html`, L28–L68. |
| [G17] | `2026-11-29-chaine-yos.md`, §42, L1481–L1488. |
| [G18] | `test-writer-reader.cjs`, L5–L16. |
| [G19] | `SESSION-HERMES-YOS-V1-2026-11-10.md`, L7, L20, L23 : annonces Whispers et temps de fondation. |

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
[U17]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L300-L306
[U18]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L61-L67
[A01]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L34-L40
[A02]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L232-L238
[A03]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L264-L270
[A04]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L291-L297
[A05]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L525-L531
[A06]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1524-L1530
[A07]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1587-L1593
[A08]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json#L1470-L1476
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
[G13]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md
[G14]: ../../evidence/sources/yos/04_INTERFACES/cockpit/portal-content.js
[G15]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html
[G16]: ../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html
[G17]: ../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md
[G18]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test-writer-reader.cjs
[G19]: ../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md
