# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/docs/architecture/archi-deltas/2026-11-29-chaine-yos.md

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L747: **1. Sauvegardes.** Dossier `/home/yannick/yos/private-backups/cc-migration-20261201/` (0700). Le disque du CC est plein à 98 % (2,9 Gio libres) : on envoie donc un flux tar par SSH, sans fichier intermédiaire, avec un sha256 calculé des deux côtés. `sha256sum -c` donne 5/5 OK.
L748: 
L749: | Archive | sha256 (source = destination) | Taille |
L750: |---|---|---|
L751: | `casatao-3d.tar.gz` (source, dist, lock, package.json, patches, unité, log ; sans node_modules) | `6f97be99d7466ebe90fc26a6cdb935a0f9aa9fd1103d5618f6b5e9633ecfcfa9` | 637 220 o |
L752: | `eYa-v1-finalqa-20261112.tar.gz` | `2dbfec5cb8e247cb850545062a27d3df55eced12df37567572835d6f1e96e36d` | 17,6 Mo |
L753: | `eYa-emotions-20261112.tar.gz` | `4eff9c6cbb1064a967c42e3489ae377eb0c0a409b9ad90dac14d399007de7008` | 17,7 Mo |
L754: | `eYa-shared-gitdir-v1-resume.tar.gz` | `7dc0a8c64d3a013f4ddb8e162f61e6758cc8412f42debb76c3a43a18dc84bcfc` | 0,7 Mo |
L755: | `autonovel.tar.gz` (`.env` exclu) | `87a5b1686f022718f7fbf11af851a7e00777bb93f44e1f4b8885a914a13191c7` | 1,96 Mo |
L756: 
L757: - **eYa.** Les deux arbres sont des worktrees git : leur `.git` pointe vers `eYa-v1-resume-20261112/.git`, d'où l'archive en plus. Après extraction, HEAD `a455e0d` et `3d79965`, comme dans l'audit.
L758: - **autonovel.** HEAD `2898751`, 7 fichiers modifiés. `run_pipeline.py` refuse toujours de tourner (code 78).
L759: - **Clés.** Le `.env` d'autonovel est copié à part, hors archive : `autonovel.env.secret`, 0600, 5 lignes, sha12 `7b16a25fba5b`. À ranger dans 1Password.
L760: 
L761: **2. casatao-3d sur le N100.**
L762: - `/srv/casatao-3d/` : app, Dockerfile, `compose.yml`. Image `yos/casatao-3d:20261201` : node:22-alpine, pnpm 10.4.1, `pnpm install --prod --frozen-lockfile`.
L763: - Conteneur `casatao-3d-n100` : uid 1000 (`node`), rootfs en lecture seule, `cap_drop ALL`, `no-new-privileges`, 256 Mo, port `127.0.0.1:18766→8766`.
L764: - Unité système `casatao-3d.service` (compose up), active et enabled.
L765: - Tests :
L766:   - `curl` local : 200 text/html, 367 655 o, `<title>CasaTAO Browser 3D</title>`, asset JS 200 ;
L767:   - Serve `https://anandaz-n100.tail7c87e1.ts.net:10453` (tailnet only) → `127.0.0.1:18766` : HTTPS 200 depuis la box via le tailnet, TLS vérifié ;
L768:   - hors tailnet : injoignable.
L769: - Différence de Serve : seul `:10453` a été ajouté. `AllowFunnel` reste limité à `:443` et `:10000`, inchangés.
L770: - 8766 (portail) et 10452 (shadow ingress) ne sont pas touchés.
L771: 
L772: **3. eYa et autonovel.** Archive seulement. Rien n'a été relancé : pas de service, de port ni de Serve.
L773: 
L774: **4. Ménage Paperclip.** SQL en une seule transaction, avec un commentaire système sur chaque issue.
L775: - 22 issues de test, simulation ou canari passent en `cancelled` : YWO-1 à 4 ([SIM]), 46 à 49, 63 à 72 (smokes, diagnostics et E2E du 10–11.11), 80, 81, 83 et 84.
L776: - Réveils en attente : 0 (seuls 4 `timed_out` du 09.11 restent, déjà terminés). Runs en attente : 0.
L777: - 32 issues encore ouvertes sont gardées, car ce sont des projets réels (DOMUS, LUDIVINE, ELYSIUM, eYa V1 P0, etc.). C'est à Yan de les trier.
L778: 
L779: **5. Inventaire Docker** (lecture seule). 108 conteneurs arrêtés, 15,6 Gio de couches inscriptibles :
L780: - 102 jobs `yos-codex-runner:20261121` du 21 au 23.11 (15,52 Gio, dont 64 de plus de 200 Mo) ;
L814: 
L815: **Artefacts.** `veille/test-equipe-migration-cc/raw/` (traces, commentaires, outils, inventaire, scripts sans clé). Sauvegarde de cette note avant le §24 : `raw/2026-11-29-chaine-yos.before-p24.md`.
L816: 
L817: **GO restants.**
L818: - DNS `yos.one`, `www` et `actuator`.
L819: - Arrêt de `casatao-3d` et des Vite eYa sur le CC, puis décommission du CC (après rclone).
L820: - Purge des conteneurs arrêtés.
L821: - Merge de la PR #659.
L822: - `.env` d'autonovel dans 1Password.
L823: - Retrait de `yos-manus-watch` après L3.
L824: 
L825: ### §24b — Suppression des conteneurs arrêtés (GO Yan, carte t487s3044, 01.12.2026, 11:21 Zurich)
L826: 
L827: « Oui, supprime les 107 conteneurs arrêtés et garde n8n-old. »
L828: 
L829: - **Liste exacte avant suppression.** Elle est dans `/srv/yos-n100/rollback/cc-migration-20261201-1106/`, en deux fichiers :
L830:   - `purge-list-20261201.txt` (ID, nom, image, état, date) ;
L1473: ## §41 — Règle PMO reconfirmée : Paperclip reste un outil d'exécution (7 déc. 2026, 09:33 Europe/Zurich, décision de Yan sur carte t552s3646)
L1474: 
L1475: - **Décision de Yan** (citation verbatim) : « La règle PMO reste. Paperclip n'est qu'un outil d'exécution : ses projets doivent pointer vers un ID de l'index Git, et un nouveau projet passe par une PR. On revoit la synchro vers Paperclip s'il fait ses preuves en décembre. »
L1476: - **Reconfirmation** de `DEC-2026-11-18-archi-pmo-index` (active depuis le 30.11.2026). L'énoncé du 18.11 n'est pas réécrit. YOS ARCHI reste le seul PMO ; la seule liste est l'index Git (`ppm/registries/PROJECT-REGISTRY.yaml` et `ppm/views/PROJECT-INDEX.md`).
L1477: - **Rejeté pour l'instant** : Paperclip comme tableau de bord unique du portefeuille (formulation des docs v0.4 du 7.12, point 5 de `BACKLOG-V0.4.md`). Cette formulation n'était pas une décision de Yan.
L1478: - **Synchro index → Paperclip** : à revoir fin décembre, seulement si Paperclip fait ses preuves. Non autorisée par cette entrée.
L1479: - Les tickets Paperclip YWO-100 à YWO-114 restent de l'exécution. Un mapping vers des ID d'index déjà existants (ou une nouvelle entrée à proposer par PR) est dans le corps de la PR d'application. Aucun projet n'est ajouté unilatéralement au registre.
L1480: 
L1481: ## §42 — Writer Studio : quarantaine du 11.11 levée, inscription à l'index (7 déc. 2026, 09:43 Europe/Zurich, GO Yan carte pt553u)
L1482: 
L1483: - **Décision de Yan** : « Lève la quarantaine ». Entrée `DEC-2026-12-07-writer-studio-quarantaine-levee`. Ticket Paperclip : YWO-111.
L1484: - **Index** : nouvelle entrée `NEW:writer-studio` (famille YOS, parent `YW-000100`, statut actif, décision `decided`). Identité YW à attribuer sur OK de Yan ; pas d'émission unilatérale d'un identifiant YW.
L1485: - **Cette PR est documentaire** : registre, ledger, OVERVIEW, ce delta. Elle ne retire pas les barrières encore présentes sur `main` (PRs fusionnées #578, #579, #581 : routes HTTP de génération en 503, stop en 409, lanceurs `YOS0/runtime/writer/paused-entrypoints/` en code 78). Elle ne restaure aucun fichier, ne signale aucun processus, ne redémarre aucun service et ne déploie rien.
L1486: - **Hôte (opérateur CC, hors git)** : au 11.11, le scope systemd utilisateur `yos-writer-quarantine-20261111.scope` retenait trois processus pipeline en SIGSTOP ; copies des lanceurs dans le dossier rollback `writer-entrypoints-20261111` sur l'opérateur. Après près d'un mois, et le ménage CC du 7.12, cet état hôte est à vérifier avant tout geste. Ne pas arrêter le scope ni signaler ces processus sans plan de récupération. Le travail en mémoire peut déjà être perdu si l'hôte a redémarré.
L1487: - **GO d'exécution distinct requis** avant : inspection du scope et du dossier rollback ; éventuel retrait des barrières HTTP (et bouton UI) ; éventuelle restauration des lanceurs — seulement depuis le rollback, et seulement après un pipeline borné à un chapitre, sûr pour le coût et pour Git. Les anciens lanceurs non bornés restent interdits.
L1488: - La section §41 (ci-dessus) vient de la PR #678 (règle PMO / Paperclip, désormais sur main). Cette note reste en §42.
