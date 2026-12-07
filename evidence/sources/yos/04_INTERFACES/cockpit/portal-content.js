# Extrait historique ciblé Writer Studio

Source : https://github.com/yj000018/YOS/blob/551cab7bf59be2cc0f047c7647948fc3a64cb324/04_INTERFACES/cockpit/portal-content.js

Les numéros L indiquent les lignes de la source complète. Le fichier intégral n’est pas dupliqué pour éviter de rapatrier des projets sans rapport.

L493:         },
L494:         {
L495:           id: "studios", title: "Studios",
L496:           intro: "Ateliers servis en même origine par ce portail (/studios/…). Writer est en lecture seule, génération toujours en pause. Les APIs live du Hub (manuscrit, brief IA, dépôt broker) ne sont pas proxyfiées ici : l'état est indiqué sur chaque fiche, avec un lien de repli si besoin.",
L497:           sections: [
L498:             {
L499:               id: "studios-liste", title: "Studios", open: true,
L500:               cards: [
L501:                 { ico: "✍", t: "Writer Studio", b: B.pause, port: "/studios/writer/", p: "Atelier littéraire (ex-AutoNovel), en même origine. Lecture seule : la génération reste en pause, aucun crédit n'est consommé. Le manuscrit live n'est pas encore servi par ce serveur.", more: ["Repli : le lecteur historique du Hub peut encore afficher le manuscrit, si le service Hub tourne."], links: [["Ouvrir Writer (même origine)", STUDIO_WRITER], ["Lecteur historique (Hub, repli)", HUB_LEGACY + "writer/"]] },
L502:                 { ico: "◐", t: "Visual Studio", b: ["ok", "Même origine"], port: "/studios/visual/", p: "Atelier 2D en même origine : composition de brief, documentation Canva/Flux. Le brief IA et le dépôt dans le broker restent sur les APIs du Hub, pas encore en même origine.", links: [["Ouvrir Visual (même origine)", STUDIO_VISUAL], ["Atelier historique (Hub, repli)", HUB_LEGACY + "visual/"]] },
L503:                 { ico: "⬢", t: "Spatial Studio", b: ["ok", "Même origine"], port: "/studios/spatial/ · app :10452", p: "Page d'atelier en même origine. Le viewer 3D casatao-3d (Three.js) reste l'application dédiée sur l'opérateur, distincte de CasaTAO sur le N100.", links: [["Ouvrir Spatial (même origine)", STUDIO_SPATIAL], ["App 3D (opérateur :10452)", CASATAO_3D]] },
L504:                 { ico: "⤳", t: "Mission Flow", b: B.active, port: "/studios/flow/", p: "Trace d'exécution live : schéma style croquis, preuves réelles des deux cycles (succès 5 workers + échec OpenAI géré), chronologie, Mermaid exportable et JSON brut.", links: [["Ouvrir Mission Flow (même origine)", STUDIO_FLOW], ["Vue historique (Hub, repli)", HUB_LEGACY + "flow/"]] }
L505:               ]
L506:             },
L507:             {
L508:               id: "studios-autres", title: "Autres ateliers",
L509:               cards: [
