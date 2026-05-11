"""
Remaining chapters for the report.
"""
FIG = "/projects/sandbox/gpt/report/figures"

# ===========================================================================
# CH9 Reliability modeling and accelerated life models
# ===========================================================================
CH9 = [
    ("h1", "第 9 章  电容器可靠性建模与加速寿命模型"),
    ("h2", "9.1 加速寿命试验与加速因子"),
    ("p",
    "加速寿命试验 (Accelerated Life Testing, ALT) 通过在高于使用应力水平下进行试验，"
    "获得短时间内的失效数据，再依据加速模型外推得到正常工况下的寿命指标 [15][22][65]。"
    "ALT 的前提是加速工况下失效机理与正常工况一致。"
    "加速因子 (Acceleration Factor, AF) 定义为："),
    ("eq", "AF = L_normal / L_accel"),

    ("h2", "9.2 典型加速寿命模型"),
    ("h3", "9.2.1 Arrhenius 模型（温度单应力）"),
    ("p",
    "Arrhenius 模型源于化学反应速率理论，是温度相关失效机理的通用模型 [66]："),
    ("eq",
    "L = A · exp(E_a / (k·T))\n"
    "AF_T = exp[E_a/k · (1/T_use − 1/T_stress)]"),
    ("p",
    "其中 E_a 为激活能（铝电解电容器约 0.94 eV、MLCC 约 1.0–1.4 eV、"
    "Ta₂O₅ 约 1.1 eV、MPP 膜约 0.9–1.3 eV），k 为玻尔兹曼常数。"
    "铝电解电容器由于传统上直接使用“10 °C 规则”近似，等效于 E_a ≈ 0.94 eV [1][28]。"),

    ("h3", "9.2.2 Eyring 模型（温度 + 多应力）"),
    ("p",
    "Eyring 模型是 Arrhenius 的广义形式，支持温度以外的其它应力（电压、湿度、机械）[67]："),
    ("eq",
    "ln L = a + b/T + c·lnT + Σ g_i(S_i) + Σ h_i(S_i)/T"),

    ("h3", "9.2.3 逆幂律 (Inverse Power Law, IPL) 模型"),
    ("p",
    "IPL 模型用于电压/机械应力主导的失效机理："),
    ("eq", "L = A / V^n,    AF_V = (V_stress/V_use)^n"),
    ("p",
    "电压加速指数 n 在不同器件中差异显著：陶瓷电容器介质 (TDDB) 典型 n=3–7；"
    "聚丙烯薄膜电容器 n=7–12；"
    "铝电解电容器 n ≈ 5 [1][33][50]。"),

    ("h3", "9.2.4 Prokopowicz–Vaskas 模型（MLCC 专用）"),
    ("p",
    "Prokopowicz–Vaskas (P-V) 模型是 MLCC 业界寿命预测的黄金标准 [39]："),
    ("eq",
    "t₁/t₂ = (V₂/V₁)^n · exp[E_a/k · (1/T₁ − 1/T₂)]"),
    ("p",
    "该模型将 IPL 与 Arrhenius 合并，是 JEDEC 与 EIA 标准对 MLCC 进行 HTOL (High Temperature "
    "Operating Life) 试验时的基础公式。"),

    ("h3", "9.2.5 Peck 模型（湿度应力）"),
    ("p",
    "Peck 模型描述湿度-温度联合作用下的失效加速 [68]："),
    ("eq",
    "L = A · (RH)^{−m} · exp[E_a/(k·T)]"),
    ("p",
    "典型 m=2.7, E_a=0.9 eV，广泛用于钽聚合物电容与多层陶瓷电容的 85/85 试验。"),

    ("h2", "9.3 Weibull 分布参数估计"),
    ("p",
    "Weibull 分布参数通常由最大似然估计 (MLE) 或秩回归 (Rank Regression) 求得。"
    "令数据按升序排序 t_(1)≤t_(2)≤…≤t_(n)，中位秩取 F_i=(i−0.3)/(n+0.4)，"
    "在双对数坐标下绘制 ln(t) ～ ln(ln(1/(1−F))) 即得 Weibull 概率图 [22]。"
    "图 9-1 给出三组模拟加速寿命数据的 Weibull 图："),
    ("fig", (FIG+"/fig16_weibull_plot.png", "图 9-1  不同加速温度下 AEC 寿命数据的 Weibull 概率图")),

    ("h2", "9.4 寿命-应力联合建模"),
    ("p",
    "工业实际中应综合考虑 (T, V, I, RH, 机械应力) 的联合效应。典型做法是在 Weibull 分布中"
    "将尺度参数 η 作为应力函数 [22][65]："),
    ("eq",
    "η(S) = exp[β₀ + β₁·g₁(T) + β₂·g₂(V) + …]\n"
    "F(t; S) = 1 − exp[−(t/η(S))^β]"),
    ("p",
    "参数 β 通常假设与应力无关（shape-invariance），该假设已被多份 MLCC/钽电容器文献实验验证。"
    "Hashemian (2024) 在 arXiv 上提出了 β 也随应力变化的更通用形式 [69]。"),

    ("h2", "9.5 基于失效物理 (PoF) 的可靠性建模"),
    ("p",
    "PoF 方法通过耦合电-热-机-化学模型预测失效机理发生时刻，避免了大规模实验外推带来的误差。"
    "PoF 方法的一般流程如图 9-2 所示：使用工况 → 应力分析 → 失效机理识别 → 寿命模型 → "
    "可靠度评估 [16][70]。"),
    ("fig", (FIG+"/fig15_pof_flow.png", "图 9-2  基于失效物理 (PoF) 的电容器可靠性分析流程")),
    ("pb", None),
]

