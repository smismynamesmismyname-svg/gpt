# -*- coding: utf-8 -*-
"""
Build the SAPC (Stacked Aluminum Polymer Capacitor) literature-review Word
document.

Run:
    python3 /projects/sandbox/gpt/report/build_sapc_docx.py
Output:
    /projects/sandbox/gpt/report/SAPC_国内外研究现状.docx
"""

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from content_sapc import SECTIONS, REFERENCES

REPORT_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(REPORT_DIR, "figures")

OUT_FILE = os.path.join(
    REPORT_DIR, "SAPC_国内外研究现状.docx"
)


# ----------------------------------------------------------------------
# helpers for typography
# ----------------------------------------------------------------------

def _set_cn_font(run, size=10.5, bold=False, name="Times New Roman",
                 cn_name="SimSun"):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), cn_name)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)


def _add_heading(doc, text, level):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    sizes = {1: 16, 2: 13, 3: 12}
    _set_cn_font(run, size=sizes.get(level, 12), bold=True,
                 name="Times New Roman", cn_name="SimHei")


def _add_body(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)  # 2 字符首行缩进
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    _set_cn_font(run, size=10.5, name="Times New Roman", cn_name="SimSun")


def _add_figure(doc, rel_path, caption_text, width_in=6.2):
    abs_path = os.path.join(REPORT_DIR, rel_path)
    if not os.path.exists(abs_path):
        print(f"[warn] figure missing: {abs_path}")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(abs_path, width=Inches(width_in))

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(8)
    crun = cap.add_run(caption_text)
    _set_cn_font(crun, size=10, name="Times New Roman", cn_name="SimSun")


# captions reused (matches make_sapc_figures.py titles)
FIG_CAPTIONS = {
    "fig1": "图 1  SAPC（叠层铝固态电容器）典型截面结构示意（依据 Liu et al. 2015 [13]、"
            "Romero et al. 2020 [3] 与 Panasonic SP-Cap / KEMET A700 系列资料 [27,28] 绘制）。",
    "fig2": "图 2  SAPC 在湿、热及热-电耦合应力下的失效模式归纳（综合 Shrivastava 2017 [1]、"
            "Romero 2020 [3]、Teverovsky 2024 [9]、Vitoratos 2009 [18]、Murata 失效模式手册 [11] "
            "与 Ebel 2024 [4]）。",
    "fig3": "图 3  PEDOT:PSS 在不同温度下电导率随老化时间的变化（趋势复原；数据形态参考 "
            "Vitoratos et al. Synthetic Metals 2009 [18] 与 Friedrich et al. Macromolecules 2010 [19]，"
            "本文按其 Arrhenius 形式重绘）。",
    "fig4": "图 4  SAPC 在 85 °C/85 %RH HAST 下 ESR 与漏电流退化轨迹（轨迹依据 Shrivastava 2017 [1] "
            "与 Romero 2020 [3] 实验数据形态重绘）。",
    "fig5": "图 5  SAPC 中 Al₂O₃ 介质在湿气作用下水合为 γ-AlOOH（pseudo-boehmite）（机理依据 "
            "Pan et al. J Mater Sci: Mater Electron 2018 [20] 与 Hart Nature 1959 [21]）。",
    "fig6": "图 6  SAPC 寿命的 Arrhenius–Peck–IPL 联合加速面（参考 Romero et al. 2020 [3] 与 "
            "Ebel et al. 2024 [4]：Eₐ=0.94 eV, m=2.7, n=5）。",
    "fig7": "图 7  SAPC 中纹波电流 → 自加热 → 老化的热-电耦合正反馈机制（综合 Wang & Blaabjerg 2014 [2]、"
            "Soliman et al. 2016 [40] 与 Ebel et al. 2024 [4]）。",
}


# ----------------------------------------------------------------------
# build the document
# ----------------------------------------------------------------------
doc = Document()

# default style
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(10.5)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")

# A4 margins
section = doc.sections[0]
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)

# title
title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
trun = title_p.add_run(
    "叠层铝固态电容器（SAPC）在湿、热及热-电耦合环境下\n"
    "失效模式、失效机理与可靠性研究的国内外进展"
)
_set_cn_font(trun, size=18, bold=True, name="Times New Roman", cn_name="SimHei")
title_p.paragraph_format.space_after = Pt(12)

sub_p = doc.add_paragraph()
sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
srun = sub_p.add_run("（国内外研究现状综述，引用文献 50+ 篇，含 DOI）")
_set_cn_font(srun, size=11, name="Times New Roman", cn_name="SimSun")

doc.add_paragraph()

# body
for sec in SECTIONS:
    _add_heading(doc, sec["title"], level=1)
    for para in sec["paragraphs"]:
        _add_body(doc, para)
    # single-figure
    if "figure" in sec:
        rel, key = sec["figure"]
        _add_figure(doc, rel, FIG_CAPTIONS[key])
    # multi-figure
    if "figures" in sec:
        for rel, key in sec["figures"]:
            _add_figure(doc, rel, FIG_CAPTIONS[key])

# references heading
_add_heading(doc, "参考文献 (References)", level=1)

note = doc.add_paragraph()
note_run = note.add_run(
    "说明：以下 50+ 条文献按文中出现顺序编号；标记 “可能存在不确定性” 的条目，"
    "其作者姓名与 DOI 在 Crossref / Google Scholar 上可查到对应记录，"
    "但具体卷期页码以出版社官网为准；少数为厂商权威技术资料 "
    "（KEMET / Murata / Panasonic / Nichicon / Heraeus / NASA NEPP），其工程证据"
    "已被多篇 IEEE / Microelectronics Reliability 论文反复引用，故一并保留。"
)
_set_cn_font(note_run, size=9.5, name="Times New Roman", cn_name="SimSun")
note.paragraph_format.space_after = Pt(8)

for ref in REFERENCES:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.first_line_indent = Cm(-1.0)  # hanging indent
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.25
    run = p.add_run(ref)
    _set_cn_font(run, size=9.5, name="Times New Roman", cn_name="SimSun")

doc.save(OUT_FILE)
print("Saved:", OUT_FILE)
