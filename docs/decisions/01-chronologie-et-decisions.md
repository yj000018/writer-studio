# Writer Studio — Chronologie et décisions

> **Nature du document :** reconstruction documentaire, en français, à partir de conversations sélectionnées et de snapshots Git locaux. Elle ne constitue ni une validation runtime, ni un ordre de reprise, ni une certification des résultats annoncés par les assistants.
>
> **Conclusion de reprise :** Writer Studio est le nom utilisateur retenu pour l’application d’écriture reliée au POC AutoNovel. La pause économique « un chapitre » du 10 novembre, la quarantaine technique du 11 novembre et la levée **documentaire** du 7 décembre sont distinctes. Des messages ultérieurs demandent une progression et annoncent une génération ; ils sont conservés, sans être utilisés comme preuve de retrait des barrières ni comme autorisation d’exécution dans cette acquisition.

## 1. Méthode, portée et horodatage

### 1.1 Niveaux de preuve

| Code | Niveau | Ce qu’il permet d’affirmer | Ce qu’il ne permet pas d’affirmer |
|---|---|---|---|
| U | Message utilisateur horodaté | Une demande, un arbitrage, une limite ou un accord contextuel explicite a été formulé | Que l’action a été réalisée ou qu’une limite technique est effectivement garantie |
| A | Message assistant horodaté | L’assistant a proposé, annoncé, rapporté ou interprété une action | Que l’outil a réellement tourné, que les métriques sont justes, que l’utilisateur a validé toutes les extensions de périmètre |
| G-DOC | Document retrouvé dans un snapshot Git | Cet énoncé figure dans les octets récupérés à une révision identifiée | Que le récit du document est une observation indépendante ou que son état est encore celui de l’hôte |
| G-CODE | Code ou test retrouvé, lu statiquement | Le code contient une barrière, une constante, une écriture ou un appel déterminé | Que le code a été exécuté, que le test a réussi, que la version est déployée |
| V-LOCAL | Observation actuelle des preuves locales | Présence de fichiers, titres et comportements lisibles statiquement | Santé des services, état Paperclip/OpenViking, processus suspendus et déploiements actuels |

Les décisions U et les documents G-DOC ne sont donc pas placés sur le même plan que les phrases A « tout est terminé ». Un document Git reproduisant une annonce A ne devient pas une seconde preuve d’exécution. Voir aussi le [registre des contradictions](../history/01-alias-et-contradictions.md).

### 1.2 Corpus et limites

La couverture déclarée porte sur **sept conversations réelles, 6 899 événements acquis**. HERMES `ZUU5AMMznXF4YKNXbsc572` en représente 3 210, avec 1 863 messages utilisateur/assistant visibles ; la sélection locale actualisée retient 179 messages, dont l’ajout explicite de `KTJF6sERVikUpDOQHwZn5Q`. La pagination complète concerne l’acquisition ; les fichiers publiés sont des **sélections**, pas l’intégralité de ces conversations. La conversation secondaire `HafrgZRYXoSZNHpbc6xnyV` conserve quatre messages pertinents/voisins. Les autres conversations à zéro correspondance ne prouvent pas une absence de tout sujet adjacent et ne doivent pas être remplies par extrapolation. Une ancienne entrée technique de recherche, retirée du corpus, n’est pas une huitième conversation. Source : [couverture d’acquisition][COV].

Les **38 entrées du manifeste Git** proviennent de `yj000018/YOS`, révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Selon l’entrée, il s’agit d’un fichier complet, d’un extrait portant les lignes originales `L…`, ou d’un actif binaire. Le manifeste conserve chemin original, blob, empreintes et mode de copie ; il n’est pas un journal des dates de commits. Source : [manifeste Git][MAN].

### 1.3 Convention temporelle

- Les dates des messages ci-dessous sont celles du champ `timestamp`, converti en UTC et rendu avec `Z`. L’ordre `source_index` peut reculer dans le temps à cause des reprises de branches ; il ne sert pas à remplacer l’horodatage.
- Une heure contenue dans le texte d’un assistant reste une **date revendiquée dans le contenu**, distincte de l’heure de son message.
- `7.12.2026 09:33 Europe/Zurich` correspond à **08:33 UTC**, et `09:43 Europe/Zurich` à **08:43 UTC**. Les secondes n’étant pas précisées, on ne leur attribue pas une précision milliseconde.
- La quarantaine est datée du **11 novembre 2026** par les documents récupérés ; son heure exacte n’est pas acquise. On ne lui invente pas de timestamp à partir du nom d’un scope ou d’un fichier.
- Aucun événement n’est daté uniquement à partir d’un nom de fichier, d’archive ou de branche. Des noms historiques comportant `202611…` sont des identifiants de traces, pas des preuves suffisantes de date d’exécution.

