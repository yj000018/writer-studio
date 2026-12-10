"""Lecture des nœuds du canon d'une œuvre (Markdown + frontmatter).

Bibliothèque partagée par canon_check.py et canon_pack.py.
Aucune dépendance externe ; ne contacte aucun réseau ; n'exécute aucun code de l'œuvre.
Le parseur ne couvre que le sous-ensemble YAML utilisé par le canon :
`clé: valeur`, `clé: [a, b]`, chaînes entre guillemets.
"""
import pathlib
import re

LEVEL_ORDER = ["L0", "L1", "L2", "L3", "L4", "L5", "L6", "L7"]


def _strip_comment(raw):
    """Retire un commentaire YAML ` # …` situé hors d'une chaîne entre guillemets."""
    quote = None
    for i, ch in enumerate(raw):
        if ch in "\"'":
            quote = None if quote == ch else (quote or ch)
        elif ch == "#" and quote is None and (i == 0 or raw[i - 1] in " \t"):
            return raw[:i]
    return raw


def _parse_value(raw):
    raw = _strip_comment(raw).strip()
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


class CanonPathError(ValueError):
    """Le chemin du canon n'existe pas ou n'est pas un dossier."""


def require_canon_dir(canon_dir):
    root = pathlib.Path(canon_dir)
    if not root.is_dir():
        raise CanonPathError(f"dossier du canon introuvable : {root}")
    return root


def split_proposals(body):
    """Sépare le corps d'un nœud en (partie canon, sections « Proposition »)."""
    kept, proposals = [], []
    for block in body.split("\n\n"):
        (proposals if block.lstrip().startswith("**Proposition") else kept).append(block)
    return "\n\n".join(kept).strip(), [p.strip() for p in proposals]


def iter_nodes(canon_dir):
    """Itère sur les nœuds du canon (README.md exclu). Lève CanonPathError si le dossier manque."""
    root = require_canon_dir(canon_dir)
    for path in sorted(root.rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        yield path


def level_rank(level):
    return LEVEL_ORDER.index(level) if level in LEVEL_ORDER else len(LEVEL_ORDER)


WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
MDLINK = re.compile(r"\]\(([^)]+)\)")


class FrontmatterEditError(ValueError):
    """Le champ à modifier est introuvable dans le frontmatter."""


def _fm_bounds(text):
    if not text.startswith("---\n"):
        raise FrontmatterEditError("frontmatter absent")
    end = text.find("\n---", 4)
    if end == -1:
        raise FrontmatterEditError("frontmatter non fermé")
    return end


def set_field(text, key, value, add_after=None):
    """Remplace `key: …` dans le frontmatter (mêmes espacements que parse_node).

    Si la clé manque : l'ajoute après la ligne `add_after` si elle est donnée, sinon lève
    FrontmatterEditError. Ne touche jamais au corps du nœud.
    """
    end = _fm_bounds(text)
    head, rest = text[:end], text[end:]
    pattern = re.compile(rf"^[ \t]*{re.escape(key)}[ \t]*:.*$", re.MULTILINE)
    head, n = pattern.subn(f"{key}: {value}", head, count=1)
    if not n:
        if add_after is None:
            raise FrontmatterEditError(f"champ {key} introuvable")
        anchor = re.compile(rf"^[ \t]*{re.escape(add_after)}[ \t]*:.*$", re.MULTILINE)
        m = anchor.search(head)
        if not m:
            raise FrontmatterEditError(f"champ {add_after} introuvable")
        head = head[:m.end()] + f"\n{key}: {value}" + head[m.end():]
    return head + rest


def drop_field(text, key):
    """Supprime la ligne `key: …` du frontmatter si elle existe."""
    end = _fm_bounds(text)
    head, rest = text[:end], text[end:]
    head = re.sub(rf"^[ \t]*{re.escape(key)}[ \t]*:.*\n?", "", head, count=1, flags=re.MULTILINE)
    return head.rstrip("\n") + rest


# Plateforme v1 (spec/PLATEFORME-v1.md, validée le 2026-12-08) : sections attendues par type de nœud.
BIBLE_SECTIONS = {
    "character": ["Rôle", "Ce qu'il veut", "Ce qu'il craint", "Regard", "Voix", "Ce qu'il ne fait jamais", "Évolution", "Apparitions"],
    "place": ["Sensations", "Saison et élément", "Ce qui y est possible", "Charge émotionnelle", "Apparitions"],
    "teacher": ["Élément", "Formes", "Question", "Dilemme", "Apparitions"],
    "motif": ["Ce qu'il est", "Occurrences", "Évolution"],
    # Ossature (étape 3)
    "volume": ["Élément", "Dilemme", "Résolution", "Joyau"],
    "unit": ["Étape", "Leçon", "Porte", "Clé", "Visage", "Lieu", "Motifs", "Credo", "Moment"],
    # Mapping (L4)
    "binding": ["Comment"],
    "situation": ["Ce qui se passe"],
    # Marche 3 : synopsis-trame (ARCHITECTURE-v1 §2, journal des manques M-04)
    "storyboard_block": ["Flux", "Message", "Situation", "Contexte", "Métaphore", "Trame"],
}
# Marche 4 : storyboard détaillé — en plus des sections de la trame (journal des manques M-05)
MARCHE_SECTIONS = {
    ("storyboard_block", "4"): ["Image", "Visage"],
    ("media_brief", "7"): ["Illustrations", "Ancres visuelles", "Ne pas montrer", "Voix", "Sons et silences"],  # M-10, DY-65
}
OPEN_SECTION = re.compile(r"^\s*(?:non\s+décidée?s?|à\s+décider|à\s+poser)\b", re.IGNORECASE)
UNIT_LINKS = {"Visage": {"teacher"}, "Lieu": {"place"}, "Motifs": {"motif", "visual_anchor"}}
REF_SECTIONS = ("Apparitions", "Occurrences")
SECTION_HEAD = re.compile(r"^\*\*([^*:]+?)\s*(?:\([^)]*\))?\s*:\s*\*\*")
BACKTICK_REF = re.compile(r"`([^`\s]+)`")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)


