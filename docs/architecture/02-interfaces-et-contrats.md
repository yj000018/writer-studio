# Interfaces et contrats de Writer Studio

> **Statut : récupération et analyse statique, 7 décembre 2026.** Les sections 1 à 8 décrivent des consommateurs frontend, des assertions de tests ou un démonstrateur présents dans le corpus. La section 9 contient exclusivement des **contrats proposés, nouveaux, non acceptés et non implémentés**. Rien dans ce document n’autorise un appel, une génération, le retrait d’une barrière ou un déploiement.

## 1. Comment lire les contrats retrouvés

### 1.1. Trois forces de preuve, pas une API certifiée

Un appel `fetch` montre ce qu’une page **demande ou suppose**, pas ce que le serveur garantit. Une assertion montre ce qu’un test **exige**, pas le résultat d’une exécution actuelle. Une écriture Python montre ce que ce script **prépare ou tente de produire**, pas ce qu’un serveur a réellement servi.

La présente analyse n’a exécuté aucun code ni test. Le serveur `YOS0/runtime/ui/hub/server.py`, chargé par le test HTTP, **n’est pas une entrée du manifeste acquis**. On ne peut donc pas fusionner les contrats frontend, fixtures et assertions en une certification de l’API effective. [C00, C05]

| Code de provenance | Sens dans ce document |
|---|---|
| **OBS-UI** | Attente ou comportement directement visible d’une interface HTML/JS acquise |
| **OBS-TEST** | Requête et résultat exigés par un test acquis, non exécuté ici |
| **OBS-CLI** | Refus directement visible dans un lanceur acquis |
| **OBS-DEMO** | Forme de données ou effet de bord lisible dans le démonstrateur Python |
| **HIST** | Contrat ou capacité seulement annoncé dans l’historique |
| **PROP** | Proposition nouvelle, non acceptée et non implémentée |

Les IDs `OBS-*`, `GAP-*` et `PROP-*` servent à reprendre une discussion sans ambiguïté ; ils ne sont pas des identifiants historiques de ticket ou de schéma. Les IDs de messages historiques sont conservés explicitement lorsqu’ils motivent une décision.

### 1.2. Référentiel local de sources

| ID | Lien relatif | Localisation et portée |
|---|---|---|
| C00 | [Manifeste Git](../../evidence/sources/git-manifest.json) | SHA amont `551cab7bf59be2cc0f047c7647948fc3a64cb324` ; provenance, modes de copie et fichiers acquis |
| C01 | [AutoNovel POC](../../evidence/sources/yos/YOS/poc/yos-v0.3/apps/autonovel-ui/autonovel.html) | Lignes 38–68, contrat frontend initial |
| C02 | [AutoNovel runtime](../../evidence/sources/yos/YOS0/runtime/apps/autonovel/autonovel-hub-ui.html) | Lignes 43–69, contrat frontend plus récent ; copie identique [dashboard](../../evidence/sources/yos/YOS0/runtime/dashboards/autonovel.html) |
| C03 | [Lecteur historique](../../evidence/sources/yos/YOS0/runtime/ui/hub/writer/index.html) | Lignes 24–37, API d’état et manuscrit |
| C04 | [Lecteur portail](../../evidence/sources/yos/04_INTERFACES/cockpit/studios/writer/index.html) | Lignes 29–42, statut réduit et repli ; [contenu portail](../../evidence/sources/yos/04_INTERFACES/cockpit/portal-content.js), L495–501 |
| C05 | [Tests HTTP](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test_writer_http.py) | Lignes 21–223, serveur candidat absent du lot, fixtures et assertions |
| C06 | [Test du lecteur](../../evidence/sources/yos/YOS0/runtime/ui/hub/tests/test-writer-reader.cjs) | Lignes 1–16, exécution simulée JS en VM dans le test, pas un test de navigateur réel |
| C07 | [README barrières](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/README.md) | Lignes 3–5 ; [pipeline](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/run_pipeline.py), lignes 5–7 ; [thème](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/writer_new_theme.py), lignes 5–7 |
| C08 | [Test des lanceurs](../../evidence/sources/yos/YOS0/runtime/writer/paused-entrypoints/test_paused_entrypoints.py) | Lignes 13–27, code 78 et absence de résultat exigés |
| C09 | [Démonstrateur natif](../../evidence/sources/yos/tools/writer_studio_engine.py) | Lignes 17–168, données fixes, écritures et effets mémoire/Paperclip |
| C10 | [Hub](../../evidence/sources/yos/YOS0/runtime/ui/hub/index.html) | L295–312, UI suspendue ; [cockpit intermédiaire](../../evidence/sources/yos/09_WEB/cockpit-hub/index.html), L311–324 |
| C11 | [Décision de quarantaine](../../evidence/sources/yos/ppm/registries/DECISION-REGISTRY.yaml) | L163–176 ; [delta d’architecture](../../evidence/sources/yos/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md), L1481–1488 |
| C12 | [Conversation principale](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.json), [version lisible](../../evidence/sources/manus/ZUU5AMMznXF4YKNXbsc572.md) | Demandes et annonces par ID de message |
| C13 | [Registre d’URL](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/URL-REGISTRY.md) | L37–42 ; [version machine, extrait](../../evidence/sources/yos/06_RUNBOOKS/yos03-proof/config/url-registry.json), L25–30 |
| C14 | [Registre projet](../../evidence/sources/yos/ppm/registries/PROJECT-REGISTRY.yaml) | L4064–4078 ; [index](../../evidence/sources/yos/ppm/views/PROJECT-INDEX.md), L29–30 ; [règle PMO](../../evidence/sources/yos/docs/decisions/DECISION-LEDGER.md), L13–17 |

Dans les fichiers d’extraits, `L…` désigne la ligne de la source originale, pas le numéro de ligne local de la copie. La [reconstitution d’architecture](01-architecture-retrouvee.md) donne le contexte, les flux et les écarts de périmètre.

## 2. Routes de pages et frontières d’origine

### 2.1. Cartographie observée

| ID | Route / cible | Surface acquise | Nature du contrat et dépendances |
|---|---|---|---|
| OBS-PAGE-01 | `autonovel.html` | Deux variantes AutoNovel | Route historique annoncée dans C12 ; HTML acquis, mapping serveur non acquis |
| OBS-PAGE-02 | `/writer/` | Lecteur Hub historique | OBS-UI : état `/api/writer-status` + Markdown `/autonovel-exports/manuscrit.md` |
| OBS-PAGE-03 | `/studios/writer/` | Lecteur du portail | OBS-UI : seul statut `/api/studios/writer-status` ; aucun chargement du manuscrit |
| OBS-PAGE-04 | `/` | Retour cockpit depuis le lecteur historique | Le lien « Actualiser » retourne aussi à `/`, il ne relance pas les fetch dans cette page |
| OBS-PAGE-05 | `/#/projects/studios` | Retour aux studios depuis le portail | Navigation par fragment côté portail, distincte des routes Hub |
| OBS-PAGE-06 | Autre origine, chemin `/writer/` | Repli du portail vers le Hub historique | Lien absolu littéral ; dépend du service Hub et de l’accès à son réseau historique |

