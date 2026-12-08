# Writer Studio — dossier public de reprise

> **Consolidation documentaire du 7 décembre 2026. Aucun GO de génération, de reprise de processus ou de mise en service.** Ce dépôt conserve une récupération structurée, des preuves locales et les lacunes nécessaires à une reprise par un autre agent. Il ne livre pas un moteur prêt à lancer et ne prétend pas que tout a été récupéré.

Writer Studio est le nom retenu par Yannick pour l’atelier littéraire relié au POC AutoNovel, appelé « photo novel » dans la dictée du renommage. Il vise les livres et nouvelles comme application connectée à Y-OS, **hors de son cœur**. Le parcours utilisateur précisément borné est : **lire l’existant ; fournir un nouveau thème ; aller jusqu’à un chapitre ; faire pause pour préserver les crédits**. Sources : [sélection HERMES](evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), messages `LF6aqtQJpX3LWjJpXseYXH`, `WaNFZp8Cf6v96FrEmB8MzN` et `87gq6P9u3gUXFDRtmNpAFD` ; [vision détaillée](docs/specs/01-vision-et-perimetre.md).

## Commencer ici

| Besoin | Document à lire |
|---|---|
| Reprendre sans relire la conversation d’origine | [Handoff : ordre de reprise et points d’arrêt](docs/handoffs/REPRISE-AGENT.md) |
| Connaître l’identité, le mandat et les frontières du dépôt | [PROJECT.md](PROJECT.md) |
| Savoir ce qu’un agent peut faire sans activation implicite | [AGENTS.md](AGENTS.md) |
| Voir les acquis, lacunes, priorités et recettes proposées | [État et backlog](docs/status/ETAT-ET-BACKLOG.md) |
| Comprendre l’origine et les limites des pièces | [Reçu d’acquisition](evidence/ACQUISITION-2026-12-07.md) et [règles des sources](evidence/sources/README.md) |

**Identité :** `NEW:writer-studio`, parent `YW-000100`, **aucun nouvel ID YW attribué**. `YWO-111` est un ticket historique, pas l’identité du projet ni une preuve de recette. `yj000018/writer-studio` est le dépôt public documentaire dédié ; l’autorité canonique de gouvernance et du runtime reste `yj000018/YOS`. Cette consolidation ne migre ni n’active le runtime. Voir [PROJECT.md](PROJECT.md) et le [registre historique](evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml), lignes originales L4065–L4078.

## Ce qui est vérifié, ce qui est seulement annoncé

| Dimension | État documentaire défendable | Ne pas en déduire |
|---|---|---|
| Sources | Sélections de messages traçables et 38 sources Git au SHA `551cab7bf59be2cc0f047c7647948fc3a64cb324` | Transcript intégral publié, tous les anciens disques ou tout AutoNovel acquis |
| Interfaces | Deux dialectes AutoNovel, un lecteur historique, une page portail à statut seul, code de barrières et tests récupérés | Backend complet, parité portail/Hub ou disponibilité actuelle |
| Prose | Deux Markdown littéraires complets et une prose embarquée dans le Python | Trois versions d’un même livre, roman complet ou génération dynamique démontrée |
| Démonstrateur | Texte **et notes QA codés en dur**, puis écritures et effets mémoire/ticket prévus | Appel LLM de rédaction, audit indépendant ou succès multi-chapitres |
| Tests | Sources des tests lues et analysées ; contrôles documentaires locaux décrits dans les analyses | PASS runtime actuel ; les tests HTTP dépendent d’un `server.py` absent du lot |
| Autorisation | Levée de quarantaine **documentaire**, GO runtime distinct exigé | Retrait autorisé des refus HTTP 503/409 ou des lanceurs en sortie 78 |

Références : [architecture retrouvée](docs/architecture/01-architecture-retrouvee.md), [contrats et tests](docs/architecture/02-interfaces-et-contrats.md), [essais et mesures statiques](docs/research/01-essais-et-resultats.md), [ledger de décision](evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), lignes originales L3–L17.

Les accords numériques historiques de décembre ne sont pas effacés : `gPEchpkit9uzV9gyapA8Kb` demande une progression après une proposition multi-chapitres et `Pf9Ug5WnWqpYyTu6QJicNA` sélectionne notamment le chapitre 2. Ils ne fournissent pas la preuve d’une déconsignation conforme, d’un budget accepté ou d’une réalisation. La sélection `LBGji6dzxp5f5mBrUQc8Gt` porte sur les options vocales 2/3, pas sur l’option chapitre 3. Le présent mandat reste exclusivement documentaire. Voir la [chronologie](docs/decisions/01-chronologie-et-decisions.md), §2.5, et les tensions WS-C11/WS-C22 du [registre historique](docs/history/01-alias-et-contradictions.md).

## Lire les textes réellement récupérés

| Pièce | Présence et identité | Volume documentaire, non score de qualité |
|---|---|---|
| [Untitled Novel / Chapter One: Temporal Notation](evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md) | Markdown complet, anglais, Ysolde/cartographie | 2 978 unités `split()` avec enveloppe ; 2 972 depuis le titre anglais |
| [Chapitre premier — Le temps des choses lentes](evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md) | Markdown complet, français, Lila, cinq sections | 1 793 unités avec titres ; 1 760 de prose hors titres |
| [L’Enfant et la Toile du Monde — source du démonstrateur](evidence/sources/yos/tools/writer_studio_engine.py) | Maïa ; prose uniquement embarquée comme `CHAPTER_1_TEXT`, lignes 36–64 ; **lire le source, ne pas importer ni exécuter** | 550 unités avec paratexte ; 495 de prose |

