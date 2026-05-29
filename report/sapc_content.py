# -*- coding: utf-8 -*-
"""
Front matter (cover / abstract / TOC) for the SAPC reliability review, plus the
ORDER list that assembles the full document from the chapter modules.

Each block is a list of (kind, payload) tuples consumed by
build_sapc_review.render().
kinds: cover / h1 / h2 / h3 / p / eq / note / fig / tbl / ref / toc / pb
"""

# ===========================================================================
# 封面
# ===========================================================================
COVER = [
    ("cover", {
        "title": "叠层铝固态电容器（SAPC）\n可靠性研究综述",
        "subtitle": "失效模式、失效机理与可靠性建模的国内外研究现状与展望",
        "line1": "Reliability of Stacked Aluminum Polymer Solid Capacitors:",
        "line2": "A Comprehensive Review of Failure Modes, Mechanisms,\nReliability Modeling and Prognostics",
        "author": "（作者 / 学号 / 导师 待填）",
        "date": "2026 年 5 月",
    }),
    ("pb", None),
]

# ===========================================================================
# 摘要
# ===========================================================================
ABSTRACT = [
    ("h1", "摘要"),
    ("p", "叠层铝固态电容器（Stacked Aluminum Polymer Solid Capacitor，SAPC）以高纯蚀刻铝箔为阳极、"
          "阳极氧化形成的氧化铝（Al₂O₃）为介质、导电聚合物[聚（3,4-乙撑二氧噻吩），PEDOT 及其与聚苯乙烯磺酸的"
          "复合物 PEDOT:PSS 等]为固态阴极，并通过多枚阳极箔芯包沿厚度方向叠层并联、由引线框架引出并经环氧树脂"
          "模塑封装而成。相较于传统液态铝电解电容，SAPC 具有极低的等效串联电阻（ESR）、优异的高频特性、不存在"
          "电解液干涸失效、并多呈非燃爆的良性失效模式等突出优势，已广泛应用于服务器与数据中心电源、计算平台的"
          "电压调节模块（VRM）、新能源变流器、汽车电子与航天等高功率密度、高可靠性场合。然而，其固态导电聚合物"
          "阴极对湿气与高温较为敏感，在湿热、高温、电应力及热—电—机械多场耦合工况下会出现 ESR 上升、漏电流增大、"
          "电容量衰减乃至开路失效，制约了其在严苛环境下的进一步应用。"),
    ("p", "本文在系统检索国内外公开文献的基础上，对 SAPC 的可靠性研究现状进行了全面、深入的综述。首先剖析了 SAPC "
          "的器件结构、材料层序、制造工艺与工作原理，并从“颗粒金属”导电模型出发解释了导电聚合物的导电与老化机理；"
          "其次，系统梳理了 SAPC 的电气特性与失效判据，并分别从湿热环境、高温环境、电应力（直流偏压、纹波电流、"
          "浪涌与再流焊）、机械应力与多场耦合五个维度，深入评述了其失效模式与失效机理；随后，归纳了加速寿命试验"
          "理论与试验标准体系（JEDEC、IEC 60384-25/26、AEC-Q200 等）、寿命—应力模型（Arrhenius、Eyring、Peck、"
          "Weibull–Arrhenius、纹波电流寿命模型）、统计可靠性评估与失效物理（PoF）方法，并对状态监测与剩余寿命"
          "（RUL）预测、面向可靠性的设计与降额、典型应用场景的可靠性分析进行了专门论述。在此基础上，对比了国内外"
          "研究的差异，提炼出当前研究在多应力耦合机理、变工况寿命模型物理基础、小样本可靠性评估不确定性、在线"
          "监测特征提取与寿命预测等方面的八项关键空白，并系统展望了未来研究方向，为 SAPC 的高可靠性设计、寿命"
          "预测与预测性维护提供参考。"),
    ("p", "关键词：叠层铝固态电容器；导电聚合物（PEDOT）；失效模式与失效机理；等效串联电阻；加速寿命试验；"
          "可靠性建模；失效物理；状态监测；剩余寿命预测"),
    ("h2", "Abstract"),
    ("p", "The Stacked Aluminum Polymer Solid Capacitor (SAPC) uses an etched high-purity aluminum anode foil, an "
          "anodically grown aluminum-oxide (Al₂O₃) dielectric, and a solid conductive-polymer cathode "
          "(typically PEDOT or PEDOT:PSS), with multiple capacitor cores stacked in parallel through the "
          "thickness direction, led out by a lead frame and molded in an epoxy package. Compared with "
          "conventional wet aluminum electrolytic capacitors, SAPCs offer very low equivalent series resistance "
          "(ESR), excellent high-frequency behavior, freedom from electrolyte dry-out, and a generally benign "
          "(non-ignition) failure mode, and are now widely used in server and data-center power supplies, "
          "voltage-regulator modules, renewable-energy converters, automotive electronics and space systems. "
          "However, the moisture- and temperature-sensitive conductive-polymer cathode can degrade under humid, "
          "high-temperature, electrical and coupled thermo-electro-mechanical stresses, leading to ESR rise, "
          "leakage-current increase, capacitance loss and eventual open-circuit failure, which limits its use in "
          "harsh-environment, high-reliability applications."),
    ("p", "This paper provides a comprehensive and in-depth review of SAPC reliability research. It first analyzes "
          "the device structure, material stack, manufacturing process and operating principle, and explains the "
          "conduction and aging of the polymer cathode using a granular-metal model. It then reviews the "
          "electrical characteristics and failure criteria, and surveys failure modes and mechanisms under humid, "
          "high-temperature, electrical (DC bias, ripple current, surge and reflow), mechanical and "
          "multi-field-coupled conditions. Accelerated-life-test theory and standards (JEDEC, IEC 60384-25/26, "
          "AEC-Q200), life-stress models (Arrhenius, Eyring, Peck, Weibull–Arrhenius, ripple-current life "
          "models), statistical reliability assessment, physics-of-failure methods, condition monitoring and "
          "remaining-useful-life (RUL) prediction, design-for-reliability/derating, and application-level "
          "reliability analyses are then discussed. Finally, the differences between domestic and international "
          "research are compared, eight key research gaps are identified, and future directions are outlined to "
          "support reliability-oriented design, lifetime prediction and predictive maintenance of SAPCs."),
    ("p", "Keywords: stacked aluminum polymer capacitor; conductive polymer (PEDOT); failure modes and "
          "mechanisms; equivalent series resistance; accelerated life testing; reliability modeling; "
          "physics of failure; condition monitoring; remaining useful life prediction"),
    ("pb", None),
]

# ===========================================================================
# 目录
# ===========================================================================
TOC = [
    ("h1", "目录"),
    ("toc", None),
    ("pb", None),
]

# ===========================================================================
# 组装渲染顺序（章节定义在 sapc_part*.py 中）
# ===========================================================================
import sapc_part1 as P1
import sapc_part2 as P2
import sapc_part3 as P3
import sapc_part4 as P4
import sapc_part5 as P5
import sapc_refs as R

ORDER = [
    COVER, ABSTRACT, TOC,
    # 第一部分：结构、原理与电气特性
    P1.CH1, P1.CH2, P1.CH3,
    # 第二部分：失效模式与机理
    P2.CH4, P2.CH5, P2.CH6, P2.CH7,
    # 第三部分：可靠性评估方法与模型
    P3.CH8, P3.CH9, P3.CH10,
    # 第四部分：监测、设计与应用
    P4.CH11, P4.CH12, P4.CH13,
    # 第五部分：对比、展望与结论
    P5.CH14, P5.CH15, P5.CH16,
    # 参考文献与附录
    R.REFS,
    R.APP_A, R.APP_B, R.APP_C, R.APP_D,
]
