# Essais, résultats annoncés et niveau de preuve

> Consolidation documentaire du 7 décembre 2026. Périmètre : Writer Studio, ses alias historiques et les essais d’écriture qui lui sont explicitement rattachés. Aucun moteur, test projet, serveur ou fournisseur n’a été exécuté pour cette consolidation. Aucun appel MCP/API externe, déploiement, changement de ticket ni commit n’a été effectué.

## 1. Conclusion opérationnelle

Le corpus permet de **lire deux fichiers de manuscrit Markdown distincts**, et un **troisième texte littéraire incorporé comme constante dans un démonstrateur Python**. Il ne permet pas d’attester un moteur autonome multi-chapitres fonctionnel ni une chaîne de QA littéraire indépendante. Les annonces historiques de réussite doivent rester visibles, mais ne doivent pas devenir des états opérationnels actuels.

| Ensemble | Ce qui existe effectivement dans le snapshot | Ce qui reste une annonce ou une attribution historique |
|---|---|---|
| **Temporal Notation** | Un fichier `manuscrit.md`, enveloppe `Untitled Novel` / `Chapitre 01`, récit anglais autour d’Ysolde, Ossuary et de relevés cartographiques | Rattachement complet au concept *The Cartography of Forgetting*, fondation notée 9/10, révision adversariale et coupes de 420 mots |
| **Whispers of the Willow** | Des annonces dans la conversation et des reprises dans les ledgers | Concept de 1 126 caractères, quatre fondations, chapitre *The House of Bells* de 2 842 mots ; texte intégral non récupéré |
| **Nature / Lila** | `chapitre-01-la-nature.md`, titre *Le temps des choses lentes*, français, 1 793 unités séparées par espaces avec titres | Production via Hermes/GLM-5.2, qualité « sans morale appuyée », diffusion live et chaîne agentique complète |
| **Maïa** | Constante `CHAPTER_1_TEXT` du Python, titre *L’Enfant et la Toile du Monde*, un seul chapitre, 550 unités avec paratexte | Génération GLM-5.2, validation Parvati, cohérence 98 %, statut certifié et livraison effective aux services |
| **Deux chapitres / dix chapitres planifiés** | Annonces et extrait HTML qui les répète | *La Toile Invisible*, *Le Miroir d’Eau*, 3 130 mots, manifeste à dix chapitres, QA 98/100 et tuning +15 % : octets et mesures indépendantes non récupérés |

Les quatre premières lignes ne sont ni quatre versions établies d’un même fichier, ni quatre exécutions intégralement prouvées. Le [catalogue des livrables](02-catalogue-des-livrables.md) fixe leurs identités et leur présence séparément.

## 2. Sources, périmètre et méthode

### 2.1. Corpus réellement disponible

Le [manifeste Git](../../evidence/sources/git-manifest.json) décrit **38 fichiers** de `yj000018/YOS`, tous rattachés à la révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Il comporte 19 copies `full-source-snapshot`, 18 extraits `line-numbered-writer-excerpt` et un PNG `byte-identical`. Les fichiers généraux conservés en extrait ne sont pas des copies intégrales. Leurs numéros `L…` renvoient aux lignes de l’original ; leur extension peut être `.json`, `.js`, `.yaml` ou `.html` alors que la copie locale est une enveloppe textuelle d’extraits, non un fichier exécutable de ce format.

La [couverture Manus](../../evidence/sources/manus/coverage.json) distingue acquisition complète des conversations et sélection publique des messages. HERMES `ZUU5AMMznXF4YKNXbsc572` comporte 3 210 événements acquis, 1 863 messages visibles et, dans la sélection complétée consultée, **179 messages retenus / 53 correspondances directes**, dont l’ajout manuel du message de transfert `KTJF6sERVikUpDOQHwZn5Q`. Une première version de l’acquisition indiquait 178/52 ; le comptage utilisé ici est celui de la sélection complétée. Les raw exports ne sont pas committés. Les autres conversations sans correspondance n’attestent pas l’absence de travaux dans tout l’historique de Yannick : ce sont seulement des pistes négatives dans cette acquisition.

La sélection HERMES contient des répétitions d’événements de forks : déduplication exacte sur `(rôle, timestamp, texte)` = **151 groupes distincts pour 179 entrées**, soit 28 répétitions. Ce chiffre mesure les messages du snapshot, **pas les essais Writer**. Par exemple, `Kgrav6fSkDrHieDR93ho1k` et sa variante suffixée reprennent le même rapport du 7 décembre à 17:45:40 UTC ; ils ne prouvent pas deux générations. Les deux chemins HTML AutoNovel de même blob sont aussi un seul contenu technique, pas deux implémentations indépendantes.

### 2.2. Échelle de preuve

