"""Chapitre en PDF — le chapitre à lire de `canon_chapitre.py`, mis en page (DY-68).

Usage :
  python3 tools/canon_pdf.py CHEMIN/VERS/canon ID-UNITÉ -o chapitre.pdf [--briefs] [--titre "Œuvre"] [--polices DOSSIER]

Lecture seule sur le canon. Le texte vient tel quel de `canon_chapitre.build()` (seul ce qui est
validé entre) ; cet outil ne fait que la mise en page : exergue centrée en italique, blocs séparés
par une étoile, carnet en italique, briefs en annexe sur une nouvelle page avec --briefs.
Police : FreeSerif (rend les accents et des signes comme ॐ, que les polices de base de ReportLab
affichent en carrés). Dossier par défaut : /usr/share/fonts/truetype/freefont ; si la police manque,
l'outil s'arrête avec un message plutôt que de produire un PDF aux glyphes cassés.
Dépendance : reportlab.
"""
import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from canon_chapitre import build as build_chapitre  # noqa: E402
from canon_lib import CanonPathError  # noqa: E402

FONTS = {"S": "FreeSerif.ttf", "SB": "FreeSerifBold.ttf", "SI": "FreeSerifItalic.ttf", "SBI": "FreeSerifBoldItalic.ttf"}


def _inline(t):
    t = t.replace("⭐ ", "").replace("⭐", "")  # marque de recommandation des boutons, pas du texte
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)


def render(md, out, oeuvre="", font_dir="/usr/share/fonts/truetype/freefont"):
    try:
        from reportlab.lib.colors import HexColor
        from reportlab.lib.enums import TA_CENTER
        from reportlab.lib.fonts import addMapping
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import cm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer
    except ImportError as e:
        raise ValueError(f"reportlab manque ({e})")
    for name, f in FONTS.items():
        path = pathlib.Path(font_dir, f)
        if not path.is_file():
            raise ValueError(f"police introuvable : {path}")
        pdfmetrics.registerFont(TTFont(name, str(path)))
    addMapping("S", 0, 0, "S"), addMapping("S", 1, 0, "SB"), addMapping("S", 0, 1, "SI"), addMapping("S", 1, 1, "SBI")
    ink, mute, accent = HexColor("#1f2a37"), HexColor("#6b7280"), HexColor("#2f6f8f")

    def st(**k):
        return ParagraphStyle("x", **{**dict(fontName="S", fontSize=12.5, leading=19.5, textColor=ink, spaceAfter=8), **k})
    title, h2, h3 = st(fontSize=24, leading=30, fontName="SB", spaceAfter=18), st(fontSize=17, leading=22, fontName="SB", textColor=accent, spaceBefore=6), st(fontSize=13.5, leading=18, fontName="SB", spaceBefore=12, keepWithNext=1)
    exergue, sep = st(fontSize=13.5, fontName="SI", alignment=TA_CENTER, spaceBefore=18, spaceAfter=26), st(alignment=TA_CENTER, textColor=mute, spaceBefore=6, spaceAfter=12)
    note, body, small = st(fontSize=10.5, leading=14, textColor=mute, fontName="SI"), st(), st(fontSize=11, leading=15.5)
    story, first, annex = [Spacer(1, 30)], True, False
    for block in re.split(r"\n\s*\n", md.strip()):
        b = block.strip()
        if b.startswith("# "):
            story.append(Paragraph(_inline(b[2:]), title))
        elif b == "---":
            story.append(PageBreak())
            annex = True
        elif b.startswith("## "):
            story.append(Paragraph(_inline(b[3:]), h2))
        elif b.startswith("### "):
            story.append(Paragraph(_inline(b[4:]), h3))
        elif b == "* * *":
            story.append(Paragraph("*", sep))
        elif b.startswith("> "):
            story.append(Paragraph(_inline(b[2:]), note))
        elif first and re.fullmatch(r"\*[^*].*\*", b):
            story.append(Paragraph(_inline(b[1:-1]), exergue))
        else:
            story.append(Paragraph(_inline(b).replace("\n", "<br/>"), small if annex else body))
        if not b.startswith("# "):
            first = False
    label = " · ".join(x for x in (oeuvre, md.splitlines()[0].lstrip("# ").strip()) if x)

    def foot(c, d):
        c.saveState(); c.setFont("S", 9); c.setFillColor(mute)
        c.drawString(2.2 * cm, 1.3 * cm, label); c.drawRightString(A4[0] - 2.2 * cm, 1.3 * cm, str(d.page)); c.restoreState()
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2.4 * cm, rightMargin=2.4 * cm, topMargin=2.2 * cm, bottomMargin=2.2 * cm, title=label)
    doc.build(story, onFirstPage=foot, onLaterPages=foot)
    return out


def main(argv):
    ap = argparse.ArgumentParser(description="Chapitre validé en PDF.")
    ap.add_argument("canon")
    ap.add_argument("unit")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--briefs", action="store_true")
    ap.add_argument("--titre", default="")
    ap.add_argument("--polices", default="/usr/share/fonts/truetype/freefont")
    a = ap.parse_args(argv[1:])
    try:
        md, n = build_chapitre(a.canon, a.unit, a.briefs)
        if not n:
            raise ValueError("ce chapitre n'a aucun texte validé (marches 5 ou 6)")
        render(md, a.out, a.titre, a.polices)
    except (CanonPathError, ValueError) as e:
        print(f"ERREUR : {e}")
        return 1
    print(f"PDF écrit : {n} bloc(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
