# Writer Studio — Critiques v1 : réglages hérités, fiches d'évaluation, rapports de liaison

> Statut : **construit sur décision de Yannick du 2026-12-08** (réponse « Les 3 », reçue entre 16:49 et 16:50, à la question « Prochaine brique de la plateforme (75 %) ? » qui proposait fiche d'évaluation, héritage des réglages et rapports de liaison ; journal DY-38). Ces trois briques mettent en œuvre des ajouts ⭐ validés : fiche d'évaluation et courbe (BENCHMARK §3, ajout 5, DY-27), rapports de liaison (BENCHMARK §4, DY-33), héritage des réglages (ARCHITECTURE-v1 §2.2, DY-34). Les 10 **critères** sont **validés tels quels** (bouton « ⭐ Oui, tels quels », réponse reçue entre 16:55 et 17:05, DY-39), à ajuster à l'usage ; les 12 effets sont ceux de la grille validée de STYLE-v1 (DY-28).
> Principe : les Critiques **signalent et notent** ; elles ne réécrivent pas. L'auteur tranche (L0-03 reste un garde-fou, pas une note de style).

## 1. Réglages hérités (`ws_type: settings`)

- Un nœud de réglage a une **portée** `ws_scope` : `oeuvre`, ou le `ws_id` d'un livre, d'une unité ou d'un bloc.
- Chaque effet s'écrit `fx_<clé>: 0..100`, avec les 12 clés de STYLE-v1 : `naive`, `image`, `nu`, `present`, `paradoxe`, `humour`, `tu`, `parabole`, `dialogue`, `exergue`, `fragment`, `ouvert`.
- **Profil effectif** d'un nœud : œuvre → livre → unité → bloc ; le niveau le plus bas l'emporte, effet par effet ; on ne règle que ce qui diffère. Seuls les réglages validés ou figés comptent.
- Contrôle C14 : portée valide ; valeurs de 0 à 100 ; effet inconnu en avertissement ; un seul réglage validé par portée.
- Outil : `python3 tools/canon_critiques.py CANON --reglages ID` affiche le profil effectif et l'origine de chaque valeur.
- L'Atelier de style (prototype hors dépôt) exporte désormais son profil sous cette forme.

## 2. Fiches d'évaluation (`ws_type: evaluation`)

- `ws_target` : le nœud évalué (bloc, unité, livre) ; `ws_evaluator` : qui note (un rôle de Critique, un lecteur simulé, l'auteur).
- Chaque critère s'écrit `sc_<clé>: 1..5` ; un commentaire par critère peut suivre dans le corps (« **Ton :** trop orné »).
- Critères validés (DY-39 ; inspirés de Fictionary, Marlowe, DOC, et du canon Ludivine) :

| Clé | Critère | Source |
|---|---|---|
| `fidelite` | Fidélité à la marche du dessus | DOC |
| `dilemme` | Dilemme visible | L1-01, volumes |
| `credo` | Credo à la bonne intensité | MAPPING-v1 |
| `visages` | Signature des visages | L1-07 |
| `ton` | Conformité au profil de style | STYLE-v1 |
| `rythme` | Rythme et tension | Fictionary, Marlowe |
| `liaison` | Continuité, non-répétition | ProWritingAid |
| `emotion` | Émerveillement, émotion | L0-04 |
| `double` | Double lecture enfant / adulte | L0-07 |
| `refus` | Ni prêche ni consolation facile | L0-03 |

- **Agrégation** : notes moyennes par critère, pour un chapitre (avec ses blocs) et pour un livre ; affichées dans la carte maîtresse (calque « Notes »). Outil : `canon_critiques.py CANON --notes`.
- Contrôle C14 : cible existante ; notes de 1 à 5 ; critère inconnu, évaluateur absent ou fiche sans note en avertissement.
- **Non fait ici** : écrire les notes. Ce sera le travail des Critiques (rôle validé, ARCHITECTURE-v1 §5), sous validation par exception.

## 3. Rapports de liaison

`python3 tools/canon_liaison.py CANON` lit les textes des marches 5 et 6 et signale :

- **échos** : le même mot plein revenu dans une fenêtre de 60 mots (réglable) ;
- **tics du livre** : un mot plein présent dans plus de la moitié des textes d'un livre (à partir de 3 textes) ;
- **reprises** : la même suite de trois mots pleins dans deux textes.

Une répétition peut être voulue (refrain du Petit Prince, anaphore) : le rapport signale, l'auteur tranche. Mots « pleins » : au moins 4 lettres, hors liste de mots outils.

## 4. Courbes du livre

Construit sur décision de Yannick (réponse « Courbes du livre », DY-41). `python3 tools/canon_courbes.py CANON -o courbes.html` trace, pour chaque livre et rang par rang, sur une seule échelle de 1 à 5 : la **tension déclarée** (champ facultatif `ws_tension` d'une unité, C11 l'avertit hors 1..5), la **tension attendue** par l'arc (profil `ARC_TENSION` : initiatique-12 = 1, 1, 2, 2, 3, 3, 4, 5, 3, 3, 4, 2, **validé** par le bouton « ⭐ Oui, valider », réponse reçue entre 17:13 et 18:19, DY-42 ; les autres arcs restent des propositions), le **credo** (intensité maximale des cellules de mapping) et les **notes** des Critiques ; un second graphique donne le **rythme** des textes des marches 5 et 6 (mots par phrase). Rien n'est inventé : un chapitre sans donnée laisse un trou dans la courbe. Tableau des valeurs sous chaque graphique.

## 5. Jeu d'essai

`tests/fixtures/critiques-demo` (fictif) : héritage œuvre → livre → chapitre, réglage et fiche fautifs, notes agrégées, écho, tic et reprise. Auto-test : `tools/canon_selftest.py`.
