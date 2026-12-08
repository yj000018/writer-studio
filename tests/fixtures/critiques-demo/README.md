# Jeu d'essai — critiques (fictif)

Canon **fictif** pour l'auto-test de C14, des réglages hérités, des notes et du rapport de liaison (spec/CRITIQUES-v1.md). Les phrases des textes sont des phrases d'essai, pas une œuvre.

| Cas | Attendu |
|---|---|
| `R-OEUVRE` (nu 60, humour 30) → `R-LIVRE` (nu 80) → `R-U1` (humour 50) | profil effectif de `T-A1` : nu 80 (livre), humour 50 (chapitre) |
| `R-BAD` : fx_nu 150, fx_foo | erreur (hors 0..100), avertissement (effet inconnu) |
| `E-1` sur `U-A1` (ton 4, rythme 3), `E-2` sur `T-A1` (ton 2) | chapitre U-A1 : ton 3,0 ; rythme 3,0 |
| `E-3` : cible inconnue, ton 7, sans évaluateur | erreurs et avertissement |
| `T-A1` : « neige » deux fois de près | écho |
| « neige » dans les trois textes | tic du livre |
| « flocon tombe doucement » dans `T-A1` et `T-A2` | reprise |
| `R-T1` : réglage porté par le bloc de texte `T-A1` (ouvert 40) | portée acceptée ; profil effectif de `T-A1` : ouvert 40 (bloc) |
| `T-A2` : note éditoriale en citation (« maison » ×3) | ignorée par le rapport de liaison |
| `U-A1` : ws_tension 2 ; `U-A2` : ws_tension 9 | courbe : tension 2 au rang 1 ; C11 : tension hors 1..5 (avertissement), trou au rang 2 |
| `C-1`, `C-2` : entrées de carnet (Critiques, Maïeute) ; `C-3` : rôle inconnu, cible inconnue | carnet groupé par cible ; C15 : deux erreurs |
| `S-A1` : storyboard du bloc de `T-A1` ; son Contexte (lanterne rouge, portail) n'est pas dans le texte | fidélité : oubli possible signalé sur Contexte ; `T-A2`, `T-A3` sans source : C16 |
