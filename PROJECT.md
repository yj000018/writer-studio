---
id: "NEW:writer-studio"
review_key: "NEW:writer-studio"
canonical_project_ref: "NEW:writer-studio"
project_id: null
name: "Writer Studio"
parent_project_id: "YW-000100"
family: "YOS"
owner: "Yannick"
repository: "yj000018/writer-studio"
repository_visibility: "public"
repository_role: "documentation-and-recovery"
runtime_canonical_repository: "yj000018/YOS"
canonical_governance_repository: "yj000018/YOS"
historical_execution_issue: "YWO-111"
status: "consolidation-documentaire"
runtime_authorization: "aucun-GO-par-cette-consolidation"
source_revision_yos: "551cab7bf59be2cc0f047c7647948fc3a64cb324"
updated: "2026-12-07"
language: "fr"
canonical_id: "NEW:writer-studio"
project_name: "Writer Studio"
authority: "canonical"
lifecycle: "active"
visibility: "public"
parent_system: "YOS"
canonical_repository: "yj000018/writer-studio"
primary_branch: "main"
deployment_targets: []
related_repositories: ["yj000018/YOS"]
last_reviewed: "2026-12-07"
---

# PROJECT — Writer Studio

## 1. Identité et autorité

La clé canonique à transmettre est **`NEW:writer-studio`**. Le préfixe `NEW:` désigne l’entrée de revue/inscription existante ; **il ne demande pas la création d’un nouvel ID YW**. Le champ `project_id: null` conserve l’absence d’un ID YW attribué. Le parent est `YW-000100`, famille YOS. `YWO-111` est le ticket historique du pipeline multi-chapitres avec contrôle de cohérence, pas un identifiant de projet ni un certificat de fonctionnement.

Références : [registre projet historique](evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml), lignes originales L4065–L4078 ; [index YOS](evidence/sources/yos/ppm/views/PROJECT-INDEX.md), L29–L30 et L253 ; [décision de levée documentaire](evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml), L163–L176. Le frontmatter ci-dessus est une fiche de cette consolidation, pas une modification du registre YOS acquis.

| Surface | Rôle et portée | Ce que ce dépôt n’en déduit pas |
|---|---|---|
| `yj000018/writer-studio` | **Dépôt public documentaire dédié** autorisé pour récupérer et transmettre le dossier | Nouveau moteur canonique, déplacement du runtime, enregistrement rétroactif dans le snapshot YOS |
| `yj000018/YOS` | **Autorité canonique distincte** pour gouvernance/PPM et runtime historique | Qu’une copie sous `evidence/sources/yos/` est installée ou active ici |
| Paperclip / YWO-111 | Outil d’exécution et ticket historique | Portefeuille canonique unique, ID YW ou validation indépendante du produit |
| Corpus Manus et Git acquis | Preuves documentaires historiques avec provenance | État actuel des hôtes, autorisation renouvelée ou preuve de toute annonce |

Le registre historique expose encore `canonical_repository: null`, `repository_status: REVIEW_REQUIRED` et `repositories: []`. Le mandat ultérieur autorise ce dépôt dédié ; il ne réécrit pas ces octets, n’attribue pas de YW et ne vaut pas mise à jour du PPM amont. Toute réconciliation future devra être une décision/édition autorisée distincte. Le [reçu d’acquisition](evidence/ACQUISITION-2026-12-07.md), §1, rapporte le choix public et sa vérification par l’acquéreur ; la présente intégration ne refait aucun contrôle distant.

## 2. Finalité reconstituée

Writer Studio est l’atelier de livres et nouvelles branché à Y-OS **hors de son cœur technique**. AutoNovel est son origine POC/application tierce ; « photo novel », « auto nouvelle » et « auto Nobel » sont des variantes historiques de dictée dans ce contexte, non trois projets supplémentaires. Writing Bot est un rattachement d’index, sans équivalence démontrée à un auteur ou à un pipeline complet.

Le besoin ferme détaillé est : consulter le chapitre déjà produit, saisir un nouveau thème, parcourir la chaîne jusqu’à **un chapitre**, puis faire pause pour préserver les crédits. Le besoin large de progresser au-delà des concepts vers un livre est également explicite. Les quatre phases fondation → rédaction → révision → export, le panel, les scores et certains formats sont surtout des propositions assistant et des contrôles UI récupérés : ils ne sont pas tous des obligations approuvées ni des capacités prouvées.

Sources : [HERMES](evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), `UMcnMus9xDsrMNGy5BJ9YK`, `LF6aqtQJpX3LWjJpXseYXH`, `kvBDbRJga5Nimyhab8ogR8`, `WaNFZp8Cf6v96FrEmB8MzN`, `87gq6P9u3gUXFDRtmNpAFD` ; [vision](docs/specs/01-vision-et-perimetre.md) et [matrice fonctionnelle](docs/specs/02-exigences-fonctionnelles.md).

## 3. Mandat de ce dépôt et non-objectifs

**Mandat présent :** permettre à tout agent de reprendre à partir de pièces locales, des spécifications reconstituées, de l’architecture, des essais, des prompts/templates retrouvés ou manquants, des décisions et des contradictions. Le dossier distingue demande explicite, accord contextuel, proposition, réalisation annoncée, artefact acquis et contrôle actuel.

**Publication documentaire autorisée :** acquisition et lecture de sources, rédaction, contrôles, commit et push public de ce dépôt ; proposition en PR du rattachement à l’entrée PPM existante. Le rôle canonique de ce dépôt porte sur le dossier produit et sa reprise, pas sur une migration ou activation implicite du runtime YOS.

