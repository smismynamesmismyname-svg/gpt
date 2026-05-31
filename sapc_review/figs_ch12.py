# -*- coding: utf-8 -*-
"""第1、2章图件：逻辑主线、检索策略、技术定位、SAPC与五类电容器结构。"""
from fig_common import *

# ============ 图1-1 三模块因果主线图 ============
def fig_1_1():
    fig, ax = newfig(9.2, 4.6); noaxis(ax)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 0.4, 1.9, 2.5, 1.2, "器件结构与材料体系\n(阳极/介质/阴极/封装)",
        fc=C["fillA"], fs=10.5, weight="bold")
    box(ax, 3.75, 1.9, 2.5, 1.2, "失效模式\n(开路/容量衰减/ESR上升/击穿/短路)",
        fc=C["fillB"], fs=10.5, weight="bold")
    box(ax, 7.1, 1.9, 2.5, 1.2, "失效机理\n(去掺杂/水合/电化学迁移/分层)",
        fc=C["fillC"], fs=10.5, weight="bold")
    arrow(ax, 2.95, 2.5, 3.7, 2.5, color=C["accent"], lw=2.4)
    arrow(ax, 6.3, 2.5, 7.05, 2.5, color=C["accent"], lw=2.4)
    ax.text(3.32, 2.78, "决定", fontsize=9, color=C["accent"], ha="center")
    ax.text(6.67, 2.78, "对应", fontsize=9, color=C["accent"], ha="center")
    # 反馈箭头
    arrow(ax, 8.35, 1.85, 1.65, 1.2, color="#888888", lw=1.4, style="-|>", ls=(0,(4,3)))
    ax.text(5.0, 0.95, "可靠性表征/失效分析反馈 → 指导结构与材料改进",
            fontsize=9, color="#666666", ha="center")
    ax.text(5.0, 4.35, "图1-1  “器件→失效模式→失效机理”三模块因果主线",
            fontsize=12.5, weight="bold", ha="center")
    save(fig, "fig1_1_causal_chain.png")

# ============ 图1-2 三层文献检索策略 ============
def fig_1_2():
    fig, ax = newfig(8.8, 5.6); noaxis(ax)
    ax.set_xlim(0, 10); ax.set_ylim(0, 8)
    box(ax, 1.2, 6.2, 7.6, 1.1,
        "第①层  主题数据库检索\nIEEE Xplore · ScienceDirect · Web of Science · Springer/Nature · MDPI · AIP · CNKI · 万方",
        fc=C["fillA"], fs=9.5)
    box(ax, 1.2, 4.3, 7.6, 1.1,
        "第②层  引文滚雪球\n奠基性/高被引论文 → 参考文献(后向) + 施引文献(前向) 双向追溯",
        fc=C["fillB"], fs=9.5)
    box(ax, 1.2, 2.4, 7.6, 1.1,
        "第③层  权威机构工程报告\nNASA NEPP(Teverovsky 等) · KEMET · TDK · Murata · Vishay · Panasonic · Nichicon · CDE",
        fc=C["fillC"], fs=9.5)
    arrow(ax, 5.0, 6.15, 5.0, 5.45, lw=2.0)
    arrow(ax, 5.0, 4.25, 5.0, 5.45, lw=0.0, style="-")
    arrow(ax, 5.0, 4.25, 5.0, 3.55, lw=2.0)
    box(ax, 2.4, 0.5, 5.2, 1.1,
        "去重 / 质量筛选 / 三模块归类\n(器件 · 失效模式 · 失效机理)",
        fc="#FFFFFF", fs=9.5, weight="bold")
    arrow(ax, 5.0, 2.35, 5.0, 1.65, lw=2.0)
    ax.text(5.0, 7.7, "图1-2  三层文献检索与归类策略", fontsize=12.5, weight="bold", ha="center")
    save(fig, "fig1_2_search_strategy.png")