| Code | Nature | Usage dans ce rapport |
|---|---|---|
| **D** | Demande explicite de l’utilisateur | Fixe l’intention et les limites ; ne prouve pas l’exécution |
| **A** | Annonce assistant historique | Trace une réalisation revendiquée, une mesure ou une proposition ; n’équivaut pas à un reçu d’exécution |
| **R** | Artefact récupéré | Des octets sont présents, inspectables et rattachés à une provenance ; ne prouve pas seul l’outil qui les a produits |
| **V** | Vérification actuelle statique | Lecture, comptage, inspection AST ou SHA-256 sur les fichiers locaux ; aucun code produit lancé |
| **M** | Pièce manquante | Nom, URL ou chemin cité sans octets correspondants dans le corpus fourni |

Une preuve HTTP 200 historique prouve, au mieux, une réponse d’une route au moment du test annoncé. Elle ne prouve pas un manuscrit correct, un arrêt automatique après un chapitre ou une absence de coûts. Un ticket `done`, une signature d’agent ou un numéro de commit cité dans une réponse ne suffisent pas non plus à établir ces propriétés.

### 2.3. Vérifications actuelles effectivement réalisées

Les opérations autorisées ont été limitées à la lecture locale, aux empreintes, à `str.split()`, au repérage de titres et à l’analyse syntaxique Python avec `ast.parse()` / `ast.literal_eval()` sur la constante littérale. **Aucun import du moteur, `eval`, `exec`, test projet ou appel de sa fonction n’a été effectué.** Les 38 fichiers du manifeste correspondent à leur `local_sha256`, ou au `sha256` du PNG lorsqu’aucune empreinte locale séparée n’est prévue. Cette concordance valide l’intégrité locale par rapport au manifeste fourni, non l’authenticité de toutes les affirmations contenues dans ces fichiers.

## 3. Référentiel des messages utilisés

Toutes les références `H…` ci-dessous renvoient au [snapshot Markdown HERMES](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), avec le même ID dans le [JSON structuré](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json). Dates UTC ; les heures affichées ou signatures internes des textes ne remplacent pas les timestamps de message.

| Réf. | Date UTC | Rôle / ID | Objet utile |
|---|---|---|---|
| H01 | 09.11, 12:15:44 | assistant `kSmfEtCf8yYESneMjNWSRJ` | Présentation d’AutoNovel et roman amont de 79 000 mots / 19 chapitres |
| H02 | 09.11, 14:59:53 | user `LF6aqtQJpX3LWjJpXseYXH` | AutoNovel obligatoire comme application connectée, hors core |
| H03 | 09.11, 15:32:16 | assistant `ZGfgOp8YKejWrMSIimjKNE` | Clone amont et environnement déclarés prêts |
| H04 | 09.11, 16:17:04 | user `ZtArA56BCf6YPWV7eMKFHX` | Liens cassés / pages vides |
| H05 | 09.11, 16:30:41 | assistant `KuiHPvlc4KsplfxbRWWrmm` | 13 liens sans erreur ; deux concepts fantasy annoncés |
| H06 | 09.11, 17:43:43 | user `kvBDbRJga5Nimyhab8ogR8` | Concepts accessibles, mais aucune progression vers le livre |
| H07 | 09.11, 18:00:17 | assistant `cycXL9HM2UB16BkKrdbKRc` | Suite quatre phases déclarée complète |
| H08 | 09.11, 18:52:26 | assistant `Nvzgz8OyflezGHeaHMzOt7` | Fondation testée ; aucun livre complet ; exports MD/TEX/EPUB annoncés |
| H09 | 09.11, 19:53:05 | assistant `mxzz3NZl12vwNMWbttZSMM` | Cartography, fondations, chapitre 2 972 mots et passe d’édition |
| H10 | 09.11, 21:10:47 | assistant `AvshZ5AW9ZKvRghmTD8HaG` | Répétition du chapitre rédigé/révisé de 2 972 mots |
| H11 | 10.11, 08:08:05 | user `WaNFZp8Cf6v96FrEmB8MzN` | Renommage Writer Studio, pause crédits, plafond d’un chapitre |
| H12 | 10.11, 08:40:24 | assistant `ZsgciP3NJDQlFJJEegU5fc` | Lecteur et nouveau thème → chapitre 1 → pause annoncés |
| H13 | 10.11, 10:45:21 | assistant `MspVopeUkd8zUsfjzg4Jor` | Lecteur et JSON d’état ; neuf routes 200 annoncées |
| H14 | 10.11, 12:10:28 | user `87gq6P9u3gUXFDRtmNpAFD` | Un seul chapitre : divin, fille de sept ans, contemplation de la nature |
| H15 | 10.11, 12:47:53 | assistant `hbbKWzmDskWqlTajLuNWbF` | Whispers, concept 1 126 caractères, fondation lente/pausée |
| H16 | 10.11, 18:23:06 | assistant `HtA5LAVEGjS4ZFMPSUFdhi` | Timeout fondation sept minutes ; proposition de relance |
| H17 | 10.11, 18:25:30 | user `7Xd3knP393D2oDhZq3Y9eF` | « ok 1 2 3 » |
| H18 | 10.11, 18:32:20 | assistant `cXvpyAAsCIMNaq8pmrykoU` | Whispers / The House of Bells, 2 842 mots, fondations 8/10 |
| H19 | 10.11, 18:45:44 | assistant `zjZSa5Mattn0HZcONRKJDZ` | Whispers livré, chapitres 2–24 en pause |
| H20 | 11.11, 21:12:31 | user `KTJF6sERVikUpDOQHwZn5Q` | Transfert ; finir tests isolés, ne pas relancer Writer/broker |
| H21 | 26.11, 18:26:19 | assistant `Rzp16GrKIQUmPnt7p6g1W5` | Writer suspendu, 8/8 suites v7 annoncées vertes |
| H22 | 26.11, 19:39:58 | assistant `bh7YkRW1QOn5xkFnh1ogl6` | Quarantaine préservée |
| H23 | 06.12, 11:32:53 | assistant `KFGv5mRwX2qFkQMVhS3wSf` | Chapitre Lila via Hermes direct, AutoNovel encore en 503 |
| H24 | 06.12, 13:55:35 | assistant `6JelmLy3Uddktfnr4fQmBz` | Lien « Lila et la nature » / 1 793 mots |
| H25 | 06.12, 21:19:57 | assistant `H2Q4yLfxXtZi0GYvqUrJfb` | Liste de preuves de chaîne et chapitre nature |
| H26 | 07.12, 01:20:59 | assistant `bH7kH5SDCfGcd1yRCBevUm` | Backlog P4 / YWO-111 multi-chapitres |
| H27 | 07.12, 16:39:36 | assistant `cAbv1kuq5gyMKy8eINNo3b` | Onze chantiers clos, Writer encore proposé ensuite |
| H28 | 07.12, 17:45:40 | assistant `Kgrav6fSkDrHieDR93ho1k` | Maïa / Enfant et Toile, moteur prétendu GLM et YWO-111 clos |
| H29 | 07.12, 18:01:40 | assistant `Z9ufO548WkWmrwqBcQu2Fc` | Deux chapitres / 3 130 mots / manifeste dix chapitres / QA 98 |
| H30 | 07.12, 18:22:45 | assistant `Zgo4kRZyKRNM7Vl28AEn47` | Répétition du manuscrit Ch1 & Ch2 dans le récapitulatif |