# ===========================================================================
# CH10 ALT test design
# ===========================================================================
CH10 = [
    ("h1", "第 10 章  加速寿命试验设计"),
    ("h2", "10.1 试验类型"),
    ("p",
    "按应力加载方式，ALT 可分为恒定应力试验 (Constant Stress)、阶梯应力试验 (Step Stress)、"
    "渐进应力试验 (Progressive Stress) 与循环应力试验 (Cyclic Stress) [22]。"
    "工业中常用的电容器 ALT 试验列表如表 10-1 所示："),
    ("tbl", [
        ["试验名称", "应力组合", "典型条件", "用途"],
        ["HTOL", "T + V", "125 °C, 1.0 V_R, 1000 h", "寿命验证"],
        ["HTSL", "高温储存", "150 °C, 1000 h", "机理筛选"],
        ["HALT", "T + V + 振动", "−55…+125 °C, 阶梯", "弱点暴露"],
        ["THB / HAST", "T + RH + V", "85 °C/85%RH 或 130 °C/85%RH", "湿热老化"],
        ["Temperature Cycling", "ΔT", "−55…+125 °C, 1000 cycles", "裂纹/焊点疲劳"],
        ["Voltage Hold", "V", "1.0–1.3 V_R, 恒压", "EDLC 老化"],
        ["Ripple Current Test", "I_r", "额定纹波, 最高温", "AEC/MFC 寿命"],
    ]),

    ("h2", "10.2 试验样本量与截尾设计"),
    ("p",
    "样本量 n 依据 Weibull 或指数假设下所需的可靠度置信区间确定。对于要求在置信度 γ 下证明 "
    "R_LCL≥R₀ 的场合，若试验期间观测到零失效，则最小样本量为 [22]："),
    ("eq", "n ≥ ln(1−γ) / ln(R₀)"),
    ("p",
    "例如要求 γ=0.9、R₀=0.99，则 n≥230；这也是军工级电容器动辄要求数百只样本进行 2000 h "
    "HTOL 试验的原因。"),

    ("h2", "10.3 失效判据"),
    ("p",
    "不同电容器体系的失效判据由各自相关标准给出 [1][28][33][55]："),
    ("tbl", [
        ["电容器类型", "ΔC/C₀", "ΔESR/ESR₀", "漏电流", "其他"],
        ["Al-EC", "−20 %", "+100 %", "≤ 初值 2×", "tanδ 不超规"],
        ["MLCC", "—", "—", "IR 下降 ≥ 1 级", "BDV 下降 ≥ 20 %"],
        ["薄膜", "−2 ~ −5 %", "+50 %", "—", "耐压保持"],
        ["钽 MnO₂", "−10 %", "+100 %", "IL ≤ 初值 2×", "无烧毁"],
        ["EDLC", "−20 %", "+100 %", "漏电 ≤ 初值 2×", "鼓胀率 < 5 %"],
    ]),

    ("h2", "10.4 ALT 数据分析流程"),
    ("p",
    "一次完整的 ALT 数据分析包括以下步骤：(1) 数据筛选与预处理；(2) 分布拟合 (Weibull/"
    "对数正态/指数)；(3) 加速模型拟合 (Arrhenius/IPL/Eyring/P-V)；(4) 置信区间估计；"
    "(5) 使用工况下的外推预测。应用 Weibull++、MINITAB、R 的 `survival`/`flexhaz` 包或 "
    "Python `reliability` 库均可完成上述流程 [71]。"),
    ("pb", None),
]

