# Benchmark — logiciels d'écriture : ce que le Writer Studio reprend, ce qu'il fait mieux

> Statut : **ajouts ⭐ validés par Yannick le 2026-12-08** (réponse reçue entre 12:35 et 13:32 : boutons « ⭐ OK, tous les ⭐ », « ⭐ Oui, dans l'ossature », « ⭐ Oui, fusionner ») ; le reste du document reste une analyse `IA`. Demande de Yannick du 2026-12-08 (12:30) : vérifier qu'on a repris le meilleur de Sudowrite, l'analyser sinon, et identifier d'autres plateformes dont s'inspirer, pour faire nettement mieux sans réinventer la roue.
> Recherche faite le 2026-12-08 sur les pages officielles et des revues publiques (liens en fin de document). Les fonctions évoluent vite : chaque ligne est un instantané à cette date.

## 0. Constat de départ

Aucune analyse de Sudowrite n'a été trouvée. Recherches faites le 2026-12-08 vers 12:31 (heure de Zurich), par l'assistant :

| Périmètre | Méthode | Résultat |
|---|---|---|
| Dépôts `yj000018/writer-studio` et `yj000018/LUDIVINE` (copies locales à jour) | `grep -ril "sudo.\?write"` sur tout l'arbre | aucune occurrence |
| Conversations Claude accessibles à l'assistant (hors projets) | recherche plein texte « Sudowrite » | aucune conversation sur Sudowrite (5 résultats sans rapport) |
| Notion de Yannick | recherche « Sudowrite » | une page de finances personnelles qui liste un abonnement Sudowrite (non détaillée ici, dépôt public) et des copies archivées d'une ancienne conversation ChatGPT sur des cours gratuits de Sudowrite ; aucune analyse des fonctions |

Limites : les conversations rangées dans des projets Claude, les autres outils (ChatGPT, Manus) et les fichiers locaux de Yannick n'ont pas été fouillés. L'absence est donc établie pour ces trois périmètres seulement. Les bonnes idées de Sudowrite n'avaient pas été reprises de façon systématique dans le Writer Studio : ce document comble ce manque.

## 1. Outils analysés

| Outil | Ce qu'il fait le mieux | Ce qu'on reprend (→ élément du studio) | Ce qu'on laisse |
|---|---|---|---|
| **Sudowrite** | Story Bible en couches qui s'engendrent (idées brutes → synopsis → genre et style → personnages → monde → plan → scènes → brouillon) ; outils de prose (Write, Rewrite, Describe aux cinq sens, Expand) ; Canvas avec 4 gabarits d'arc ; Chat qui voit la Bible et propose un plan en plusieurs étapes avant d'agir ; Feedback en marge par type (cohérence, crédibilité, rythme, clarté, originalité…) ; Beta Read par trois lecteurs simulés ; dossier de série ; exemples de style | ⭐ La chaîne en couches = déjà notre L0→L7, mais **avec validation de l'auteur à chaque couche** · ⭐ Feedback typé en marge → **Critiques** avec grilles nommées · ⭐ Lecteurs simulés → panel du pack fiction §2.5 · ⭐ « Plan proposé avant d'agir » → RunRequest borné · Describe aux cinq sens → section *Sensations* des lieux · Exemples de style → `exemplar` (diapason) · Dossier de série → canon partagé de la pentalogie | Génération libre sans canon validé ; crédits opaques ; « tout générer » d'un idée floue |
| **Novelcrafter** | Codex (wiki) avec **mentions automatiques**, alias, **progressions** (comment une entrée change au fil du récit), relations, contrôle de ce que voit l'IA ; Grid, **Matrix** (vue tableur de toute l'œuvre), Outline ; **scene beats** pour diriger la scène ; **prévisualisation exacte du prompt** ; exclure une scène de l'IA ; heatmap des apparitions ; personnages par scène ; extraction depuis le chat | ⭐ **Progressions** → évolution d'un personnage ou d'un visage livre par livre · ⭐ **Mentions + heatmap** → index des apparitions de la Bible, en vue graphique · ⭐ **Matrix** → vue « colonne » étendue (unités × visages × lieux × credo) · ⭐ **Prévisualisation du contexte** → le canon pack montré à l'auteur avant tout run · Scene beats → nœuds `beat` (L5) · Exclure de l'IA → marqueur sur un nœud · Extraction depuis le chat → la Maïeute range ses réponses dans des nœuds proposés | Codex sans statut de validation ni provenance |
| **Fictionary** | Édition structurelle : chaque scène évaluée sur **38 éléments** (personnage, intrigue, décor) ; graphes d'**arc de l'histoire**, d'arc des personnages, rythme, point de vue, équilibre action / réaction | ⭐ **Fiche d'évaluation de scène** à éléments nommés → contrôle des Critiques au niveau L5–L6 · ⭐ **Courbe de l'arc** générée → vue de l'ossature · Équilibre des fonctions de scène → règles de variation (rythmes) | Saisie manuelle des 38 éléments : chez nous, le Gardien les pré-remplit, l'auteur valide |
| **Dramatica / Subtxt / Narrova** | Le **Storyform** : l'argument profond sous l'histoire, défini avant toute prose ; l'IA reste dans les bornes de cet argument ; questionnaire guidé (Story Expert) ; registre des décisions de développement ; protocole d'échange du contexte narratif entre outils | ⭐ **L'argument avant la prose** = déjà notre méta-dilemme (L1-01) et notre credo (L0-08) : on le rend **contrôlable** (chaque unité dit quelle part de l'argument elle sert) · Questionnaire guidé → confirme le modèle maïeutique · Registre des décisions → notre journal DY et les sources des nœuds · Protocole d'échange → à étudier pour exporter le canon vers d'autres outils | La théorie Dramatica complète (jargon lourd, pas adaptée à une fiction initiatique) |
| **Plottr** | Timeline visuelle (lignes = intrigues ou POV, colonnes = scènes) ; **bibliothèque de gabarits d'arc** (dizaines : voyage du héros, cercle de l'histoire, 3 actes, mystère…) ; **bible de série** avec une timeline par livre **et** une pour toute la série ; plan généré depuis la timeline ; gabarits de fiches personnage | ⭐ **Bibliothèque d'arcs** → `ws_arc` déclaré par livre (initiatique-12 n'est qu'un gabarit parmi d'autres) · ⭐ **Vue série + vue livre** → colonne de la pentalogie et colonne de chaque livre · Plan généré depuis la timeline → `canon_outline.py` | Pas de lien avec la prose ni avec l'IA |
| **Campfire** | Modules à la carte (personnages, lieux, cartes, timeline, arcs, **relations et arbres**, encyclopédie, cultures, objets, systèmes…) ; publication et app de lecture | ⭐ **Graphe des relations** entre personnages et visages → vue générée · Modules à la carte → nos types de nœuds activés par pack · App de lecture → piste pour la communauté et les livres audio illustrés (L7) | Modules de monde très SFF (langues, magie) hors besoin |
| **Aeon Timeline** | Distinction **ordre chronologique / ordre du récit** ; événements de l'arrière-histoire ; calcul des âges et durées ; arcs et fils colorés ; synchronisation avec Scrivener et Ulysses | ⭐ **Chronologie ≠ ordre du récit** → champ « moment » des unités (une seule année, Noël → Noël) · Âges et durées → contrôle de cohérence (le petit a 5 ans, jamais dit) · Arrière-histoire → nœuds hors récit marqués | Outil séparé, pas de canon |
| **Scrivener** | Classeur (binder), tableau de liège, plan, **collections** (regroupements sans déplacer), **snapshots** avec comparaison, **compilation** vers EPUB / PDF / Word | Classeur et liège → nos vues générées depuis Git · Collections → vues filtrées (« toutes les scènes du petit ») · Snapshots → Git le fait déjà, avec historique complet · ⭐ **Compilation** → exports L7 (Markdown, PDF, EPUB) | Fichier propriétaire, pas d'IA, pas de canon |