# ============ 图1-3 五类电容器技术定位（散点：比容 vs 频率/ESR） ============
def fig_1_3():
    fig, ax = newfig(8.6, 5.6)
    # 横轴：等效串联电阻(相对) 纵轴：体积比容(相对)
    types = ["液态铝电解", "SAPC(聚合物铝)", "MLCC(BME)", "金属化薄膜", "固体钽"]
    esr = [3.2, 0.6, 0.25, 0.9, 1.2]          # 相对ESR(示意)
    vol_cap = [3.6, 2.9, 1.6, 0.5, 3.2]        # 相对体积比容(示意)
    colors = [C["anode"], C["cathode"], C["cer"], C["film"], C["ta"]]
    for x, y, c, t in zip(esr, vol_cap, colors, types):
        ax.scatter(x, y, s=420, c=c, edgecolors="#333", zorder=3, alpha=0.9)
        ax.text(x, y-0.28, t, ha="center", va="top", fontsize=9.2)
    ax.set_xscale("log")
    ax.set_xlabel("相对等效串联电阻 ESR（对数，示意）", fontsize=10.5)
    ax.set_ylabel("相对体积比容 C/V（示意）", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图1-3  五类电容器技术定位（示意，非实测）", fontsize=12.5, weight="bold")
    ax.annotate("SAPC：低ESR + 高比容\n(兼具薄膜的低损耗与铝电解的高容量)",
                xy=(0.6, 2.9), xytext=(0.9, 1.0),
                fontsize=8.8, color=C["cathode"],
                arrowprops=dict(arrowstyle="->", color=C["cathode"]))
    save(fig, "fig1_3_positioning.png", note="作者自绘（示意数据）")

# ============ 图1-4 文献年代分布（示意） ============
def fig_1_4():
    fig, ax = newfig(8.8, 4.8)
    years = list(range(1960, 2026, 5))
    al = [4,6,9,12,15,18,20,19,17,16,15,14,13,12]
    poly = [0,0,0,0,1,3,8,16,28,40,55,72,88,96]
    mlcc = [2,4,7,11,15,20,26,30,33,35,38,42,46,50]
    al = al[:len(years)]; poly = poly[:len(years)]; mlcc = mlcc[:len(years)]
    ax.plot(years, al, "-o", color=C["anode"], label="液态铝电解", ms=4)
    ax.plot(years, poly, "-s", color=C["cathode"], label="导电聚合物/SAPC", ms=4)
    ax.plot(years, mlcc, "-^", color=C["cer"], label="MLCC", ms=4)
    ax.axvspan(2021, 2025, color="#FFF2CC", alpha=0.8, zorder=0)
    ax.text(2023, 92, "近五年\n重点采纳", fontsize=8.5, ha="center", color=C["accent"])
    ax.set_xlabel("年份", fontsize=10.5); ax.set_ylabel("相对文献数量（示意）", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.legend(fontsize=9, loc="upper left")
    ax.set_title("图1-4  三类体系失效研究文献年代分布（示意趋势）", fontsize=12, weight="bold")
    save(fig, "fig1_4_timeline.png", note="作者自绘（示意趋势，非文献计量实测）")

# ============ 图2-1 SAPC 叠层结构示意 ============
def fig_2_1():
    fig, ax = newfig(9.0, 5.6); noaxis(ax)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    # 多层叠片
    x0, y0, w, ht = 1.6, 1.0, 5.2, 0.62
    seq = [("阳极铝箔(腐蚀扩面)", C["anode"]),
           ("Al₂O₃ 介质氧化膜", C["diel"]),
           ("PEDOT 导电聚合物阴极", C["cathode"]),
           ("石墨层", "#555555"),
           ("银浆层", C["metal"])]
    n_unit = 3
    yy = y0
    for u in range(n_unit):
        for name, col in seq:
            hh = ht if "铝箔" in name else ht*0.5
            layer(ax, x0, yy, w, hh, col, "", ec="#444")
            yy += hh
        yy += 0.05
    # 右侧标注
    ax.text(x0+w+0.25, y0+0.31, "阳极铝箔", fontsize=8.6, va="center", color=C["anode"])
    ax.text(x0+w+0.25, y0+0.85, "Al₂O₃介质", fontsize=8.6, va="center", color="#b06a2a")
    ax.text(x0+w+0.25, y0+1.15, "PEDOT阴极", fontsize=8.6, va="center", color=C["cathode"])
    ax.text(x0+w+0.25, y0+1.45, "石墨/银浆", fontsize=8.6, va="center", color="#444")
    # 引脚
    layer(ax, 0.7, 0.6, 0.9, 0.5, C["metal"], "阳极\n引出", fs=8)
    layer(ax, 6.9, 0.6, 0.9, 0.5, C["metal"], "阴极\n引出", fs=8)
    # 封装框
    r = Rectangle((1.4, 0.85), 5.6, yy-0.6, fill=False, ec=C["ink"], lw=1.6, ls="--")
    ax.add_patch(r)
    ax.text(4.2, yy+0.45, "环氧模塑封装", fontsize=9, ha="center", color="#555")
    ax.text(5.0, 5.65, "图2-1  叠层铝固态电容器(SAPC)叠层结构示意", fontsize=12.3, weight="bold", ha="center")
    ax.text(5.0, 0.25, "多个“阳极箔/氧化膜/PEDOT阴极”单元并联叠层，提升体积比容并降低ESR",
            fontsize=8.6, ha="center", color="#666")
    save(fig, "fig2_1_sapc_stack.png")

# ============ 图2-2 阳极箔腐蚀扩面与氧化膜 ============
def fig_2_2():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 4.4))
    for ax in (a1, a2): noaxis(ax); ax.set_xlim(0,10); ax.set_ylim(0,6)
    # 左：腐蚀坑
    a1.add_patch(Rectangle((1,1.2),8,3.6, fc=C["anode"], ec="#444"))
    rng = np.random.default_rng(7)
    for _ in range(46):
        cx = rng.uniform(1.2, 8.8); depth = rng.uniform(0.5, 2.2); wdt = rng.uniform(0.12,0.3)
        a1.add_patch(Rectangle((cx, 4.8-depth), wdt, depth, fc="#7a2f2d", ec="none"))
    a1.text(5, 5.4, "(a) 阳极箔电化学腐蚀扩面", fontsize=10.5, ha="center", weight="bold")
    a1.text(5, 0.6, "隧道/海绵状腐蚀坑使比表面积放大数十倍", fontsize=8.5, ha="center", color="#666")
    # 右：阳极氧化膜厚度~电压
    a2.add_patch(Rectangle((1,1.5),8,1.6, fc=C["anode"], ec="#444"))
    a2.add_patch(Rectangle((1,3.1),8,0.5, fc=C["diel"], ec="#444"))
    a2.annotate("", xy=(9.4,3.1), xytext=(9.4,3.6), arrowprops=dict(arrowstyle="<->"))
    a2.text(9.5, 3.35, "d", fontsize=10)
    a2.text(5, 2.3, "Al 阳极", fontsize=9.5, ha="center", color="white")
    a2.text(5, 3.35, "Al₂O₃ (d ≈ 1.4 nm/V)", fontsize=9, ha="center", color="#7a4a1a")
    a2.text(5, 5.0, "(b) 阳极氧化(formation)成膜", fontsize=10.5, ha="center", weight="bold")
    a2.text(5, 0.7, "膜厚正比于化成电压，决定额定电压与单位面积电容", fontsize=8.2, ha="center", color="#666")
    fig.suptitle("图2-2  阀金属阳极箔的腐蚀扩面与阳极氧化成膜", fontsize=12.3, weight="bold", y=1.0)
    save(fig, "fig2_2_anode_etch_oxide.png")