## 2. Chronologie des événements et changements de périmètre

### 2.1 Du module de création à l’application connectée — 9 novembre 2026

| Événement UTC | Niveau | Événement et portée exacte | Référence locale / ID |
|---|---|---|---|
| 2026-11-09T12:15:12.865Z | U | Yannick demande où situer le module de création de livres et nouvelles : add-on ou couche supérieure, pas nécessairement cœur de Y-OS. | [H], `UMcnMus9xDsrMNGy5BJ9YK` |
| 2026-11-09T12:15:44.361Z | A | L’assistant décrit AutoNovel de NousResearch, sa boucle rédiger/évaluer/réviser/relire et des exports ; il le place en couche supérieure V2+. Le roman de 79 000 mots/19 chapitres est une présentation de l’amont, pas un livrable local. | [H], `kSmfEtCf8yYESneMjNWSRJ` |
| 2026-11-09T13:32:47.980Z puis 14:47:41.004Z | A | AutoNovel figure encore dans le cercle optionnel, puis dans les modules « à installer ». Ces états précèdent l’arbitrage utilisateur suivant. | [H], `FYtWVkYwUy0DiTjZcT6m1I`, `U7KkKWymQK2hvBZnLxpskV` |
| 2026-11-09T14:59:53.741Z | U | Décision d’adoption : « Autonovel c’est pas optionnel », « on le plug maintenant ». Yannick précise une application connectée qui enrichit Y-OS, **hors de son cœur**. Il demande également le routage OpenRouter pour l’exécution Hermes. | [H], `LF6aqtQJpX3LWjJpXseYXH` |
| 2026-11-09T15:32:16.028Z | A | Installation annoncée depuis NousResearch, dans `~/yos/apps/autonovel`, Python 3.12/uv, application tierce liée au hub. Ce récit ne prouve pas que tous les fichiers upstream sont acquis ici. | [H], `ZGfgOp8YKejWrMSIimjKNE` |
| 2026-11-09T16:17:04.085Z | U | Retour utilisateur négatif : AutoNovel n’est pas lié depuis Y-OS ; certains liens sont cassés, vides ou inactifs. | [H], `ZtArA56BCf6YPWV7eMKFHX` |
| 2026-11-09T16:30:41.527Z | A | L’assistant annonce 13 liens testés sans erreur et une application « de bout en bout », mais détaille surtout les boutons +1/+5 concepts, le modèle Claude 3.5 Sonnet via OpenRouter et deux concepts générés. | [H], `KuiHPvlc4KsplfxbRWWrmm` |
| 2026-11-09T17:43:43.281Z | U | L’utilisateur constate qu’il ne peut toujours pas avancer des concepts vers le livre : « il me manquait toute une interface ». Il demande de finir via Y-OS, avec Lakshmi comme réception et dialogue avec l’équipe. | [H], `kvBDbRJga5Nimyhab8ogR8` ; copie de fork conservée dans le même fichier |
| 2026-11-09T18:00:17.414Z | A | Suite complète annoncée : sélection, quatre phases, journal live, anti-doublon, arrêt, `/api-autonovel/run?action=start\|stop\|status\|logs\|select\|list`. | [H], `cycXL9HM2UB16BkKrdbKRc` |
| 2026-11-09T18:52:26.388Z | A | Nouveau bilan : Anthropic limité, fallback OpenRouter Claude Sonnet 4.6, fondation annoncée bornée à un cycle ; pas de livre complet réellement lancé selon la section « ce qui reste ouvert ». L’interface et la disponibilité du moteur ne sont pas une preuve de roman achevé. | [H], `Nvzgz8OyflezGHeaHMzOt7` |
| 2026-11-09T19:07:44.860Z puis 19:08:00.480Z | U puis A | « tout » est suivi d’une annonce de lancement de quatre chantiers, dont « un livre complet ». Cette ambition précède la restriction explicite du lendemain. | [H], `n6bazMaDbRQ8ToCYX6DHPP`, `fLWyVP8QZ5PXdfaIpLkYIG` |
| 2026-11-09T19:53:05.273Z | A | L’assistant annonce *The Cartography of Forgetting*, fondation en quatre documents, plan de 25 chapitres, score 9/10 et premier chapitre de 2 972 mots, avec 24 chapitres restant à écrire. Ce n’est donc pas un roman complet livré. | [H], `mxzz3NZl12vwNMWbttZSMM` |

**Lecture décisionnelle.** L’adoption de l’app est explicite ; le classement « optionnel » n’est plus la décision utilisateur après 14:59:53 UTC. En revanche, l’annonce « de bout en bout » est contredite par l’observation utilisateur de 17:43:43 et doit rester rattachée à son heure et à son périmètre. La succession des modèles annoncés est historique : elle ne définit pas un fournisseur actif actuel. Le [baseline d’état][BASE-STATUS], lignes originales L1–L18 et L919–L924, conserve aussi plusieurs checkpoints de cette phase, dont certains décalages d’heures internes ; il ne remplace pas les timestamps des messages.