Sources : C01/C02 pour AutoNovel ; C03 lignes 22–37 ; C04 lignes 24–42 ; C10 L147 et L299–310 ; C12 messages `KuiHPvlc4KsplfxbRWWrmm`, `Nvzgz8OyflezGHeaHMzOt7`.

Les API utilisent des chemins racine (`/api…`) : déplacer simplement le HTML sous un autre préfixe ou une autre origine ne déplace pas son backend. Les anciennes pages AutoNovel supposent le Hub à leur origine, tandis que la page du portail suppose une API de statut différente. Il n’y a dans ces fichiers ni `baseUrl` configurable, ni couche d’adaptation qui réconcilie les deux. [C01–C04]

### 2.2. Absence de parité du portail

Le lecteur portail indique explicitement que le manuscrit live n’est pas servi en même origine. Son `#art` reste un texte fixe. Le booléen `s.manuscript` est employé uniquement pour écrire « oui/non » dans les métadonnées : il n’active aucun fetch supplémentaire. La carte du portail confirme que les API live Hub ne sont pas proxyfiées. **Ne pas déduire un proxy manuscrit de la seule présence de `/studios/writer/`.** [C04]

Aucun client frontend acquis ne transmet d’en-tête d’autorisation explicite. Les lectures sont en même origine ; les règles de cookies du navigateur peuvent s’appliquer, mais elles ne sont ni décrites ni configurées dans ces pages. Cela ne prouve ni l’existence d’une session authentifiée, ni l’absence d’authentification serveur. CORS, CSRF, TLS, contrôle d’accès et headers de sécurité ne sont pas auditables sans serveur/configuration acquis. [C00–C05]

## 3. API AutoNovel : contrats frontend et tests conservés

### 3.1. API multifonction `/api-autonovel/run`

Les deux consoles construisent une chaîne de query puis appellent `fetch('/api-autonovel/run?' + q)`, sans méthode explicite : il s’agit donc de **GET**, y compris pour sélectionner, démarrer et arrêter. Le contrat historique mélange consultation et commande. [C01 lignes 60–66 ; C02 lignes 58–68]

| ID | Méthode et action | Paramètres visibles | Réponse consommée / exigée | Effet ou refus |
|---|---|---|---|---|
| OBS-AN-01 | `GET /api-autonovel/run` sans action | Aucun | OBS-TEST : 200, état imbriqué, `running`, `has_seed`, `log` | Consultation par défaut attendue ; fixture avec phase `review` |
| OBS-AN-02 | `GET …?action=status` | `action=status` | OBS-UI : JSON, formes différentes détaillées ci-dessous | Rafraîchissement périodique toutes les 5 s |
| OBS-AN-03 | `GET …?action=list` | `action=list` | OBS-UI : `concepts[]` avec `title`, `preview` ; POC consulte aussi `ok` | Catalogue de concepts |
| OBS-AN-04 | `GET …?action=select` | POC `idx=N` ; runtime/test `i=N` | OBS-TEST pour `i=0` : `{"ok":true,"selected":0}` | Écrit le contenu sélectionné dans `seed.txt` selon le test |
| OBS-AN-05 | `GET …?action=start` | `phase`, POC `max_cycles`, runtime `cycles` | OBS-UI ignore le détail de la réponse ; OBS-TEST exige 503 | Génération fermée, même si phase invalide |
| OBS-AN-06 | `GET …?action=stop` | `action=stop` | OBS-TEST exige 409 | Refus de signaler un processus pendant la quarantaine |
| OBS-AN-07 | `GET …?action=outputs` | Aucun autre paramètre | OBS-UI : `outputs[]` avec `name`, `size` ; OBS-TEST : 200 et présence de `manuscrit.md` | Liste des exports |
| OBS-AN-08 | `GET …` avec logs | Test exact `action=status&action=logs` | OBS-TEST : 200 et corps texte `synthetic log` | Le test implique un dispatch logs ; l’action simple `action=logs` n’est pas directement assertée |
| OBS-AN-09 | `GET …?action=unknown` | Action inconnue | OBS-TEST : 400 | Rejet attendu ; corps non spécifié par ce test |

Sources : OBS-AN-01/03/04/07/08/09 C05 lignes 154–176 ; OBS-AN-05 C05 lignes 144–152 ; OBS-AN-06 C05 lignes 178–185 ; tous consommateurs C01/C02.

**Sélection : ce n’est pas de la lecture seule.** Dans l’UI runtime, `loadList()` remplit le `<select>` puis appelle `pickConcept()`. Cette fonction envoie `action=select&i=…`, avec valeur 0 par défaut. Le chargement ou le rechargement du catalogue peut ainsi écrire la graine courante, y compris après une génération de nouveaux concepts. La sélection affichée n’est pas rechargée depuis un identifiant canonique de sélection serveur dans ce fichier. [C02 lignes 61–63 ; C05 lignes 168–170]

Le POC conserve de son côté `selIdx=0` en mémoire, puis change cette valeur après le callback de sélection ; il ne valide pas un champ `ok` de cette réponse. Les deux clients peuvent donc afficher un concept choisi sans s’assurer que le serveur a réellement accepté la mutation. [C01 lignes 59–62]

### 3.2. Dialectes incompatibles à conserver distincts

| Élément | POC C01 | Runtime C02 | Ce que montre C05 |
|---|---|---|---|
| Index de concept | `idx` | `i` | Test uniquement `i=0` |
| Nombre de cycles | `max_cycles` | `cycles` | Start refusé ; `cycles=20` présent dans un cas |
| Tout-en-un | `full_auto` | `full` | `full` refusé comme toutes les phases testées ; `full_auto` pas cité dans cette boucle |
| Limite visuelle de cycles | 1–10, initial 6 | 1–20, initial 6 | Pas de validation de borne utile à un run : tous les start couverts refusent |
| État de phase | `phase_running` au premier niveau | `state.phase` | Fixture `state.phase=review`, différente de `revision` |
| Progression | `chapters`, `revision_rounds` | `state.chapters_drafted`, `state.chapters_total` | Assert sur `state.phase`, non sur tout le schéma |
| Score | Aucun score final affiché | `state.novel_score`, `state.foundation_score` | Aucun score de fixture/assertion |
| Processus | `running` seul | `running`, `pids.join(',')` quand actif | Faux `ps` vide ; cas running=true non couvert |

Les noms ne sont pas des synonymes reconnus par un adaptateur acquis. Par exemple, l’affichage d’étapes dans C02 ne connaît que `foundation`, `drafting`, `revision`, `export` ; une phase `review` comme celle de la fixture ne colore aucune étape, sans que cela prouve une erreur serveur. Il faut **documenter le dialecte ou l’adaptation**, pas corriger l’histoire en réécrivant silencieusement les noms. [C01, C02 ligne 65, C05 lignes 56 et 159]

### 3.3. Formes de statut attendues

