# -*- coding: utf-8 -*-
"""装配 Word 文档：解析轻量标记的内容文件，生成规范中文学术 .docx。
标记语法（每行）：
  #1 ... / #2 ... / #3 ... / #4 ...   多级标题
  @FIG|figkey|图X-Y 图题|来源标注     插入居中图片+图题
  @TAB|tabkey                          插入预定义表格
  @EVAL|文字                           “评述”样式段落
  @PB                                  分页符
  @REFLIST                             在此处输出参考文献表
  其余非空行                            正文段落
  正文中 [R:key] 按出现顺序替换为上标编号 [n]
"""
import os, re
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from refs import REFS

BASE = os.path.dirname(__file__)
FIGDIR = os.path.join(BASE, "figures")

CN_BODY = "宋体"
CN_HEAD = "黑体"
EN_FONT = "Times New Roman"

# ---------------- 字体/样式工具 ----------------
def set_run_font(run, cn=CN_BODY, en=EN_FONT, size=12, bold=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = en
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts"); rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), en)
    rFonts.set(qn("w:hAnsi"), en)
    rFonts.set(qn("w:eastAsia"), cn)
    if color:
        run.font.color.rgb = RGBColor(*color)

def add_body(doc, text, size=12, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
             line=1.5, space_after=4, runs=None):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line
    pf.space_after = Pt(space_after)
    if indent:
        pf.first_line_indent = Pt(size*2)
    if runs is None:
        runs = parse_inline(text)
    for seg, sup in runs:
        r = p.add_run(seg)
        set_run_font(r, size=size)
        if sup:
            r.font.superscript = True
    return p

# 行内：把 [R:key] 转上标编号；其余原样
REF_ORDER = []
REF_NUM = {}
def cite_number(key):
    if key not in REF_NUM:
        REF_ORDER.append(key)
        REF_NUM[key] = len(REF_ORDER)
    return REF_NUM[key]

def parse_inline(text):
    """返回 [(segment, is_superscript), ...]"""
    out = []
    pos = 0
    for m in re.finditer(r"\[R:([a-zA-Z0-9_,\s]+)\]", text):
        if m.start() > pos:
            out.append((text[pos:m.start()], False))
        keys = [k.strip() for k in m.group(1).split(",") if k.strip()]
        nums = []
        for k in keys:
            if k in REFS:
                nums.append(cite_number(k))
            else:
                nums.append("?")
        # 连续编号合并显示；IEEE 在文中为基线方括号编号（非上标）
        out.append(("[" + ",".join(str(n) for n in nums) + "]", False))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], False))
    return out

def add_heading(doc, text, level):
    sizes = {1: 16, 2: 14, 3: 13, 4: 12}
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(10 if level<=2 else 6)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    pf.keep_with_next = True
    if level == 1:
        pf.page_break_before = True
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn=CN_HEAD, size=sizes.get(level,12), bold=True)
    return p

def add_figure(doc, figkey, caption, source):
    path = os.path.join(FIGDIR, figkey if figkey.endswith(".png") else figkey + ".png")
    if not os.path.exists(path):
        # 容错：尝试匹配前缀
        cands = [f for f in os.listdir(FIGDIR) if f.startswith(figkey)]
        if cands:
            path = os.path.join(FIGDIR, cands[0])
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    try:
        run.add_picture(path, width=Inches(5.7))
    except Exception as e:
        rr = p.add_run(f"[缺图:{figkey}]"); set_run_font(rr, size=10)
    cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(8)
    if source:
        full = caption + ("　" + source if ("（" in source or "(" in source) else f"（{source}）")
    else:
        full = caption
    r = cap.add_run(full); set_run_font(r, cn=CN_BODY, size=10.5, bold=True)
    return cap

# ---------------- 表格 ----------------
def _style_cell(cell, text, size=9, bold=False, header=False, align="center"):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = {"center": WD_ALIGN_PARAGRAPH.CENTER,
                   "left": WD_ALIGN_PARAGRAPH.LEFT}[align]
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
    for i, line in enumerate(text.split("\n")):
        if i: p.add_run().add_break()
        r = p.add_run(line); set_run_font(r, size=size, bold=bold or header)
    if header:
        shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "D9E2F3")
        cell._tc.get_or_add_tcPr().append(shd)

