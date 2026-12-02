# -*- coding: utf-8 -*-
"""Convierte un .docx a un .pdf legible (sin Word/LibreOffice), para deposito ante la DNDA.
Preserva parrafos Y tablas, en el orden real del documento."""
import sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph as RLParagraph, Spacer, Table as RLTable, TableStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape

SRC = sys.argv[1]
OUT = sys.argv[2]

d = docx.Document(SRC)

normal = ParagraphStyle("normal", fontName="Helvetica", fontSize=10.5, leading=14.5,
                         alignment=TA_LEFT, spaceAfter=8, textColor=colors.black)
heading = ParagraphStyle("heading", fontName="Helvetica-Bold", fontSize=13, leading=17,
                          alignment=TA_LEFT, spaceBefore=14, spaceAfter=8, textColor=colors.black)
title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=17, leading=22,
                        alignment=TA_LEFT, spaceAfter=10, textColor=colors.black)
cellstyle = ParagraphStyle("cell", fontName="Helvetica", fontSize=8, leading=10.5, textColor=colors.black)
cellstyle_hdr = ParagraphStyle("cellhdr", fontName="Helvetica-Bold", fontSize=8, leading=10.5, textColor=colors.white)


def iter_block_items(parent):
    body = parent.element.body
    for child in body.iterchildren():
        if child.tag.endswith('}p'):
            yield Paragraph(child, parent)
        elif child.tag.endswith('}tbl'):
            yield Table(child, parent)


def para_to_flowable(p):
    text = p.text.strip()
    if not text:
        return Spacer(1, 6)
    is_bold_run = any(r.bold for r in p.runs if r.text.strip())
    size = max([r.font.size.pt if r.font.size else 0 for r in p.runs] or [0])
    safe = escape(text)
    for r in p.runs:
        if r.bold and r.text.strip() and r.text in text:
            safe = safe.replace(escape(r.text), f"<b>{escape(r.text)}</b>")
    if size >= 16 or (is_bold_run and size >= 14):
        return RLParagraph(safe, title)
    elif is_bold_run and size >= 11:
        return RLParagraph(safe, heading)
    else:
        return RLParagraph(safe, normal)


def table_to_flowable(t):
    data = []
    header_row = True
    for row in t.rows:
        cells = []
        for cell in row.cells:
            style = cellstyle_hdr if header_row else cellstyle
            cells.append(RLParagraph(escape(cell.text.strip()), style))
        data.append(cells)
        header_row = False
    ncols = len(data[0]) if data else 1
    colwidth = 6.3 * inch / ncols
    tbl = RLTable(data, colWidths=[colwidth] * ncols, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#5E17EB")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2EDE5")]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return tbl


story = []
for block in iter_block_items(d):
    if isinstance(block, Paragraph):
        story.append(para_to_flowable(block))
    elif isinstance(block, Table):
        story.append(table_to_flowable(block))
        story.append(Spacer(1, 10))

doc = SimpleDocTemplate(OUT, pagesize=LETTER,
                         leftMargin=0.9 * inch, rightMargin=0.9 * inch,
                         topMargin=0.8 * inch, bottomMargin=0.8 * inch)
doc.build(story)
print("OK ->", OUT, "| parrafos:", len(d.paragraphs), "| tablas:", len(d.tables))
