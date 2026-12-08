"""Lecture des nœuds du canon d'une œuvre (Markdown + frontmatter).

Bibliothèque partagée par canon_check.py et canon_pack.py.
Aucune dépendance externe ; ne contacte aucun réseau ; n'exécute aucun code de l'œuvre.
Le parseur ne couvre que le sous-ensemble YAML utilisé par le canon :
`clé: valeur`, `clé: [a, b]`, chaînes entre guillemets.
"""
import pathlib
import re

LEVEL_ORDER = ["L0", "L1", "L2", "L3", "L4", "L5", "L6", "L7"]


def _parse_value(raw):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        return [v.strip().strip('"').strip("'") for v in inner.split(",") if v.strip()] if inner else []
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    return raw


def parse_node(path):
    """Retourne (frontmatter: dict, corps: str, erreur: str | None)."""
    text = pathlib.Path(path).read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text, "frontmatter absent (le fichier doit commencer par ---)"
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text, "frontmatter non fermé"
    fm = {}
    for n, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            return fm, text[end + 4:], f"ligne {n} du frontmatter illisible : {line!r}"
        key, value = line.split(":", 1)
        fm[key.strip()] = _parse_value(value)
    return fm, text[end + 4:].lstrip("\n"), None


def iter_nodes(canon_dir):
    """Itère sur les nœuds du canon (README.md exclu)."""
    root = pathlib.Path(canon_dir)
    for path in sorted(root.rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        yield path


def level_rank(level):
    return LEVEL_ORDER.index(level) if level in LEVEL_ORDER else len(LEVEL_ORDER)


WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
MDLINK = re.compile(r"\]\(([^)]+)\)")
