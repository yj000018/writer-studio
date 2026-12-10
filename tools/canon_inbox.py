"""Boîte d'arrivée : verse dans le canon ce qui a été envoyé depuis l'application (STUDIO-APP-v1, A2).

Usage :
  python3 tools/canon_inbox.py CHEMIN/VERS/canon ENVOIS.json [--manques spec/JOURNAL-MANQUES.md] [--apply]

ENVOIS.json : {"manques": […], "propositions": […], "reponses": […]} (chaque élément : {"id", "data"}), tels que la base de
la page les rend (l'assistant les lit avec ses outils et les enregistre dans ce fichier).
- Proposition `settings` → nœud `settings` proposé (`inbox/R-….md`), portée et effets fx_.
- Proposition `text` → nœud de même type que le bloc visé, **variante proposée** (`inbox/V-….md`),
  même unité, même marche, mêmes parents ; le bloc visé et la variante partagent `ws_variant_group`
  (ajouté au bloc visé s'il n'en a pas). C13 garde au plus une variante validée.
- Réponse de la Maïeute de l'application (collection `reponses`) : si elle vise une section d'un
  nœud, la section est remplie avec le choix de Yannick, la source est citée et datée (T01) et la
  version monte ; sinon, la réponse arrive au carnet pour l'assistant.
- Demande « Il me manque… » → une ligne du journal des manques (`--manques`).
- Proposition `validation` (app v2, bouton « Valider cette version », DY-70) → le nœud visé passe à
  `validated`, avec la source citée et datée, **seulement si** : il est `proposed`, sa version est celle que
  Yannick avait sous les yeux, il n'a plus de section « à poser », et aucune autre variante de son groupe
  n'est validée (sinon : ignoré, avec la raison, et c'est à Yannick de dire laquelle garder).
En dehors de ce clic explicite de Yannick, rien n'est validé ici : tout arrive en `proposed`, avec la date
d'envoi comme source. La PR qui verse les envois reste soumise à son accord de fusion.
Par défaut : simulation (liste de ce qui serait écrit). Avec --apply : écrit, et affiche les id
traités pour que l'assistant les marque « versé » dans la base de la page.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_lib import OPEN_SECTION, CanonPathError, iter_nodes, missing_sections, open_sections, parse_node, require_canon_dir, set_field  # noqa: E402

QUOTE = re.compile(r"«[^»]{2,}»")  # mêmes règles que canon_check C7
TIME = re.compile(r"\b\d{1,2}:\d{2}\b")
from canon_critiques import EFFECTS  # noqa: E402

TEXT_TYPES = {"text_block", "storyboard_block", "media_brief"}
BRIEF_LABELS = "Illustrations|Ancres visuelles|Ne pas montrer|Voix|Sons et silences"


def _slug(s):
    return re.sub(r"[^0-9A-Za-z]+", "-", str(s)).strip("-")[:40]


def _when(at):
    m = re.match(r"(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})", str(at or ""))
    return (m.group(1), m.group(2)) if m else ("AAAA-MM-JJ", "HH:MM")


def answer_section(text, section, choice, src):
    """Remplit la section « **section :** » si elle est ouverte (ou l'ajoute si elle manque) ; si elle est
    déjà décidée, ajoute la réponse comme « Précision : » sans rien effacer (M-07). Ajoute la source
    citée et datée, et monte ws_version d'un cran. Le statut du nœud ne change pas."""
    head_end = text.find("\n---", 4) + 4
    head, body = text[:head_end], text[head_end:]
    pat = re.compile(rf"(?ms)^\*\*{re.escape(section)}(?:\s*\([^)]*\))?\s*:\*\*.*?(?=^\*\*[^*\n]+:\*\*|^#|\Z)")
    line = f"**{section} :** {choice}\n\n"
    m0 = pat.search(body)
    if not m0:
        body = body.rstrip("\n") + "\n\n" + line
    else:
        current = m0.group(0).split(":**", 1)[1].strip()
        if not current or OPEN_SECTION.match(current):  # section ouverte : la réponse la décide
            body = body[:m0.start()] + line + body[m0.end():]
        else:  # section déjà décidée : la réponse la précise, sans rien effacer (M-07)
            body = body[:m0.start()] + m0.group(0).rstrip("\n") + f"\n\nPrécision : {choice}\n\n" + body[m0.end():]
    body = body.rstrip("\n") + "\n\n" + src + "\n"
    m = re.search(r"(?m)^ws_version:\s*(\d+)", head)
    if m:
        head = head[:m.start(1)] + str(int(m.group(1)) + 1) + head[m.end(1):]
    return head + body


def plan(canon_dir, envois, manques_path=None):
    root = require_canon_dir(canon_dir)
    nodes = {}
    for path in iter_nodes(canon_dir):
        fm, body, err = parse_node(path)
        if err or not fm.get("ws_id"):
            raise ValueError(f"{path}: {err or 'ws_id absent'}")
        nodes[fm["ws_id"]] = (path, fm)
    writes, edits, rows, done, skipped, answers, valids = [], [], [], [], [], [], []
    batch_valid, batch_groups = set(), {}
    # Un nœud qui reçoit aussi une réponse dans ce lot change de contenu et de version : le clic « Valider » portait sur l'ancien.
    answered = {str((x.get("data") or {}).get("target")) for x in envois.get("reponses", [])
                if (x.get("data") or {}).get("status") in (None, "nouveau") and str((x.get("data") or {}).get("section") or "").strip()}  # validations déjà retenues dans ce lot (C13 : une seule variante par groupe)
    for item in envois.get("propositions", []):
        doc_id, d = item.get("id"), item.get("data") or {}
        if d.get("status") not in (None, "nouveau"):
            continue
        day, hm = _when(d.get("at"))
        src = f"**Source (mots de Yannick) :** proposition envoyée depuis l'application du studio le {day} à {hm} (base de la page, document `propositions/{doc_id}`)."
        if d.get("kind") == "settings":
            scope = str(d.get("scope", "")).strip()
            if scope != "oeuvre" and scope not in nodes:
                skipped.append((doc_id, f"portée inconnue : {scope}"))
                continue
            fx = {k: v for k, v in (d.get("fx") or {}).items() if k in EFFECTS and isinstance(v, (int, float)) and 0 <= v <= 100}
            if not fx:
                skipped.append((doc_id, "aucun effet valide"))
                continue
            wid = f"R-APP-{_slug(doc_id)}"
            fm = ["---", f'title: "Réglage proposé — {scope}"', "tags: [type/meta, status/draft]", "type: meta", "element: UNIVERSEL",
                  "status: draft", f"updated: {day}", f"ws_id: {wid}", "ws_type: settings", "ws_level: L0", "ws_origin: Y",
                  "ws_status: proposed", f"ws_scope: {scope}"] + [f"fx_{k}: {int(v)}" for k, v in sorted(fx.items())] + ["ws_version: 1", "---", ""]
            writes.append((root / "inbox" / f"{wid}.md", "\n".join(fm) + f"\n# Réglage proposé — {scope}\n\n{src}\n"))
            done.append(doc_id)
        elif d.get("kind") == "text":
            target = d.get("target")
            if target not in nodes or nodes[target][1].get("ws_type") not in TEXT_TYPES:
                skipped.append((doc_id, f"bloc visé inconnu : {target}"))
                continue
            tpath, tfm = nodes[target]
            group = tfm.get("ws_variant_group") or f"G-{target}"
            if not tfm.get("ws_variant_group"):
                edits.append((tpath, "ws_variant_group", group))
            wid = f"V-APP-{_slug(doc_id)}"
            parents = tfm.get("ws_derives_from") or []
            parents = [parents] if isinstance(parents, str) else list(parents)
            fm = ["---", f'title: "Variante proposée — {str(tfm.get("title", target)).replace(chr(34), "")}"', "tags: [type/meta, status/draft]",
                  "type: meta", f"element: {tfm.get('element', 'UNIVERSEL')}", "status: draft", f"updated: {day}", f"ws_id: {wid}",
                  f"ws_type: {tfm.get('ws_type')}", f"ws_level: {tfm.get('ws_level', 'L6')}"]
            fm += [f"ws_marche: {tfm['ws_marche']}"] if tfm.get("ws_marche") else []
            fm += ["ws_origin: Y", "ws_status: proposed", f"ws_unit: {tfm.get('ws_unit')}"] if tfm.get("ws_unit") else ["ws_origin: Y", "ws_status: proposed"]
            fm += [f"ws_order: {tfm['ws_order']}"] if tfm.get("ws_order") else []
            fm += [f"ws_variant_group: {group}", f"ws_derives_from: [{', '.join(parents)}]", "ws_version: 1", "---", ""]
            text = str(d.get("text", "")).replace("\r", "")
            words = " ".join(text.replace("«", "\"").replace("»", "\"").split())
            vsrc_y = src[:-1] + f" : « {words[:160]}{'…' if len(words) > 160 else ''} »."  # C7 : les mots de l'auteur, entre « »
            if tfm.get("ws_type") == "storyboard_block":
                # l'éditeur envoie « Libellé : texte » ; on rétablit les sections « **Libellé :** »
                text = re.sub(r"(?m)^(Flux|Message|Situation|Contexte|Métaphore|Trame|Image|Visage) : ", r"**\1 :** ", text)
            elif tfm.get("ws_type") == "media_brief":
                text = re.sub(rf"(?m)^({BRIEF_LABELS}) : ", r"**\1 :** ", text)
            writes.append((root / "inbox" / f"{wid}.md", "\n".join(fm) + f"\n# Variante proposée — {tfm.get('title', target)}\n\n> Envoyée depuis l'application (éditeur), variante de `{target}`. Non validée.\n\n{text}\n\n{vsrc_y}\n"))
            done.append(doc_id)
        elif d.get("kind") == "validation":
            target, version = d.get("target"), str(d.get("version", "")).strip()
            why = validation_refusal(nodes, target, version)
            group = nodes[target][1].get("ws_variant_group") if target in nodes else None
            if not why and target in answered:
                why = f"{target} reçoit aussi une réponse dans cet envoi : sa version change, le clic « Valider » est à refaire"
            if not why and target in batch_valid:
                why = f"{target} : validation déjà versée dans cet envoi"
            if not why and group and group in batch_groups:
                why = f"une autre variante du groupe {group} est validée dans ce même envoi ({batch_groups[group]}) : dis laquelle garder"
            if why:
                skipped.append((doc_id, why))
                continue
            vsrc = (f"**Validation :** bouton « Valider cette version » de l'application du studio, le {day} à {hm}, "
                    f"sur la version {version} (base de la page, document `propositions/{doc_id}`).")
            valids.append((nodes[target][0], vsrc))
            batch_valid.add(target)
            if group:
                batch_groups[group] = target
            done.append(doc_id)
        else:
            skipped.append((doc_id, f"genre inconnu : {d.get('kind')}"))
    seen_answers = set()
    for item in sorted(envois.get("reponses", []), key=lambda x: str((x.get("data") or {}).get("at") or "")):
        doc_id, d = item.get("id"), item.get("data") or {}
        if d.get("status") not in (None, "nouveau"):
            continue
        day, hm = _when(d.get("at"))
        target, section = d.get("target"), str(d.get("section") or "").strip()
        choice = " ".join(str(d.get("choice", "")).split())
        question = " ".join(str(d.get("question", "")).split())
        if target not in nodes or not choice:
            skipped.append((doc_id, f"réponse sans cible connue ou sans choix : {target}"))
            continue
        key = (target, section, choice) if section else (target, "", question, choice)  # sans section : la question compte
        if key in seen_answers:  # même réponse à la même section, envoyée deux fois (M-08) : versée une fois
            done.append(doc_id)
            continue
        seen_answers.add(key)
        tpath, tfm = nodes[target]
        src = (f"**Source ({section or 'réponse'}, application) :** « {choice} » ({day} {hm}), en réponse à « {question} » "
               f"(Maïeute de l'application, base de la page `reponses/{doc_id}`).")
        if section:
            answers.append((tpath, section, choice, src))
        else:
            wid = f"C-APP-{_slug(doc_id)}"
            writes.append((root / "inbox" / f"{wid}.md", "\n".join(["---", f'title: "Réponse — {question[:60].replace(chr(34), "")}"', "tags: [type/meta, status/draft]", "type: meta",
                          "element: UNIVERSEL", "status: draft", f"updated: {day}", f"ws_id: {wid}", "ws_type: carnet", "ws_level: L6", "ws_origin: Y",
                          "ws_status: proposed", "ws_role: maieute", "ws_kind: note", f"ws_target: {target}", "ws_version: 1", "---", ""]) + f"\n{src}\n"))
        done.append(doc_id)
    for item in envois.get("manques", []):
        doc_id, d = item.get("id"), item.get("data") or {}
        if d.get("status") not in (None, "nouveau"):
            continue
        day, hm = _when(d.get("at"))
        where = d.get("view", "?") + (f", {d.get('targetTitle') or d.get('target')}" if d.get("target") else "")
        text = " ".join(str(d.get("text", "")).split()).replace("|", "/")
        rows.append(f"| APP-{_slug(doc_id)} | {day} {hm} | application ({where}) | « {text} » (demande de Yannick, base de la page `manques/{doc_id}`) | à analyser | ouvert |")
        done.append(doc_id)
    return writes, edits, rows, done, skipped, answers, valids


def validation_refusal(nodes, target, version):
    """Raison de ne pas verser un clic « Valider », ou None s'il peut l'être."""
    if target not in nodes:
        return f"nœud visé inconnu : {target}"
    path, fm = nodes[target]
    if fm.get("ws_status") != "proposed":
        return f"{target} n'est pas en proposition ({fm.get('ws_status')})"
    if str(fm.get("ws_version", "1")) != version:
        return f"{target} a changé depuis le clic (version {fm.get('ws_version')} au lieu de {version}) : à revalider"
    _, body, _ = parse_node(path)
    ws_type, marche = fm.get("ws_type"), fm.get("ws_marche")
    if re.search(r"(?m)^\*\*[^*\n]+:\*\*\s*(non\s+décidée?s?|à\s+décider|à\s+poser)", body, re.I) or open_sections(ws_type, body, marche):
        return f"{target} a encore une section à poser"
    gaps = missing_sections(ws_type, body, marche)
    if gaps:
        return f"{target} : section du gabarit absente ou vide ({', '.join(gaps)}) : à compléter avant de valider"
    if fm.get("ws_origin") == "Y":  # C7 : un nœud de Yannick validé cite ses mots, horodatés
        source = next((b for b in body.split("\n\n") if b.lstrip().startswith("**Source")), "")
        if not (QUOTE.search(source) and TIME.search(source)):
            return f"{target} : sa source ne cite pas tes mots entre « » avec l'heure : à reprendre dans le chat"
    group = fm.get("ws_variant_group")
    if group:
        rival = [i for i, (_, f) in nodes.items() if i != target and f.get("ws_variant_group") == group and f.get("ws_status") in ("validated", "frozen")]
        if rival:
            return f"une autre variante du groupe {group} est déjà validée ({', '.join(rival)}) : dis laquelle garder"
    return None


def validate_node(text, src):
    """Passe ws_status à validated (et le statut du coffre à active, comme canon_revalidate) et ajoute la source ;
    la version ne change pas."""
    text = set_field(set_field(text, "ws_status", "validated"), "status", "active", add_after="ws_status")
    return text.rstrip("\n") + "\n\n" + src + "\n"


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    try:
        envois = json.loads(pathlib.Path(argv[2]).read_text(encoding="utf-8"))
        manques = argv[argv.index("--manques") + 1] if "--manques" in argv else None
        writes, edits, rows, done, skipped, answers, valids = plan(argv[1], envois, manques)
    except (CanonPathError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"ERREUR : {exc}")
        return 1
    for p, _ in writes:
        print(f"nœud : {p}")
    for p, k, v in edits:
        print(f"champ : {p} ← {k}: {v}")
    for r in rows:
        print(f"manque : {r}")
    for p, sec, choice, _ in answers:
        print(f"réponse : {p} ← {sec} : {choice}")
    for p, _ in valids:
        print(f"validation : {p} ← validated (clic de Yannick)")
    for i, why in skipped:
        print(f"ignoré : {i} ({why})")
    if rows and not manques:
        print("ERREUR : des demandes « Il me manque » attendent --manques CHEMIN")
        return 1
    if "--apply" in argv:
        if rows:
            mp = pathlib.Path(manques)
            try:
                journal = mp.read_text(encoding="utf-8")
            except OSError as exc:
                print(f"ERREUR : journal des manques illisible ({exc}) ; rien n'est écrit")
                return 1
        for p, content in writes:
            if p.exists():
                print(f"ERREUR : {p} existe déjà ; rien de plus n'est écrit")
                return 1
        if rows:  # le journal d'abord : s'il échoue, aucun nœud n'est encore écrit
            mp.write_text(journal.rstrip("\n") + "\n" + "\n".join(rows) + "\n", encoding="utf-8")
        for p, content in writes:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
        for p, k, v in edits:
            p.write_text(set_field(p.read_text(encoding="utf-8"), k, v, add_after="ws_status"), encoding="utf-8")
        for p, sec, choice, src in answers:
            p.write_text(answer_section(p.read_text(encoding="utf-8"), sec, choice, src), encoding="utf-8")
        for p, src in valids:
            p.write_text(validate_node(p.read_text(encoding="utf-8"), src), encoding="utf-8")
        print("Traités (à marquer « versé ») : " + ", ".join(done) if done else "Rien à verser.")
    else:
        print("Simulation : rien n'est écrit (ajoute --apply).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
