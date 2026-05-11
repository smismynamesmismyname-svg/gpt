"""
Assemble the final .docx report from content*.py modules.
"""
import os, sys
sys.path.insert(0, "/projects/sandbox/gpt/report")

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import content  as C1
import content2 as C2
import content3 as C3
import content4 as C4

OUT = "/projects/sandbox/gpt/report/电容器失效模式失效机理与可靠性建模_学术报告.docx"

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def set_cn_font(run, size=None, bold=None, color=None, name_cn="SimSun", name_en="Times New Roman"):
    run.font.name = name_en
    r = run._element
    rPr = r.get_or_add_rPr()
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

def add_paragraph(doc, text, size=10.5, align=None, first_line_indent=True,
                  bold=False, space_after=6, color=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.4
    if first_line_indent:
        pf.first_line_indent = Cm(0.74)   # 2 chars
    run = p.add_run(text)
    set_cn_font(run, size=size, bold=bold, color=color)
    return p

def add_heading(doc, text, level):
    sizes = {1: 18, 2: 14, 3: 12}
    styles = {1: "Heading 1", 2: "Heading 2", 3: "Heading 3"}
    p = doc.add_paragraph(style=styles[level])
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after  = Pt(10 if level == 1 else 6)
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_cn_font(run, size=sizes[level], bold=True, name_cn="SimHei",
                color=RGBColor(0x1F, 0x3A, 0x5F))

def add_figure(doc, path, caption):
    if not os.path.exists(path):
        print("Missing figure:", path)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    run.add_picture(path, width=Inches(5.6))
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(10)
    crun = cp.add_run(caption)
    set_cn_font(crun, size=10, bold=True, name_cn="SimHei")

def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)
    run = p.add_run(text)
    set_cn_font(run, size=11, name_en="Cambria Math", name_cn="SimSun")
    run.italic = True

def add_table(doc, rows):
    n_rows, n_cols = len(rows), len(rows[0])
    tbl = doc.add_table(rows=n_rows, cols=n_cols)
    tbl.style = "Light Grid Accent 1"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, cell_text in enumerate(row):
            cell = tbl.rows[i].cells[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cell.paragraphs[0].add_run(str(cell_text))
            set_cn_font(r, size=9.5, bold=(i == 0),
                        name_cn="SimHei" if i == 0 else "SimSun")
    # shrink default empty paragraph that docx adds in each cell
    doc.add_paragraph()
    return tbl

def add_page_break(doc):
    doc.add_page_break()

def add_ref(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.first_line_indent = Cm(-0.8)
    run = p.add_run(text)
    set_cn_font(run, size=10, name_en="Times New Roman", name_cn="SimSun")

def add_cover(doc, info):
    # Empty paragraphs for vertical spacing
    for _ in range(6):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(info["title"])
    set_cn_font(run, size=32, bold=True, name_cn="SimHei",
                color=RGBColor(0x1F, 0x3A, 0x5F))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(info["subtitle"])
    set_cn_font(run, size=16, bold=False, name_en="Times New Roman",
                color=RGBColor(0x1F, 0x3A, 0x5F))

    for _ in range(10):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(info["author"])
    set_cn_font(run, size=16, bold=True, name_cn="SimHei")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(info["date"])
    set_cn_font(run, size=14, name_cn="SimSun")

def add_toc(doc):
    # Simple placeholder TOC (Word can regenerate by pressing F9)
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")

    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'

    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")

    fldChar3 = OxmlElement("w:t")
    fldChar3.text = "（请在 Word 中按 F9 更新目录）"
    set_cn = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:eastAsia"), "SimSun")
    set_cn.append(rFonts)

    fldChar4 = OxmlElement("w:fldChar")
    fldChar4.set(qn("w:fldCharType"), "end")

    r_el = run._element
    r_el.append(fldChar1)
    r_el.append(instrText)
    r_el.append(fldChar2)
    r_el.append(fldChar3)
    r_el.append(fldChar4)

# ---------------------------------------------------------------------------
# Document set up
# ---------------------------------------------------------------------------
doc = Document()

# Page size & margins (A4)
sec = doc.sections[0]
sec.page_height = Cm(29.7)
sec.page_width  = Cm(21.0)
sec.top_margin = Cm(2.5)
sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.5)
sec.right_margin = Cm(2.5)

# Default style
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(10.5)
rpr = style.element.get_or_add_rPr()
rFonts = OxmlElement("w:rFonts")
rFonts.set(qn("w:eastAsia"), "SimSun")
rpr.append(rFonts)

# Page numbering in footer
from docx.oxml import OxmlElement as OE
def add_page_number(footer_par):
    run = footer_par.add_run()
    fldChar1 = OE("w:fldChar"); fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OE("w:instrText"); instrText.set(qn("xml:space"), "preserve"); instrText.text = "PAGE"
    fldChar2 = OE("w:fldChar"); fldChar2.set(qn("w:fldCharType"), "end")
    for el in (fldChar1, instrText, fldChar2):
        run._element.append(el)
footer = sec.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_page_number(fp)

# ---------------------------------------------------------------------------
# Render content list
# ---------------------------------------------------------------------------
def render(items):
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
        elif kind == "fig":
            path, caption = payload
            add_figure(doc, path, caption)
        elif kind == "tbl":
            add_table(doc, payload)
        elif kind == "ref":
            add_ref(doc, payload)
        elif kind == "toc":
            add_toc(doc)
        elif kind == "pb":
            add_page_break(doc)

# order: cover -> abstract -> toc -> chapters -> refs
# Inject CH3/4/5/6/8 extensions right before their page-break
def inject_before_pb(chapter, extra):
    if chapter and chapter[-1][0] == "pb":
        return chapter[:-1] + extra + [chapter[-1]]
    return chapter + extra

C1_CH3_full = inject_before_pb(C1.CH3, C4.CH3_EXT)
C2_CH4_full = inject_before_pb(C2.CH4, C4.CH4_EXT)
C2_CH5_full = inject_before_pb(C2.CH5, C4.CH5_EXT)
C2_CH6_full = inject_before_pb(C2.CH6, C4.CH6_EXT)
C2_CH8_full = inject_before_pb(C2.CH8, C4.CH8_EXT)

order = [
    C1.COVER, C1.ABSTRACT, C1.TOC,
    C1.CH1, C1.CH2, C1_CH3_full,
    C2_CH4_full, C2_CH5_full, C2_CH6_full, C2.CH7, C2_CH8_full,
    C3.CH9, C3.CH10, C3.CH11, C3.CH12, C3.CH13, C3.CH14,
    C3.REFS,
    C4.APP, C4.APP_B, C4.APP_C,
]
for blk in order:
    render(blk)

doc.save(OUT)
print("Saved:", OUT)
print("Approximate paragraph count:", len(doc.paragraphs))