## 4. Registre des essais et résultats

### E01 — Présentation amont : résultat externe, pas essai local (9 novembre)

**A.** H01 décrit AutoNovel de NousResearch comme un pipeline idée → PDF/ePub/audiobook, avec rédaction, évaluation, révision et lecteurs critiques. Il annonce un premier roman de 79 000 mots en 19 chapitres. L’[UI POC récupérée](../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html), ligne 55, donne une formulation plus précise : *The Second Son of the House of Bells*, 79 456 mots, « premiers résultats de l’équipe du repo ».

**R/V.** Le texte de l’UI qui cite ce résultat est présent. Le roman amont, ses journaux, ses exports et le dépôt complet AutoNovel ne le sont pas. Ce chiffre n’entre donc pas dans la production Writer Studio récupérée. La proximité entre *House of Bells* et le titre annoncé ultérieurement pour Whispers est un point à contrôler, non une preuve suffisante de copie ou d’identité.

### E02 — Installation et accès initial aux concepts (9 novembre)

**D.** H02 impose l’intégration d’AutoNovel en application connectée, distincte du core Y-OS. **A.** H03 déclare un clone dans `~/yos/apps/autonovel`, Python 3.12/uv et un modèle Claude. **D.** H04 contredit immédiatement la disponibilité pratique : AutoNovel non lié depuis YOS, pages blanches et liens cassés. **A.** H05 annonce correction, 13 liens sans erreur, modèle `anthropic/claude-3.5-sonnet` via OpenRouter et deux concepts fantasy générés, dont *The Cartography of Forgetting*.

**R/V.** Des UI AutoNovel existent dans le snapshot et la capture montre ce concept. Aucun journal complet de ces deux appels, aucune liste `seeds.txt` ni mesure de coût n’a été récupéré. **Conclusion :** existence d’un front historique et d’un concept visible ; deux générations réelles restent déclaratives. Un HTTP 200 ne démontre pas la chaîne livre.

### E03 — Passage d’un générateur de concepts à une suite quatre phases (9 novembre)

**D.** H06 indique que les boutons un/cinq concepts fonctionnaient, mais qu’il manquait toute l’interface de génération du livre. **A.** H07 puis H08 annoncent sélection du concept, phases `foundation`, `drafting`, `revision`, `export`, lancement continu, journal live, arrêt et exports. H08 précise honnêtement qu’aucune phase lourde de livre complet n’a été lancée ; seule la fondation a été testée, avec écriture de `world.md` et mention de 18 concepts dont une question sur Calla Thunn.

