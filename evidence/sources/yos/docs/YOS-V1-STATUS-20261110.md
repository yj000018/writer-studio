# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/docs/YOS-V1-STATUS-20261110.md

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L67: `yos-cockpit.service` (port 8080) · `yos-grok-worker.service` (worker permanent broker) · `casatao-3d.service` (port 8766) — tous actifs et restart-on-failure.
L68: 
L69: ---
L70: 
L71: ## 2. Ce qui reste ouvert (honnêtement documenté)
L72: 
L73: | Élément | État réel | Prochaine action |
L74: |---|---|---|
L75: | AutoNovel — nouveau thème « Whispers of the Willow » | concept généré (1126 chars) ; foundation phase lente (~7 min sur OpenRouter) | lancer la foundation en tâche de fond quand les crédits le permettent |
L76: | Vrais endpoints externes ChatGPT/Grok/Dots | adapters & envelopes signées prêts ; **pas d'API externe réelle branchée** (manque credentials tiers) | confier l'implémentation externe à Manus via la tâche GitHub outgress déjà déposée |
L77: | Paperclip adapter-runs natifs | modèle d'exécution tranché (exécution directe par le worker permanent pour stabilité) ; exécution par heartbeat Paperclip documentée avec ses conditions | décision formelle rédigée, reprendre après documentation officielle |
L78: | Images/renders FLUX réels | plugin backend câblé ; clé FLUX/fal.ai nécessaire pour le rendu pixel | injection de clé à la volée via broker permanent |
L79: 
L80: ---
L81: 
L82: ## 3. URLs du cockpit
L83: 
L84: | Interface | URL |
L85: |---|---|
L86: | **Cockpit Y-OS (point d'entrée unique)** | `https://<hôte-portail-privé>:10450/` |
L87: | Writer Studio | `:10450/writer/` |
L88: | Visual Studio | `:10450/visual/` |
L89: | Spatial Studio | `:10450/spatial/` |
L90: | Application 3D casatao-3d (plein écran) | `https://<hôte-portail-privé>:10452/` |
L91: | Mission Flow | `:10450/flow/` |
L92: | Point exécutif Lakshmi | `:10450/lakshmi/` |
L93: | Paperclip | `https://<hôte-portail-privé>:10446/YWO/dashboard` |
L94: | Hermes UI | `:10449` |
L95: | OpenViking | `:10445` |