Les empreintes, méthodes et limites sont dans le [catalogue des livrables](docs/research/02-catalogue-des-livrables.md), §4. **Aucun de ces textes ne doit être renommé Whispers of the Willow / The House of Bells.** Le manuscrit Whispers de 2 842 mots, les deux chapitres « La Toile Invisible » / « Le Miroir d’Eau » de 3 130 mots et leur manifeste à dix chapitres restent **non récupérés**. La route générique `manuscrit.md` n’est pas une identité d’œuvre.

## Navigation du dossier détaillé

| Ensemble | Contenu |
|---|---|
| Spécifications | [01 — Vision et périmètre](docs/specs/01-vision-et-perimetre.md) ; [02 — Exigences fonctionnelles](docs/specs/02-exigences-fonctionnelles.md), matrice de 53 lignes ; [03 — Prompts et templates](docs/specs/03-prompts-et-templates.md) |
| Architecture | [01 — Architecture retrouvée](docs/architecture/01-architecture-retrouvee.md) ; [02 — Interfaces et contrats](docs/architecture/02-interfaces-et-contrats.md), observations séparées des contrats nouveaux proposés |
| Recherche et livrables | [01 — Essais et résultats](docs/research/01-essais-et-resultats.md), 13 ensembles d’essais ; [02 — Catalogue](docs/research/02-catalogue-des-livrables.md), 38 sources et pièces annoncées manquantes |
| Décisions et histoire | [Chronologie et décisions](docs/decisions/01-chronologie-et-decisions.md) ; [Alias et contradictions](docs/history/01-alias-et-contradictions.md), 22 tensions conservées |
| Templates | [Index de provenance](templates/README.md) ; [nouveau brief documentaire](templates/NOUVEAU-brief-de-reprise.md) ; [nouvelle fiche d’évaluation](templates/NOUVEAU-fiche-evaluation-revision.md) — **PROPOSÉS / NON ACCEPTÉS / NON HISTORIQUES** |
| Preuves | [Manifeste Git](evidence/sources/git-manifest.json) ; [couverture des conversations](evidence/sources/manus/coverage.json) ; [HERMES en Markdown](evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md) et [JSON](evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json) |

## Couverture exacte et limites

Le [reçu d’acquisition](evidence/ACQUISITION-2026-12-07.md) rapporte sept conversations acquises par pagination, 6 899 événements sur 38 pages et **183 messages retenus au total**, non 6 899 messages Writer publiés. HERMES représente 3 210 événements, 1 863 messages visibles et **179 messages retenus / 53 correspondances** après l’ajout de l’ordre de transfert `KTJF6sERVikUpDOQHwZn5Q`. Quatre messages viennent de la conversation auxiliaire ; les cinq autres sélections sont des pistes négatives. Le rapport d’essais distingue 151 groupes exacts HERMES après déduplication : les forks ne sont pas des essais supplémentaires.

**Note d’intégration :** certains passages des analyses vision/prompts conservent le comptage antérieur **178/52**. Le décompte à utiliser pour ce dossier intégré est celui de [coverage.json](evidence/sources/manus/coverage.json), **179/53**, corroboré par les analyses essais et chronologie. Les analyses et sources n’ont pas été réécrites pour masquer cette évolution.

Les sources Git sont 19 copies complètes, 18 extraits numérotés et un PNG. Les préfixes `L…` d’un extrait désignent les lignes **originales**, pas les lignes locales. Une extension `.json`, `.yaml` ou `.html` d’extrait ne rend pas son enveloppe documentaire exécutable. Les 38 empreintes ont été rapprochées du manifeste dans l’analyse des livrables ; cela ne certifie pas les affirmations historiques qu’elles contiennent.

Manquent notamment : backend Hub, amont génératif complet, prompts fournisseur et juges, seeds/bibles, reçus de run/coûts, QA indépendante, avant/après, exports EPUB/PDF/TEX, état actuel des processus/rollback et preuve native de clôture YWO-111. La [checklist des lacunes](docs/status/ETAT-ET-BACKLOG.md) indique les preuves nécessaires pour fermer chaque point, sans promesse de récupération totale.

## Frontière de sécurité

Ne pas lancer de moteur, de test produit ou de serveur ; ne pas ouvrir les HTML historiques comme application connectée ; ne pas appeler les URL des snapshots ; ne pas reprendre/signaler de processus ; ne pas retirer les barrières ; ne pas déployer ; ne pas générer/réviser un chapitre ; ne pas ingérer de certification mémoire ni clore de ticket ; ne pas committer/pousser sur la seule base de ce dossier. Le démonstrateur peut écraser les sorties partagées puis tenter mémoire et clôture YWO-111 : **ce n’est pas un test inoffensif**.

Le [plan de reprise](docs/handoffs/REPRISE-AGENT.md) sépare acquisition documentaire, arbitrages, qualification isolée proposée et éventuelle exécution future autorisée séparément. Les [tests d’acceptation proposés](docs/status/ETAT-ET-BACKLOG.md) sont **NOUVEAUX / NON ACCEPTÉS / NON EXÉCUTÉS** : leur présence ne vaut ni recette ni permission.

Ce dépôt étant public, ne pas y ajouter d’exports bruts privés, secrets, `.env`, cookies, tokens ou URL signées. Une absence de détection par motifs n’est pas une certification universelle ; toute nouvelle acquisition nécessitera une revue de publication adaptée.

## Contrôles documentaires reproductibles

```bash
python3 tools/check_docs.py
python3 tools/check_sources.py
```

Ces outils contrôlent les liens, contrats racine, motifs de secrets, URLs signées, empreintes et reçus de pagination. Ils ne contactent aucun fournisseur et n’importent aucun code Writer historique. Leur réussite n’est pas une recette du moteur de génération.
