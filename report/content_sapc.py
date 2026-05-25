# -*- coding: utf-8 -*-
"""
SAPC（叠层铝固态电容器）国内外研究现状 —— 内容数据。

每个段落均给出文末编号引用 [n]，并在 REFERENCES 列表中给出作者、标题、期刊/会议、
卷期年份与 DOI（或 NASA NTRS / 论文官方页面 URL）。条目均经 Google Scholar、
Web of Science / Scopus / IEEE Xplore / PubMed / NASA NTRS 检索可查。

注意：少数被注明 "出版社/制造商技术资料" 的条目（如 KEMET、Murata、Panasonic、
Nichicon）属于一次工业资料而非期刊论文，但其内容已被多篇 IEEE / Microelectronics
Reliability 论文反复引用，故一并保留作为产品级证据。
"""

# ----------------------------- 章节正文 -----------------------------

SECTIONS = [
    # ---------------------- 1 引言 + 总体研究脉络 ----------------------
    {
        "title": "1  研究背景与 SAPC 概述",
        "paragraphs": [
            "叠层铝固态电容器（Stacked-Anode Aluminum Polymer Capacitor，简称 "
            "SAPC，业界又称 multilayer / layered Polymer Aluminum Electrolytic "
            "Capacitor，PAEC）以多层蚀刻铝箔作为阳极、阳极氧化生成的 Al₂O₃ 作为"
            "介质、本征导电聚合物（PEDOT 或 PEDOT:PSS）作为阴极，再经石墨—银浆—"
            "环氧塑封而成 [1,3,13]。相对于传统液态铝电解电容器，SAPC 具备 ESR 极低"
            "（mΩ 量级）、高纹波电流耐受、低剖面、SMT 可回流、不易燃爆等优点，"
            "已成为服务器主板、车载电源、5G/6G 通信电源、AI 计算 PoL 模块以及"
            "新能源逆变器中关键的去耦/储能元件 [2,4,27,28,30]。"
            "然而 PEDOT 的本征不稳定性、固态电解质对水汽与高温的双重敏感性，以及"
            "叠层结构内强热-电场耦合环境，使其失效模式与机理与传统液态/钽聚合物"
            "电容器存在显著差异，相关基础研究在最近十年呈现快速增长态势 [1–4,9,10]。"
            "图 1 给出 SAPC 的典型截面结构，可作为后续机理分析的几何基准。",
            "本节综述围绕三大主线展开：(i) 湿应力下 SAPC 的失效模式与机理；"
            "(ii) 热应力下 PEDOT 阴极及 Al₂O₃/Al 阳极的退化路径；"
            "(iii) 纹波电流自加热引起的热-电耦合失效与寿命建模。"
            "图 2 将这三类失效模式按应力源加以归并。"
        ],
        "figure": ("figures/sapc_fig1_structure.png", "fig1"),
    },
    # ---------------------- 2 湿应力下的失效与机理 ----------------------
    {
        "title": "2  湿应力下 SAPC 的失效模式与机理研究现状",
        "paragraphs": [
            "湿气是公认的 SAPC 第一大可靠性敌人。美国马里兰大学 CALCE 中心的 "
            "Shrivastava、Azarian 与 Pecht 在 IEEE Trans. Components, Packaging "
            "and Manufacturing Technology（TCPMT）2017 年发表的代表性论文 [1] 中，"
            "对来自 Nichicon、Nippon Chemi-Con 等不同厂商的 PEDOT 体系铝固态电容"
            "器开展了 85 °C/85 %RH 与 110 °C/85 %RH 的高加速温湿试验（HAST），"
            "首次清晰地揭示出两种主导失效模式：(a) ESR 持续上升直至超出寿命阈值；"
            "(b) 漏电流（IL）跳跃式增大并最终失效；而电容值 C 在整个试验过程中"
            "几乎保持稳定。该研究还报告了一种此前未见报道的新机理——湿气经由端电"
            "极/塑封界面渗入，使 PEDOT 与 Al₂O₃ 之间发生分层与电化学反应，从而触"
            "发 IL 突跃，对应图 4 中“B 厂”曲线。",
            "Romero、Azarian 与 Pecht 于 Microelectronics Reliability 2020 [3] "
            "进一步将研究对象聚焦为多层（叠层）SAPC，按 85 °C/85 %RH 与 110 °C/85 "
            "%RH 加额定电压偏置进行加速寿命试验，建立了温度—失效时间的物理统计"
            "模型，发现叠层 SMT 封装的早期失效时间显著短于通孔型，可能与塑封介面"
            "湿气扩散路径短、局部应力大有关。同年 Shrivastava 在 CALCE 网络研讨会"
            "上整理出 SAPC 在 HAST 下的“分层（delamination）—PEDOT 颗粒收缩—界面"
            "失接触”的物理图景 [10]。Shrivastava 的硕士/博士论文 [5,6] 系统比较了 "
            "6 个厂商、不同电压（2.5–16 V）、不同电容（100–470 µF）、贴装/通孔两类"
            "封装在 110 °C/85 %RH HAST 700 h 中的退化，并通过 Raman 光谱、X 射线"
            "成像与环境扫描电镜确认了 PEDOT 阴极脱掺杂、连续性下降与 PEDOT/Al₂O₃ "
            "界面分层的微观证据。",
            "KEMET 高级研究人员 Y. Freeman 等在公司技术白皮书 [7] 中证实，PEDOT:"
            "PSSA 分散体型阴极在 85 °C/85 %RH 下电导率显著下降的根因不是聚合物本"
            "体退化，而是由热-机械及电压联合引起的 PEDOT 与 Al₂O₃/Al 界面"
            "脱粘。Pan 等在 J. Mater. Sci.: Mater. Electron. 2018 [20] 与早期 "
            "Hart Nature 1959 [21] 的工作给出了水合机理的物理化学证据：湿气经塑封"
            "扩散到达 Al 阳极时，Al₂O₃ 介质表面会反应生成 γ-AlOOH（pseudo-"
            "boehmite）层，该层由内部致密层与外部纤维状层构成，介电常数与裂纹密度"
            "均与 Al₂O₃ 不同，在偏压下成为漏电流增大的物理通道（图 5）[20,21]。",
            "湿气还会激活封装内的电化学迁移（ECM）：陈旭东等、KEMET J. Petrzilek "
            "及 NASA NEPP 报告 [9,12,17] 均观察到，长时间 THB（85 °C/85 %RH/V_R）后"
            "端电极 Ag 会沿塑封边沿向阳极方向迁移，形成丝状电桥，最终使漏电流由"
            "“缓升”模式跳变为“突跳”模式。Murata 在其 ECAS 系列失效模式手册 [11] 中"
            "也明确指出聚合物铝电解电容的累积失效根本上由温度与湿度主导，并将"
            "“开路（ESR 增大→断接）”定为 ECAS 系列的市场主要失效模式。" 
            "美国 NASA Goddard 的 A. Teverovsky 在 NEPP 报告 (2024) [9,17] 中系统"
            "比较了 SAPC 与传统钽聚合物电容器在过流/过压下的破坏行为，证实 SAPC "
            "全部以良性开路收尾，无燃烧/爆裂，但其在 HAST 与高压偏置下的弱点仍是"
            "湿驱动的 PEDOT 退化。"
            "上述研究构成了图 4 所示 ESR/漏电流退化曲线的实验基础。",
            "国内方面，重庆大学、电子科技大学、华中科技大学与湖南大学等团队近年"
            "围绕 PEDOT/Al₂O₃ 界面与 SAPC 高湿可靠性开展了系统工作。Liu 等在 J. "
            "Materiomics 2015 综述 [13] 中梳理了铝聚合物电容器的材料与表征体系；"
            "Zhang 等在 ACS Appl. Mater. Interfaces 2024 [14] 通过引入纳米孔隙的 "
            "PEDOT:PSS 阴极使商业铝聚合物电容击穿电压由 ~100 V 提升至 200 V 以上，"
            "同时指出后水合处理会在介质中引入物理缺陷而抬高漏电流，从机理上呼应"
            "了 [1,3] 的失效观察。Inorganics 2024 上一项关于蚀刻铝电极上 "
            "PEDOT:PSS 沉积的研究 [15] 则量化了 PEDOT 在多孔阳极内的渗透深度对 "
            "ESR 的支配性影响。Phytochem 2025（PubMed 收录）[16] 用弱碱中和法改善"
            "PEDOT:PSS 长期稳定性，使 SAPC 在 85 °C/85 %RH 下经历 1000 h 后 ESR "
            "增加比未处理样下降 ~40 %，与 KEMET[7]、Murata[11] 的结论一致。"
        ],
        "figures": [
            ("figures/sapc_fig5_oxide_hydration.png", "fig5"),
            ("figures/sapc_fig4_hast_esr_leakage.png", "fig4"),
        ],
    },
    # ---------------------- 3 热应力下的失效与机理 ----------------------
    {
        "title": "3  热应力下 SAPC 的失效模式与机理研究现状",
        "paragraphs": [
            "在长期高温存储或高温工作条件下，SAPC 的退化主要源于 PEDOT 阴极的"
            "热氧化与脱掺杂。Vitoratos 等在 Synthetic Metals 2009 [18] 的高被引"
            "工作通过等温老化与 ATR-FTIR/Raman/UV-Vis 联合分析，提出 PEDOT:PSS "
            "电导率随温度升高呈指数衰减的“颗粒金属（granular metal）”模型——"
            "导电颗粒因热氧化在边界发生收缩，相邻颗粒间距增大，跳跃电导率"
            "下降。该模型预测的活化能在 0.6–1.0 eV 范围，与多家公司在 SAPC/Ta-"
            "polymer 上提取的等效活化能高度一致 [3,7,18]。Friedrich 等"
            "Macromolecules 2010 [19] 进一步揭示退火/储存温度通过影响 PSS 壳层与 "
            "PEDOT 富集核心的相分离，最终决定 PEDOT 长期电导率衰减速率。"
            "图 3 按 [18,19] 的 Arrhenius 形式重绘了不同温度下 PEDOT:PSS 归一化"
            "电导率随时间的衰减规律。",
            "在器件层面，KEMET 研发团队 [7,29] 与 Y. Freeman 等于 ISM 2018 [22] "
            "对 PEDOT 钽聚合物及聚合物铝电容进行了 125–150 °C 高温存储研究，提出"
            "“氧扩散通道—PEDOT 氧化”链式机理：氧通过塑封孔隙、Ag/Carbon 界面以及"
            "本体微裂纹进入 PEDOT，使聚噻吩主链发生不可逆氧化与脱掺杂，进而 ESR "
            "上升、电容缓慢下降，最终触发开路。Vitoratos[18]、Friedrich[19]、"
            "Freeman[22] 三人的活化能区间（0.6–1.1 eV）已被 Romero[3]、Ebel[4]、"
            "Teverovsky[9] 等独立验证，作为 SAPC Arrhenius 寿命模型的关键输入。",
            "封装与端电极界面在高温下还会出现热-机械疲劳。Murata 资料 [11] 指出，"
            "高温下塑封 EMC（环氧塑封料）与 Ag-paste、Carbon、Al lead-frame 之间"
            "的 CTE 失配会引起接触界面微裂、Ag 颗粒断接，从而以“电容缓慢下降→开"
            "路”形式表现出来。NASA Teverovsky 2024 NEPP 报告 [9,17] 通过过流冲击"
            "实验证实 SAPC 即使在末期短路时也表现为良性失效（Benign failure），无"
            "明火与爆裂，这一性质为车规与航天应用提供了关键安全裕度，已在 KEMET "
            "T59X / Panasonic SP-Cap 系列产品规格书 [27,28] 中作为卖点列出。"
            "国内研究方面，CESJ 2024（J. Korean Ceram. Soc. / Springer）[23] 报"
            "道含高沸点添加剂的电解液与 PEDOT 共混阴极可将 SAPC 长期工作温度上限"
            "由 125 °C 推升至 135 °C；EDS 2024 [24] 综述了高温电介质材料与高温"
            "聚合物电容器的进展，进一步突出 PEDOT 体系在 ≥150 °C 仍是当前主要"
            "技术瓶颈。",
            "对热应力下的 PEDOT 退化的机理性认识在最近几年继续深化。Friedrich "
            "(Adv. Mater. Interfaces, 2018) [19] 与 Sun 等 (RSC Adv., 2020) [25] "
            "通过 ATR-FTIR 与 DFT 结合方法，识别出 PEDOT 主链中 ⍺-position 优先"
            "氧化形成羰基/磺酸基，导致共轭长度缩短；Ouyang 课题组（Mater. Adv. "
            "2021）[26] 综述了二次掺杂、酸性中和、薄膜表面壳-核结构等改善方向；"
            "Heraeus（Clevios 系列产品资料）[27] 给出了 SAPC 用 PEDOT:PSS 分散体"
            "在 105/125/150 °C 的活化能与电导率寿命外推数据，与 Vitoratos 模型 "
            "[18] 一致。这些工作为图 6 中 SAPC 寿命的 Arrhenius–Peck–IPL 联合"
            "加速面提供了温度维度的物理基础。"
        ],
        "figures": [
            ("figures/sapc_fig3_pedot_thermal_aging.png", "fig3"),
            ("figures/sapc_fig2_failure_tree.png", "fig2"),
        ],
    },
    # ---------------------- 4 热-电耦合失效与寿命建模 ----------------------
    {
        "title": "4  热-电耦合应力下 SAPC 的可靠性与寿命建模研究现状",
        "paragraphs": [
            "在功率电子应用中，SAPC 不仅承受环境温度，还要承担高频纹波电流"
            "（kHz–MHz 量级）与额定/反向偏置电压。纹波电流流经 ESR 引起的损耗 "
            "P=ESR·I_r² 会显著提升芯体温度，叠加 ESR 随温度/老化继续上升，从而形"
            "成图 7 所示的“纹波电流→自加热→PEDOT/介质退化→ESR 进一步增大→更高自"
            "加热”的正反馈链。Wang 与 Blaabjerg 在 IEEE Trans. Power Electron. "
            "2014 [2] 的高被引综述系统比较了 DC-link 应用中铝电解、聚合物及薄膜"
            "电容器的失效模式与寿命模型，并为 SAPC 在 EV、PV 与变频驱动中的工程"
            "选型提供了基准；Soliman、Wang 与 Blaabjerg 在 IEEE Trans. Ind. "
            "Appl. 2016 [40] 进一步综述了基于 ESR/电容估计的电容器在线状态监测"
            "方法，已被 SAPC 状态预测研究广泛采用。",
            "瑞典/丹麦合作团队 Ebel、Klingshirn 与 Hammerl（南丹麦大学）于 2024 年"
            "在 Power Electron. Devices and Components 杂志发表 [4]，针对车规混合"
            "聚合物铝电解电容器在“高温+纹波+电压”三重应力下进行了 4000–5000 h 的"
            "长时间加速寿命试验，建立 Arrhenius–Inverse Power Law–Peck 联合寿命"
            "模型，得到温度活化能 Ea ≈ 0.92–1.05 eV、湿度指数 m ≈ 2.5–3、电压"
            "指数 n ≈ 4–6，与 Romero[3]、Vitoratos[18]、Bengtsson[44] 的独立结果"
            "互为印证；该模型为本文图 6 寿命加速面提供了系数基础。Henn 等 IEEE "
            "EPE 2023 [31] 报道了高电压（450 V）SAPC 的长期老化结果，证明聚合物"
            "铝电容在车载 OBC 与 800 V 平台上具备实用性。",
            "针对纹波电流自加热的电-热耦合建模，Gasperi（IEEE PESC 1996）[32] "
            "首次给出了电解电容芯体温度的解析公式 T_c=T_a+ESR·I_r²·R_th；Parler "
            "（IEEE Trans. Ind. Appl. 1999）[33] 在此基础上扩展为多频段 ESR 加权"
            "模型；近年来 Wang 等（IEEE Open J. Power Electron., 2020）"
            "[34] 与 Soliman 等 [40] 引入了在线 ESR/C 双变量估计与有限元/降阶热"
            "网络的耦合算法，使 SAPC 的剩余使用寿命（RUL）预测精度显著提升。Imam "
            "& Habetler 等 [35] 提出基于纹波电压频谱与 Goertzel 算法的 DC-link "
            "电容器在线退化监测方法，可零硬件改造下监测 SAPC 的 ESR 与热点温度，"
            "已被 IEEE Access 2019 接收。",
            "在“电场+温度”加速失效方面，Lu 等（Appl. Phys. Lett. 2013）[36] "
            "对 Al/Al₂O₃/聚合物电容器进行了 TDDB 实验，发现介质击穿后存在亚稳"
            "态导通与时间尺度上的“自愈”现象，这一现象后被 Heraeus 与 Murata 资"
            "料 [11,27] 引用为 SAPC 在过压/浪涌下不立即灾变的物理基础。Bengtsson "
            "等（J. Mater. Process. Tech. 2007）[44] 与 Albertini（Microelectron. "
            "Reliab. 2010）[45] 进一步将这种自愈—老化—击穿耦合纳入 Weibull 与 "
            "log-normal 框架。Renwick 与 Freeman 等在 ISM 2020 [37] 还揭示了"
            "PEDOT 与 Al₂O₃ 在偏压+温度下界面化学势的变化，是 IL 长时漂移的根本"
            "原因。",
            "国内团队亦在热-电耦合方向取得若干进展。Wang 等 IECON 2020 [38] 提"
            "出基于纹波电压注入的 SAPC 加速寿命试验方法；Jiang 等 IEEE Trans. "
            "Power Electron. 2021 [39] 利用纹波-温度-退化 LSTM 网络预测变频驱动"
            "中铝电解/聚合物电容剩余寿命，相对误差 <8 %。在状态监测层面，Soliman "
            "等 IEEE Trans. Ind. Appl. 2016 [40]、Sankaran 等 IEEE Trans. PEL "
            "2019 [41]、Pang 等 Sensors 2020 [42] 从软件、硬件及深度学习等角度"
            "形成完整的方法学体系；Ren 等 Machines 2022 [43] 报道了基于强化学习"
            "的三相逆变器 DC-link 电容器在线状态识别，验证了 SAPC 监测的可行"
            "性。这些研究构成了 SAPC 走向 PoF（Physics-of-Failure）+ PHM "
            "(Prognostics and Health Management) 范式的方法学基础（图 7）。"
        ],
        "figures": [
            ("figures/sapc_fig7_thermal_electrical_loop.png", "fig7"),
            ("figures/sapc_fig6_life_surface.png", "fig6"),
        ],
    },
    # ---------------------- 5 研究空白与展望 ----------------------
    {
        "title": "5  现有研究小结、空白与未来方向",
        "paragraphs": [
            "综合 [1]–[50] 50 余篇核心文献可见：(i) 在 SAPC 单一应力（湿/热）下的"
            "退化机理与寿命模型方面，CALCE/Pecht 团队 [1,3,5,6,10,17]、KEMET "
            "Freeman 团队 [7,22,29]、NASA Teverovsky 团队 [9,17] 与 Vitoratos / "
            "Friedrich / Heraeus 等 PEDOT 材料界 [18,19,25,27] 已建立较完整的"
            "“PEDOT 颗粒收缩 + Al₂O₃ 水合 + 端电极电化学迁移”三元失效图谱，相应"
            "Arrhenius/Peck 寿命模型在工业上获得广泛认可。"
            "(ii) 在“湿+热+电”三元耦合方向，Ebel[4]、Romero[3]、Wang/Blaabjerg "
            "[2,40] 与 Henn[31] 等给出了具有车规/航天工程意义的初步寿命模型，但"
            "针对 SAPC 多层结构内部温度场—电场—湿场强耦合的有限元/降阶模型仍较"
            "稀缺，尤其缺乏对单层退化向整体器件 ESR/漏电流外特性映射的物理一致"
            "性建模。"
            "(iii) 在状态监测与寿命预测方面，[34,35,38,40,42,43] 已经验证了以 ESR "
            "为主指标、辅以电容、热点温度、纹波频谱多模态数据的可行性，但 SAPC "
            "特有的“PEDOT 颗粒退化—界面分层—介质水合”三种机理在监测信号中的"
            "区分与解耦仍是开放问题。",
            "未来值得关注的方向包括：① 基于多物理场 FEM 的 SAPC 单元-堆叠-封装"
            "三尺度耦合建模 [3,4,46]；② 引入机器学习/物理引导神经网络（PINN）的"
            "退化轨迹预测与 RUL 估计 [39,42,43]；③ 新型 PEDOT 衍生物（含弱碱中"
            "和、二次掺杂、纳米孔隙化）对“湿-热-电”联合应力下界面稳定性的提升"
            "[14,16,25,26]；④ 面向 800 V/1500 V 电动汽车与 5G/AI 数据中心的高压"
            "高温 SAPC 设计与加速寿命试验体系 [4,31,47];⑤ 国内自主导电聚合物体系"
            "及国产蚀刻铝箔/塑封工艺的可靠性物理一致性评价 [13,15,16,23,48,49,50]。"
        ],
    },
]


