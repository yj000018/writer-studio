# Catalogue des livrables et des pièces effectivement récupérées

> État documentaire au 7 décembre 2026. Catalogue en lecture seule : il décrit les octets acquis et les annonces historiques, sans générer de prose, exécuter les programmes, modifier des services/tickets ou faire de commit. Pour l’analyse des essais et contradictions, voir [Essais et résultats](01-essais-et-resultats.md).

## 1. Règles d’identité et de présence

### 1.1. Ne pas identifier un livre par une route générique

`manuscrit.md`, `/writer/` et `/autonovel-exports/manuscrit.md` ont servi à désigner plusieurs sorties successivement. Une URL ou un ancien chemin seul ne prouve ni le titre ni la variante. Une identité exploitable associe : titre réellement inscrit, langue effectivement lue, contenu, chemin du snapshot, provenance Git ou ID de message et empreinte. Ce catalogue ne remplace aucun fichier historique par une reconstruction.

Les alias **AutoNovel**, « **photo novel** » et **Writer Studio** décrivent le POC puis l’application/studio renommé, pas trois projets indépendants. La demande de renommage et de pause est conservée dans [HERMES](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), message utilisateur `WaNFZp8Cf6v96FrEmB8MzN`, 10 novembre 2026, 08:08:05 UTC. AutoNovel amont demeure un logiciel tiers dont le dépôt complet n’est pas localement acquis.

### 1.2. Vocabulaire du catalogue

| État | Signification exacte |
|---|---|
| **Présent — complet** | Fichier récupéré intégralement dans le périmètre du manifeste ; pas une validation de son fonctionnement |
| **Présent — extrait** | Seulement les passages Writer de l’original, avec lignes originales `L…` ; ne pas traiter ce texte comme un JSON/HTML/YAML complet |
| **Présent — embarqué** | Texte inspectable dans le code source ; aucun fichier d’export séparé n’a été récupéré pour cette variante |
| **Présent — déclaration** | Message, ledger ou UI qui annonce une sortie ; les octets de la sortie restent absents |
| **Non récupéré** | Nom/chemin cité mais aucune copie dans les sources fournies ; ce n’est pas une affirmation de destruction ou d’inexistence sur l’hôte historique |
| **Proposé** | Étape ou livrable suggéré, non annoncé comme produit et non acquis |

La date d’un message est une date **d’annonce**. La date d’un nom de fichier ou d’une note est une date **documentaire**. Pour les copies Git, la référence certaine commune est le SHA `551cab7bf59be2cc0f047c7647948fc3a64cb324` de `yj000018/YOS`, indiqué dans le [manifeste](../../evidence/sources/git-manifest.json) ; le manifeste ne donne pas la date de création de chaque blob. Les dates de génération non inscrites ne sont pas inventées.

## 2. Catalogue des œuvres, concepts et variantes

### 2.1. Tableau d’identité littéraire

| ID | Titre / variante | Langue | Provenance et date historique | Présence effective / format | Limites à conserver |
|---|---|---|---|---|---|
| **LIT-01** | *Untitled Novel* ; enveloppe `Chapitre 01` ; titre interne **Chapter One: Temporal Notation** | **Anglais**, enveloppe partiellement française | Snapshot Git **G18** ; annonce compatible du 09.11, `mxzz3NZl12vwNMWbttZSMM` | **Présent — complet**, un Markdown de 17 221 octets, un seul chapitre | Pas de titre de livre canonique dans l’export ; pas de manifest ni QA ; rapprochement avec Cartography explicité, pas renommage silencieux |
| **LIT-02** | **The Cartography of Forgetting** : concept / livre sélectionné associé à l’essai anglais | Anglais pour l’aperçu visible ; fondations non lues car absentes | Capture **G19** du nom 20261109 ; annonces `KuiHPvlc4KsplfxbRWWrmm`, `mxzz3NZl12vwNMWbttZSMM` | **Présent partiellement**, titre et aperçu dans le PNG ; pas de fichier seed autonome | Le manuscrit G18 n’inscrit pas ce titre ; la compatibilité de contenu n’est pas un lien de provenance complet |
| **LIT-03** | **Whispers of the Willow** : concept de 1 126 caractères et fondation | Langue du texte **non vérifiable** ; titre anglais | Annonces 10.11, `hbbKWzmDskWqlTajLuNWbF` puis `HtA5LAVEGjS4ZFMPSUFdhi` ; statut **G29** | **Présent — déclaration** ; concept et fondations **non récupérés** | Timeout de sept minutes et pause annoncés ; impossible de recompter ou contrôler le thème |
| **LIT-04** | **Whispers of the Willow**, chapitre 1 **The House of Bells** | **Non vérifiable**, titres anglais | Annonce 10.11 à 18:32:20 UTC, `cXvpyAAsCIMNaq8pmrykoU` ; reprises `zjZSa5Mattn0HZcONRKJDZ`, ledger **G11** | **Présent — déclaration** ; Markdown annoncé mais **non récupéré** | 2 842 mots et scores 8/10 non vérifiés ; ne pas substituer G18, G38 ou le texte Maïa ; chapitres 2–24 seulement annoncés en pause |
| **LIT-05** | **Chapitre premier — Le temps des choses lentes** ; alias de lien « Lila et la nature » | **Français**, avec une intrusion anglaise conservée | Snapshot **G38** ; annonces 06.12, `KFGv5mRwX2qFkQMVhS3wSf`, `6JelmLy3Uddktfnr4fQmBz` | **Présent — complet**, Markdown 9 802 octets, un chapitre en cinq sections | Attribution Hermes/GLM-5.2 déclarative ; pas de texte modèle brut ou QA ; ne réactive pas le pipeline AutoNovel |
| **LIT-06** | **L’Enfant et la Toile du Monde** ; sous-titre *Une contemplation poétique de la non-dualité* ; chapitre **L’Œil de la Feuille et le Regard du Ciel** ; protagoniste **Maïa** | **Français** | Constante du moteur **G37**, lignes 31–64 ; annonce 07.12, `Kgrav6fSkDrHieDR93ho1k` | **Présent — embarqué**, valeur littérale Markdown dans du Python ; pas d’export autonome de cette variante | 550 unités avec paratexte, un chapitre ; texte et « validation » codés en dur ; ni génération GLM ni QA indépendante démontrée |
| **LIT-07** | *L’Enfant et la Toile du Monde* : chapitre 1 **La Toile Invisible**, chapitre 2 **Le Miroir d’Eau** | Français **annoncé**, texte absent | Annonce 07.12 à 18:01:40 UTC, `Z9ufO548WkWmrwqBcQu2Fc` ; reprise `Zgo4kRZyKRNM7Vl28AEn47` ; extrait **G13** | **Présent — déclaration** ; manuscrit de deux chapitres et 3 130 mots **non récupéré** | Titres et longueur ne correspondent pas au seul texte Maïa acquis ; pas de preuve que cette variante ait remplacé les autres |
| **LIT-08** | Chapitre 3 **Le Silence des Arbres** | Français suggéré par le titre ; texte inconnu | Proposition finale du message `Z9ufO548WkWmrwqBcQu2Fc`, 07.12 | **Proposé**, aucun texte | Ce n’est ni une livraison ni un chapitre à compter |
| **LIT-09** | **The Second Son of the House of Bells**, roman de référence d’AutoNovel amont | Titre anglais ; texte non acquis | Référence de l’UI POC **G16**, ligne 55 ; présentation `kSmfEtCf8yYESneMjNWSRJ`, 09.11 | **Présent — déclaration amont**, aucun roman ni PDF/EPUB acquis | 79 456 mots dans l’UI, environ 79 000 et 19 chapitres dans la présentation ; ne pas compter comme production Yannick/Writer Studio |