**R/V.** L’[UI hub](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html), lignes 27–46 et 58–69, contient bien les contrôles et appels de routes. Mais le serveur de ces routes, le wrapper `api_client.py`, `world.md` et les générateurs de phases ne sont pas acquis. H07 parle encore de clé Anthropic valide ; H08 parle de limite Anthropic et fallback `anthropic/claude-sonnet-4.6`. Ces configurations successives sont des annonces datées, non la configuration vérifiée d’un moteur local.

**Conclusion :** UI et contrat d’intention présents ; exécution des quatre phases non reconstituable à partir du code acquis.

### E04 — Premier chapitre anglais, fondation et révision annoncées (9 novembre)

**A.** H09 annonce 20 concepts persistés, sélection *The Cartography of Forgetting*, quatre documents de fondation (`world` 31k, `characters` 30k, outline 25 chapitres 102k, `canon` 46k), score 9/10 et lore 9/10, premier chapitre de 2 972 mots, passe adversariale avec 420 mots « supprimables identifiés », puis export. L’unité de 31k/30k/102k/46k n’est pas explicitée dans le message ; ne pas la transformer en mots. H10 répète un chapitre « rédigé et révisé ». H09 laisse 24 chapitres à produire : il n’annonce pas un livre achevé.

**R/V.** Le [manuscrit anglais](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md) contient un seul chapitre. Le comptage à partir de `# Chapter One: Temporal Notation`, titre anglais et marginalia inclus, donne **exactement 2 972 unités `split()`** ; l’enveloppe complète donne 2 978. Cette concordance rend l’annonce de volume compatible avec l’artefact. Le texte parle d’Ysolde, cartographe d’Ossuary, ville construite sur des os ; la [capture](../../evidence/sources/yos/YOS0/runtime/artifacts/autonovel-ui-20261109.png) présente un concept de cartographe dans la cage thoracique d’un dieu. Le rapprochement est substantiel, mais aucun manifest récupéré ne fixe formellement le titre de livre : le fichier porte `Untitled Novel`.

**M.** Fondation, grille d’évaluation, rapport adversarial, 420 coupes proposées, avant/après révision, `state.json` et trace des appels modèle absents. « 420 mots supprimables » n’établit pas que 420 mots ont été supprimés. **Conclusion :** chapitre et volume corroborés ; QA et trajectoire de révision non corroborées.

### E05 — Une capture d’interface avec erreurs : preuve négative à conserver

**R/V.** Le PNG `autonovel-ui-20261109.png`, 1 200 × 2 200 pixels, montre une interface quatre phases, le concept *THE CARTOGRAPHY OF FORGETTING*, l’état `idle`, phase `foundation`, compteur `0/0`, score `0`, et « aucun export pour l’instant ». Son journal visible montre des tentatives de `draft_chapter.py 24`, `Draft failed (exit 1), retrying…`, tentatives 2/5 puis 3/5, avec traceback.

Ce document visuel prouve qu’une UI et ces messages étaient affichés au moment de la capture. Il **ne prouve ni un livre complet réussi, ni que les erreurs ont été résolues ensuite**. Le contexte exact du log et l’heure de capture ne sont pas démontrés par le seul nom de fichier. On ne peut pas attribuer ce chapitre 24 à un nouveau run indépendant, ni en déduire que le plafond ultérieur d’un chapitre était déjà en place. L’image est une pièce réelle plus informative que l’étiquette générale « opérationnel de bout en bout » des messages H05/H09.

### E06 — Lecteur, nouveau thème et arrêt après un chapitre (10 novembre)

**D.** H11 renomme « photo novel » en Writer Studio et demande de s’arrêter à un chapitre pour préserver les crédits, de pouvoir le lire et de saisir un nouveau thème jusqu’à un chapitre seulement. Ce sont trois exigences distinctes : accès, nouvelle génération et borne d’arrêt.

**A.** H12 annonce lecteur, export MD et formulaire seed → fondation → chapitre 1 → pause. H13 annonce neuf routes HTTP 200. **R/V.** Le [lecteur historique acquis](../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html), lignes 22–37, est beaucoup plus limité que le lecteur « sommaire, mode sombre, taille de texte » décrit plus tard : il affiche du texte brut via `textContent`, récupère l’état et un chemin fixe `manuscrit.md`, et avertit que la limite d’un chapitre reste à vérifier. Le [hub](../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html), lignes originales 299–312, conserve un bouton désactivé et des libellés historiques optimistes.

**Conclusion :** lecteur et dispositifs de suspension existent comme code ; borne d’un chapitre et génération par thème non prouvées par les sources. Une promesse de pause n’est pas une garantie d’arrêt.

### E07 — Whispers : concept, timeout puis fondation annoncée (10 novembre)