**Ne sont pas autorisés par cette consolidation :** développement produit, génération ou révision littéraire, appel fournisseur pour écrire une œuvre, exécution de code/tests produit, inspection distante des hôtes, signal/reprise de processus, retrait de barrière, déploiement, modification des profils/SOUL, ingestion mémoire, changement de ticket. La publication documentaire du dépôt ne transforme pas ses HTML historiques en sites à servir. Le mandat explicite ultérieur de Yannick prévaut sur les limites de workflow présentes.

**Hors engagement fonctionnel faute de demande retrouvée :** SaaS multi-utilisateur, marketplace, publication KDP, ventes, plagiat, couverture/illustration, roman-photo, coédition et audiobook Writer. Visual/Spatial/Avatar sont des studios voisins ; ELYSIUM et PRÉCIPITATION ne deviennent pas des manuscrits Writer par proximité. Voir [périmètre et exclusions](docs/specs/01-vision-et-perimetre.md), §7.

## 4. Autorisation : quatre états différents

| État | Preuve conservée | Conséquence de reprise |
|---|---|---|
| Pause économique du 10 novembre | `WaNFZp8Cf6v96FrEmB8MzN` : un chapitre et pause crédits ; `87gq6P9u3gUXFDRtmNpAFD` : essai borné | Exigence précise, garantie technique non démontrée |
| Quarantaine technique du 11 novembre | Documents et barrières ; ordre primaire d’arrêt/transfert `KTJF6sERVikUpDOQHwZn5Q`, 21:12:31.008 UTC | Ne pas redémarrer Writer/broker ; heure initiale de consignation et état actuel inconnus |
| Levée documentaire du 7 décembre | Décision `DEC-2026-12-07-writer-studio-quarantaine-levee`, carte `pt553u`, 08:43 UTC, précision minute | Inscription et documentation, **pas restauration, retrait HTTP/UI, reprise ni déploiement** |
| Accords contextuels ultérieurs | `gPEchpkit9uzV9gyapA8Kb`, puis `Pf9Ug5WnWqpYyTu6QJicNA` | Intention historique de progression conservée ; ni preuve de réalisation ni réconciliation des conditions de déconsignation |

Le [delta canonique acquis](evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), lignes originales L1481–L1488, exige un **GO d’exécution distinct**, une revue de récupération/rollback et un pipeline réellement borné à un chapitre, sûr pour coûts et effets Git. Les refus HTTP **503 génération**, **409 stop** et lanceurs **sortie 78** restent la référence documentaire. Leur installation effective sur tous les hôtes n’est pas certifiée ici. La [chronologie](docs/decisions/01-chronologie-et-decisions.md) et le [registre des tensions](docs/history/01-alias-et-contradictions.md) préservent tous ces niveaux sans autorisation implicite.

## 5. Base acquise, sans promesse de complétude

Le [manifeste](evidence/sources/git-manifest.json) fixe 38 sources YOS au SHA indiqué en frontmatter : 19 snapshots complets, 18 extraits et un PNG. Les [métadonnées de couverture](evidence/sources/manus/coverage.json) fixent sept conversations / 6 899 événements acquis, mais seulement 183 messages retenus publiquement : 179 HERMES, quatre auxiliaires. Les exports bruts restent exclus. Les décomptes anciens 178/52 de certains passages des analyses ne sont pas le décompte intégré actualisé 179/53 ; les sources et analyses restent préservées.

| Disponible localement | Limite structurante |
|---|---|
| Deux manuscrits Markdown complets : Temporal Notation et Lila | Œuvres distinctes ; provenance de run et QA non établies de bout en bout |
| Prose Maïa embarquée dans `writer_studio_engine.py` | Texte fixe, notes QA fixes, effets mémoire/ticket : **ne pas exécuter** |
| UI POC/runtime, lecteurs, tests, barrières | Serveur `server.py` et moteurs amont manquants ; aucune suite produit exécutée ici |
| Historiques et catalogues détaillés | Whispers, manuscrit deux chapitres, manifeste dix chapitres, fondations, jugements bruts et exports EPUB/PDF/TEX non récupérés |
| Deux nouveaux gabarits documentaires | Proposés, non historiques et non acceptés ; aucun prompt fournisseur complet retrouvé |

Le [catalogue](docs/research/02-catalogue-des-livrables.md) fait foi pour l’identité des octets, le [registre des prompts](docs/specs/03-prompts-et-templates.md) pour les pointeurs absents. Aucune absence dans ce corpus ne prouve l’inexistence universelle d’une pièce sur un ancien hôte ou dans une conversation non acquise.

## 6. Définition de réussite documentaire

La consolidation est utile si un agent peut retrouver l’exigence et sa source, identifier chaque texte sans substitution, distinguer vérifié/annoncé/proposé, repérer une lacune avec sa preuve de fermeture, et suivre un ordre de reprise comportant des points d’arrêt avant toute action sensible. Elle **n’est pas** une recette du produit et ne suffit pas à déclarer YWO-111 accepté.

Les [checklists et tests proposés](docs/status/ETAT-ET-BACKLOG.md) formalisent cette cible. Leur volet fonctionnel est **NOUVEAU / NON ACCEPTÉ / NON EXÉCUTÉ**. Toute adoption de spécification, autorisation de développement, qualification isolée, génération réelle ou mise en service demandera une décision séparée, datée et bornée.

## 7. Navigation de reprise

Lire [AGENTS.md](AGENTS.md), puis [REPRISE-AGENT.md](docs/handoffs/REPRISE-AGENT.md) ; utiliser [ETAT-ET-BACKLOG.md](docs/status/ETAT-ET-BACKLOG.md) comme tableau d’avancement. L’[index général](README.md) donne tous les rapports. Les sources restent dans [evidence/sources](evidence/sources/README.md), les gabarits dans [templates](templates/README.md).
