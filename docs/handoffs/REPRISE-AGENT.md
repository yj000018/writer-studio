# REPRISE-AGENT — Writer Studio

> **Handoff documentaire autonome, 7 décembre 2026.** Le prochain agent peut reprendre l’étude du dossier à partir de ce dépôt, sans reconstituer la conversation d’origine. Il ne peut pas en déduire une permission de reprendre le runtime. **Aucune nouvelle prose, génération, dépense, inspection distante, mise en service, mutation mémoire/ticket ou commit n’est autorisé par cette consolidation.**

[Index](../../README.md) · [Identité et mandat](../../PROJECT.md) · [Règles impératives agents](../../AGENTS.md) · [État, lacunes et recettes proposées](../status/ETAT-ET-BACKLOG.md)

## 1. Mission transmise et point d’arrivée

Yannick a demandé un dépôt **public** dédié `yj000018/writer-studio` réunissant une récupération détaillée et structurée des échanges pertinents, spécifications, essais, templates, livrables et sources. Le travail transmis est une **consolidation de preuves locales**, pas une réécriture du produit. Les cinq analyses produisent neuf rapports thématiques, un index de templates et deux gabarits nouveaux ; la présente intégration ajoute les cinq points d’entrée racine/état/handoff.

Le repreneur doit pouvoir dire **ce qui est acquis**, **ce qui a seulement été annoncé**, **ce qui manque**, **ce qui doit être décidé**, **ce qui pourra être testé après autorisation** et **où s’arrêter**. Il ne doit pas affirmer « tout récupéré » ni « moteur opérationnel » à partir du seul dossier.

### État à reformuler avant toute suite

1. **Identité :** `NEW:writer-studio`, parent `YW-000100`, aucun ID YW Writer attribué. YWO-111 est un ticket historique multi-chapitres, pas un canon projet ni une recette.
2. **Frontière :** ce dépôt dédié est public et documentaire ; le canon de gouvernance et du runtime reste `yj000018/YOS`, distinct. Les snapshots ne sont pas une installation active.
3. **Besoin :** app de livres/nouvelles hors cœur Y-OS ; lecture et nouveau thème → un chapitre → pause crédits explicitement demandés. Les accords contextuels ultérieurs de continuation existent mais n’établissent pas un GO ouvert.
4. **Matériel :** deux manuscrits Markdown complets, un texte Maïa embarqué fixe, UI/lecteurs, tests et barrières ; pas de serveur/moteur complet acquis.
5. **Limite :** Whispers, deux chapitres/3 130 mots, manifeste dix chapitres, fondations, prompts complets, QA indépendante et nombreux exports sont absents du lot.
6. **Autorité :** levée documentaire du 7 décembre, refus 503/409/78 maintenus jusqu’à GO distinct ; état actuel des hôtes/processus inconnu ; aucun test produit exécuté ici.

Les preuves de ces six points sont dans [PROJECT](../../PROJECT.md), les sections ci-dessous et le [backlog](../status/ETAT-ET-BACKLOG.md).

## 2. Ordre de lecture complet

La lecture est locale. Ne pas suivre les liens réseau contenus dans les preuves et ne pas rendre les HTML actifs.