### 2.2. LIT-01 — Temporal Notation : ce que les octets établissent

Lire le [manuscrit complet](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md). Le fichier ouvre sur `# Untitled Novel`, puis `## Chapitre 01`, puis `# Chapter One: Temporal Notation` (lignes 1–6). Le récit est en anglais. Il alterne journal officiel, marginalia et narration autour d’Ysolde Paak, cheffe cartographe de la ville d’Ossuary ; le déplacement de 4,3 pouces vers le nord-nord-est fournit un motif central, avec Davan, des relevés convergents et la discordance entre rapport officiel et carnet personnel.

Ce contenu est cohérent avec le concept visible dans la [capture AutoNovel](../../evidence/sources/yos/YOS0/runtime/artifacts/autonovel-ui-20261109.png) : cartographe dans une cité construite dans la cage thoracique d’un dieu mort, rues qui se réarrangent. Le catalogue conserve pourtant le titre **Temporal Notation** réellement écrit ; il n’érige pas *The Cartography of Forgetting* en titre canonique d’un export sans manifest.

Le volume annoncé de 2 972 mots correspond exactement au comptage `split()` **à partir du titre anglais**. Le fichier entier donne 2 978 unités ; hors lignes de titres et séparateurs, 2 955. Ces trois valeurs sont compatibles car leurs périmètres diffèrent. Les 420 mots supprimables de la passe adversariale restent une annonce sans rapport ni version antérieure/postérieure acquise.

### 2.3. LIT-03 / LIT-04 — Whispers : existence des annonces, absence du manuscrit

La [conversation HERMES](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), ID `cXvpyAAsCIMNaq8pmrykoU`, annonce après le timeout de fondation :

| Composant annoncé | Volume / score déclaré | Octets correspondants récupérés |
|---|---:|---|
| `world.md` | 4 178 mots | Aucun |
| `characters.md` | 4 271 mots | Aucun |
| `outline.md` | 21 681 mots | Aucun |
| `canon.md` | 4 657 mots | Aucun |
| Fondation | Scores 8/10 | Aucun rapport |
| Chapitre *The House of Bells* | 2 842 mots | Aucun texte |

Le [ledger du 10 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md), ligne 7, reprend Whispers et son chapitre ; il ne contient pas le roman. L’[ancienne baseline racine](../../evidence/sources/yos/CURRENT-OPERATING-BASELINE.md), lignes originales 29 et 33, reprend l’annonce et la pause des chapitres 2–24. Deux reprises documentaires n’ajoutent aucun octet au manuscrit manquant.

Le nom *The House of Bells* ressemble au titre de référence amont LIT-09. Cette proximité est signalée pour contrôle de provenance futur ; le corpus ne suffit pas à conclure à une identité, un emprunt ou une erreur certaine. La langue effective et l’adéquation de Whispers au thème français restent inconnues.

### 2.4. LIT-05 — Nature / Lila : variante française autonome

Lire le [chapitre nature](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md), dont le titre réel est *Chapitre premier — Le temps des choses lentes*. « Lila et la nature » est un alias de lien dans l’annonce `6JelmLy3Uddktfnr4fQmBz`, pas son titre inscrit.

Le chapitre comprend cinq sections : **Le réveil des herbes**, **Le scarabée**, **La rivière lente**, **Le vieux chêne et les questions**, **Le soir qui revient**. Lila a sept ans ; elle observe la rosée, remet un scarabée sur ses pattes, suit une graine sur l’eau, contemple un chêne et retrouve le soir. Les questions et la non-certitude structurent le récit ; il n’est pas identique au texte plus explicitement métaphysique de Maïa.

Le fichier donne 1 793 unités `split()` avec titres, 1 760 sans titres. Il conserve « vouues » à la ligne 9 et « sans le needing savoir » à la ligne 65. Le catalogue n’efface pas ces défauts ni ne certifie le style. L’annonce `KFGv5mRwX2qFkQMVhS3wSf` situe cette production **via Hermes direct**, en rappelant l’AutoNovel historique encore bloqué en 503. La preuve textuelle n’est donc pas une preuve de restauration du pipeline historique.

### 2.5. LIT-06 — Maïa : texte littéral, pas sortie calculée