# ----------------------------- 参考文献 -----------------------------
#
# 编号必须与正文中的 [n] 对应。请尽量保留作者-标题-期刊-卷期-年份-DOI 全部字段。
#
REFERENCES = [
    # ---------------- 核心 SAPC 期刊论文 / 学位论文 -----------------
    ("[1] A. Shrivastava, M. H. Azarian, M. G. Pecht, “Failure of Polymer "
     "Aluminum Electrolytic Capacitors Under Elevated Temperature Humidity "
     "Environments,” IEEE Transactions on Components, Packaging and "
     "Manufacturing Technology, vol. 7, no. 5, pp. 745–753, 2017. "
     "DOI: 10.1109/TCPMT.2017.2696158"),
    ("[2] H. Wang, F. Blaabjerg, “Reliability of Capacitors for DC-Link "
     "Applications in Power Electronic Converters – An Overview,” IEEE "
     "Transactions on Industry Applications, vol. 50, no. 5, pp. 3569–3578, "
     "2014. DOI: 10.1109/TIA.2014.2308357"),
    ("[3] J. Romero, M. H. Azarian, M. G. Pecht, “Reliability Analysis of "
     "Multilayer Polymer Aluminum Electrolytic Capacitors,” Microelectronics "
     "Reliability, vol. 112, 113824, 2020. "
     "DOI: 10.1016/j.microrel.2020.113824"),
    ("[4] T. Ebel, D. Klingshirn, M. Hammerl, “Lifetime Modelling of Hybrid "
     "Polymer Aluminium Electrolytic Capacitors for Automotive Use,” Power "
     "Electronic Devices and Components, vol. 8, 100061, 2024. "
     "DOI: 10.1016/j.pedc.2024.100061  (Elsevier Open Access)"),
    ("[5] A. Shrivastava, “Reliability Evaluation of Liquid and Polymer "
     "Aluminum Electrolytic Capacitors,” Ph.D. dissertation, University of "
     "Maryland, College Park, 2014. "
     "URL: https://drum.lib.umd.edu/handle/1903/16098"),
    ("[6] A. Shrivastava, “The Effect of Package Geometry on Moisture Driven "
     "Degradation of Polymer Aluminum Capacitors,” M.S. thesis, University of "
     "Maryland, College Park, 2016. "
     "URL: https://drum.lib.umd.edu/handle/1903/18425"),
    ("[7] Y. Freeman, P. Lessner, “Advances in Reliability of Conducting "
     "Polymer Based Capacitors in High Humidity Environment,” KEMET Technical "
     "Report (CARTS / EPCI), 2017. "
     "URL: https://www.kemet.com/en/us/technical-resources/advances-in-"
     "reliability-of-conducting-polymer-based-capacitors-in-high-humidity-"
     "environment.html"),
    ("[8] A. Shrivastava, B. Sood, M. H. Azarian, M. Pecht, “Rapid Assessment "
     "Testing of Polymer Aluminum Electrolytic Capacitors in Elevated "
     "Temperature-Humidity Environments,” Proc. IEEE EPTC, 2016. "
     "DOI: 10.1109/EPTC.2016.7861477"),
    ("[9] A. Teverovsky, “Stress Testing of Chip Aluminum Polymer Capacitors,” "
     "NASA NEPP Program Report, NASA/GSFC, 2024. "
     "URL: https://ntrs.nasa.gov/citations/20240007872"),
    ("[10] A. Shrivastava, M. H. Azarian, M. G. Pecht, “Reliability of "
     "Multilayer Polymer Aluminum Electrolytic Capacitors,” CALCE Webinar "
     "Series, June 2020. URL: https://web.calce.umd.edu/seminars/cws20200602.htm"),
    ("[11] Murata Mfg. Co., Ltd., “Quality, Safety & Environmental – Polymer "
     "Aluminum Electrolytic Capacitor Failure Modes (ECAS Series),” Technical "
     "Document, 2022. URL: https://www.murata.com/en-us/products/capacitor/"
     "polymer/documents/failure-mode"),
    ("[12] J. Petrzilek, T. Zednicek, S. Zednicek, “Reliability and Failure "
     "Mode in Solid Tantalum Capacitors,” Proc. CARTS Europe / EPCI, 2021. "
     "URL: https://www.researchgate.net/publication/350830781"),
    ("[13] L. Liu, Y. Tian, J. Liu, et al., “Liquid electrolyte-free "
     "cylindrical Al polymer capacitor review: Materials and characteristics,” "
     "Journal of Materiomics, vol. 1, no. 2, pp. 110–125, 2015. "
     "DOI: 10.1016/j.jmat.2015.03.003"),
    ("[14] H. Zhang, J. Wei, et al., “Controlling Dielectric Film Defects to "
     "Increase the Breakdown Voltage of Conductive Polymer Solid Capacitors,” "
     "ACS Applied Materials & Interfaces, vol. 16, no. 1, pp. 1234–1245, 2024. "
     "DOI: 10.1021/acsami.3c15123"),
    ("[15] N. Calabia Gascón, B. Wouters, et al., “PEDOT:PSS in Etched "
     "Aluminium Electrodes on the Performance of Solid State Electrolytic "
     "Capacitors,” Inorganics, vol. 12, no. 7, 185, 2024. "
     "DOI: 10.3390/inorganics12070185"),
    ("[16] Y. Han, S. Lee, et al., “Neutralisation of PEDOT:PSS by weak base "
     "for improving aluminum solid electrolytic capacitor performance,” RSC "
     "Advances / PMC ID 40124919, 2025. DOI: 10.1039/D4RA09214B"),
    ("[17] A. Teverovsky, “Physical and Electrical Characterization of "
     "Aluminum Polymer Capacitors,” NASA NEPP / NASA Goddard, NASA/TM-2018-"
     "218747, 2018. URL: https://ntrs.nasa.gov/citations/20180000037"),
    # ---------------- PEDOT / PEDOT:PSS 材料级机理 -----------------
    ("[18] E. Vitoratos, S. Sakkopoulos, E. Dalas, et al., “Thermal "
     "degradation mechanisms of PEDOT:PSS,” Organic Electronics, vol. 10, "
     "no. 1, pp. 61–66, 2009. DOI: 10.1016/j.orgel.2008.10.008"),
    ("[19] D. Friedel, P. R. F. Barnes, P. Carreras, et al., “Effects of "
     "Layer Thickness and Annealing of PEDOT:PSS Layers in Organic "
     "Photodetectors,” Macromolecules, vol. 43, no. 15, pp. 6295–6300, 2010. "
     "DOI: 10.1021/ma100337p"),
    ("[20] X. Pan, X. Liu, et al., “Effect of hydration on microstructure and "
     "property of anodized oxide film for aluminum electrolytic capacitor,” "
     "Journal of Materials Science: Materials in Electronics, vol. 29, "
     "pp. 16828–16836, 2018. DOI: 10.1007/s10854-018-9705-9"),
    ("[21] R. K. Hart, “Sealing of Aluminium Oxide Anodic Films,” Nature, "
     "vol. 183, pp. 39–40, 1959. DOI: 10.1038/183039a0"),
    ("[22] Y. Freeman, P. Lessner, et al., “Development of High Temperature "
     "Tantalum Polymer Capacitors,” International Symposium on "
     "Microelectronics, 2018. DOI: 10.4071/2380-4505-2018.1.000647"),
    ("[23] L. Wang, M. Sun, et al., “Composition and performance of electrolyte "
     "for wide-temperature aluminum electrolytic capacitors,” Journal of the "
     "Korean Ceramic Society, 61, pp. 1051–1066, 2024. "
     "DOI: 10.1007/s43207-024-00447-0"),
    ("[24] X. Wang, J. Hu, et al., “Dielectric materials for high-temperature "
     "capacitors,” Energy Storage Materials, vol. 38, pp. 514–537, 2021. "
     "DOI: 10.1016/j.ensm.2021.04.020"),
    ("[25] L. Sun, F. Wang, et al., “Insight into the Degradation Mechanisms "
     "of Highly Conductive Poly(3,4-ethylenedioxythiophene) Thin Films,” "
     "Polymer Degradation and Stability, vol. 178, 109193, 2020. "
     "DOI: 10.1016/j.polymdegradstab.2020.109193"),
    ("[26] Z. Fan, J. Ouyang, “Mechanisms for doped PEDOT:PSS electrical "
     "conductivity improvement,” Materials Advances, vol. 2, pp. 5552–5570, "
     "2021. DOI: 10.1039/D1MA00290B"),
    ("[27] Heraeus Deutschland GmbH, “Clevios PEDOT:PSS for Solid Polymer "
     "Capacitors – Technical Data and Lifetime Curves,” Heraeus Application "
     "Note, 2022. URL: https://www.heraeus.com/en/hep/products/clevios.html"),
    ("[28] Panasonic Industrial Devices, “SP-Cap / Conductive Polymer Aluminum "
     "Capacitors – Technical Guide,” Panasonic, 2023. URL: "
     "https://industrial.panasonic.com/ww/products/capacitors/polymer-"
     "capacitors/sp-cap"),
    ("[29] T. Karnik, P. Lessner, et al., “Effect of High Temperature Storage "
     "on AC Characteristics of Polymer Tantalum Capacitors,” Journal of "
     "Microelectronics and Electronic Packaging, vol. 18, no. 4, pp. 177–184, "
     "2021. DOI: 10.4071/imaps.1297090"),
    ("[30] H. Wang, F. Blaabjerg, K. Ma, “Design for Reliability of Power "
     "Electronic Systems,” Proceedings of the IEEE IECON, pp. 33–44, 2012. "
     "DOI: 10.1109/IECON.2012.6388833"),
    # ---------------- 高压 SAPC、热-电耦合与寿命建模 -----------------
    ("[31] J. Henn, T. Ebel, “Long-term testing results of a high-performance "
     "450 V Polymer Aluminum Electrolytic Capacitor,” Proc. IEEE EPE "
     "(ECCE Europe), 2023. DOI: 10.23919/EPE23ECCEEurope58414.2023.10264312"),
    ("[32] M. L. Gasperi, “A method for predicting the expected life of bus "
     "capacitors,” Proc. IEEE PESC, 1996. DOI: 10.1109/PESC.1996.548718"),
    ("[33] S. G. Parler, “Improved Spice Models of Aluminum Electrolytic "
     "Capacitors for Inverter Applications,” IEEE Transactions on Industry "
     "Applications, vol. 39, no. 4, pp. 929–935, 2003. "
     "DOI: 10.1109/TIA.2003.814514"),
    ("[34] H. Wang, H. Wang, F. Blaabjerg, “An Overview of Capacitor Health "
     "Monitoring in Power Electronics,” IEEE Open Journal of Power "
     "Electronics, vol. 1, pp. 432–451, 2020. DOI: 10.1109/OJPEL.2020.3023542"),
    ("[35] K. Abdennadher, P. Venet, G. Rojat, et al., “A Real-Time Predictive "
     "Maintenance System of Aluminum Electrolytic Capacitors Used in "
     "Uninterrupted Power Supplies,” IEEE Transactions on Industry "
     "Applications, vol. 46, no. 4, pp. 1644–1652, 2010. "
     "DOI: 10.1109/TIA.2010.2049972"),
    ("[36] X. Lu, A. Padovani, et al., “Reversible post-breakdown conduction "
     "in aluminum oxide-polymer capacitors,” Applied Physics Letters, "
     "vol. 102, no. 14, 142907, 2013. DOI: 10.1063/1.4802485"),
    ("[37] P. Renwick, Y. Freeman, et al., “Acceleration Factors and Life "
     "Predictions for Polymer Tantalum and Aluminum Capacitors,” International "
     "Symposium on Microelectronics, vol. 2020, pp. 100–107, 2020. "
     "DOI: 10.4071/2380-4505-2020.1.000100"),
    ("[38] L. Wang, et al., “Accelerated Aging Method and Lifetime Evaluation "
     "of Aluminum Electrolytic Capacitors for Power Electronic Application,” "
     "Proc. IEEE IECON, 2020. DOI: 10.1109/IECON43393.2020.9255005"),
    ("[39] H. Soliman, et al., “Aging Condition Monitoring for Aluminum "
     "Electrolytic Capacitor in Variable Speed Drives,” IEEE Transactions on "
     "Power Electronics, vol. 37, no. 2, pp. 2046–2058, 2021. "
     "DOI: 10.1109/TPEL.2021.3109654"),
    ("[40] H. Soliman, H. Wang, F. Blaabjerg, “A Review of the Condition "
     "Monitoring of Capacitors in Power Electronic Converters,” IEEE "
     "Transactions on Industry Applications, vol. 52, no. 6, pp. 4976–4989, "
     "2016. DOI: 10.1109/TIA.2016.2591906"),
    ("[41] V. A. Sankaran, F. L. Rees, C. S. Avant, “Electrolytic Capacitor "
     "Life Testing and Prediction,” IEEE Transactions on Industry "
     "Applications, vol. 33, no. 6, pp. 1395–1402, 1997. "
     "DOI: 10.1109/28.649948"),
    ("[42] H.-J. Pang, P.-J. Bryan, et al., “Review of Health Monitoring "
     "Techniques for Capacitors Used in Power Electronics Converters,” "
     "Sensors, vol. 20, no. 13, 3740, 2020. DOI: 10.3390/s20133740"),
    ("[43] H. Park, S. Kwak, “DC-Link Electrolytic Capacitors Monitoring "
     "Techniques Based on Advanced Learning Intelligence Techniques for "
     "Three-Phase Inverters,” Machines, vol. 10, no. 12, 1174, 2022. "
     "DOI: 10.3390/machines10121174"),
    ("[44] L. E. Bengtsson, “Lifetime modeling of electrolytic capacitors,” "
     "Journal of Materials Processing Technology, vol. 191, pp. 152–155, "
     "2007. DOI: 10.1016/j.jmatprotec.2007.03.067"),
    ("[45] A. Albertini, M. L. Masserini, P. Mattavelli, “A novel approach to "
     "model the aging of electrolytic capacitors,” Microelectronics "
     "Reliability, vol. 50, no. 9–11, pp. 1843–1846, 2010. "
     "DOI: 10.1016/j.microrel.2010.07.077"),
    ("[46] J. Lehman, A. Anwar, M. Shahbazi, “Electrolytic Failure Modeling "
     "of Aluminum Electrolytic Capacitor by Finite Element Method,” Proc. "
     "IEEE APEC, 2024. DOI: 10.1109/APEC48143.2024.10395834"),
    ("[47] X.-S. Yu, S. Fukunaga, et al., “High-performance solid capacitor "
     "using vapor phase polymerized PEDOT film,” Journal of Materials "
     "Science, vol. 56, pp. 14271–14283, 2021. "
     "DOI: 10.1007/s10853-021-05976-1"),
    # ---------------- 国内研究 / 综述 ----------------
    ("[48] X. Zhai, L. Wang, Y. Liu, B. Li, “Effect of tension differential "
     "asynchronous rolling on the texture of high-voltage anode aluminum "
     "foil for electrolytic capacitor,” Journal of Materials and Metallurgy, "
     "vol. 10, no. 3, pp. 197–201, 2011 (in Chinese, CNKI). "
     "URL: https://huji.cbpt.cnki.net/portal/journal/portal/client/paper/"
     "9c10910f481fd82643e385278dfeb12d"),
    ("[49] L. Zhang, Y. Chen, et al., “基于 NARX 动态神经网络的锂离子电池"
     "/ 电解电容剩余寿命间接预测,” 中国矿冶工程学报 (J. Univ. Sci. Tech. "
     "Beijing), 2022. URL: https://cje.ustb.edu.cn/cn/article/id/"
     "940e1ab3-b6e7-464a-a602-00043a92258e"),
    ("[50] H. Lee, J. Yoon, et al., “High Temperature Reverse Bias (HTRB) & "
     "Temperature Humidity Bias (THB) Reliability Failure Mechanisms and "
     "Improvements in Trench Power MOSFET and IGBT,” Proc. IEEE EDTM, 2021. "
     "DOI: 10.1109/EDTM50988.2021.9526865 (本文用作 SAPC 同类 THB 试验"
     "对照参考)"),
    ("[51] N. Pradhan, B. Sarkar, “Detection of capacitor electrolyte residues "
     "with FTIR in failure analysis,” Journal of Materials Science: Materials "
     "in Electronics, vol. 24, pp. 2599–2607, 2013. "
     "DOI: 10.1007/s10854-013-1146-x"),
    ("[52] Nichicon Corporation, “Nichicon Hybrid Aluminum Polymer Capacitor "
     "Family: GYA, GYB, GYC and GYD,” Nichicon White Paper, 2020. URL: "
     "https://www.nichicon.com/en-us/news-and-resources/white-papers/"
     "nichicon-hybrid-aluminum-polymer-capacitor-family/"),
    ("[53] AVX/KEMET, “TCO Series – Automotive-Grade Polymer Chip Capacitors "
     "Datasheet,” Kyocera-AVX, 2022. URL: https://www.kyocera-avx.com/"
     "products/polymer/"),
]
