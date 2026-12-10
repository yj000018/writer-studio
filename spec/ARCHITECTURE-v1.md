# Writer Studio — Architecture v1 : deux volets, une échelle de raffinement, une carte maîtresse

> Statut : **découpage validé par Yannick le 2026-12-08, réponse reçue entre 15:57 et 16:01** (bouton « ⭐ Oui, écrire la spec » ; « ⭐ Carte maîtresse » comme brique suivante ; journal DY-31). Le flux de raffinement (§2) reprend la demande de Yannick du 2026-12-08 à 16:02 (texte original en annexe A, journal DY-32). Échelle en 7 marches avec ses portes, 5 ajouts ⭐ du benchmark et carte maîtresse telle que proposée au §4 **validés le 2026-12-08, réponse reçue entre 16:05 et 16:27** (boutons « ⭐ Oui, valider », « ⭐ OK, tous les ⭐ », « ⭐ Oui, go » ; journal DY-33). Ce qui n'est ni cité de Yannick ni couvert par ces validations reste une **proposition de l'assistant**.
> Place : ce document organise SPEC-v3 §3 (niveaux L0–L7) et les specs PLATEFORME-v1, STYLE-v1, MAPPING-v1 en un plan de route. Il ne remplace aucune d'elles.

## 1. Deux volets

Demande de Yannick (15:55, annexe A) : une couche de conception qui « orchestre le tout » comme une grande carte, puis « un autre volet rédaction écriture ».

| Volet | Couche | Ce qu'elle porte | État au 2026-12-08 |
|---|---|---|---|
| **A. L'Architecte** (concevoir, orchestrer) | A1 Structure | pentalogie, progression, arcs, articulations, ossature | ✅ ossature, arcs déclarés, colonne, Matrix (C11) |
| | A2 Credo | leçons de vie spirituelle à transmettre | 🟡 porté par le mapping (C12), sans vue dédiée |
| | A3 Éléments | visages, dilemme, résolution, ton, style, formes propres à chaque élément | 🟡 Bible et visages (C10) ; ton et forme par élément à faire |
| | A4 Allégorie | métaphores, histoire et sens caché | 🟡 métaphores mappées ; **niveaux de lecture** à faire (proposition : surface, symbole, sens profond) |
| | A5 Carte maîtresse | la vue qui orchestre A1–A4 | ✅ `tools/canon_master.py` (§4) |
| **B. L'Atelier** (écrire, réviser) | B1 Zoom | mini-arcs dans le chapitre, scènes, battements | 🔴 |
| | B2 Tension | rebondissements, aventure, suspense | 🔴 (étape 4 de la plateforme) |
| | B3 Style | effets réglables comme les filtres d'un éditeur d'image | 🟡 grille validée (STYLE-v1, DY-28) ; Atelier à curseurs : prototype publié le 2026-12-08 comme page artifact privée de Yannick, **hors de ce dépôt**, non versionné ici ni relié au canon (le profil exporté se copie à la main) |
| | B4 Analyse et révision | Critiques typées, relecteurs simulés | 🟡 spécifiées |
| | B5 Notation | qualité dans un texte, entre chapitres, entre livres | 🔴 |
| | B6 Liaison | liens, fluidité, continuité, non-répétition | 🟡 non-répétition des métaphores (C12) ; continuité du texte à faire |

## 2. L'échelle de raffinement

Demande de Yannick (16:02, annexe A) : partir de la vision et descendre ; à chaque niveau, peu de mots d'abord ; puis développer la chair autour de la structure, **itérativement** ; pas de texte littéraire parfait du premier coup ; **régler tous les paramètres à chaque niveau avant de valider une version** à pousser au niveau suivant ; **garder les versions**.

Correspondance avec les niveaux de SPEC-v3, validée (DY-33) ; L5 et L6 sont dédoublés :

