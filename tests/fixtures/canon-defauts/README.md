# Jeu d'essai : canon défectueux

Copies volontairement abîmées de nœuds du canon Ludivine (2026-12-08), pour vérifier que `tools/canon_check.py` attrape les défauts rencontrés pendant le test T01. **Ce n'est pas du canon.**

| Fichier | Défaut reproduit | Contrôle attendu |
|---|---|---|
| `L0/L0-05-bad.md` | Section « Proposition » sans « non validée » (T01, A6) | C8 |
| `L0/L0-05-nosource.md` | Nœud validé sans source citant l'auteur (T01, A3) | C7 |
| les deux | Parent `LUD-L0-02` absent du jeu | C5 |

Lancer : `python3 tools/canon_selftest.py`.