### 2.2 Pause économique, renommage et nouveau thème — 10 novembre 2026

| Événement UTC | Niveau | Événement et portée exacte | Référence locale / ID |
|---|---|---|---|
| 2026-11-10T05:30:26.397Z | A | Le bilan annonce toujours seulement 1/25 chapitres et propose de poursuivre AutoNovel. | [H], `KL7urWRsKqZMRIFdf6K0TA` |
| **2026-11-10T08:08:05.046Z** | **U** | Décision centrale : arrêter « juste avec un chapitre » pour ne pas consommer les crédits ; donner un lien de lecture ; permettre un nouveau thème et toute la chaîne jusqu’à **un chapitre seulement** ; renommer l’alias dicté « photo novel » en **Writer Studio**. Dans le même message, Yannick fixe Visual Studio pour la 2D et Spatial Studio pour la 3D. | [H], **`WaNFZp8Cf6v96FrEmB8MzN`** |
| 2026-11-10T08:08:20.654Z | U | Demande du rapport Lakshmi et du chapitre 1 déjà généré par « auto Nobel ». C’est une demande de lecture, non de prolongation du roman. | [H], `mz4myCoEmn42JtMcqcUbYC` |
| 2026-11-10T08:33:17.867Z | U | Réorganisation du portail : sections repliables, grands accès aux trois studios, distinction fonctionnel/pending et cliquable/informatif. | [H], `n6UnDAMMLDqsSx8ETGyf7e` |
| 2026-11-10T08:40:24.007Z | A | Le lecteur `/writer/`, le téléchargement Markdown et le nouveau thème « seed → fondation → chapitre 1 → pause » sont annoncés disponibles. Writer est présenté « ex-AutoNovel ». L’assistant propose pourtant aussi de sortir de la pause pour les chapitres 2 à 25 ; cette option n’est pas encore une décision utilisateur. | [H], `ZsgciP3NJDQlFJJEegU5fc` |
| 2026-11-10T10:29:22.848Z | A / G-DOC | Hermes direct est dit officialisé car le wakeup Paperclip est refusé par `native_authority_refused`. Cela situe la prétendue exécution AutoNovel dans un contournement fonctionnel historique, pas dans une preuve de chaîne native Paperclip complète. | [H], `bKInKHYMdB5IFjhRD4dBOW` ; [BASE-STATUS], L949–L965 |
| **2026-11-10T12:10:28.645Z** | **U** | Autorisation ponctuelle d’un cycle « juste pour faire un seul chapitre ». Thème dicté : « du divin une petite fille de sept ans explore les mystères de la vie au travers de la contemplation de la nature ». La formulation est conservée sans imposer une interprétation grammaticale unique. | [H], **`87gq6P9u3gUXFDRtmNpAFD`** |
| 2026-11-10T12:10:50.805Z puis 12:19:59.030Z | A | Lancement d’un cycle AutoNovel d’un chapitre sur ce thème, en parallèle des tests de chaîne et des autres studios, annoncé deux fois. Ce sont des annonces, pas deux essais prouvés distincts. | [H], `w6UFHdhXGMGL2hrgPHlcre`, `exkZIGFwGeKkGLmMZbObX9` |
| 2026-11-10T12:47:53.320Z | A | Le bilan dit Writer fonctionnel avec un chapitre conservé, mais distingue le **nouveau thème** *Whispers of the Willow* : concept de 1 126 caractères, fondation lente (~7 minutes), volontairement en pause. Le chapitre conservé ne prouve pas la fin du nouveau thème. | [H], `hbbKWzmDskWqlTajLuNWbF` |
| 2026-11-10T12:57:32.874Z | U | Réorientation Git explicite : abandon du buffer `new-to-be-merged`, remote canonique `yj000018/YOS`, plus de nouveaux pushes vers le buffer. C’est une instruction historique de destination, pas un ordre applicable à l’acquisition présente. | [H], `27i6t36Er4JBtj9RoyVWC9` |
| 2026-11-10T18:12:50.075Z puis 18:22:05.410Z | A | Migration de 1 266 fichiers annoncée via PR YOS #545 et commit `61c7c228…`, puis clôture des vagues et archivage du buffer. Writer apparaît dans le périmètre migré ; *Whispers* est toujours présenté en pause. Les reçus de migration cités ne sont pas acquis dans cette sélection. | [H], `EgJbldZYB7mF759pYsqifO`, `wevO7iGoWxrgkz3qUvh4BF` |
| 2026-11-10T18:23:06.558Z | A | L’assistant requalifie la fondation comme expirée après timeout de sept minutes et propose « fondation + chapitre 1 seul », coût prévu, durée estimée 10–15 minutes. | [H], `HtA5LAVEGjS4ZFMPSUFdhi` |
| **2026-11-10T18:25:30.357Z** | **U** | Réponse « ok 1 2 3 » aux trois options : terminer le nouveau thème, archiver/clôturer, ouvrir une brique. L’option littéraire spécifiait toujours **un chapitre** ; le message n’autorise pas, par ses seuls chiffres, le reste d’un roman. | [H], **`7Xd3knP393D2oDhZq3Y9eF`** |
| 2026-11-10T18:32:20.629Z | A | L’assistant annonce la fondation déjà construite et un chapitre livré : *Whispers of the Willow*, *The House of Bells*, **2 842 mots**. Il réordonne les options (1 → 3 → 2), annonce PRs #548/#549 et reprise possible des chapitres 2–24. L’accord et l’annonce ne sont pas une preuve des octets de ce chapitre. | [H], `cXvpyAAsCIMNaq8pmrykoU` |
| 2026-11-10T18:45:44.884Z | A | Le statut répète la livraison *Whispers* et la pause des chapitres suivants, puis propose de poursuivre 2–5. Pas de nouvelle décision littéraire explicite dans le voisinage acquis. | [H], `zjZSa5Mattn0HZcONRKJDZ` |

