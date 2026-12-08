"""Auto-test du vérificateur du canon sur le jeu d'essai tests/fixtures/canon-defauts.

Vérifie que chaque défaut attendu est détecté. Aucun réseau, aucun code de l'œuvre exécuté.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_check import check  # noqa: E402
from canon_lib import CanonPathError, _parse_value  # noqa: E402

root = pathlib.Path(__file__).resolve().parents[1]
errors, warnings, _ = check(root / "tests/fixtures/canon-defauts")
expected = [("C8", "L0-05-bad.md"), ("C7", "L0-05-nosource.md"), ("C5", "L0-05-bad.md"), ("C5", "L0-05-nosource.md")]
missing = [e for e in expected if not any(line.startswith(e[0]) and e[1] in line for line in errors)]
try:
    check(root / "tests/fixtures/__absent__")
    missing.append(("C0", "dossier absent accepté"))
except CanonPathError:
    pass
if _parse_value("validated   # commentaire") != "validated":
    missing.append(("C4", "commentaire YAML non retiré"))
print("\n".join(f"MANQUÉ {c} {f}" for c, f in missing) or f"PASS: {len(expected) + 2} cas attendus détectés")
sys.exit(1 if missing else 0)