## 2. Où le Writer Studio est nettement meilleur

Aucun de ces outils ne fait les cinq choses suivantes ensemble ; c'est notre différence :

1. **Top-down validé** : chaque couche (vision → arc → ossature → storyboard → texte) n'existe qu'une fois **validée par l'auteur**, avec ses mots cités et datés. Ailleurs, la Bible est un brouillon que l'IA remplit.
2. **Maïeutique** : l'IA pose les questions et range les réponses ; elle ne remplit pas les trous à la place de l'auteur.
3. **Propagation et revalidation** : changer une décision marque ce qui en dépend, et le Gardien trie ce qui mérite vraiment d'être revu.
4. **Provenance et Git** : tout est en Markdown versionné, lisible sans le logiciel, sans enfermement.
5. **Multimodal dès la conception** : texte, illustration et voix conçus ensemble (L0-09), jusqu'aux livres audio illustrés.

## 3. Ajouts proposés à la Plateforme v1

| Priorité | Ajout | Source d'inspiration | Où dans la Plateforme |
|---|---|---|---|
| ⭐ 1 | **Progressions** : section « Évolution » découpée par livre, et vue de l'évolution d'un personnage ou d'un visage | Novelcrafter | Gabarits personnage / visage (étape 1, à étendre) |
| ⭐ 2 | **Bibliothèque d'arcs** déclarée par livre (`ws_arc`) : initiatique-12, voyage du héros, cercle de l'histoire, arc d'essai | Plottr, Sudowrite Canvas | Ossature (étape 3) |
| ⭐ 3 | **Matrix** : vue tableau unités × visages × lieux × motifs × credo, pour la pentalogie et pour chaque livre | Novelcrafter, Plottr | Ossature (étape 3) |
| ⭐ 4 | **Heatmap des apparitions** et **graphe des relations** | Novelcrafter, Campfire | Bible (étape 2, à étendre) |
| ⭐ 5 | **Fiche d'évaluation de scène** à éléments nommés et **courbe de l'arc** | Fictionary | Rythmes et tons (étape 4), Critiques |
| 6 | **Feedback typé en marge** et **lecteurs simulés** (émotion, structure, crédibilité) | Sudowrite Feedback / Beta Read | Critiques (après la plateforme) |
| 7 | **Prévisualisation du contexte** envoyé au modèle, et marqueur « exclu de l'IA » | Novelcrafter | Canon pack, exécution bornée |
| 8 | **Chronologie vs ordre du récit**, âges et durées | Aeon Timeline | Ossature (champ « moment ») |
| 9 | **Compilation** vers PDF / EPUB | Scrivener | L7 |
| 10 | **Échange du canon** avec d'autres outils (protocole de contexte narratif) | Dramatica NCP | À étudier |