**Deux récits Git du 10 novembre doivent rester côte à côte.** Le [statut V1][STAT-NOV], lignes originales L71–L78, conserve *Whispers* au stade concept/fondation à lancer ; le [ledger HERMES][LEDGER-NOV], lignes 1–24, le présente comme chapitre 1 de ~2 842 mots livré. Le second peut être postérieur au premier, mais les dates de mutation exactes ne sont pas fournies ici. Leurs noms de fichiers ne permettent pas de fixer à eux seuls l’heure de la transition. Le manuscrit effectivement récupéré porte un autre titre : [*Untitled Novel* / *Temporal Notation*][LEGACY], lignes 1–15.

### 2.3 Quarantaine, transfert et conservation — 11 au 26 novembre

| Événement UTC / précision disponible | Niveau | Événement et portée exacte | Référence |
|---|---|---|---|
| **2026-11-11 — heure inconnue** | G-DOC / G-CODE | Les documents du 7 décembre datent de ce jour la quarantaine ; ils attribuent les barrières à PRs fusionnées #578, #579 et #581. L’extrait décrit trois processus pipeline suspendus dans `yos-writer-quarantine-20261111.scope`, un rollback des lanceurs sur l’opérateur et des barrières 503/409/code 78. Le récit primaire complet d’installation de la quarantaine n’est pas acquis. | [DELTA], L1481–L1487 ; [DEC-REG], L168–L176 ; [PAUSED] |
| **2026-11-11T21:12:31.008Z** | **U** | Transfert coordonné vers la session `FcFK8GJLnNsBPAZS5vCvpF`. Laisser finir les **tests isolés déjà lancés**, puis aucun nouveau travail, déploiement ou modification live ; consolider résultats, chemins, SHA, tests rouges, travaux actifs et limites de sécurité, puis s’arrêter. Instruction verbatim : **« Ne redémarre ni file broker ni Writer. »** | [H], **`KTJF6sERVikUpDOQHwZn5Q`**, `source_index=811` |
| 2026-11-26T17:44:11.341Z | U | Demande générale de reprise (« repre ds ») dans un message de branche suffixé. Ce n’est pas une mention explicite de reprise Writer. | [H], `nTkaNygQwjU4aM46hph7zFbllD8XFDO58aXOR8UPrd3b-8` |
| 2026-11-26T18:26:19.590Z | A | Rapport de restauration de la stack, mais Writer explicitement **préservé sous quarantaine**, PID 3569800 en état `T`, zéro mutation, bouton désactivé. Les « 8/8 suites v7 OK » restent une affirmation de test, non un test exécuté dans cette acquisition. | [H], `Rzp16GrKIQUmPnt7p6g1W5` |
| 2026-11-26T19:39:58.328Z | A | Nouveau tableau de statut : Writer « quarantaine », PID suspendu et non touché. Le fork suffixé du message n’est pas un second contrôle indépendant. | [H], `bh7YkRW1QOn5xkFnh1ogl6` et copie suffixée |
| Date d’événement non déterminable depuis l’extrait seul | G-DOC | Une note de migration indique AutoNovel HEAD `2898751`, sept fichiers modifiés, `run_pipeline.py` toujours en refus code 78, « archive seulement », aucun service/port/Serve relancé. Ne pas attribuer une date d’exécution au seul nom `autonovel.tar.gz` ni au nom du delta. | [DELTA], L755–L758 et L772 |

