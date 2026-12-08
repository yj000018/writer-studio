"""Critiques v1 : réglages hérités, fiches d'évaluation (contrôle C14) — spec/CRITIQUES-v1.md.

Usage :
  python3 tools/canon_critiques.py CHEMIN/VERS/canon --reglages ID   # profil effectif d'un nœud
  python3 tools/canon_critiques.py CHEMIN/VERS/canon --notes         # notes agrégées par livre et chapitre

Lecture seule, aucun réseau. Les notes sont celles écrites dans les nœuds `evaluation` (par les
Critiques ou par l'auteur) : cet outil ne note rien lui-même, il vérifie et agrège.

Réglages (`ws_type: settings`) : `ws_scope` vaut `oeuvre` ou le ws_id d'un livre, d'une unité ou
d'un bloc ; chaque effet s'écrit `fx_<clé>: 0..100` (clés de STYLE-v1). Le profil effectif d'un
nœud = œuvre, puis livre, puis unité, puis bloc ; le niveau le plus bas l'emporte, effet par effet.

Évaluation (`ws_type: evaluation`) : `ws_target` = ws_id évalué ; `ws_evaluator` = qui note ;
chaque critère s'écrit `sc_<clé>: 1..5` ; un commentaire par critère peut suivre dans le corps.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import CanonPathError, iter_nodes, parse_node  # noqa: E402

EFFECTS = {
    "naive": "Sagesse naïve", "image": "Poésie de l'image", "nu": "Dépouillement", "present": "Présence",
    "paradoxe": "Paradoxe lumineux", "humour": "Humour tendre", "tu": "Adresse au lecteur",
    "parabole": "Rencontre-parabole", "dialogue": "Dialogue inversé", "exergue": "Exergue-sentence",
    "fragment": "Fragment et silence", "ouvert": "Fin ouverte",
}
CRITERIA = {
    "fidelite": "Fidélité à la marche du dessus (DOC)",
    "dilemme": "Dilemme visible",
    "credo": "Credo à la bonne intensité",
    "visages": "Signature des visages",
    "ton": "Conformité au profil de style",
    "rythme": "Rythme et tension",
    "liaison": "Continuité, non-répétition",
    "emotion": "Émerveillement, émotion",
    "double": "Double lecture enfant / adulte (L0-07)",
    "refus": "Garde-fous : ni prêche ni consolation facile (L0-03)",
}


def _int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def load(canon_dir):
    nodes, errors = {}, []
    root = pathlib.Path(canon_dir)
    for path in iter_nodes(canon_dir):
        fm, _, err = parse_node(path)
        if err or not fm.get("ws_id"):
            errors.append(f"{path}: {err or 'ws_id absent'}")
            continue
        if fm["ws_id"] in nodes:
            errors.append(f"{path}: ws_id en double {fm['ws_id']}")
            continue
        nodes[fm["ws_id"]] = (path.relative_to(root), fm)
    if errors:
        raise ValueError("canon refusé :\n  " + "\n  ".join(errors))
    return nodes


def check(nodes):
    """C14 : réglages et évaluations bien formés. Retourne (erreurs, avertissements)."""
    errors, warnings, scopes = [], [], {}
    for ws_id, (rel, fm) in sorted(nodes.items()):
        t = fm.get("ws_type")
        if t == "settings":
            scope = str(fm.get("ws_scope", "")).strip()
            if scope != "oeuvre" and (scope not in nodes or nodes[scope][1].get("ws_type") not in ("volume", "unit", "storyboard_block", "text_block")):
                errors.append(f"C14 {rel}: ws_scope doit valoir « oeuvre » ou viser un livre, une unité ou un bloc : {scope or '(vide)'}")
            elif fm.get("ws_status") in ("validated", "frozen"):
                if scope in scopes:
                    errors.append(f"C14 {rel}: deux réglages validés pour la même portée {scope} ({scopes[scope]})")
                scopes.setdefault(scope, str(rel))
            for key, value in fm.items():
                if key.startswith("fx_"):
                    if key[3:] not in EFFECTS:
                        warnings.append(f"C14 {rel}: effet inconnu {key} (connus : {', '.join(EFFECTS)})")
                    v = _int(value)
                    if v is None or not 0 <= v <= 100:
                        errors.append(f"C14 {rel}: {key} doit être un entier de 0 à 100 : {value}")
        elif t == "evaluation":
            target = fm.get("ws_target")
            if not target or target not in nodes:
                errors.append(f"C14 {rel}: ws_target ne vise pas un nœud existant : {target}")
            if not fm.get("ws_evaluator"):
                warnings.append(f"C14 {rel}: évaluateur non nommé (ws_evaluator)")
            scored = 0
            for key, value in fm.items():
                if key.startswith("sc_"):
                    if key[3:] not in CRITERIA:
                        warnings.append(f"C14 {rel}: critère inconnu {key} (connus : {', '.join(CRITERIA)})")
                    v = _int(value)
                    if v is None or not 1 <= v <= 5:
                        errors.append(f"C14 {rel}: {key} doit être un entier de 1 à 5 : {value}")
                    else:
                        scored += 1
            if not scored:
                warnings.append(f"C14 {rel}: évaluation sans aucune note")
    return errors, warnings


def chain(nodes, ws_id):
    """Portées du plus haut au plus bas pour un nœud : oeuvre, livre, unité, bloc."""
    out, cur, seen = [], ws_id, set()
    while cur and cur in nodes and cur not in seen:
        seen.add(cur)
        out.append(cur)
        fm = nodes[cur][1]
        cur = fm.get("ws_unit") if fm.get("ws_type") != "unit" else fm.get("ws_volume")
        if fm.get("ws_type") == "volume":
            break
    return ["oeuvre"] + list(reversed(out))


def effective_settings(nodes, ws_id):
    """{effet: (valeur, portée d'origine)} ; seuls les réglages validés ou figés comptent."""
    by_scope = {}
    for i, (rel, fm) in nodes.items():
        if fm.get("ws_type") == "settings" and fm.get("ws_status") in ("validated", "frozen"):
            by_scope[str(fm.get("ws_scope", "")).strip()] = fm
    result = {}
    for scope in chain(nodes, ws_id):
        for key, value in by_scope.get(scope, {}).items():
            if key.startswith("fx_") and key[3:] in EFFECTS and _int(value) is not None:
                result[key[3:]] = (_int(value), scope)
    return result


def notes(nodes):
    """{cible: {critère: [notes]}} et agrégats par unité et par livre (blocs inclus)."""
    raw = {}
    for _, (rel, fm) in nodes.items():
        if fm.get("ws_type") != "evaluation" or fm.get("ws_target") not in nodes:
            continue
        for key, value in fm.items():
            v = _int(value)
            if key.startswith("sc_") and key[3:] in CRITERIA and v is not None and 1 <= v <= 5:
                raw.setdefault(fm["ws_target"], {}).setdefault(key[3:], []).append(v)

    def roll(ids):
        agg = {}
        for i in ids:
            for c, vs in raw.get(i, {}).items():
                agg.setdefault(c, []).extend(vs)
        return agg

    per_unit, per_book = {}, {}
    for i, (_, fm) in nodes.items():
        if fm.get("ws_type") == "unit":
            kids = [k for k, (_, f) in nodes.items() if f.get("ws_unit") == i]
            per_unit[i] = roll([i] + kids)
    for v, (_, fm) in nodes.items():
        if fm.get("ws_type") == "volume":
            units = [u for u, (_, f) in nodes.items() if f.get("ws_type") == "unit" and f.get("ws_volume") == v]
            per_book[v] = roll([v] + units + [k for k, (_, f) in nodes.items() if f.get("ws_unit") in units])
    return raw, per_unit, per_book


def mean(values):
    return round(sum(values) / len(values), 1) if values else None


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    try:
        nodes = load(argv[1])
    except (CanonPathError, ValueError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    if "--reglages" in argv:
        target = argv[argv.index("--reglages") + 1]
        if target not in nodes:
            print(f"ERREUR : nœud inconnu {target}")
            return 1
        eff = effective_settings(nodes, target)
        print(f"Profil effectif de {target} (portées : {' → '.join(chain(nodes, target))})")
        for k, label in EFFECTS.items():
            v, scope = eff.get(k, (None, None))
            print(f"  {label:<22} {'—' if v is None else v:>4}  {'' if v is None else '(' + scope + ')'}")
        return 0
    if "--notes" in argv:
        _, per_unit, per_book = notes(nodes)
        for v, agg in sorted(per_book.items()):
            print(f"# {v} : moyenne {mean([x for vs in agg.values() for x in vs]) or '—'}")
            for u, a in sorted(per_unit.items()):
                if nodes[u][1].get("ws_volume") == v:
                    crit = ", ".join(f"{c} {mean(vs)}" for c, vs in sorted(a.items())) or "aucune note"
                    print(f"  {u} : {crit}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
