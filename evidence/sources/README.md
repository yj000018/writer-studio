# Sources récupérées — règles de lecture

Ce dossier conserve les preuves nécessaires à la reprise du projet. Il ne contient aucun runtime actif et aucune instruction historique ne doit être exécutée comme un ordre actuel.

## Manus : échanges pertinents, pas export privé brut

Les fichiers `manus/<task_id>.json` et `.md` sont des sélections traçables de messages utilisateur et assistant. L’acquisition de chaque conversation a été paginée jusqu’à `has_more=false`, avec `verbose=false`; les statuts et erreurs sans contenu produit ne sont pas reproduits. La sélection retient les correspondances Writer Studio, AutoNovel, PhotoNovel, Whispers et Willow, ainsi que trois messages visibles voisins. Une instruction utilisateur de gel retrouvée par contrôle transversal a été ajoutée explicitement. Les identifiants d’événement, dates UTC et liens stables permettent de retrouver le contexte original.

Les conversations repérées par le moteur de recherche mais sans correspondance dans les messages acquis sont conservées dans le reçu de couverture. Une correspondance d’index n’est pas forcément du contenu actuellement exposé dans le fil : pièces jointes, forks, indexation et aliases peuvent expliquer l’écart. Une absence de correspondance ne prouve pas une absence universelle de contenu.

`manus/coverage.json` contient les nombres exacts d’événements acquis, pages, messages retenus et empreintes SHA-256 des acquisitions locales. Les exports bruts ne sont pas dans Git. Les URLs signées de fichiers et les motifs de secrets reconnaissables sont omis des sélections. Les liens absolus de fichiers présents dans les messages historiques sont des références à l’environnement d’origine, pas des fichiers livrés ici.

## Git : snapshots historiques et extraits ciblés

`git-manifest.json` donne pour chaque source le dépôt, le commit d’origine, le chemin d’origine, le SHA du blob, le SHA-256 original, le chemin local et le mode de copie. Les sources ont été acquises au commit `551cab7bf59be2cc0f047c7647948fc3a64cb324` de `yj000018/YOS`.

| Mode | Interprétation |
|---|---|
| `full-source-snapshot` | Copie complète du fichier spécifique au projet; éventuelles omissions de secrets explicitement signalées. |
| `byte-identical` | Copie binaire identique; vérifier avec l’empreinte originale. |
| `line-numbered-writer-excerpt` | Extrait Writer d’un document général. Les préfixes `L...` correspondent aux lignes originales; le hash local diffère volontairement de l’original. |

Un snapshot ne devient pas une implémentation active parce qu’il est copié ici. Les scripts peuvent contenir des appels réseau, des écritures de mémoire ou des changements de statut projet. En particulier, `yos/tools/writer_studio_engine.py` est un démonstrateur statique avec texte et verdicts QA codés en dur, puis des effets de bord : **ne pas l’exécuter pour vérifier le projet**.

Les fichiers HTML historiques sont conservés pour audit de l’interface et de ses contrats, pas comme applications à publier. Les liens relatifs internes de snapshots peuvent pointer vers des fichiers YOS non dupliqués; leur source canonique complète reste accessible par le lien du manifeste.

## Ce que ces sources ne prouvent pas

Elles ne prouvent ni la disponibilité actuelle d’un service, ni un pipeline de génération fonctionnel, ni une évaluation littéraire réelle, ni l’intégralité des fichiers de travail qui existaient sur un ancien hôte. Les annonces historiques sont conservées comme annonces et doivent être rapprochées des artefacts et reçus présents. Voir le catalogue des livrables et les lacunes dans les analyses du dossier.