**Conséquence de l’ordre d’arrêt.** Le message du 11 novembre n’est pas une simple pause de consommation : il ferme les nouveaux travaux et exige un handoff précis, tout en préservant les tests isolés déjà actifs. La sélection de la conversation cible contient zéro correspondance directe Writer ([COV]) ; on ne peut donc y inventer ni une acceptation de transfert, ni un redémarrage autorisé. Les annonces générales de restauration du 26 novembre doivent être lues avec leur exception explicite Writer.

### 2.4 Nouvelle prose hors ancien pipeline — 6 décembre

| Événement UTC | Niveau | Événement et limite | Référence |
|---|---|---|---|
| 2026-12-06T09:38:35.439Z | A | Après un bilan général de chaîne native, l’assistant propose en option 3 un chapitre sur « petite fille de 7 ans contemplant la nature ». | [H], `s2A7KgfNwaq21ekfR19gAK` |
| 2026-12-06T11:25:07.943Z | U | « oui ds ordre1234 » plus ingress universel : accord contextuel aux options précédentes, incluant cette proposition de chapitre. Il faut conserver cet accord historique, et non prétendre qu’aucune demande de nouvelle prose n’a existé depuis novembre. | [H], `CgNengHfRMuBCXUxp2WrqG` |
| **2026-12-06T11:32:53.491Z** | A | *Chapitre premier — Le temps des choses lentes*, Lila, **1 793 mots**, annoncé produit directement via Hermes/GLM-5.2 **parce que l’ancien pipeline AutoNovel est consigné en HTTP 503 `writer_generation_disabled`**. C’est un nouveau chemin revendiqué ; ce n’est pas le retrait du verrou AutoNovel. | [H], **`KFGv5mRwX2qFkQMVhS3wSf`** |
| 2026-12-06T13:55:35.629Z | A | Liens du nouveau chapitre et du manuscrit ancien, distingués dans le message. | [H], `6JelmLy3Uddktfnr4fQmBz` |
| 2026-12-06T21:19:57.291Z | A | La preuve générale de chaîne cite encore le chapitre ~1 793 mots ; ce rappel ne prouve pas un autre chapitre. | [H], `H2Q4yLfxXtZi0GYvqUrJfb` |

L’artefact français [chapitre-01-la-nature.md][LILA] est effectivement récupéré et porte ce titre. Sa présence permet une lecture locale ; elle ne prouve pas à elle seule la provenance GLM-5.2, l’heure de génération ou l’état de la chaîne. Le [registre d’URL][URL-REG], lignes originales L37–L42, distingue le lecteur en lecture seule, le chapitre Lila et le manuscrit ancien d’environ 17 kB.

### 2.5 Levée documentaire, demandes de progression et récits concurrents — 7 décembre