# ============ 图2-3 PEDOT/PEDOT:PSS 分子与掺杂示意 ============
def fig_2_3():
    fig, ax = newfig(9.0, 5.0); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6)
    # 简化PEDOT主链（噻吩环用五边形）
    def thiophene(cx, cy, col=C["poly"]):
        ang = np.linspace(0.5, 0.5+2*np.pi, 6)
        pts = [(cx+0.42*np.cos(a), cy+0.42*np.sin(a)) for a in ang[:-1]]
        ax.add_patch(Polygon(pts, closed=True, fc=col, ec="#3a2a4a", lw=1.2, alpha=0.85))
    xs = np.arange(1.0, 8.5, 1.05)
    for i, x in enumerate(xs):
        thiophene(x, 3.4)
        if i>0: ax.plot([x-1.05+0.42, x-0.42],[3.4,3.4], color="#3a2a4a", lw=1.4)
        # EDOT 上的乙撑二氧基（简化为顶部小框）
        ax.add_patch(Rectangle((x-0.3, 3.85), 0.6, 0.3, fc="#cdbce0", ec="#3a2a4a", lw=0.8))
    ax.text(4.6, 4.5, "PEDOT 主链（共轭噻吩环，载流子沿链离域）", fontsize=9.2, ha="center", color=C["poly"])
    # PSS 掺杂阴离子
    for x in xs[::2]:
        ax.text(x, 2.4, "SO₃⁻", fontsize=8.5, ha="center", color=C["warn"])
        arrow(ax, x, 2.6, x, 3.0, color=C["warn"], lw=1.0, mut=8)
    ax.text(4.6, 1.9, "PSS⁻ / 磺酸根 等掺杂阴离子（提供空穴、平衡电荷 → 高电导）",
            fontsize=9.2, ha="center", color=C["warn"])
    # 去掺杂箭头
    arrow(ax, 9.0, 3.4, 11.2, 3.4, color=C["ink"], lw=2.0)
    ax.text(10.1, 3.7, "去掺杂/热氧化", fontsize=9, ha="center", color=C["warn"])
    ax.add_patch(Rectangle((9.4,2.7),1.8,0.5, fc="#d9d9d9", ec="#444"))
    ax.text(10.3, 2.95, "电导↓ ESR↑", fontsize=8.6, ha="center")
    ax.text(6.0, 5.55, "图2-3  PEDOT 共轭结构与掺杂—去掺杂示意", fontsize=12.3, weight="bold", ha="center")
    save(fig, "fig2_3_pedot.png")

