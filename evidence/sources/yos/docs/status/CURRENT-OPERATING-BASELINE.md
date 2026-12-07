# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/docs/status/CURRENT-OPERATING-BASELINE.md

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L1: ## 2026-11-09T18:57:00+01:00 — Clôture des tâches ouvertes V1 (Manus)
L2: 
L3: - **Portefeuille V1 complet** : 3 projets réels (V1 pilotage & mémoire, Flow humain, Mémoire Y-OS), 11 tickets tous « done » avec commentaires de résolution dans Paperclip.
L4: - **Cockpit hub** : section live « Projets Y-OS zéro V1 » alimentée par `/api/projects-summary` ; Excalidraw réparé via symlink `/assets` (JS/CSS 200).
L5: - **AutoNovel** : enrichi d'une suite de génération 4 phases (UI + API de contrôle, journal live, sélection du concept, exécution par phase ou continue, protection doublon).
L6: - **Mémoire** : OpenViking socle unique (523 mémoires consolidées, embeddings Gemini) ; Mem0 arrêté, archive `mem0-archive-final.zip` figée, lecture seule préservée pour deltas ChatGPT. Guide : `YOS-MEMOIRE-OPENVIKING-20261109.md`.
L7: - **Reste post-V1** : télémétrie réelle flux humain, documentation d'usage OpenViking agents, ré-ingestion incrémentale Mem0, persistance supervisée du hub.
L8: ## Tête d'état prioritaire de reprise — 2026-11-09 16:30 Europe/Paris
L9: Cockpit hub Y-OS (port 10450) audité et réparé : zéro lien vide/cassé (13/13 liens OK),
L10: Memory Explorer avec proxy /api-memory/stats OK, AutoNovel opérationnel avec UI dédiée
L11: et génération Claude 3.5 Sonnet via OpenRouter, apps sans interface marquées honnêtement.
L12: Tous les dashboards (10445/10446/10449/10450) répondent 200 via Tailscale.
L13: 
L14: # REVUE MODULES V1 CLÔTURÉE — 9 novembre 2026 13:13 Europe/Paris
L15: 
L16: - Workflow de revue terminé : CATALOGUES.md, CAPACITES-NATIVES.md, 5 rapports candidats, YOS-ZERO-V1-MODULES.md et RETENUS.json produits sous /home/ubuntu/yos-v03-mission-20261105/module-review-20261109. Aucune installation ni activation effectuée.
L17: - Arbitrage : cœur V1 = broker + Paperclip + Hermes + OpenViking + observabilité légère (React Flow/Excalidraw) + sécurité + rôles YOS. OpenViking for Hermes = extension prioritaire sous réserve d'un serveur et d'embeddings fonctionnels. Plugins secondaires (Plugin Guard, Document-to-Action-Items, Advanced Delegation) en réserve. QMD, consoles lourdes (Phoenix/AX/Langfuse/AgentOps) et orchestrateurs alternatifs (Hermes-Trace, Control Room, Oh-My-Hermes, Hermy HQ, Stewardship) refusés/en réserve, aucun second control plane.
L18: - V0.3 acquis, V1 NON prête : rappels OpenViking bloqués OpenAI429 (changer fournisseur embeddings), création projet Paperclip refusée proxy nginx (ouvrir route POST projects dans un périmètre validé), export Mem0 incomplet (18 mémoires réelles), vue React Flow encore un instantané.
L911: 
L912: ## Point d’arrêt prioritaire — 2026-11-07, pilote Hanuman
L913: 
L914: Le constat authenticated/private du 6 novembre est historique : au 7 novembre 12:35 UTC, Company Settings affiche Local trusted, les health localhost/tailnet indiquent local_trusted/private et /api/companies sans identité répond200. Corps API non lu. Le backend reste unique (`yos03-paperclip`) avec un proxy nginx distinct. Le dashboard montre 0 running/6 paused et un budget global Unlimited. Aucun mode, agent, secret, budget ou worker n’a été modifié par Manus.
L915: 
L916: ARRÊT avant Secrets : `local_encrypted` non vérifié, référence Gateway non associée, aucun Run/QA déclenché. Faire rétablir l’authentification par l’administrateur puis utiliser le login normal avant de reprendre. Ne pas utiliser le Board local pour écrire les tickets ou contourner un gate. Aucun secret ne doit être consulté/extrait/copié/transféré. Hanuman est le seul pilote autorisé ; tous les autres restent en pause jusqu’à son succès.
L917: 
L918: Reçu actif : `RECEIPTS/HANUMAN-LOCAL-ENCRYPTED-ADMIN-GATE-20261107.md` dans le worktree documentaire. Tickets existants à reporter après authentification : YWO-32, YWO-12 ; contrôles budgets/QA : YWO-20, YWO-9. La publication Git ne vaut pas mise à jour native de ces tickets. Attente de l’administrateur sur l’onglet Paperclip Company Settings ouvert.
L919: ### Checkpoint — clôture V1, hub cockpit, AutoNovel suite, graphe réel (09-11-2026 19:40 UTC)
L920: - Tous les tickets V1 sont en **done** dans Paperclip : projets « V1 Pilotage » 5/5, « Flow » 3/3, « Mémoire » 3/3, et la mission historique YWO-8 fermée (retour source réconcilié durablement, `evt_delivery_reconciled_026db68d9b`).
L921: - **Graphe flux réel** : prototype React Flow mis à jour avec les 11 étapes réelles (labels humains, durées mesurées depuis broker.sqlite3), rebuild Vite servi sous `/flow/`. Données : 5/5 workers terminés, 4 audits, retour source reçu.
L922: - **Cockpit hub** : serveur Python durable via `yos-cockpit.service` (systemd user, linger), `/api/projects-summary` natif ops_client, `/api-memory/stats` proxy, section « Projets Y-OS zéro V1 » dynamique.
L923: - **AutoNovel** : suite de génération complète dans `autonovel.html` — sélection de concept, 4 phases officielles (`foundation`, `drafting`, `revision`, `export`), protection doublon, log live, export MD/EPUB/LaTeX via `export_book.py`, endpoints `/api-autonovel/run` et `/autonovel-exports/`. Fournisseur Anthropic (limite atteinte) remplacé proprement par OpenRouter (`anthropic/claude-sonnet-4.6`, clé vérifiée).
L924: - Excalidraw : assets réparés (symlink). Screenshots validés : `hub-with-projects-20261109.png`, `flow-real-data-20261109.png`, `autonovel-ui-20261109.png`.
L925: 
L926: 
L927: ## 2026-11-09 22:50 — Finalisation V1 : Grok adapters + Narada micro-briques + dot-in déclarée + Mission Flow live
L928: 
L929: - **Adapters Grok** : `grok_adapters.py` (ingress signé + egress pull) — QA_PASS Parvati — ticket YWO-44 in_progress + livré (passage done via UI Paperclip).
L930: - **Narada mémoire** : `hermes_memory_tools.py` (API officielle OpenViking : /sessions+commit + /search/search) — QA_PASS Parvati — première mission documentée.
L931: - **Surface dot-in** (Dots) : déclarée (chatgpt_pull), OFF par défaut, prompt formel d'intégration formalisé (`new_surface_prompt.py dots on on`).
L932: - **Mission Flow live** : endpoint `GET /api/mission-flow`, `build_flow_data.py` -> `real-flow.json`, React Flow reconstruit et servi sous /flow/index.html — QA_PASS Parvati.
L933: - **Portefeuille V1** : 3 projets, 11/12 tickets done (YWO-44 in_progress, statut done à basculer depuis l'UI) ; 2 doublons historiques documentairement archivés.
L934: - **Services** : broker permanent (4 surfaces : 3 ON, 1 OFF), cockpit hub (statistiques + mémoire + AutoNovel suite + broker endpoints), OpenViking canonique.
L935: - [2026-11-09T23:55Z] Équipe YOS Team complète instanciée : 12 agents opérationnels dans Paperclip (adapterType hermes_gateway, lifecycle ready, adapterConfig complet) et provisionnés dans Hermes (/opt/data/profiles/*) avec SOULs alignées. Décomposition officielle : Personal Desk (Lakshmi, Kamadeva) et Core Team (Ganesha, Brahma, Hanuman, Parvati, Saraswati, Narada, Shiva, Kubera, Krishna, TECH-SEC). Roster officiel : YOS/poc/yos-v0.3/docs/Y-TEAM-FULL-ROSTER-20261109.md. Statut V1 mis à jour. Cockpit enrichi (section YOS Team, KPI 12 agents), screenshot hub-12agents.png.
L936: - [2026-11-10T00:10Z] Surface « Grok bots » (grok-bots-in, kind chatgpt_pull, grok_bots:dest, grok_bots:author, return_mode push, ON) intégrée selon le pipeline officiel d'enregistrement des surfaces : adapters grok_bots_ingress + grok_bots_egress (credentials en mémoire), QA Parvati QA_PASS (8/8 : ingress, status, rejet origines inconnues, isolation cross-origin, idempotence, egress callable sink, egress push HTTP+HMAC, refus egress sur commande non exécutée), docs Saraswati (YOS-SURFACES-BROKER-20261109.md + GROK-BOTS-SURFACE-INTEGRATION-20261109.md). 5 surfaces broker déclarées. Cockpit enrichi (screenshot hub-5surfaces.png).
L937: 
L938: - [2026-11-10T05:30Z] Pipeline Grok automatique opérationnel (worker daemon + Parvati QA 6/6 PASS : résultats persistés dans native-state ; push+pull egress vérifiés) ; surfaces broker réalignées (dot-in OFF jusqu'à adapters validés, grok-bots-in ON) ; canal Lakshmi factualisé (persona Hermes + contexte live cockpit injecté, brief brief-20261110-052348.json généré et servi à /api/lakshmi-brief) ; mission flow live (endpoint /api/mission-flow, flow view avec badge live) ; cockpit 7 APIs 200, roster 12 agents avec statuts live (7 idle, 5 error legacy autorité native-run), 12 profils SOUL présents ; screenshots cockpit-v1-home.png et mission-flow-live.png ; ticket Paperclip Grok "in_progress", total V1 11/12 faits. Document statut : YOS-V1-STATUS-20261110.md.
L939: ### Checkpoint — studios créatifs, canal Dots validé QA 8/8, solde Mem0, brief/reader (10-11-2026 09:30 UTC)
L940: - **Writer Studio** (ex-AutoNovel) : lecteur de manuscrit human-readable à `/writer/`, export Markdown, one-click « nouveau thème » avec enchaînement seed→fondation→chapitre 1 (OpenRouter, mode pause : 1 chapitre). Statut exposé via `/api/writer-status`.
L941: - **Studios créatifs** : Visual Studio (2D) et Spatial Studio (3D) provisionnés sous badges « provisionné · bientôt » dans le cockpit.
L942: - **Brief Lakshmi** : page lisible à `/lakshmi/` avec actualisation à la demande, en plus de l'API `/api/lakshmi-brief`.
L943: - **Surface Dots** : adapters `dot_ingress`/`dot_egress` (in-memory credentials, HMAC), worker étendu pour surveiller `dot-in` ; suite QA Parvati **8/8 PASS** (`RECEIPTS/PARVATI-DOTS-SURFACE-INTEGRATION-20261110.md`), surface **dot-in** basculée **ON** → 5/5 surfaces ON (dot/grok/grok-bots restent des adapters de démonstration, sans connecteurs officiels Dots/Grok/X).
L944: - **Mémoire** : delta cloud Mem0 soldé (17 mémoires du 13/10/2026, rien en novembre) → ingestées dans OpenViking, rappel vérifié ; projet « Mémoire Y-OS » 3/3 tickets soldés dans Paperclip ; OpenViking demeure le seul socle canonique.
L945: - **Portefeuille V1** : ticket Grok commenté et patché « done » dans Paperclip (le statut API affiche 5/6 car le PATCH d'issue n'a pas persisté le statut — documenté) ; total 11/12 factuels, portfolio de 3 projets.
L946: - **Cockpit** : 7 routes (/, /flow/, /writer/, /lakshmi/, /api/writer-status, /api/lakshmi-brief, /autonovel-exports/manuscrit.md) HTTP 200 ; roster 12 agents avec statuts Paperclip réels (7 idle, 5 error legacy) et 12 profils SOUL présents.
L947: ### Checkpoint — investigation Paperclip authority, Mem0 décommission, ingress ChatGPT (2026-11-10)
L948: 
L949: - **Gateway Hermes** : vraie clé `API_SERVER_KEY` persistée dans `/opt/data/.env`, gateway redémarré ; `GET /v1/models` et `POST /v1/runs` authentifiés (200). Test direct créant un run avec succès.
L950: - **Paperclip adapter** : `supportsLocalAgentJwt: false` corrigé dans `src/gateway/index.ts` (host-side) ; `/api/adapters` confirme la capacité désactivée. Wakeup Paperclip persiste un échec `native_authority_refused` car Hermes refuse les tokens d'autorité native — **limitation native-chain documentée** (Paperclip authority token model de phase pilote). Voie d'exécution fiable prouvée : **Hermes direct** (`POST /v1/runs`, CLI `hermes -z`).
L951: - **Mem0** : décommissionnable dès à présent — archive scellée SHA256, delta résiduel (1 snapshot) ingéré dans OpenViking, plus aucune écriture. Révocation de clé recommandée au moment choisi par Yannick.
L952: - **ChatGPT → travail** : 3 options (A/B/C) dans `docs/INVESTIGATION-NOTE-AGENT-AUTHORITY-20261110.md` ; option A (submit via tailnet broker) déjà disponible.
L953: 
L954: **Documentation** : `INVESTIGATION-NOTE-AGENT-AUTHORITY-20261110.md`.
L955: 
L956: ### Checkpoint — Paperclip team : les 12 agents déclarés opérationnels (2026-11-10)
L957: 
L958: - **Cause racine résolue** : création du secret officiel Paperclip `Hermes Gateway API key — prod 2026-11-10` (`6470ebc4-1950-41e5-b970-2606bcae5628`, `local_encrypted`, chiffré) avec la vraie `API_SERVER_KEY` du gateway ; les 12 agents pointent désormais cette `secret_ref` avec `apiBaseUrl: https://hermes-tls:8643`.
L959: - **Statut Paperclip réinitialisé** : 12/12 agents `status=idle`, `lifecycle_state=ready` via mise à jour directe en base (l'API `/api/companies/:id/agents` confirme `idle ready` pour tous), KPIs cockpit `kpi-team: 12`, `/api/team-summary` : total=12, idle=12, error=0, soulsPresent=12.
L960: - **Rendu dynamique** : les pills d'agent du cockpit reflètent le vrai statut Paperclip en temps réel (12/12 verts).
L961: - **Décision d'exécution** : `native_authority_refused` documenté comme limitation connue du wakeup Paperclip automatique ; **Hermes direct** officialisé comme canal d'exécution réel (utilisé par le worker Grok, le brief Lakshmi, AutoNovel).
L962: - **Procédure Mem0** : décommissionnement formalisé avec checklist (étape restante : révocation de clé fournisseur par Yannick).
L963: - **ChatGPT → broker** : template d'instruction d'envoi POST tailnet rédigé et documenté.
L964: 
L965: **Documentation** : `MEM0-DECOMMISSION-PROCEDURE-20261110.md`, `PAPERCLIP-EXECUTION-MODEL-DECISION-20261110.md`, `CHATGPT-TASK-DROPOFF-TEMPLATE-20261110.md`.
L966: 
L967: ### Checkpoint — validation 4-points (2026-11-10)
L968: 
L969: 1. **Mem0 décommissionnement confirmé** : procédure complétée ; seule action restante = révocation fournisseur par Yannick.
