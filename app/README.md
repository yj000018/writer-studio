# app/ — l'application Writer Studio v2 (STUDIO-APP-v2, DY-70)

Vite + React + TypeScript. Vues : **Piloter** (l'œuvre et ses échelles), **Atelier** (un bloc, ses marches 3 à 7,
ses variantes, l'inspecteur), **Maïeute** (une question par écran, pensée pour le téléphone), **Lire** (le chapitre
assemblé). ⌘K ouvre la palette ; « Il me manque… » est partout.

## Données

`public/canon.json` est généré, jamais écrit à la main (contrat `schema: 1`, voir `src/data/types.ts`) :

    python3 tools/canon_appdata.py ../ludivine/canon -o app/public/canon.json --titre "Ludivine"

L'ancienne page (v1 : classeur, carte, courbes…) reste servie sous `/v1/` :

    python3 tools/canon_app.py ../ludivine/canon -o app/public/v1/index.html --titre "Ludivine" --web yj000018/writer-studio

## Construire

    cd app && npm ci && npm run build   # écrit ../web/ (statique, non suivi par Git)
    npm test                            # tests vitest des fonctions de données

Vercel fait la même chose à chaque fusion (`vercel.json`, mandat DY-53 limité à cette page statique).

## Où partent les envois

Une seule interface (`src/backend/index.ts`) : dans claude.ai, la base de l'artefact et l'assistant (Maïeute,
demandes à l'IA) ; ailleurs, chaque envoi prépare une issue GitHub « [app] … » que Yannick valide lui-même,
relue par la tâche du soir (`canon_issues.py`, seul l'auteur yj000018) et versée au canon par PR
(`canon_inbox.py`). Rien n'entre au canon sans fusion approuvée par Yannick.