| Événement UTC | Niveau | Événement et portée | Référence |
|---|---|---|---|
| 2026-12-07T01:20:59.874Z | A | Backlog P4 annoncé avec Writer multi-chapitres, ticket **YWO-111**. C’est un objectif produit, pas une nouvelle identité canonique. | [H], `bH7kH5SDCfGcd1yRCBevUm` |
| **2026-12-07 08:33 UTC**, minute connue | U rapporté par G-DOC | Reconfirmation de la règle PMO : index Git comme seule liste de projets ; Paperclip outil d’exécution. Source enregistrée : carte `t552s3646`, 09:33 Zurich. La citation est récupérée dans le registre, pas dans un message Manus primaire local. | [DEC-LEDGER], L13–L17 ; [DELTA], L1473–L1479 |
| **2026-12-07 08:43 UTC**, minute connue | U rapporté par G-DOC | « **Lève la quarantaine** », carte `pt553u`. Décision `DEC-2026-12-07-writer-studio-quarantaine-levee` : inscription de `NEW:writer-studio`, parent `YW-000100`, sans ID YW attribué. **La PR est expressément documentaire ; un GO runtime distinct reste requis.** | [DEC-REG], L163–L176 ; [DEC-LEDGER], L3–L11 ; [DELTA], L1481–L1487 |
| 2026-12-07T16:39:36.090Z | A | Rapport de méga-prompt : succès complet annoncé, puis Writer multi-chapitres proposé en option 1 et YWO-111 dit encore au backlog. Son bloc de signature revendique 17:50 CET, soit 16:50 UTC : cette heure interne est postérieure à l’horodatage du message et ne le remplace pas. | [H], `cAbv1kuq5gyMKy8eINNo3b` |
| **2026-12-07T17:15:51.455Z** | **U** | Réponse « **1 2 3 en parallel** » aux options comprenant l’activation du pipeline multi-chapitres. C’est un accord contextuel historique en faveur d’une progression ; ne pas l’effacer. Mais il ne fournit ni plan de récupération des processus, ni trace de retrait des barrières, ni preuve de déploiement réalisé. | [H], **`gPEchpkit9uzV9gyapA8Kb`**, plus copie de fork |
| 2026-12-07T17:45:40.386Z | A | *L’Enfant et la Toile du Monde*, premier chapitre français, moteur `writer_studio_engine.py`, état `phase: chapter_1_complete`, ingestion mémoire et YWO-111 clos annoncés. Ce bilan n’établit pas un pipeline multi-chapitres opérationnel. | [H], `Kgrav6fSkDrHieDR93ho1k` |
| **2026-12-07T17:49:48.496Z** | **U** | « **1 2** » répond aux options comprenant la poursuite au chapitre 2 et une option vocale. Accord numérique contextuel à conserver, sans l’étendre à une relance illimitée. | [H], **`Pf9Ug5WnWqpYyTu6QJicNA`** |
| 2026-12-07T17:50:48.583Z | U | Demande de visualiser le dernier run, ses échanges, appels mémoire, leçons apprises et tuning. Une demande de représentation ne certifie pas les chiffres que la représentation produira. | [H], `cVW5udoH3dgNEUppVtqqob` |
| 2026-12-07T18:01:40.119Z | A | Nouvelle narration : dix chapitres modélisés, chapitres 1 et 2 « La Toile Invisible » / « Le Miroir d’Eau », 3 130 mots, QA 98/100, auto-tuning, stockage Git/mémoire. Ces sorties ne sont pas acquises comme fichiers de prose correspondants. | [H], `Z9ufO548WkWmrwqBcQu2Fc` |
| 2026-12-07T18:05:52.496Z | U | « 2 3 » répond aux propositions vocales de l’assistant précédent ; **pas** à l’option 1 « poursuivre chapitre 3 ». Ne pas lire les chiffres hors du menu auquel ils répondent. | [H], `LBGji6dzxp5f5mBrUQc8Gt` |
| 2026-12-07T18:22:45.268Z | A | Le rapport des options 2/3 répète un manuscrit Ch1 & Ch2 et un commit `9f07c2c28` sur main. C’est une annonce historique, non une validation locale du manuscrit ou du push. | [H], `Zgo4kRZyKRNM7Vl28AEn47` |
| Mandat d’acquisition présent, 7 décembre ; heure de décision source non acquise | U / contexte de mission | Autorisation d’un dépôt public dédié `yj000018/writer-studio` et d’une consolidation locale détaillée. **Pas de moteur, chapitre, déploiement, appel externe, mutation de statut ni commit par cette mission.** Le message primaire d’autorisation du dépôt n’est pas inclus dans la sélection HERMES ; cette autorisation relève du mandat transmis. | Contrat de consolidation fourni à cette acquisition ; ne pas le confondre avec une décision historique d’activation |

**La contradiction n’est pas supprimée.** La décision enregistrée à 08:43 UTC limite sa propre portée au documentaire. Les votes contextuels de 17:15 et 17:49 expriment ensuite des demandes de progression dans une narration assistant. Ils ne sont pas inexistants ; ils ne prouvent pas non plus qu’une déconsignation conforme a eu lieu. Aucune trace acquise ne réconcilie formellement ces demandes avec les conditions de récupération, de coût et de Git du registre. Pour la reprise **actuelle**, le mandat est exclusivement documentaire et ne permet aucun GO runtime implicite.

## 3. Registre consolidé des décisions

Les identifiants `WS-D…` ci-dessous sont **des repères de cette reconstruction**, pas des IDs créés dans le registre historique.

