# -*- coding: utf-8 -*-
"""
Estimate the rendered page count of a .docx by walking the document body in
order and accumulating element heights against an A4 text-area height.

Heuristic (calibrated for SimSun 12pt body, 1.5 line spacing, A4, 2.54cm margins):
  - paragraph height = n_lines * line_height + space_before + space_after
  - n_lines from effective character units (CJK=1.0, ASCII=0.5) / chars_per_line
  - inline images: displayed height = width_pt * (img_h/img_w), width capped to text width
  - tables: sum of estimated row heights
  - explicit page breaks and "Heading 1" (chapter) starts begin a new page
"""
import sys
from docx import Document
from docx.shared import Pt, Emu
from docx.oxml.ns import qn
from PIL import Image
import io

CM = 28.3465  # pt per cm
PAGE_H = 29.7 * CM
MARGIN = 2.54 * CM
TEXT_H = PAGE_H - 2 * MARGIN          # ~697 pt
TEXT_W = (21.0 - 2 * 2.54) * CM       # ~451 pt

def char_units(text):
    u = 0.0
    for ch in text:
        if ord(ch) > 0x2E80:   # CJK / fullwidth
            u += 1.0
        else:
            u += 0.5
    return u

def run_font_size(p):
    # find a representative font size in pt
    for r in p.runs:
        if r.font.size is not None:
            return r.font.size.pt
    sty = p.style
    try:
        if sty is not None and sty.font.size is not None:
            return sty.font.size.pt
    except Exception:
        pass
    return 12.0

def para_height(p):
    pf = p.paragraph_format
    size = run_font_size(p)
    ls = pf.line_spacing if pf.line_spacing else 1.5
    # line_spacing as multiple
    if ls and ls > 3:   # given in pt (rare)
        line_h = float(ls)
    else:
        line_h = size * 1.16 * (ls if ls else 1.5)
    text = p.text
    style_name = (p.style.name if p.style is not None else "") or ""
    cpl = TEXT_W / (size * 1.0)        # chars per line (CJK width ~ size)
    indent = 0.0
    if pf.first_line_indent:
        indent = pf.first_line_indent.pt if pf.first_line_indent.pt else 0
    units = char_units(text)
    if units <= 0:
        n_lines = 1
    else:
        eff_cpl = max(cpl - (indent / size if indent > 0 else 0), 1)
        n_lines = max(1, int(units / cpl) + (1 if units % cpl else 0))
    sb = pf.space_before.pt if pf.space_before else 0
    sa = pf.space_after.pt if pf.space_after else 6
    # headings get extra
    return n_lines * line_h + sb + sa

def img_height_in_para(p, doc):
    # find inline images, return total displayed height
    h = 0.0
    blips = p._element.findall('.//' + qn('a:blip'))
    if not blips:
        return 0.0
    # get extents
    exts = p._element.findall('.//' + qn('wp:extent'))
    for ext in exts:
        cx = int(ext.get('cx'))
        cy = int(ext.get('cy'))
        w_pt = Emu(cx).pt
        h_pt = Emu(cy).pt
        if w_pt > TEXT_W:
            h_pt *= TEXT_W / w_pt
            w_pt = TEXT_W
        h += h_pt
    return h

def table_height(tbl):
    total = 0.0
    for row in tbl.rows:
        max_lines = 1
        for cell in row.cells:
            txt = cell.text
            units = char_units(txt)
            # cell width unknown; assume ~ TEXT_W / ncols
            ncols = len(row.cells)
            cpl = (TEXT_W / ncols) / 9.5
            lines = max(1, int(units / cpl) + (1 if units % cpl else 0))
            max_lines = max(max_lines, lines)
        total += max_lines * (9.5 * 1.25) + 4   # row padding
    return total + 8

def estimate(path):
    doc = Document(path)
    body = doc.element.body
    # map elements
    from docx.text.paragraph import Paragraph
    from docx.table import Table
    pages = 1
    used = 0.0
    def newpage():
        nonlocal pages, used
        pages += 1
        used = 0.0
    def add(h):
        nonlocal pages, used
        if used + h > TEXT_H:
            newpage()
        used += h

    for child in body.iterchildren():
        if child.tag == qn('w:p'):
            p = Paragraph(child, doc)
            # page break?
            if child.findall('.//' + qn('w:br')):
                brs = child.findall('.//' + qn('w:br'))
                if any(br.get(qn('w:type')) == 'page' for br in brs):
                    newpage()
            # rendered page break property
            if child.findall('.//' + qn('w:lastRenderedPageBreak')):
                pass
            style_name = (p.style.name if p.style is not None else "") or ""
            if style_name == "Heading 1":
                # chapter starts: our build uses page breaks before, so don't double count
                pass
            ih = img_height_in_para(p, doc)
            if ih > 0:
                add(ih + 6)
            else:
                add(para_height(p))
        elif child.tag == qn('w:tbl'):
            tbl = Table(child, doc)
            add(table_height(tbl))
        elif child.tag == qn('w:sectPr'):
            pass
    return pages

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "SAPC可靠性研究综述_20260529.docx"
    print(f"Estimated pages for {path}: {estimate(path)}")
