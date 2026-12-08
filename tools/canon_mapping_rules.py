"""Règles du mapping (L4) — contrôle C12 (spec/MAPPING-v1.md, validé DY-30 : avertissements).

Un nœud `binding` (L4) porte en frontmatter : `ws_unit` (chapitre), `ws_message` (numéro du
message du credo), `ws_metaphor` (motif), `ws_situation` (facultatif), `ws_visage` (facultatif),
`ws_intensity` (1 à 5), `ws_role` (introduit, approfondit, culmine, echo).
Un nœud `mapping_rules` (L4, un par œuvre, facultatif) fixe : `ws_messages` (nombre de messages),
`ws_min_per_message`, `ws_metaphor_max`, `ws_max_per_unit`, `ws_weights` (liste de poids, message 1
en premier). Sans `mapping_rules`, seules les règles de structure, la non-répétition, l'ascension,
la cohérence d'élément et l'équilibre minimal s'appliquent.
Erreurs : renvois inconnus ou de mauvais type, valeurs hors bornes. Tout le reste : avertissements.
"""

ROLES = {"introduit", "approfondit", "culmine", "echo"}
REF_TYPES = {"ws_metaphor": {"motif", "visual_anchor"}, "ws_situation": {"situation"}, "ws_visage": {"teacher"}}
UNIVERSAL = {"UNIVERSEL", "UNIVERSAL"}


def _int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def _list(value):
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def load(nodes):
    """Lit bindings et règles depuis {ws_id: (rel, fm)}. Retourne (bindings, rules, errors)."""
    errors, bindings = [], []
    rules = next((fm for _, (rel, fm) in sorted(nodes.items()) if fm.get("ws_type") == "mapping_rules"), {})
    total = _int(rules.get("ws_messages"))
    for ws_id, (rel, fm) in sorted(nodes.items()):
        if fm.get("ws_type") != "binding":
            continue
        b = {"id": ws_id, "rel": rel, "unit": fm.get("ws_unit"), "message": _int(fm.get("ws_message")),
             "metaphor": fm.get("ws_metaphor"), "situation": fm.get("ws_situation"), "visage": fm.get("ws_visage"),
             "intensity": _int(fm.get("ws_intensity")), "role": str(fm.get("ws_role", "")).strip().lower()}
        ok = True
        unit = nodes.get(b["unit"])
        if not unit or unit[1].get("ws_type") != "unit":
            errors.append(f"C12 {rel}: ws_unit ne vise pas une unité : {b['unit']}")
            ok = False
        elif unit[1].get("ws_volume") not in nodes or nodes[unit[1].get("ws_volume")][1].get("ws_type") != "volume":
            errors.append(f"C12 {rel}: l'unité {b['unit']} n'a pas de livre valide (ws_volume)")
            ok = False
        if b["message"] is None or b["message"] < 1 or (total and b["message"] > total):
            errors.append(f"C12 {rel}: ws_message invalide : {fm.get('ws_message')}")
            ok = False
        if b["intensity"] is None or not 1 <= b["intensity"] <= 5:
            errors.append(f"C12 {rel}: ws_intensity doit être un entier de 1 à 5 : {fm.get('ws_intensity')}")
            ok = False
        if b["role"] not in ROLES:
            errors.append(f"C12 {rel}: ws_role inconnu : {fm.get('ws_role')} (attendu : {', '.join(sorted(ROLES))})")
            ok = False
        if not b["metaphor"]:
            errors.append(f"C12 {rel}: ws_metaphor manquant")
            ok = False
        for field, types in REF_TYPES.items():
            ref = fm.get(field)
            if ref and (ref not in nodes or nodes[ref][1].get("ws_type") not in types):
                errors.append(f"C12 {rel}: {field} ne vise pas un nœud du type attendu ({'/'.join(sorted(types))}) : {ref}")
                ok = False
        if ok:
            vol = unit[1].get("ws_volume")
            b["volume"], b["order"] = vol, _int(unit[1].get("ws_order"))
            b["book_element"] = nodes[vol][1].get("element") if vol in nodes else None
            b["metaphor_element"] = nodes[b["metaphor"]][1].get("element")
            bindings.append(b)
    return bindings, rules, errors


