# Y-OS v0.4 — Backlog produit issu de la validation v0.3

> Document vivant rédigé automatiquement suite aux preuves de la chaîne v0.3 (06-07/12/2026).
> Il synthétise les découvertes de ces sessions en projets, sous-projets et tickets Paperclip.

> **Correction, 7.12.2026 09:33 Europe/Zurich (décision de Yan, carte t552s3646, `DEC-2026-11-18-archi-pmo-index` reconfirmée).** Paperclip n'est pas le tableau de bord unique du portefeuille. La seule liste de projets reste l'index Git. Le point 5 et le ticket S4.3 ci-dessous sont alignés sur cette décision ; le reste du document n'est pas réécrit.

---

## 1. Contexte v0.3 : ce qui est validé et prêt à l'industrialisation

| Composant | Statut v0.3 | Preuve |
|---|---|---|
| Paperclip (control plane) | validé, 17 projets, 100+ issues | runs + mutations API mesurés |
| Hermes (exécuteur GLM-5.2) | validé, ~30k tok/run | runs 6-12s via API |
| OpenViking (mémoire sémantique) | validé, 557+ mémoires | recall + persist + re-indexation confirmés |
| Moteur d'ingress universel | validé, 11 surfaces | HMAC + Bearer authentifiés |
| Adaptateurs Telegram / email / voix / Grok | validés (démo) | 3 commandes aceptées |
| Sentinel (flux récurrent) | validé, timer toutes les 2h | 7.2s par run, Paperclip + OpenViking |
| 13 agents Y-Team | enregistrés, profilés | endpoint team-summary opérationnel |
| URL Registry | 27 services documentés | GET /api/url-registry |
| Writer Studio | chapitre 1 généré | 1 793 mots via Hermes |

---

## 2. Découvertes majeures à convertir en backlog

1. **Le broker permanent doit être 100% autonome** : aujourd'hui le script nohup tourne mais le service systemd attend l'enrôlement 1Password hôte.
2. **Les surfaces ont besoin de credentials réels** : tokens Telegram / Sendgrid / Hume injectables au runtime pour la livraison live.
3. **Le LLM exécutant doit appeler des outils de manière fiable** : GLM-5.2 n'émet pas toujours les calls; fallback orchestrateur nécessaire et éprouvé.
4. **La boucle multi-agents doit passer du hub-and-spoke au dialogue** : échanges direct agent→agent avec contexte pack partagé.
5. **Les projets Paperclip doivent pointer vers un ID de l'index Git** : un nouveau projet passe par une PR sur `ppm/registries/PROJECT-REGISTRY.yaml`. Paperclip n'est qu'un outil d'exécution, pas le tableau de bord unique du portefeuille (décision de Yan du 7.12.2026, 09:33 Europe/Zurich : reconfirmation de `DEC-2026-11-18-archi-pmo-index`).
6. **La persistance mémoire doit être automatique** : chaque clôture de session écrit son RETEX dans OpenViking.
7. **La visualisation de flux doit être interactive** : triggers depuis l'UI, badges d'état des agents.
8. **Le Writer Studio peut devenir une usine de contenu** : outline → chapitres → exports EPUB/PDF.
9. **L'équipe doit pouvoir s'auto-améliorer** : KPIs par agent, mise à jour des âmes (souls), tuning des prompts.
10. **La sécurité doit être relevée d'un cran** : rotation des secrets de démo, rate-limiting ingress, audit trail immuable.

---

## 3. Backlog structuré — 4 projets / 12 sous-projets (v0.4)

### Projet P1 — **Broker permanent & credentials de production**
- S1.1 Enrôlement 1Password hôte (non-chat) et activation `yos03-worker-broker.service`
- S1.2 Rotation des secrets HMAC de démo vers secrets générés + stockés en coffre
- S1.3 Rate-limiting et journal d'audit immuable sur l'ingress

### Projet P2 — **Surfaces réelles & adaptateurs de production**
- S2.1 Telegram : bot token réel, webhook exposé via Funnel/tunnel, egress live
- S2.2 Email : webhook inbound mail (Sendgrid/Postmark), egress SMTP réel
- S2.3 Voix : transcript navigateur Web Speech → ingress Bearer, egress Hume TTS
- S2.4 Grok : polling de mention et webhook public sécurisé

### Projet P3 — **Coordination multi-agents avancée & dialogue**
- S3.1 Context packs partagés inter-agents (Narada recall automatique)
- S3.2 Dialogue agent↔agent (ping-pong coordonné par Ganesha)
- S3.3 Auto-amélioration : KPIs agents + mise à jour des profils (âme/prompt)
- S3.4 Tool calling fiable côté LLM (fonctions typées + retry orchestrateur)

### Projet P4 — **Produits de surface (Writer Studio, Flow, Dashboard)**
- S4.1 Writer Studio : pipeline multi-chapitres + cohérence d'outline
- S4.2 Flow dashboard interactif (déclenchement de commande depuis l'UI)
- S4.3 Les projets Paperclip référencent un ID de l'index ; tout nouveau projet passe par une PR sur `ppm/registries/PROJECT-REGISTRY.yaml`
- S4.4 Boucle RETEX automatique à chaque clôture de session

---

## 4. Définition du Done v0.4

Un incrément est validé si :
1. Une commande réelle est passée par une **vraie surface externe** (pas une simulation)
2. La requête est **auto-classée et rattachée** au bon projet Paperclip
3. Deux agents au moins ont collaboré avec **contexte partagé traçable**
4. Le résultat est **egressé vers la source** et lisible
5. La mémoire d'exécution est **re-indexable et recallable** dans OpenViking
6. Tout est versionné dans Git avec preuve vérifiable

## 5. Calendrier indicatif

| Semaine | Objectif |
|---|---|
| S1 | P1 broker permanent + credentials |
| S2 | P2 Telegram/email/voix réels |
| S3 | P3 coordination & dialogue |
| S4 | P4 produits de surface + release v0.4 |