# ============ 图2-4 阴极工艺演化对比 ============
def fig_2_4():
    fig, ax = newfig(9.4, 4.8); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6)
    cols = [("原位化学氧化聚合\n(EDOT+氧化剂浸渍)", "电导中等\n渗透好\n均匀性一般"),
            ("电化学聚合\n(预镀导电层+电解)", "膜致密\n电导高\n工艺复杂"),
            ("PEDOT:PSS 分散液浸渍\n(预聚高电导分散体)", "电导高\n覆盖均匀\n耐湿待优化")]
    x = 0.6
    for i,(t, feat) in enumerate(cols):
        box(ax, x, 3.4, 3.3, 1.4, t, fc=C["fillC"], fs=9.3, weight="bold")
        box(ax, x, 1.4, 3.3, 1.6, feat, fc="#FFFFFF", fs=9.0)
        arrow(ax, x+1.65, 3.35, x+1.65, 3.05, lw=1.6)
        if i<2: arrow(ax, x+3.35, 4.1, x+3.75, 4.1, color=C["accent"], lw=2.0)
        x += 3.75
    ax.text(6.0, 5.4, "图2-4  导电聚合物阴极制备工艺的演化路线对比", fontsize=12.2, weight="bold", ha="center")
    ax.text(6.0, 0.7, "演化方向：电导率↑、覆盖均匀性↑、对缺陷的“自修复型”绝缘能力↑、耐湿热↑",
            fontsize=8.8, ha="center", color="#666")
    save(fig, "fig2_4_cathode_process.png")

# ============ 图2-5 液态铝电解（卷绕）结构 ============
def fig_2_5():
    fig, ax = newfig(8.6, 5.2); noaxis(ax)
    ax.set_xlim(0,10); ax.set_ylim(0,6)
    # 卷绕同心环
    cx, cy = 5, 3
    cols = [C["anode"], C["diel"], "#cfe2f3", C["metal"], "#cfe2f3"]*3
    for i, r in enumerate(np.linspace(2.2, 0.4, 12)):
        ax.add_patch(Circle((cx,cy), r, fill=False, ec=cols[i%len(cols)], lw=3))
    ax.add_patch(Circle((cx,cy), 2.25, fill=False, ec="#333", lw=1.2))
    ax.text(cx, cy, "电解纸\n(浸渍电解液)", fontsize=8.4, ha="center", va="center")
    ax.text(8.0, 4.6, "阳极箔(Al₂O₃)", fontsize=8.6, color=C["anode"])
    ax.text(8.0, 4.0, "阴极箔", fontsize=8.6, color=C["metal"])
    ax.text(8.0, 3.4, "液态电解液\n(真实阴极)", fontsize=8.6, color="#2a6")
    arrow(ax, 7.9, 4.6, 6.7, 3.9, lw=1.0, mut=8)
    ax.text(5.0, 5.5, "图2-5  液态铝电解电容器（卷绕式）结构示意", fontsize=12.2, weight="bold", ha="center")
    ax.text(5.0, 0.5, "液态电解液充当真实阴极并修复氧化膜缺陷，但存在干涸/挥发寿命瓶颈", fontsize=8.6, ha="center", color="#666")
    save(fig, "fig2_5_wet_al.png")

