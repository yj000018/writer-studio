"""Bibliothèque d'arcs — architectures de livre qu'une œuvre peut déclarer (`ws_arc` sur le livre).

Plateforme v1, étape 3 (spec/PLATEFORME-v1.md ; ajout validé du benchmark, DY-27).
Un arc n'est jamais imposé : seuls les livres qui le déclarent sont contrôlés (ADR-0001).
Chaque arc est une liste d'étapes ; l'étape attendue d'une unité dépend de son rang (`ws_order`).
"""
import re
import unicodedata

ARCS = {
    "initiatique-12": {
        "source": "spec/packs/fiction-initiatique.md §2.1 (par défaut)",
        "steps": ["Émerveillement"] * 3 + ["Approfondissement"] * 3 + ["Crise"] * 2
                 + ["Intériorisation"] * 2 + ["L'enseignant parle", "Résolution"],
    },
    "essai-vision-7": {
        "source": "spec/packs/essai-vision.md §3 (par défaut)",
        "steps": ["Constat", "Diagnostic", "Principes", "Vision", "Chemins de transition", "Objections", "Appel"],
    },
    "trois-actes": {
        "source": "structure classique en trois actes",
        "steps": ["Acte I", "Acte II", "Acte III"],
    },
    "voyage-du-heros-12": {
        "source": "voyage du héros en 12 étapes (Vogler, d'après Campbell)",
        "steps": ["Monde ordinaire", "Appel de l'aventure", "Refus de l'appel", "Rencontre du mentor",
                  "Passage du seuil", "Épreuves", "Approche de la caverne", "Épreuve suprême",
                  "Récompense", "Chemin du retour", "Résurrection", "Retour avec l'élixir"],
    },
    "cercle-8": {
        "source": "cercle de l'histoire en 8 temps (Harmon)",
        "steps": ["Confort", "Désir", "Inconnu", "Adaptation", "Trouvaille", "Prix", "Retour", "Changement"],
    },
}


def norm(text):
    text = unicodedata.normalize("NFKD", str(text).replace("’", "'"))
    return "".join(c for c in text if not unicodedata.combining(c)).casefold()


def expected_step(arc, order):
    """Étape attendue pour le rang `order` (1-indexé) d'un arc connu, ou None si hors arc."""
    steps = ARCS[arc]["steps"]
    return steps[order - 1] if 1 <= order <= len(steps) else None


def step_matches(arc, order, text):
    """Vrai si le texte de la section Étape nomme l'étape attendue (mot entier, sans accents ni casse)."""
    step = expected_step(arc, order)
    if step is None:
        return False
    return re.search(r"(?<![\w'])" + re.escape(norm(step)) + r"(?![\w'])", norm(text)) is not None