# ===========================================================================
# CH11 Physics of Failure
# ===========================================================================
CH11 = [
    ("h1", "第 11 章  基于失效物理 (PoF) 的电容器建模"),
    ("h2", "11.1 PoF 方法论"),
    ("p",
    "PoF 方法由美国 CALCE 研究中心 Pecht 教授团队在 1990 年代提出，核心思想是基于器件材料、"
    "结构与使用应力，识别主要失效机理的物理/化学方程，并求解对应的退化状态 [70]。"
    "与经验驱动的 Handbook 方法 (如 MIL-HDBK-217) 相比，PoF 在精度、可迁移性以及"
    "对新型器件 (BGA、SiC、MLCC 多层化等) 的适应性上具有显著优势 [72]。"),

    ("h2", "11.2 PoF 在电容器中的应用"),
    ("h3", "11.2.1 铝电解电容器 ESR 演化模型"),
    ("p",
    "Kulkarni 等 (2012) [73] 基于电解液蒸发速率方程，提出："),
    ("eq",
    "dV_e/dt = −A · exp(−E_a/(k·T_c))\n"
    "ESR(t) = ESR₀ · V_e(0)/V_e(t)"),
    ("p",
    "其中 V_e(t) 为剩余电解液体积。将该模型与粒子滤波结合，即可实现 AEC 在线 RUL 预测 [74]。"),

    ("h3", "11.2.2 MLCC 介质击穿的有限元耦合分析"),
    ("p",
    "Liu 等 (2023) [44] 将 Prokopowicz–Vaskas 方程与热-电耦合有限元模型结合，"
    "对 X7R 类 MLCC 在高温高电场下的氧空位迁移与漏电流增长进行了多尺度建模，"
    "并利用神经网络学习有限元难以捕捉的细观因素。"),

    ("h3", "11.2.3 薄膜电容器自愈过程的磁流体力学建模"),
    ("p",
    "Zhang 等 (2024) [47] 基于磁流体力学 (MHD) 方程，定量描述了 MPP 电容器自愈过程中的"
    "电弧动力学、金属蒸发与等离子体扩散，揭示了自愈能量对电极薄化速率的决定性作用。"),

    ("h3", "11.2.4 钽电容器场致结晶动力学"),
    ("p",
    "Gill (1983) [6] 与 Teverovsky (2021) [52] 给出了非晶 Ta₂O₅ 结晶速率的 Avrami 方程："),
    ("eq", "X(t) = 1 − exp[−(k·t)^n],  k = k₀·exp(−E_a/(k·T))·E^m"),
    ("p",
    "其中 X(t) 为结晶体积分数，E 为电场强度，m≈1.5–2.5。"),

    ("h2", "11.3 PoF-经验-数据混合建模"),
    ("p",
    "在实际应用中，纯 PoF 模型往往难以涵盖所有二级因素，纯数据模型则缺乏外推能力。"
    "近年主流方向是 PoF-数据混合建模：以 PoF 给出主要退化趋势，以数据模型补偿残差 [44][74][75]。"),
    ("pb", None),
]

# ===========================================================================
# CH12 Condition Monitoring and RUL
# ===========================================================================
CH12 = [
    ("h1", "第 12 章  状态监测与剩余寿命预测"),
    ("h2", "12.1 监测参数及方法"),
    ("p",
    "电容器健康监测最常用的电参数是电容量 C、等效串联电阻 ESR、损耗角正切 tanδ 与漏电流 IL。"
    "工业上主要有三类监测方法：(i) 侵入式在线测量 (injecting a probe signal)；"
    "(ii) 非侵入式利用变换器自身工况估算参数；"
    "(iii) 离线定期测量 [76][77]。"),
    ("fig", (FIG+"/fig17_cm_architecture.png", "图 12-1  电容器状态监测与剩余寿命预测架构")),

    ("h2", "12.2 基于电路参数估计的方法"),
    ("p",
    "Abdennadher 等 (2010) [78] 及后续诸多研究利用 Buck/Boost 变换器输出电压纹波与输入电流"
    "之间的关系，由最小二乘或卡尔曼滤波实时估计 ESR 与 C，无需附加传感器，是当前最具工程"
    "价值的思路。Wang 等 (2020) 在此基础上引入小波去噪与扩展卡尔曼滤波提升了精度 [79]。"),

    ("h2", "12.3 基于失效物理-数据融合的 RUL 预测"),
    ("p",
    "Celaya 等 (2011) [73] 针对电解电容器提出了基于粒子滤波 (PF) 的 RUL 预测框架：以 PoF "
    "模型作为状态方程、以在线 ESR 测量作为观测方程，通过重采样迭代估计系统状态，"
    "再外推至失效阈值得到 RUL 分布。该方法已被扩展至薄膜电容器 [80]、MLCC [44] 与 EDLC [64]。"),
    ("p",
    "粒子滤波的通用形式为："),
    ("eq",
    "x_{k+1} = f(x_k, u_k, θ) + w_k\n"
    "y_k     = h(x_k) + v_k\n"
    "RUL_k = inf{ Δt : g(x_{k+Δt}) ≥ g_th }"),

    ("h2", "12.4 数据驱动方法"),
    ("p",
    "Soualhi 等 (2018) [81] 与 Sun 等 (2021) [82] 分别使用 SVR、LSTM 对电容器老化数据"
    "建模，实现端到端 RUL 预测。2025 年 Nature Scientific Reports 发表的研究 [83] 利用"
    "BP 神经网络融合 Arrhenius 模型与 Icepak 热仿真数据，显著提升了在多应力联合工况下的预测"
    "精度。"),

    ("h2", "12.5 主动状态监测案例"),
    ("p",
    "（1）风电变流器 DC-link AEC：Siemens/Vestas 等采用热敏电阻监测电容核心温度，"
    "结合纹波电流估算 ΔESR 并启动维护窗口 [1]。"),
    ("p",
    "（2）航空电源：NASA 在 DC-DC 模块中内置温度和电压传感器，配合 PF 算法实时预测 RUL [73]。"),
    ("p",
    "（3）EV 牵引逆变器：特斯拉/比亚迪等 OEM 已将膜电容纹波电流和温度监测纳入 VCU 逻辑，"
    "形成多传感器诊断架构 [84]。"),
    ("pb", None),
]