def add_table(doc, title, headers, rows, source="作者自绘", colsize=9, widths=None):
    # 表题（表上方居中）
    cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(6); cap.paragraph_format.space_after = Pt(2)
    r = cap.add_run(title); set_run_font(r, size=10.5, bold=True)
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        _style_cell(hdr[i], h, size=colsize, header=True)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            _style_cell(cells[i], v, size=colsize, align="left" if i==len(headers)-1 and len(v)>14 else "center")
    if widths:
        for r_ in t.rows:
            for i, w in enumerate(widths):
                r_.cells[i].width = Cm(w)
    note = doc.add_paragraph(); note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    note.paragraph_format.space_after = Pt(8)
    rr = note.add_run(f"（{source}）"); set_run_font(rr, size=9)
    return t

# 预定义表格
TABLES = {}

def define_tables():
    TABLES["tab2_1"] = dict(
        title="表2-1  五类电容器结构与材料体系对比",
        headers=["类别", "阳极/正极", "介质", "阴极/负极", "结构形态", "关键特征"],
        rows=[
            ["液态铝电解", "腐蚀铝箔", "Al₂O₃(阳极氧化)", "液态电解液(真实阴极)+阴极箔", "卷绕", "高比容、自修复强、易干涸"],
            ["SAPC(聚合物铝)", "腐蚀铝箔", "Al₂O₃(阳极氧化)", "PEDOT 导电聚合物(固态)", "叠层", "低ESR、无干涸、去掺杂瓶颈"],
            ["MLCC(BME)", "Ni 内电极", "BaTiO₃ 陶瓷", "Ni 内电极", "共烧叠层", "高频优、无极性、脆裂风险"],
            ["金属化薄膜", "蒸镀金属化层", "聚丙烯(PP)等", "蒸镀金属化层", "卷绕/叠层", "低损耗、耐压高、可自愈"],
            ["固体钽", "多孔Ta烧结块", "Ta₂O₅(阳极氧化)", "MnO₂ 或 PEDOT", "块体", "高体积比容、耐久、点燃风险"],
        ],
        source="作者自绘，综合公开器件物理资料",
        widths=[2.0, 2.0, 2.2, 2.6, 1.8, 3.2],
    )
    TABLES["tab3_1"] = dict(
        title="表3-1  五类电容器主要失效模式与典型判据对比",
        headers=["类别", "主导失效模式", "次要模式", "常见失效判据(示意)"],
        rows=[
            ["液态铝电解", "ESR上升、容量衰减(电解液干涸)", "开路、防爆阀开启", "ΔC/C≤-20%; ESR≥(2~3)×初值"],
            ["SAPC", "ESR上升、容量衰减、开路", "漏流增大、击穿、分层", "ΔC/C≤-20%; ESR≥2×初值; LC超限"],
            ["MLCC(BME)", "机械/热致开裂、绝缘电阻下降", "短路、闪络", "IR下降>1~2量级; 出现短路"],
            ["金属化薄膜", "容量衰减(自愈累积/腐蚀)", "击穿、端面接触退化", "ΔC/C≤-3%~-5%; tanδ超限"],
            ["固体钽", "漏流增大、击穿短路", "点燃/烧毁(MnO₂)", "LC超限; 短路; 燃烧"],
        ],
        source="作者自绘；判据数值为代表性示意，具体以相应标准/厂商规范为准（待核实）",
        widths=[2.0, 3.4, 2.6, 3.6],
    )
    TABLES["tab4_1"] = dict(
        title="表4-1  五类电容器核心失效机理与激活能等参数对比（代表性示意值，待核实）",
        headers=["类别", "核心退化机理", "加速主因子", "激活能 Ea(示意)", "寿命/加速模型"],
        rows=[
            ["液态铝电解", "电解液挥发/干涸、氧化膜退化", "温度、纹波电流(自发热)", "≈0.6~1.2 eV", "Arrhenius+“10°C法则”/电流"],
            ["SAPC", "PEDOT去掺杂/热氧化、氧化膜水合、分层", "温度、湿度、偏压", "≈0.8~1.4 eV", "Arrhenius+湿度/电压加速"],
            ["MLCC(BME)", "氧空位迁移、晶界势垒退化", "电压、温度", "≈1.0~1.5 eV", "Prokopowicz-Vaskas (V-T)"],
            ["金属化薄膜", "金属化层电化学腐蚀、自愈损耗", "电场、温度、湿度", "≈0.9~1.4 eV", "电场-温度幂律/Eyring"],
            ["固体钽", "Ta₂O₅缺陷场致退化、(MnO₂)放热", "电压、温度、浪涌", "≈1.0~1.3 eV", "电压加速+浪涌降额"],
        ],
        source="作者自绘；Ea 与模型为代表性范围示意，须以具体器件实测/文献为准（待核实）",
        widths=[1.8, 3.4, 2.4, 2.0, 3.0],
    )
    TABLES["tab5_1"] = dict(
        title="表5-1  三模块研究在国内外（按论文语言界定）进展对照",
        headers=["模块", "外文文献(国外)总体态势", "中文文献(国内)总体态势", "差距与互补"],
        rows=[
            ["器件结构与材料", "PEDOT 体系奠基性工作、工艺迭代与厂商量产领先", "工艺跟进快、量产能力强、原创材料体系待加强", "原创性/前沿表征待补，制造与应用规模具优势"],
            ["失效模式", "失效模式谱系统、标准化与可靠性数据积累充分", "案例分析丰富、系统化失效模式谱与判据标准待完善", "标准与数据库共享待加强"],
            ["失效机理", "去掺杂/水合/迁移机理与原位表征深入", "机理研究增长快、多物理场耦合定量与原位手段待深化", "耦合定量建模与原位表征为共同前沿"],
        ],
        source="作者自绘；为定性研判，非文献计量统计（待核实）",
        widths=[2.0, 3.6, 3.6, 3.0],
    )

    # ---- 第3章扩展：失效模式参数表 ----
    TABLES["tab3_2"] = dict(
        title="表3-2  SAPC 各失效模式的表征量、主导应力与典型判据",
        headers=["失效模式", "主要表征量", "主导应力", "物理来源", "典型判据(示意)"],
        rows=[
            ["容量衰减", "ΔC/C, C(f)", "温度、湿度", "阴极有效覆盖↓、氧化膜水合增厚", "ΔC/C ≤ -20%"],
            ["ESR 上升", "ESR(f,T), tanδ", "温度、湿度、偏压", "PEDOT 去掺杂/热氧化、界面接触退化", "ESR ≥ 2×初值"],
            ["漏电流增大", "LC(t,T,V)", "湿度、偏压、温度", "氧化膜缺陷/水合、不充分自绝缘", "LC 超规定上限"],
            ["开路", "C 骤失、Z→∞", "温度循环、机械", "阴极大面积绝缘化、界面分层断路", "容量丧失/阻抗发散"],
            ["击穿/短路", "Z→0、LC突增", "偏压、湿度、强场", "介质本征/热/电化学击穿", "出现短路"],
            ["机械/封装(分层)", "ESR 跳变、声扫缺陷", "温度循环、回流", "CTE 失配界面应力、裂纹扩展", "ESR 跳变/开路"],
        ],
        source="作者自绘；判据为代表性示意，须以相应标准/厂商规范为准（待核实）",
        widths=[2.0, 2.4, 2.4, 3.6, 2.6],
    )
    TABLES["tab3_3"] = dict(
        title="表3-3  五类电容器失效模式考核的加速应力与典型试验条件（代表性示意）",
        headers=["类别", "高温寿命", "湿热(THB/HAST)", "温度循环", "其他关键试验"],
        rows=[
            ["液态铝电解", "额定温度通电寿命(如105/125℃)", "85℃/85%RH 偏置", "-40~+105℃", "纹波电流耐久、浪涌/反压"],
            ["SAPC", "高温通电寿命(如125℃)", "85℃/85%RH 偏置", "-55~+125℃ 循环", "回流耐受、ESR/容量监测"],
            ["MLCC(BME)", "高温负荷(如125/150℃)", "HAST(130℃/85%RH)", "热冲击", "弯曲强度、绝缘电阻/HALT"],
            ["金属化薄膜", "高温负荷", "湿热负荷", "温度循环", "自愈/耐压、tanδ"],
            ["固体钽", "高温负荷(如125℃)", "湿热负荷", "热冲击", "浪涌电流分级、降额"],
        ],
        source="作者自绘；条件为代表性示意，具体以 IEC 60384/JEDEC 等及厂商规范为准（待核实）",
        widths=[1.8, 3.0, 2.8, 2.4, 3.0],
    )

    # ---- 第4章扩展：机理与加速模型参数表 ----
    TABLES["tab4_2"] = dict(
        title="表4-2  SAPC 各失效机理的物理化学过程、特征参数与表征手段",
        headers=["失效机理", "关键过程/反应(示意)", "特征参数", "主要表征手段"],
        rows=[
            ["PEDOT 去掺杂/热氧化", "PEDOT⁺·A⁻ + e⁻ → PEDOT⁰ + A⁻；链氧化断共轭", "Ea, 电导率σ, 掺杂度", "EIS、Raman/FTIR、XPS、四探针"],
            ["氧化膜水合", "Al₂O₃ + H₂O → 2 AlOOH → Al(OH)₃", "膜厚 d, LC, 击穿场强", "SEM/TEM、EDS、C-V"],
            ["电化学迁移(ECM)", "阳极 Ag→Ag⁺+e⁻；阴极 Ag⁺+e⁻→Ag(枝晶)", "枝晶生长率, 临界湿度", "光/电镜、离子色谱"],
            ["介质击穿", "本征(雪崩)/热(失控)/电化学(场致迁移)", "击穿场强, β(Weibull)", "破坏性击穿、SEM"],
            ["界面分层/裂纹", "CTE 失配应力→裂纹扩展(断裂力学)", "能量释放率 G, 韧性", "SAM、X 射线、切片金相"],
        ],
        source="作者自绘；反应式为机理示意，化学计量与具体路径以一次文献为准（待核实）",
        widths=[2.6, 4.0, 2.6, 3.0],
    )
    TABLES["tab4_3"] = dict(
        title="表4-3  常用加速寿命模型的数学形式与参数物理含义（代表性，待核实）",
        headers=["模型", "数学形式(示意)", "加速因子", "参数物理含义"],
        rows=[
            ["Arrhenius(温度)", "k = A·exp(-Ea/kBT)", "AF=exp[(Ea/kB)(1/Tu-1/Ts)]", "Ea: 退化能垒(eV)，机理指纹"],
            ["Peck(湿度)", "TTF ∝ RH^(-n)·exp(Ea/kBT)", "AF=(RHs/RHu)^n·exp[...]", "n: 湿度指数(约2~3)"],
            ["电压/电场", "TTF ∝ V^(-m) 或 exp(-γE)", "AF=(Vs/Vu)^m", "m,γ: 电压/场加速度敏感度"],
            ["Eyring(多应力)", "TTF=A·T^a·exp(Ea/kBT)·f(V,RH)", "各因子相乘", "统一温-湿-电耦合"],
            ["Prokopowicz-Vaskas", "t1/t2=(V2/V1)^n·exp[(Ea/kB)(1/T1-1/T2)]", "电压幂律×Arrhenius", "MLCC 寿命，n≈3"],
        ],
        source="作者自绘；参数取值为代表性示意，必须由具体器件实测拟合（待核实）",
        widths=[2.4, 4.2, 3.0, 2.6],
    )
    TABLES["tab4_4"] = dict(
        title="表4-4  五类电容器“机理—主导加速因子—模型”对应",
        headers=["类别", "核心机理", "主导加速因子", "首选寿命模型"],
        rows=[
            ["液态铝电解", "电解液干涸+氧化膜退化", "温度、纹波电流", "Arrhenius+10℃法则+电流修正"],
            ["SAPC", "去掺杂/热氧化+水合+分层", "温度、湿度、偏压(耦合)", "Arrhenius×Peck×电压(Eyring)"],
            ["MLCC(BME)", "氧空位迁移、晶界退化", "电压、温度", "Prokopowicz-Vaskas"],
            ["金属化薄膜", "自愈损耗+电化学腐蚀", "电场、温度、湿度", "电场-温度幂律/Eyring"],
            ["固体钽", "Ta₂O₅缺陷场致退化+(MnO₂)放热", "电压、温度、浪涌", "电压加速+浪涌降额"],
        ],
        source="作者自绘；为机理—模型对应的归纳示意（待核实）",
        widths=[1.8, 3.4, 2.6, 4.0],
    )