**OBS-UI-STATUS-POC — forme minimale déduite des propriétés lues, pas schéma serveur complet :**

```json
{
  "running": false,
  "phase_running": "foundation",
  "chapters": 0,
  "revision_rounds": 0,
  "has_seed": true,
  "log": "…"
}
```

Source C01 ligne 64. Les valeurs sont illustratives ; aucune assertion acquise ne garantit cette forme plate. Le client utilise le truthiness pour `running` et `has_seed` ; il ne valide pas leurs types.

**OBS-UI-STATUS-RUNTIME — forme minimale déduite des propriétés lues :**

```json
{
  "running": false,
  "pids": [],
  "state": {
    "phase": "foundation",
    "chapters_drafted": 0,
    "chapters_total": 1,
    "novel_score": null,
    "foundation_score": null
  },
  "log": "…"
}
```

Source C02 ligne 64. `state` a un repli `{}` ; `pids` n’en a pas lorsque `running` est truthy. Un statut actif sans tableau `pids` peut donc casser cette mise à jour du client. `chapters_drafted` et `chapters_total` utilisent `??`, préservant zéro ; le score de fondation est testé par truthiness, donc un score 0 ne s’affiche pas comme tel.

Le test C05 ne certifie pas toutes ces propriétés : il vérifie un sous-ensemble avec `phase=review`, `running=false`, `has_seed=true`, journal synthétique. Il autorise à cette fin un seul type de commande de processus, **`['ps', '-eo', 'pid,cmd']`**, dont la réponse est simulée. Cela n’est pas une preuve de détection réelle des processus ni d’absence de doublon. [C05 lignes 122–176]

### 3.4. Concepts et exports

**OBS-AN-CONCEPT** : les UI lisent un tableau de concepts contenant `title` et `preview`. Le POC fait `!d.ok || !d.concepts.length` ; la version runtime fait `d.concepts || []`. Aucun ID stable, langue, modèle, date, hash ou lien avec un livre n’est consommé. Le test utilise `TITLE: Synthetic` dans `seeds.txt` puis attend le titre `Synthetic` dans le premier objet. Le parser exact, ses séparateurs et la représentation intégrale des concepts ne sont pas acquis. [C01 ligne 61 ; C02 lignes 60–63 ; C05 lignes 58, 165–170]

**OBS-AN-OUTPUT** : la version runtime attend `outputs[]` avec `name` et `size`. Elle construit `/autonovel-exports/${f.name}`, ouvre dans un nouvel onglet avec `rel=noopener`, et affiche `(size/1024).toFixed(1)` en Ko. Il n’y a pas de champ `url`, `media_type`, `sha256`, `book_id`, `run_id` ou statut QA consommé. [C02 ligne 68]

Les noms d’exports sont interpolés dans `innerHTML` et dans un attribut `href` **sans échappement ni encodage** dans ce fichier. La solidité du rendu dépend donc d’une validation serveur non acquise. Ce constat ne démontre pas une exploitation : il identifie une frontière de confiance à revoir, contrairement au lecteur Writer qui utilise du texte inerte. [C02 lignes 59 et 68 ; C03 lignes 33–36]

### 3.5. Génération de concepts : `/api-autonovel/generate`

| ID | Contrat | OBS-UI | OBS-TEST |
|---|---|---|---|
| OBS-GEN-01 | `POST /api-autonovel/generate?n=N` | POC boutons 1/3/5 ; runtime 1/5 ; réponse lue comme texte | 503 et corps JSON fermé pour les routes couvertes |
| OBS-GEN-02 | Validation de `n` | Pas de validation cliente autre que les valeurs passées par boutons | `n=1`, `0`, `bad`, valeur avec `;whoami` encodé : même refus |
| OBS-GEN-03 | Gestion d’erreur | POC écrit « ok » après toute réponse HTTP lue ; runtime montre la réponse texte, `catch` sur rejet | Le test attend un refus JSON ; aucun modèle appelé |

Sources C01 ligne 63 ; C02 ligne 63 ; C05 lignes 137–142. Les exemples malveillants sont des **cas de test**, pas des commandes à rejouer.

Les clients ne contrôlent pas `r.ok` ici. Une réponse HTTP 503 peut ainsi être présentée comme « ok » dans le POC, ou affichée en texte avant rechargement du catalogue dans la version runtime. Il ne faut donc jamais confondre feedback positif de cette UI avec succès du run.

## 4. API de lecture Writer et fichiers exportés

### 4.1. `/api/writer-status` : contrat de lecteur, pas autorisation

**OBS-WR-01** : le lecteur historique fait `GET /api/writer-status`, exige `r.ok`, puis lit :

| Propriété | Traitement client | Sens / limite |
|---|---|---|
| `theme` | Si chaîne, tronquée à 90 caractères ; sinon `—` | Texte de métadonnée, pas un ID de concept |
| `updated` | Si chaîne, `T` remplacé par espace, 19 caractères + `UTC` | Pas de parsing/validation de date ; une valeur non UTC peut être étiquetée UTC |
| `stage` | `s.stage || '—'` | Chaîne libre attendue, aucune liste d’états verrouillée |
| `chapter_count` | `?? '—'` | Préserve 0 ; peut afficher d’autres types sans contrôle |
| `words` | `?? '—'` | Préserve 0 ; méthode de comptage absente du lecteur |
| `ok`, `error`, `qa_status` | Non consultés par ce rendu | Un HTTP 200 avec `ok:false` peut encore afficher ses métadonnées |

Source C03 lignes 30–34. L’échec HTTP ou JSON écrit exactement `État Writer indisponible.` Le badge de pause reste fixe ; il n’est pas alimenté par `stage`.

**OBS-WR-02** : les tests HTTP attendent 200 et passage inchangé du fichier de statut synthétique `{"ok":false,"stage":"synthetic"}`. Cela suggère un contrat de lecture de fichier, mais ne dévoile pas toute l’implémentation. [C05 lignes 55, 187–190]

**OBS-WR-03** : statut absent, le test attend encore **HTTP 200**, mais vérifie les valeurs suivantes :

```json
{
  "ok": false,
  "stage": "unknown",
  "words": null,
  "chapter_count": null,
  "error": "writer_status_unavailable",
  "export_urls": []
}
```

Il s’agit du **sous-ensemble asserté**, pas nécessairement de l’objet complet. Le principe observé est important : **ne pas inventer de nombre de mots ou de chapitres quand l’état manque**. Le test ne couvre pas un fichier JSON invalide, une permission refusée ou un état périmé. [C05 lignes 201–215]

### 4.2. `/api/studios/writer-status` : contrat plus petit, autre origine

**OBS-PORTAL-01** : le portail demande `GET /api/studios/writer-status`, contrôle `r.ok`, lit JSON puis affiche :

| Champ | Affichage |
|---|---|
| `stage` | Repli `pause` |
| `generation` | Repli `pause` |
| `manuscript` | Truthy → `oui`, sinon `non` |