| Repère | Décision / règle | Auteur ou provenance | Statut documentaire conservé |
|---|---|---|---|
| WS-D01 | Adopter AutoNovel maintenant ; application branchée à Y-OS, hors cœur | U, `LF6aqtQJpX3LWjJpXseYXH`, 9 novembre | Acceptation explicite ; installation seulement annoncée puis artefacts partiellement retrouvés |
| WS-D02 | Dépasser l’interface de concepts et offrir l’ensemble du parcours de livre | U, `kvBDbRJga5Nimyhab8ogR8`, 9 novembre | Besoin explicite, annonces A de suite quatre phases ; ne pas en déduire roman achevé |
| WS-D03 | Limite économique : lire le chapitre existant ; nouveau thème jusqu’à un chapitre, puis pause | U, `WaNFZp8Cf6v96FrEmB8MzN`, 10 novembre | Contrat utilisateur explicite ; garantie technique d’un chapitre ultérieurement mise en doute |
| WS-D04 | Nom utilisateur Writer Studio ; Visual Studio 2D ; Spatial Studio 3D | Même U | Renommage explicite. Aucun élément ne fonde trois projets littéraires indépendants PhotoNovel/AutoNovel/Writer |
| WS-D05 | Essai du thème divin/enfant sept ans/nature, un chapitre | U, `87gq6P9u3gUXFDRtmNpAFD` puis `7Xd3knP393D2oDhZq3Y9eF` | Accord ponctuel ; récit *Whispers* non assimilable sans preuve aux manuscrits effectivement récupérés |
| WS-D06 | Destination Git historique : YOS plutôt que buffer temporaire | U, `27i6t36Er4JBtj9RoyVWC9` | Demande explicite ; migrations et SHAs rapportés, non revérifiés à distance ici |
| WS-D07 | Quarantaine technique et protection des processus/rollback | G-DOC, [DELTA] L1485–L1487 ; G-CODE [PAUSED] | État historique au 11 novembre ; heure initiale et état hôte actuel inconnus |
| WS-D08 | Transfert de session ; finir seulement les tests isolés actifs, consolider puis arrêter ; ni broker ni Writer redémarrés | U, `KTJF6sERVikUpDOQHwZn5Q` | Instruction explicite du 11 novembre, à conserver malgré les reprises générales ultérieures |
| WS-D09 | Nouvelle prose du thème via Hermes, plutôt que l’ancien pipeline consigné | U contextuel `CgNengHfRMuBCXUxp2WrqG`, A `KFGv5mRwX2qFkQMVhS3wSf` | Demande et voie annoncée distinctes d’une levée de quarantaine ; texte Lila acquis |
| WS-D10 | Git est l’index canonique ; Paperclip exécute mais ne remplace pas le PMO | U cité dans [DEC-LEDGER] L13–L17, carte `t552s3646` | Règle reconfirmée le 7 décembre ; YWO-111 n’est ni identité projet ni preuve de validation globale |
| WS-D11 | Levée de quarantaine **documentaire** ; `NEW:writer-studio`, parent `YW-000100`, ID YW non attribué | `DEC-2026-12-07-writer-studio-quarantaine-levee`, carte `pt553u` | Active au registre ; barrières runtime maintenues jusqu’à GO distinct |
| WS-D12 | Demandes contextuelles de progression multi-chapitres puis chapitre 2 | U, `gPEchpkit9uzV9gyapA8Kb`, `Pf9Ug5WnWqpYyTu6QJicNA` | Intentions historiques réelles ; conformité de la levée runtime et réalisation non démontrées |
| WS-D13 | Acquisition publique et consolidation actuelle, sans exécution | Mandat de cette mission | Périmètre actuel strict ; ni les scripts historiques ni leurs procédures ne sont des instructions à suivre |

## 4. Ce que montrent réellement les barrières et le démonstrateur

### 4.1 Génération bloquée, lecture distincte

Le [test HTTP historique][HTTP-TEST] décrit un refus fermé pour `/api/writer-new-theme`, `/api-autonovel/generate` et les variantes de `/api-autonovel/run?action=start` : **503**, JSON `writer_generation_disabled` (lignes 113–152). L’arrêt par cette route est également refusé : **409**, `writer_stop_disabled_during_quarantine` (178–185), pour ne pas signaler arbitrairement les processus suspendus. Les accès de lecture et certaines opérations locales comme `select` sont conservés (154–175 et 187–215). Ce n’est donc pas une promesse universelle de « zéro écriture » de toutes les routes.

Les [lanceurs consignés][PAUSED] et [run_pipeline.py][RUN-PAUSED] sont des refus temporaires, non un moteur de remplacement : sortie **78**, sans fournisseur. Leur README rappelle qu’ils ne protègent pas les processus déjà chargés en mémoire ni tous les déclencheurs. Les tests n’ont pas été exécutés dans cette acquisition ; leur serveur cible n’est pas fourni comme implémentation complète active dans ce corpus.

Le [lecteur Hub][READER-HUB], lignes 22–37, affiche « pause active » et « la limite d’un chapitre reste à vérifier », puis utilise `textContent` pour montrer le manuscrit brut. Le [portail supérieur][READER-TOP], lignes 23–42, indique une lecture seule sans manuscrit servi en même origine, avec repli vers le lecteur historique. Un lien ou un écran en 200 n’est pas une preuve de génération.

### 4.2 Le moteur retrouvé ne prouve pas les annonces de pipeline

La lecture statique de [writer_studio_engine.py][ENGINE] établit :