**D.** H14 demande le thème du divin et d’une petite fille de sept ans contemplant la nature, pour un seul chapitre. **A.** H15 annonce le concept *Whispers of the Willow*, 1 126 caractères, et une fondation trop lente, environ sept minutes, mise en pause. H16 précise un timeout à sept minutes et propose fondation + chapitre 1 via OpenRouter, avec coût à prévoir. L’[extrait de statut V1](../../evidence/sources/yos/docs/YOS-V1-STATUS-20261110.md), ligne originale 75, reprend cet état de pause ; le [ledger du 10 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md), ligne 20, recommande un timeout de fondation de 8–12 minutes et 3–4 minutes pour rédaction/export.

**M.** Aucun texte du concept ni contenu des fondations n’est présent. **Conclusion :** tentative et timeout annoncés, pas un résultat littéraire récupéré.

### E08 — Whispers : chapitre The House of Bells déclaré livré (10 novembre)

**D/A.** Après H17 (« ok 1 2 3 »), H18 dit avoir déjà construit la fondation et produit le chapitre : world 4 178 mots, personnages 4 271, outline 21 681, canon 4 657 ; scores 8/10 ; livre *Whispers of the Willow*, chapitre *The House of Bells*, 2 842 mots. H19 et le ledger du 10 novembre répètent cet état avec chapitres 2–24 en pause.

**R.** Les annonces et le ledger sont récupérés. **M.** Aucun des textes, évaluations ni export Whispers n’est récupéré. Le seul `manuscrit.md` acquis est **anglais et intitulé Temporal Notation**, pas *The House of Bells*. Une route d’export réutilisée ne crée aucune identité de contenu.

**Conclusion :** essai revendiqué de Whispers à enregistrer, non livrable textuel démontré. Impossible de contrôler la longueur, la langue effective, l’adéquation au thème, le score ou le nombre total de chapitres planifiés. Les titres anglais suggèrent une sortie anglaise, mais ne suffisent pas à la vérifier.

### E09 — Pause de sécurité, transfert et suites de refus (11–26 novembre)

**D.** H20 impose l’arrêt des nouveaux travaux et interdit de redémarrer Writer ou la file broker après les tests isolés en cours. **A.** H21 annonce Writer suspendu (`T`), PID historique 3569800, « 8/8 suites v7 OK », zéro mutation et bouton désactivé. H22 et le [receipt du 26 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/MANUS-SESSION-20261126-YOS-V1-CLOSURE.md), ligne 21, confirment documentairement la quarantaine.

**R/V.** Le code des refus temporaires, du lecteur sécurisé et de tests isolés est présent ; voir §7. L’[architecture delta](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), lignes originales 1485–1487, rapporte au 11 novembre trois processus pipeline retenus en SIGSTOP dans un scope de quarantaine. Leur présence et leur état sur un hôte actuel n’ont pas été inspectés. Le même document, lignes originales 755–758 et 772, décrit une archive AutoNovel de 1,96 Mo, HEAD `2898751`, sept fichiers modifiés, lanceur encore en code 78 et absence de relance.

**Conclusion :** consignes et code de barrières récupérés ; « 8/8 v7 » reste une annonce de tests historiques, pas le résultat de tests exécutés ici. La levée documentaire du 7 décembre ne vaut pas reprise du runtime (§8).

### E10 — Nature / Lila via Hermes direct, pas le pipeline AutoNovel (6 décembre)

**A.** H23 dit explicitement que le pipeline AutoNovel historique est consigné en HTTP 503 `writer_generation_disabled` et que le chapitre a été produit **directement via Hermes / GLM-5.2**. Il annonce *Chapitre premier — Le temps des choses lentes*, Lila sept ans, 1 793 mots, et deux exports distincts : l’ancien manuscrit d’environ 17 kB et le nouveau fichier `chapitre-01-la-nature.md`. H24/H25 répètent le chapitre et ses liens.

**R/V.** Le [chapitre nature](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md) est présent. Il contient Lila, rosée, scarabée, rivière, chêne et retour du soir. Les 1 793 unités `split()` de l’ensemble reproduisent exactement le chiffre annoncé ; hors titres, le compte est 1 760. Le texte conserve notamment « vouues » (ligne 9) et « sans le needing savoir » (ligne 65). Ces défauts observables empêchent de reprendre sans réserve un verdict de prose entièrement polie. Ils ne sont pas corrigés dans le snapshot.

**M.** Requête modèle, réponse brute, métadonnées de génération et audit littéraire indépendants absents. **Conclusion :** chapitre français réel, volume corroboré, attribution Hermes historique ; il ne prouve pas la remise en service d’AutoNovel ni une génération multi-chapitres.

### E11 — Backlog multi-chapitres et faux raccourci par les statuts (7 décembre)