Aucun type strict ni réponse exemple serveur n’est acquis. Si le champ `manuscript` valait la chaîne `"false"`, ce client afficherait `oui` ; un futur contrat doit donc imposer un booléen. L’échec affiche `État Writer : indisponible (page toujours en lecture seule).` [C04 lignes 38–42]

Cet endpoint n’apparaît pas dans les assertions HTTP C05. Il n’est pas un alias observé de `/api/writer-status` et ne partage pas le même schéma consommé. Sa mise en œuvre serveur et sa lecture seule effective ne sont pas livrées dans le lot. [C00, C04, C05]

### 4.3. Manuscrit et alias d’exports

| ID | Méthode / route | Preuve | Contrat connu et inconnu |
|---|---|---|---|
| OBS-EXP-01 | `GET /autonovel-exports/manuscrit.md` | OBS-UI C03 ; OBS-TEST C05 lignes 194–196 | Corps texte affiché avec `textContent` ; test exige 200 et octets synthétiques exacts |
| OBS-EXP-02 | `GET /writer-exports/manuscrit.md` | OBS-TEST C05 lignes 194–196 | Alias attendu sur le même fichier synthétique ; non employé par le lecteur acquis |
| OBS-EXP-03 | `GET /autonovel-exports/{name}` | OBS-UI C02 ligne 68 | Lien produit depuis la liste des fichiers ; politique de chemin, type MIME et disposition non acquises |
| OBS-EXP-04 | `GET /api-autonovel/seeds` | OBS-TEST C05 lignes 191–193 | 200 et contenu des graines ; encodage/MIME exact non asserté |
| OBS-EXP-05 | `/autonovel-exports/chapitre-01-la-nature.md` | HIST C13 L41 | Route distincte documentée, pas ciblée par le fetch du lecteur acquis |
| OBS-EXP-06 | `/autonovel-exports/manifest.json` | OBS-DEMO C09 lignes 111–114 | URL annoncée dans `export_urls` du démonstrateur ; pas d’assertion HTTP de ce fichier |

Dans C03, le lien Markdown a l’attribut `download` ; le client ne décide pas du MIME réellement servi. Les tests ne spécifient pas pour les exports un `Content-Disposition`, un ETag, un cache-control ou un hash. Les deux fetch de statut et de manuscrit sont indépendants : aucun contrat de cohérence atomique n’est observé.

### 4.4. Contrat de rendu sûr du lecteur historique

**OBS-READER-SAFE-01** : métadonnées et manuscrit vont dans `textContent`. Le test Node fournit une chaîne hostile contenant une image avec gestionnaire d’événement et un script, puis exige qu’elle reste textuelle. Un faux élément lève une erreur si `innerHTML` est affecté ; le test recherche aussi l’absence de `innerHTML` et de `marked.parse` dans le JS. Il vérifie que zéro chapitre et zéro mot restent affichés. [C06 lignes 5–15]

**OBS-READER-SAFE-02** : avec statut HTTP simulé 500 pour les fetch, le test exige les messages d’indisponibilité, pas le corps d’erreur rendu comme manuscrit. [C06 ligne 16]

Ce test utilise `node:vm`, un faux `document`, un faux `fetch` et une attente de micro-tâches. **Il ne lance pas Playwright ni un navigateur**, ne contrôle pas les en-têtes HTTP, le CSS, les liens, le comportement du CDN, l’accessibilité ou les contenus réellement servis. Il constitue une bonne spécification ciblée de **non-interprétation de contenu non fiable**, pas une recette de validation visuelle de bout en bout.

## 5. Contrats de refus et barrières

### 5.1. Refus HTTP attendus

**OBS-HTTP-GATE-01 — génération fermée :**

```text
HTTP 503
Content-Type commençant par application/json
{"ok": false, "error": "writer_generation_disabled"}
```

Le test compare l’objet JSON exact, et exige qu’aucune opération interdite surveillée ne soit appelée. Ce contrat couvre les ensembles suivants :

| Entrée | Variantes couvertes par le test | Référence |
|---|---|---|
| `POST /api/writer-new-theme` | Thème synthétique, objet vide, JSON invalide, query supplémentaire, préfixe `writer-new-theme-extra` | C05 lignes 128–135 |
| `POST /api-autonovel/generate` | Route nue, `n=1`, `n=0`, valeur non numérique, métacaractère encodé, préfixe `generate-extra` | C05 lignes 137–142 |
| `GET /api-autonovel/run?action=start` | `foundation`, `drafting`, `revision`, `export`, `full`, `invalid` ; action encodée ; action répétée avant/après autre valeur ; route `run-extra` | C05 lignes 144–152 |

Dans ces cas, le test exige le refus **avant même un `ps`**, indépendamment du parsing utile d’un thème ou de la validité d’une phase. Les correspondances par préfixe sont une fermeture volontaire visible dans les cas de test ; elles ne décrivent pas un routage REST propre à généraliser sans décision.

**OBS-HTTP-GATE-02 — stop fermé pendant la quarantaine :**

```text
HTTP 409
Content-Type commençant par application/json
{"ok": false, "error": "writer_stop_disabled_during_quarantine"}
```

Couverture : `action=stop`, `action=%73top`, `action=status&action=stop`. Aucun `ps`, appel de sous-processus, signal ou réseau externe ne doit avoir lieu. Le code 409 est distinct du 503 de génération : il signifie ici que la quarantaine interdit aussi une commande de stop susceptible de toucher un processus conservé. [C05 lignes 178–185]

**OBS-HTTP-GATE-03 — mauvaises méthodes :** le test attend 404 pour `POST /api-autonovel/run?action=start`, `GET /api-autonovel/generate?n=1` et `GET /api/writer-new-theme`, sans atteindre les opérations interdites. Il ne faut pas documenter à leur place un 405 imaginaire. HEAD, PUT, PATCH, DELETE et OPTIONS ne sont pas testés dans ce fichier. [C05 lignes 217–223]

### 5.2. Opérations que les tests veulent interdire

Dans chaque test, les mocks font échouer `subprocess.Popen/run/call/check_call`, `os.system`, `os.kill`, `urllib.request.urlopen` et, par défaut, `subprocess.check_output`. Le raccordement socket est autorisé seulement vers le serveur privé du test (`127.0.0.1`, port éphémère exact). Le module `ops_client` est remplacé par un faux module dont les accès échouent. Les routes de lecture AutoNovel peuvent recevoir un faux `ps` explicitement autorisé. [C05 lignes 26–47, 85–102, 122–126]

À l’import du serveur candidat, le test simule un unique `subprocess.check_output` renvoyant une configuration à clé vide. Le commentaire indique qu’il remplace une lecture sudo/config de niveau module. Aucun secret n’est fourni à cette fixture. Cela ne certifie pas que le serveur réel n’a aucun effet à l’import : c’est précisément une zone simulée, et son fichier source manque au lot. [C05 lignes 26–47]

### 5.3. Refus CLI observés