def _norm(label):
    return label.replace("’", "'").strip().casefold()


def body_sections(body):
    """Retourne {libellé normalisé: texte} pour les sections « **Libellé :** … » du corps.

    Une section court du libellé jusqu'au libellé suivant ou au prochain titre Markdown,
    paragraphes et listes compris. Les commentaires HTML (aides des gabarits) sont retirés :
    une section qui ne contient que l'aide du gabarit compte comme vide, et ses exemples ne
    sont pas des renvois.
    """
    out, label, buf = {}, None, []
    for line in HTML_COMMENT.sub("", body).splitlines():
        m = SECTION_HEAD.match(line.lstrip())
        if m or line.lstrip().startswith("#"):
            if label is not None:
                out[label] = "\n".join(buf).strip()
            label, buf = (_norm(m.group(1)), [line.lstrip()[m.end():]]) if m else (None, [])
        elif label is not None:
            buf.append(line)
    if label is not None:
        out[label] = "\n".join(buf).strip()
    return out


def expected_sections(ws_type, marche=None):
    return BIBLE_SECTIONS.get(ws_type, []) + MARCHE_SECTIONS.get((ws_type, str(marche or "").strip()), [])


def missing_sections(ws_type, body, marche=None):
    """Sections du gabarit absentes ou vides pour ce type (liste vide si le type n'a pas de gabarit)."""
    expected = expected_sections(ws_type, marche)
    found = body_sections(body)
    return [label for label in expected if not found.get(_norm(label))]


def open_sections(ws_type, body, marche=None):
    """Sections du gabarit écrites mais encore ouvertes (« non décidé », « à décider », « à poser ») — M-02."""
    found = body_sections(body)
    return [label for label in expected_sections(ws_type, marche) if OPEN_SECTION.match(found.get(_norm(label), ""))]


def section_refs(body):
    """ws_id cités entre accents graves dans les sections Apparitions / Occurrences."""
    found = body_sections(body)
    refs = []
    for label in REF_SECTIONS:
        refs += BACKTICK_REF.findall(found.get(_norm(label), ""))
    return refs


def unit_links(body):
    """{section: [ws_id…]} des renvois entre accents graves dans Visage / Lieu / Motifs d'une unité."""
    found = body_sections(body)
    return {label: BACKTICK_REF.findall(found.get(_norm(label), "")) for label in UNIT_LINKS}


def credo_numbers(body):
    """Numéros de messages du credo cités dans la section Credo d'une unité (ex. « 1, 4 »)."""
    return {int(n) for n in re.findall(r"\b(\d{1,2})\b", body_sections(body).get(_norm("Credo"), ""))}