**A/R.** H26, le [backlog v0.4](../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md), lignes 60–64, et l’[extrait des tickets](../../evidence/sources/yos/08_LOGS/session-ledger/2026-11/v04_backlog_paperclip.json), lignes originales 88–91, identifient YWO-111 comme « pipeline multi-chapitres avec contrôle de cohérence ». Le [rapport d’orchestration](../../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md), lignes 23–33, énumère onze tickets clos **sans YWO-111** ; sa ligne 57 propose encore la clôture du pipeline Writer. H27 combine une affirmation générale de chantiers clos avec une option Writer restante.

**Conclusion :** les déclarations globales « tout terminé » ne remplacent pas la vérification produit. Aucune boucle multi-chapitres bornée, contrôle de cohérence transversal ou rapport QA de cette capacité n’est récupéré.

### E12 — Démonstrateur Maïa déclaré moteur narratif (7 décembre)

**A.** H28 annonce le premier chapitre français *L’Enfant et la Toile du Monde*, un moteur orchestrant concept, structure, personnages et prose GLM-5.2, un état `ok: true`, `phase: chapter_1_complete`, une indexation mémoire et YWO-111 clos.

**R/V.** Le [Python acquis](../../evidence/sources/yos/tools/writer_studio_engine.py) contient un texte constant et des JSON constants ou dérivés de ce texte. Il ne contient ni appel de génération GLM/OpenRouter, ni étape concept/fondation, ni lecteur critique. L’état qu’il écrirait est `stage: chapter_1_ready`, pas le champ/valeur `phase: chapter_1_complete` du message. `chapter_count` vaut 1. Les notes 0,98 et « certifié » sont affectées littéralement. L’analyse détaillée au §6 suffit à réfuter l’assimilation de ce fichier à un moteur génératif démontré, sans l’exécuter.

**Conclusion :** texte de Maïa récupéré sous forme embarquée ; exécution historique et qualité certifiée non démontrées. Ne pas exécuter ce script pour « vérifier », car il écrirait des fichiers et modifierait mémoire/ticket.

### E13 — Deux chapitres, dix arcs et QA 98/100 annoncés (7 décembre)

**A.** H29 étend la livraison à *La Toile Invisible* et *Le Miroir d’Eau*, 3 130 mots en 4,6 secondes, manifeste de dix chapitres, mémoire `manuscrit_ch1_ch2`, scores de rappel 0,94/0,96/0,98, QA 98/100, réglage automatique des profils et amélioration stylistique +15 %. H30 répète « Roman Manuscrit (Ch1 & Ch2) ».

**R.** L’[extrait de console de trace](../../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html), lignes originales 491–492 et 513–515, contient les mentions +15 % et deux chapitres. C’est une **publication des mêmes affirmations**, pas une télémétrie indépendante. **M.** Aucun fichier des deux chapitres, manifeste à dix chapitres, JSON d’état exporté, événement de mémoire vérifiable, diff de profil ou jeu de mesures de qualité n’est acquis. Le Python récupéré ne compte qu’un chapitre, porte un autre intitulé de chapitre et ne peut produire la narration de dix arcs décrite.

**Conclusion :** extension annoncée non corroborée. Ne pas augmenter le nombre de chapitres réels ni le volume récupéré à partir de cette seule synthèse.

## 5. Comptages exacts et réconciliation des chiffres

### 5.1. Convention reproductible

« Unités `split()` » signifie `len(texte.split())` sur la chaîne UTF-8 décodée. Ce n’est pas un tokenizer linguistique : titres, marqueurs Markdown isolés, ponctuation et paratexte peuvent compter. Les valeurs de prose hors titres sont fournies séparément. Elles ne doivent pas être comparées sans préciser le périmètre.

| Objet mesuré | Octets UTF-8 | Caractères Unicode | Lignes `splitlines()` | Unités `split()` | Périmètre |
|---|---:|---:|---:|---:|---|
| Temporal Notation : fichier complet | 17 221 | 17 177 | 193 | **2 978** | Enveloppe `Untitled Novel` + `Chapitre 01` comprise |
| Temporal Notation : depuis le titre anglais | — | — | — | **2 972** | `# Chapter One: Temporal Notation` jusqu’à la fin |
| Temporal Notation : sans lignes de titres ni `---` | — | — | — | **2 955** | Marginalia et logs narratifs conservés |
| Nature / Lila : fichier complet | 9 802 | 9 592 | 67 | **1 793** | Titre principal et cinq intertitres compris |
| Nature / Lila : sans titres ni séparateurs | — | — | — | **1 760** | Prose restante |
| Python : fichier source complet | 9 264 | 9 125 | 168 | **1 084** | Code et texte, pas une longueur de roman |
| Maïa : valeur littérale `CHAPTER_1_TEXT` | 3 348 | 3 261 | 28 | **550** | Livre, sous-titre, attribution, chapitre, fin « validée » compris |
| Maïa : prose du premier au dernier paragraphe | — | — | — | **495** | De « Le soleil » à « sa propre beauté. », hors paratexte |

