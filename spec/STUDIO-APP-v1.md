# Writer Studio — l'application : vision et plan (v1)

> Statut : **vision de Yannick** (message du 2026-12-08 à 19:17, texte original en annexe, journal DY-46). Le plan A0–A4 est une proposition de l'assistant ; **A0 + A1 lancés** sur décision de Yannick (boutons « ⭐ Oui, A0 + A1 », vues « Classeur et liège », « Carte mentale », « Niveaux de détail », « Réglages », réponse reçue entre 19:19 et 19:21, journal DY-47).

## 1. Ce qui change

- Le livre est un **prétexte et un banc d'essai** : tout ce qui s'écrit aujourd'hui dans le chat (décisions, trames, textes) est un **brouillon**, un input. Quand le studio sera finalisé, on **reprendra tout à zéro** avec cet input, en revisitant chaque décision. Le but n'est pas d'écrire le livre maintenant, mais de faire le meilleur studio pour l'écrire ensuite parfaitement.
- Aujourd'hui : un dialogue maïeutique par questions, dans le chat. Demain : une **vraie application web**.
- Le studio est **auto-apprenant** : quand l'auteur dit « c'est difficile de faire ceci », « il me manque cette fonction », on l'ajoute, et on la teste sur Ludivine (repris à zéro, ou un seul chapitre).

## 2. Ce que l'application doit permettre (mots de Yannick, reformulés)

1. **Voir l'ensemble** de l'œuvre, et **chaque niveau de détail**, de la vision au texte.
2. Voir l'**ossature**, sous forme de **carte mentale** ou à la manière de **Scrivener** (classeur, tableau de liège, plan).
3. **Régler les paramètres** (style, tension, rythme…) à chaque niveau.
4. Dire **ce qui manque** depuis l'application même, pour que la fonction soit ajoutée.
5. Des outils d'édition rapide, par exemple les **synonymes**.

## 3. Ce qui existe déjà et sera repris (proposition)

Les outils construits aujourd'hui sont le **moteur** de l'application ; leurs pages sont des prototypes de ses vues :

| Vue de l'application | Moteur existant |
|---|---|
| Vue d'ensemble, zoom par niveau | carte maîtresse (`canon_master.py`) |
| Graphe et propagation | carte du canon (`canon_map.py`) |
| Ossature, colonne, Matrix | `canon_outline.py` |
| Mapping du credo | `canon_mapping.py` |
| Courbes du livre | `canon_courbes.py` |
| Carnet et ordre du jour | `canon_carnet.py` |
| Réglages de style | Atelier de style (prototype), réglages hérités (`canon_critiques.py`) |
| Contrôles, critiques, liaison, fidélité | `canon_check.py` (C1–C16), `canon_liaison.py`, `canon_fidelite.py` |

## 4. Plan proposé, par étapes

- **A0 — Coquille** : une application d'une page qui charge un instantané du canon (export JSON produit par un nouvel outil `canon_export.py`) et réunit les vues existantes sous une navigation unique ; vue classeur et liège à la Scrivener, carte mentale ; lecture seule.
- **A1 — Boucle d'apprentissage** : un bouton « Il me manque… » dans chaque vue ; la demande est gardée avec la vue et l'élément concernés ; l'assistant la lit, l'ajoute au journal des manques et la construit.
- **A2 — Réglages et propositions** : curseurs dans l'application ; une modification devient une **proposition** (jamais une validation silencieuse) que l'assistant verse au canon, avec source datée.
- **A3 — Édition** : éditeur de bloc, synonymes, réécriture guidée par le profil de style, avec comparaison de variantes.
- **A4 — Application autonome** : dépôt applicatif à part, synchronisation Git directe.

## 4 bis. Réalisation A0 + A1 (2026-12-08)