| Ordre | Document | Résultat attendu de la lecture |
|---|---|---|
| 1 | [AGENTS.md](../../AGENTS.md), [PROJECT.md](../../PROJECT.md), puis [README](../../README.md) | Comprendre mandat, identité, dépôt public, canon YOS distinct et non-actions |
| 2 | [Reçu d’acquisition](../../evidence/ACQUISITION-2026-12-07.md), [règles des sources](../../evidence/sources/README.md), [couverture](../../evidence/sources/manus/coverage.json) et [manifeste](../../evidence/sources/git-manifest.json) | Savoir ce qui a été acquis/publié, quels fichiers sont complets/extraits et comment citer |
| 3 | [Chronologie et décisions](../decisions/01-chronologie-et-decisions.md), puis [alias/contradictions](../history/01-alias-et-contradictions.md) | Ne pas fusionner pause économique, quarantaine, levée documentaire et progression contextuelle |
| 4 | [Vision et périmètre](../specs/01-vision-et-perimetre.md), puis [exigences](../specs/02-exigences-fonctionnelles.md) | Distinguer demandes fermes, accords, propositions, garde-fous et questions encore ouvertes |
| 5 | [Essais et résultats](../research/01-essais-et-resultats.md), puis [catalogue](../research/02-catalogue-des-livrables.md) | Identifier textes/octets/volumes sans remplacer les livrables absents |
| 6 | [Architecture retrouvée](../architecture/01-architecture-retrouvee.md), puis [interfaces et contrats](../architecture/02-interfaces-et-contrats.md) | Comprendre surfaces, dialectes, refus, effets du démonstrateur, serveur manquant et propositions nouvelles |
| 7 | [Prompts et templates](../specs/03-prompts-et-templates.md), [index templates](../../templates/README.md), [brief nouveau](../../templates/NOUVEAU-brief-de-reprise.md), [fiche de revue nouvelle](../../templates/NOUVEAU-fiche-evaluation-revision.md) | Connaître les pointeurs non acquis et ne pas promouvoir les gabarits en prompts historiques ou adoptés |
| 8 | [État/backlog](../status/ETAT-ET-BACKLOG.md) et présent handoff | Choisir une prochaine étape explicitement autorisée avec preuve attendue et point d’arrêt |

Les références `U…`, `A…`, `G…`, `WS-*`, `GAP-*`, `PTR-*`, `CA-*`, `INT-L*` et `INT-TA*` ont des espaces documentaires propres ; ne pas supposer qu’un même numéro désigne la même preuve entre rapports. Les IDs de message et SHA sont les localisateurs historiques stables. Dans un extrait Git, `L…` désigne la ligne originale écrite dans le snapshot, pas le numéro physique local.

## 3. Carte des sources et contrôles déjà rapportés

### Corpus conversationnel

Sept conversations ont été acquises par pagination : **6 899 événements / 38 pages**, dont **183 messages pertinents et voisins retenus** dans les fichiers publics. HERMES `ZUU5AMMznXF4YKNXbsc572` : 3 210 événements, 1 863 messages visibles, sélection complétée de **179 messages / 53 correspondances**, dont l’ajout manuel de l’ordre de gel `KTJF6sERVikUpDOQHwZn5Q`. La conversation auxiliaire `HafrgZRYXoSZNHpbc6xnyV` retient quatre messages ; les cinq autres sélections à zéro correspondance sont des pistes négatives, pas des corpus Writer à inventer.

Le rapport d’essais dénombre 151 groupes exacts sur les 179 entrées HERMES. Garder les IDs suffixés de forks comme traces, sans multiplier les essais ou validations. Certains passages vision/prompts conservent l’ancien **178/52** ; **le décompte intégré actualisé est 179/53**, d’après [coverage.json](../../evidence/sources/manus/coverage.json). Les analyses n’ont pas été modifiées pour effacer l’évolution. Les raw exports ne sont pas publiés : acquisition paginée complète ne signifie pas transcript complet livré dans Git.

### Snapshot Git

