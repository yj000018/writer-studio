# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/docs/architecture/OVERVIEW.md

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L621: | Q · Tech + Notion | Santé et maintenance des machines (procédure [SYSADMIN](../ops/SYSADMIN.md)) | Routine 08:00 / 13:00 / 19:00 ; silence si tout va bien |
L622: | Lakshmi | Chief of Staff, brief exécutif du cockpit (`/lakshmi/`) | Persona Hermes ; le brief live ne prouve pas le reste de la stack |
L623: | Hermes | Runtime d’exécution, portail Serve `:10449` sur l’opérateur | **Production sur `yos-cloud-operator`**. Parallèle N100 **fait** (Serve `:10449`, tailnet seulement, `e986f56`). Pas encore l’entrée officielle |
L624: | OpenViking | Mémoire / exploration, accès local sur l’opérateur | **Production sur `yos-cloud-operator`**. Parallèle N100 **fait**, **local seulement** (pas de Serve). Pas encore l’entrée officielle |
L625: | Worker broker (`yos-grok-worker`) | File de commandes sur l’opérateur | Voir baseline : file / exclusivité des écrivains non certifiées |
L626: | Paperclip | Contrôle des tâches, tickets, états d’agents (Serve `:10446` sur l’opérateur) | **Production sur `yos-cloud-operator`**. Parallèle N100 **fait** (Serve `:10446`, tailnet seulement) ; planificateur d’heartbeats désactivé sur le N100. États déclarés à vérifier ; ne pas reprendre les checkpoints « 12/12 mission accomplie » |
L627: | ShoppY | Seed Stuff vers `--DATA LAKE--/input` (pas d’écriture directe en base) | Proposition `#598` seulement |
L628: | ROBI | Flux biens de Roberta, avec son consentement | Hors data lake de Yan |
L629: | Writer Studio | Génération de manuscrit | Quarantaine du 11.11 **levée le 7.12** par Yan (`NEW:writer-studio`, YWO-111) ; génération toujours bloquée (HTTP 503, lanceurs en code 78) jusqu'à un GO distinct |
L630: | eYa | Produit eYa | En pause depuis le 4 novembre |
L631: | ChatGPT / MCP / Funnel | Surfaces d’entrée vers le broker | Plusieurs fermetures de sécurité le 11.11 ; ne pas réutiliser les anciens guides ni un secret dans une URL |
L632: 
L633: **Mise à jour 24.11.2026 (heure de Zurich), observation live, pas une bascule officielle :** Hermes, Paperclip et OpenViking **tournent sur le N100** ; les conteneurs équivalents du CC sont arrêtés depuis le 21.11, 22:33. Le portail parallèle N100 (`yos-n100-control`, Serve `:10447`) est vivant ; `yos-control` sur le CC est inactif. L’étape 2 (entrée officielle) attend toujours un GO de Yan. Les lignes du tableau ci-dessus datées du 12.11 sont conservées comme historique. Carte surveillance / remédiation : [`MONITORING-AND-REMEDIATION.md`](MONITORING-AND-REMEDIATION.md).
L634: 
L635: ## Structure documentaire du dépôt (historique 2026-10-01)
L636: 
L637: `docs/` est une porte d’entrée, pas une seconde ontologie. Chemins conservés : [`00_META`](../../00_META), [`01_BACKBONE`](../../01_BACKBONE), [`ontology`](../../ontology), [`YOS0`](../../YOS0), [`yos-governance`](../../yos-governance). L’activation runtime exige des reçus hôte indépendants. Il n’y a pas de commande de build pour tout le domaine.