## 4. Deuxième vague : fonctions à adapter à l'approche IA et top-down

> Demande de Yannick du 2026-12-08 (16:02, texte original dans ARCHITECTURE-v1, annexe A) : identifier plus de fonctions à adapter à notre approche IA et top-down. Recherche du 2026-12-08 ; les 5 ajouts ⭐ sont **validés** le 2026-12-08 (bouton « ⭐ OK, tous les ⭐ », DY-33) ; le reste du tableau est une analyse de l'assistant.

| Source | Ce qu'elle montre | Ce qu'on en tire (proposition) | Marche (ARCHITECTURE-v1 §2) |
|---|---|---|---|
| **Dramatron** (DeepMind, 2022) | Génération **hiérarchique** par chaînage de prompts : une phrase-pitch, puis titre, personnages, scènes avec lieux et battements, descriptions de lieux, dialogues ; l'auteur peut intervenir, régénérer ou éditer à chaque étape et remonter dans la hiérarchie | ⭐ Chaque marche peut proposer **plusieurs variantes** que l'auteur compare, édite ou relance avant de valider ; remonter d'une marche reste toujours possible | 2 à 6 |
| **DOC** (Yang, Klein et al., ACL 2023) | Un **plan détaillé** hiérarchique, généré avant la rédaction, déplace l'effort créatif vers la planification ; un contrôleur vérifie que chaque passage respecte son élément de plan | ⭐ **Fidélité au storyboard** : à la marche 5 et 6, chaque paragraphe renvoie à son bloc de storyboard, et un contrôle signale un bloc oublié ou trahi | 4 → 5, 6 |
| **Agents' Room** (DeepMind, ICLR 2025) | Agents de **planification** (conflit, personnages, décor, intrigue) et agents d'**écriture** (exposition, montée, chute…), coordonnés par un orchestrateur autour d'un **brouillon partagé** | ⭐ Nos rôles (Maïeute, Gardien, Générateur, Critiques) écrivent dans un **carnet de travail partagé** par marche, chaque contribution colorée par son rôle ; l'auteur ne voit que la synthèse à valider | toutes |
| **ProWritingAid** | Plus de 25 rapports : **échos** (mots répétés de près), répétitions, phrases « collantes », longueur des phrases, rythme (longueur des paragraphes, part de dialogue), cohérence | ⭐ **Rapports de liaison** pour B6 : échos et répétitions à l'échelle du chapitre **et** du livre ; courbe de longueur des phrases rapportée au curseur « Dépouillement » | 5, 6 |
| **Marlowe** (Authors AI) | IA **analytique, non générative** : graphes d'arc narratif et de rythme sur tout le manuscrit, battements, comparaison à un corpus | ⭐ **Courbes du livre** pour B2 et B5 (tension, rythme, présence du credo) tracées dès la marche 3 sur le synopsis, puis comparées à chaque marche | 3 à 6 |
| Sudowrite (vague 1) | Bible en couches qui s'engendrent | Porte de marche : rien ne descend sans version validée (déjà notre règle, ARCHITECTURE-v1 §2.1) | toutes |