[Manifeste](../../evidence/sources/git-manifest.json) : 38 sources de `yj000018/YOS`, révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`, dont 19 copies complètes, 18 extraits numérotés et un PNG byte-identique. Les fichiers transversaux sont des extraits Writer ; ne pas les parser/importer comme formats complets selon leur extension. Les deux copies de l’UI AutoNovel Hub/dashboard partagent un blob, pas deux moteurs indépendants.

Les analyses rapportent des vérifications locales d’empreintes, de liens et d’IDs ; le catalogue/rapport d’essais rapporte la concordance des 38 empreintes et des comptages statiques. Ce sont des contrôles documentaires, **pas des tests du produit**. Aucun import du démonstrateur, appel de génération, fournisseur, mémoire ou ticket n’a été effectué par les analyses. Les tests HTTP, lecteur et lanceurs ont été lus, pas exécutés. Le test HTTP exige un `server.py` qui n’est pas dans le lot.

### Publicité et confidentialité

Le [reçu d’acquisition](../../evidence/ACQUISITION-2026-12-07.md), §1, rapporte le choix public à 22:37 Europe/Paris et sa vérification par l’acquéreur ; cette intégration ne réinterroge pas GitHub. Le mandat de dépôt dédié est postérieur au snapshot dont le registre comporte `canonical_repository: null` / `REVIEW_REQUIRED` : ne pas antidater son changement. Ne pas ajouter secrets, URL signées, cookies, tokens, `.env` ou raw exports. Un scan de motifs ne garantit pas l’absence universelle de données sensibles ; toute extension publique du corpus exige une revue adaptée.

## 4. Preuves d’autorité à relire avant une décision

Toutes les références de messages ci-dessous sont dans [HERMES lisible](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), avec [JSON structuré](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json).

| Date UTC / précision | Source précise | Portée à conserver |
|---|---|---|
| 9 novembre, 14:59:53 | `LF6aqtQJpX3LWjJpXseYXH` | AutoNovel imposé comme app connectée, hors cœur |
| 10 novembre, 08:08:05 | `WaNFZp8Cf6v96FrEmB8MzN` | Nom Writer Studio ; lire l’existant ; nouveau thème jusqu’à un chapitre ; pause crédits |
| 10 novembre, 12:10:28 | `87gq6P9u3gUXFDRtmNpAFD` | Essai divin / fille de sept ans / mystères de la vie / nature, un seul chapitre ; ambiguïté dictée préservée |
| 11 novembre, heure initiale inconnue | [Delta](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), L1481–L1487 | Quarantaine, processus suspendus et rollback rapportés ; pas observation actuelle |
| 11 novembre, 21:12:31.008 | `KTJF6sERVikUpDOQHwZn5Q` | Finir seulement les tests isolés déjà actifs puis arrêter ; « Ne redémarre ni file broker ni Writer » |
| 6 décembre, 11:25 puis 11:32 | `CgNengHfRMuBCXUxp2WrqG` puis `KFGv5mRwX2qFkQMVhS3wSf` | Accord contextuel, puis Lila annoncé via Hermes direct car AutoNovel est encore consigné 503 ; pas restauration prouvée de l’ancien pipeline |
| 7 décembre, 08:43, minute connue | [Ledger](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), L3–L11 ; [registre](../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml), L163–L176 | Carte `pt553u`, décision de levée **documentaire**, `NEW:writer-studio`, GO runtime distinct |
| 7 décembre, 17:15:51 | `gPEchpkit9uzV9gyapA8Kb` | « 1 2 3 en parallel » suit une proposition incluant le multi-chapitres : accord contextuel réel, pas preuve de déconsignation conforme |
| 7 décembre, 17:49:48 | `Pf9Ug5WnWqpYyTu6QJicNA` | « 1 2 » sélectionne notamment la continuation au chapitre 2 ; pas autorisation illimitée ni recette des résultats |
| 7 décembre, 18:05:52 | `LBGji6dzxp5f5mBrUQc8Gt` | « 2 3 » porte sur les options vocales ; pas l’option 1 chapitre 3 |
| Mandat présent | [Reçu](../../evidence/ACQUISITION-2026-12-07.md) et [PROJECT](../../PROJECT.md) | Dépôt public documentaire autorisé, aucune génération/mise en service par cette consolidation |

**Point à ne pas simplifier :** les demandes de continuation de décembre existent ; l’agent ne doit pas les nier. Aucune preuve acquise ne les relie à un retrait contrôlé des barrières, à une version réellement bornée, à des coûts approuvés ou à une récupération du scope. La présente consolidation n’accorde aucune permission opérationnelle supplémentaire.

## 5. Artefacts immédiatement lisibles et pièges de reprise

| Pièce | Ce que le repreneur peut lire localement | Ce qu’il doit laisser ouvert |
|---|---|---|
| [Temporal Notation](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md) | Anglais, `Untitled Novel`, Ysolde ; 2 978 unités avec enveloppe / 2 972 depuis le titre anglais | Livre canonique, fondations, QA et chaîne de run ; ne pas renommer Whispers |
| [Le temps des choses lentes](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md) | Français, Lila, cinq sections ; 1 793 unités avec titres ; imperfections d’origine conservées | Attribution Hermes/GLM annoncée, audit indépendant absent ; pas preuve AutoNovel restauré |
| [Démonstrateur Maïa](../../evidence/sources/yos/tools/writer_studio_engine.py), lignes 25–119 | Texte fixe et formes manifest/statut, un chapitre ; 550 unités avec paratexte / 495 de prose ; QA fixe | Aucun export autonome acquis ; aucun moteur LLM ni QA indépendante dans ce fichier |
| Même démonstrateur, lignes 121–163 | Effets prévus : ingestion RETEX et tentative de clôture/commentaire YWO-111 | Ne pas exécuter/importer ; faux raccourci de recette et risque d’écrasement des sorties |
| [Lecteur historique](../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html), lignes 24–37 | Deux lectures indépendantes état/manuscrit, affichage via `textContent` | URL générique ≠ identité d’œuvre ; cohérence hash/run non contrôlée |
| [Lecteur portail](../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html), lignes 29–42 | Statut `/api/studios/writer-status`, texte fixe, lien de repli | Aucun chargement manuscrit ; same-origin de la page ≠ façade live complète |
| [UI AutoNovel Hub](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html), lignes 61–63 | `loadList()` appelle une sélection | Le chargement peut muter `seed.txt` ; ne pas la qualifier globalement de lecture seule ni l’ouvrir connectée |
| [Barrières](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md) et [tests HTTP](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py) | Contrats refus de génération 503, stop 409, lanceurs sortie 78 | Protection partielle, hôte non inspecté, tests non lancés ; stop normal/reprise non démontrés |

Le [catalogue](../research/02-catalogue-des-livrables.md), §4, contient les SHA-256 des textes, de la constante Maïa et du PNG ; les consulter plutôt que copier une identité supposée depuis un nom d’export.

### Pièces absentes à ne pas recréer

Whispers / The House of Bells, concept et fondations, chapitre annoncé 2 842 mots ; deux chapitres « La Toile Invisible » / « Le Miroir d’Eau », 3 130 mots et manifeste dix chapitres ; seeds et bibles ; prompts complets et paramètres fournisseur/juges ; rapports QA, avant/après, tuning +15 % et profils SOUL ; backend/moteur complet et archive/rollback ; états/logs de run, coûts et reçus natifs ; EPUB/PDF/TEX ; images/console/audio de décembre complets. Les [M01–M22 du catalogue](../research/02-catalogue-des-livrables.md) et [PTR-01–PTR-15 des prompts](../specs/03-prompts-et-templates.md) donnent leurs pointeurs documentaires sans prétendre les livrer.

## 6. Ordre de reprise exécutable seulement par mandats successifs

Le mot « exécutable » signifie ici un ordre de travail compréhensible, **pas une autorisation de lancer le produit**. Les étapes après A nécessitent leurs autorisations propres. La liste des vingt lacunes INT-L et les dix-huit tests INT-TA sont dans [ETAT-ET-BACKLOG](../status/ETAT-ET-BACKLOG.md).

### A — Reprise documentaire locale, d’abord

1. Lire les points d’entrée puis les rapports selon §2 ; confirmer l’identité canonique et les non-actions.
2. Rapprocher couverture/manifeste et noter 179/53 actualisé, copies complètes/extraits, déduplication et limites d’attachements.
3. Lire les pièces utiles comme texte, sans import/exécution/rendu connecté ; retrouver les IDs ou lignes des décisions majeures.
4. Contrôler, si le mandat le permet, liens locaux, empreintes et comptages ; ne pas transformer ce contrôle en test produit. Lire le code d’un outil `check_*` avant tout usage ; un nom de script n’est pas une garantie de pureté.
5. Produire un état précis : acquis, manquants, décisions attendues et prochaine étape. Respecter les chemins d’écriture assignés. **S’arrêter** si une nouvelle acquisition, API, hôte ou action hors mandat est nécessaire.

**Sortie :** INT-TA01/02 peuvent servir de critères documentaires proposés ; aucune recette produit. Dans l’intégration présente, seuls README, PROJECT, AGENTS, ETAT-ET-BACKLOG et ce handoff sont écrits, sans toucher analyses/sources.

### B — Faire adopter le cadrage, pas lancer

Préparer les arbitrages INT-L01/03/04/05/15/19 : quel mode et combien de chapitres ; quel texte de référence ; nouvel ouvrage ou nouvelle version ; langue, lectorat, volume et sens des enrichissements ; étapes/validateurs ; plafond coût/tokens/temps/retries/fallback ; exports ; effets Git/mémoire/ticket/publication ; responsabilités et rattachement au canon YOS. Utiliser éventuellement les nouveaux gabarits comme **propositions non acceptées**, jamais comme un GO prérempli.

**Sortie :** brief et critères explicitement adoptés, portée de chaque autorisation. **Arrêt :** un brief accepté ou une priorité de backlog n’autorise ni tests, ni hôte, ni fournisseur, ni déploiement.

### C — Acquérir les pièces manquantes de façon ciblée et autorisée

Prioriser backend/pipeline et prompts versionnés, provenance des manuscrits, puis données brutes de QA/run ; utiliser les pointeurs du catalogue. Demander/obtenir un mandat séparé d’accès, de lecture d’archive/hôte/API si nécessaire et de publication. Consigner pour toute nouvelle pièce : source, révision/date, mode de copie, empreinte, expurgation et limite. Si la pièce reste introuvable, conserver le statut **non récupéré**, pas une reconstruction.

**Sortie :** corpus incrémental prouvé et catalogue actualisé par un agent autorisé. **Arrêt :** ne pas rechercher/importer les secrets, exécuter une archive, restaurer un lanceur, appeler un modèle ou publier un raw export pour combler le manque.

### D — Concevoir les contrats puis qualifier hors fournisseur

Après mandat distinct de conception/développement, choisir explicitement une façade lecture/commandes, identité livre/run/artefact/hash, compatibilité des dialectes, politique de coûts, verrou/idempotence, checkpoint/arrêt/reprise et séparation QA/publication/mémoire/ticket. Les propositions de la section 9 des [interfaces](../architecture/02-interfaces-et-contrats.md) restent **nouvelles, non acceptées et non implémentées** tant qu’une décision ne les adopte pas.

Après mandat distinct de tests isolés, acquérir les dépendances exactes, examiner les imports, travailler en environnement jetable sans secret, réseau fournisseur ni systèmes réels, avec faux fournisseurs/processus/mémoire/tickets. Qualifier d’abord les refus historiques, puis pureté lecture, rendu sûr, états manquants/invalides, cohérence hash, borne un chapitre, budget/retries, concurrence/idempotence, fidélité de l’assemblage au thème, erreurs partielles et absence de clôture automatique. Voir INT-TA03–14.

**Sortie :** code versionné et reçus réels de tests isolés, avec limites et erreurs. **Arrêt :** aucun PASS isolé ne retire les 503/409/78 ni ne prouve la qualité d’un appel réel. Ne pas développer dans les snapshots de preuve ni les écraser.

### E — Inspecter la récupération hôte seulement sur GO spécifique

Le scope de quarantaine, les PID et rollback décrits sont historiques et peuvent avoir disparu ou changé. Avant tout geste hôte, obtenir le GO d’inspection exigé par le delta, préciser machine, accès et non-mutations, puis constater identité/propriété/état/sauvegardes et risques de perte mémoire. Produire un plan de récupération ou d’abandon, avec rollback et approbation. Ne pas envoyer de signal ni considérer un PID ancien comme une identité fiable. Voir INT-L02 et INT-TA15.

**Sortie :** reçu d’état hôte daté et plan approuvé. **Arrêt :** inspection ≠ permission de restaurer, retirer les barrières ou relancer.

### F — Éventuel essai réel, borné et séparément autorisé

Seulement après les décisions, corpus, qualification et récupération nécessaires, obtenir un **GO de génération réel explicite**, avec version exacte, thème/livre, budget, modèle/fallback, un nouveau chapitre maximum proposé, date/validité et effets permis/interdits. La première recette proposée reste un chapitre puis pause, pas l’ancien mode tout-en-un. La borne finale doit être décidée explicitement, sans nier les accords contextuels historiques.

Capturer les entrées/payloads expurgés, reçus modèle, temps/tokens/coût, trace de phases/retries, artefacts/hashes, arrêt effectif et absence de travail résiduel ; aucun chapitre 2 par défaut. Faire une revue indépendante des octets selon critères acceptés ; ne pas admettre `CONFORME`, `0.98` ou `certified` constants comme audit. Voir INT-TA16 et CA-02/03/04/06.

**Sortie :** résultat attribuable et coût/arrêt prouvés, verdict de revue séparé et acceptation humaine. **Arrêt :** pas de continuation, publication, ingestion mémoire, profil modifié ou ticket clos sans leur propre autorisation. Le présent handoff n’accorde pas ce GO.

### G — Éventuelle publication, réconciliation et clôture

Après décision distincte de mise en service/publication, qualifier portail → lecteur → bon contenu/export, pureté de lecture, erreurs/repli, accès et sécurité adaptés au caractère public, et formats réellement acceptés ; pas un simple HTTP 200. Après autorisation des effets, produire séparément leurs reçus : publication, mémoire factuelle sans certification fictive, profils si décidés, PPM canonique YOS et ticket YWO-111 selon son véritable périmètre multi-chapitres. Ne pas attribuer d’ID YW sans décision. Voir INT-TA17/18.

**Sortie :** preuves de livraison/acceptation et intégrations réconciliées, handoff actualisé. **Arrêt :** aucun statut `done` ou graphique ne remplace les octets et les critères ; aucune autorisation générale future n’est créée par une réussite ponctuelle.

## 7. Points d’arrêt non négociables

S’arrêter et rapporter le blocage si le mandat/GO est absent ou ambigu ; si le budget ou une borne sont inconnus ; si les sources indispensables sont absentes ; si un test impose réseau/secret/effet réel non autorisé ; si l’identité texte/run/hash diverge ; si le processus/hôte n’est pas attribuable ; si un risque d’écrasement existe ; si une QA est auto-déclarée ; ou si une pièce destinée au public présente des données sensibles non revues. Ne pas contourner la restriction via Hermes direct, un autre modèle, un ancien HTML, un GET de sélection ou un script « natif ».

L’ordre donné par le backlog est une aide à décider, pas une priorité supérieure aux instructions courantes. Une demande future de « reprendre » doit être interprétée selon son objet : dossier, conception, test isolé, inspection, génération ou mise en service ne sont pas synonymes.

## 8. Format de retour attendu du prochain agent

Un handoff fiable contient les rubriques suivantes, même si certaines restent « inconnu » :

| Rubrique | Contenu nécessaire |
|---|---|
| Mandat reçu | Auteur/date/source, périmètre et autorisations précises ; ce qui reste interdit |
| Base lue | Révision/corpus, rapports, IDs de messages/lignes et empreintes utiles |
| Travaux réalisés | Fichiers réellement écrits, uniquement dans le périmètre ; acquisitions et décisions distinctes |
| Contrôles documentaires | Liens/IDs/hashes/comptages réellement contrôlés, méthode et limites |
| Tests produit éventuels | Version/environnement/mocks, commande autorisée, reçu exact PASS/FAIL, erreurs et limites ; sinon « non exécutés » |
| Résultats | Artefacts exacts et hashes ; vérifié vs annoncé vs proposé, sans substitution de texte |
| Effets | Réseau, coût, processus, Git, publication, mémoire, profils et tickets : faits réels ou « aucun » |
| Lacunes et contradictions | IDs INT-L, autres repères, preuve attendue et ce qui manque toujours |
| Prochaine étape | Décision nécessaire, personne/autorité compétente, ordre et point d’arrêt |

Ne pas signer au nom de Sarasvati, Parvati ou d’un autre agent absent ; ne pas revendiquer une revue indépendante non accomplie. La qualité de ce dossier repose sur sa fidélité aux preuves et à leurs limites, pas sur une annonce de clôture totale.