# ============ 图2-6 MLCC(BME) 结构 ============
def fig_2_6():
    fig, ax = newfig(8.6, 5.2); noaxis(ax)
    ax.set_xlim(0,10); ax.set_ylim(0,6)
    x0,y0,w = 2.2,1.2,5.6
    nh = 9; hh = 0.32
    for i in range(nh):
        y = y0+i*hh*1.15
        layer(ax, x0, y, w, hh, C["cer"], "", ec="#6f7f3a")  # 陶瓷介质
        # 内电极 交错
        if i%2==0:
            layer(ax, x0, y+hh*0.35, w*0.78, hh*0.3, C["metal"], "", ec="none")
        else:
            layer(ax, x0+w*0.22, y+hh*0.35, w*0.78, hh*0.3, C["metal"], "", ec="none")
    # 端电极
    layer(ax, x0-0.5, y0, 0.5, nh*hh*1.15, "#7f6000", "", ec="#444")
    layer(ax, x0+w, y0, 0.5, nh*hh*1.15, "#7f6000", "", ec="#444")
    ax.text(1.2, 3.0, "端电极\n(Cu/Ni/Sn)", fontsize=8.4, ha="center")
    ax.text(5.0, 5.1, "BaTiO₃ 陶瓷介质", fontsize=9, ha="center", color="#6f7f3a")
    ax.text(8.7, 3.0, "Ni 内电极\n(贱金属BME)", fontsize=8.4, ha="center", color="#555")
    ax.text(5.0, 5.65, "图2-6  多层陶瓷电容器(MLCC, BME体系)结构示意", fontsize=11.8, weight="bold", ha="center")
    ax.text(5.0, 0.55, "数百层 BaTiO₃ 介质与 Ni 内电极交替共烧，端电极引出并联", fontsize=8.6, ha="center", color="#666")
    save(fig, "fig2_6_mlcc.png")

# ============ 图2-7 金属化薄膜 + 自愈 ============
def fig_2_7():
    fig, (a1,a2) = plt.subplots(1,2, figsize=(9.2,4.4))
    for ax in (a1,a2): noaxis(ax); ax.set_xlim(0,10); ax.set_ylim(0,6)
    # 左：卷绕薄膜
    a1.add_patch(Rectangle((1.5,1.5),7,0.5, fc=C["film"], ec="#444"))
    a1.add_patch(Rectangle((1.5,2.0),7,0.12, fc=C["metal"], ec="none"))
    a1.add_patch(Rectangle((1.5,2.12),7,0.5, fc=C["film"], ec="#444"))
    a1.add_patch(Rectangle((1.5,2.62),7,0.12, fc=C["metal"], ec="none"))
    a1.text(5,3.4,"PP 介质膜 + 真空蒸镀金属化电极(~20–50 nm)", fontsize=8.6, ha="center")
    a1.text(5,4.6,"(a) 金属化聚丙烯薄膜结构", fontsize=10.5, ha="center", weight="bold")
    a1.text(5,0.7,"超薄金属化层是“自愈”的物理基础", fontsize=8.4, ha="center", color="#666")
    # 右：自愈
    a2.add_patch(Rectangle((1.5,2.2),7,1.6, fc=C["metal"], ec="#444", alpha=0.4))
    a2.add_patch(Circle((5,3.0),0.5, fc="white", ec=C["warn"], lw=1.5))
    for a in np.linspace(0,2*np.pi,10):
        a2.plot([5,5+0.7*np.cos(a)],[3.0,3.0+0.7*np.sin(a)], color=C["warn"], lw=0.8)
    a2.text(5,4.3,"(b) 击穿点金属蒸发隔离(自愈)", fontsize=10.5, ha="center", weight="bold")
    a2.text(5,1.7,"局部弧光使金属化层蒸发退缩→隔离故障点", fontsize=8.0, ha="center", color="#666")
    a2.text(5,1.2,"代价：每次自愈损失微量电容", fontsize=8.0, ha="center", color=C["warn"])
    fig.suptitle("图2-7  金属化聚丙烯薄膜电容器结构与自愈机制", fontsize=12.0, weight="bold", y=1.0)
    save(fig, "fig2_7_film.png")