Les deux fichiers Markdown ne portent aucune date interne de génération. Leurs dates historiques sont des attributions de conversation, non des métadonnées intégrées. Les timestamps que le Python écrirait seraient ceux de son exécution, pas une date de composition attestée.

### 5.2. Ce qui est corroboré ou non

| Chiffre annoncé | État de corroboration |
|---|---|
| 2 972 mots du premier chapitre | Compatible exactement avec le contenu anglais hors enveloppe ; pas une preuve de QA |
| 1 793 mots de Lila | Exact pour le Markdown complet ; 1 760 sans titres |
| 2 842 mots de Whispers | Non vérifiable sans le texte |
| 3 130 mots / deux chapitres de Maïa | Non vérifiable ; aucune telle sortie récupérée, constante acquise bien plus courte |
| 9/10 puis 8/10 de fondation | Deux ensembles d’annonces distincts ; rapports absents |
| Cohérence 0,98 du démonstrateur | Valeur codée en dur, non mesure calculée |
| 98/100 QA et +15 % d’amélioration | Aucune grille, base de comparaison ou mesure récupérée |
| 79 000 / 79 456 mots amont | Référence externe à AutoNovel ; non production locale Writer |
| 13/13 liens ou 9/9 routes | Tests d’accès historiques déclarés, non tests de génération littéraire |

## 6. Lecture statique du démonstrateur Python

### 6.1. Contenu et comportement effectivement écrits

Le fichier [writer_studio_engine.py](../../evidence/sources/yos/tools/writer_studio_engine.py) revendique « Native Engine » dans son en-tête. Son comportement lisible est toutefois le suivant :

1. **Lignes 17–23 :** chemins absolus historiques vers l’App Explorer et import de `hermes_memory_tools` après modification de `sys.path`. Cette dépendance n’est pas acquise ici ; ses effets d’import ne sont donc pas connus.
2. **Lignes 25–64 :** thème constant, titre, sous-titre, titre de chapitre et **prose complète constante**. Maïa a sept ans ; l’action comporte toile d’araignée, gouttes, fourmi, ruisseau et formulation explicite de non-dualité. La signature « Révision : Sarasvati & Parvati » et la phrase finale « Manuscrit validé et conforme » font partie du texte littéral.
3. **Lignes 66–73 :** création du répertoire puis écrasement de `manuscrit.md` par cette chaîne. Aucun prompt ou paramètre utilisateur n’est traité.
4. **Lignes 75–100 :** écriture de `manifest.json`, un seul chapitre, langue `fr`, compteur `len(CHAPTER_1_TEXT.split())`, statut `ready`. `auditor: Parvati`, verdict `CONFORME`, score 0,98 et anti-slop « VÉRIFIÉ » sont fixes.
5. **Lignes 102–119 :** écriture de `writer_status.json`, `ok: true`, `stage: chapter_1_ready`, `chapter_count: 1`, `qa_status: certified`. Ces drapeaux ne dépendent d’aucun test de qualité.
6. **Lignes 121–128 :** ingestion mémoire d’un message qui **affirme déjà** le manuscrit déployé et validé QA. La mémoire peut donc propager une affirmation auto-produite, pas enregistrer un verdict indépendant.
7. **Lignes 130–163 :** requête à l’API locale Paperclip, recherche YWO-111, PATCH `done` puis commentaire « certification QA Parvati : FEU VERT ». Le `try/except` capture les erreurs Paperclip ; le message final de succès reste imprimé après ce bloc.
8. **Lignes 165–168 :** impression de succès et appel de la fonction sous garde `__main__`.

### 6.2. Capacités non démontrées par ce code

Le fichier ne fournit pas de génération par modèle, sélection de LLM, fondation, plan variable, canon, fiches de personnages, boucle de chapitres, révision adversariale, comparaison à un canon, export PDF/EPUB, calcul de score qualité ou validation humaine avant clôture. Il n’écrit pas lui-même de commit Git. Il n’effectue pas de `hmem.recall`, alors que H29 décrit plusieurs rappels comme étapes du run. Une intégration extérieure pourrait exister ailleurs, mais elle ne figure pas dans le corpus récupéré : il serait faux de lui attribuer ces capacités par simple supposition.

### 6.3. Limites et risques établis sans exécution

La simple exécution provoquerait l’écrasement de sorties partagées, une écriture mémoire et une tentative de clôture de ticket. Il n’y a pas de séparation entre production de fichier, audit et mutation des systèmes de suivi. Aucun succès de bout en bout n’est exigé pour les valeurs QA ; l’écriture des états intervient avant la mémoire et Paperclip. Les appels Paperclip ne fixent pas de timeout explicite. Le succès final ne garantit pas la clôture du ticket, car une erreur Paperclip est seulement imprimée. Ce fichier doit donc rester **démonstrateur historique à effets de bord, non moteur validé et non preuve autonome de QA**.

