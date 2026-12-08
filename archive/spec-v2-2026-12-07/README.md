# Writer Studio

> Méta-système de co-écriture **top-down** de Y-OS.
> On n'écrit pas des phrases que l'IA corrige : on définit un univers, ses paramètres, ses règles et son objectif, et le studio **compile** l'œuvre, niveau par niveau.

Statut : **SPEC v2 — DRAFT** (2026-12-07). Rien n'est implémenté. Origine des idées : voir la colonne *Origine* dans chaque document (`Y` = Yannick / canon, `IA` = proposition à valider).

## Principe en une image

```mermaid
flowchart TD
    Y(["Yannick — gardien du sens"]) <--> CO["Maïeute"]
    CO --> CANON[("Canon de l'œuvre<br/>graphe versionné")]
    CANON --> AUTH["Mode AUTEUR<br/>lent, profond, validé"]
    CANON --> LIVE["Mode DIRECT<br/>génération à la demande"]
    AUTH --> OUT1["Livres · audio · illustrations · cahier · cartes"]
    LIVE --> OUT2["« Demander à Ludivine » · histoires interactives (My Magic Story Book)"]
```

## Lire dans cet ordre

1. [`docs/SPEC-v2.md`](docs/SPEC-v2.md) — le noyau : niveaux, graphe, rôles, boucles, propagation, deux modes.
2. [`packs/fiction-initiatique.md`](packs/fiction-initiatique.md) — extension pour Ludivine et toute fiction initiatique.
3. [`packs/essai-vision.md`](packs/essai-vision.md) — extension pour les essais civilisationnels (ELYSIUM, Civilizational Awakening).
4. [`docs/ROADMAP-2027.md`](docs/ROADMAP-2027.md) — janvier → décembre 2027.
5. [`docs/decisions/ADR-0001-noyau-generique-deux-modes.md`](docs/decisions/ADR-0001-noyau-generique-deux-modes.md)

## Œuvres servies

| Œuvre | Extension | Source de vérité actuelle |
|---|---|---|
| Ludivine & les Divines (pentalogie) | Fiction initiatique | `yj000018/LUDIVINE`, site ludivine.manus.space |
| Essais civilisationnels | Essai / vision | `yj000018/elysium-book`, `yj000018/civilizational-awakening` |
| My Magic Story Book | Fiction + mode direct | `yj000018/my-magic-story-book` |

## Questions en suspens

Registre unique dans Notion : *Writer Studio — Questions en suspens* (sous la page LUDIVINE). Une question non tranchée marque les nœuds qui en dépendent ; elle ne bloque pas le reste.
