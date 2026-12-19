#!/usr/bin/env python3
"""Build Deep Dive companion PDFs from scripts/deepdives/ddNN.guide.json (same look as the course guides).

Usage: python3 tools/deepdive_pdf.py [OUT_DIR]   (default: guides/). Skips guides that already exist in OUT_DIR
unless --force. Needs reportlab and the DejaVu fonts.
"""
import json, re, sys
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Serif", D + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B", D + "DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-B", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans-I", D + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("Serif-I", D + "DejaVuSerif-Italic.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("Serif",0,0,"Serif");addMapping("Serif",1,0,"Serif-B");addMapping("Serif",0,1,"Serif-I");addMapping("Serif",1,1,"Serif-B")
addMapping("Sans",0,0,"Sans");addMapping("Sans",1,0,"Sans-B");addMapping("Sans",0,1,"Sans-I");addMapping("Sans",1,1,"Sans-B")

NAVY = colors.HexColor("#14284B"); GOLD = colors.HexColor("#B8860B"); GREY = colors.HexColor("#555555")
LIGHT = colors.HexColor("#F3F0E8")
S = {
    "kicker": ParagraphStyle("k", fontName="Sans-B", fontSize=9, textColor=GOLD, leading=12, spaceAfter=4),
    "title": ParagraphStyle("t", fontName="Serif-B", fontSize=22, leading=27, textColor=NAVY, spaceAfter=8),
    "desc": ParagraphStyle("d", fontName="Sans-I", fontSize=10.5, leading=15, textColor=GREY, spaceAfter=14),
    "h": ParagraphStyle("h", fontName="Sans-B", fontSize=12.5, leading=16, textColor=NAVY, spaceBefore=12, spaceAfter=6),
    "body": ParagraphStyle("b", fontName="Serif", fontSize=10.5, leading=15, spaceAfter=6),
    "bul": ParagraphStyle("bl", fontName="Serif", fontSize=10.5, leading=15, leftIndent=14, bulletIndent=2, spaceAfter=4),
    "term": ParagraphStyle("tm", fontName="Sans-B", fontSize=9.5, leading=12.5),
    "def": ParagraphStyle("df", fontName="Serif", fontSize=9.5, leading=12.5),
    "small": ParagraphStyle("s", fontName="Sans", fontSize=8.5, leading=11, textColor=GREY),
}
COURSE = "Locks, Keys, and Machines That Think"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def doc(path, title):
    d = BaseDocTemplate(str(path), pagesize=letter, leftMargin=0.9 * inch, rightMargin=0.9 * inch,
                        topMargin=0.8 * inch, bottomMargin=0.8 * inch, title=title, author=COURSE)
    def footer(c, d_):
        c.saveState(); c.setFont("Sans", 8); c.setFillColor(GREY)
        c.drawString(0.9 * inch, 0.5 * inch, COURSE)
        c.drawRightString(letter[0] - 0.9 * inch, 0.5 * inch, f"Page {d_.page}")
        c.setStrokeColor(GOLD); c.setLineWidth(1.2); c.line(0.9 * inch, letter[1] - 0.55 * inch, letter[0] - 0.9 * inch, letter[1] - 0.55 * inch)
        c.restoreState()
    d.addPageTemplates([PageTemplate(frames=[Frame(d.leftMargin, d.bottomMargin, d.width, d.height, id="f")], onPage=footer)])
    return d



REPO = Path(__file__).resolve().parent.parent


def bullets(items, story):
    for it in items:
        story.append(Paragraph(esc(it), S["bul"], bulletText="\u2022"))


def guide_pdf(slug, out_dir):
    n = int(re.search(r"(\d+)", slug).group(1))
    meta = json.loads((REPO / "scripts" / "deepdives" / f"{slug}.json").read_text())
    g = json.loads((REPO / "scripts" / "deepdives" / f"{slug}.guide.json").read_text())
    title = meta["title"].split(": ", 1)[-1]
    story = [Paragraph(f"COMPANION GUIDE \u00b7 DEEP DIVE {n}", S["kicker"]),
             Paragraph(esc(title), S["title"]), Paragraph(esc(meta["description"]), S["desc"])]
    story.append(Paragraph("Key ideas", S["h"])); bullets(g.get("key_ideas", []), story)
    if g.get("cases"):
        story.append(Paragraph("Stories and case studies", S["h"])); bullets(g["cases"], story)
    if g.get("boardroom"):
        story.append(Paragraph("In the boardroom: questions and actions", S["h"])); bullets(g["boardroom"], story)
    if g.get("do_this_week"):
        story.append(Paragraph("Do this week", S["h"]))
        t = Table([[Paragraph(esc(g["do_this_week"]), S["body"])]], colWidths=[6.7 * inch])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("BOX", (0, 0), (-1, -1), 0.8, GOLD),
                               ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                               ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
        story.append(t)
    terms = sorted(g.get("terms", []), key=lambda t: t["term"].lower())
    if terms:
        story.append(Paragraph(f"Terms to know ({len(terms)})", S["h"]))
        rows = [[Paragraph(esc(t["term"]) + (f"<br/><font name='Sans' size='8' color='#555555'>{esc(t['aka'])}</font>" if t.get("aka") else ""), S["term"]),
                 Paragraph(esc(t["def"]), S["def"])] for t in terms]
        tbl = Table(rows, colWidths=[1.85 * inch, 4.85 * inch])
        tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT]),
                                 ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#DDDDDD")),
                                 ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        story.append(tbl)
    if g.get("reading"):
        story.append(Paragraph("Further reading", S["h"])); bullets(g["reading"], story)
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"Figures and events are as reported through {esc(g.get('as_of', ''))}. This guide is educational "
                           "and is not legal, insurance or financial advice.", S["small"]))
    path = out_dir / f"Deep Dive {n:02d} Companion Guide.pdf"
    doc(path, meta["title"]).build(story)
    return path


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = Path(args[0]) if args else REPO / "guides"
    out.mkdir(parents=True, exist_ok=True)
    for gj in sorted((REPO / "scripts" / "deepdives").glob("*.guide.json")):
        slug = gj.name[:-len(".guide.json")]
        n = int(re.search(r"(\d+)", slug).group(1))
        if (out / f"Deep Dive {n:02d} Companion Guide.pdf").exists() and "--force" not in sys.argv:
            continue
        print(guide_pdf(slug, out))
