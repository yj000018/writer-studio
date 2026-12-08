# Writer Studio

> L'atelier littéraire de Y-OS : un méta-système de co-écriture **top-down**. On ne demande pas à l'IA de corriger des phrases ; on définit un univers, ses paramètres, ses règles et son objectif, et le studio **compile** l'œuvre, niveau par niveau, sous budget et sous preuve.

**Statut : conception v3 (fusion), 2026-12-08 — proposée, non implémentée.** Aucun GO runtime : les barrières de l'ancien studio restent en place (voir [AGENTS.md](AGENTS.md)).

## Commencer ici

| Besoin | Document |
|---|---|
| Ouvrir l'application (version publiée, lecture du canon Ludivine ; envois en issues GitHub) | https://writer-studio-theta.vercel.app/ · [STUDIO-APP-v1 §4 bis](spec/STUDIO-APP-v1.md) |
| Comprendre le studio | [spec/SPEC-v3.md](spec/SPEC-v3.md) |
| Contrats (objets, frontières, états) | [spec/CONTRATS-v3.md](spec/CONTRATS-v3.md) |
| Fiction initiatique (Ludivine) | [spec/packs/fiction-initiatique.md](spec/packs/fiction-initiatique.md) |
| Essais et visions (ELYSIUM…) | [spec/packs/essai-vision.md](spec/packs/essai-vision.md) |
| Feuille de route 2027 | [spec/ROADMAP-2027.md](spec/ROADMAP-2027.md) |
| Maïeute : questions L0 et premier test | [spec/maieutique/PROTOCOLE-L0.md](spec/maieutique/PROTOCOLE-L0.md) · [test T01](tests/T01-maieute-L0-ludivine.md) · [test T02](tests/T02-maieute-L0-suite-ludivine.md) |
| Fiches d'agent | [Maïeute](agents/MAIEUTE.md) · [Gardien du canon](agents/GARDIEN.md) |
| Plateforme v1 (proposition) | [spec/PLATEFORME-v1.md](spec/PLATEFORME-v1.md) : Bible, personnages, lieux, visages, motifs, ossature, rythmes, tons |
| Outils du canon | `tools/canon_check.py` (vérificateur) · `tools/canon_pack.py` (canon pack) · `tools/canon_propagate.py` (propagateur : ce qu'un changement rend périmé) · `tools/canon_revalidate.py` (revalidation « toujours vrai ? ») · `tools/canon_bible.py` (la Bible assemblée) · `tools/canon_outline.py` (colonne et Matrix) · `tools/canon_map.py` (carte interactive) · `tools/canon_mapping.py` (mapping du credo, L4) · `tools/canon_selftest.py` · gabarits : [Bible](templates/bible/README.md), [ossature](templates/ossature/README.md), [mapping](templates/mapping/README.md) |
| Décisions | [Journal des décisions de Yannick](spec/decisions/JOURNAL-DECISIONS-Y.md) · [ADR-0001](spec/decisions/ADR-0001-noyau-generique-deux-modes.md) · [ADR-0002](spec/decisions/ADR-0002-fusion-v3.md) |
| Ce qui vient d'où | [MERGE-LOG.md](MERGE-LOG.md) |
| Ce qui a été écarté | [archive/](archive/README.md) |
| Histoire et preuves de l'ancien studio | [DOSSIER-RECUPERATION.md](DOSSIER-RECUPERATION.md) |
| Règles pour les agents | [AGENTS.md](AGENTS.md) · [PROJECT.md](PROJECT.md) |

## En une image

```mermaid
flowchart TD
    Y(["Yannick — gardien du sens"]) <--> MA["Maïeute"]
    MA --> CANON[("Canon de l'œuvre<br/>graphe versionné")]
    CANON --> AUTH["Mode auteur<br/>runs budgétés, validés"]
    CANON --> LIVE["Mode direct<br/>lecture seule du canon"]
    AUTH --> OUT1["Livres · briefs audio et illustration · exports"]
    LIVE --> OUT2["« Demander à Ludivine » · histoires interactives"]
```

## Trois sources fusionnées

1. **L'ancien studio** (AutoNovel → Writer Studio, nov.–déc. 2026) : chaîne de fondation, révision adversariale, maîtrise des coûts, lecteur, contrats de preuve.
2. **La spec v2** (7 décembre 2026, avec Yannick) : approche top-down, graphe, propagation, Maïeute, noyau + extensions, deux modes.
3. **Le travail GPT sur le rattachement Y-OS** (PR #683 de `yj000018/YOS`) : identité du projet sans nouvelle identité YW.

Identité : `NEW:writer-studio`, parent `YW-000100`. La gouvernance et le runtime restent dans `yj000018/YOS`.

## Contrôles documentaires

```bash
python3 tools/check_docs.py
python3 tools/check_sources.py
```

Ils vérifient liens, contrats racine, secrets et empreintes, sans exécuter de code historique.

## Outils du canon d'une œuvre

```bash
python3 tools/canon_check.py ../LUDIVINE/canon          # vérificateur (moitié mécanique du Gardien)
python3 tools/canon_pack.py ../LUDIVINE/canon --max-level L2 -o pack.md   # canon pack + empreinte
python3 tools/canon_propagate.py ../LUDIVINE/canon LUD-L1-01             # simulation : nœuds dérivés ; --apply les passe en stale
python3 tools/canon_revalidate.py ../LUDIVINE/canon --list          # nœuds stale à présenter à l'auteur
python3 tools/canon_bible.py ../LUDIVINE/canon -o bible.md            # la Bible : vision, arc, personnages, lieux, visages, motifs
python3 tools/canon_outline.py ../LUDIVINE/canon -o ossature.md       # la colonne et la Matrix de chaque livre
python3 tools/canon_map.py ../LUDIVINE/canon -o carte.html             # la carte interactive, avec simulation de propagation
python3 tools/canon_mapping.py ../LUDIVINE/canon -o mapping.md       # grille, fils d'ascension, alertes et suggestions du mapping
python3 tools/canon_selftest.py                          # auto-test sur un canon volontairement défectueux
```

Outils neufs, sans dépendance ni réseau ; ils lisent le canon et ne modifient rien.