| ID | Lanceur acquis | Contrat OBS-CLI |
|---|---|---|
| OBS-CLI-01 | `paused-entrypoints/run_pipeline.py` | Quand exécuté comme programme : message de refus sur stderr, puis `sys.exit(78)` |
| OBS-CLI-02 | `paused-entrypoints/writer_new_theme.py` | Même mécanisme, texte de refus adapté au lanceur Writer |

Les scripts ne parsèment pas les arguments et ne contiennent ni lancement de fournisseur, ni appel réseau, ni commande Git. Ils ne sont pas les versions originales du pipeline. Le README dit qu’ils ne remplacent les anciens fichiers **que lorsqu’ils sont installés explicitement**, avec copie préalable du contenu et des permissions pour restauration contrôlée. [C07]

Le test C08 exige le code 78, `REFUS` dans stderr et aucun fichier dans un répertoire temporaire, pour : pipeline sans arguments, `--phase full --max-cycles 20`, `--from-scratch --phase foundation` ; thème sans argument, chaîne synthétique, et `--phase full`. Il passe un environnement minimal et un timeout de quatre secondes. Ce sont des cas prévus, **non exécutés par cette consolidation**. [C08 lignes 13–27]

### 5.4. Invariant de gouvernance à ne pas affaiblir

La décision `DEC-2026-12-07-writer-studio-quarantaine-levee` ne couvre ni restauration de lanceurs, ni retrait des barrières HTTP, ni redémarrage des processus, ni déploiement. Le scope historique et les copies rollback sont hors Git et non inspectés. Les anciens lanceurs non bornés restent interdits ; la reprise exige un pipeline borné à un chapitre, sûr pour coût et effets Git. **Aucun schéma proposé plus loin ne change cet invariant.** [C11]

## 6. Fichiers et intégrations du démonstrateur natif

### 6.1. Contrat local OBS-DEMO, non contrat du produit final

Le démonstrateur C09 utilise des constantes de chemins absolus :

```text
/home/ubuntu/yos/android/yos-app-explorer/autonovel-exports/
  manuscrit.md
  manifest.json
  writer_status.json
```

Il crée le répertoire puis ouvre chaque fichier avec `"w"`, ce qui remplace le contenu existant. Il ne prend pas d’argument utilisateur, n’accepte pas de nouveau thème et n’expose aucun serveur HTTP. Sa fonction s’appelle `generate_chapter`, mais sa prose est un littéral `CHAPTER_1_TEXT` déjà présent dans le fichier. Le comptage est `len(CHAPTER_1_TEXT.split())`, incluant les éléments textuels du Markdown. [C09 lignes 17–64, 66–119]

### 6.2. `manifest.json` écrit par le démonstrateur

| Champ | Valeur / type réellement construit | Provenance et limite |
|---|---|---|
| `title`, `subtitle`, `theme`, `author` | Chaînes fixes | Littéraux du script, pas sorties d’un LLM |
| `language` | `fr` | Fixe |
| `created_at` | `datetime.now(timezone.utc).isoformat()` | Horodatage d’écriture, pas date de génération littéraire prouvée |
| `chapter_count` | `1` | Fixe |
| `chapters` | Tableau à un objet | Pas de dix arcs ni de chapitre 2 dans ce code |
| `chapters[0].number` | `1` | Fixe |
| `chapters[0].title` | Titre du chapitre fixe | Différent des titres des chapitres 1–2 annoncés plus tard |
| `chapters[0].words` | Nombre d’éléments séparés par espaces du texte entier | Pas une mesure éditoriale indépendante |
| `chapters[0].status` | `ready` | Fixe, pas état d’une machine de traitement |
| `qa_audit.auditor` | `Parvati (Lead QA)` | Étiquette textuelle |
| `qa_audit.verdict` | `CONFORME` | Fixe |
| `qa_audit.coherence_score` | `0.98` | Fixe, pas score calculé |
| `qa_audit.anti_slop` | Chaîne affirmant vérification sans clichés | Aucun évaluateur associé dans le script |

Source C09 lignes 75–100. Le manifeste ne comporte pas de `schema_version`, `book_id`, `run_id`, hash de manuscrit, reçu fournisseur ou preuve d’audit. Le marqueur `qa_audit` ne doit donc pas être transposé comme validation réelle.

### 6.3. `writer_status.json` écrit par le démonstrateur

**OBS-DEMO-STATUS-01 — valeurs construites :**

```json
{
  "ok": true,
  "stage": "chapter_1_ready",
  "theme": "[constante THEME]",
  "title": "L'Enfant et la Toile du Monde",
  "chapter_count": 1,
  "words": "[entier calculé par split du texte fixe]",
  "reader_url": "/writer/",
  "export_urls": [
    "/autonovel-exports/manuscrit.md",
    "/autonovel-exports/manifest.json"
  ],
  "updated": "[horodatage UTC au moment de l’écriture]",
  "qa_status": "certified"
}
```

Les crochets sont des **notations documentaires**, pas les valeurs littérales émises ; `words` est un entier dans le code. Source C09 lignes 102–119. L’annonce historique `Kgrav6fSkDrHieDR93ho1kTgwcjSIDHYVJqNA8J3tXO3-11` parle de `phase: chapter_1_complete`, ce qui n’est pas le champ `stage: chapter_1_ready` du script acquis. [C12]

L’état est écrit **avant** l’ingestion mémoire et la clôture de ticket. `ok:true` signifie donc, dans cette construction, que des fichiers ont été préparés, pas que toutes les intégrations ont réussi.

### 6.4. Mémoire : appel observé, implémentation absente

**OBS-DEMO-MEM-01** : le script ajoute `/home/ubuntu/yos/tools` à `sys.path`, importe `hermes_memory_tools as hmem`, puis appelle :

```text
hmem.ingest(retex, topic="writer-studio", source="autonovel-engine")
```

Le RETEX affirme que le chapitre est finalisé et validé QA. Il n’y a pas d’appel `hmem.recall` dans ce script. Le module n’étant pas acquis, signature effective, route OpenViking, authentification, coût, timeout, schéma de réponse et indexabilité ne peuvent pas être déduits de l’import seul. Les traces qui attribuent au moteur plusieurs rappels mémoire scorés relèvent des annonces **HIST**, non d’un chemin présent dans ce code. [C09 lignes 22–23, 121–128 ; C12 `Z9ufO548WkWmrwqBcQu2Fc`]

### 6.5. Paperclip : routes et effets effectivement tentés dans le code

| ID | Méthode / route locale | Requête | Traitement visible |
|---|---|---|---|
| OBS-DEMO-PC-01 | `GET http://127.0.0.1:33100/api/companies/{cid}/issues` | `{cid}` codé en dur dans le script | Charge JSON supposé itérable ; cherche `identifier == YWO-111` |
| OBS-DEMO-PC-02 | `PATCH http://127.0.0.1:33100/api/issues/{iid}` | Corps JSON `{"status":"done"}` | Tentative de clôture si issue trouvée ; réponse non contrôlée fonctionnellement |
| OBS-DEMO-PC-03 | `POST http://127.0.0.1:33100/api/issues/{iid}/comments` | Corps JSON `{"body":"…"}` | Commentaire de livraison et certification QA affirmée |