# ---------------- 参考文献表 ----------------
def add_reflist(doc):
    add_heading(doc, "参考文献", 1)
    note = ("说明：本表参考文献采用 IEEE 格式，按正文出现先后统一编号（文中以基线方括号 [n] 标注），"
            "并按论文语言分列“中文文献”与“外文文献”两组以区分国内外。标注“待核实/示例”的条目为来源类别或占位，"
            "其精确作者、年份、卷期、页码、DOI 须据 IEEE Xplore / ScienceDirect / Web of Science / "
            "CNKI / 万方等数据库回填；本综述不杜撰任何文献信息。")
    p = add_body(doc, note, size=10.5, indent=True)
    used = [(k, REF_NUM[k]) for k in REF_ORDER]
    cn = [(k, n) for k, n in used if REFS.get(k, {}).get("lang") == "cn"]
    en = [(k, n) for k, n in used if REFS.get(k, {}).get("lang") == "en"]

    def emit(title, items):
        hp = doc.add_paragraph()
        hp.paragraph_format.space_before = Pt(8); hp.paragraph_format.space_after = Pt(4)
        r = hp.add_run(title); set_run_font(r, cn=CN_HEAD, size=12, bold=True)
        for k, n in items:
            entry = REFS[k]["text"]
            tag = "" if REFS[k].get("verified") else "  〔待核实/示例〕"
            par = doc.add_paragraph()
            pf = par.paragraph_format
            pf.line_spacing = 1.3; pf.space_after = Pt(3)
            pf.left_indent = Pt(24); pf.first_line_indent = Pt(-24)  # 悬挂缩进
            r1 = par.add_run(f"[{n}] "); set_run_font(r1, size=10.5)
            r2 = par.add_run(entry); set_run_font(r2, size=10.5)
            if tag:
                r3 = par.add_run(tag); set_run_font(r3, size=9, color=(192,0,0))
    emit("一、外文文献", en)
    emit("二、中文文献", cn)

