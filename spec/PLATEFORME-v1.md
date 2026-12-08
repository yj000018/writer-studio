# Writer Studio — Plateforme v1 : la Bible, l'ossature, les rythmes, les tons

> Statut : **validé par Yannick le 2026-12-08 à 12:25** ([journal DY-22 à DY-26](decisions/JOURNAL-DECISIONS-Y.md)) — boutons « ⭐ Oui, valider » (forme), « ⭐ Ordre proposé », « ⭐ Avertissement » (signature des visages), « ⭐ Règles suffisent » (rythmes). Demande de Yannick du 2026-12-08 (12:21, choix « Plateforme seule » à 12:23) : développer d'abord les fonctions de la plateforme, avant de travailler un livre. Ce document en dessine la carte. 

## 0. Principe

Chaque fonction de la plateforme est la même chose sous quatre formes :

| Forme | Rôle |
|---|---|
| **Type de nœud** | Ce qu'on range dans le canon (un fichier Markdown + frontmatter par nœud, SPEC-v3 §4) |
| **Gabarit** | Les sections attendues, pour que la Maïeute sache quoi demander |
| **Contrôle** | Ce que le Gardien vérifie mécaniquement (nouveau contrôle C10 « sections du type ») |
| **Vue** | Ce que l'auteur lit : une page assemblée, générée depuis le canon, jamais écrite à la main |

La propagation (`canon_propagate.py`) et la revalidation (`canon_revalidate.py`) s'appliquent à tous les types sans changement : un personnage qui dérive d'une décision L1 devient `stale` si la décision change.

## 1. Carte des fonctions

| Fonction | Type(s) de nœud | Niveau | Sections du gabarit | Contrôle C10 | Vue |
|---|---|---|---|---|---|
| **Personnages** | `character` ; `gaze` (le regard du personnage principal) | L1 (œuvre), L2 (évolution par livre) | Rôle · ce qu'il veut · ce qu'il craint · son regard · sa voix (façons de parler) · ce qu'il ne fait jamais · évolution · apparitions | sections présentes ; `apparitions` pointe vers des unités existantes | Fiche + table des apparitions |
| **Lieux** | `place` | L1, L2 | Ce qu'on y voit, entend, sent, touche · saison et élément · ce qui y est possible · charge émotionnelle · apparitions | idem | Fiche + carte des lieux par livre |
| **Visages de la Vie** | `teacher` (pack fiction initiatique) | L2 | Élément · formes qu'il prend (goutte, rosée, glace…) · la question qu'il pose · le dilemme qu'il porte · apparitions | sections présentes ; **signature L1-07** : une question, jamais « je », connaît le nom de Ludivine (contrôle sémantique, moitié modèle du Gardien) | Galerie des visages par élément |
| **Motifs** | `motif` ; `visual_anchor` | L1 | Ce qu'il est · occurrences · évolution (ex. poing fermé → main ouverte) | chaque occurrence pointe vers une unité | Frise des occurrences |
| **La Bible** | — (vue seule) | — | — | — | **Une page assemblée** : vision (L0), arc (L1), personnages, lieux, visages, motifs ; nœuds validés seulement, propositions en annexe NON CANON (comme le canon pack) |
| **Structure / ossature** | `volume` (L2) ; `unit` (L3, 12 par livre) ; `beat` (L5) | L2–L5 | Livre : élément, dilemme → résolution, joyau. Unité : étape du dilemme, leçon, porte, clé, visage présent, lieu, motifs | **Seulement si l'œuvre déclare l'arc du pack** (ex. `ws_arc: initiatique-12` sur le livre, pack fiction initiatique §2.1) : 12 unités, chaque unité rattachée à une étape de l'arc, couverture des messages du credo. Sans déclaration, aucun nombre ni arc imposé (noyau générique, ADR-0001 ; l'essai a son propre arc, pack essai-vision §3) | **La colonne** : une ligne par chapitre, livre par livre |
| **Rythmes** | `rule` de variation (pack §4) | L2–L3 | Tempo de l'unité (lent / vif) · longueur visée · gabarit utilisé | pas deux unités consécutives sur le même gabarit et le même tempo ; alternance récit / carnet | Courbe de rythme d'un livre |
| **Tons** | `exemplar` (passages de référence) ; décision de ton (L0-10) | L0–L1 | Passage · ce qu'il montre · polarité : **à quoi ça ressemble** / **à quoi ça ne ressemble pas** | un exemple négatif porte toujours sa raison ; aucun exemple sans source (auteur ou œuvre citée en référence) | Diapason : exemples positifs et négatifs côte à côte |

« À quoi ça ne ressemble pas » : les contre-exemples sont des `exemplar` de polarité négative. Le manuscrit Maïa versé dans `archive/contre-exemples/` en est le premier candidat.

## 2. Outils à construire

| Outil | Ce qu'il fait |
|---|---|
| `canon_check.py` + **C10** | Vérifie les sections attendues de chaque type (gabarit), les renvois `apparitions` / `occurrences`, et les règles d'ossature (12 unités, étapes de l'arc) |
| `canon_bible.py` | Assemble la Bible en une page Markdown, par type, nœuds validés seulement |
| `canon_outline.py` | Affiche la colonne d'un livre (une ligne par unité) et la courbe de rythme |
| `templates/bible/*.md` | Un gabarit par type, que la Maïeute remplit question après question |

Tous restent dans le périmètre actuel : lecture et écriture locales du canon, aucun réseau, aucune génération de prose, aucun lien avec l'ancien moteur (AGENTS.md §2).

## 3. Ordre proposé

1. **Gabarits + C10** pour personnages, lieux, visages, motifs. — *Fait (2026-12-08) : `templates/bible/`, contrôle C10 dans `canon_check.py`, jeu d'essai `tests/fixtures/bible-demo/`.*
2. **`canon_bible.py`** : la Bible assemblée. — *Fait (2026-12-08) : Markdown d'abord (choix de Yannick du 2026-12-08) ; refuse un canon dont un nœud est illisible.*
3. **Ossature** : livre, unités, colonne, contrôles d'arc et de couverture du credo. — *Fait (2026-12-08) : gabarits `templates/ossature/`, bibliothèque d'arcs `tools/canon_arcs.py` (déclarée par livre, jamais imposée), contrôle C11, `canon_outline.py` (colonne et Matrix), `canon_map.py` (carte interactive permanente, DY-29), jeu d'essai `tests/fixtures/ossature-demo/`.*
4. **Rythmes et tons** : règles de variation, diapason positif / négatif.

Chaque étape : spécification courte → outil → auto-test sur un canon de démonstration fictif (`tests/fixtures/`), conformément au choix « Plateforme seule » (pas de cas réel de l'Eau à ce stade).

## 4. Questions ouvertes

- ~~Type `rhythm` distinct ?~~ Tranché : les règles de variation (`rule`) suffisent, avec la courbe de rythme générée.
- ~~Signature des visages bloquante ?~~ Tranché : **avertissement** du Gardien, l'auteur tranche.
- La Bible doit-elle exister aussi en PDF ou EPUB (L7), ou seulement en Markdown pour l'instant ?