| Marche | Ce qu'on produit | Densité | Niveau SPEC-v3 |
|---|---|---|---|
| 1. Vision | mission, credo, ton, interdits | quelques phrases | L0 |
| 2. Architecture | méta-œuvre, livres, ossature, mapping credo × éléments × métaphores × visages | une ligne par nœud | L1–L4 |
| 3. Synopsis-trame | par chapitre et par bloc : flux, message clé, situation, contexte, métaphore, trame | **quelques mots** par bloc | L5a (nouveau) |
| 4. Storyboard détaillé | affinage **bloc par bloc** : image, visage, contexte, message ajustés | quelques lignes par bloc | L5b |
| 5. Texte synthétique | premier texte **court** qui donne le **flux et le ton** | un paragraphe par bloc | L6a (nouveau) |
| 6. Texte littéraire | la couche belle et séduisante : fluidité, impact | texte complet | L6b |
| 7. Production | illustration, voix, exports | — | L7 |

### 2.1 La porte de chaque marche

Proposition de l'assistant, pour mettre en œuvre la règle de Yannick « on tune à chaque niveau tous les paramètres avant de valider » :

1. **Paramètres de la marche** : chaque marche a son panneau de réglages (par exemple : style et tension dès la marche 3, en version grossière ; style fin à la marche 6). Le réglage est un nœud versionné, comme le profil de style (STYLE-v1).
2. **Contrôles** : le vérificateur passe (C10–C12 et les contrôles propres à la marche) ; les avertissements restants sont lus par l'auteur.
3. **Validation** : l'auteur valide une **version** de la marche (source citée et datée, règle T01). Seule une version validée nourrit la marche suivante.
4. **Versions gardées** : chaque version reste lisible (Git, `ws_version`) ; on peut comparer deux versions, revenir à une ancienne, ou garder deux variantes en parallèle avant de choisir.
5. **Remontée** : un changement à une marche haute marque les marches basses à relire (propagation existante, liens forts et faibles).

### 2.2 Valider par exception, remonter, hériter

Validé le 2026-12-08, réponse reçue entre 16:27 et 16:30 (bouton « ⭐ Par exception », DY-34) :

- **Validation par exception** : l'IA règle d'avance et passe les contrôles ; l'auteur voit les **écarts** (alertes, choix hors profil, variantes en concurrence) et les **nœuds clés** (méta-dilemme, culminations, ouverture et fin de livre). Le reste est validé en bloc, avec une source citée et datée, comme toute validation (T01). Un silence ne vaut toujours pas accord.
- **Remontée** : une trouvaille faite en bas (une image, une phrase, une scène) peut remonter à la marche du dessus, comme **proposition** ; elle n'y entre qu'une fois validée.
- **Héritage des réglages** : pentalogie → livre → chapitre → bloc ; on ne règle que ce qui diffère du niveau du dessus.

## 3. Ce que le benchmark apporte à cette échelle

