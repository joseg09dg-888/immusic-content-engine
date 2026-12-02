# -*- coding: utf-8 -*-
"""Split Sheet real de composicion para 'Cana Brava' (Mosco)."""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

VIOLETA = RGBColor(0x5E, 0x17, 0xEB)
NEGRO = RGBColor(0x00, 0x00, 0x00)
GRIS = RGBColor(0x22, 0x22, 0x22)
GRISFOOT = RGBColor(0x66, 0x66, 0x66)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
CREMA_HEX = "F2EDE5"
VIOLETA_HEX = "5E17EB"


def add(doc, text, font="Georgia", size=11, color=GRIS, bold=False, align=None, space_after=10, italic=False):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    r = p.add_run(text)
    r.font.name = font
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.bold = bold
    r.italic = italic
    p.paragraph_format.space_after = Pt(space_after)
    return p


def shade_cell(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def set_cell(cell, text, bold=False, color=NEGRO, size=9.5, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    if align:
        p.alignment = align
    r = p.add_run(text)
    r.font.name = "Georgia"
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.bold = bold


def build():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Georgia"
    style.font.size = Pt(11)

    add(doc, "IM MUSIC", "Bahnschrift", 15, VIOLETA, True, WD_ALIGN_PARAGRAPH.CENTER, 2)
    add(doc, "ACUERDO DE SPLIT DE COMPOSICIÓN", "Bahnschrift", 18, NEGRO, True, WD_ALIGN_PARAGRAPH.CENTER, 2)
    add(doc, '"CAÑA BRAVA" — MOSCO', "Bahnschrift", 14, VIOLETA, True, WD_ALIGN_PARAGRAPH.CENTER, 16)

    add(doc,
        "En la ciudad de Medellín, Colombia, a ____ de ________________ de 2026, los comparecientes abajo firmantes "
        "(en adelante, los “Coautores”), manifiestan su voluntad de suscribir el presente Acuerdo de Split de "
        "Composición (en adelante, el “Acuerdo”), a fin de regular la titularidad, porcentajes de participación y "
        "derechos derivados de la obra musical identificada más adelante, conforme a las siguientes declaraciones y cláusulas:",
        space_after=14)

    add(doc, "DECLARACIONES", "Bahnschrift", 13, VIOLETA, True, None, 6)
    for t in [
        "Los Coautores manifiestan bajo protesta de decir verdad que han participado creativamente en la elaboración "
        "de la obra musical descrita en el presente documento (la “Obra”).",
        "Cada Coautor declara que su aportación es original, proviene de su propio esfuerzo creativo y no infringe "
        "derechos de terceros.",
        "Los Coautores dejan constancia formal y legal del reparto de los derechos de autor y demás ingresos derivados "
        "de la Obra, reconociéndose mutuamente como co-titulares.",
    ]:
        add(doc, "•  " + t, space_after=8)

    add(doc, "1. IDENTIFICACIÓN DE LA OBRA", "Bahnschrift", 13, VIOLETA, True, None, 6)
    add(doc, "Título: “Caña Brava”", bold=True, space_after=2)
    add(doc, "Intérprete principal: Mosco", space_after=2)
    add(doc, "Producción instrumental (beat): CH The Producer", space_after=2)
    add(doc, "Duración calibrada: 02:30 min", space_after=2)
    add(doc, "Fecha de creación / sesión de composición: ____________________", space_after=2)
    add(doc, "Sello e inversionista del máster: IM Music", space_after=14)

    add(doc, "2. COAUTORES Y PORCENTAJES — PUBLISHING (DERECHOS EDITORIALES)", "Bahnschrift", 13, VIOLETA, True, None, 6)
    add(doc,
        "Los Coautores acuerdan que la suma total de participaciones en el Publishing de la Obra (letra, concepto y "
        "composición musical) será 100%, vinculante para regalías mecánicas, editoriales, ejecución pública, "
        "sincronizaciones (“sync”) y cualquier otro ingreso presente o futuro derivado de su explotación.",
        space_after=10)

    headers = ["N.º", "Nombre legal completo", "Contacto", "Rol en la Obra", "Sociedad de gestión", "Documento (CC)", "% Participación"]
    rows = [
        ["1", "IM Music (representada por José David Galvis Restrepo)", "joseg09.dg@gmail.com", "Compositor / Sello — concepto, dirección creativa y letra", "SAYCO (Colombia)", "1152445513", "35%"],
        ["2", "David Leonardo López Munera", "Tel. 304 6589274", "Compositor (letra y concepto)", "SAYCO (Colombia)", "1017218788", "35%"],
        ["3", "CH The Producer — PENDIENTE DE CONFIRMAR NOMBRE LEGAL Y CÉDULA", "Tel. 304 6589274 (línea de contacto inicial)",
         "Creación instrumental (beat)", "Por confirmar", "Por confirmar", "30% (provisional, sujeto a acuerdo)"],
    ]
    t1 = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for j, h in enumerate(headers):
        set_cell(t1.cell(0, j), h, bold=True, color=BLANCO, size=8.5)
        shade_cell(t1.cell(0, j), VIOLETA_HEX)
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            set_cell(t1.cell(i, j), val, size=8.5)
            if i % 2 == 0:
                shade_cell(t1.cell(i, j), CREMA_HEX)
    add(doc, "", space_after=8)
    add(doc,
        "Nota: la fila de CH The Producer queda consignada como provisional hasta su confirmación expresa por escrito. "
        "Mientras no firme, su participación y datos de identificación no son definitivos y deberán actualizarse en este "
        "mismo documento antes de su radicación ante sociedades de gestión colectiva.",
        "Georgia", 9, GRISFOOT, False, None, 16)

    add(doc, "3. CLÁUSULAS LEGALES PRINCIPALES", "Bahnschrift", 13, VIOLETA, True, None, 6)

    add(doc, "Originalidad y aportación", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Cada Coautor declara que su contribución a la Obra es original, no infringe derechos de terceros y está libre "
        "de cualquier gravamen o limitación que impida su explotación.",
        space_after=10)

    add(doc, "Reparto de ingresos", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Los porcentajes de la sección 2 determinan la participación de cada Coautor en regalías de autor (editoriales), "
        "regalías mecánicas, regalías por ejecución pública, regalías por sincronización (sync) y cualquier otro ingreso "
        "derivado de la explotación de la Obra. Cualquier modificación de este reparto requiere acuerdo por escrito "
        "firmado por todos los Coautores.",
        space_after=10)

    add(doc, "Explotación de la Obra", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Ninguna explotación comercial, cesión de derechos o licencia de la Obra podrá realizarse sin la aprobación "
        "unánime de los Coautores, salvo acuerdo en contrario. Los Coautores se comprometen a cooperar para el "
        "registro ante sociedades de gestión, editoriales, distribuidoras y metadata.",
        space_after=10)

    add(doc, "Modificación o retiro de coautoría", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Ningún Coautor podrá retirarse, modificar su porcentaje o alterar la distribución sin el consentimiento "
        "unánime y por escrito de los demás. La contribución realizada permanece como parte de la Obra, salvo acuerdo "
        "en contrario. Si un Coautor insiste en retirarse sin consenso, el retiro no tendrá efecto legal y el split "
        "permanecerá vigente.",
        space_after=10)

    add(doc, "Resolución de conflictos y jurisdicción", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Los Coautores acuerdan resolver cualquier conflicto de manera amistosa y de buena fe. De no ser posible, se "
        "someterán a las leyes aplicables de Colombia, y la jurisdicción y tribunales competentes se determinan en la "
        "ciudad de Medellín.",
        space_after=10)

    add(doc, "Derechos morales", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Cada Coautor mantiene sus derechos morales sobre la Obra, incluyendo reconocimiento de autoría, integridad de "
        "la obra y protección contra modificaciones que puedan afectar su reputación como autor.",
        space_after=10)

    add(doc, "Vigencia", bold=True, size=11, color=VIOLETA, space_after=4)
    add(doc,
        "Este Acuerdo entra en vigor a partir de la fecha de firma y permanecerá vigente mientras existan derechos de "
        "autor sobre la Obra.",
        space_after=18)

    add(doc, "4. ACEPTACIÓN Y FIRMAS", "Bahnschrift", 13, VIOLETA, True, None, 6)
    add(doc,
        "Con la firma del presente documento, cada Coautor reconoce haber leído, comprendido y aceptado todas las "
        "cláusulas del Acuerdo, incluyendo las disposiciones sobre retiro, modificaciones, explotación y distribución "
        "de ingresos. Cada Coautor firma en Medellín, a los ____ días del mes de ________________ de 2026.",
        space_after=14)

    t2 = doc.add_table(rows=4, cols=3)
    headers2 = ["N.º", "Nombre legal completo", "Firma"]
    for j, h in enumerate(headers2):
        set_cell(t2.cell(0, j), h, bold=True, color=BLANCO, size=9)
        shade_cell(t2.cell(0, j), VIOLETA_HEX)
    firmantes = [
        ["1", "IM Music / José David Galvis Restrepo — CC 1152445513", ""],
        ["2", "David Leonardo López Munera — CC 1017218788", ""],
        ["3", "CH The Producer — (pendiente confirmar nombre legal y CC)", ""],
    ]
    for i, row in enumerate(firmantes, start=1):
        for j, val in enumerate(row):
            set_cell(t2.cell(i, j), val, size=9)
            if i % 2 == 0:
                shade_cell(t2.cell(i, j), CREMA_HEX)

    add(doc, "", space_after=16)
    add(doc, "IM Music · Medellín, Colombia", "Georgia", 9, GRISFOOT, False, WD_ALIGN_PARAGRAPH.CENTER, 0)

    out_docx = "docs/sello_plan/legal_referencia/split_sheet_cana_brava_mosco.docx"
    doc.save(out_docx)
    print("Guardado:", out_docx)


if __name__ == "__main__":
    build()