Les headers visibles sont `Origin` et `Content-Type: application/json` ; aucun Bearer n’est ajouté dans ce code. Aucun timeout explicite n’est donné aux `urlopen`. Les erreurs du bloc Paperclip sont imprimées puis la fonction affiche encore le message final de succès ; l’absence d’issue ne déclenche pas d’erreur explicite. [C09 lignes 130–165]

Ce couplage pose deux problèmes distincts : il peut **clore un ticket multi-chapitres avec un seul texte fixe**, et il peut annoncer un succès global après un échec Paperclip. Le ticket enregistré YWO-111 s’intitule bien « pipeline multi-chapitres avec contrôle de cohérence ». Un passage `done`, même réellement observé ailleurs, ne suffirait donc pas à prouver la réalisation de ce périmètre. [C09 ; [backlog de ticket](../../evidence/sources/yos/08_LOGS/session-ledger/2026-11/v04_backlog_paperclip.json), L88–91]

## 7. Matrice des tests récupérés : couverture et angles morts

### 7.1. Ce que chaque famille essaie de garantir

| Famille | Isolation prévue dans son code | Contrats couverts | Ce qu’elle ne démontre pas |
|---|---|---|---|
| HTTP Python C05 | Serveur privé en processus de test, fichiers temporaires synthétiques, modules factices, réseau limité au loopback précis, mocks de processus/signaux | Fail-closed génération ; stop fermé ; méthodes ; état manquant ; lecture graines/exports/statique ; sélection conservée | Fournisseurs réels, état hôte, installation des barrières, serveur acquis dans ce lot, sécurité globale de toutes routes |
| Lecteur Node C06 | VM JS, faux DOM et faux fetch, contenu hostile | Texte inerte ; zéro préservé ; notices d’erreur HTTP | Navigateur réel, MIME/CSP, liens, CDN, rendu visuel, API réelle, portail moderne |
| Lanceurs Python C08 | Sous-processus dans répertoire temporaire, environnement minimal, timeout | Refus 78, stderr, aucun artefact pour cas d’arguments donnés | Processus déjà chargés, autres lanceurs, triggers, chemins d’installation, absence de toute capacité externe de l’hôte |

Ces tests sont des artefacts précieux de spécification ; **aucun résultat PASS actuel n’est produit par cette analyse**. Les rapports historiques de « suites v7 » ne constituent pas le journal d’exécution des fichiers ici acquis. [C05–C08 ; [ledger 26 novembre](../../evidence/sources/yos/08_LOGS/session-ledger/MANUS-SESSION-20261126-YOS-V1-CLOSURE.md), ligne 21]

### 7.2. Angles morts à conserver comme besoins, pas comme succès

1. **Serveur manquant** : impossible d’auditer l’ordre effectif des garde-fous, tous les handlers, les chemins et l’authentification. C05 exige un fichier candidat présent avant même sa suite ; le lot n’est pas autonome pour la reproduire. [C00, C05 lignes 21–24]
2. **Pas de preuve de borne chapitre/coût** : aucun test acquis ne fait tourner un moteur faux en lui imposant « jamais de chapitre 2 », budget de tokens, coût maximum ou arrêt après échec. [C05, C08]
3. **Sélection non pure** : la famille nommée `test_read_run_actions_and_select_are_preserved` teste aussi une écriture ; son nom ne rend pas l’API intégralement read-only. [C05 lignes 154–170]
4. **Processus et concurrence** : les tests n’exercent pas un vrai `ps`, un run déjà en cours, plusieurs écrivains, la portée d’un stop ou la reprise d’un processus suspendu. [C05, C07]
5. **Chemins et exports** : absence d’assertions acquises sur traversal, symlinks, nom hostile, taille maximale, type MIME, contrôle d’accès ou cohérence hash entre statut et texte. [C02, C05]
6. **État invalide ou périmé** : le test couvre l’absence de statut, pas JSON malformé, incohérence de thème, mismatch d’export, timeout de lecture ou contrôle de fraîcheur. [C03, C05]
7. **Frontend historique** : pas de traitement homogène des `r.ok` dans AutoNovel, de contrat d’erreur standard, de prévention du choix de concept automatique au chargement, ni de compatibilité testée entre les deux dialectes. [C01, C02]
8. **Portail** : aucun test acquis pour `/api/studios/writer-status`, absence de fetch de manuscrit, validation booléenne, repli et absence d’effets d’écriture. [C04–C06]
9. **QA et intégrations** : pas de tests acquis de l’audit indépendant, des erreurs de mémoire, des retries, des effets Git, du contrôle de statut YWO-111 ou de la clôture transactionnelle. [C09]
10. **Sécurité du périmètre complet** : pas de certification des ACL tailnet, secrets, CSRF, journaux expurgés, rate limiting ou droits des fichiers par ces tests Writer ciblés. Les annonces d’infrastructure ne remplacent pas ces contrôles. [C00, C05–C09]

## 8. Incompatibilités et règles de fidélité à respecter à la reprise

| ID | Incompatibilité / ambiguïté observée | Règle de reprise documentaire |
|---|---|---|
| GAP-C01 | `idx` contre `i`, `max_cycles` contre `cycles`, `full_auto` contre `full` | Ne pas documenter une seule route comme si tous les noms étaient reconnus ; prévoir explicitement une migration |
| GAP-C02 | État AutoNovel plat/imbriqué, `review`/`revision`, Writer `stage`/annonce `phase` | Garder la provenance du schéma ; ne pas mapper les états par intuition |
| GAP-C03 | `/api/writer-status` contre `/api/studios/writer-status` | Deux consommateurs et deux origines ; aucune aliasification serveur prouvée |
| GAP-C04 | Boutons start/stop historiques contre refus 503/409 | La capacité affichée est antérieure/incompatible avec la barrière ; ne pas retirer la barrière pour « réparer l’UI » |
| GAP-C05 | Lecture seule de Writer contre mutation `action=select` de l’ancienne console | Séparer la façade de consultation du contrôle de concepts |
| GAP-C06 | `writer_status.json` à la racine de fixture contre répertoire d’exports du démonstrateur | Raccordement à démontrer par une source serveur, pas par supposition |
| GAP-C07 | Export `manuscrit.md` stable en URL mais contenu changeant | L’URL n’est pas l’identité d’un livre ; demander hash et référence de run |
| GAP-C08 | `qa_status=certified` et score 0.98 fixes | Les traiter comme données de démonstration non probantes |
| GAP-C09 | Écriture locale réussie mais mémoire/ticket potentiellement en échec | Ne pas donner un `ok` global sans état indépendant pour chaque effet |
| GAP-C10 | Clôture YWO-111 contre portée multi-chapitres non implémentée | Vérifier les critères du ticket, pas seulement son statut |
| GAP-C11 | Liens réputés dérivés d’un registre contre URLs littérales dans les pages | Documenter les liens comme historiques ; acquisition d’une vraie couche de résolution nécessaire |

