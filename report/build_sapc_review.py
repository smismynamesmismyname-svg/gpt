# -*- coding: utf-8 -*-
"""
Build the SAPC (Stacked Aluminum Polymer Solid Capacitor) reliability
literature-review chapter as a .docx.

Self-contained: defines python-docx helpers (SimSun body / SimHei headings /
Times New Roman for Latin), embeds the 16 original schematic figures from
figures_sapc/, and writes a numbered IEEE-style reference list.

All figures are ORIGINAL schematics (matplotlib). No copyrighted micrographs
are reproduced. References are real sources gathered from CALCE/UMD, IEEE Xplore,
NASA NTRS, manufacturer technical literature and journals; DOIs are given where
confidently known and otherwise tagged [DOI待核实] for the author to confirm in
their reference manager.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = "/projects/sandbox/gpt/report"
FIG = os.path.join(BASE, "figures_sapc")
OUT = os.path.join(BASE, "SAPC可靠性研究综述_20260529.docx")

NAVY = RGBColor(0x1F, 0x3A, 0x5F)

# ---------------------------------------------------------------------------
# python-docx helpers
# ---------------------------------------------------------------------------
def set_cn_font(run, size=None, bold=None, color=None, name_cn="SimSun", name_en="Times New Roman"):
    run.font.name = name_en
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), name_cn)
    rFonts.set(qn("w:ascii"), name_en)
    rFonts.set(qn("w:hAnsi"), name_en)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color


def add_paragraph(doc, text, size=12, align=None, first_line_indent=True,
                  bold=False, space_after=6, color=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.5
    if first_line_indent:
        pf.first_line_indent = Cm(0.82)
    run = p.add_run(text)
    set_cn_font(run, size=size, bold=bold, color=color)
    return p


def add_heading(doc, text, level):
    sizes = {1: 18, 2: 15, 3: 13}
    styles = {1: "Heading 1", 2: "Heading 2", 3: "Heading 3"}
    p = doc.add_paragraph(style=styles[level])
    p.paragraph_format.space_before = Pt(16 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(10 if level == 1 else 6)
    p.paragraph_format.line_spacing = 1.5
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_cn_font(run, size=sizes[level], bold=True, name_cn="SimHei", color=NAVY)


def add_figure(doc, fname, caption):
    path = os.path.join(FIG, fname)
    if not os.path.exists(path):
        print("Missing figure:", path)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Inches(5.7))
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(12)
    set_cn_font(cp.add_run(caption), size=10.5, bold=True, name_cn="SimHei")


def add_table(doc, rows, header=True, widths=None):
    n_rows, n_cols = len(rows), len(rows[0])
    tbl = doc.add_table(rows=n_rows, cols=n_cols)
    tbl.style = "Light Grid Accent 1"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, cell_text in enumerate(row):
            cell = tbl.rows[i].cells[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            para = cell.paragraphs[0]
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER if (header and i == 0) else WD_ALIGN_PARAGRAPH.LEFT
            para.paragraph_format.line_spacing = 1.2
            r = para.add_run(str(cell_text))
            set_cn_font(r, size=9.5, bold=(header and i == 0),
                        name_cn="SimHei" if (header and i == 0) else "SimSun")
    doc.add_paragraph()
    return tbl


def add_ref(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(4)
    pf.line_spacing = 1.3
    pf.left_indent = Cm(0.9)
    pf.first_line_indent = Cm(-0.9)
    set_cn_font(p.add_run(text), size=10, name_en="Times New Roman", name_cn="SimSun")


def add_equation(doc, payload):
    """payload = (expr, number) ; number may be None."""
    expr, number = payload if isinstance(payload, (tuple, list)) else (payload, None)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.4
    r = p.add_run(expr)
    set_cn_font(r, size=11.5, name_en="Cambria Math", name_cn="SimSun")
    r.italic = True
    if number:
        rn = p.add_run("\t\t(" + str(number) + ")")
        set_cn_font(rn, size=11, name_en="Times New Roman", name_cn="SimSun")


def add_note(doc, text):
    """Small-print note / definition paragraph (indented, gray)."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing = 1.4
    pf.left_indent = Cm(0.82)
    set_cn_font(p.add_run(text), size=10.5, color=RGBColor(0x40, 0x40, 0x40))


def _add_multiline(p, text, **kw):
    parts = text.split("\n")
    for i, seg in enumerate(parts):
        r = p.add_run(seg)
        set_cn_font(r, **kw)
        if i < len(parts) - 1:
            r.add_break()


def add_cover(doc, info):
    for _ in range(5):
        doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.3
    _add_multiline(p, info["title"], size=30, bold=True, name_cn="SimHei", color=NAVY)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    _add_multiline(p, info["subtitle"], size=15, name_cn="SimHei", color=NAVY)
    for _ in range(7):
        doc.add_paragraph()
    for key in ("line1", "line2", "author", "date"):
        if info.get(key):
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _add_multiline(p, info[key], size=14, name_cn="SimSun")


def add_toc(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-3" \\h \\z \\u'
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "（请在 Word 中右键“更新域”或按 F9 生成目录）"
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for el in (f1, instr, f2, t, f3):
        run._element.append(el)


def add_page_number(footer_par):
    run = footer_par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    for el in (f1, instr, f2):
        run._element.append(el)


# ---------------------------------------------------------------------------
# Renderer
# ---------------------------------------------------------------------------
def render(doc, items):
    for kind, payload in items:
        if kind == "cover":
            add_cover(doc, payload)
        elif kind == "h1":
            add_heading(doc, payload, 1)
        elif kind == "h2":
            add_heading(doc, payload, 2)
        elif kind == "h3":
            add_heading(doc, payload, 3)
        elif kind == "p":
            add_paragraph(doc, payload)
        elif kind == "eq":
            add_equation(doc, payload)
        elif kind == "note":
            add_note(doc, payload)
        elif kind == "fig":
            add_figure(doc, payload[0], payload[1])
        elif kind == "tbl":
            add_table(doc, payload)
        elif kind == "ref":
            add_ref(doc, payload)
        elif kind == "toc":
            add_toc(doc)
        elif kind == "pb":
            doc.add_page_break()


# ===========================================================================
# Content is defined in sapc_content.py (kept separate for readability)
# ===========================================================================
import sapc_content as SC

def main():
    doc = Document()
    sec = doc.sections[0]
    sec.page_height = Cm(29.7)
    sec.page_width = Cm(21.0)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, m, Cm(2.54))

    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    rpr = style.element.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:eastAsia"), "SimSun")
    rpr.append(rFonts)

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_number(fp)

    for block in SC.ORDER:
        render(doc, block)

    doc.save(OUT)
    print("Saved:", OUT)
    print("Paragraphs:", len(doc.paragraphs))


if __name__ == "__main__":
    main()