## 7. Tests récupérés : couverture lisible, exécution non répétée

| Artefact | Vérification lisible dans le code | Limites probatoires |
|---|---|---|
| [test_writer_http.py](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py) | Huit méthodes `test_…` ; entrées nouveau thème et génération en 503 ; démarrages refusés ; lecture/statut/exports synthétiques ; stop en 409 ; statut manquant sans chapitres inventés ; mauvaises méthodes en 404 | Dépend de `../server.py`, **absent de l’acquisition**. Importe le candidat via un loader avec stubs ; fixtures « synthetic manuscript », aucun vrai chapitre généré. Le code de test n’est pas un résultat PASS actuel |
| [test-writer-reader.cjs](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test-writer-reader.cjs) | Deux tests déclarés : contenu hostile rendu comme texte inerte, compteurs zéro préservés, erreurs HTTP transformées en messages d’indisponibilité | DOM/fetch simulés, pas un navigateur live ni une QA littéraire ; non exécuté ici |
| [test_paused_entrypoints.py](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/test_paused_entrypoints.py) | Une méthode, six configurations sur deux lanceurs ; code 78, `REFUS` sur stderr et aucun fichier créé | Test de garde-fou, pas de génération. Son exécution lancerait les scripts ; elle n’a pas été faite |
| [run_pipeline.py](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/run_pipeline.py) et [writer_new_theme.py](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/writer_new_theme.py) | Refus temporaire écrit explicitement et `sys.exit(78)` | Barrières de remplacement ; pas les anciens moteurs ni protection de tous les processus |

Le [README des barrières](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md) explique expressément qu’elles ne protègent ni les processus déjà chargés ni les autres scripts/déclencheurs. Les « huit méthodes » de la suite HTTP ne doivent pas être assimilées arbitrairement aux « 8/8 suites v7 » annoncées le 26 novembre : ni reçu daté de cette exécution, ni mapping v7→fichiers n’est fourni.

## 8. État documentaire de reprise : pas un GO runtime

Le [ledger de décision](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), lignes originales 3–11, et le [delta d’architecture](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), lignes originales 1481–1488, distinguent explicitement :

- décision de Yan « Lève la quarantaine », 7 décembre, 09:43 Europe/Zurich ;
- inscription `NEW:writer-studio`, parent `YW-000100`, ticket YWO-111, identité YW non attribuée ;
- portée **documentaire et registre**, sans restauration, signalement de processus, retrait des barrières ou déploiement ;
- maintien des HTTP 503/409 et lanceurs code 78 ; GO distinct avant tout geste d’exécution, avec futur pipeline borné à un chapitre, maîtrise des coûts et effets Git.

Les annonces de génération de décembre et la levée documentaire doivent être exposées côte à côte, sans supposer qu’un état déclaré dans H28/H29 a supprimé les barrières du snapshot. La [surface du cockpit racine](../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html), lignes 29–42, reste en lecture seule et indique qu’aucun manuscrit même origine n’y est chargé. Ce fichier est une preuve du contenu de la surface historique récupérée, non une observation du site servi aujourd’hui.

## 9. Lacunes à garder visibles dans toute reprise

1. **Whispers manque intégralement comme texte.** Ne pas lui attribuer Temporal Notation, Lila ou Maïa parce qu’un ancien lien utilisait `manuscrit.md`.
2. **Les deux chapitres et le manifeste dix chapitres manquent.** Les titres et 3 130 mots ne doivent pas devenir une livraison acquise.
3. **Fondations et QA absentes.** Pas de world/characters/outline/canon, notes adversariales, lecteurs, avant/après, grille des scores ou coût par essai.
4. **Chaîne AutoNovel complète absente.** Le serveur hub, les vrais anciens lanceurs et le code amont génératif ne sont pas copiés intégralement. Les barrières ne sont pas leurs implémentations de remplacement fonctionnel.
5. **Pas de résultat actuel de tests runtime.** Les suites ont été lues seulement ; leur présence ne signifie pas PASS.
6. **Pas d’identité immuable entre sortie, run, titre et hash historique.** Les exports réutilisent des noms génériques ; les objets manquants ne peuvent pas être identifiés par leur seule route.
7. **Télémétrie de la synthèse du 7 décembre non acquise.** Handoffs, UUID mémoire et chiffres de tuning restent des assertions ; la console HTML ne les transforme pas en reçus.
8. **Autorité opérationnelle inchangée par cette étude.** Aucune nouvelle génération, reprise de processus, dépense, mise à jour mémoire, mutation de ticket ou levée technique de pause n’est autorisée par ce document.

La meilleure base de reprise est donc le couple **texte effectivement présent + provenance/hachage**, et non le dernier message « tout validé ». Le [catalogue](02-catalogue-des-livrables.md) fournit cette base sans relancer les essais.