Sources : GAP-C01/02 C01/C02/C05/C09/C12 ; C03/05 C01–C04 ; C04 C05/C10/C11 ; C06–10 C05/C09 ; C11 C03/C04/C13 et message `L1K40EzeqxdMv4MzZJVnDA` dans C12.

---

## 9. Contrats proposés — NOUVEAUX, NON ACCEPTÉS, NON IMPLÉMENTÉS

> **Frontière explicite.** Rien ci-dessous n’est présenté comme historique, accepté par Yannick ou disponible dans le code. Les noms de routes, schémas et états sont des propositions de travail. Ils nécessitent une décision séparée et, pour toute activation, le GO runtime défini dans C11. Ils n’impliquent ni retrait des 503/409/78 ni nouvelle exécution.

### 9.1. PROP-BOUNDARY-01 : séparer lecture, préparation et exécution

Proposition de trois frontières :

1. **Lecture pure** : statut, catalogue de livres et récupération d’un artefact précis, sans `select` implicite, sans LLM, sans `ps` nécessaire à la lecture littéraire, sans mémoire ni ticket muté.
2. **Préparation explicite** : concept, plan et demande de run éditable ; chaque mutation utilise une méthode adaptée, une identité de projet/livre et une révision attendue.
3. **Exécution autorisée** : run borné avec budget, idempotence, permissions et reçu de décision ; publication, ingestion mémoire et clôture de tâche sont des étapes séparées et observables.

Cette séparation répond à GAP-C04/05/09 et aux exigences d’un chapitre du message utilisateur `87gq6P9u3gUXFDRtmNpAFD` [C12]. Le produit reste une capacité de Y-OS, non une autorité alternative de portefeuille [C14].

### 9.2. PROP-IDENTITY-01 : identités et provenance minimales

| Objet proposé | Champs minimaux proposés | Objectif |
|---|---|---|
| `ProjectRef` | `review_key`, `parent_project_id`, `canonical_repository`, `execution_issue_ref` | Conserver `NEW:writer-studio` et `YW-000100` sans inventer un ID YW Writer ; lier l’exécution à Git |
| `Book` | `book_id`, `title`, `language`, `theme`, `created_at`, `revision` | Distinguer les essais et thèmes sans réutiliser un nom global comme identité |
| `Concept` | `concept_id`, `book_id`, `revision`, `text`, `provenance` | Sélection stable et traçable, pas seulement index dans un fichier |
| `Run` | `run_id`, `book_id`, `request_id`, `mode`, `state`, `limits`, `approval_ref` | Localiser une exécution, sa portée et son autorisation |
| `Artifact` | `artifact_id`, `book_id`, `run_id`, `kind`, `media_type`, `bytes`, `sha256`, `url` | Associer le lecteur à des octets immuables et vérifier l’intégrité |
| `AuditReceipt` | `audit_id`, `artifact_sha256`, `criteria_version`, `reviewer`, `verdict`, `evidence_refs`, `created_at` | Interdire qu’une chaîne `certified` sans audit soit suffisante |
| `IntegrationReceipt` | `operation_id`, `run_id`, `target`, `state`, `external_ref`, `error` | Séparer réussite locale, mémoire, publication et ticket |

Une provenance pourrait être `historical-recovered`, `fixture`, `static-demo` ou `generated-run`, avec source et hash. **La proposition ne requalifie pas rétroactivement le texte fixe du démonstrateur en `generated-run`.**

### 9.3. PROP-READ-01 : façade de lecture versionnée

Routes **illustratives proposées**, sans serveur réalisé :

| Méthode / route proposée | Fonction | Invariant |
|---|---|---|
| `GET /api/writer/v1/status` | Capacités disponibles, mode de sécurité, livre publié, fraîcheur et erreurs explicites | Aucune mutation ou consommation fournisseur |
| `GET /api/writer/v1/books` | Livres connus et provenance | Catalogue pur, pas de sélection implicite |
| `GET /api/writer/v1/books/{book_id}` | Métadonnées et références d’artefacts | Compteurs `null` si inconnus, jamais inventés |
| `GET /api/writer/v1/artifacts/{artifact_id}` | Octets d’un export immuable | Hash/type/taille connus, accès autorisé, chemin résolu sans traversal |
| `GET /api/writer/v1/runs/{run_id}` | État d’un run et de ses effets | Aucune commande de processus déclenchée par la lecture |

**Exemple proposé de statut**, non exemple historique :

```json
{
  "schema": "writer.status/v1",
  "mode": "read_only",
  "generation": {
    "enabled": false,
    "reason": "runtime_go_required"
  },
  "project_ref": {
    "review_key": "NEW:writer-studio",
    "parent_project_id": "YW-000100"
  },
  "published_artifact": null,
  "counts": {
    "chapters": null,
    "words": null
  },
  "observed_at": null,
  "freshness": "unknown",
  "errors": []
}
```

Les champs nouveaux `mode`, `schema`, `generation.enabled`, `freshness` et l’objet `project_ref` ne sont pas présents comme contrat unifié dans les sources. L’exemple garde volontairement l’inconnu au lieu de recopier les annonces de chapitres.

Pour le portail, une véritable façade same-origin pourrait desservir ce contrat en lecture seule et des artefacts autorisés ; il faudrait alors prouver l’absence de proxy de commandes, d’URL arbitraire, de fuite de secret et de mutation. Le statut doit indiquer la **capacité effective**, non inférer une capacité à partir d’un badge.

### 9.4. PROP-RUN-01 : premier mode d’exécution borné

Pour une future qualification explicitement autorisée, le premier mode proposé serait `single_chapter`, sans option tout-en-un. Les obligations seraient contrôlées **côté exécuteur**, non par des attributs HTML :

- nombre de nouveaux chapitres maximum égal à un ; interdiction d’entrer automatiquement au chapitre suivant ;
- plafond de temps, tokens et coût autorisé ; réservations et compteur de consommation avant chaque appel ;
- nombre maximum de retries/cycles déterminé ; aucun fallback fournisseur qui contourne le plafond ou l’autorisation ;
- un seul écrivain par livre/run, idempotence et gestion explicite du run déjà présent ;
- dossier d’exécution dédié, écritures atomiques, aucune substitution silencieuse d’un manuscrit historique ;
- pas de commit/push, pas de clôture Paperclip et pas d’ingestion mémoire affirmant un audit sans étape autorisée distincte ;
- journal expurgé, identité de modèle/fournisseur reçue et preuve d’arrêt au seuil ;
- artefact final lié à son hash et audit séparé avant publication éventuelle.

Exemple **purement proposé** de demande :

```json
{
  "schema": "writer.run-request/v1",
  "request_id": "EXEMPLE-NON-EXECUTABLE",
  "book_id": "EXEMPLE-LIVRE",
  "mode": "single_chapter",
  "chapter_number": 1,
  "limits": {
    "max_new_chapters": 1,
    "max_revision_cycles": 1,
    "max_duration_seconds": "A_DECIDER",
    "max_total_tokens": "A_DECIDER",
    "max_cost": "A_DECIDER",
    "currency": "A_DECIDER"
  },
  "approval_ref": "A_DECIDER",
  "effects": {
    "git_write": false,
    "memory_ingest": false,
    "issue_close": false,
    "publish": false
  }
}
```