Lire le [démonstrateur Python](../../evidence/sources/yos/tools/writer_studio_engine.py), lignes 36–64. Le texte embarqué évoque la combe des Saules, le ruisseau de l’Ombrelle, trois gouttes sur une toile d’araignée et une fourmi ; Maïa formule explicitement l’idée d’une même conscience. Son titre de chapitre réel est **L’Œil de la Feuille et le Regard du Ciel**. Ce n’est ni *Le temps des choses lentes*, ni *La Toile Invisible*, ni *The House of Bells*.

`CHAPTER_1_TEXT` contient 3 348 octets UTF-8 / 3 261 caractères / 550 unités `split()`, dont 495 unités pour les paragraphes de prose seuls. Le sous-titre, l’attribution « Révision : Sarasvati & Parvati » et la formule finale « Manuscrit validé et conforme au canon Y-OS » sont eux aussi des caractères littéraux. Aucun export séparé de ce texte n’a été récupéré. Il serait inexact d’appeler le fichier anglais G18 « export de Maïa » au motif qu’ils partagent le nom de sortie historique `manuscrit.md`.

Le code prévoit un `manifest.json` à **un chapitre**, score de cohérence **0,98 fixé dans le code** et `qa_status: certified`. Il ne fournit pas le manifeste à dix chapitres annoncé ultérieurement. Le [rapport d’essais](01-essais-et-resultats.md#6-lecture-statique-du-démonstrateur-python) détaille les écritures de fichiers, mémoire et ticket qu’aurait son exécution ; elle n’a pas été faite.

## 3. Catalogue technique complet du snapshot Git

### 3.1. Provenance commune et conventions

Les IDs **G01–G38** suivent l’ordre des entrées du [manifeste Git](../../evidence/sources/git-manifest.json). Chaque lien ci-dessous vise la copie locale, non une page ou un runtime actif. Provenance commune : `yj000018/YOS`, révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`. Les SHA de blob et empreintes complètes sont dans le manifeste ; ceux des œuvres et du moteur sont aussi regroupés au §4.

Les mentions « date indéterminée » signifient que le manifeste ne livre pas la date du blob. Une date de note, de capture ou de décision est indiquée lorsqu’elle est lisible, sans la confondre avec une génération de manuscrit. Pour les fichiers en extrait, le **format local** est du texte Markdown d’extraction, quelle que soit l’extension d’origine.

### 3.2. Artefacts d’écriture, interfaces et tests

| ID | Titre / variante et lien local | Langue | Présence / format effectif | Date documentaire / provenance spécifique | Limites |
|---|---|---|---|---|---|
| **G02** | [Writer Studio — lecture seule, portail racine](../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html) | FR, code HTML/JS | Complet ; HTML, 3 090 octets | Date du blob non donnée ; surface de pause dans le snapshot | Aucun manuscrit chargé, ne lit que `/api/studios/writer-status`, repli vers lecteur historique ; ne prouve pas le site live |
| **G16** | [AutoNovel — Suite de génération de livres, variante POC](../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html) | FR, titres de livres EN | Complet ; HTML/JS, 6 762 octets | POC historique v0.3 ; date du blob non donnée | Boutons +1/+3/+5, `full_auto`, révision max 10 ; interface seule, pas moteur ; cite le roman amont de 79 456 mots |
| **G17** | [AutoNovel — Suite de génération, variante hub](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html) | FR, code HTML/JS | Complet ; HTML, 7 615 octets | Suite historique de novembre ; date du blob non donnée | Quatre phases, `full`, cycles max 20, export listé dynamiquement ; backend absent ; ne garantit pas un chapitre |
| **G18** | [Untitled Novel / Temporal Notation](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/exports/manuscrit.md) | EN, enveloppe FR | Complet ; Markdown, 17 221 octets | Essai anglais annoncé le 09.11 ; date interne absente | LIT-01 ; un seul chapitre, sans manifest de provenance ou audit |
| **G19** | [Capture AutoNovel 20261109](../../evidence/sources/yos/YOS0/runtime/artifacts/autonovel-ui-20261109.png) | UI FR, concept/log EN | Copie binaire identique ; PNG, 176 484 octets, 1 200 × 2 200 px | 09.11 dans le nom ; heure de capture non établie | Montre `idle`, `foundation`, `0/0`, échecs de rédaction chapitre 24 et aucun export ; pas une preuve de run complet réussi |
| **G20** | [AutoNovel — copie dashboard](../../evidence/sources/yos/YOS0/runtime/dashboards/autonovel.html) | FR, HTML/JS | Complet ; HTML, 7 615 octets | Même blob que G17 : `67929f9b3eb0729e9e4a056e9d480f20e5a0f101` | **Doublon byte-identique de G17**, pas un second moteur ni un essai indépendant |
| **G21** | [Hub historique — fragments Writer](../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html) | FR | Extrait d’HTML, enveloppe Markdown, 3 980 octets | Lignes originales notamment 147 et 299–312 ; date du blob non donnée | Bouton génération désactivé et libellés « pause respectée » coexistent ; pas un hub complet |
| **G22** | [Tests du lecteur Writer](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test-writer-reader.cjs) | EN, messages FR | Complet ; CommonJS, 1 454 octets | Tests de sécurité ; date d’exécution non fournie | Deux tests déclarés, DOM/fetch simulés ; lus seulement, pas résultat PASS actuel |
| **G23** | [Tests HTTP Writer isolés](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py) | EN, code Python | Complet ; Python, 11 406 octets | Huit méthodes de tests ; pas de reçu d’exécution acquis | Dépend du `server.py` non récupéré ; fixtures synthétiques ; vérifie refus et lecture, pas qualité de chapitre ; non exécuté |
| **G24** | [Writer Studio — lecteur historique](../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html) | FR | Complet ; HTML/JS, 3 375 octets | Surface de pause historique ; date du blob non donnée | Charge un chemin fixe, texte brut via `textContent`, sans preuve du sommaire/mode sombre/taille de texte annoncés pour Whispers |
| **G25** | [Barrières des lanceurs historiques — README](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md) | FR | Complet ; Markdown, 871 octets | Réf. quarantaine du 11.11 dans le contenu | Explique limites des barrières, copie rollback et interdiction de reprendre les processus sans plan |
| **G26** | [run_pipeline.py — barrière](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/run_pipeline.py) | FR, Python | Complet ; Python, 263 octets | Barrière historique ; non ancien moteur | Refus et `exit(78)` ; ne contient aucun pipeline génératif ; non lancé |
| **G27** | [Tests des lanceurs en pause](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/test_paused_entrypoints.py) | FR, Python | Complet ; Python, 1 307 octets | Une méthode, six configurations lisibles | Vérifie code 78 / REFUS / répertoire vide, sans fournisseur ; non exécuté ici |
| **G28** | [writer_new_theme.py — barrière](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/writer_new_theme.py) | FR, Python | Complet ; Python, 279 octets | Barrière historique ; non ancien moteur | Refus et `exit(78)` ; pas un générateur de thème ; non lancé |
| **G37** | [Writer Studio Native Engine — démonstrateur](../../evidence/sources/yos/tools/writer_studio_engine.py) | FR, Python/JSON | Complet ; Python, 9 264 octets ; texte Maïa embarqué | Annonce liée du 07.12, `Kgrav6fSkDrHieDR93ho1k` ; fichier sans date interne de création | Texte et QA codés en dur ; écritures de fichiers/mémoire/ticket si lancé ; pas générateur multi-chapitres ; non exécuté |
| **G38** | [Chapitre premier — Le temps des choses lentes](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/chapitre-01-la-nature.md) | FR, intrusion EN | Complet ; Markdown, 9 802 octets | Annonce liée du 06.12, `KFGv5mRwX2qFkQMVhS3wSf` ; date interne absente | LIT-05 ; un chapitre Lila, imperfections conservées ; ne prouve pas la chaîne de production |

### 3.3. Documents de résultats et surfaces qui les annoncent

| ID | Titre / variante et lien local | Langue | Présence / format effectif | Date documentaire / provenance spécifique | Limites |
|---|---|---|---|---|---|
| **G01** | [portal-content.js — fiches Writer](../../evidence/sources/yos/04_INTERFACES/cockpit/portal-content.js) | FR | Extrait numéroté de JS, texte Markdown, 2 742 octets | Snapshot commun ; lignes originales dans le fichier | Inventaire de surface, pas preuve de disponibilité d’un moteur ou de contenu |
| **G04** | [Supervision autonome 24/7 — passages Writer](../../evidence/sources/yos/06_RUNBOOKS/v0.4/AUTONOMOUS-247-MONITORING.md) | FR | Extrait Markdown, 1 376 octets | v0.4, décembre ; date du blob non donnée | Positionne Writer en Heavy Track ; pas trace d’un essai littéraire |
| **G05** | [Backlog v0.4](../../evidence/sources/yos/06_RUNBOOKS/v0.4/BACKLOG-V0.4.md) | FR | Complet ; Markdown, 5 355 octets | Document se rapportant aux preuves des 06–07.12 | Annonce chapitre 1 793 mots et ambition outline→chapitres→EPUB/PDF ; backlog, pas capacité livrée |
| **G06** | [Rapport d’orchestration Méga-Prompt](../../evidence/sources/yos/06_RUNBOOKS/v0.4/MEGA-PROMPT-ORCHESTRATION-REPORT.md) | FR | Complet ; Markdown, 5 159 octets | Rapport v0.4.2 du 07.12 | Onze tickets listés clos, **YWO-111 absent de la liste et encore proposé ensuite** ; signatures QA déclaratives |
| **G07** | [Registre d’URLs — Writer et Lila](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/URL-REGISTRY.md) | FR | Extrait Markdown, 1 384 octets | Lignes originales 38–42 | Distingue chapitre Lila 1 793 mots et manuscrit existant ~17 kB ; statut de lien historique, pas vérification réseau actuelle |
| **G08** | [Configuration du registre d’URLs — extrait](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/config/url-registry.json) | FR, identifiants EN | **Texte d’extrait**, non JSON complet, 2 089 octets | Lignes originales notamment 26, 29–30 | Distingue `chapter_generated` et `manuscript_legacy` ; aucune copie d’export supplémentaire |
| **G09** | [Backlog Paperclip — entrée YWO-111](../../evidence/sources/yos/08_LOGS/session-ledger/2026-11/v04_backlog_paperclip.json) | FR | **Texte d’extrait**, non JSON complet, 973 octets | Chemin contient 2026-11 ; contenu v0.4, ticket lignes originales 88–91 | Le chemin ne date pas une exécution ; définit le besoin multi-chapitres, ne démontre pas sa réalisation |
| **G10** | [Ledger de clôture V1 du 26 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/MANUS-SESSION-20261126-YOS-V1-CLOSURE.md) | FR | Complet ; Markdown, 3 150 octets | 26.11 explicite | Writer « sous quarantaine, PID suspendu, tests v7 verts » : receipt documentaire, pas logs complets des tests |
| **G11** | [Ledger HERMES V1 / migration](../../evidence/sources/yos/08_LOGS/session-ledger/SESSION-HERMES-YOS-V1-2026-11-10.md) | EN principalement | Complet ; Markdown, 1 982 octets | 10.11 explicite | Reprend Whispers 2 842 mots et pause 2–24, timeouts recommandés ; pas le manuscrit ni ses fondations |
| **G12** | [Cockpit hub — fragments studios](../../evidence/sources/yos/09_WEB/cockpit-hub/index.html) | FR | Extrait d’HTML sous enveloppe Markdown, 4 131 octets | Lignes originales notamment 311–324 | Pause affichée, bouton désactivé, ancien libellé « nouveau thème en un clic » ; fichier complet non acquis |
| **G13** | [Console run-trace — fragments Writer](../../evidence/sources/yos/09_WEB/cockpit-hub/run-trace.html) | FR | Extrait d’HTML, texte Markdown, 3 028 octets | Assertions liées aux annonces du 07.12 ; lignes originales 491–492, 513–515 | Déclare +15 % et deux chapitres, sans métriques ou texte ; pas la console complète ni les PNG/MP3 associés |
| **G15** | [Ancienne baseline racine — extraits](../../evidence/sources/yos/CURRENT-OPERATING-BASELINE.md) | FR | Extrait Markdown, 2 253 octets | Checkpoints de novembre ; date du blob non donnée | Annonce Whispers et pause 2–24 ; ne prime pas sur les décisions/barrières plus explicites |
| **G29** | [Statut YOS V1 20261110 — extraits](../../evidence/sources/yos/docs/YOS-V1-STATUS-20261110.md) | FR | Extrait Markdown, 2 192 octets | 10.11 dans le titre | Conserve Whispers au stade concept/fondation lente ligne originale 75 ; pas contradiction à effacer au profit d’une annonce ultérieure |
| **G33** | [Baseline opérationnelle détaillée — extraits](../../evidence/sources/yos/docs/status/CURRENT-OPERATING-BASELINE.md) | FR | Extrait Markdown, 13 815 octets | Checkpoints 09–10.11 conservés avec lignes originales | UI quatre phases, routes et pause annoncées ; fragment historique, pas constat actuel de l’hôte |

### 3.4. Gouvernance, contexte et pièces hors production littéraire

| ID | Titre / variante et lien local | Langue | Présence / format effectif | Date documentaire / provenance spécifique | Limites |
|---|---|---|---|---|---|
| **G03** | [PRÉCIPITATION — connaissance distillée](../../evidence/sources/yos/05_KNOWLEDGE_DOMAINS/yos/distilled/precipitation_writing.md) | FR / EN | Complet ; Markdown avec frontmatter, 1 051 octets | First seen 14.10 ; last seen 15.10 ; trois IDs de sessions dans les métadonnées | **Projet d’écriture distinct**, 12 piliers civilisationnels / sept chakras ; aucun manuscrit, pas un RETEX de défaillance Writer malgré le mot « précipitation » |
| **G14** | [AGENTS — consignes Writer extraites](../../evidence/sources/yos/AGENTS.md) | FR | Extrait Markdown, 2 014 octets | Snapshot commun ; date du blob non donnée | Consignes de gouvernance, pas preuve de production ou autorisation d’exécuter les outils historiques |
| **G30** | [OVERVIEW — état Writer](../../evidence/sources/yos/docs/architecture/OVERVIEW.md) | FR | Extrait Markdown, 3 324 octets | Ligne originale 629 : décision du 07.12 | Quarantaine documentaire levée, génération toujours bloquée jusqu’à GO distinct ; pas architecture complète |
| **G31** | [Delta chaîne YOS — archive et levée documentaire](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md) | FR | Extrait Markdown, 7 974 octets | Titre 29.11, addenda 01.12 et 07.12 | Archive AutoNovel 1,96 Mo seulement décrite ; §42 conserve 503/409 et code 78, état hôte à revérifier ; pas archive binaire acquise |
| **G32** | [Decision Ledger — Writer Studio](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md) | FR | Extrait Markdown, 2 000 octets | Décision Yan 07.12, 09:43 Europe/Zurich, carte pt553u | Levée documentaire, ne restaure ni fichiers/processus ni runtime ; pas GO de génération |
| **G34** | [Decision Registry — Writer](../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml) | FR | Texte d’extrait YAML, 2 461 octets | Décision `DEC-2026-12-07-writer-studio-quarantaine-levee` | Identité et décision de registre, pas qualification technique |
| **G35** | [Project Registry — NEW:writer-studio](../../evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml) | FR, clés EN | Texte d’extrait YAML/JSON, 1 285 octets | Inscription 07.12 ; lignes originales 4065–4078 | `project_id: null`, `canonical_repository: null`, `REVIEW_REQUIRED` dans ce snapshot ; le dépôt dédié de consolidation autorisé ensuite ne doit pas être antidaté |
| **G36** | [Project Index — Writer Studio](../../evidence/sources/yos/ppm/views/PROJECT-INDEX.md) | FR | Extrait Markdown, 4 389 octets | Index et décision du 07.12 | Clé `NEW:writer-studio`, parent `YW-000100`, pas identité YW acceptée ; ne définit pas un nouveau moteur |

Les trois tableaux couvrent les **38 entrées** du manifeste, pas 38 livraisons produit. La seule duplication binaire explicitement identifiée entre ces entrées est G17/G20 ; des extraits de documents différents peuvent, eux, reprendre les mêmes phrases ou annonces sans devenir des preuves indépendantes.

## 4. Empreintes et volumétrie des pièces littéraires

### 4.1. Identité binaire vérifiée

| Objet | Blob Git | SHA-256 des octets acquis |
|---|---|---|
| **G18 — Temporal Notation** | `5f8e34295b589dacdbc1388ce82ba700652f6051` | `30443c033183bf9b4d8b6d2bae9786a00e47fd99bba799587c4ce7d7e4c91f7b` |
| **G38 — Nature / Lila** | `237985ab6c92819a7ad04733d44d8409e9d2cefe` | `974bc02812af9be9186053d91a526cbe8d5eac2b716cf7098eed5d1c9279ad31` |
| **G37 — Python complet** | `0fb71965453feec1d43b8e8dc0443c121b2569f8` | `ec9510a30294efc079de1ae8e233ff7cf525704acefdc370675ba36931b7a5b8` |
| **LIT-06 — seule valeur de CHAPTER_1_TEXT** | Pas de blob autonome : sous-ensemble de G37 | `9c2029b3c8d53c3934cfd33f72b94b653811fe0cee37347bb9fc27d97aee9a61` |
| **G19 — PNG AutoNovel** | `0cb2fd5d8dcb2427c6fb03520346f84105a934fc` | `fd6f7a4bb07c9904e4d6d4c1b3f9e03adeac6a9704f5b7cc614c32b7032b9133` |

La valeur de `CHAPTER_1_TEXT` a été obtenue en analysant la syntaxe du fichier et en lisant son littéral, **sans importer/exécuter le programme et sans écrire de nouvel export**. Son hash n’est donc pas celui d’un `manuscrit.md` récupéré sur un runtime.

### 4.2. Comptage sans code produit

| Périmètre | Octets | Caractères | Lignes `splitlines()` | Unités `split()` |
|---|---:|---:|---:|---:|
| G18, fichier complet | 17 221 | 17 177 | 193 | 2 978 |
| G18, du titre anglais à la fin | — | — | — | 2 972 |
| G38, fichier complet | 9 802 | 9 592 | 67 | 1 793 |
| LIT-06, littéral Markdown complet | 3 348 | 3 261 | 28 | 550 |
| LIT-06, prose seule | — | — | — | 495 |

Les 38 fichiers Git ont été comparés aux empreintes locales du manifeste : aucune divergence relevée. Pour le PNG, l’empreinte `sha256` du manifeste est utilisée directement. Ces vérifications ne calculent ni « qualité littéraire », ni « cohérence 98 % », ni coût historique, et ne valident pas les services.

## 5. Catalogue des livrables annoncés mais non récupérés

La provenance des annonces est le [snapshot HERMES](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), IDs donnés ci-dessous, ou les documents Git explicitement liés. Tous les chemins historiques restent des **indices de récupération**, pas des instructions à exécuter ni des liens locaux garantis.

| ID | Titre / variante du livrable | Langue / format annoncé | Date et provenance | Présence effective | Limites / besoin documentaire |
|---|---|---|---|---|---|
| **M01** | Dépôt AutoNovel amont installé, README, environnement uv Python 3.12 | Code Python, docs EN ; environnement | 09.11, `ZGfgOp8YKejWrMSIimjKNE` ; chemin `~/yos/apps/autonovel` | Quelques UI/export seulement ; **pas le dépôt complet** | Pas de preuve locale complète de l’installation ou de ses dépendances ; ne pas prétendre reprendre l’upstream acquis |
| **M02** | `seeds.txt`, `seed.txt`, liste des 20 concepts et concept courant | Texte ; EN visible pour Cartography | 09.11, `KuiHPvlc4KsplfxbRWWrmm`, `mxzz3NZl12vwNMWbttZSMM` | Titre/aperçu Cartography dans G19 ; fichiers absents | Aucun comptage exact des concepts ni chaîne de sélection récupérée |
| **M03** | Fondation Cartography : `world.md`, `characters.md`, `outline.md`, `canon.md` | Markdown ; langue non inspectable | 09.11, `mxzz3NZl12vwNMWbttZSMM` | Absente | Volumes 31k/30k/102k/46k sans unité explicitée ; outline 25 chapitres annoncé ; scores 9/10 sans rapport |
| **M04** | Empreinte de voix `voice_fingerprint.py` | Python | 09.11, `Nvzgz8OyflezGHeaHMzOt7` | Absente | Mention d’une étape officielle, pas preuve de calcul ou d’usage effectif |
| **M05** | Wrapper `api_client.py`, `draft_chapter.py`, ancien `run_pipeline.py`, ancien `writer_new_theme.py` | Python | Annonces 09–10.11 ; logs visibles G19 ; G25 | Non récupérés ; seuls lanceurs de refus G26/G28 acquis | Les substituts code 78 ne sont pas les anciens moteurs ; impossible d’auditer ici limites/coûts/reprise de l’upstream |
| **M06** | QA fondation 9/10, lore 9/10 ; édition adversariale ; 420 mots supprimables ; panel lecteurs | Rapports/notes, format non acquis | 09.11, `mxzz3NZl12vwNMWbttZSMM` | Absents | Aucun avant/après ni preuve que les coupes ont été appliquées |
| **M07** | `export_book.py` et sorties `novel.tex`, `manuscrit.epub`, manifest d’export | Python, LaTeX, EPUB, JSON ; MD | 09.11, `Nvzgz8OyflezGHeaHMzOt7` | Seul MD G18 acquis | EPUB annoncé sous condition de pandoc ; aucun EPUB, PDF ou TEX dans le corpus ; ne pas fabriquer ces formats comme récupération historique |
| **M08** | Concept/fondation Whispers ; manuscrit *The House of Bells* | Texte/Markdown annoncé ; langue non vérifiée | 10.11, `hbbKWzmDskWqlTajLuNWbF`, `cXvpyAAsCIMNaq8pmrykoU` | Déclarations seulement, voir LIT-03/04 | Concept 1 126 caractères, fondations et 2 842 mots non recomptables |
| **M09** | `state.json`, logs de phases, `writer_status.json` historiques de l’essai AutoNovel | JSON / texte | UI et annonces 09–10.11 ; compteurs lecteurs | Absents, sauf fragments visibles du log dans G19 | Pas d’association sortie→run→date→modèle→coût ni de preuve de pause automatique |
| **M10** | Serveur du hub et routes Writer : `server.py` | Python | 09.11, `cycXL9HM2UB16BkKrdbKRc` ; tests G23 | Absent de l’acquisition | Le test HTTP lit `../server.py`, mais ce candidat n’est pas acquis ; ne pas lancer les tests pour compenser |
| **M11** | Reçus de tests isolés et « 8/8 suites v7 OK » | Format non précisé ; logs possibles | 26.11, `Rzp16GrKIQUmPnt7p6g1W5` ; G10 | Annonce, tests sources partiels présents | Pas de reçu daté, stdout complet ou mapping vers les suites récupérées |
| **M12** | Archive `autonovel.tar.gz`, `.env` exclu, HEAD `2898751`, sept fichiers modifiés | TAR.GZ, 1,96 Mo annoncé | Note G31, lignes originales 755–758, 01.12 | Archive non récupérée | Une empreinte d’archive décrite n’est pas l’archive ; aucun secret à rechercher ou importer dans le dépôt public |
| **M13** | Dossier rollback des anciens lanceurs et scope de quarantaine | Fichiers hôte / état processus | G25 ; G31, lignes originales 1486–1487 | Descriptions seulement | Pas des livrables publics acquis ; état hôte non inspecté ; ne pas signaler ou reprendre les processus |
| **M14** | Export séparé du texte Maïa : `autonovel-exports/manuscrit.md` | Markdown FR | 07.12, `Kgrav6fSkDrHieDR93ho1k` | Texte embarqué G37 seulement | Ne pas confondre avec le fichier anglais de même basename ; pas de preuve d’exécution/export |
| **M15** | `manifest.json` et `writer_status.json` écrits par le démonstrateur | JSON FR/EN | G37, lignes 75–119 | Structures lisibles dans le code, **aucun JSON exporté acquis** | Une date runtime et un score fixes ne sont pas des résultats mesurés ; un chapitre seulement prévu |
| **M16** | Manuscrit Ch1 *La Toile Invisible* + Ch2 *Le Miroir d’Eau* | Markdown FR annoncé, 3 130 mots | 07.12, `Z9ufO548WkWmrwqBcQu2Fc`, `Zgo4kRZyKRNM7Vl28AEn47` | Déclaration seulement ; LIT-07 | Aucun texte de chapitre 2, aucun export de cette variante ; pas à compter comme livré |
| **M17** | Manifeste narratif de dix chapitres, arcs et symboles | JSON | 07.12, `Z9ufO548WkWmrwqBcQu2Fc` | Absent | Ne correspond pas au manifest à un chapitre codé dans G37 ; aucune structure dix chapitres acquise |
| **M18** | QA 98/100, gain +15 %, rappels mémoire 0,94/0,96/0,98, ingestion `manuscrit_ch1_ch2`, tuning SOUL v0.4.3 | Traces, évaluations/diffs, format non acquis | 07.12, `Z9ufO548WkWmrwqBcQu2Fc` ; G13 | Annonces textuelles seulement | Aucun journal d’appel, grille, mesure de référence ou diff de profil ; ne pas convertir les mentions UI en télémétrie |
| **M19** | `trace_latest_run_v04.png` / `.svg`, 5 880 × 3 920 px / 140 DPI annoncés ; `render_latest_run_trace.py` | PNG, SVG, Python | 07.12, `Z9ufO548WkWmrwqBcQu2Fc` | Non récupérés | Ne pas confondre avec le PNG G19 d’AutoNovel, qui est une autre image de novembre |
| **M20** | Console `run-trace.html` complète et `index-proof.html` | HTML | 07.12, `Kgrav6fSkDrHieDR93ho1k`, `Z9ufO548WkWmrwqBcQu2Fc` | Extrait G13 seulement pour run-trace ; index-proof absent | La page complète, son JS et ses données ne sont pas acquis ; le catalogue ne la qualifie pas d’opérationnelle |
| **M21** | `lakshmi_brief.mp3`, `ganesha_brief.mp3` | MP3, français annoncé | 07.12, `Z9ufO548WkWmrwqBcQu2Fc`, `Zgo4kRZyKRNM7Vl28AEn47` | Liens/mentions, aucun audio acquis | Comptes-rendus vocaux, **pas un audiobook du roman** ; ni qualité audio ni contenu vérifiés |
| **M22** | Preuves générales de chaîne `multiagent_scenario_proof.json`, `parallel_proof.json`, `chain_full_proof.json`, `llm_parallel_proof.json`, `real-flow.json` | JSON / traces | 06.12, `KFGv5mRwX2qFkQMVhS3wSf`, `H2Q4yLfxXtZi0GYvqUrJfb` | Non récupérées ici | Preuves générales citées, pas nécessairement un run Writer ; aucune portée littéraire transférée par défaut |

### 5.1. Formats promis, démontrés ou simplement possibles

| Format | État dans le corpus Writer |
|---|---|
| **Markdown** | Deux fichiers littéraires complets G18/G38 ; une valeur littérale Markdown dans G37 ; autres variantes seulement annoncées |
| **JSON d’export** | Manifest et statut décrits/codés, mais aucun fichier runtime exporté acquis ; JSON Manus/manifeste Git sont des preuves de source, pas exports d’un roman |
| **HTML/JS** | UI/lecteurs complets ou extraits réellement acquis ; aucun backend complet ; leur présence ne prouve pas un déploiement actif |
| **PNG** | Une capture AutoNovel de novembre effectivement acquise ; pas les infographies de décembre |
| **LaTeX / EPUB / PDF** | Capacités et exports évoqués, aucun exemplaire Writer acquis |
| **Audio MP3 / audiobook** | Comptes-rendus MP3 annoncés mais absents ; audiobook évoqué pour AutoNovel amont, aucune narration du roman récupérée |
| **ZIP / TAR.GZ** | Archive AutoNovel décrite mais absente ; pas d’archive du projet littéraire récupérée dans les sources locales |

## 6. Sources de conversation et traçabilité documentaire

### 6.1. Pièces réellement consultables

| ID | Pièce / langue | Présence et format | Date / provenance | Limites |
|---|---|---|---|---|
| **SRC-01** | [HERMES — extraits Writer](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md), français principalement | Markdown de sélection + [JSON structuré](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json) | Messages de novembre à décembre 2026, IDs et timestamps conservés | 179 messages dans la sélection complétée, pas les 1 863 messages visibles intégralement publiés ; assertions assistant non preuves d’exécution |
| **SRC-02** | [Conversation auxiliaire Hafrg…](../../evidence/sources/manus/HafrgZRYXoSZNHpbc6xnyV.md), FR | Quatre messages + [JSON](../../evidence/sources/manus/HafrgZRYXoSZNHpbc6xnyV.json) | 29.11 et 03.12 ; `kWaeFLEzoJQuT7emdJS67p` et `onlFJKuma0FqEKCF7fQSw6` situent Avatar à côté de Writer | Pas d’essai littéraire Writer additionnel. L’audit Ink/Avatar ne devient pas une preuve de moteur Writer |
| **SRC-03** | [Couverture d’acquisition](../../evidence/sources/manus/coverage.json) | JSON complet | Pagination complète déclarée ; HERMES 17 pages, 3 210 événements, 1 863 messages visibles ; sélection complétée 53 correspondances / 179 retenus | Le raw export n’est pas committé ; un résultat de recherche sans correspondance ne prouve pas absence universelle |
| **SRC-04** | [Manifeste Git](../../evidence/sources/git-manifest.json) | JSON complet, 38 entrées | Révision `551cab7bf59be2cc0f047c7647948fc3a64cb324`, source_path/blob/hash/mode de copie | Source de provenance historique, pas inventaire d’un runtime installé dans ce dépôt |
| **SRC-05** | Autres sélections de conversations : [FcFK…](../../evidence/sources/manus/FcFK8GJLnNsBPAZS5vCvpF.md), [KWY…](../../evidence/sources/manus/KWYwsH9aCbTvLX4HMZDpwC.md), [gzX…](../../evidence/sources/manus/gzXUzRrnbFy6tiq5qbVwut.md), [mVr…](../../evidence/sources/manus/mVr8bTfFsuaB8eQMnm8hEQ.md), [x9Ai…](../../evidence/sources/manus/x9AiFeihk37mJojhvT7zRg.md) | Fichiers de sélection vides de messages Writer, avec pendants JSON | Couverture détaillée SRC-03 | Pistes négatives de cette acquisition ; aucun livrable à inventer à partir d’un titre de conversation |

Une seule référence de pièce jointe est conservée dans HERMES : message `ABX3acWXqYuVb8u4nPaiV2`, type image, ancien nom `1-Screenshot_20261109_192009_Brave.jpg`. **Ses octets ne sont pas présents dans le corpus fourni.** Ce n’est pas le PNG G19 et cela ne crée pas une deuxième capture consultable. Les chemins de pièces jointes historiques ne sont pas des liens de fichier garantis dans ce dépôt.

### 6.2. IDs de message essentiels pour les œuvres

| Objet | IDs dans SRC-01 |
|---|---|
| AutoNovel amont, installation et limites initiales | `kSmfEtCf8yYESneMjNWSRJ`, `LF6aqtQJpX3LWjJpXseYXH`, `ZGfgOp8YKejWrMSIimjKNE`, `ZtArA56BCf6YPWV7eMKFHX`, `KuiHPvlc4KsplfxbRWWrmm`, `kvBDbRJga5Nimyhab8ogR8` |
| Cartography / chapitre anglais de 2 972 mots | `mxzz3NZl12vwNMWbttZSMM`, `AvshZ5AW9ZKvRghmTD8HaG` |
| Renommage, borne d’un chapitre et thème nature | `WaNFZp8Cf6v96FrEmB8MzN`, `ZsgciP3NJDQlFJJEegU5fc`, `87gq6P9u3gUXFDRtmNpAFD` |
| Whispers : concept, timeout et livraison annoncée | `hbbKWzmDskWqlTajLuNWbF`, `HtA5LAVEGjS4ZFMPSUFdhi`, `7Xd3knP393D2oDhZq3Y9eF`, `cXvpyAAsCIMNaq8pmrykoU`, `zjZSa5Mattn0HZcONRKJDZ` |
| Pause, transfert et quarantaine | `KTJF6sERVikUpDOQHwZn5Q`, `Rzp16GrKIQUmPnt7p6g1W5`, `bh7YkRW1QOn5xkFnh1ogl6` |
| Nature / Lila | `KFGv5mRwX2qFkQMVhS3wSf`, `6JelmLy3Uddktfnr4fQmBz`, `H2Q4yLfxXtZi0GYvqUrJfb` |
| Maïa et expansion à deux chapitres | `Kgrav6fSkDrHieDR93ho1k`, `Z9ufO548WkWmrwqBcQu2Fc`, `Zgo4kRZyKRNM7Vl28AEn47` |

Les suffixes de forks reprenant exactement le même texte à la même date sont des traces de conversation, pas des éditions du manuscrit. Le rapport d’essais détaille le comptage de déduplication exact de la sélection.

## 7. Hors-périmètre à ne pas absorber dans les livraisons Writer

La présentation initiale rapproche AutoNovel de « 22 modules de prose » ELYSIUM (`kSmfEtCf8yYESneMjNWSRJ`). Aucun de ces modules n’est acquis comme livrable Writer dans ce corpus. **PRÉCIPITATION** (G03) est une fiche de projet d’écriture différente, pas un manuscrit de Lila/Maïa et pas un essai d’AutoNovel. L’intégration **Avatar Studio** de SRC-02 est une décision d’écosystème, pas une nouvelle variante Writer ; ni la mention de **Whisper** dans la chaîne vocale ni l’alias **Whispers of the Willow** ne désignent le même objet. Les graphes, MP3 de briefs et preuves de chaîne générale ne constituent pas des chapitres de roman.

Les messages multi-sujets HERMES renvoient aussi à de nombreux rapports d’infrastructure, coffres, migrations, comptes et ports. Ils ne sont pas élargis artificiellement en catalogue Writer. Seules leurs pièces ayant un lien explicite avec les essais, le manuscrit, les interfaces, la pause et les livraisons Writer sont listées ici.

## 8. Bilan de récupération et points manquants prioritaires

**Acquis sans ambiguïté :** deux fichiers littéraires Markdown complets ; un texte français embarqué dans un démonstrateur ; une capture PNG ; des sources d’UI/lecteurs/tests/barrières ; des documents et messages qui permettent de suivre les annonces et décisions. **Non acquis :** manuscrit Whispers, deux chapitres annoncés le 7 décembre, fondations, QA indépendante, manifests runtime, exports EPUB/PDF/TEX, données de run et backend complet.

Une reprise fidèle doit conserver séparément ces quatre identités : **Temporal Notation / Ysolde**, **Whispers / The House of Bells annoncé**, **Nature / Lila**, **Maïa / constante Python**. Le catalogue ne donne aucun ordre de relance et n’autorise aucune mutation. La [décision de levée documentaire](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), lignes originales 3–11, conserve un **GO runtime distinct** et les barrières techniques. Le dépôt présent sert à transmettre les preuves, pas à transformer les annonces en exécutions validées.
