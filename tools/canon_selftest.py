"""Auto-test du vérificateur du canon sur les jeux d'essai tests/fixtures/canon-defauts et bible-demo.

Vérifie que chaque défaut attendu est détecté. Aucun réseau, aucun code de l'œuvre exécuté.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_check import check  # noqa: E402
from canon_lib import CanonPathError, _parse_value, iter_nodes, parse_node, set_field  # noqa: E402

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
# C10 — gabarits de la plateforme (tests/fixtures/bible-demo, canon fictif)
b_err, b_warn, _ = check(root / "tests/fixtures/bible-demo")
c10 = [
    (b_err, "T-braise.md", "Dilemme"),
    (b_warn, "P-forge.md", "Charge émotionnelle"),
    (b_warn, "T-braise.md", "ne pose pas de question"),
    (b_warn, "T-braise.md", "dit « je »"),
    (b_warn, "M-lame.md", "DEMO-U-99"),
    (b_warn, "M-lame.md", "ne vise pas une unité"),
]
for bucket, fname, needle in [c for c in c10 if c]:
    if not any(line.startswith("C10") and fname in line and needle in line for line in bucket):
        missing.append(("C10", f"{fname} : {needle}"))
from canon_check import FIRST_PERSON  # noqa: E402
from canon_lib import missing_sections, section_refs  # noqa: E402
for phrase in ("J'ai une question ?", "J’aime la flamme ?"):
    if not FIRST_PERSON.search(phrase):
        missing.append(("C10", f"première personne élidée non vue : {phrase}"))
    c10.append(None)
for tpl in ("character", "place", "teacher", "motif"):
    blank = (root / f"templates/bible/{tpl}.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    if not missing_sections(tpl, blank) or section_refs(blank):
        missing.append(("C10", f"gabarit vierge {tpl} : l'aide HTML compte comme contenu"))
    c10.append(None)
from canon_lib import body_sections  # noqa: E402
multi = body_sections("**Occurrences :**\n\n- `DEMO-U-01`\n- `DEMO-U-99`\n\n**Évolution :** brute")
if "DEMO-U-99" not in multi.get("occurrences", "") or multi.get("évolution") != "brute":
    missing.append(("C10", "section sur plusieurs paragraphes mal lue"))
c10.append(None)
if any("C-oren.md" in line for line in b_err + b_warn):
    missing.append(("C10", "C-oren.md complet signalé à tort"))
# C11 — ossature (tests/fixtures/ossature-demo, canon fictif)
o_err, o_warn, _ = check(root / "tests/fixtures/ossature-demo")
c11 = [
    (o_err, "u5.md", "ne vise pas un livre"),
    (o_err, "u4.md", "rang 3 déjà pris"),
    (o_warn, "u2.md", "attendu au rang 2"),
    (o_warn, "u2.md", "pas du type attendu"),
    (o_warn, "livre.md", "credo porté(s) par aucune unité : 3"),
]
for bucket, fname, needle in c11:
    if not any(line.startswith("C11") and fname in line and needle in line for line in bucket):
        missing.append(("C11", f"{fname} : {needle}"))
if any(("u1.md" in line or "u3.md" in line) for line in o_err + o_warn):
    missing.append(("C11", "unités conformes signalées à tort"))
from canon_arcs import step_matches  # noqa: E402
if step_matches("trois-actes", 2, "Acte III"):
    missing.append(("C11", "« Acte III » accepté pour « Acte II »"))
c11 += [None, None]
# Livre sans unité : l'arc déclaré est vérifié quand même ; ws_id en double refusé par l'ossature
import shutil, tempfile  # noqa: E402
from canon_outline import build as build_outline  # noqa: E402
with tempfile.TemporaryDirectory() as tmp:
    vide = pathlib.Path(tmp, "vide")
    (vide / "L2").mkdir(parents=True)
    livre = (root / "tests/fixtures/ossature-demo/L2/livre.md").read_text(encoding="utf-8")
    (vide / "L2/livre.md").write_text(livre, encoding="utf-8")
    (vide / "L2/inconnu.md").write_text(livre.replace("DEMO-V-FORGE", "DEMO-V-BIS").replace("trois-actes", "arc-inexistant"), encoding="utf-8")
    v_err, v_warn, _ = check(vide)
    if not any("livre.md" in w and "0 unité(s) sur 3" in w for w in v_warn):
        missing.append(("C11", "livre sans unité : ossature incomplète non signalée"))
    if not any("inconnu.md" in e and "arc inconnu" in e for e in v_err):
        missing.append(("C11", "livre sans unité : arc inconnu non signalé"))
    double = pathlib.Path(tmp, "double")
    shutil.copytree(root / "tests/fixtures/ossature-demo", double)
    (double / "L2/copie.md").write_text(livre, encoding="utf-8")
    try:
        build_outline(double)
        missing.append(("OSSATURE", "ws_id en double accepté"))
    except ValueError:
        pass
c11 += [None, None, None]

# C12 — mapping (tests/fixtures/mapping-demo, canon fictif)
m_err, m_warn, _ = check(root / "tests/fixtures/mapping-demo")
c12 = [
    (m_err, "B-5", "ws_intensity"),
    (m_warn, "message 3", "porté 0 fois"),
    (m_warn, "M-BRAISE", "plusieurs fois le message 1"),
    (m_warn, "redescend", "B-1 → B-2"),
    (m_warn, "B-3", "M-VAGUE (EAU) dans un livre FEU"),
]
for bucket, a, b in c12:
    if not any(line.startswith("C12") and a in line and b in line for line in bucket):
        missing.append(("C12", f"{a} : {b}"))
from canon_mapping import build as build_mapping  # noqa: E402
if "Message 3 (porté 0 fois)" not in build_mapping(root / "tests/fixtures/mapping-demo"):
    missing.append(("C12", "suggestion pour le message 3 absente"))
c12.append(None)
# Livre sans cellule visible ; erreurs gardées quand toutes les cellules sont rejetées ; unité sans livre sans plantage
import shutil as _sh, tempfile as _tf  # noqa: E402
demo = root / "tests/fixtures/mapping-demo"
with _tf.TemporaryDirectory() as tmp:
    a = pathlib.Path(tmp, "a")
    _sh.copytree(demo, a)
    feu = (a / "L2/feu.md").read_text(encoding="utf-8")
    (a / "L2/air.md").write_text(feu.replace("V-FEU", "V-AIR"), encoding="utf-8")
    (a / "L3/u9.md").write_text((a / "L3/u1.md").read_text(encoding="utf-8").replace("U-1", "U-9").replace("V-FEU", "V-AIR"), encoding="utf-8")
    a_err, a_warn, _ = check(a)
    if not any("V-AIR" in w and "culminer" in w for w in a_warn) or not any("U-9" in w and "aucun message" in w for w in a_warn):
        missing.append(("C12", "livre sans cellule absent des contrôles"))
    if "Chapitre U-9 (vide)" not in build_mapping(a):
        missing.append(("C12", "livre sans cellule absent de la grille et des suggestions"))
    b = pathlib.Path(tmp, "b")
    _sh.copytree(demo, b)
    for f in (b / "L4").glob("*.md"):
        f.unlink()
    (b / "L4/B-5.md").write_text((demo / "L4/B-5.md").read_text(encoding="utf-8"), encoding="utf-8")
    if "ERREUR" not in build_mapping(b):
        missing.append(("C12", "erreurs perdues quand toutes les cellules sont rejetées"))
    c = pathlib.Path(tmp, "c")
    _sh.copytree(demo, c)
    u2 = (c / "L3/u2.md").read_text(encoding="utf-8")
    (c / "L3/u2.md").write_text(re.sub(r"ws_volume: .*\n", "", u2), encoding="utf-8")
    try:
        c_err, _, _ = check(c)
        if not any("pas de livre valide" in e for e in c_err):
            missing.append(("C12", "cellule sur une unité sans livre non signalée"))
    except TypeError:
        missing.append(("C12", "plantage sur une unité sans livre"))
c12 += [None, None, None, None]
# Carte maîtresse : marche atteinte par chapitre, alertes rattachées, doublon refusé
from canon_master import model as master_model  # noqa: E402
mm = master_model(demo, "démo")
chs = {c["id"]: c for c in mm["books"][0]["chapters"]} if mm["books"] else {}
if chs.get("U-1", {}).get("marche") != 3 or chs.get("U-2", {}).get("marche") != 2:
    missing.append(("CARTE", "marche atteinte par chapitre fausse"))
if not any("B-3" in a["t"] for a in chs.get("U-2", {}).get("alerts", []) + chs.get("U-3", {}).get("alerts", [])):
    missing.append(("CARTE", "alerte d'une cellule non rattachée à son chapitre"))
with _tf.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp, "d")
    _sh.copytree(demo, d)
    (d / "L4/S-2.md").write_text((demo / "L4/S-1.md").read_text(encoding="utf-8"), encoding="utf-8")
    try:
        master_model(d, "x")
        missing.append(("CARTE", "ws_id en double accepté"))
    except ValueError:
        pass
c12 += [None, None, None]
# Marche 4 : sections Image et Visage (M-05)
for label in ("Image", "Visage"):
    if not any("S-1D.md" in w and w.endswith(label) for w in m_warn):
        missing.append(("C10", f"marche 4 : section {label} non exigée"))
c12 += [None, None]
# Variantes (C13)
if not any(w.startswith("C13") and "G-S1" in w and "aucune choisie" in w for w in m_warn):
    missing.append(("C13", "variantes en concurrence non signalées"))
with _tf.TemporaryDirectory() as tmp:
    v = pathlib.Path(tmp, "v")
    _sh.copytree(demo, v)
    for name in ("S-1A.md", "S-1B.md"):
        f = v / "L4" / name
        f.write_text(f.read_text(encoding="utf-8").replace("ws_status: proposed", "ws_status: validated"), encoding="utf-8")
    v_err, _, _ = check(v)
    if not any(x.startswith("C13") and "plusieurs variantes validées" in x for x in v_err):
        missing.append(("C13", "deux variantes validées acceptées"))
if not any(b["group"] == "G-S1" for c in (mm["books"][0]["chapters"] if mm["books"] else []) for b in c["blocks"]):
    missing.append(("CARTE", "groupe de variantes absent"))
c12 += [None, None, None]
# Marche 3 et sections ouvertes (journal des manques M-02, M-04)
if not any("S-1.md" in w and "section ouverte" in w and "Trame" in w for w in m_warn):
    missing.append(("C10", "section ouverte non signalée"))
with _tf.TemporaryDirectory() as tmp:
    e = pathlib.Path(tmp, "e")
    _sh.copytree(demo, e)
    s1 = (e / "L4/S-1.md").read_text(encoding="utf-8")
    (e / "L4/S-1.md").write_text(s1.replace("ws_unit: U-1", "ws_unit: U-404"), encoding="utf-8")
    e_err, _, _ = check(e)
    if not any("S-1.md" in x and "sans unité valide" in x for x in e_err):
        missing.append(("C10", "bloc de trame sans unité accepté"))
blk = [b for c in mm["books"][0]["chapters"] for b in c["blocks"]] if mm["books"] else []
if not any(b["id"] == "S-1" and b["open"] == ["Trame"] for b in blk):
    missing.append(("CARTE", "sections ouvertes d'un bloc absentes"))
c12 += [None, None, None]

# Critiques v1 (C14, réglages hérités, notes, liaison) — tests/fixtures/critiques-demo
crit = root / "tests/fixtures/critiques-demo"
k_err, k_warn, _ = check(crit)
c14 = [
    (k_err, "r-bad.md", "fx_nu doit être"), (k_warn, "r-bad.md", "effet inconnu fx_foo"),
    (k_err, "e3.md", "ws_target"), (k_err, "e3.md", "sc_ton doit être"), (k_warn, "e3.md", "évaluateur non nommé"),
]
for bucket, fname, needle in c14:
    if not any(line.startswith("C14") and fname in line and needle in line for line in bucket):
        missing.append(("C14", f"{fname} : {needle}"))
import canon_critiques as CRT  # noqa: E402
knodes = CRT.load(crit)
eff = CRT.effective_settings(knodes, "T-A1")
if any("r-t1.md" in e for e in k_err) or CRT.effective_settings(knodes, "T-A1").get("ouvert") != (40, "T-A1"):
    missing.append(("REGLAGES", "réglage porté par un bloc de texte refusé"))
if eff.get("nu") != (80, "V-AIR") or eff.get("humour") != (50, "U-A1"):
    missing.append(("REGLAGES", f"héritage faux : {eff}"))
_, kunit, _ = CRT.notes(knodes)
if CRT.mean(kunit.get("U-A1", {}).get("ton", [])) != 3.0:
    missing.append(("NOTES", "moyenne du ton de U-A1 fausse"))
from canon_liaison import report as liaison_report  # noqa: E402
_, lf = liaison_report(crit)
liaison_cases = [
    (any(i == "T-A1" and w == "neige" for i, w, _ in lf.get("echoes", [])), "écho « neige » dans T-A1"),
    (any(k == "neige" and n == 3 for _, k, n, _ in lf.get("tics", [])), "tic du livre « neige »"),
    (any(g == "flocon tombe doucement" for g, _ in lf.get("reprises", [])), "reprise « flocon tombe doucement »"),
]
liaison_cases += [
    (not any(i.startswith("E-") for i, _, _ in lf.get("echoes", [])), "évaluations exclues du rapport"),
    (not any(w == "maison" and i == "T-A2" for i, w, _ in lf.get("echoes", [])), "notes en citation exclues du rapport"),
    (all(d >= 8 for i, w, d in lf.get("echoes", []) if i == "T-A1" and w == "neige"), "distance comptée sur tous les mots"),
]
missing += [("LIAISON", label) for ok, label in liaison_cases if not ok]
c14 += [None, None, None] + [None] * len(liaison_cases)
if master_model(crit, "x")["books"][0]["chapters"][0]["scores"]["mean"] is None:
    missing.append(("CARTE", "notes absentes de la carte"))
c14.append(None)
# Courbes du livre
from canon_courbes import counts, model as courbes_model  # noqa: E402
if not any("u2.md" in w and "ws_tension" in w for w in k_warn):
    missing.append(("C11", "ws_tension hors 1..5 non signalée"))
cb = courbes_model(crit, "x")["books"][0]["rows"]
courbes_cases = [
    (cb[0]["tension"] == 2 and cb[1]["tension"] is None, "tension déclarée, trou si invalide"),
    (cb[0]["notes"] == 3.0, "notes du chapitre 1"),
    (cb[0]["wps"] is not None and cb[2]["wps"] is not None, "rythme mesuré sur les textes"),
    (cb[0]["wps"] == round(counts((crit / "L6/t1.md").read_text(encoding="utf-8").split("---", 2)[2])[0] / counts((crit / "L6/t1.md").read_text(encoding="utf-8").split("---", 2)[2])[1], 1), "rythme = total des mots / total des phrases"),
    (courbes_model(demo, "x")["books"][0]["rows"][0]["credo"] == 2, "credo : intensité max. du chapitre"),
]
missing += [("COURBES", label) for ok, label in courbes_cases if not ok]
c14 += [None] * (1 + len(courbes_cases))
# Carnet partagé (C15, ordre du jour)
from canon_carnet import model as carnet_model  # noqa: E402
for needle in ("ws_role inconnu : sorcier", "ws_target ne vise pas un nœud existant : T-404"):
    if not any(x.startswith("C15") and "C-3.md" in x and needle in x for x in k_err):
        missing.append(("C15", needle))
cn = carnet_model(crit, "x")
carnet_cases = [
    (any(g["target"] == "T-A1" and g["entries"][0]["role"] == "critiques" for g in cn["notebook"]), "entrée groupée par cible et rôle"),
    (any(a["kind"] == "corriger" for a in cn["agenda"]), "erreurs à l'ordre du jour"),
    (any(a["kind"] == "choisir" for a in carnet_model(demo, "x")["agenda"]), "variantes à choisir à l'ordre du jour"),
    (all(a.get("targets") for a in carnet_model(demo, "x")["agenda"] if a["kind"] in ("choisir", "valider", "poser")), "ordre du jour : chaque décision porte ses ws_id (targets)"),
    (not any("C-1" in str(a["items"]) for a in cn["agenda"] if a["kind"] == "valider"), "entrées de carnet hors des validations"),
    (any("r-bad.md" in str(a["items"]) for a in cn["agenda"] if a["kind"] == "valider"), "réglage proposé à valider"),
]
with _tf.TemporaryDirectory() as tmp:
    sg = pathlib.Path(tmp, "sg")
    _sh.copytree(demo, sg)
    (sg / "L4/S-1B.md").unlink()
    carnet_cases.append((any("S-1A.md" in str(a["items"]) for a in carnet_model(sg, "x")["agenda"] if a["kind"] == "valider"),
                         "variante seule de son groupe gardée à valider"))
missing += [("CARNET", label) for ok, label in carnet_cases if not ok]
c14 += [None, None] + [None] * len(carnet_cases)
# Fidélité au storyboard (C16, DOC)
from canon_fidelite import analyse as fid_analyse  # noqa: E402
fa = {r["text"]: r for r in fid_analyse(crit)}
fid_cases = [
    (any(w.startswith("C16") and "t2.md" in w for w in k_warn), "C16 : texte sans storyboard source"),
    (not any(w.startswith("C16") and "t1.md" in w for w in k_warn), "C16 : texte avec source accepté"),
    (any(r["section"] == "Contexte" and r["flag"] and "lanterne" in r["missing"] for r in fa.get("T-A1", {}).get("rows", [])), "oubli possible du Contexte signalé"),
    (any(r["section"] == "Situation" and not r["flag"] for r in fa.get("T-A1", {}).get("rows", [])), "Situation tenue non signalée"),
    (all(not r["flag"] for r in fa.get("T-A1", {}).get("rows", []) if r["section"] == "Image"), "Image jamais signalée"),
    (all("silhouettes" not in r["missing"] for r in fa.get("T-A1", {}).get("rows", [])), "notes d'auteur entre parenthèses ignorées"),
]
with _tf.TemporaryDirectory() as tmp:
    f6 = pathlib.Path(tmp, "f6")
    _sh.copytree(crit, f6)
    t1 = (f6 / "L6/t1.md").read_text(encoding="utf-8")
    t6 = t1.replace("T-A1", "T-A1-M6").replace("ws_marche: 5", "ws_marche: 6").replace("ws_derives_from: [S-A1]", "ws_derives_from: [T-A1]")
    (f6 / "L6/t1-m6.md").write_text(t6, encoding="utf-8")
    loop = t1.replace("T-A1", "T-LOOP").replace("ws_derives_from: [S-A1]", "ws_derives_from: [T-LOOP]")
    (f6 / "L6/loop.md").write_text(loop, encoding="utf-8")
    f6w = check(f6)[1]
    fid_cases.append((not any("t1-m6.md" in w and w.startswith("C16") for w in f6w)
                      and any(r["text"] == "T-A1-M6" and r["source"] == "S-A1" for r in fid_analyse(f6)), "marche 6 remonte au storyboard par la marche 5"))
    fid_cases.append((any("loop.md" in w and w.startswith("C16") for w in f6w), "boucle de dérivation sans source signalée"))
missing += [("FIDELITE", label) for ok, label in fid_cases if not ok]
c14 += [None] * len(fid_cases)
# Application (A0) : export et page
from canon_export import export as canon_export  # noqa: E402
ex = canon_export(demo, "démo")
app_cases = [
    (ex["nodes"]["S-1"]["marche"] == 3 and ex["nodes"]["S-1"]["unit"] == "U-1", "export : marche et unité d'un bloc"),
    ("G-S1" in {n.get("variant_group") for n in ex["nodes"].values()}, "export : groupes de variantes"),
    (ex["books"] and ex["agenda"] is not None and ex["curves"], "export : carte, ordre du jour, courbes"),

]
with _tf.TemporaryDirectory() as tmp:
    lt = pathlib.Path(tmp, "lt")
    _sh.copytree(crit, lt)
    f3 = lt / "L6/t3.md"
    f3.write_text(f3.read_text(encoding="utf-8") + "\nDeuxième paragraphe.\n" + "mot " * 1500 + "fin\n", encoding="utf-8")
    tx = canon_export(lt, "x")["nodes"]["T-A3"]["text"]
    app_cases.append(("\n\nDeuxième paragraphe." in tx and tx.endswith("fin"), "export : texte entier, paragraphes gardés"))
# A2 : boîte d'arrivée (propositions et manques venus de l'application)
import json as _json, subprocess as _sp  # noqa: E402
with _tf.TemporaryDirectory() as tmp:
    ib = pathlib.Path(tmp, "ib")
    _sh.copytree(crit, ib)
    jm = pathlib.Path(tmp, "manques.md")
    jm.write_text("| # | Date |\n|---|---|\n", encoding="utf-8")
    env = pathlib.Path(tmp, "envois.json")
    env.write_text(_json.dumps({
        "propositions": [
            {"id": "p1", "data": {"kind": "settings", "scope": "U-A1", "fx": {"nu": 70, "inconnu": 5}, "at": "2026-12-08T20:00:00Z", "status": "nouveau"}},
            {"id": "p2", "data": {"kind": "text", "target": "T-A1", "text": "Nouvelle version.\n\nDeux paragraphes.", "at": "2026-12-08T20:01:00Z", "status": "nouveau"}},
            {"id": "p3", "data": {"kind": "text", "target": "T-404", "text": "x", "status": "nouveau"}},
            {"id": "p4", "data": {"kind": "settings", "scope": "U-A1", "fx": {"nu": 10}, "status": "versé"}}],
        "manques": [{"id": "m1", "data": {"view": "editor", "target": "T-A1", "targetTitle": "T-A1", "text": "Trouver | un synonyme", "at": "2026-12-08T20:02:00Z", "status": "nouveau"}}],
    }), encoding="utf-8")
    r = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(ib), str(env), "--manques", str(jm), "--apply"], capture_output=True, text=True)
    i_err, i_warn, _ = check(ib)
    inbox_cases = [
        (r.returncode == 0 and "p1, p2, m1" in r.stdout and "ignoré : p3" in r.stdout and "p4" not in r.stdout.split("Traités")[-1], "envois traités, inconnus ignorés, déjà versés sautés"),
        ((ib / "inbox/R-APP-p1.md").exists() and "fx_nu: 70" in (ib / "inbox/R-APP-p1.md").read_text(encoding="utf-8") and "inconnu" not in (ib / "inbox/R-APP-p1.md").read_text(encoding="utf-8"), "réglage proposé versé, effets inconnus écartés"),
        ("ws_variant_group: G-T-A1" in (ib / "L6/t1.md").read_text(encoding="utf-8") and (ib / "inbox/V-APP-p2.md").exists(), "variante proposée liée au bloc visé"),
        (not any(x.startswith(("C13", "C14", "C10")) and "inbox" in x for x in i_err), "nœuds versés conformes"),
        ("APP-m1" in jm.read_text(encoding="utf-8") and "Trouver / un synonyme" in jm.read_text(encoding="utf-8"), "manque ajouté au journal"),
    ]
    # storyboard : sections rétablies ; journal absent : rien n'est écrit
    ib2 = pathlib.Path(tmp, "ib2")
    _sh.copytree(demo, ib2)
    env2 = pathlib.Path(tmp, "env2.json")
    env2.write_text(_json.dumps({"propositions": [{"id": "s1", "data": {"kind": "text", "target": "S-1", "text": "Flux : a\n\nMessage : 1\n\nSituation : b\n\nContexte : c\n\nMétaphore : d\n\nTrame : e", "status": "nouveau"}}],
                                 "manques": [{"id": "m2", "data": {"text": "x", "status": "nouveau"}}]}), encoding="utf-8")
    r2 = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(ib2), str(env2), "--manques", str(pathlib.Path(tmp, "absent.md")), "--apply"], capture_output=True, text=True)
    inbox_cases.append((r2.returncode == 1 and not (ib2 / "inbox").exists(), "journal illisible : rien n'est écrit"))
    r3 = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(ib2), str(env2), "--manques", str(jm), "--apply"], capture_output=True, text=True)
    inbox_cases.append((r3.returncode == 0 and "**Situation :** b" in (ib2 / "inbox/V-APP-s1.md").read_text(encoding="utf-8")
                        and not any("V-APP-s1" in x and "absente" in x for x in check(ib2)[1]), "storyboard : sections rétablies"))
    # Réponses de la Maïeute de l'application
    env3 = pathlib.Path(tmp, "env3.json")
    env3.write_text(_json.dumps({"reponses": [
        {"id": "r1", "data": {"target": "U-A1", "section": "Leçon", "question": "Quelle leçon ?", "choice": "⭐ Laisser passer", "at": "2026-12-08T20:50:00Z", "status": "nouveau"}},
        {"id": "r2", "data": {"target": "U-A1", "section": "", "question": "Une note ?", "choice": "Oui", "status": "nouveau"}}]}), encoding="utf-8")
    r4 = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(ib), str(env3), "--apply"], capture_output=True, text=True)
    u1 = (ib / "L3/u1.md").read_text(encoding="utf-8")
    inbox_cases.append((r4.returncode == 0 and "**Leçon :** ⭐ Laisser passer" in u1 and "en réponse à « Quelle leçon ? »" in u1
                        and "ws_version: 2" in u1 and (ib / "inbox/C-APP-r2.md").exists(), "réponse versée : section remplie, sourcée, version montée ; sans section : carnet"))
    # M-07 : une réponse sur une section déjà décidée la précise sans l'effacer
    from canon_inbox import answer_section  # noqa: E402
    doc = "---\nws_version: 1\n---\n\n**Flux :** dehors → mains → goutte.\n\n**Image :** non décidée\n"
    r = answer_section(doc, "Flux", "⭐ Bruit étouffé", "**Source :** x")
    r = answer_section(r, "Image", "Plan large", "**Source :** y")
    inbox_cases.append(("dehors → mains → goutte." in r and "Précision : ⭐ Bruit étouffé" in r and "**Image :** Plan large" in r
                        and "non décidée" not in r and "ws_version: 3" in r, "réponse : section décidée précisée (rien d'effacé), section ouverte remplie"))
    # M-08 : une réponse identique envoyée deux fois n'est versée qu'une fois, mais les deux sont marquées traitées
    dup_dir = pathlib.Path(tmp, "dup")
    shutil.copytree(root / "tests/fixtures/critiques-demo", dup_dir)
    rr = {"target": "U-A1", "section": "Leçon", "question": "Q ?", "choice": "⭐ Pareil", "status": "nouveau"}
    from canon_inbox import plan as inbox_plan  # noqa: E402
    pl = inbox_plan(str(dup_dir), {"reponses": [{"id": "d2", "data": {**rr, "at": "2026-12-09T23:49:00Z"}}, {"id": "d1", "data": {**rr, "at": "2026-12-09T23:48:00Z"}}]})
    flat = repr(pl)
    ns = {"target": "U-A1", "section": "", "choice": "Oui", "status": "nouveau"}
    pl2 = inbox_plan(str(dup_dir), {"reponses": [{"id": "n1", "data": {**ns, "question": "Première ?", "at": "2026-12-09T23:48:00Z"}}, {"id": "n2", "data": {**ns, "question": "Seconde ?", "at": "2026-12-09T23:49:00Z"}}]})
    inbox_cases.append(("Première ?" in repr(pl2) and "Seconde ?" in repr(pl2), "réponses sans section, mêmes mots, questions différentes : toutes deux gardées"))
    inbox_cases.append((flat.count("⭐ Pareil") >= 1 and "'d1'" in flat and "'d2'" in flat and flat.count("Q ?") == 1, "réponse en double : versée une fois, les deux marquées traitées"))
    # DY-70 : clic « Valider cette version » de l'application v2 — versé seulement dans les cas sûrs
    from canon_inbox import validate_node  # noqa: E402
    vd = pathlib.Path(tmp, "valid")
    shutil.copytree(root / "tests/fixtures/critiques-demo", vd)
    u2 = vd / "L3/u2.md"
    u2.write_text(u2.read_text(encoding="utf-8") + "\n**Leçon :** à poser\n", encoding="utf-8")
    for f in ("L6/t1.md", "L6/t3.md"):
        t = vd / f
        t.write_text(set_field(t.read_text(encoding="utf-8"), "ws_variant_group", "G-V", add_after="ws_status"), encoding="utf-8")
    t1 = vd / "L6/t1.md"
    t1.write_text(set_field(t1.read_text(encoding="utf-8"), "ws_status", "validated"), encoding="utf-8")
    vv = lambda i, t, v: {"id": i, "data": {"kind": "validation", "target": t, "title": t, "version": v, "at": "2026-12-10T21:00:00Z", "status": "nouveau"}}
    vp = inbox_plan(str(vd), {"propositions": [vv("ok", "T-A2", "1"), vv("ver", "T-A2", "3"), vv("val", "V-AIR", "1"),
                                                 vv("open", "U-A2", "1"), vv("riv", "T-A3", "1"), vv("nx", "X-404", "1")]})
    vskip = dict(vp[4])
    inbox_cases += [
        ([str(p.name) for p, _ in vp[6]] == ["t2.md"] and vp[3] == ["ok"], "validation : versée quand la version, le statut et les sections le permettent"),
        ("changé" in vskip.get("ver", "") and "proposition" in vskip.get("val", "") and "à poser" in vskip.get("open", "")
         and "T-A1" in vskip.get("riv", "") and "inconnu" in vskip.get("nx", ""), "validation refusée : version changée, déjà validé, section ouverte, variante rivale, nœud inconnu"),
    ]
    t2 = vd / "L6/t2.md"
    t2.write_text(set_field(t2.read_text(encoding="utf-8"), "ws_variant_group", "G-W", add_after="ws_status"), encoding="utf-8")
    t3 = vd / "L6/t3.md"
    t3.write_text(set_field(set_field(t3.read_text(encoding="utf-8"), "ws_variant_group", "G-W"), "ws_status", "proposed"), encoding="utf-8")
    vb = inbox_plan(str(vd), {"propositions": [vv("b1", "T-A2", "1"), vv("b2", "T-A3", "1"), vv("b3", "T-A2", "1")]})
    inbox_cases.append(([p.name for p, _ in vb[6]] == ["t2.md"] and "même envoi" in dict(vb[4]).get("b2", "") and "déjà versée" in dict(vb[4]).get("b3", ""),
                        "validation : deux variantes du même groupe dans un lot, une seule versée ; doublon ignoré"))
    va = inbox_plan(str(vd), {"propositions": [vv("a1", "T-A2", "1")], "reponses": [{"id": "ra", "data": {"target": "T-A2", "section": "Note", "question": "Q", "choice": "x", "status": "nouveau"}}]})
    inbox_cases.append((not va[6] and "réponse" in dict(va[4]).get("a1", ""), "validation refusée quand le même lot répond au nœud (version changée)"))
    # bout à bout : validation appliquée et variante de brief versée, canon toujours conforme
    e2e = pathlib.Path(tmp, "e2e")
    shutil.copytree(root / "tests/fixtures/chapitre-demo", e2e)
    e2e_tb = next(fm["ws_id"] for f in iter_nodes(e2e) for fm, _, _ in [parse_node(f)] if fm.get("ws_type") == "text_block" and fm.get("ws_status") == "proposed")
    e2e_v = next(fm.get("ws_version", 1) for f in iter_nodes(e2e) for fm, _, _ in [parse_node(f)] if fm.get("ws_id") == e2e_tb)
    ee = pathlib.Path(tmp, "e2e.json")
    ee.write_text(_json.dumps({"propositions": [vv("e1", e2e_tb, str(e2e_v)),
        {"id": "e2", "data": {"kind": "text", "target": "B-1", "text": "Illustrations : une main\n\nNe pas montrer : la Divine", "status": "nouveau"}}]}), encoding="utf-8")
    re2 = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(e2e), str(ee), "--apply"], capture_output=True, text=True)
    e_err, _, _ = check(e2e)
    e_base = set(check(root / "tests/fixtures/chapitre-demo")[0])  # le jeu d'essai porte déjà une erreur voulue
    inbox_cases.append((re2.returncode == 0 and "e1, e2" in re2.stdout and set(e_err) <= e_base
                        and "**Ne pas montrer :** la Divine" in (e2e / "inbox/V-APP-e2.md").read_text(encoding="utf-8"),
                        "bout à bout : validation appliquée et variante de brief versée, aucune erreur nouvelle au contrôle"))
    # variante de Yannick puis validée : C7 respecté ; variante de brief incomplète : refusée (C10)
    e3 = pathlib.Path(tmp, "e3")
    shutil.copytree(root / "tests/fixtures/chapitre-demo", e3)
    e3j = pathlib.Path(tmp, "e3.json")
    e3j.write_text(_json.dumps({"propositions": [
        {"id": "y1", "data": {"kind": "text", "target": e2e_tb, "text": "Elle garde la main ouverte.", "at": "2026-12-10T21:50:00Z", "status": "nouveau"}},
        {"id": "y2", "data": {"kind": "text", "target": "B-1", "text": "Illustrations : une main", "at": "2026-12-10T21:51:00Z", "status": "nouveau"}}]}), encoding="utf-8")
    _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(e3), str(e3j), "--apply"], capture_output=True, text=True)
    e3j.write_text(_json.dumps({"propositions": [vv("y3", "V-APP-y1", "1"), vv("y4", "V-APP-y2", "1")]}), encoding="utf-8")
    r3b = _sp.run([sys.executable, str(root / "tools/canon_inbox.py"), str(e3), str(e3j), "--apply"], capture_output=True, text=True)
    inbox_cases.append(("Traités (à marquer « versé ») : y3" in r3b.stdout and "ignoré : y4" in r3b.stdout and "absente ou vide" in r3b.stdout
                        and set(check(e3)[0]) <= e_base, "variante de Yannick validée sans erreur C7 ; brief incomplet refusé"))
    vn = validate_node("---\nstatus: draft\nws_status: proposed\nws_version: 2\n---\n\nTexte.\n", "**Validation :** bouton x")
    inbox_cases.append(("status: active" in vn and "ws_status: validated" in vn and "ws_version: 2" in vn and vn.rstrip().endswith("**Validation :** bouton x"), "validation : statut changé, version gardée, source ajoutée"))
    app_cases += inbox_cases
    # DY-53 : envois de l'application publiée, relus depuis les issues GitHub
    from canon_issues import convert as gh_convert  # noqa: E402
    blk = lambda items: "x\n<!-- ws-app -->\n```json\n" + _json.dumps(items) + "\n```\n"
    good = [{"collection": "manques", "id": "a:1", "data": {"text": "Export", "status": "nouveau"}},
            {"collection": "autre", "id": "z", "data": {}}]
    gh_out, gh_ign = gh_convert([
        {"number": 7, "author": {"login": "YJ000018"}, "body": blk(good)},
        {"number": 8, "author": {"login": "inconnu"}, "body": blk(good)},
        {"number": 9, "author": {"login": "yj000018"}, "body": "pas de bloc"},
        {"number": 10, "author": {"login": "yj000018"}, "body": "<!-- ws-app -->\n```json\n{oups\n```"}], "yj000018")
    app_cases += [
        (gh_out["issues"] == [7] and [x["id"] for x in gh_out["manques"]] == ["gh7-a-1"], "issue de l'auteur lue, id préfixé, collection inconnue écartée"),
        ({n for n, _ in gh_ign} == {8, 9, 10} and any(n == 8 and "auteur" in w for n, w in gh_ign), "issue d'un tiers, sans bloc ou illisible : ignorée et signalée"),
    ]
    page = pathlib.Path(tmp, "web.html")
    rw = _sp.run([sys.executable, str(root / "tools/canon_app.py"), str(root / "tests/fixtures/critiques-demo"), "-o", str(page), "--web", "yj000018/writer-studio"], capture_output=True, text=True)
    rb = _sp.run([sys.executable, str(root / "tools/canon_app.py"), str(root / "tests/fixtures/critiques-demo"), "-o", str(page) + "2", "--web", "x y"], capture_output=True, text=True)
    app_cases.append((rw.returncode == 0 and "const WEB_REPO='yj000018/writer-studio'" in page.read_text(encoding="utf-8") and rb.returncode == 1,
                      "--web : dépôt inscrit dans la page ; dépôt mal formé refusé"))
    ad = pathlib.Path(tmp, "canon.json")
    ra = _sp.run([sys.executable, str(root / "tools/canon_appdata.py"), str(root / "tests/fixtures/critiques-demo"), "-o", str(ad)], capture_output=True, text=True)
    adj = _json.loads(ad.read_text(encoding="utf-8")) if ra.returncode == 0 else {}
    app_cases.append((adj.get("schema") == 1 and re.search(r"[+-]\d{2}:\d{2}$", adj.get("generated_at", "")) and "chapters" in adj and "U-A1" in adj.get("nodes", {}), "app v2 : canon.json au schéma 1, avec nœuds et chapitres"))
missing += [("APP", label) for ok, label in app_cases if not ok]
c14 += [None] * len(app_cases)
c12 += c14

# Bible assemblée (étape 2) — mêmes jeux d'essai
from canon_bible import build as build_bible  # noqa: E402
bible, _ = build_bible(root / "tests/fixtures/bible-demo")
canon_part, _, annex_part = bible.partition("## Annexe — NON CANON")
bible_cases = [
    ("Oren" in canon_part, "personnage validé dans la Bible"),
    ("La forge" not in canon_part and "La forge" in annex_part, "lieu proposé relégué en annexe NON CANON"),
    ("Unité 1" not in bible, "unité L3 exclue de la Bible"),
]
missing += [("BIBLE", label) for ok, label in bible_cases if not ok]
try:
    build_bible(root / "tests/fixtures/canon-defauts-illisible")
    missing.append(("BIBLE", "canon absent accepté"))
except (CanonPathError, ValueError):
    pass
# Chapitre à lire (M-11) et sections du brief, marche 7 (M-10) — tests/fixtures/chapitre-demo, canon fictif
from canon_chapitre import build as build_chapitre  # noqa: E402
ch_err, ch_warn, _ = check(root / "tests/fixtures/chapitre-demo")
chap, n_blocks = build_chapitre(root / "tests/fixtures/chapitre-demo", "U-1", briefs=True)
chap_plain, _ = build_chapitre(root / "tests/fixtures/chapitre-demo", "U-1")
chap_cases = [
    (any(w.startswith("C10") and "b1.md" in w and w.endswith("Voix") for w in ch_warn), "brief marche 7 : section Voix exigée"),
    (not any("b2.md" in line for line in ch_err + ch_warn), "brief complet et validé : rien signalé"),
    (n_blocks == 2 and chap.index("Sentence d'ouverture") < chap.index("bloc un") < chap.index("bloc deux"), "chapitre : exergue puis blocs dans l'ordre"),
    ("à exclure" not in chap and "marche 5" in chap, "chapitre : proposition exclue, repli sur la marche 5 signalé"),
    ("Note d'en-tête" not in chap and "Validation" not in chap, "chapitre : ni note d'en-tête ni provenance"),
    ("Brief deux" in chap and "Brief un" not in chap and "Annexe" not in chap_plain, "chapitre : briefs validés en annexe, seulement avec --briefs"),
]
try:
    build_chapitre(root / "tests/fixtures/chapitre-demo", "T-2L")
    chap_cases.append((False, "chapitre : un nœud qui n'est pas une unité refusé"))
except ValueError:
    chap_cases.append((True, "chapitre : un nœud qui n'est pas une unité refusé"))
chap_cases.append(("autre fin" not in chap, "chapitre : paragraphe « Proposition » d'un nœud validé exclu"))
with _tf.TemporaryDirectory() as tmp:
    bad = pathlib.Path(tmp, "c")
    _sh.copytree(root / "tests/fixtures/chapitre-demo", bad)
    (bad / "L6/casse.md").write_text("pas de frontmatter", encoding="utf-8")
    try:
        build_chapitre(bad, "U-1")
        chap_cases.append((False, "chapitre : nœud illisible refusé"))
    except ValueError:
        chap_cases.append((True, "chapitre : nœud illisible refusé"))
with _tf.TemporaryDirectory() as tmp:
    import subprocess as _sp2
    pg = pathlib.Path(tmp, "lire.html")
    r = _sp2.run([sys.executable, str(root / "tools/canon_app.py"), str(root / "tests/fixtures/chapitre-demo"), "-o", str(pg)], capture_output=True, text=True)
    html = pg.read_text(encoding="utf-8") if r.returncode == 0 else ""
    chap_cases.append(('data-v="read"' in html and '"chapters": [{"id": "U-1"' in html and "à exclure" not in html.split('"chapters"', 1)[-1],
                       "app : vue « Lire » avec le texte validé du chapitre, sans la proposition"))
# Identifiants sûrs (M-12) — tests/fixtures/chapitre-demo, canon fictif
from canon_ids import next_ids, write_new  # noqa: E402
chap_cases.append((next_ids(root / "tests/fixtures/chapitre-demo", "T-", 2) == ["T-01", "T-02"]
                   and next_ids(root / "tests/fixtures/chapitre-demo", "EX-", 1, 1) == ["EX-2"], "identifiants : série lue, suivant donné"))
with _tf.TemporaryDirectory() as tmp:
    _sh.copytree(root / "tests/fixtures/chapitre-demo", pathlib.Path(tmp, "c"))
    target = pathlib.Path(tmp, "c/L6/ex.md")
    before = target.read_text(encoding="utf-8")
    try:
        write_new(target, "écrasé")
        chap_cases.append((False, "identifiants : écriture sur un nœud existant refusée"))
    except FileExistsError:
        chap_cases.append((target.read_text(encoding="utf-8") == before, "identifiants : écriture sur un nœud existant refusée"))
    (pathlib.Path(tmp, "c/L6/casse.md")).write_text("sans frontmatter", encoding="utf-8")
    try:
        next_ids(pathlib.Path(tmp, "c"), "T-")
        chap_cases.append((False, "identifiants : canon illisible, rien proposé"))
    except ValueError:
        chap_cases.append((True, "identifiants : canon illisible, rien proposé"))
# Chapitre en PDF (DY-68) — même jeu d'essai. Facultatif : sans reportlab, pypdf ou FreeSerif, ces cas
# sont annoncés « sautés » et non comptés, pour que l'auto-test reste sans dépendance.
import importlib.util as _iu  # noqa: E402
_font_dir = pathlib.Path("/usr/share/fonts/truetype/freefont")
_pdf_skip = [m for m in ("reportlab", "pypdf") if _iu.find_spec(m) is None] + ([] if (_font_dir / "FreeSerif.ttf").is_file() else ["FreeSerif"])
if _pdf_skip:
    print(f"SAUTÉ PDF : {', '.join(_pdf_skip)} absent(s) ; 2 cas non comptés")
else:
    from canon_pdf import main as pdf_main, render as pdf_render  # noqa: E402
    from pypdf import PdfReader  # noqa: E402
    import contextlib as _cl, io as _io  # noqa: E402
    with _tf.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp, "c.pdf")
        with _cl.redirect_stdout(_io.StringIO()):
            rc = pdf_main(["x", str(root / "tests/fixtures/chapitre-demo"), "U-1", "-o", str(out), "--briefs"])
        txt = " ".join(pg.extract_text() or "" for pg in PdfReader(str(out)).pages) if rc == 0 else ""
        chap_cases.append((rc == 0 and "bloc deux" in txt and "exclure" not in txt, "PDF : texte validé mis en page, proposition absente"))
        try:
            pdf_render("# T\n\nx", pathlib.Path(tmp, "f.pdf"), font_dir=str(pathlib.Path(tmp, "aucune")))
            chap_cases.append((False, "PDF : police absente refusée"))
        except ValueError:
            chap_cases.append((True, "PDF : police absente refusée"))
missing += [("CHAP", label) for ok, label in chap_cases if not ok]
bible_cases += [None] * len(chap_cases)
print("\n".join(f"MANQUÉ {c} {f}" for c, f in missing) or f"PASS: {len(expected) + 2 + len(c10) + 1 + len(bible_cases) + 1 + len(c11) + len(c12)} cas attendus détectés")
sys.exit(1 if missing else 0)