def mapped_volumes(nodes):
    """Livres qui ont au moins une unité, avec ou sans cellule de mapping, dans l'ordre."""
    vols = {fm.get("ws_volume") for _, (r, fm) in nodes.items() if fm.get("ws_type") == "unit"}
    vols = [v for v in vols if v in nodes and nodes[v][1].get("ws_type") == "volume"]
    return sorted(vols, key=lambda v: (_int(nodes[v][1].get("ws_order")) or 999, v))


def warnings_for(nodes, bindings, rules):
    """Règles d'orchestration (avertissements, l'auteur tranche)."""
    w = []
    if not bindings and not rules:
        return w
    volumes = mapped_volumes(nodes)
    total = _int(rules.get("ws_messages")) or 0
    min_per = _int(rules.get("ws_min_per_message")) or 1
    meta_max = _int(rules.get("ws_metaphor_max")) or 0
    max_unit = _int(rules.get("ws_max_per_unit")) or 0
    weights = [_int(x) or 0 for x in _list(rules.get("ws_weights"))]
    count = {}
    for b in bindings:
        count[b["message"]] = count.get(b["message"], 0) + 1

    # Couverture
    for m in range(1, total + 1):
        if count.get(m, 0) < min_per:
            w.append(f"C12 couverture : message {m} porté {count.get(m, 0)} fois (minimum {min_per})")
    for vol in volumes:
        if not any(b["volume"] == vol and b["role"] == "culmine" for b in bindings):
            w.append(f"C12 couverture : le livre {vol} ne fait culminer aucun message")
    # Priorités
    for i, wi in enumerate(weights, 1):
        for j, wj in enumerate(weights, 1):
            if wi > wj and count.get(i, 0) < count.get(j, 0):
                w.append(f"C12 priorités : message {i} (poids {wi}) moins présent ({count.get(i, 0)}) que le message {j} (poids {wj}, {count.get(j, 0)})")
    # Non-répétition
    pairs, uses = {}, {}
    for b in bindings:
        pairs.setdefault((b["message"], b["metaphor"]), []).append(b["id"])
        uses[b["metaphor"]] = uses.get(b["metaphor"], 0) + 1
    for (m, meta), ids in sorted(pairs.items()):
        if len(ids) > 1:
            w.append(f"C12 répétition : la métaphore {meta} porte plusieurs fois le message {m} ({', '.join(ids)})")
    if meta_max:
        for meta, n in sorted(uses.items()):
            if n > meta_max:
                w.append(f"C12 répétition : la métaphore {meta} est utilisée {n} fois (maximum {meta_max})")
    # Ascension
    for vol in sorted({b["volume"] for b in bindings}):
        size = max([_int(fm.get("ws_order")) or 0 for _, (r, fm) in nodes.items()
                    if fm.get("ws_type") == "unit" and fm.get("ws_volume") == vol] or [0])
        for m in sorted({b["message"] for b in bindings if b["volume"] == vol}):
            thread = sorted((b for b in bindings if b["volume"] == vol and b["message"] == m and b["order"] is not None),
                            key=lambda b: (b["order"], b["id"]))
            last = None
            for b in thread:
                if b["role"] == "echo":
                    continue
                if last is not None and b["intensity"] < last["intensity"]:
                    w.append(f"C12 ascension : message {m} redescend de {last['intensity']} à {b['intensity']} dans {vol} ({last['id']} → {b['id']})")
                last = b
            for b in thread:
                if b["role"] == "culmine" and size >= 3 and b["order"] < (2 * size) / 3:
                    w.append(f"C12 ascension : {b['id']} fait culminer le message {m} tôt (chapitre {b['order']} sur {size})")
    # Cohérence d'élément
    for b in bindings:
        me, be = b["metaphor_element"], b["book_element"]
        if me and be and me not in UNIVERSAL and me != be:
            w.append(f"C12 cohérence : {b['id']} utilise la métaphore {b['metaphor']} ({me}) dans un livre {be}")
    # Équilibre
    per_unit = {}
    for b in bindings:
        per_unit.setdefault(b["unit"], set()).add(b["message"])
    if max_unit:
        for u, ms in sorted(per_unit.items()):
            if len(ms) > max_unit:
                w.append(f"C12 équilibre : le chapitre {u} porte {len(ms)} messages (maximum {max_unit})")
    for vol in volumes:
        for ws_id, (rel, fm) in sorted(nodes.items()):
            if fm.get("ws_type") == "unit" and fm.get("ws_volume") == vol and ws_id not in per_unit:
                w.append(f"C12 équilibre : le chapitre {ws_id} ne porte aucun message")
    return w