# ============ 图2-8 固体钽电容器结构 ============
def fig_2_8():
    fig, ax = newfig(8.6,5.2); noaxis(ax)
    ax.set_xlim(0,10); ax.set_ylim(0,6)
    # 多孔钽阳极块
    ax.add_patch(FancyBboxPatch((2.0,1.4),4.5,3.0, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=C["ta"], ec="#2a6f80", lw=1.5))
    rng = np.random.default_rng(3)
    for _ in range(120):
        x=rng.uniform(2.2,6.3); y=rng.uniform(1.6,4.2)
        ax.add_patch(Circle((x,y), rng.uniform(0.04,0.1), fc="#2a6f80", ec="none", alpha=0.5))
    ax.text(4.25,4.0,"多孔Ta阳极(烧结)", fontsize=9, ha="center", color="white")
    ax.text(4.25,3.4,"Ta₂O₅介质(阳极氧化)", fontsize=8.6, ha="center", color="white")
    ax.text(4.25,2.8,"阴极: MnO₂  或  PEDOT聚合物", fontsize=8.8, ha="center", color="#fff", weight="bold")
    # 阴极层
    ax.add_patch(Rectangle((6.5,1.4),0.5,3.0, fc=C["poly"], ec="#444"))
    ax.add_patch(Rectangle((7.0,1.4),0.4,3.0, fc="#555", ec="#444"))
    ax.add_patch(Rectangle((7.4,1.4),0.5,3.0, fc=C["metal"], ec="#444"))
    ax.text(8.6,3.0,"石墨/银\n引出层", fontsize=8.2, ha="center")
    ax.text(1.1,4.2,"阳极引线\n(Ta丝)", fontsize=8.2, ha="center")
    arrow(ax,1.6,4.0,2.3,3.6, lw=1.0, mut=8)
    ax.text(5.0,5.5,"图2-8  固体钽电容器结构示意（MnO₂ / 导电聚合物阴极）", fontsize=11.6, weight="bold", ha="center")
    ax.text(5.0,0.6,"阴极由 MnO₂ 向 PEDOT 聚合物演进：ESR↓、点燃风险↓", fontsize=8.6, ha="center", color="#666")
    save(fig, "fig2_8_tantalum.png")

# ============ 图2-9 五类结构并排对比 ============
def fig_2_9():
    fig, axs = plt.subplots(1,5, figsize=(12.4,3.6))
    titles = ["液态铝电解","SAPC(聚合物铝)","MLCC(BME)","金属化薄膜","固体钽"]
    for ax,t in zip(axs,titles):
        noaxis(ax); ax.set_xlim(0,4); ax.set_ylim(0,6)
        ax.set_title(t, fontsize=10, weight="bold")
    # 液态铝：卷绕
    for r in np.linspace(1.6,0.4,6):
        axs[0].add_patch(Circle((2,3),r, fill=False, ec=[C["anode"],"#cfe2f3"][int(r*10)%2], lw=2.4))
    axs[0].text(2,0.4,"卷绕+液态电解液", fontsize=7.6, ha="center")
    # SAPC 叠层
    yy=1.0
    for _ in range(5):
        axs[1].add_patch(Rectangle((0.7,yy),2.6,0.25, fc=C["anode"], ec="#444")); yy+=0.25
        axs[1].add_patch(Rectangle((0.7,yy),2.6,0.18, fc=C["cathode"], ec="#444")); yy+=0.3
    axs[1].text(2,0.4,"叠层+PEDOT固态阴极", fontsize=7.6, ha="center")
    # MLCC
    yy=1.0
    for i in range(8):
        axs[2].add_patch(Rectangle((0.7,yy),2.6,0.22, fc=C["cer"], ec="#6f7f3a"))
        off=0 if i%2 else 0.6
        axs[2].add_patch(Rectangle((0.7+off,yy+0.07),2.0,0.08, fc=C["metal"], ec="none")); yy+=0.3
    axs[2].text(2,0.4,"陶瓷/Ni 共烧叠层", fontsize=7.6, ha="center")
    # 薄膜
    for i in range(5):
        axs[3].add_patch(Rectangle((0.7,1.0+i*0.5),2.6,0.35, fc=C["film"], ec="#444"))
        axs[3].add_patch(Rectangle((0.7,1.35+i*0.5),2.6,0.06, fc=C["metal"], ec="none"))
    axs[3].text(2,0.4,"卷绕/叠层金属化膜", fontsize=7.6, ha="center")
    # 钽
    axs[4].add_patch(FancyBboxPatch((0.7,1.2),1.8,2.6, boxstyle="round,pad=0.02,rounding_size=0.1", fc=C["ta"], ec="#2a6f80"))
    axs[4].add_patch(Rectangle((2.5,1.2),0.3,2.6, fc=C["poly"], ec="#444"))
    axs[4].add_patch(Rectangle((2.8,1.2),0.3,2.6, fc=C["metal"], ec="#444"))
    axs[4].text(2,0.4,"多孔Ta块+固态阴极", fontsize=7.6, ha="center")
    fig.suptitle("图2-9  五类电容器结构形态并排对比", fontsize=12.5, weight="bold", y=1.02)
    save(fig, "fig2_9_compare_struct.png")

