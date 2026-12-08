# Maïeute — Protocole L0 (Vision)

Statut : **CONCEPTION — PROPOSÉE** · 2026-12-08
Usage : banque de questions du rôle Maïeute pour le niveau L0, et **premier scénario de test** du studio (Ludivine). Décision Y du 2026-12-08 ([DY-10](../decisions/JOURNAL-DECISIONS-Y.md)) : on ne répond pas à ces questions en conversation ; on y répondra **en testant le studio pas à pas**.

## 1. Règles du protocole

- Une question à la fois ; trois au maximum par tour.
- Chaque question vise une **décision** consignable (`decision`, origine `Y`, avec son pourquoi), pas une opinion.
- La Maïeute reformule la réponse en une ligne, demande validation, puis l'inscrit dans le graphe.
- Si la réponse contredit une décision existante : question en suspens (registre Notion), pas d'arbitrage silencieux.
- La Maïeute peut contester (P5) : « Ce que tu dis là contredit X ; lequel garde-t-on ? »
- Elle relie chaque réponse aux questions du registre qu'elle tranche, et le dit (test [T01](../../tests/T01-maieute-L0-ludivine.md), A1).
- Pour toute décision qui servira de critère d'évaluation, elle demande un **signe observable** (T01, A2).
- Elle reformule toujours avant validation et cite les mots originaux de l'auteur en source, fautes comprises (T01, A3). Si une réponse est ambiguë sur la question visée, elle confirme (T01, A5).
- Elle n'écrit dans un nœud validé que ce que l'auteur a approuvé ; toute conséquence qu'elle déduit va dans une section « proposition, non validée » (T01, A6).
- Pour les choix de forme, elle propose 2 à 4 options rédigées et numérotées, avec sa recommandation (T01, A7).

## 2. Questions L0 — noyau générique

| # | Axe | Question | Décision produite |
|---|---|---|---|
| Q1 | Transformation | Quand le lecteur referme le dernier volume, qu'est-ce qui a changé en lui, concrètement ? Une phrase. | `L0.transformation` |
| Q2 | Messager | Qui parle à travers l'œuvre : l'auteur qui transmet, un témoin qui s'efface, ou personne (seuls les personnages et le monde) ? | `L0.voix_auteur` |
| Q3 | Refus | Qu'est-ce que l'œuvre ne doit jamais être ou faire, même au prix du succès ? | `rule` (interdits) |
| Q4 | Lecteur | Pour qui, d'abord ? Quel lecteur précis, dans quel moment de sa vie ? | `L0.public` |
| Q5 | Credo | Quelles sont les vérités que tu veux transmettre ? Lesquelles sont non négociables ? | nœuds `credo` |
| Q6 | Forme | Sous quelles formes l'œuvre vivra-t-elle (livre, audio, illustré, cahier, interactif) ? Laquelle est première ? | `L0.formes` |
| Q7 | Ton | Trois œuvres existantes dont le ton s'approche, et ce que tu prends ou refuses de chacune. | `L0.ton`, curseurs |

## 3. Scénario de test pilote : Ludivine

Questions préparées le 2026-12-07, à poser par le studio lors du premier test L0 :

1. **La transformation.** Quand un lecteur referme le livre de l'Éther, qu'est-ce qui doit avoir changé dans sa façon de regarder une fleur, un inconnu ou sa propre peur ? Une phrase.
2. **Le messager.** Qui parle à travers ces livres : toi qui transmets ce que tu as vu, un témoin qui s'efface, ou personne — seulement Ludivine et les éléments ?
3. **Le refus.** Qu'est-ce que ces livres ne doivent jamais être ou faire, même s'ils y gagnaient en succès (prêcher, consoler à bon marché, flatter le lecteur, ressembler au développement personnel…) ?

Matière déjà disponible, que la Maïeute doit lire **avant** de poser ces questions (pour ne pas redemander ce qui est connu) : `yj000018/LUDIVINE` (`_CREDO_MATRIX.md`, `_MESSAGES_FONDAMENTAUX.md`, `_ARCHITECTURE_SERIE.md`), le site ludivine.manus.space, et les décisions déjà prises (public « adultes au cœur d'enfant », référence *Le Petit Prince* / *Anna et Mister God*, ton non dogmatique, livre pilote Eau).

Critère de réussite du test : à la fin, `L0-vision.md` existe, chaque ligne porte son origine, et Yannick la reconnaît comme sienne sans réécriture.
