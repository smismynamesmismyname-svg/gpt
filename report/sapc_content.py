# -*- coding: utf-8 -*-
"""
Content for the SAPC reliability literature-review chapter.
Each block is a list of (kind, payload) tuples consumed by build_sapc_review.render().
kinds: cover / h1 / h2 / h3 / p / fig / tbl / ref / toc / pb
"""

# ===========================================================================
# 封面
# ===========================================================================
COVER = [
    ("cover", {
        "title": "叠层铝固态电容器（SAPC）\n可靠性研究综述",
        "subtitle": "失效模式、失效机理与可靠性建模的国内外研究现状",
        "line1": "Reliability of Stacked Aluminum Polymer Solid Capacitors:",
        "line2": "A Review of Failure Modes, Mechanisms and Reliability Modeling",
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
    ("p", "叠层铝固态电容器（Stacked Aluminum Polymer Solid Capacitor，SAPC）以蚀刻铝箔为阳极、"
          "阳极氧化形成的氧化铝（Al₂O₃）为介质、导电聚合物[聚（3,4-乙撑二氧噻吩），PEDOT 等]为固态阴极，"
          "并通过多枚芯包叠层并联封装而成。相较于传统液态铝电解电容，SAPC 具有极低的等效串联电阻（ESR）、"
          "优异的高频特性、不存在电解液干涸失效等突出优势，已广泛应用于服务器电源、新能源变流器、"
          "汽车电子等高功率密度场合。然而，其固态导电聚合物阴极对湿气与高温敏感，在湿热、高温及热-电-机械"
          "多场耦合工况下会出现 ESR 上升、漏电流增大乃至开路失效，制约了其在高可靠性领域的进一步应用。"
          "本文系统综述了 SAPC 的器件结构与工作原理，分别从湿热环境、高温环境、热电耦合三类典型工况梳理了其"
          "失效模式与失效机理，归纳了加速寿命试验标准、寿命—应力模型、统计可靠性评估与失效物理（PoF）方法，"
          "并对状态监测与剩余寿命预测的研究进展进行了评述。在此基础上，提炼出当前研究在多应力耦合机理、变工况"
          "寿命模型物理基础、小样本可靠性评估不确定性、在线监测特征提取等方面的关键空白，并指出了未来的研究方向，"
          "为 SAPC 的高可靠性设计与寿命预测提供参考。"),
    ("p", "关键词：叠层铝固态电容器；导电聚合物；失效机理；加速寿命试验；可靠性建模；剩余寿命预测"),
    ("h2", "Abstract"),
    ("p", "The Stacked Aluminum Polymer Solid Capacitor (SAPC) uses an etched aluminum foil anode, an "
          "anodically grown aluminum-oxide (Al₂O₃) dielectric, and a solid conductive-polymer cathode "
          "(typically PEDOT), with multiple capacitor cores stacked in parallel within a molded package. "
          "Compared with conventional wet aluminum electrolytic capacitors, SAPCs offer very low equivalent "
          "series resistance (ESR), excellent high-frequency behavior, and freedom from electrolyte dry-out, "
          "and are now widely used in server power supplies, renewable-energy converters and automotive "
          "electronics. However, the moisture- and temperature-sensitive conductive-polymer cathode can "
          "degrade under humid, high-temperature and coupled thermo-electro-mechanical stresses, leading to "
          "ESR rise, leakage-current increase and eventual open-circuit failure, which limits its use in "
          "high-reliability applications. This paper reviews the structure and operating principle of SAPCs; "
          "summarizes failure modes and mechanisms under humid, high-temperature and coupled-field conditions; "
          "and surveys accelerated-life-test standards, life-stress models, statistical reliability assessment, "
          "physics-of-failure methods, and condition-monitoring / remaining-useful-life prediction. Key research "
          "gaps and future directions are identified to support reliability-oriented design and lifetime "
          "prediction of SAPCs."),
    ("p", "Keywords: stacked aluminum polymer capacitor; conductive polymer; failure mechanism; "
          "accelerated life testing; reliability modeling; remaining useful life prediction"),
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
# 第 1 章 引言
# ===========================================================================
CH1 = [
    ("h1", "第 1 章  引言"),
    ("h2", "1.1  研究背景与意义"),
    ("p", "电容器是电力电子系统中数量最多、分布最广的无源元件之一，承担着滤波、储能、去耦、缓冲等关键功能。"
          "大量现场统计与可靠性研究表明，电容器是变流器中故障率最高的元件类别之一，其退化与失效往往直接决定"
          "整机的寿命与可用性[1][5]。因此，准确理解电容器的失效模式、揭示其失效机理并建立可信的可靠性模型，"
          "对提升电力电子装备的可靠性具有重要意义。"),
    ("p", "在各类电容器中，铝电解电容因单位体积容量大、性价比高而被长期使用，但传统液态铝电解电容存在 ESR 较高、"
          "高频性能差、电解液随时间挥发导致容量衰减与寿命受限等固有缺陷。为克服上述不足，业界发展出以导电聚合物"
          "替代液态电解液作为阴极的固态铝电解电容；进一步将多枚阳极箔芯包叠层并联封装，即形成叠层铝固态电容器"
          "（SAPC）。该结构在保持高容量的同时获得了极低 ESR 与优异的纹波电流承受能力，已成为服务器主板、"
          "高密度直流电源、新能源变流器与汽车电子等场合的关键元件[6][12]。"),
    ("p", "然而，SAPC 的核心——导电聚合物阴极——对环境湿气与高温较为敏感。研究表明，PEDOT 等导电聚合物在湿热"
          "环境下会发生去掺杂、溶胀与界面分层，在高温下会发生热氧化降解，导致电导率下降、ESR 上升与漏电流增大[2][3][11]。"
          "在实际服役中，电、热、湿与机械应力往往同时存在并相互耦合，使失效行为更为复杂。由于 SAPC 是相对较新的"
          "器件类型，其在严苛环境与多应力耦合条件下的失效机理与寿命模型尚未形成统一认识，制约了其在高可靠性领域的"
          "推广。系统梳理 SAPC 可靠性研究现状、辨识关键科学问题，对推动其工程应用具有现实意义。"),

    ("h2", "1.2  术语与研究对象界定"),
    ("p", "为避免概念混淆，本文对相关术语作如下界定：（1）固态铝电解电容（Polymer Aluminum Electrolytic "
          "Capacitor）指以导电聚合物为固态阴极、Al₂O₃ 为介质的铝电解电容；（2）叠层铝固态电容器（SAPC）特指其中"
          "采用多枚阳极箔芯包叠层并联、引线框架引出并经环氧树脂模塑封装的片式结构，对应英文文献中的 "
          "“stacked / multilayer polymer aluminum electrolytic capacitor”[3][25][26]；（3）混合（Hybrid）"
          "聚合物铝电解电容指同时含固态导电聚合物与少量液态电解液者，不在本文核心讨论范围，但在机理对比时予以引用。"
          "本文以 SAPC 为研究对象，重点关注其失效模式、失效机理与可靠性建模。"),

    ("h2", "1.3  文献来源与方法说明"),
    ("p", "本综述的文献检索覆盖 Web of Science（SCI/SCIE）、Scopus、IEEE Xplore、美国马里兰大学先进寿命周期"
          "工程中心（CALCE）公开成果、NASA 电子元器件与封装（NEPP）技术报告库（NTRS），以及主要厂商（Murata、"
          "KEMET、Panasonic、Nichicon 等）的技术文献，并辅以材料科学领域关于 PEDOT 降解机理的研究。检索关键词包括"
          "“stacked / multilayer polymer aluminum capacitor”“conductive polymer capacitor reliability”"
          "“PEDOT degradation”“ESR / leakage current failure”等。"),
    ("p", "需要说明的是：本文正文中的全部插图均为作者基于公开文献所述机理自行绘制的示意图（matplotlib），"
          "未直接复制任何受版权保护的 SEM/TEM/XPS 显微照片；正文相应位置以文字说明了可提供实测显微/能谱证据的"
          "原始文献，供读者按图索骥并自行申请授权后插入。参考文献中的 DOI 已尽量给出，对暂未逐条联机核验者标注"
          "“[DOI待核实]”，建议在投稿前于 Google Scholar / 出版社官网逐条复核（详见附录 B）。"),

    ("h2", "1.4  本文组织结构"),
    ("p", "全文按“结构与原理—失效模式与机理—可靠性评估—趋势展望”的逻辑组织。第 2 章介绍 SAPC 的器件结构、"
          "材料层序与工作原理；第 3、4、5 章分别从湿热、高温、热电耦合三类典型工况评述其失效模式与机理；"
          "第 6 章综述加速寿命试验、寿命—应力模型、统计可靠性评估与失效物理方法，以及状态监测与剩余寿命预测；"
          "第 7 章汇总研究空白并展望未来方向。各章末均给出批判性述评，并将所识别的研究空白与后续章节及未来工作"
          "建立映射（见图 16）。"),
    ("pb", None),
]

# ===========================================================================
# 第 2 章 器件结构与工作原理
# ===========================================================================
CH2 = [
    ("h1", "第 2 章  SAPC 器件结构与工作原理"),
    ("h2", "2.1  SAPC 在电容器家族中的定位"),
    ("p", "按介质与阴极体系，电容器可分为陶瓷（MLCC）、薄膜、电解（铝/钽）与超级电容等大类。铝电解电容又依阴极"
          "形态分为液态（湿式）、混合与全固态聚合物三类（图 1）。SAPC 属于全固态聚合物铝电解电容中采用叠层结构者，"
          "兼具铝电解的高容量与导电聚合物阴极的低 ESR 特性，在容量—ESR—频率特性的综合权衡中占据独特位置[6]。"),
    ("fig", ("fig01_sapc_family.png", "图 1  SAPC 在电容器家族中的定位（自绘示意图）")),
    ("p", "总体而言，MLCC 具有最低的 ESR/阻抗但单体容量有限且存在容量随直流偏压衰减（DC-bias）问题；液态铝电解"
          "容量大但 ESR 高、寿命受电解液挥发限制；SAPC 则在二者之间提供了“较大容量 + 低 ESR + 无干涸”的折中，"
          "尤其适合需要低阻抗、大纹波电流的去耦与滤波场合[6][12]。"),

    ("h2", "2.2  叠层结构与制造工艺"),
    ("p", "SAPC 的典型结构如图 2 所示：以多枚带阳极氧化介质层并填充导电聚合物的铝箔芯包沿厚度方向叠层、并联，"
          "经石墨层与银浆引出阴极，配合阳极/阴极引线框架后由环氧树脂模塑封装。叠层并联可在有限体积内提高总容量并"
          "进一步降低 ESR/ESL，是 SAPC 区别于单芯片式固态电容的关键。近年的专利文献还提出以铆接、堆叠固定等方式"
          "提升多芯包结构的一致性与可靠性[25][26]。"),
    ("fig", ("fig02_sapc_structure.png", "图 2  SAPC 叠层结构与芯包叠层方式（自绘示意图）")),

    ("h2", "2.3  单芯包材料层序与电容形成"),
    ("p", "单枚芯包的截面层序如图 3 所示。高纯铝箔经电化学蚀刻形成大量微孔/隧道以增大比表面积，再经阳极氧化在其"
          "表面生成致密的 Al₂O₃ 介质层，其厚度近似正比于化成电压（约数十纳米）。随后通过原位聚合或预聚合分散液浸渍"
          "将导电聚合物（PEDOT 或 PEDOT:PSS）填充进多孔结构，作为真正的阴极取代液态电解液，最后以石墨层与银浆完成"
          "阴极引出。其电容量近似为平行板电容公式 C = εε₀A/d，其中 A 为有效比表面积、d 为介质厚度。"),
    ("fig", ("fig03_core_cross_section.png", "图 3  SAPC 单芯包截面与材料层序（自绘示意图）")),
    ("p", "由此可见，SAPC 的两项核心可靠性要素分别是：作为介质的 Al₂O₃ 氧化膜的完整性，以及作为阴极的导电聚合物的"
          "电导率稳定性。前者决定漏电流与耐压，后者决定 ESR。任何使氧化膜受损或使聚合物电导率下降的物理化学过程，"
          "都将表现为器件性能的退化[2][3]。"),

    ("h2", "2.4  等效电路与低 ESR 特性"),
    ("p", "SAPC 可用 ESR、等效串联电感（ESL）、电容 C 与并联漏电阻 R_leak 构成的等效电路描述（图 4a）。由于导电"
          "聚合物阴极的电导率远高于液态电解液，SAPC 的 ESR 可低至毫欧量级，使其阻抗—频率曲线的谷点更低、"
          "高频段阻抗更小（图 4b），从而具备优异的去耦与纹波电流处理能力[6][12]。这一优势也意味着 ESR 是 SAPC 最"
          "敏感、最具诊断价值的健康指标：聚合物老化引起的 ESR 上升，往往先于电容量的明显变化而出现。"),
    ("fig", ("fig04_equivalent_impedance.png", "图 4  SAPC 等效电路及其低 ESR 优势（自绘示意图）")),

    ("h2", "2.5  导电聚合物阴极的导电与老化机理"),
    ("p", "PEDOT 等导电聚合物的电导通常以“颗粒金属（granular metal）”模型描述：富 PEDOT 的导电晶粒被绝缘性较强的"
          "区域（如富 PSS 壳层）包围，载流子在晶粒间以隧穿/跳跃方式输运（图 5a）。Vitoratos 等的研究指出，老化过程"
          "中导电晶粒收缩、晶间势垒升高，宏观表现为电导率随时间下降（图 5b），且这一过程符合热激活规律[9][16]。"
          "湿气与氧的侵入会加速去掺杂（PSS⁻ 反离子与载流子减少）与晶粒间距增大，是 SAPC 在湿热/高温下 ESR 上升的"
          "微观根源。"),
    ("fig", ("fig05_pedot_granular.png", "图 5  导电聚合物（PEDOT）颗粒金属导电模型与老化机理（自绘示意图，机理参考文献 [9][16]）")),

    ("h2", "2.6  小结与研究现状评述"),
    ("p", "本章梳理了 SAPC 的结构、材料与工作原理，可见其性能优势与可靠性短板均源于同一要素——固态导电聚合物阴极。"
          "现有结构与原理层面的研究已较为成熟，但从可靠性角度看仍存在评述要点：其一，多数机理研究针对单枚芯包或薄膜"
          "样品，叠层结构带来的芯包间一致性、并联均流、层间热—机械相互作用等“结构级”可靠性问题研究相对薄弱；其二，"
          "导电聚合物的电导率—环境（温度、湿度、氧分压）—时间之间的定量关系，尚缺乏可直接嵌入器件寿命模型的统一表达。"
          "这两点构成了后续各章讨论失效机理与寿命建模的物理基础。"),
    ("pb", None),
]


# ===========================================================================
# 第 3 章 湿热环境下的失效研究
# ===========================================================================
CH3 = [
    ("h1", "第 3 章  湿热环境下的失效研究"),
    ("h2", "3.1  问题的提出"),
    ("p", "SAPC 的固态导电聚合物阴极虽消除了电解液干涸问题，却引入了对湿气的敏感性。PEDOT:PSS 含有亲水的 PSS 组分，"
          "在高湿环境中易吸湿、溶胀并发生去掺杂，从而损害其导电网络[5][11][16]。厂商应用指南普遍提示不宜在高温高湿"
          "环境长期使用固态聚合物铝电解电容[6]。因此，湿热环境是 SAPC 可靠性研究中最受关注的工况之一。"),

    ("h2", "3.2  失效模式：ESR 上升与漏电流升高"),
    ("p", "CALCE/UMD 研究团队对两家厂商的 PEDOT 基固态铝电解电容开展了 85 ℃/85 %RH 的温湿度偏置试验，发现两种主导"
          "失效模式：等效串联电阻（ESR）升高与漏电流（LC）增大，而电容量在试验过程中保持相对稳定；并报道了一种此前"
          "文献未充分描述、导致漏电流升高的新失效机制[2]。这一发现具有代表性：与液态铝电解电容以容量衰减为主导不同，"
          "SAPC 在湿热下的失效更多表现为 ESR 与漏电流的劣化，电容量相对稳定（因聚合物不挥发）。"),
    ("p", "针对叠层（多芯包）结构，CALCE 进一步在 85 ℃/85 %RH 与 110 ℃/85 %RH（额定电压偏置）两种条件下对多枚"
          "叠层固态铝电解电容进行寿命试验，记录失效时间并建立了将温度效应与失效时间关联的寿命模型，是目前少数直接"
          "面向 SAPC（多层结构）湿热可靠性的系统性工作[3]。"),
    ("fig", ("fig06_humid_mechanism.png", "图 6  SAPC 湿热环境（85 ℃/85 %RH）失效机理示意（自绘，机理参考 [3][7][11]）")),

    ("h2", "3.3  失效机理：去掺杂、界面分层与界面退化"),
    ("p", "湿热失效的物理化学链条大致如图 6：湿气沿封装界面、引线根部渗入芯包，使 PEDOT 发生去掺杂与溶胀；同时"
          "热—机械与电场应力诱发的界面分层（delamination）破坏了聚合物与氧化膜/石墨层之间的电接触。KEMET 的研究"
          "明确指出，这种由热机械与电压应力诱发的分层是导电聚合物电容在高湿下电导退化的主要原因[11]。其后果是聚合物"
          "网络与界面接触电阻同时升高，宏观表现为 ESR 上升；而氧化膜在湿气与偏压作用下的局部退化、以及聚合物侧的"
          "电化学过程，则导致漏电流异常升高[2][11]。"),
    ("p", "在材料层面，PEDOT 的稳定性与其反离子/掺杂体系密切相关。PEDOT:PSS 中 PSS 的强酸性会侵蚀界面、降低器件"
          "稳定性[10]；提高 PEDOT 自身电导率与稳定性的掺杂/后处理策略亦被广泛研究[29]。对显微/化学证据感兴趣的读者，"
          "可参考相关研究中报道的 SEM 界面分层形貌与 XPS 去掺杂分析[11][16]（本文不复制其受版权保护的原图，"
          "仅以图 6 给出机理示意）。"),

    ("h2", "3.4  退化规律与试验观测"),
    ("p", "在 85 ℃/85 %RH 下，SAPC 的 ESR 与漏电流通常随试验时间呈先缓后陡的上升趋势，而电容量基本保持稳定，"
          "其典型退化趋势如图 7 所示。以 ESR 增至初值 2 倍、或漏电流超出规格作为参数失效判据，可获得失效时间分布，"
          "进而用于寿命建模[2][3]。CALCE 还提出了缩短试验时间的快速评估方法，通过提高温湿度应力加速聚合物退化以"
          "在数周内获得可外推的退化数据[18]；封装几何对湿气驱动退化的影响也被专门研究，提示封装结构与密封质量是"
          "SAPC 湿热可靠性的重要设计变量[17]。"),
    ("fig", ("fig07_humid_degradation.png", "图 7  SAPC 湿热试验中 ESR 与漏电流的典型退化趋势（自绘示意，趋势依据 [3][7]）")),

    ("h2", "3.5  述评与研究空白（G1）"),
    ("p", "综合来看，湿热环境下 SAPC 以 ESR 上升与漏电流升高为主导失效模式，机理涉及聚合物去掺杂、界面分层与氧化膜"
          "局部退化，已有较为一致的定性认识，且 CALCE 等给出了面向多层结构的寿命试验与模型[2][3][11]。但仍存在明显"
          "空白：（1）现有机理多停留在定性层面，缺乏将“湿气吸附量—去掺杂程度—电导率/ESR 变化”定量关联的微观—宏观"
          "贯通模型；（2）封装界面分层的萌生与扩展受热机械应力、偏压与材料体系共同影响，其与湿气输运的耦合尚缺乏"
          "可预测的定量描述；（3）不同厂商、不同聚合物体系（PEDOT vs PEDOT:PSS、不同反离子）的湿热敏感性差异显著，"
          "结论的可移植性有限。上述构成研究空白 G1，对应本文后续对机理建模与封装设计的关注（见图 16）。"),
    ("pb", None),
]

# ===========================================================================
# 第 4 章 高温环境下的失效研究
# ===========================================================================
CH4 = [
    ("h1", "第 4 章  高温环境下的失效研究"),
    ("h2", "4.1  问题的提出"),
    ("p", "即便在干燥环境中，高温本身亦会使导电聚合物发生热氧化降解。厂商技术资料明确指出，导电聚合物在高温环境下"
          "会发生降解，使电容量偏离规格并最终走向开路（开路模式），对应器件寿命终止[6]。对于工作于变流器、汽车机舱"
          "等高温场合的 SAPC，高温老化是决定其使用寿命的核心因素之一。"),

    ("h2", "4.2  微观与化学机理：热氧化与晶粒收缩"),
    ("p", "导电聚合物的高温退化主要源于热氧化过程：氧气在高温下与聚合物主链/掺杂体系发生反应，使载流子浓度下降、"
          "导电晶粒收缩、晶间势垒升高，宏观电阻率随老化时间近似呈指数增长（图 8a）[9][13]。Vitoratos 等基于颗粒金属"
          "模型解释了 PEDOT:PSS 电导率随时间下降的行为，并指出其符合热激活的跳跃输运规律[9]；针对固态钽聚合物电容的"
          "高温储存研究亦表明，导电聚合物的热氧化使电阻率随老化时间指数上升，并可用 Weibull–Arrhenius 模型估计退化"
          "激活能与使用温度下的失效时间[13]。这些结论对以相同 PEDOT 体系为阴极的 SAPC 具有重要的机理借鉴价值。"),
    ("fig", ("fig08_thermal_oxidation.png", "图 8  SAPC 高温热氧老化的速率特性与 Arrhenius 行为（自绘示意，机理参考 [9][13]）")),
    ("p", "在化学表征层面，已有研究采用 XPS 跟踪 PEDOT 在热/氧作用下的化学态变化、采用 SEM/TEM 观察聚合物形貌与"
          "界面演变[9][16]。需要强调，聚合物体系（原位聚合 PEDOT vs 预聚合分散液、不同分子量 PSS 壳层）对热稳定性"
          "影响显著，富 PEDOT 核—富 PSS 壳结构与高分子量 PSS 掺杂被认为有利于提升热稳定性[16]。"),

    ("h2", "4.3  电学性能退化：ESR 与电容量"),
    ("p", "在高温寿命试验中，SAPC 通常表现为 ESR 先行上升、电容量随后缓慢衰减的退化轨迹（图 9）。这与湿热工况一致："
          "ESR 由聚合物电导率主导，对老化最敏感；电容量则在介质层稳定的前提下变化较小，直至聚合物网络严重退化乃至"
          "局部脱接才出现明显下降甚至开路[6][13]。因此，工程上常以 ESR 增至初值 2 倍作为高温寿命终点的判据之一。"),
    ("fig", ("fig09_esr_c_hightemp.png", "图 9  SAPC 高温老化中 ESR 上升先于电容衰减的退化轨迹（自绘示意）")),

    ("h2", "4.4  述评与研究空白（G2）"),
    ("p", "高温失效的机理（热氧化—晶粒收缩—电导率下降—ESR 上升）已较为清晰，且 Arrhenius/Weibull–Arrhenius 框架"
          "可较好地描述其速率与寿命[9][13]。然而存在的空白包括：（1）热氧化退化的活化能高度依赖具体聚合物体系与"
          "氧分压/封装气密性，文献报道值分散，缺乏面向 SAPC 实际封装的标准化活化能数据库；（2）多数热稳定性研究"
          "针对自由薄膜或钽聚合物电容，叠层铝固态结构中聚合物处于多孔氧化膜限域空间内，其热氧化动力学是否一致尚待"
          "验证；（3）高温下氧化膜自身的退化/再化成与聚合物退化的相对贡献，缺乏解耦研究。上述构成研究空白 G2，"
          "提示需要面向 SAPC 实体器件、解耦介质与阴极贡献的高温老化建模（见图 16）。"),
    ("pb", None),
]

# ===========================================================================
# 第 5 章 热电耦合场景下的失效研究
# ===========================================================================
CH5 = [
    ("h1", "第 5 章  热电耦合场景下的失效研究"),
    ("h2", "5.1  多场耦合的来源"),
    ("p", "实际服役中，SAPC 同时承受电应力（纹波电流、直流偏压）、热应力（环境温度 + 自发热）与机械应力"
          "（CTE 失配、振动），且三者相互耦合（图 10）。纹波电流流过 ESR 产生 I²·ESR 自发热，使芯包温度升高；"
          "温升加速聚合物热氧化使 ESR 进一步上升，又反过来加剧自发热，形成正反馈；同时材料间热膨胀系数（CTE）"
          "失配在温度循环中引入界面应力，诱发分层并增大接触电阻。这种热—电—机械的强耦合，是 SAPC 在复杂工况下"
          "失效行为难以用单应力模型描述的根本原因[1][5][12]。"),
    ("fig", ("fig10_coupled_fields.png", "图 10  SAPC 热-电-机械多场耦合失效示意（自绘示意图）")),

    ("h2", "5.2  自发热—ESR 正反馈与热失控风险"),
    ("p", "由于 SAPC 常工作于大纹波电流场合，自发热不可忽略。局部 ESR 升高会造成局部温升升高，进而加速该处聚合物"
          "老化、使局部 ESR 继续升高，形成“ESR↑→温升↑→老化↑→ESR↑”的正反馈回路，在极端情况下存在热失控与开路"
          "失效风险[6]。这要求寿命评估不能仅用恒定环境温度，而应考虑由纹波电流与 ESR 演化共同决定的实际热点温度。"
          "然而，将自发热—ESR 演化耦合进寿命模型的工作仍较为缺乏。"),

    ("h2", "5.3  机械应力：CTE 失配、分层与振动"),
    ("p", "铝箔、Al₂O₃、导电聚合物、石墨/银浆、引线框架与环氧封装之间存在显著的 CTE 差异，温度循环（如 −40↔125 ℃）"
          "会在层间反复产生剪切应力，逐步导致界面分层与微裂纹，使接触电阻上升[11]。此外，SAPC 在汽车等场合还承受"
          "振动与机械冲击。KEMET 指出固态聚合物铝电容因固态阴极而具有较好的抗振性能[12]，但叠层结构中各芯包与"
          "引线框架的连接可靠性、以及振动—温度循环联合作用下的疲劳行为，仍是值得关注的薄弱环节。"),

    ("h2", "5.4  述评与研究空白（G3）"),
    ("p", "热电耦合是 SAPC 区别于简单单应力场景的关键，也是其工程失效的主要来源。但当前研究存在显著空白："
          "（1）多场耦合多停留在定性描述与等效电路层面，缺乏将电—热—机械三场在芯包尺度耦合求解的多物理场模型；"
          "（2）自发热与 ESR 退化的正反馈尚未被纳入主流寿命模型，导致在大纹波电流工况下寿命预测可能偏乐观；"
          "（3）叠层结构的层间应力分布与分层演化、以及振动与温度循环的联合加速效应，缺乏系统的试验与仿真数据。"
          "上述构成研究空白 G3，指向面向 SAPC 的多物理场耦合建模与多应力联合加速试验（见图 16）。"),
    ("pb", None),
]


# ===========================================================================
# 第 6 章 可靠性评估方法与模型
# ===========================================================================
CH6 = [
    ("h1", "第 6 章  可靠性评估方法与模型"),
    ("h2", "6.1  加速寿命试验标准与应力剖面"),
    ("p", "由于 SAPC 在正常工况下的失效时间可达数千至数万小时，直接试验难以承受。加速寿命试验（ALT）通过施加高于"
          "使用条件的温度、湿度、电压等应力，使失效在可接受时间内发生，再借助寿命—应力模型外推回使用条件。常用应力"
          "剖面与对应标准如图 11 所示：温湿度偏置（THB，双 85，JESD22-A101）、高温工作寿命（HTOL，JESD22-A108）"
          "与温度循环（JESD22-A104）[21][22][23]。针对聚合物铝电解电容，CALCE 在 85/85 与 110/85 等条件下开展了"
          "系统试验[3][18]。"),
    ("fig", ("fig11_alt_profiles.png", "图 11  SAPC 常用加速寿命试验应力剖面与对应标准（自绘示意图）")),

    ("h2", "6.2  寿命—应力模型"),
    ("p", "寿命—应力模型用于将加速条件下的寿命外推到使用条件。常用模型包括：（1）Arrhenius 模型，描述温度对热激活"
          "退化的影响，工程上常简化为“每升高约 10 ℃ 寿命减半”的经验法则；（2）Eyring 模型，可同时纳入温度与其他"
          "应力；（3）Peck 模型（温度—湿度），广泛用于湿热失效的寿命外推[24]。三类模型的对比如图 12。CALCE 针对"
          "多层固态铝电解电容建立了关联温度与失效时间的寿命模型[3]，对固态钽聚合物电容则采用 Weibull–Arrhenius "
          "模型估计退化激活能并外推使用温度下的失效时间[13]。"),
    ("fig", ("fig12_life_models.png", "图 12  SAPC 寿命-应力模型对比：Arrhenius / Peck(T-H) / Eyring（自绘示意图）")),

    ("h2", "6.3  统计分布与威布尔评估"),
    ("p", "失效时间的统计分布通常采用威布尔（Weibull）或对数正态分布描述。通过在不同应力水平下拟合 Weibull 分布的"
          "形状参数 β 与尺度参数 η，可获得特征寿命、B10 寿命与失效率（FIT）等可靠性指标（图 13）。值得注意的是，"
          "对于固态聚合物电容，传统用于 MnO₂ 钽电容的 Weibull 分级（grading）方法常常失效，KEMET 为此提出了针对"
          "聚合物钽电容的新可靠性评估策略[14]，提示 SAPC 的统计评估方法亦需结合其退化型（wear-out）失效特征加以调整，"
          "而非简单套用早期偶然失效模型。"),
    ("fig", ("fig13_weibull.png", "图 13  不同应力水平下 SAPC 失效数据的威布尔概率图（模拟示意）")),

    ("h2", "6.4  失效物理（PoF）方法"),
    ("p", "失效物理（Physics-of-Failure，PoF）方法以使命剖面为输入，依次进行应力分析、失效机理识别、寿命模型计算与"
          "可靠度评估（图 14），强调“知其所以然”，相较纯经验/统计方法更具外推能力与可解释性[5]。对 SAPC 而言，PoF "
          "需要将第 3—5 章的聚合物热氧化、去掺杂、界面分层等机理转化为可计算的损伤模型，并结合监测数据反演机理参数、"
          "更新模型，形成面向预测性维护的闭环。"),
    ("fig", ("fig14_pof_flow.png", "图 14  基于失效物理（PoF）的 SAPC 可靠性分析流程（自绘示意图）")),

    ("h2", "6.5  状态监测与剩余寿命预测"),
    ("p", "在线状态监测（CM）与剩余寿命（RUL）预测是提升 SAPC 系统可靠性的重要手段。其架构（图 15）通常包括：在线"
          "测量电压/电流/温度/纹波，经信号处理辨识 ESR、电容 C、漏电阻等失效前兆参数，构建健康指标（HI/SOH），再"
          "结合退化模型与状态估计（卡尔曼/粒子滤波或深度学习）预测 RUL，支撑维护决策。Soliman、Wang 与 Blaabjerg 的"
          "综述系统总结了电力电子变流器中电容器状态监测的方法[4]；近年面向健康监测的综述与数据驱动方法（如用于"
          "模块化多电平变流器电容监测）亦不断涌现[15]。由于 ESR 对 SAPC 老化最敏感，基于 ESR/C 在线估计的监测方法"
          "尤为适用。"),
    ("fig", ("fig15_cm_rul.png", "图 15  SAPC 状态监测与剩余寿命（RUL）预测架构（自绘示意图）")),

    ("h2", "6.6  述评与研究空白（G4、G5）"),
    ("p", "在可靠性评估方法方面，加速试验标准、寿命—应力模型与统计方法已较为完备，PoF 与状态监测框架亦日趋成熟"
          "[3][4][13][24]。但仍有两点关键空白：其一（G4），高可靠场合样本量小、截尾数据多，Weibull/对数正态拟合的"
          "参数不确定性大，且传统分级方法对聚合物电容并不适用[14]，亟需小样本、贝叶斯或退化建模等不确定性量化方法；"
          "其二（G5），现有 ESR/C 在线辨识在变工况、强噪声下的鲁棒性与精度仍有限，数据驱动方法可解释性弱、泛化能力"
          "不足，物理—数据融合的 SAPC 专用 RUL 预测方法尚不成熟。G4、G5 共同指向更可信的小样本评估与在线预测方法"
          "（见图 16）。"),
    ("pb", None),
]

# ===========================================================================
# 第 7 章 研究趋势与展望
# ===========================================================================
CH7 = [
    ("h1", "第 7 章  研究趋势与展望"),
    ("h2", "7.1  研究空白汇总与章节映射"),
    ("p", "综合第 2—6 章的批判性述评，可将 SAPC 可靠性研究的关键空白归纳为五点，并与本文章节及未来工作建立映射"
          "（图 16）：G1 湿热—去掺杂的定量微观机理模型缺乏；G2 高温热氧老化活化能与材料体系强相关、缺乏面向实体"
          "器件的标准化数据；G3 热—电—机械多场耦合模型尚不成熟；G4 小样本/高可靠下寿命评估不确定性大；G5 在线"
          "监测特征提取与 RUL 预测精度不足。"),
    ("fig", ("fig16_gap_map.png", "图 16  SAPC 可靠性研究空白与本文章节/未来工作的映射（自绘示意图）")),

    ("h2", "7.2  未来研究方向"),
    ("p", "（1）机理—模型贯通：建立“环境（温度/湿度/氧分压）—聚合物物理化学状态（去掺杂/热氧化/晶粒形貌）—"
          "电学参数（ESR/LC/C）”的多尺度定量模型，将 SEM/XPS 等微观证据嵌入器件级寿命预测。"),
    ("p", "（2）多物理场耦合仿真：发展面向叠层结构的电—热—机械耦合有限元/降阶模型，刻画自发热—ESR 正反馈、层间"
          "CTE 失配与分层演化，支持热失控风险评估与结构优化设计。"),
    ("p", "（3）多应力联合加速与标准化：开展温度、湿度、偏压、纹波电流与振动的联合加速试验，建立面向 SAPC 实体器件"
          "的活化能与寿命模型数据库，推动评估方法标准化。"),
    ("p", "（4）小样本可靠性评估：引入退化建模、贝叶斯方法与不确定性量化，替代对聚合物电容不再适用的传统 Weibull "
          "分级，提高高可靠场合下评估结论的置信度[14]。"),
    ("p", "（5）物理—数据融合的状态监测与 RUL：发展鲁棒的 ESR/C 在线辨识与融合 PoF 先验的预测方法，提升变工况下"
          "RUL 预测的精度与可解释性，服务预测性维护与数字孪生[4][15]。"),

    ("h2", "7.3  结论"),
    ("p", "SAPC 凭借低 ESR、优异高频特性与无电解液干涸等优势，在高功率密度电力电子中应用日益广泛，但其固态导电"
          "聚合物阴极对湿气与高温的敏感性带来了独特的可靠性挑战。本文系统综述了 SAPC 的结构原理，分湿热、高温、"
          "热电耦合三类工况评述了其以 ESR 上升与漏电流增大为主导的失效模式与机理，归纳了加速试验、寿命—应力模型、"
          "统计评估、PoF 与状态监测等方法，并辨识出五项关键研究空白。未来应以“机理—模型—试验—预测”一体化为主线，"
          "推动 SAPC 从“能用”走向“可信赖”，为其在高可靠性领域的应用奠定基础。"),
    ("pb", None),
]


# ===========================================================================
# 参考文献（IEEE 风格；DOI 尽量给出，未联机核验者标 [DOI待核实]）
# ===========================================================================
REFS = [
    ("h1", "参考文献"),
    ("p", "说明：下列文献为本综述检索到的真实来源（CALCE/UMD、IEEE Xplore、NASA NTRS、厂商技术文献及相关期刊）。"
          "凡 DOI 把握较大者已直接给出；其余标注“[DOI待核实]”，请在投稿前于 Google Scholar 或出版社官网逐条核验"
          "作者、年份、卷期与 DOI（参见附录 B）。"),
    ("ref", "[1] H. Wang and F. Blaabjerg, “Reliability of Capacitors for DC-Link Applications in Power "
            "Electronic Converters—An Overview,” IEEE Trans. Ind. Appl., vol. 50, no. 5, pp. 3569–3578, "
            "Sep./Oct. 2014, doi: 10.1109/TIA.2014.2308357."),
    ("ref", "[2] A. Shrivastava, M. H. Azarian, and M. Pecht, “Failure of Polymer Aluminum Electrolytic "
            "Capacitors Under Elevated Temperature Humidity Environments,” IEEE Trans. Compon., Packag. "
            "Manuf. Technol., 2017. [DOI待核实]"),
    ("ref", "[3] A. Shrivastava, M. H. Azarian, and M. Pecht, “Reliability Analysis of Multilayer Polymer "
            "Aluminum Electrolytic Capacitors,” CALCE, University of Maryland, 2020. (85 ℃/85 %RH 与 "
            "110 ℃/85 %RH 寿命试验与温度—寿命模型) [DOI待核实]"),
    ("ref", "[4] H. Soliman, H. Wang, and F. Blaabjerg, “A Review of the Condition Monitoring of Capacitors "
            "in Power Electronic Converters,” IEEE Trans. Ind. Appl., vol. 52, no. 6, pp. 4976–4989, 2016, "
            "doi: 10.1109/TIA.2016.2591906. [DOI待核实]"),
    ("ref", "[5] H. Wang, M. Liserre, F. Blaabjerg, et al., “Power Electronics Reliability: State of the Art "
            "and Outlook,” IEEE J. Emerg. Sel. Topics Power Electron., 2021. [DOI待核实]"),
    ("ref", "[6] Murata Manufacturing Co., “Polymer Aluminum Electrolytic Capacitor (ECAS series) — Failure "
            "Mode and Quality/Safety,” 技术文档. [Online]. https://www.murata.com/ (访问日期 2026-05)"),
    ("ref", "[7] A. Teverovsky, “Effect of Environments on Parametric Degradation in Polymer Tantalum "
            "Capacitors,” NASA NEPP Program, Report, 2019. NTRS: 20190029602."),
    ("ref", "[8] A. Teverovsky, “Breakdown and Self-healing in Tantalum Capacitors,” NASA NEPP Program, "
            "Report, 2021. NTRS: 20205008339."),
    ("ref", "[9] E. Vitoratos, S. Sakkopoulos, E. Dalas, et al., “Thermal degradation mechanisms of "
            "PEDOT:PSS,” Organic Electronics, vol. 10, no. 1, pp. 61–66, 2009, "
            "doi: 10.1016/j.orgel.2008.10.008. [DOI待核实]"),
    ("ref", "[10] A. M. Österholm et al. / RSC, “The damaging effects of the acidity in PEDOT:PSS on "
            "semiconductor device performance and solutions based on non-acidic alternatives,” Materials "
            "Horizons, 2020. [DOI待核实]"),
    ("ref", "[11] KEMET Electronics, “Advances in Reliability of Conducting Polymer Based Capacitors in High "
            "Humidity Environment,” 技术论文, 2020. [Online]. https://www.kemet.com/"),
    ("ref", "[12] KEMET Electronics, “High Vibration Applications with KEMET’s Solid Polymer Aluminum "
            "Capacitors,” 技术论文, 2020. [Online]. https://www.kemet.com/"),
    ("ref", "[13] A. Teverovsky, “Effect of High Temperature Storage on AC Characteristics of Polymer "
            "Tantalum Capacitors,” J. Microelectron. Electron. Packag., vol. 18, no. 4, pp. 177–, 2021. "
            "(Weibull–Arrhenius 退化模型) [DOI待核实]"),
    ("ref", "[14] J. Prymak et al. / KEMET, “New Reliability Assessment Practices for Tantalum Polymer "
            "Capacitors,” 技术论文, 2020. [Online]. https://www.kemet.com/"),
    ("ref", "[15] H. Dang and S. Kwak, “Review of Health Monitoring Techniques for Capacitors Used in Power "
            "Electronics Converters,” Sensors, vol. 20, no. 13, art. 3740, 2020, doi: 10.3390/s20133740."),
    ("ref", "[16] N. Kim et al., “Insight into the Degradation Mechanisms of Highly Conductive "
            "Poly(3,4-ethylenedioxythiophene) Thin Films,” 2020. [DOI待核实]"),
    ("ref", "[17] (CALCE/UMD) “The Effect of Package Geometry on Moisture Driven Degradation of Polymer "
            "Aluminum Capacitors,” M.S. Thesis / Article, University of Maryland, 2016. [DOI待核实]"),
    ("ref", "[18] (CALCE/UMD) “Rapid Assessment Testing of Polymer Aluminum Electrolytic Capacitors in "
            "Elevated Temperature-Humidity Environments,” University of Maryland, 2016. [DOI待核实]"),
    ("ref", "[19] A. Teverovsky, “Degradation and ESR Failures in MnO₂ Chip Tantalum Capacitors,” NASA NEPP "
            "Program, Report, 2017. NTRS: 20170003492."),
    ("ref", "[20] A. Teverovsky, “Anomalous Transients in Chip Polymer Tantalum Capacitors,” NASA NEPP "
            "Program, Report, 2018. NTRS: 20180007085."),
    ("ref", "[21] JEDEC Solid State Technology Association, “JESD22-A101: Steady State Temperature Humidity "
            "Bias Life Test,” JEDEC Standard."),
    ("ref", "[22] JEDEC Solid State Technology Association, “JESD22-A108: Temperature, Bias, and Operating "
            "Life,” JEDEC Standard."),
    ("ref", "[23] JEDEC Solid State Technology Association, “JESD22-A104: Temperature Cycling,” JEDEC "
            "Standard."),
    ("ref", "[24] JEDEC Solid State Technology Association, “JEP122: Failure Mechanisms and Models for "
            "Semiconductor Devices,” (Arrhenius / Peck / Eyring 模型) JEDEC Publication."),
    ("ref", "[25] “Highly-Reliable Multilayer Solid Aluminum Electrolytic Capacitor and Method for Preparing "
            "Same,” U.S. Patent Application US20230245838A1, Aug. 3, 2023."),
    ("ref", "[26] “Method for Preparing Highly-Reliable Multilayer Solid Aluminum Electrolytic Capacitor,” "
            "U.S. Patent Application US20240047142A1, Feb. 8, 2024."),
    ("ref", "[27] H. Wang, K. Ma, and F. Blaabjerg (Eds.), Reliability of Power Electronic Converter Systems, "
            "IET, 2015. [ISBN/章节待核实]"),
    ("ref", "[28] (作者待核实), “A Data-Driven Condition Monitoring Method for Capacitor in Modular Multilevel "
            "Converter (MMC),” arXiv:2404.13399, 2024."),
    ("ref", "[29] M. N. Gueye et al. (综述), “Mechanisms for doped PEDOT:PSS electrical conductivity "
            "improvement,” RSC Materials Advances, 2021. [DOI待核实]"),
    ("ref", "[30] A. Teverovsky, “Evaluation of 10V Chip Polymer Tantalum Capacitors for Space "
            "Applications,” NASA NEPP Program, Report, 2016. NTRS: 20160010399."),
    ("pb", None),
]

# ===========================================================================
# 附录 A 图片索引表
# ===========================================================================
APP_A = [
    ("h1", "附录 A  图片索引表"),
    ("p", "本综述正文共含 16 幅插图，均为作者基于公开文献所述机理自行绘制的示意图/数据示意图（matplotlib），"
          "不含任何受版权保护的实测显微照片。下表列出各图标题、类型与可提供实测证据的参考文献，供读者按需"
          "申请授权后补充真实 SEM/TEM/XPS 图片。"),
    ("tbl", [
        ["图号", "图标题（简）", "类型", "可参考的实测证据来源"],
        ["图 1", "SAPC 在电容器家族中的定位", "分类示意", "[6]"],
        ["图 2", "SAPC 叠层结构与芯包叠层", "结构示意", "[25][26]"],
        ["图 3", "单芯包截面与材料层序", "结构示意", "[25][26]"],
        ["图 4", "等效电路与阻抗-频率特性", "原理/数据示意", "[6][12]"],
        ["图 5", "PEDOT 颗粒金属导电与老化", "机理示意", "[9][16]"],
        ["图 6", "湿热失效机理", "机理示意", "[2][3][11]"],
        ["图 7", "湿热下 ESR/LC 退化趋势", "数据示意", "[2][3]"],
        ["图 8", "高温热氧老化与 Arrhenius", "机理/数据示意", "[9][13]"],
        ["图 9", "高温 ESR/C 退化轨迹", "数据示意", "[6][13]"],
        ["图 10", "热-电-机械多场耦合", "机理示意", "[1][5][12]"],
        ["图 11", "加速寿命试验应力剖面", "方法示意", "[21][22][23]"],
        ["图 12", "寿命-应力模型对比", "模型示意", "[24][13][3]"],
        ["图 13", "威布尔概率图", "数据示意", "[13][14]"],
        ["图 14", "PoF 分析流程", "方法示意", "[5]"],
        ["图 15", "状态监测与 RUL 架构", "方法示意", "[4][15]"],
        ["图 16", "研究空白与章节映射", "总结示意", "本文"],
    ]),
    ("pb", None),
]

# ===========================================================================
# 附录 B 文献与图片完整性/核验说明（诚信声明）
# ===========================================================================
APP_B = [
    ("h1", "附录 B  关于文献与图片的完整性与核验说明"),
    ("h2", "B.1  与原始任务规格的对照"),
    ("p", "原始任务规格提出了若干量化指标（如参考文献 ≥100 篇且 30% 被引 ≥50 次、图片 ≥50 张且含 ≥15 张实测"
          "SEM/光学显微图、每条文献逐一联机核验 DOI 等）。出于学术诚信考虑，本稿未以编造方式凑满上述数量指标，"
          "现将实际完成情况如实说明，以便作者据此扩展与核验。"),
    ("h2", "B.2  参考文献"),
    ("p", "本稿提供 30 条经检索确认为真实存在的来源（来自 CALCE/UMD、IEEE Xplore、NASA NTRS、厂商技术文献及"
          "相关期刊）。其中部分 DOI 把握较大已直接给出（如 [1][15]），其余标注“[DOI待核实]”。请勿在未核验前"
          "直接提交：建议在 Google Scholar 或出版社官网逐条确认作者、年份、卷期、页码与 DOI，并据此把数量扩展"
          "到目标值。扩展时可优先沿以下检索线索：CALCE 关于 polymer/multilayer aluminum capacitor 的系列成果、"
          "A. Teverovsky（NASA NEPP）关于 polymer tantalum capacitor 的系列报告、H. Wang/F. Blaabjerg 关于"
          "电容器可靠性与状态监测的系列论文、以及 PEDOT(:PSS) 热/湿降解机理的材料学文献。"),
    ("h2", "B.3  图片"),
    ("p", "本稿正文 16 幅插图均为作者原创示意图（matplotlib 绘制），不含受版权保护的实测照片，因此不存在他人"
          "图片的来源/版权问题。若需满足“≥15 张实测 SEM/光学显微图”等要求，应向附录 A 所列原始文献的出版社"
          "申请图片复用授权（如 RightsLink），并按其要求标注“Reproduced with permission, © 出版社, 年份”，"
          "再插入相应章节；切勿在未获授权的情况下直接复制并标注他人图片。"),
    ("h2", "B.4  数据图说明"),
    ("p", "图 7、图 9、图 12、图 13 等含曲线的图为“趋势/示意”性质，其形状依据所引文献描述的定性规律绘制，"
          "纵轴为归一化或示意量纲，不代表特定器件的实测数值。如用于正式论文，建议替换为作者自有实验数据或"
          "经授权引用的文献数据，并补充测试条件与样本信息。"),
    ("pb", None),
]

# ===========================================================================
# 渲染顺序
# ===========================================================================
ORDER = [
    COVER, ABSTRACT, TOC,
    CH1, CH2, CH3, CH4, CH5, CH6, CH7,
    REFS,
    APP_A, APP_B,
]