# ---------------- 评述段 ----------------
def add_eval(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = 1.5; pf.space_before = Pt(4); pf.space_after = Pt(6)
    pf.left_indent = Pt(12); pf.first_line_indent = Pt(24)
    # 左侧竖线底纹近似：加边框
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), "F2F2F2")
    pPr.append(shd)
    r0 = p.add_run("【评述】"); set_run_font(r0, cn=CN_HEAD, size=11, bold=True, color=(192,0,0))
    for seg, sup in parse_inline(text):
        r = p.add_run(seg); set_run_font(r, size=11)
        if sup: r.font.superscript = True
    return p

# ---------------- 文档级设置 ----------------
def setup_document(doc):
    sec = doc.sections[0]
    sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
    sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(3.0); sec.right_margin = Cm(2.5)
    # 默认样式字体
    st = doc.styles["Normal"]
    st.font.name = EN_FONT; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), CN_BODY)
    # 页脚页码
    footer = sec.footer
    fp = footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2)
    set_run_font(run, size=9)

def add_cover(doc):
    for _ in range(3): doc.add_paragraph()
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("第2章  国内外研究现状"); set_run_font(r, cn=CN_HEAD, size=22, bold=True)
    s = doc.add_paragraph(); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
    s.paragraph_format.space_before = Pt(10)
    r = s.add_run("——以叠层铝固态电容器（SAPC，导电聚合物 PEDOT 阴极）为主线，\n兼及四类主流电容器的器件—失效模式—失效机理对照")
    set_run_font(r, cn=CN_HEAD, size=14, bold=False)
    for _ in range(2): doc.add_paragraph()
    note = doc.add_paragraph(); note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rr = note.add_run("（文献综述章节 · IEEE 参考文献格式 · 图件均为作者自绘示意，数据图为示意数据）")
    set_run_font(rr, size=10.5, color=(96,96,96))

