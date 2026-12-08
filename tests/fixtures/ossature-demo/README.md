# Jeu d'essai — ossature de démonstration (fictive)

Canon **fictif** pour l'auto-test du contrôle C11 (spec/PLATEFORME-v1.md, étape 3).

| Fichier | Défaut attendu |
|---|---|
| `L2/livre.md` | livre `trois-actes`, credo à 3 messages ; ossature complète, message 3 porté par aucune unité → avertissement |
| `L3/u2.md` | étape « Acte III » au rang 2 → avertissement ; Visage vise un lieu → avertissement |
| `L3/u4.md` | rang 3 déjà pris par `DEMO-U-3` → erreur |
| `L3/u5.md` | livre `DEMO-V-ABSENT` inexistant → erreur |
| `L3/u1.md`, `L3/u3.md` | conformes |