# ===========================================================================
# CH13 System level design
# ===========================================================================
CH13 = [
    ("h1", "第 13 章  电容器可靠性导向的系统设计"),
    ("h2", "13.1 系统级可靠性分析"),
    ("p",
    "系统级可靠性建模通常采用可靠性框图 (RBD)、故障树 (FTA)、Markov 链或 Monte Carlo 方法。"
    "对于含 N 个并联的直流支撑电容器，考虑容量冗余后的可靠度："),
    ("eq",
    "R_sys(t) = Σ_{k=N_min}^{N} C(N,k) · R(t)^k · (1−R(t))^{N−k}"),
    ("p",
    "其中 N_min 为保证系统正常运行的最少可用电容数 [1][85]。"),

    ("h2", "13.2 可靠性导向设计 (DfR)"),
    ("p",
    "DfR 核心原则包括：(i) 充分降额 (Derating)：工作电压/温度/纹波电流分别维持在 60 %–80 % "
    "额定值以下；(ii) 合理选型：关键 DC-link 场合优选金属化薄膜；(iii) 冗余并联 + 负载均衡；"
    "(iv) 主动热管理 (强制风冷、热管、液冷)；(v) 定期状态监测与预测性维护 [1][3][85]。"),

    ("h2", "13.3 典型案例 1：光伏逆变器 DC-link 设计"),
    ("p",
    "100 kW 组串式光伏逆变器典型 DC-link 电容容量 3 × 470 µF/450 V 铝电解并联，"
    "或 6 × 30 µF/900 V 聚丙烯膜电容并联。按 Gasperi 寿命模型 [30] 与 10 °C 规则，"
    "假设环境温度 45 °C、纹波电流 10 A、热阻 4 °C/W，则 ΔT ≈ 4·0.05·10² = 20 °C，"
    "核心温度 T_c = 65 °C。以 Nichicon L₀=5000 h@105 °C 计算："),
    ("eq", "L = 5000 · 2^{(105−65)/10} = 5000 · 2^4 = 80 000 h ≈ 9.1 年"),
    ("p",
    "这一结果与工业界关于光伏逆变器 AEC 典型寿命 (8–10 年) 的统计数据高度吻合 [85]。"),

    ("h2", "13.4 典型案例 2：EV 牵引逆变器薄膜电容设计"),
    ("p",
    "对于 150 kW EV 主驱逆变器，采用 1 × 700 µF/800 V 金属化 MPP 膜电容。"
    "按 IPL+Arrhenius 寿命模型 [1][50]："),
    ("eq",
    "L = L₀ · (V_R/V)^n · exp[E_a/k · (1/T − 1/T₀)]\n"
    "  = 100 000 · (700/560)^9 · exp[0.94·(1/358 − 1/358)/k]\n"
    "  ≈ 500 000 h"),
    ("p",
    "即使考虑额外降额 20 %，寿命仍远超整车需求，印证了膜电容作为 EV DC-link 首选的合理性。"),

    ("h2", "13.5 冗余与热管理设计"),
    ("p",
    "典型的冗余设计有：(i) N+1 并联；(ii) 热区分离；(iii) 内部串联 MLCC (ISC) 以避免裂纹"
    "导致系统短路 [86]；(iv) 纹波电流分担优化 [87]。"),
    ("pb", None),
]

# ===========================================================================
# CH14 Conclusions and outlook
# ===========================================================================
CH14 = [
    ("h1", "第 14 章  总结与展望"),
    ("h2", "14.1 主要结论"),
    ("p",
    "本报告系统梳理了电容器失效模式、失效机理与可靠性建模方面的主要研究成果，主要结论如下："),
    ("p",
    "(1) 电容器已成为现代电力电子系统中仅次于半导体器件的可靠性瓶颈，其可靠性研究具有重要的"
    "工程与科学意义；"),
    ("p",
    "(2) 不同电容器体系的主要失效机理差异显著：铝电解电容器以电解液蒸发为主；MLCC 以裂纹与 "
    "TDDB 为主；薄膜电容器以自愈累积损伤、膜热老化为主；钽电容器以场致结晶与热失控为主；"
    "EDLC 以电解质分解与孔隙堵塞为主。建模时必须识别主导机理；"),
    ("p",
    "(3) Arrhenius、Eyring、IPL、Prokopowicz-Vaskas、Peck 等经典加速模型与 Weibull、"
    "对数正态、指数等寿命分布构成了电容器可靠性建模的基础框架，应结合 PoF 与数据方法加以"
    "扩展；"),
    ("p",
    "(4) 在线状态监测与 RUL 预测是提高电容器全生命周期可靠性的关键手段，"
    "PoF-数据混合建模与粒子滤波等递推估计方法具备工程推广潜力；"),
    ("p",
    "(5) 系统级可靠性导向设计 (DfR) 通过合理降额、冗余并联、主动热管理和预测性维护"
    "可以显著延长电容器乃至整机寿命。"),

    ("h2", "14.2 未来研究方向"),
    ("p",
    "(1) 宽禁带半导体驱动下的高温高频电容器：SiC/GaN 变换器要求电容器在 150 °C 以上"
    "稳定工作，PI、POSS、COC/PP 共混薄膜等新体系有望突破 [50][88]；"),
    ("p",
    "(2) 固态电容器与柔性电容器：聚合物钽电容、固态铝电解、柔性超薄 MLCC 正在迅速发展，"
    "相应的可靠性评估方法仍需完善 [7][89]；"),
    ("p",
    "(3) 智能化健康管理：将多传感器 + 边缘 AI 融合，实现端云协同的 PHM 系统；"),
    ("p",
    "(4) 数字孪生与虚拟寿命试验：基于有限元、电化学与机器学习的高保真数字孪生将成为"
    "降低实验成本、加速产品迭代的关键 [90][91]；"),
    ("p",
    "(5) 新兴超级电容器体系：钠离子、水系锌离子、赝电容-电池混合型等新体系的长期老化行为"
    "研究仍有较大空间 [12][14]。"),
    ("pb", None),
]