Limites signalées : Dramatron note lui-même que la descente stricte ne convient pas à tous les auteurs (certains l'emploient surtout pour explorer) ; d'où la remontée toujours permise. Les résultats chiffrés de DOC portent sur des histoires générées automatiquement, pas sur une co-écriture.

## Sources

- Sudowrite — fonctionnement : https://sudowrite.com/blog/how-sudowrite-works/ ; Chat et Feedback : https://feedback.sudowrite.com/changelog/your-personal-writing-partner-has-arrived ; Story Bible : https://sudowrite.com/blog/story-bible-template/
- Novelcrafter — fonctions : https://novelcrafter.com/features
- Fictionary — 38 éléments : https://fictionary.co/learn/story-elements/ ; visualisations : https://fictionary.co/journal/the-ultimate-writer-app-storyteller-is-a-must-have-for-authors
- Dramatica / Subtxt : https://dramatica.com/writers ; https://platform.dramatica.com/docs/get-started/platform
- Plottr : https://plottr.com/ ; https://plottr.com/features/
- Campfire : https://reedsy.com/blog/campfire-write-review/
- Aeon Timeline : https://aeontimeline.com/solutions/storylines-subplots ; https://listicler.com/tools/aeon-timeline
- Scrivener : https://zapier.com/blog/how-to-use-scrivener/
- Dramatron : https://arxiv.org/abs/2209.14958 ; https://github.com/google-deepmind/dramatron
- DOC : https://aclanthology.org/2023.acl-long.190 ; https://arxiv.org/abs/2212.10077
- Agents' Room : https://arxiv.org/abs/2410.02603
- ProWritingAid : https://prowritingaid.com/art/361/What-are-the-25-ProWritingAid-Reports.aspx ; https://prowritingaid.com/find-repeated-duplicate-phrases
- Marlowe (Authors AI) : https://authors.ai/marlowe/ ; https://janefriedman.com/authors-a-i-a-new-service-that-will-analyze-your-novel-in-minutes/
