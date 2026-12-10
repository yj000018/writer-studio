# STUDIO-APP v2 : revue d'architecture et nouvelle web app

> Statut : **validée par Yannick le 2026-12-10** (boutons « ⭐ Validées, on construit » pour les maquettes, « ⭐ Oui, fusionner » pour cette spécification, « ⭐ Oui, pour web/ » pour le build Vercel ; réponses reçues vers 22:10 ; journal DY-70). Ce qui suit était la proposition de l'assistant. Demande de Yannick du 2026-12-10 à 17:20 : « Revois entièrement le look UI, UX de notre site maintenant pour en faire une vraie web app avec une interface très propre, beaucoup plus utilisable maintenant qu'on a la mécanique de base. Prends le temps de faire une revue architecturale et de designer quelque chose d'extrêmement ergonomique, vraiment une app top of the edge qui prend le meilleur des autres apps et SaaS dont on s'inspire pour être extrêmement efficace à la création et modification de livres, quels qu'ils soient. » Choix de Yannick (boutons, 2026-12-10) : « ⭐ Vraie app (Vite + React) » ; parcours prioritaires « Écrire un bloc », « Piloter l'œuvre » et « Maïeute sur mobile » ; « ⭐ Revue + maquette d'abord » (journal DY-69). Maquettes cliquables : artefact « Writer Studio v2 — maquettes » (claude.ai, privé).

## 1. Ce qu'on a aujourd'hui (constat)

