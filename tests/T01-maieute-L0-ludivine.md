# Test T01 — Maïeute, niveau L0, Ludivine (à la main)

Date : 2026-12-08 · Mode : **à la main** (Claude joue le rôle Maïeute en suivant [PROTOCOLE-L0](../spec/maieutique/PROTOCOLE-L0.md)) · Aucun code exécuté, aucune génération de prose.

## Déroulé

| Étape | Ce qui s'est passé | Conforme au protocole ? |
|---|---|---|
| Lecture préalable | Dépôt LUDIVINE (credo, 7 messages, architecture), site, décisions déjà prises : la Maïeute expose d'abord ce qu'elle sait déjà (public, ton, finalité, credo, formes) | Oui |
| Questions | Q1 transformation, Q2 messager, Q3 refus — trois au maximum | Oui |
| Réponses | Yannick répond en style télégraphique, avec fautes de frappe ; reconstruction de l'intention nécessaire | — |
| Reformulation | Trois décisions d'une ligne, validées par « 1oui. » | Oui |
| Friction | La Maïeute relève que L0-02 tranche la question « maîtres ou Divines » et que L0-01 manque de signe observable | Oui (P5) |
| Suivi | Yannick donne les signes observables de l'éveil (L0-04, proposé) | Oui |
| Écriture | Nœuds écrits dans `LUDIVINE/canon/L0/` ([PR LUDIVINE #15](https://github.com/yj000018/LUDIVINE/pull/15)) | Oui |

## Produit

| Nœud | Statut |
|---|---|
| L0-01 Transformation | validé |
| L0-02 Voix (« la Vie parle à Ludivine, Ludivine parle au lecteur, l'auteur n'apparaît jamais ») | validé |
| L0-03 Refus (pas de new age bon marché) | validé |
| L0-04 Signes observables de l'éveil | proposé |

## Ce que le test apprend au studio

| # | Constat | Correction apportée |
|---|---|---|
| A1 | Une réponse peut trancher une question en suspens sans que l'auteur le voie | Règle ajoutée au protocole : la Maïeute relie chaque réponse aux questions du registre qu'elle tranche |
| A2 | Une décision abstraite (« éveil du cœur ») ne se vérifie pas | Règle ajoutée : la Maïeute demande un signe observable pour toute décision qui servira de critère |
| A3 | Les réponses arrivent en style télégraphique, avec fautes | Règle ajoutée : reformulation obligatoire avant validation, citation des mots originaux en source |
| A4 | Les champs du studio entraient en collision avec le schéma du vault (`status`) | Champs du studio préfixés `ws_` dans le canon |
| A5 | Une réponse peut porter sur plusieurs questions en une ligne (« Q3 ok ») | Ambiguïté résolue par le contexte ; à surveiller : la Maïeute doit numéroter et confirmer quand c'est ambigu |

## Reste ouvert

- Validation de L0-04.
- L0-02 : Ludivine s'adresse-t-elle directement au lecteur (« je » / « tu », notes du carnet) ou à travers un récit ?
- Conséquence de L0-02 sur la question « maîtres ou Divines » (registre Notion), à confirmer par Yannick.