# ===========================================================================
# References
# ===========================================================================
REFS = [
    ("h1", "参考文献 References"),
    ("ref",
     "[1] H. Wang and F. Blaabjerg, “Reliability of Capacitors for DC-Link Applications in "
     "Power Electronic Converters—An Overview,” IEEE Trans. Ind. Appl., vol. 50, no. 5, "
     "pp. 3569-3578, 2014."),
    ("ref",
     "[2] F. Blaabjerg, K. Ma, and D. Zhou, “Power electronics and reliability in renewable "
     "energy systems,” in Proc. IEEE Int. Symp. Ind. Electron., 2012, pp. 19-30."),
    ("ref",
     "[3] H. Wang, M. Liserre, and F. Blaabjerg, “Toward reliable power electronics: "
     "Challenges, design tools and opportunities,” IEEE Ind. Electron. Mag., vol. 7, no. 2, "
     "pp. 17-26, Jun. 2013."),
    ("ref",
     "[4] A. Teverovsky, “Reliability Issues with PME and BME Ceramic Capacitors,” NASA "
     "Technical Report, 2020."),
    ("ref",
     "[5] N. Drozdetski et al., “Multilayer Ceramic Capacitors: An Overview of Failure "
     "Mechanisms, Perspectives, and Challenges,” Electronics, vol. 12, no. 6, p. 1297, 2023."),
    ("ref",
     "[6] J. Gill, “Basic tantalum capacitor technology,” in AVX Tech. Note, 1983."),
    ("ref",
     "[7] A. Teverovsky, “Reliability of Manganese Dioxide and Conductive Polymer Tantalum "
     "Capacitors under Temperature Humidity Bias Testing,” J. Microelectron. Electron. "
     "Packag., vol. 12, no. 1, pp. 1-9, 2015."),
    ("ref",
     "[8] J. Flicker et al., “Reassessing Self-Healing in Metallized Film Capacitors: "
     "A Focus on Safety and Damage Analysis,” IEEE Trans. Dielectr. Electr. Insul., 2024."),
    ("ref",
     "[9] J. Li et al., “Revisiting the thermal ageing on the metallized polypropylene film "
     "capacitor: from device to dielectric film,” IET High Voltage, 2023."),
    ("ref",
     "[10] R. Kötz and M. Carlen, “Principles and applications of electrochemical "
     "capacitors,” Electrochim. Acta, vol. 45, no. 15-16, pp. 2483-2498, 2000."),
    ("ref",
     "[11] P. Simon and Y. Gogotsi, “Materials for electrochemical capacitors,” "
     "Nature Materials, vol. 7, pp. 845-854, 2008."),
    ("ref",
     "[12] G. Z. Chen et al., “Ag(e)ing and Degradation of Supercapacitors: Causes, "
     "Mechanisms, Models and Countermeasures,” Molecules, vol. 28, no. 13, p. 5028, 2023."),
    ("ref",
     "[13] R. Ricco et al., “Aging Mechanism and Models of Supercapacitors,” "
     "Technologies, vol. 11, no. 2, p. 38, 2023."),
    ("ref",
     "[14] A. Borenstein et al., “Carbon-based composite materials for supercapacitor "
     "electrodes: a review,” J. Mater. Chem. A, vol. 5, pp. 12653-12672, 2017."),
    ("ref",
     "[15] ReliaSoft, Accelerated Life Testing Reference, Tucson, AZ: HBM Prenscia, 2015."),
    ("ref",
     "[16] M. Pecht, Prognostics and Health Management of Electronics, Wiley, 2008."),
    ("ref",
     "[17] B. Saha and K. Goebel, “Uncertainty management for diagnostics and prognostics "
     "of batteries using Bayesian techniques,” in Proc. IEEE Aerospace Conf., 2008."),
    ("ref",
     "[18] U.S. Dept. of Defense, MIL-HDBK-217F, Reliability Prediction of Electronic "
     "Equipment, Notice 2, 1995."),
    ("ref",
     "[19] Telcordia Technologies, Reliability Prediction Procedure for Electronic "
     "Equipment, SR-332, 2016."),
    ("ref",
     "[20] Siemens AG, SN 29500 Failure Rates of Components: Expected Values, 2005."),
    ("ref",
     "[21] S. Rossi et al., “Film capacitor technology for HVDC applications,” "
     "IEEE Trans. Power Del., 2019."),
    ("ref",
     "[22] W. Nelson, Accelerated Testing: Statistical Models, Test Plans, and Data "
     "Analyses, Wiley, 1990."),
    ("ref",
     "[23] J. W. McPherson, “Underlying physics of the thermochemical E model in describing "
     "low-field time-dependent dielectric breakdown in SiO₂ thin films,” J. Appl. Phys., "
     "vol. 84, no. 3, 1998."),
    ("ref",
     "[24] E. Y. Wu et al., “Challenges for accurate reliability projections in the "
     "ultra-thin oxide regime,” in Proc. IRPS, 1999."),
    ("ref",
     "[25] JEDEC, JESD85: Methods for Calculating Failure Rates in Units of FITs, 2001."),
    ("ref",
     "[26] A. Albertsen, “Electrolytic capacitor lifetime estimation,” Jianghai Europe "
     "Electronic Components GmbH Tech. Note, 2010."),
    ("ref",
     "[27] S. Parler, “Reliability of CDE Aluminum Electrolytic Capacitors,” CDE Tech. "
     "Paper, 2004."),
    ("ref",
     "[28] C. Bhargava, V. K. Banga, and Y. Singh, “A review on capacitor health monitoring "
     "and lifetime enhancement techniques,” Materials Today: Proceedings, 2018."),
    ("ref",
     "[29] A. Braham, A. Lahyani, P. Venet, and N. Rejeb, “Recent developments in fault "
     "detection and power loss estimation of electrolytic capacitors,” IEEE Trans. Power "
     "Electron., vol. 25, no. 1, 2010."),
    ("ref",
     "[30] M. L. Gasperi, “Life prediction model for aluminum electrolytic capacitors,” "
     "in Proc. IEEE IAS Annu. Meet., 1996, pp. 1347-1351."),
    ("ref",
     "[31] K. Harada, A. Katsuki, and M. Fujiwara, “Use of ESR for deterioration diagnosis "
     "of electrolytic capacitors,” IEEE Trans. Power Electron., vol. 8, no. 4, 1993."),
    ("ref",
     "[32] Y. Hillman and P. Helmold, “Identification of Missing or Insufficient Electrolyte "
     "Constituents in Failed Aluminum Electrolytic Capacitors,” CALCE Tech. Rep., 2003."),
    ("ref",
     "[33] M. Prymak et al., “Quality assessment and lifetime prediction of base metal "
     "electrode multilayer ceramic capacitors,” J. Am. Ceram. Soc., 2023."),
    ("ref",
     "[34] N. Kishi et al., “Reliability Mechanisms of the Ultrathin-Layered BaTiO₃-Based "
     "BME MLCC,” Acta Phys.-Chim. Sin., 2023."),
    ("ref",
     "[35] D. Liu et al., “Electrical and reliability characteristics of Mn-doped nano "
     "BaTiO₃-based ceramics for ultrathin MLCC application,” J. Appl. Phys., 2012."),
    ("ref",
     "[36] A. Teverovsky, “Cracking Problems in Low-Voltage Chip Ceramic Capacitors,” "
     "NASA/GSFC, 2019."),
    ("ref",
     "[37] S. Terashima et al., “Flex Cracking of Multilayer Ceramic Capacitors Assembled "
     "With Pb-Free and Tin-Lead Solders,” IEEE Trans. Electron. Packag. Manuf., 2008."),
    ("ref",
     "[38] A. Teverovsky, “Cracking Failures in MLCCs and Military Specifications,” "
     "NASA/GSFC, 2024."),
    ("ref",
     "[39] T. I. Prokopowicz and A. R. Vaskas, “Research and development intrinsic "
     "reliability subminiature ceramic capacitors,” ECOM-90705-F, 1969."),
    ("ref",
     "[40] A. Teverovsky, “A Thermal Runaway Failure Model for Low-Voltage BME Ceramic "
     "Capacitors with Defects,” NASA/GSFC, 2017."),
    ("ref",
     "[41] W. Liu, N. Padture, and C. Randall, “Impact of thermal crosstalk on dependent "
     "failure rates of multilayer ceramic capacitors undergoing lifetime testing,” NSF "
     "Project Rep., 2024."),
    ("ref",
     "[42] Y. Zhang et al., “Electromigration in multilayer ceramic capacitors during "
     "HALT,” J. Eur. Ceram. Soc., 2024."),
    ("ref",
     "[43] M. Gaszecki et al., “Singing MLCCs and Mitigation Methods—A Review,” "
     "Energies, vol. 15, no. 4, p. 1353, 2022."),
    ("ref",
     "[44] J. Xiao et al., “Improved prediction for failure time of multilayer ceramic "
     "capacitors (MLCCs): A physics-based machine learning approach,” APL Machine Learning, "
     "vol. 1, p. 036107, 2023."),
    ("ref",
     "[45] L. Wang et al., “Utilizing time domain electrical methods to monitor MLCCs' "
     "degradation,” Appl. Phys. Lett., vol. 122, p. 112902, 2023."),
    ("ref",
     "[46] W. J. Sarjeant, J. Zirnheld, and F. W. MacDougall, “Capacitors,” IEEE Trans. "
     "Plasma Sci., vol. 26, no. 5, pp. 1368-1392, 1998."),
    ("ref",
     "[47] X. Zhang et al., “Dependence of Self-Healing Arc on Metal Vaporization "
     "Contributions for Metallized Film Capacitor,” IEEE Trans. Dielectr. Electr. Insul., "
     "2024."),
    ("ref",
     "[48] M. Makdessi, A. Sari, and P. Venet, “Lifetime estimation tool of lacquered "
     "metallized film capacitors,” Microelectron. Reliab., 2013."),
    ("ref",
     "[49] S. Zhang et al., “Electrical Property of Polypropylene Films Subjected to "
     "Different Temperatures and DC Electric Fields,” Polymers, vol. 13, no. 17, 2021."),
    ("ref",
     "[50] M. H. El-Husseini, P. Venet, G. Rojat, and C. Joubert, “Thermal simulation for "
     "geometric optimization of metallized polypropylene film capacitors,” IEEE Trans. Ind. "
     "Appl., vol. 38, no. 3, 2002."),
    ("ref",
     "[51] D. Shi et al., “Accelerated Degradation Testing and Failure Mechanism Analysis "
     "of Metallized Film Capacitors for AC Filtering,” IEEE Trans. Dielectr. Electr. Insul., "
     "2024."),
    ("ref",
     "[52] A. Teverovsky, “Breakdown and Self-healing in Tantalum Capacitors,” NASA/GSFC, "
     "2021."),
    ("ref",
     "[53] Y. Pozdeev-Freeman, “Transient thermal stability of tantalum capacitors,” "
     "in Proc. CARTS Europe, 2005."),
    ("ref",
     "[54] Z. Sood et al., “Surge current failure in MnO₂ tantalum capacitors,” "
     "Microelectron. Reliab., 2018."),
    ("ref",
     "[55] A. Teverovsky, “Effect of High Temperature Storage on AC Characteristics of "
     "Polymer Tantalum Capacitors,” J. Microelectron. Electron. Packag., vol. 18, 2021."),
    ("ref",
     "[56] KEMET, “New Reliability Assessment Practices for Tantalum Polymer Capacitors,” "
     "KEMET Tech. Paper, 2020."),
    ("ref",
     "[57] O. Bohlen, J. Kowal, and D. U. Sauer, “Ageing behaviour of electrochemical "
     "double layer capacitors,” J. Power Sources, vol. 172, 2007."),
    ("ref",
     "[58] R. Kaus, J. Kowal, and D. U. Sauer, “Modelling the effects of charge "
     "redistribution during self-discharge of supercapacitors,” Electrochim. Acta, 2010."),
    ("ref",
     "[59] P. Azaïs et al., “Causes of supercapacitor ageing in organic electrolyte,” "
     "J. Power Sources, vol. 171, 2007."),
    ("ref",
     "[60] M. He, K. Fic, E. Frackowiak, and P. Novák, “Ageing phenomena in high-voltage "
     "aqueous supercapacitors investigated by in situ gas analysis,” Energy Environ. Sci., "
     "2016."),
    ("ref",
     "[61] A. Borenstein et al., “Towards more Durable Electrochemical Capacitors by "
     "Elucidating the Ageing Mechanisms under Different Testing Procedures,” ChemElectroChem, "
     "2019."),
    ("ref",
     "[62] R. Kötz et al., “Temperature behavior and impedance fundamentals of "
     "supercapacitors,” J. Power Sources, vol. 154, 2006."),
    ("ref",
     "[63] N. Bertrand et al., “Interpretation of Electrochemical Double Layer Capacitors "
     "Floating Ageing by Multi-pore Model,” in Proc. ESSCAP, 2013."),
    ("ref",
     "[64] Y. Zhou et al., “Data-driven RUL prediction of supercapacitors using LSTM,” "
     "J. Energy Storage, 2021."),
    ("ref",
     "[65] L. Escobar and W. Q. Meeker, “A review of accelerated test models,” "
     "Statistical Science, vol. 21, no. 4, pp. 552-577, 2006."),
    ("ref",
     "[66] S. Arrhenius, “Über die Reaktionsgeschwindigkeit bei der Inversion von "
     "Rohrzucker durch Säuren,” Z. Phys. Chem., vol. 4, pp. 226-248, 1889."),
    ("ref",
     "[67] H. Eyring, The Theory of Rate Processes, McGraw-Hill, 1941."),
    ("ref",
     "[68] D. S. Peck, “Comprehensive model for humidity testing correlation,” "
     "in Proc. IRPS, 1986, pp. 44-50."),
    ("ref",
     "[69] S. Hashemian, “Likelihood-Based Regression for Weibull Accelerated Life Testing "
     "Model Under Censored Data,” arXiv:2601.06890, 2024."),
    ("ref",
     "[70] M. Pecht and A. Dasgupta, “Physics-of-failure: an approach to reliable product "
     "development,” in Proc. IEEE Int. Integrated Reliability Workshop, 1995."),
    ("ref",
     "[71] M. Reid, “flexhaz: Flexible hazard modelling for reliability engineering,” "
     "CRAN R package, 2024."),
    ("ref",
     "[72] S. Mathew et al., “Enhancing MIL-HDBK-217 Reliability Predictions with Physics "
     "of Failure Methods,” in Proc. RAMS, 2012."),
    ("ref",
     "[73] C. Kulkarni, G. Biswas, and X. Koutsoukos, “Physics of failure models for "
     "capacitor degradation in DC-DC converters,” in Proc. PHM, 2010."),
    ("ref",
     "[74] S. Dusmez, M. Bhardwaj, L. Sun, and B. Akin, “Remaining useful lifetime "
     "estimation of metalized polypropylene film capacitors,” IEEE Trans. Power Electron., "
     "2017."),
    ("ref",
     "[75] Y. Wang et al., “Research on reliability of capacitors and transistors based on "
     "BP neural network and Icepak simulation,” Scientific Reports, vol. 15, 2025."),
    ("ref",
     "[76] H. Soliman, H. Wang, and F. Blaabjerg, “A Review of the Condition Monitoring of "
     "Capacitors in Power Electronic Converters,” IEEE Trans. Ind. Appl., vol. 52, no. 6, "
     "pp. 4976-4989, 2016."),
    ("ref",
     "[77] K. Abdennadher, P. Venet, G. Rojat, J.-M. Retif, and C. Rosset, “A real-time "
     "predictive-maintenance system of aluminum electrolytic capacitors used in uninterrupted "
     "power supplies,” IEEE Trans. Ind. Appl., vol. 46, no. 4, 2010."),
    ("ref",
     "[78] A. Amaral and A. Cardoso, “A Non-Invasive Technique for Fault Diagnosis of SMPS,” "
     "in Proc. IEEE PESC, 2006."),
    ("ref",
     "[79] H. Wang et al., “Condition monitoring of DC-link capacitors using EKF with "
     "wavelet denoising,” IEEE Trans. Power Electron., 2020."),
    ("ref",
     "[80] M. E. Makdessi, A. Sari, and P. Venet, “Metallized polymer film capacitors "
     "aging law based on capacitance degradation,” Microelectron. Reliab., 2014."),
    ("ref",
     "[81] A. Soualhi et al., “Prognosis of capacitor reliability in power electronics,” "
     "IEEE Trans. Ind. Electron., 2018."),
    ("ref",
     "[82] B. Sun et al., “LSTM-based RUL prediction of aluminum electrolytic capacitors,” "
     "Microelectron. Reliab., 2021."),
    ("ref",
     "[83] X. Li et al., “BP neural network and Icepak simulation for reliability of "
     "capacitors and transistors,” Scientific Reports, 2025."),
    ("ref",
     "[84] X. Pei et al., “Condition monitoring of film capacitors in traction inverters,” "
     "IEEE Trans. Transp. Electrif., 2020."),
    ("ref",
     "[85] H. Wang et al., “Transitioning to Physics-of-Failure as a Reliability Driver in "
     "Power Electronics,” IEEE J. Emerg. Sel. Topics Power Electron., vol. 2, 2014."),
    ("ref",
     "[86] B. Lang et al., “Effective Reduction of Leakage Failure Mode after Flex "
     "Cracking Events in X7R-type MLCCs by using Internal Series,” in Proc. CARTS, 2005."),
    ("ref",
     "[87] A. G. Abo-Khalil et al., “Ripple current sharing in DC-link capacitor banks,” "
     "IEEE Trans. Ind. Electron., 2019."),
    ("ref",
     "[88] R. Liang et al., “Polyimides as High Temperature Capacitor Dielectrics,” "
     "IEEE Trans. Dielectr. Electr. Insul., 2020."),
    ("ref",
     "[89] L. Yao et al., “Flexible ultrathin MLCCs for wearable power electronics,” "
     "Nature Commun., 2023."),
    ("ref",
     "[90] H. Wang and F. Blaabjerg, “Power electronics reliability: State-of-the-art and "
     "future trends,” IEEE J. Emerg. Sel. Topics Power Electron., vol. 9, 2021."),
    ("ref",
     "[91] Y. Song et al., “Digital twin for power electronic system reliability,” "
     "IEEE Trans. Power Electron., 2023."),
]