| Point | État | Conséquence |
|---|---|---|
| Code | Une page unique produite par `tools/canon_app.py` (63 Ko de gabarit Python, HTML, CSS et JS mêlés ; page de 205 Ko avec le canon embarqué) | Chaque ajout grossit un seul fichier ; pas de composants réutilisables ; revues Codex difficiles (bugs d'état à répétition : #30, #33, #46) |
| Navigation | 8 onglets à plat (Classeur, Carte, Niveaux, Éditeur, Lire, Réglages, Ordre du jour, Maïeute), sans adresse propre | On ne peut pas partager « le bloc 2 du chapitre 1 » ; changer d'onglet perd le contexte |
| État | Variables globales (`cur`, `edId`, `rdId`, `scope`, `maiTarget`…) | Le contexte d'un envoi dépend de l'onglet (bug « Il me manque… » de #46) |
| Données | Le canon entier est injecté dans la page à chaque séance | Bon pour l'hors-ligne ; aucun contrat de données versionné entre l'export et l'interface |
| Envois | Deux voies branchées à la main : base de l'artefact claude.ai, ou issues GitHub préremplies sur Vercel | Logique d'envoi dupliquée dans les vues |
| IA | `window.claude` appelé directement depuis les vues (Maïeute, Éditeur) | Rien de testable ; aucune IA sur Vercel |
| Mobile | Pensé pour l'ordinateur ; onglets qui débordent sur téléphone | La Maïeute, qu'on utilise surtout sur téléphone, est la moins confortable |
| Tests | Auto-test Python sur le contenu de la page générée (chaînes) | Pas de test du comportement de l'interface |

Ce qui marche et qu'on garde : le canon en Markdown dans Git comme seule source ; l'export `canon_export.py` ; la Maïeute en chaîne (pause toutes les 3 séries, nœud suivant) ; la boîte d'arrivée (`canon_inbox.py`, dédoublonnage M-08) ; la règle « l'app propose, seul l'auteur valide » ; le chapitre à lire et le PDF par outil.

## 2. Principes de l'interface (ce qu'on prend aux meilleurs)

| Principe | Inspiration | Dans le studio |
|---|---|---|
| **Trois espaces au lieu de 8 onglets** | Linear (Inbox / projets), Notion | **Piloter** (où en est l'œuvre, quoi faire ensuite), **Atelier** (écrire et réviser), **Maïeute** (répondre). Lire, Bible et Réglages restent accessibles mais secondaires |
| **« À faire ensuite » en tête** | Linear (Inbox), Duolingo (leçon du jour) | L'ordre du jour du Coach devient la première chose vue : questions à poser, propositions à valider, chapitres prêts |
| **Palette ⌘K pour tout** | Linear, Raycast, VS Code | Aller à un nœud, lancer une action (« valider », « nouvelle variante », « PDF du chapitre ») au clavier |
| **Une adresse par objet** | Figma, GitHub | `/eau/1/bloc/1/marche/6` : on partage et on revient exactement au même endroit |
| **L'échelle des marches comme fil conducteur** | Stepper de formulaires, Sudowrite Story Bible | Dans l'Atelier, les marches 3 à 7 d'un bloc en onglets ; la marche du dessus toujours visible à droite |
| **Manuscrit au centre, contexte à droite** | Scrivener (classeur + inspecteur), iA Writer (focus), Figma (inspecteur) | Plan du chapitre à gauche, texte en Literata au centre, panneau Contexte / Fidélité / Style / IA à droite ; mode focus |
| **Variantes côte à côte** | Sudowrite, Google Docs (suggestions) | Puces A, B, C, D ; « Comparer côte à côte » ; la variante retenue est marquée |
| **Un seul geste de validation** | Linear (statut), GitHub (approve) | Bouton corail « Valider cette version », toujours au même endroit, qui écrit la source citée et datée |
| **Vues du livre** | Plottr, Novelcrafter (Matrix), Fictionary | Échelle (marches par chapitre), Liège, Matrice, Courbes |
| **Une question par écran sur téléphone** | Typeform, Duolingo | Maïeute mobile : 3 choix en grandes cartes, « dans tes mots » (saisie ou dictée), barre de progression, pause toutes les 3 |
| **Calme et lisible** | iA Writer, Things | Fond neutre, une couleur d'action (bleu), une couleur de validation (corail), Inter pour l'outil, Literata pour le texte ; contrastes AA ; cibles tactiles ≥ 44 px |

## 3. Architecture technique proposée

```mermaid
flowchart LR
  C[(Canon Markdown\nLUDIVINE)] -->|canon_export.py| J[canon.json\nschéma versionné]
  J --> A[app/ Vite + React + TS]
  A -->|npm run build| W[web/ statique]
  W --> V[Vercel]
  W --> X[Artefact claude.ai]
  A --> B{Backend}
  B -->|claude.ai| D[(db + sample)]
  B -->|Vercel| G[Issues GitHub préremplies]
  D & G -->|chaque séance| I[canon_inbox.py] --> C
```

1. **Dossier `app/`** : Vite, React, TypeScript, React Router (une adresse par objet), un petit magasin d'état (Zustand) au lieu des variables globales. Composants : `Shell` (navigation, palette ⌘K), `Piloter`, `Atelier` (`ChapterOutline`, `MarcheTabs`, `Manuscript`, `Inspector`, `ValidateBar`), `Maieute`, `Lire`, `Bible`, `Reglages`.
2. **Contrat de données** : `canon_export.py` écrit `canon.json` avec un champ `schema` (version) et un type TypeScript généré ou écrit à côté. Le fichier est produit à chaque séance et commité dans `app/public/` : Vercel ne fait que `npm run build`, sans Python.
3. **Backends derrière une seule interface** `Backend` (`envoyerReponse`, `envoyerManque`, `envoyerProposition`, `mesEnvois`, `ia?`) avec trois réalisations : artefact claude.ai (`window.claude` : base et `sample`), Vercel (issues GitHub préremplies, comme aujourd'hui) et local (développement, mémoire seulement). Les vues ne savent pas où partent les envois.
4. **IA** : seulement dans l'artefact claude.ai (comme aujourd'hui), derrière `Backend.ia`. Sur Vercel, les actions IA sont masquées.
5. **Builds** : la même app sort en statique dans `web/` (Vercel) et se publie aussi comme artefact claude.ai à plusieurs fichiers. `vercel.json` passe de « pas de build » à `npm ci && npm run build` dans `app/`, sortie `web/` (à valider : c'est la seule page couverte par le mandat DY-53, et elle reste statique).
6. **Tests** : Vitest pour la logique (payloads des envois, dédoublonnage, nœud suivant de la Maïeute), Playwright pour un test de fumée des trois parcours ; l'auto-test Python actuel reste pour le canon.
7. **Accessibilité et mobile** : navigation au clavier, `aria` sur les onglets et radios, mode sombre par jetons, barre du bas sur téléphone (Piloter, Atelier, Maïeute).

## 4. Étapes de migration (proposition)

| Étape | Contenu | Fin quand |
|---|---|---|
| P0 | `app/` créé, contrat `canon.json` v1, coquille (navigation, ⌘K, routes), **Piloter** en lecture | Piloter montre l'œuvre réelle sur Vercel |
| P1 | **Atelier** : plan, marches, manuscrit, inspecteur, variantes, « Valider » via `Backend` | Un bloc se révise de la marche 3 à 7 sans quitter l'écran |
| P2 | **Maïeute mobile** : chaîne, pause, nœud suivant, dictée | Les 58 questions de l'ossature se répondent au téléphone |
| P3 | Parité : Lire et PDF, Bible, Carte, Matrice, Courbes, Réglages, Éditeur IA | `canon_app.py` peut être retiré (sur décision de Yannick) |

Pendant P0 à P2, l'ancienne page reste servie à côté (par exemple `/v1`) pour ne rien perdre.

## 5. Limites et règles gardées

- Rien ne change dans les barrières de l'AGENTS.md : pas de moteur historique, pas de génération serveur, pas de secret ; la page reste statique.
- L'app propose ; seul l'auteur valide (règle T01, sources citées et datées).
- Le contenu de démonstration des maquettes (questions de la Maïeute sur « Le givre aux vitres ») est **inventé pour la maquette** et n'entre pas au canon.