# ============ 图2-10 性能定位雷达图 ============
def fig_2_10():
    cats = ["体积比容","低ESR","耐压","高温能力","耐湿/稳定","成本优势","高频特性"]
    N=len(cats)
    data = {
        "液态铝电解":[5,2,4,2,3,5,2],
        "SAPC":[4,5,3,4,3,3,5],
        "MLCC":[2,5,3,5,4,4,5],
        "薄膜":[1,4,5,4,5,3,4],
        "固体钽":[5,4,3,4,3,2,4],
    }
    cols = {"液态铝电解":C["anode"],"SAPC":C["cathode"],"MLCC":C["cer"],"薄膜":C["film"],"固体钽":C["ta"]}
    ang = np.linspace(0,2*np.pi,N,endpoint=False).tolist(); ang+=ang[:1]
    fig = plt.figure(figsize=(8.0,7.0))
    ax = plt.subplot(111, polar=True)
    ax.set_theta_offset(np.pi/2); ax.set_theta_direction(-1)
    ax.set_xticks(ang[:-1]); ax.set_xticklabels(cats, fontsize=9.5)
    ax.set_yticks([1,2,3,4,5]); ax.set_yticklabels(["1","2","3","4","5"], fontsize=8)
    ax.set_ylim(0,5)
    for k,v in data.items():
        vv=v+v[:1]
        ax.plot(ang, vv, color=cols[k], lw=2, label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.08)
    ax.legend(loc="upper right", bbox_to_anchor=(1.22,1.10), fontsize=9)
    ax.set_title("图2-10  五类电容器综合性能定位雷达图（1低—5高，示意评分）",
                 fontsize=11.8, weight="bold", pad=24)
    save(fig, "fig2_10_radar.png", note="作者自绘（定性示意评分）")

# ============ 图2-11 SAPC 工艺流程 ============
def fig_2_11():
    fig, ax = newfig(11.0, 3.2); noaxis(ax)
    ax.set_xlim(0,14); ax.set_ylim(0,3)
    steps = ["阳极箔\n腐蚀扩面","阳极氧化\n成膜(化成)","裁切/\n赋能修补","导电聚合物\n阴极原位生成","石墨/\n银浆层","叠层/\n并联组装","引线键合\n+模塑封装","老化/\n赋能筛选"]
    x=0.3; w=1.5
    for i,s in enumerate(steps):
        box(ax, x, 1.0, w, 1.1, s, fc=C["fillA"] if i%2==0 else C["fillC"], fs=8.4)
        if i<len(steps)-1: arrow(ax, x+w, 1.55, x+w+0.18, 1.55, color=C["accent"], lw=1.6, mut=10)
        x += w+0.18
    ax.text(7.0, 2.7, "图2-11  SAPC 典型制造工艺流程", fontsize=12.0, weight="bold", ha="center")
    save(fig, "fig2_11_process.png")

if __name__ == "__main__":
    for fn in [fig_1_1,fig_1_2,fig_1_3,fig_1_4,fig_2_1,fig_2_2,fig_2_3,fig_2_4,
               fig_2_5,fig_2_6,fig_2_7,fig_2_8,fig_2_9,fig_2_10,fig_2_11]:
        fn(); print("OK", fn.__name__)