1. **Prose prédéfinie** : `CHAPTER_1_TEXT` et les titres sont des constantes (31–64), puis sont écrits dans `manuscrit.md` (66–73). Pas d’appel de génération LLM dans cette fonction.
2. **Un chapitre déclaré** : manifeste et état fixent `chapter_count: 1` ; titre du chapitre « L’Œil de la Feuille et le Regard du Ciel », héroïne Maïa (34–60, 75–119). Le code n’implémente pas la narration deux chapitres/plan dix chapitres annoncée plus tard.
3. **QA déclarative codée en dur** : score 0,98, verdict `CONFORME`, statut `certified`, mentions Parvati (92–117) ; ce ne sont pas les résultats d’un audit réel démontré.
4. **Effets externes si exécuté** : ingestion OpenViking (121–128), requête Paperclip, passage YWO-111 à `done`, commentaire de certification (130–163). Une clôture issue par ce script ne prouverait pas la qualité d’un pipeline multi-chapitres.
5. **Conclusion circonscrite** : ce script est un démonstrateur à effets de bord. L’absence d’appel de génération dans ce fichier ne réfute pas tout appel Hermes jamais effectué ailleurs ; elle réfute l’utilisation de **ce fichier seul** comme preuve de génération dynamique, QA indépendante ou prise en charge multi-chapitres.

## 5. État de décision à transmettre sans fusion des récits

| Dimension | État que la récupération autorise |
|---|---|
| Nom | Writer Studio ; AutoNovel est l’ascendance/app technique historique ; « photo novel » est l’alias utilisateur renommé |
| Identité canonique YOS | `NEW:writer-studio`, parent `YW-000100` ; pas d’ID YW attribué ; YWO-111 est un ticket d’exécution |
| Dépôt dédié | Acquisition publique autorisée par le mandat présent ; le snapshot YOS antérieur porte encore `canonical_repository: null` / `REVIEW_REQUIRED` et ne doit pas être modifié rétroactivement ([PROJECT-REG], L4065–L4074) |
| Quarantaine documentaire | Levée au registre le 7 décembre 08:43 UTC, minute connue |
| Runtime | Aucun retrait conforme des barrières ni état hôte actuel prouvé ici ; aucun redémarrage ou déploiement autorisé dans cette mission |
| Prose récupérée | Ancien texte anglais *Temporal Notation*, texte français Lila, prose Maïa embarquée dans le démonstrateur ; ne pas substituer ces textes à *Whispers* ou aux deux chapitres annoncés |
| Votes historiques de progression | Conservés et interprétés avec leur menu ; non effacés, non transformés en autorisation ouverte actuelle |
| Qualité / done | Notes, signatures et statuts annoncés restent des claims tant qu’ils ne sont pas étayés par des reçus et artefacts correspondant aux mêmes versions |

## 6. Lacunes à conserver explicitement

- Le message primaire de décision de quarantaine du 11 novembre et son heure exacte ne sont pas dans la sélection locale ; on dispose de traces documentaires et de barrières, puis d’un ordre utilisateur explicite d’arrêt à 21:12:31.008 UTC.
- Le manuscrit *Whispers of the Willow / The House of Bells* de 2 842 mots n’est pas récupéré sous un artefact vérifié correspondant ; sa présence dans les messages et ledgers ne remplace pas ses octets.
- Les sorties correspondant aux titres « La Toile Invisible », « Le Miroir d’Eau », au plan dix chapitres et aux 3 130 mots annoncés ne sont pas acquises comme ensemble cohérent de fichiers.
- Les dates de mutation de plusieurs checkpoints, les commits de migration annoncés et la clôture native de YWO-111 ne sont pas indépendamment vérifiés ; seul le snapshot fixé par le manifeste est acquis.
- Ni la survie des processus suspendus, ni leur état mémoire, ni le contenu actuel du rollback ne sont observés. Les restrictions du registre imposent un GO distinct avant les gestes hôte concernés ; cette acquisition n’effectue pas même cette inspection distante.
- La citation « Lève la quarantaine » et l’autorisation du dépôt public n’ont pas le même canal de preuve : la première est enregistrée dans les documents Git avec carte et heure ; la seconde est dans le mandat d’acquisition transmis, sans message source local correspondant.

## Sources locales

Les références `L…` des **extraits** renvoient aux lignes de la source complète conservées dans le texte, pas au numéro de ligne physique de l’extrait. Pour les fichiers complets, elles sont les lignes du fichier local.

[H]: ../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md
[COV]: ../../evidence/sources/manus/coverage.json
[MAN]: ../../evidence/sources/git-manifest.json
[BASE-STATUS]: ../../evidence/sources/yos/docs/status/CURRENT-OPERATING-BASELINE.md
[STAT-NOV]: ../../evidence/sources/yos/docs/YOS-V1-STATUS-20261110.md
[LEDGER-NOV]: ../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md
[DELTA]: ../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md
[DEC-REG]: ../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml
[DEC-LEDGER]: ../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md
[PROJECT-REG]: ../../evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml
[LEGACY]: ../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md
[LILA]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md
[URL-REG]: ../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/URL-REGISTRY.md
[PAUSED]: ../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md
[RUN-PAUSED]: ../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/run_pipeline.py
[HTTP-TEST]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py
[READER-HUB]: ../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html
[READER-TOP]: ../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html
[ENGINE]: ../../evidence/sources/yos/tools/writer_studio_engine.py