Voir BENCHMARK-OUTILS-ECRITURE §4 (deuxième vague) : génération hiérarchique avec intervention à chaque étape (Dramatron), plan détaillé qui contraint la rédaction (DOC), agents de planification et d'écriture spécialisés autour d'un brouillon partagé (Agents' Room), rapports de répétition et de rythme (ProWritingAid), courbes d'arc et de rythme d'un manuscrit (Marlowe).

## 4. La carte maîtresse (brique suivante)

Validée telle quelle (DY-33) :

- **Une seule vue**, générée depuis le canon, qui relie credo, éléments, livres, chapitres, métaphores, visages et lieux.
- **Zoom** du plus haut au plus bas : pentalogie → livre → chapitre → bloc ; à chaque niveau, la marche atteinte (1 à 7) et l'état (proposé, validé, à relire).
- **Calques** qu'on allume ou éteint : credo, éléments, métaphores, visages, alertes C10–C12.
- **Lecture seule** : on modifie le canon par le dialogue et les nœuds, pas dans la carte ; la carte reflète.
- Construite sur `canon_map.py` (graphe et propagation) et `canon_mapping.py` (grille), sans nouveau format.

**Réalisation (2026-12-08)** : `tools/canon_master.py`. Marche d'un nœud déduite de `ws_level` (L0 → 1, L1–L4 → 2, L5 → 4, L6 → 6, L7 → 7) ou du champ facultatif `ws_marche` (3 à 6) ; marche d'un chapitre ou d'un livre = la plus haute marche d'un nœud validé qui s'y rattache (`ws_unit`). Le champ `ws_marche` et le type `storyboard_block` du jeu d'essai sont des **propositions** tant que les gabarits des marches 3 à 6 ne sont pas écrits.

## 5. Les rôles de l'IA selon les marches

Demande de Yannick (16:27, annexe A) : développer l'approche en tenant compte de la capacité de l'IA à « coacher, guider, mentorer, faire accoucher, critiquer, driver ». Matrice écrite sur sa décision (bouton « ⭐ Oui, l'écrire », DY-34) ; matrice et curseur **validés tels quels** le 2026-12-08, réponse reçue entre 16:30 et 16:37 (bouton « ⭐ Oui, tels quels », DY-35), à ajuster pendant la tranche verticale.

| Rôle | Posture | 1 Vision | 2 Archi. | 3 Trame | 4 Story. | 5 Synth. | 6 Litt. |
|---|---|---|---|---|---|---|---|
| **Maïeute** | faire accoucher : questions, reformulations soumises, jamais de remplissage à la place de l'auteur | ●●● | ●●● | ●● | ● | · | · |
| **Mentor** | expliquer pourquoi un choix porte, en s'appuyant sur le métier et les sources de style | ● | ●● | ●● | ●● | ●● | ●● |
| **Générateur** | proposer des variantes à comparer (Dramatron) | · | ● | ●●● | ●●● | ●●● | ●● |
| **Critiques** | éprouver : fiche d'évaluation, lecteurs simulés, rapports de liaison, courbes (Fictionary, Marlowe, ProWritingAid) | · | ● | ●● | ●● | ●●● | ●●● |
| **Gardien** | tenir : cohérence, propagation, fidélité au storyboard (DOC) | ● | ●●● | ●●● | ●●● | ●● | ●● |
| **Coach / Driver** | mener : ordre du jour de chaque séance, rythme, budget, carnet partagé (Agents' Room) | ●● | ●● | ●● | ●● | ●● | ●● |

●●● rôle dominant · ●● présent · ● ponctuel · · absent.

**Carnet partagé** (construit sur décision DY-42, ajout ⭐ Agents' Room) : `tools/canon_carnet.py`. Les rôles écrivent des entrées `ws_type: carnet` (`ws_role`, `ws_target`, `ws_kind` : question, proposition, critique, alerte, note), jamais validées ; le Coach calcule depuis le canon un **ordre du jour** pour l'auteur (variantes à choisir, propositions à valider, sections ouvertes à poser, erreurs à corriger, écarts à lire). Contrôle C15.

**Fidélité au storyboard** (construit sur décision DY-43, ajout ⭐ DOC) : `tools/canon_fidelite.py`. Chaque texte des marches 5 et 6 dérive d'un bloc de storyboard (C16) ; pour chaque section porteuse du bloc, le rapport donne la part des mots retrouvés dans le texte et signale un **oubli possible** sous le seuil (60 %). La section Image, brief d'illustration, est montrée sans être signalée. Les **notes d'auteur entre parenthèses** ne sont pas comptées (bouton « ⭐ Parenthèses ignorées », DY-44). Aide de lecture : l'auteur tranche.

**Chapitre à lire** (M-11, DY-65) : `tools/canon_chapitre.py CANON ID-UNITÉ [--briefs]`. Assemble, en lecture seule, l'exergue validée puis le texte validé de chaque bloc dans l'ordre (marche 6, sinon marche 5 signalée), et en annexe les briefs de production validés. Les propositions et variantes non choisies restent dehors. Le brief de la marche 7 a ses cinq sections exigées par C10 (Illustrations, Ancres visuelles, Ne pas montrer, Voix, Sons et silences).

**Identifiants sûrs** (M-12, DY-67) : `tools/canon_ids.py CANON PRÉFIXE [--n N]` donne les prochains `ws_id` libres d'une série (le plus grand + 1, jamais un trou réutilisé) et refuse de répondre si un nœud est illisible ; `write_new()` crée un nœud sans jamais écraser un fichier existant.

**Chapitre en PDF** (DY-68) : `tools/canon_pdf.py CANON ID-UNITÉ -o chapitre.pdf [--briefs] [--titre …]` met en page le chapitre à lire (police FreeSerif ; arrêt si elle manque). Seul le texte validé y entre, puisqu'il vient de `canon_chapitre.py`.

**Curseur d'initiative** (validé, DY-35) : « je mène » ↔ « tu mènes », réglable par marche. Côté « je mène », l'IA attend la question de l'auteur et répond ; côté « tu mènes », le Coach propose l'ordre du jour, enchaîne et ne s'arrête qu'aux portes et aux écarts. Le curseur ne lève jamais une règle : rien n'est validé sans l'auteur.

## 6. Ordre de construction

Validé (bouton « ⭐ Tranche verticale », DY-34) : **une tranche verticale d'abord**, jusqu'à la marche 5 (texte synthétique), pour éprouver la chaîne entière, portes et rôles compris ; on élargit ensuite.

**Construire l'avion pendant le vol** (Yannick, 16:37, annexe A ; DY-36, qui remplace DY-23 « Plateforme seule » et le choix du Feu fictif de DY-35) : le studio évolue **en parallèle** de la création. La tranche verticale se fait sur le **vrai chapitre 1 de l'Eau** (LUDIVINE). Rythme : d'abord **moitié-moitié** (DY-36), puis **75 % plateforme, 25 % tranche verticale** (Yannick, 16:45, DY-37) ; la tranche verticale sert d'abord à **valider les améliorations de la plateforme**, et le texte de l'œuvre sera **réécrit** quand la plateforme sera en v3 ou v4 ; ce qui manque au studio pendant une séance œuvre est noté dans le [journal des manques](JOURNAL-MANQUES.md), traité à la séance plateforme suivante. Les canons fictifs restent des **jeux d'essai** (auto-test, démonstration), plus des terrains de création.

## Annexe A — Demandes de Yannick, texte original

Session `session_01FjaTHV2aZ8zrejhUzuSss3`, 2026-12-08, heure de Zurich, reproduites telles quelles, fautes de frappe comprises.

**15:55**

> « Je vois plusieurs couches / structure (pentalogie progression aj sei. Des livre dans les cbapjtre. Arechi ossature progression Arcs articulations etc / Et lesson de vie spirituelle credo a transmettre / Et exploration wlements wt leurs visage dilemma resolutjon ton style formes / Allégorie et métaphores histoire wt sens cache profond / Comme grand mainmap orchestrent le.tout / Ensuite un autre volet rédaction écriture avec / Structure drill down mini arc dans chapitre / Rebondissement aventure suspense / Style écriture / Etc / Avec comme un éditeur d image et ses fires et effets speciaux / spéciauxanalyse et révision / Notation qualité intra text et inter chapitres et.livre / Liens fluidité continuité non-repetktions / Etc »

**16:02**

> « Benchmark doit ide tinier plus de features a adapter a notre approche AI et top down / On devrait idéalement t commencer par vision pour descendre vers incarnation dans architecture puis synopsis et story board... tres peu de mot encore juste les flux messages clefs situations et context et métaphores trame d histoire etc / Puis on développera la chair autour de la structure iterativemwnt / But pas texte littéraire parfait du premier coup mais plutôt passer de synopsis a story board détaillé affinage bloc par bloc on adapté l image le visage le context le message ... / Poir areiver enfin a un premier text synthétique court pour donner feeling du flux et du ton / Puis seulement écriture a proprement parler on ajoute la couche littéraire belle séduisante facilitant la fluidité et l impact / On tune a chaque niveau tous les paramètres avant de valider une version a pousser au niveau suivant (on garde les versions »

**16:27**

> « Que pense tu approche et mes specs rapides... a développer en tenant compte capacité AI a coucher guider me torer faire accoucher critiquer driver etc et avec idees des benchmark... »

**16:37**

> « Le studio doitevolier Vec la creation enmparallel / On construit avions. Pendant le vol »

**16:45**

> « On avance 75%platforme  25% vertical (but validation améliorations platform on reecrira tout quand plat v3 ou v4 »