Les valeurs `A_DECIDER` rendent ce bloc volontairement non exécutable : elles signalent les arbitrages absents plutôt que fixer un budget non autorisé. Une future implémentation devrait les rejeter, pas les convertir en limites illimitées.

### 9.5. PROP-COMMAND-01 : commandes explicites et compatibilité historique

Routes **proposées**, uniquement après décision de design :

| Méthode / route proposée | Rôle proposé | Conditions |
|---|---|---|
| `POST /api/writer/v1/books/{book_id}/concept-selection` | Sélection explicite d’un concept | `concept_id`, révision attendue, auth, protection CSRF selon contexte ; aucun effet au simple chargement de liste |
| `POST /api/writer/v1/run-requests` | Préparer une demande bornée | Validation et reçu, pas de génération par défaut |
| `POST /api/writer/v1/run-requests/{request_id}/approve` | Associer une décision authentifiée | Autorité et scope de GO vérifiables ; aucun GO déduit d’un statut documentaire |
| `POST /api/writer/v1/run-requests/{request_id}/execute` | Démarrer si autorisé | Idempotency key, quotas, verrou, permissions, état compatible |
| `POST /api/writer/v1/runs/{run_id}/cancel-request` | Demander une annulation sûre | Ne jamais envoyer un signal global ; vérifier la propriété des processus du run |

Les anciens GET de mutation ne devraient pas être simplement réactivés derrière ces routes. Une politique de compatibilité doit être décidée : maintien des refus historiques, façade de lecture et, si nécessaire plus tard, adaptateur documenté avec dépréciation. Tant que C11 s’applique, le stop historique doit rester au contrat 409 attendu ; la nouvelle annulation proposée n’est pas un moyen de toucher le scope de quarantaine.

### 9.6. PROP-STATE-01 : machine d’états et erreurs typées

Une machine d’états candidate pourrait distinguer :

```text
draft_request -> awaiting_approval -> authorized -> queued -> running
                                                        -> completed_unpublished
                                                        -> blocked
                                                        -> failed
                                                        -> cancelled
completed_unpublished -> awaiting_audit -> approved_for_publication -> published
```

Ce sont des **états proposés**, pas les valeurs historiques de `phase`, `stage` ou `running`. Les phases éditoriales (`foundation`, `drafting`, `revision`, `export`) devraient être une autre dimension, distincte de la capacité de génération et du statut de publication. Un `completed` de run ne fermerait pas automatiquement un projet multi-chapitres.

Enveloppe d’erreur candidate : `schema`, `ok:false`, `error.code`, `error.message`, `request_id`, `retryable`, `details` expurgés. Elle devrait distinguer autorisation absente, budget dépassé, conflit de révision, run existant, limite de chapitre, fournisseur indisponible, audit refusé, artefact manquant et intégration partiellement échouée. Les codes HTTP nouveaux (400/401/403/409/422/429/503, par exemple) resteraient à décider précisément ; **ils ne remplacent pas les codes historiques assertés en section 5**.

### 9.7. PROP-EFFECTS-01 : clôture, mémoire et QA sans faux succès

La publication d’un artefact, l’ingestion de son RETEX et la clôture d’une issue devraient être des opérations nommées, idempotentes et munies chacune de leur reçu. Un échec mémoire ne doit pas transformer des fichiers locaux en échec invisible ; un succès d’écriture locale ne doit pas autoriser `done` sur YWO-111.

Une exigence minimale de QA serait de lier tout verdict au **hash exact du texte** et à des critères datés, en indiquant s’il s’agit d’un audit humain, automatique ou de démonstration. Le générateur ne devrait pas s’attribuer un verdict indépendant à l’aide d’une constante. Un RETEX doit distinguer faits observés, hypothèses et qualité évaluée pour ne pas injecter une certification fictive dans la mémoire.

### 9.8. PROP-TEST-01 : critères de qualification ultérieure, sans les lancer ici

| Priorité proposée | Critère à démontrer dans un futur environnement autorisé | Écart adressé |
|---|---|---|
| Bloquant | Corpus serveur et dépendances acquis, provenance et hashes, chargement sans secret ni effet inattendu | Serveur absent et import simulé |
| Bloquant | Façade de lecture réellement pure, sans LLM, sélection, mémoire, ticket ou signal | GET de mutation et parité portail |
| Bloquant | Anciennes voies de génération restent fermées tant que GO absent | 503/409/78 conservés |
| Bloquant | Fournisseur factice : arrêt garanti après un seul chapitre, tous retries inclus | Limite non garantie |
| Bloquant | Budget factice : refus avant dépassement et fallback ne contournant pas la règle | Coût non borné |
| Bloquant | Double soumission et concurrence : un run, un écrivain, pas d’écrasement | Protection doublon non acquise |
| Bloquant | Texte hostile et noms d’exports hostiles restent inertes et les chemins confinés | `innerHTML` des exports |
| Bloquant | Erreurs disque/mémoire/Paperclip distinctes, pas de faux succès, pas de clôture implicite | Démonstrateur couplé |
| Important | Statut, manifeste et manuscrit partagent la même identité et le même hash publié | Lectures non atomiques |
| Important | Contrats JSON invalides, compteurs 0/null, fraîcheur et disponibilité lisibles correctement | Truthiness et schémas implicites |
| Important | Raccordement same-origin du portail sans proxy de commande ni URL arbitraire | Lecteur moderne incomplet |
| Important | Audit indépendant rattaché aux octets ; aucune certification fixe admise en production | QA de démonstration |
| Condition de GO réel | Un appel fournisseur borné, autorisé et mesuré seulement après toute qualification hors fournisseur | Pas de nouvelle génération dans cette mission |

Aucun de ces critères n’est déclaré satisfait par la rédaction de ce document. Ils constituent une liste de décisions et de preuves manquantes pour éviter de réactiver, sous un nouveau nom, le pipeline historique non borné.

## 10. Résumé contractuel pour le prochain agent

Le socle **observé** est : deux dialectes frontend AutoNovel ; un lecteur historique brut et prudent ; un lecteur portail à statut seul ; des tests de refus HTTP précis mais dépendant d’un serveur non acquis ; deux barrières CLI à sortie 78 ; un démonstrateur fixe écrivant des fichiers puis tentant mémoire et clôture. Le socle **proposé** est une façade versionnée, une identité de livre/run/artefact et un exécuteur borné avec effets séparés. Ces deux ensembles ne doivent jamais être présentés comme une même implémentation.

La demande utilisateur d’un seul chapitre (`87gq6P9u3gUXFDRtmNpAFD`) et le GO d’exécution distinct requis par `DEC-2026-12-07-writer-studio-quarantaine-levee` restent les deux contraintes majeures à conserver lors d’une future conception. La consolidation présente fournit des preuves et des écarts ; **elle n’ouvre aucun runtime**. [C11, C12]