# ---------------- 解析与构建 ----------------
def build(content_paths, out_path):
    define_tables()
    doc = Document()
    setup_document(doc)
    add_cover(doc)
    lines = []
    for cp in content_paths:
        with open(cp, encoding="utf-8") as f:
            lines.extend(f.read().split("\n"))
    i = 0
    for raw in lines:
        line = raw.rstrip("\n")
        s = line.strip()
        if not s:
            continue
        if s.startswith("@FIG|"):
            parts = s.split("|")
            figkey = parts[1].strip()
            caption = parts[2].strip() if len(parts) > 2 else figkey
            source = parts[3].strip() if len(parts) > 3 else ""
            add_figure(doc, figkey, caption, source)
        elif s.startswith("@TAB|"):
            key = s.split("|")[1].strip()
            if key in TABLES:
                t = TABLES[key]
                add_table(doc, t["title"], t["headers"], t["rows"], t.get("source","作者自绘"),
                          widths=t.get("widths"))
        elif s.startswith("@EVAL|"):
            add_eval(doc, s[len("@EVAL|"):].strip())
        elif s == "@PB":
            doc.add_page_break()
        elif s == "@REFLIST":
            add_reflist(doc)
        elif re.match(r"^#[1-4]\s", s):
            lvl = int(s[1]); add_heading(doc, s[3:].strip(), lvl)
        else:
            add_body(doc, s)
    doc.save(out_path)
    return out_path, len(REF_ORDER)

if __name__ == "__main__":
    import glob
    cps = sorted(glob.glob(os.path.join(BASE, "content", "ch*.txt")))
    out = os.path.join(BASE, "SAPC_国内外研究现状.docx")
    path, nref = build(cps, out)
    print("SAVED", path, "refs:", nref)