- `tools/canon_export.py` : instantané JSON du canon (nœuds, sections, marches, carte maîtresse, ordre du jour, courbes, réglages effectifs).
- `tools/canon_app.py` : l'application d'une page, qui embarque l'export. Vues : **Classeur** (arbre de l'œuvre, liège de fiches ou document), **Carte mentale** (arbre radial, couleur = statut, déplacement et zoom), **Niveaux** (un chapitre, marches 2 à 6 côte à côte, variantes comprises), **Réglages** (12 curseurs, valeur héritée et son origine, proposition), **Ordre du jour** (Coach et carnet).
- **A1** : bouton « Il me manque… » dans chaque vue ; la demande (vue, élément, texte, date) est gardée dans la base de la page (collection `manques`) ; les réglages proposés vont dans `propositions`. L'assistant les lit, les verse au journal des manques ou au canon, à valider.
- **A3 (premier jet)** : vue **Éditeur** — un bloc (texte ou storyboard) ; **synonymes** du mot sélectionné et **réécriture** selon le profil effectif, par Claude depuis la page (capacité `sample`), avec avant / après ; **variantes** de la séance côte à côte ; **rapports en marge** (profil effectif, échos, fidélité au storyboard, notes des Critiques) ; « Proposer la version en cours » l'envoie dans `propositions`, jamais au canon directement (décision DY-49 : synonymes, réécriture, variantes, rapports en marge).
- **A2 (boîte d'arrivée)** : `tools/canon_inbox.py` verse dans le canon ce que l'application a envoyé : un réglage proposé devient un nœud `settings` proposé ; une version proposée depuis l'éditeur devient une **variante proposée** du bloc visé (même unité, même marche, même `ws_variant_group`) ; une demande « Il me manque… » devient une ligne du journal des manques. Tout arrive en `proposed`, avec la date d'envoi comme source ; l'ordre du jour du Coach les présente ensuite à valider. L'assistant lit la base **à chaque séance** (DY-50), verse, puis marque les envois « versé ».
- **Maïeute dans l'application** (DY-51, demande de Yannick du 2026-12-08 à 20:45 : « tu fais aussi l'interface dans l'app avec les questions, comme tu proposais ») : onglet **Maïeute** — les sections encore ouvertes du canon, et trois questions de Claude sur un nœud choisi, chacune avec 2 ou 3 options, la recommandation marquée ⭐, ou une réponse libre. Chaque réponse est gardée avec la question, les options et l'heure (collection `reponses`) ; `canon_inbox.py` la verse : la section visée est remplie avec le choix, la source est citée et datée, la version monte ; une réponse sans section va au carnet.
- Limite : l'application lit un instantané ; elle se régénère après chaque changement du canon (A4 : synchronisation directe).
- **Publication sur Vercel** (DY-53, demande de Yannick du 2026-12-08 à 21:42 : « Deploy app.on vercel ») : `canon_app.py --web yj000018/writer-studio` écrit `web/index.html`, que Vercel sert sans build (`vercel.json`). Dans cette version publique, les vues se lisent ; Claude (Maïeute, synonymes, réécriture) est absent ; chaque envoi (« Il me manque… », proposition, réponse) prépare une **issue GitHub** pré-remplie (titre « [app] … », bloc JSON après `<!-- ws-app -->`) que Yannick valide lui-même. La tâche du soir relit ses seules issues (`tools/canon_issues.py`, le dépôt est public), les verse par `canon_inbox.py` dans une PR qui les ferme à la fusion. La copie de travail complète reste l'artefact claude.ai. Adresse publique : https://writer-studio-theta.vercel.app/ (déployée le 2026-12-08, vérifiée : page identique à `web/index.html`, envoi d'essai simulé sans erreur).
- **Maïeute en chaîne** (DY-54) : après l'envoi de réponses, la Maïeute enchaîne d'elle-même les trois questions suivantes sur le même nœud (case « Enchaîner », cochée par défaut), en tenant compte des réponses de la séance, pas encore versées au canon : elle ne les repose pas et ne les contredit pas. Les questions laissées sans réponse sont remplacées par la nouvelle série. Un **fil de la séance** liste les questions et réponses données. Demande Claude : absente de la version Vercel. **Pause et nœud suivant** (DY-55) : après trois séries d'affilée (9 questions), la Maïeute demande « On continue ? » au lieu d'enchaîner. Quand elle n'a plus rien d'utile à demander sur un nœud, elle propose le suivant (d'abord l'ordre du jour : à valider, à choisir, à poser ; puis les sections encore ouvertes), et Yannick confirme.

**Vue « Lire »** (bouton « Chapitre à lire dans l'app », 2026-12-10, DY-66) : un onglet qui montre le texte validé de chaque chapitre, assemblé par `tools/canon_chapitre.py` (exergue, blocs dans l'ordre, marche 6 sinon marche 5 signalée). Propositions et variantes non choisies restent dehors. Lecture seule ; le choix du chapitre se fait dans une liste.

## 5. Contraintes gardées

Le canon reste en Markdown dans Git ; l'application **reflète et propose**, l'auteur valide (T01, validation par exception) ; aucune prose n'est validée en douce ; aucun secret dans un dépôt public.

## Annexe — Texte original

Message de Yannick, session `session_01FjaTHV2aZ8zrejhUzuSss3`, 2026-12-08 à 19:17 (heure de Zurich), dicté, reproduit tel quel :

> « OK, là, on est en train de créer le livre par, série de questions successives et on crée le studio en même temps. L'idée est vraiment plus d'utiliser le livre comme un prétexte, un test pour développer le studio de la façon la plus performante possible. Mon idée est que tout ce qu'on écrit ici sera repris comme un brouillon, comme un input, pour refaire tout à partir de zéro avec cet input. Donc, je ne cherche pas à écrire le livre pour l'instant, mais juste vraiment à faire le meilleur studio pour l'écrire ensuite parfaitement. On réutilisera toutes les décisions, ou en partie, mais avec le nouveau studio, quand il sera finalisé, on pourra revisiter tous ces points. Aujourd'hui, on le fait par questions style chat maïotique comme ça. Demain, le studio, c'est vraiment une web app qui me permet de voir l'ensemble, voir l'ossature, voir sous un format mind map ou sous les formats de Scrivener, de pouvoir voir les différents niveaux de détail. Etc. C'est une vraie app qui me permet de régler les paramètres, etc. Et l'appel même est auto-apprenant, dans le sens où je peux dire, je trouve difficile de faire ceci dans l'app, il me manque cette fonctionnalité, et on la rajoute. Et on la teste sur Divine, qu'on reprend à zéro, ou on reprend juste un chapitre, ou on rajoute une fonction qui permet d'éditer rapidement, pour trouver des synonymes, ou que sais-je. »

Lecture : « l'appel même » = « l'app elle-même » ; « Divine » = Ludivine (« Ludivine & les Divines »).
