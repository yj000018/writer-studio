# web/ — l'application publiée (Vercel, DY-53)

`index.html` est généré, jamais écrit à la main :

    python3 tools/canon_app.py ../ludivine/canon -o web/index.html --titre "Ludivine" --web yj000018/writer-studio

Vercel sert ce dossier tel quel (`vercel.json` : pas d'installation, pas de build). Hors de claude.ai,
l'application n'a ni Claude ni base : les vues se lisent, et chaque envoi prépare une issue GitHub
« [app] … » que Yannick valide ; la tâche du soir la relit (`canon_issues.py`, seul l'auteur
yj000018) et la verse au canon par PR (« Closes #n »). La copie de travail complète reste l'artefact claude.ai.
