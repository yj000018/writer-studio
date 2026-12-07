# Reçu d’acquisition — 7 décembre 2026

## Mandat et portée

Yannick a demandé dans [la session Ludivine](https://manus.im/app/xhrCWHJhHgXvcT9doXxKnz) de créer un dépôt Writer Studio et d’y rapatrier une synthèse très détaillée et structurée de tout ce qui a été dit, avec specs, essais, templates, livrables et sources. Il a précisé le 7 décembre 2026 à 22:37 Europe/Paris : « On est en public, le dépôt ». La visibilité du dépôt a été changée en PUBLIC et vérifiée via GitHub. Cette décision remplace le choix privé par défaut de la création initiale.

Le présent reçu atteste une consolidation documentaire. Aucun moteur Writer, modèle fournisseur, processus de génération, endpoint de modification, service de déploiement ou outil de changement de statut projet n’a été lancé pour cette récupération.

## Acquisition Manus

Sept conversations acquises intégralement par pagination, **6 899 événements sur 38 pages**, dont **183 messages visibles pertinents et contextuels retenus**. Les événements d’activité ne sont pas des messages produit. La couverture machine exacte et les empreintes locales sont dans [sources/manus/coverage.json](sources/manus/coverage.json).

| Conversation | Événements acquis | Correspondances directes retenues | Rôle dans la récupération |
|---|---:|---:|---|
| HERMES YOS — `ZUU5AMMznXF4YKNXbsc572` | 3 210 | 53 | Source principale : AutoNovel, renommage, thème, pause et annonces d’essais; une instruction de gel ajoutée au contrôle transversal. |
| Continuer HERMES — `FcFK8GJLnNsBPAZS5vCvpF` | 1 322 | 0 | Continuation citée dans Git; piste négative pour les alias recherchés dans les messages exposés. |
| AI Profit Boardroom — `HafrgZRYXoSZNHpbc6xnyV` | 1 533 | 1 | Positionnement des Studios et lien avec Avatar Studio. |
| Goldie transcripts — `KWYwsH9aCbTvLX4HMZDpwC` | 293 | 0 | Résultat d’index sans correspondance textuelle retrouvée. |
| Goldie prompts — `mVr8bTfFsuaB8eQMnm8hEQ` | 266 | 0 | Résultat d’index sans correspondance textuelle retrouvée. |
| Remotion Bonjour Soleil — `x9AiFeihk37mJojhvT7zRg` | 172 | 0 | Résultat d’index sans correspondance textuelle retrouvée. |
| Y-OS Architecture — `gzXUzRrnbFy6tiq5qbVwut` | 103 | 0 | Résultat d’index sans correspondance textuelle retrouvée. |

Les recherches globales ont utilisé Writer Studio, AutoNovel et PhotoNovel; une requête Writer Studio avec le filtre technique d’archives n’a retourné aucune conversation. Le mot ARCHIVE dans un titre n’est pas le même état que `is_archived=true`. La présente session est aussi un résultat de recherche, mais n’a pas été réexportée récursivement dans son propre dossier de sources.

Les noms et titres ci-dessus sont des preuves de couverture, pas un nouveau portefeuille de projets. L’unique registre de projets demeure le PPM canonique YOS.

## Sources Git

**38 sources ciblées** acquises dans `yj000018/YOS`, commit `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Le [manifeste](sources/git-manifest.json) contient les chemins et empreintes. Les fichiers spécifiques au Writer sont copiés entièrement; les documents transversaux ne sont rapatriés que sous forme d’extraits pertinents avec lignes originales. Aucun code de ces sources n’a été exécuté.

L’arbre complet du dépôt a été vérifié non tronqué lors du relevé. Les précurseurs AutoNovel présents dans `new-to-be-merged` correspondent aux copies déjà rapatriées dans YOS; une fusion générale supplémentaire n’a pas été effectuée, car elle réintroduirait des versions anciennes.

## Artefacts et pièces jointes

Les listes de fichiers de HERMES et de sa continuation ont été consultées. Elles exposent surtout captures d’infrastructure, scripts et rapports d’exploitation. Aucun manuscrit Writer évident n’y a été trouvé par nom. Aucun fichier attaché directement à un message mentionnant AutoNovel/Writer n’a été exposé par l’API de messages. Les véritables textes rapatriés proviennent ici des blobs Git : manuscrit AutoNovel, chapitre nature et texte embarqué dans le démonstrateur Python. Les captures sans rapport n’ont pas été téléchargées en bloc.

Un inventaire de fichiers peut être paginé; la lecture de première page avec limite 200 ne permet pas d’affirmer qu’un fichier ancien inexposé n’existe pas ailleurs. Le catalogue détaillé des livrables doit donc conserver les éléments référencés mais non acquis, au lieu de les déclarer présents.

## Contrôles et limites

Les URL signées et motifs de secrets reconnaissables ont été recherchés dans le corpus préparé. Aucun export brut, token, mot de passe, cookie ou fichier d’environnement n’est destiné au dépôt public. Un scan de motifs ne constitue pas une certification universelle d’absence de données sensibles.

La récupération couvre les conversations identifiées et les chemins Git ciblés, pas toutes les conversations Manus et tous les anciens disques. L’audit transversal demandé par Yannick est une phase ultérieure distincte. Un intitulé de fichier, une annonce « validé » ou un compteur de mots historique ne suffit pas à prouver un runtime, une recette ou un manuscrit complet.
