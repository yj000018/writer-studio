# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/docs/decisions/DECISION-LEDGER.md

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L1: # Durable decision ledger — yOS
L2: 
L3: ## PPM-2026-12-07-writer-studio — Levée de quarantaine Writer Studio
L4: 
L5: Statut : décidée par Yan le 7.12.2026 à 09:43 (Europe/Zurich), carte pt553u. Responsable de l'application : YOS ARCHI. Cette entrée ne fusionne rien et ne déploie rien.
L6: 
L7: Citation verbatim de Yan : « Lève la quarantaine ».
L8: 
L9: La quarantaine de Writer Studio, en place depuis le 11.11.2026, est levée. Writer Studio est inscrit à l'index canonique sous la clé `NEW:writer-studio` (famille YOS, parent `YW-000100`, ticket Paperclip YWO-111). Identité YW à attribuer plus tard, sur OK de Yan. Entrée de décision : `DEC-2026-12-07-writer-studio-quarantaine-levee`.
L10: 
L11: Cette PR est uniquement documentaire et de registre. Elle ne retire pas les barrières runtime encore présentes sur `main` (PRs #578, #579, #581 : HTTP 503/409, lanceurs en code 78), ne restaure aucun fichier, ne signale et ne redémarre aucun processus sur l'opérateur, et ne déploie rien. Les gestes d'exécution restent soumis à un GO distinct.
L12: 
L13: ## PPM-2026-12-07 — Règle PMO reconfirmée, Paperclip outil d'exécution
L14: 
L15: Statut : décision de Yan le 7.12.2026 à 09:33 (Europe/Zurich), confirmée sur carte t552s3646. Responsable de l'application : YOS ARCHI. Cette entrée ne fusionne rien, ne déploie rien, et n'ajoute aucun projet au registre.
L16: 
L17: Citation verbatim de Yan : « La règle PMO reste. Paperclip n'est qu'un outil d'exécution : ses projets doivent pointer vers un ID de l'index Git, et un nouveau projet passe par une PR. On revoit la synchro vers Paperclip s'il fait ses preuves en décembre. »
