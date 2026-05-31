# -*- coding: utf-8 -*-
"""第3、4章图件：失效模式与失效机理（示意图 + 示意数据图）。"""
from fig_common import *

# ============ 图3-1 SAPC 失效模式总览（思维导图式） ============
def fig_3_1():
    fig, ax = newfig(10.0, 5.6); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 7)
    box(ax, 4.7, 3.0, 2.6, 1.0, "SAPC\n失效模式", fc=C["cathode"], tc="white", fs=12, weight="bold")
    nodes = [
        ("容量衰减\n(ΔC/C↓)", 0.4, 5.4, C["fillB"]),
        ("ESR 上升\n(损耗↑/发热)", 0.4, 3.1, C["fillB"]),
        ("漏电流增大\n(LC↑)", 0.4, 0.8, C["fillB"]),
        ("开路\n(聚合物失效)", 9.1, 5.4, C["fillC"]),
        ("击穿/短路\n(介质失效)", 9.1, 3.1, C["fillC"]),
        ("机械/封装\n失效(分层)", 9.1, 0.8, C["fillC"]),
    ]
    for t, x, y, c in nodes:
        box(ax, x, y, 2.5, 1.0, t, fc=c, fs=9.5)
    # 连线
    cx, cy = 6.0, 3.5
    for t, x, y, c in nodes:
        tx = x+2.5 if x < 5 else x
        ax.plot([cx, tx], [cy, y+0.5], color="#888", lw=1.3, zorder=0)
    ax.text(6.0, 6.5, "图3-1  SAPC 典型失效模式总览", fontsize=12.5, weight="bold", ha="center")
    save(fig, "fig3_1_sapc_modes.png")

# ============ 图3-2 ESR 退化曲线（湿热偏置, 示意） ============
def fig_3_2():
    fig, ax = newfig(8.6, 5.2)
    t = np.linspace(0, 3000, 200)
    base = 12.0
    for T, col, lbl in [(85, C["cathode"], "85°C/85%RH 偏置"),
                        (105, C["accent"], "105°C 偏置"),
                        (125, C["warn"], "125°C 偏置")]:
        k = 0.00018*np.exp((T-85)/22.0)
        esr = base*(1 + (k*t)**1.8)
        ax.plot(t, esr, color=col, lw=2.2, label=lbl)
    ax.axhline(base*2, ls="--", color="#666", lw=1.2)
    ax.text(120, base*2+1.5, "失效判据: ESR ≥ 2×初始值", fontsize=8.8, color="#444")
    ax.set_xlabel("老化时间 t / h", fontsize=10.5)
    ax.set_ylabel("等效串联电阻 ESR / mΩ", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.legend(fontsize=9, loc="upper left")
    ax.set_ylim(0, base*4)
    ax.set_title("图3-2  SAPC 湿热/高温偏置下 ESR 退化曲线（示意数据）", fontsize=11.6, weight="bold")
    save(fig, "fig3_2_esr_degrade.png", note="作者自绘（示意数据，非实测）")

# ============ 图3-3 容量衰减曲线 ============
def fig_3_3():
    fig, ax = newfig(8.6, 5.2)
    t = np.linspace(0, 3000, 200)
    for T, col, lbl in [(85, C["cathode"], "85°C"), (105, C["accent"], "105°C"), (125, C["warn"], "125°C")]:
        k = 0.00010*np.exp((T-85)/24.0)
        dc = -100*(1-np.exp(-k*t))*0.35
        ax.plot(t, dc, color=col, lw=2.2, label=lbl)
    ax.axhline(-20, ls="--", color="#666", lw=1.2)
    ax.text(120, -22.5, "常见失效判据: ΔC/C ≤ -20%", fontsize=8.8, color="#444")
    ax.set_xlabel("老化时间 t / h", fontsize=10.5)
    ax.set_ylabel("容量变化率 ΔC/C / %", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.legend(fontsize=9, loc="lower left")
    ax.set_title("图3-3  SAPC 容量衰减曲线（示意数据）", fontsize=11.8, weight="bold")
    save(fig, "fig3_3_cap_degrade.png", note="作者自绘（示意数据，非实测）")

# ============ 图3-4 ESR-频率/温度特性 ============
def fig_3_4():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 4.4))
    f = np.logspace(2, 7, 200)
    for name, esr0, col in [("SAPC", 10, C["cathode"]), ("液态铝电解", 60, C["anode"]), ("MLCC", 4, C["cer"])]:
        esr = esr0*(1 + (3e5/f)**0.6) + esr0*0.2
        a1.plot(f, esr, color=col, lw=2, label=name)
    a1.set_xscale("log"); a1.set_yscale("log")
    a1.set_xlabel("频率 f / Hz"); a1.set_ylabel("ESR / mΩ")
    a1.grid(True, which="both", ls=":", color=C["grid"]); a1.legend(fontsize=8.5)
    a1.set_title("(a) ESR–频率特性", fontsize=10.5, weight="bold")
    T = np.linspace(-40, 125, 100)
    a2.plot(T, 60*np.exp(-(T+40)/55), color=C["anode"], lw=2, label="液态铝电解")
    a2.plot(T, 10*(1-0.002*(T-25)), color=C["cathode"], lw=2, label="SAPC")
    a2.set_xlabel("温度 / °C"); a2.set_ylabel("ESR / mΩ")
    a2.grid(True, ls=":", color=C["grid"]); a2.legend(fontsize=8.5)
    a2.set_title("(b) ESR–温度特性", fontsize=10.5, weight="bold")
    fig.suptitle("图3-4  ESR 的频率与温度依赖性对比（示意数据）", fontsize=11.8, weight="bold", y=1.0)
    save(fig, "fig3_4_esr_freq_temp.png", note="作者自绘（示意数据，非实测）")

# ============ 图3-5 液态铝电解寿命-温度（10度法则） ============
def fig_3_5():
    fig, ax = newfig(8.4, 5.2)
    T = np.linspace(40, 105, 100)
    L0, T0 = 2000, 105
    L = L0*2**((T0-T)/10.0)
    ax.plot(T, L, color=C["anode"], lw=2.4)
    ax.set_yscale("log")
    for tt in [45, 65, 85, 105]:
        ll = L0*2**((T0-tt)/10.0)
        ax.scatter([tt],[ll], color=C["warn"], zorder=3)
        ax.text(tt, ll*1.15, f"{int(ll)} h", fontsize=8.2, ha="center")
    ax.set_xlabel("工作温度 / °C", fontsize=10.5)
    ax.set_ylabel("预期寿命 / h（对数）", fontsize=10.5)
    ax.grid(True, which="both", ls=":", color=C["grid"])
    ax.set_title("图3-5  液态铝电解电容器寿命—温度关系（“10°C法则”示意）", fontsize=11.2, weight="bold")
    ax.text(60, L0*2**((T0-60)/10.0)*2.0, "温度每↑10°C，\n寿命约减半", fontsize=9, color=C["warn"])
    save(fig, "fig3_5_wetal_life.png", note="作者自绘（示意，基于经验法则）")

# ============ 图3-6 MLCC 失效模式形貌示意 ============
def fig_3_6():
    fig, axs = plt.subplots(1, 3, figsize=(11.2, 3.8))
    for ax in axs: noaxis(ax); ax.set_xlim(0,10); ax.set_ylim(0,6)
    # (a) 弯曲裂纹
    axs[0].add_patch(Rectangle((1.5,2),7,2, fc=C["cer"], ec="#6f7f3a"))
    axs[0].plot([5,5.6,4.9,5.7],[4,3.2,2.6,2.0], color=C["warn"], lw=2)
    axs[0].annotate("", xy=(8.5,1.6), xytext=(1.5,1.6), arrowprops=dict(arrowstyle="<->", color="#444"))
    axs[0].text(5,1.0,"基板弯曲应力", fontsize=8.5, ha="center")
    axs[0].set_title("(a) 机械弯曲裂纹", fontsize=10.5, weight="bold")
    # (b) 热冲击裂纹
    axs[1].add_patch(Rectangle((1.5,2),7,2, fc=C["cer"], ec="#6f7f3a"))
    for (x0,y0,x1,y1) in [(2.5,4,3.2,2),(7.5,4,6.8,2)]:
        axs[1].plot([x0,x1],[y0,y1], color=C["warn"], lw=1.8)
    axs[1].text(5,1.0,"焊接/回流热应力", fontsize=8.5, ha="center")
    axs[1].set_title("(b) 热冲击/端电极裂纹", fontsize=10.5, weight="bold")
    # (c) 绝缘退化短路通道
    axs[2].add_patch(Rectangle((1.5,2),7,2, fc=C["cer"], ec="#6f7f3a"))
    axs[2].add_patch(Rectangle((1.5,2.8),7,0.12, fc=C["metal"]))
    axs[2].add_patch(Rectangle((1.5,3.2),7,0.12, fc=C["metal"]))
    axs[2].plot([5,5],[2.92,3.2], color=C["warn"], lw=2.5)
    axs[2].text(5,1.0,"氧空位迁移→IR下降", fontsize=8.2, ha="center")
    axs[2].set_title("(c) 绝缘电阻退化/短路", fontsize=10.5, weight="bold")
    fig.suptitle("图3-6  MLCC 典型失效模式形貌示意", fontsize=12.0, weight="bold", y=1.0)
    save(fig, "fig3_6_mlcc_modes.png")

# ============ 图3-7 薄膜电容自愈次数-容量损失 ============
def fig_3_7():
    fig, ax = newfig(8.4, 5.0)
    n = np.arange(0, 1200, 1)
    cap = 100 - 0.012*n - 0.000004*n**2
    ax.plot(n, cap, color=C["film"], lw=2.4)
    ax.fill_between(n, cap, 100, color=C["film"], alpha=0.12)
    ax.axhline(95, ls="--", color="#666")
    ax.text(40, 95.3, "容量损失 5% 失效阈（示意）", fontsize=8.6, color="#444")
    ax.set_xlabel("累计自愈次数", fontsize=10.5)
    ax.set_ylabel("剩余容量 / %", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.set_ylim(90, 101)
    ax.set_title("图3-7  金属化薄膜电容自愈累积导致的容量衰减（示意）", fontsize=11.2, weight="bold")
    save(fig, "fig3_7_film_selfheal.png", note="作者自绘（示意数据，非实测）")

# ============ 图3-8 钽电容浪涌电流-点燃失效 ============
def fig_3_8():
    fig, ax = newfig(8.4, 5.0)
    I = np.linspace(0, 10, 100)
    p_mno2 = 1/(1+np.exp(-(I-4.5)*1.4))
    p_poly = 1/(1+np.exp(-(I-7.5)*1.4))
    ax.plot(I, p_mno2*100, color=C["warn"], lw=2.4, label="MnO$_2$ 阴极")
    ax.plot(I, p_poly*100, color=C["cathode"], lw=2.4, label="导电聚合物阴极")
    ax.set_xlabel("浪涌电流(相对额定) / a.u.", fontsize=10.5)
    ax.set_ylabel("点燃/烧毁失效概率 / %", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.legend(fontsize=9.5)
    ax.set_title("图3-8  固体钽电容浪涌下点燃失效概率（MnO₂ vs 聚合物，示意）", fontsize=10.8, weight="bold")
    ax.text(5.5, 30, "聚合物阴极\n非点燃式失效\n→风险右移", fontsize=8.8, color=C["cathode"])
    save(fig, "fig3_8_ta_ignition.png", note="作者自绘（示意趋势，非实测）")

# ============ 图3-9 五类失效模式谱热图 ============
def fig_3_9():
    fig, ax = newfig(9.6, 5.4)
    modes = ["容量衰减","ESR上升","漏流增大","开路","短路/击穿","点燃/爆炸","机械/分层"]
    types = ["液态铝电解","SAPC","MLCC","薄膜","固体钽"]
    # 0-3 倾向性（示意）
    M = np.array([
        [3,3,2,2,1,1,1],  # 液态铝电解
        [2,3,2,3,2,0,2],  # SAPC
        [1,1,2,1,3,0,3],  # MLCC
        [2,1,1,1,2,1,1],  # 薄膜(自愈式)
        [1,2,2,1,3,2,2],  # 钽
    ], dtype=float)
    im = ax.imshow(M, cmap="OrRd", aspect="auto", vmin=0, vmax=3)
    ax.set_xticks(range(len(modes))); ax.set_xticklabels(modes, rotation=30, ha="right", fontsize=9)
    ax.set_yticks(range(len(types))); ax.set_yticklabels(types, fontsize=9.5)
    for i in range(len(types)):
        for j in range(len(modes)):
            ax.text(j, i, ["低","中","较高","高"][int(M[i,j])], ha="center", va="center", fontsize=8,
                    color="#222" if M[i,j]<2 else "white")
    cb = fig.colorbar(im, ax=ax, ticks=[0,1,2,3], shrink=0.8)
    cb.ax.set_yticklabels(["低","中","较高","高"], fontsize=8)
    ax.set_title("图3-9  五类电容器失效模式倾向谱（定性示意热图）", fontsize=11.6, weight="bold")
    save(fig, "fig3_9_mode_heatmap.png", note="作者自绘（定性示意）")

# ============ 图3-10 Weibull 失效分布图 ============
def fig_3_10():
    fig, ax = newfig(8.4, 5.2)
    rng = np.random.default_rng(11)
    for beta, eta, col, lbl in [(1.2, 1500, C["anode"], "β=1.2 (偏早期失效)"),
                                (2.5, 2200, C["cathode"], "β=2.5 (磨损型)"),
                                (5.0, 2600, C["cer"], "β=5.0 (集中磨损)")]:
        n=60
        u=rng.uniform(0.01,0.99,n)
        x=eta*(-np.log(1-u))**(1/beta)
        x=np.sort(x)
        F=(np.arange(1,n+1)-0.3)/(n+0.4)
        y=np.log(-np.log(1-F))
        ax.plot(np.log(x), y, "o", ms=3.5, color=col, alpha=0.8, label=lbl)
        # 拟合线
        xs=np.array([np.log(x.min()), np.log(x.max())])
        ax.plot(xs, beta*(xs-np.log(eta)), color=col, lw=1.6)
    ax.set_xlabel("ln(寿命 t)", fontsize=10.5)
    ax.set_ylabel("ln(-ln(1-F))", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"]); ax.legend(fontsize=8.8, loc="upper left")
    ax.set_title("图3-10  Weibull 失效分布概率图（形状参数 β 含义，示意）", fontsize=11.0, weight="bold")
    save(fig, "fig3_10_weibull.png", note="作者自绘（示意数据，非实测）")

# ============ 图4-1 PEDOT 去掺杂/热氧化机理 ============
def fig_4_1():
    fig, ax = newfig(10.0, 4.6); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    box(ax, 0.3, 1.8, 2.6, 1.4, "掺杂态 PEDOT⁺\n(高电导, 空穴载流子\n+ 平衡阴离子)", fc=C["fillC"], fs=9.0)
    box(ax, 4.6, 3.0, 2.8, 1.1, "热/湿/电应力\n(O₂、H₂O、温度、偏压)", fc=C["fillB"], fs=8.8)
    box(ax, 4.6, 0.5, 2.8, 1.1, "阴离子脱出 / 链氧化\n(去掺杂 + 共轭断裂)", fc=C["fillB"], fs=8.8)
    box(ax, 9.1, 1.8, 2.6, 1.4, "本征态/氧化降解\nPEDOT⁰\n(电导↓ → ESR↑)", fc="#f2dcdb", fs=9.0)
    arrow(ax, 2.95, 2.7, 4.55, 3.4, color=C["warn"], lw=1.8)
    arrow(ax, 2.95, 2.3, 4.55, 1.1, color=C["warn"], lw=1.8)
    arrow(ax, 7.45, 3.4, 9.05, 2.7, color=C["warn"], lw=1.8)
    arrow(ax, 7.45, 1.1, 9.05, 2.3, color=C["warn"], lw=1.8)
    ax.text(6.0, 4.45, "图4-1  PEDOT 去掺杂与热氧化降解机理示意", fontsize=12.0, weight="bold", ha="center")
    save(fig, "fig4_1_pedot_dedope.png")

# ============ 图4-2 氧化铝介质水合 ============
def fig_4_2():
    fig, ax = newfig(9.4, 4.6); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    ax.add_patch(Rectangle((1,1.4),3.4,2.0, fc=C["diel"], ec="#444"))
    ax.text(2.7,2.4,"致密 Al₂O₃\n阻挡层", ha="center", fontsize=9)
    arrow(ax, 4.6, 2.4, 6.0, 2.4, color=C["accent"], lw=2.0)
    ax.text(5.3, 2.75, "H₂O 侵入", fontsize=8.8, color=C["accent"], ha="center")
    ax.add_patch(Rectangle((6.2,1.4),3.4,2.0, fc="#f6d2a0", ec="#444"))
    ax.text(7.9,2.7,"水合膜\nAlOOH / Al(OH)₃", ha="center", fontsize=8.6)
    ax.text(7.9,1.7,"膜疏松/增厚\n→漏流↑、击穿场强↓", ha="center", fontsize=8.0, color=C["warn"])
    ax.text(6.0, 0.55, "反应示意:  Al₂O₃ + H₂O → 2 AlOOH    (水合使阻挡能力退化)", fontsize=9.2, ha="center", color="#444")
    ax.text(6.0, 4.4, "图4-2  阳极氧化铝介质的水合退化机理示意", fontsize=12.0, weight="bold", ha="center")
    save(fig, "fig4_2_hydration.png")

# ============ 图4-3 电化学迁移 ECM ============
def fig_4_3():
    fig, ax = newfig(9.2, 4.8); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    ax.add_patch(Rectangle((1.2,0.8),1.0,3.0, fc=C["metal"], ec="#444"))
    ax.add_patch(Rectangle((9.8,0.8),1.0,3.0, fc=C["metal"], ec="#444"))
    ax.text(1.7,4.0,"阳极(+)", ha="center", fontsize=9, color=C["warn"])
    ax.text(10.3,4.0,"阴极(-)", ha="center", fontsize=9, color=C["good"])
    ax.add_patch(Rectangle((2.2,1.6),7.6,1.4, fc="#dbeaf5", ec="none", alpha=0.7))
    ax.text(6.0,3.3,"水膜/吸潮表面 (H₂O + 离子污染)", ha="center", fontsize=8.6, color="#356")
    # 枝晶
    xx=2.2; yy=2.3
    pts=[(xx,yy)]
    rng=np.random.default_rng(5)
    for _ in range(28):
        xx+=rng.uniform(0.18,0.30); yy+=rng.uniform(-0.18,0.18); yy=np.clip(yy,1.8,2.9)
        pts.append((xx,yy))
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    ax.plot(xs, ys, color="#555", lw=2.0)
    ax.text(6.0,1.25,"金属离子溶出→迁移→还原沉积→枝晶搭桥→短路", fontsize=8.8, ha="center", color=C["warn"])
    ax.text(6.0,4.4,"图4-3  电化学迁移(ECM)与枝晶生长机理示意", fontsize=12.0, weight="bold", ha="center")
    save(fig, "fig4_3_ecm.png")

# ============ 图4-4 热-电-湿多物理场耦合 ============
def fig_4_4():
    fig, ax = newfig(8.4, 6.0); noaxis(ax)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    tri = [(5.0, 8.3), (1.6, 2.4), (8.4, 2.4)]
    labels = ["热应力 (温度/自发热)", "电应力 (偏压/纹波电流)", "湿应力 (湿度/水分)"]
    cols = [C["warn"], C["accent"], C["cathode"]]
    for (x, y), t, c in zip(tri, labels, cols):
        box(ax, x-1.5, y-0.5, 3.0, 1.0, t, fc="#fff", ec=c, fs=9.0, weight="bold", tc=c)
    pairs = [(0,1,"焦耳热↔ESR"),(1,2,"漏流↔电解/迁移"),(0,2,"温升↔水合/扩散")]
    for i,j,lbl in pairs:
        x1,y1=tri[i]; x2,y2=tri[j]
        arrow(ax,(x1*0.7+x2*0.3),(y1*0.7+y2*0.3),(x1*0.3+x2*0.7),(y1*0.3+y2*0.7),color="#888",lw=1.4,style="<|-|>")
        ax.text((x1+x2)/2,(y1+y2)/2,lbl,fontsize=8.0,ha="center",color="#555",
                bbox=dict(fc="white",ec="none",alpha=0.8))
    box(ax, 3.6, 4.4, 2.8, 1.0, "耦合加速退化\n(ESR↑/C↓/LC↑)", fc=C["fillB"], fs=8.8, weight="bold")
    ax.text(5.0, 9.4, "图4-4  热—电—湿多物理场耦合失效关系图", fontsize=11.8, weight="bold", ha="center")
    save(fig, "fig4_4_coupling.png")

# ============ 图4-5 介质击穿路径 ============
def fig_4_5():
    fig, ax = newfig(9.6, 4.4); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    for i,(t,sub) in enumerate([("本征击穿","电子雪崩/隧穿\n(强场)"),
                                ("热击穿","局部焦耳热正反馈\n(热失控)"),
                                ("电化学击穿","缺陷处场致迁移\n(长期老化)")]):
        x=0.4+i*4.0
        box(ax, x, 2.6, 3.4, 1.4, t, fc=C["fillC"], fs=10.0, weight="bold")
        box(ax, x, 0.7, 3.4, 1.4, sub, fc="#fff", fs=8.6)
        arrow(ax, x+1.7, 2.55, x+1.7, 2.15, lw=1.5)
    ax.text(6.0, 4.45, "图4-5  介质击穿的三类路径示意", fontsize=12.0, weight="bold", ha="center")
    save(fig, "fig4_5_breakdown.png")

# ============ 图4-6 分层/裂纹扩展 ============
def fig_4_6():
    fig, ax = newfig(9.2, 4.6); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    layers=[("阴极/银浆层", C["metal"]),("PEDOT 阴极", C["cathode"]),
            ("Al₂O₃ 介质", C["diel"]),("阳极铝箔", C["anode"])]
    y=0.8
    for name,col in layers:
        ax.add_patch(Rectangle((1.5,y),8,0.7, fc=col, ec="#444"))
        ax.text(10.0,y+0.35,name,va="center",fontsize=8.4)
        y+=0.75
    # 分层裂纹（界面处）
    ax.plot([3.0,4.2,5.0,6.0,7.2],[0.8+0.75*2]*5, color="white", lw=0)
    yif=0.8+0.75*2
    ax.plot([2.5,3.4,4.0,4.9,5.6,6.6,7.6],[yif,yif+0.06,yif-0.04,yif+0.08,yif-0.03,yif+0.05,yif],
            color=C["warn"], lw=2.2)
    ax.annotate("界面分层裂纹\n(CTE失配热应力)", xy=(5.0,yif), xytext=(5.0,3.8),
                fontsize=8.8, color=C["warn"], ha="center",
                arrowprops=dict(arrowstyle="->", color=C["warn"]))
    ax.text(6.0, 4.55, "图4-6  叠层界面分层与裂纹扩展机理示意", fontsize=11.8, weight="bold", ha="center")
    save(fig, "fig4_6_delamination.png")

# ============ 图4-7 Arrhenius 图（求 Ea） ============
def fig_4_7():
    fig, ax = newfig(8.4, 5.2)
    T = np.array([85, 105, 125, 150]) + 273.15
    invT = 1000.0/T
    Ea = 0.9  # eV 示意
    k = 8.617e-5
    rate = np.exp(-Ea/(k*T))*1e9
    lnr = np.log(rate)
    ax.plot(invT, lnr, "o-", color=C["cathode"], lw=2, ms=6)
    # 拟合
    A=np.vstack([invT, np.ones_like(invT)]).T
    m,b=np.linalg.lstsq(A, lnr, rcond=None)[0]
    ax.plot(invT, m*invT+b, "--", color=C["warn"], lw=1.4)
    ax.set_xlabel("1000 / T  (1/K)", fontsize=10.5)
    ax.set_ylabel("ln(退化速率 k)", fontsize=10.5)
    ax.grid(True, ls=":", color=C["grid"])
    ax.text(0.5, 0.2, "斜率 = -Ea/k\nEa ≈ 0.9 eV（示意）", transform=ax.transAxes,
            fontsize=9.5, color=C["warn"],
            bbox=dict(fc="white", ec=C["warn"]))
    ax.set_title("图4-7  Arrhenius 图：由退化速率温度依赖提取激活能 Ea（示意）", fontsize=10.6, weight="bold")
    save(fig, "fig4_7_arrhenius.png", note="作者自绘（示意数据，Ea为示意值）")

# ============ 图4-8 MLCC 绝缘退化机理 ============
def fig_4_8():
    fig, ax = newfig(9.6, 4.6); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    box(ax, 0.3, 1.9, 2.7, 1.3, "直流偏压 + 温度\n(HALT/HAST)", fc=C["fillB"], fs=9.0)
    box(ax, 3.4, 3.1, 2.9, 1.1, "氧空位 V(O) 定向迁移\n向阴极侧富集", fc=C["fillC"], fs=8.8)
    box(ax, 3.4, 0.7, 2.9, 1.1, "Ni 内电极氧化还原\n/晶界势垒退化", fc=C["fillC"], fs=8.8)
    box(ax, 6.7, 1.9, 2.9, 1.3, "绝缘电阻↓\n漏流↑→热失控→短路", fc="#f2dcdb", fs=9.0)
    arrow(ax, 3.0, 2.7, 3.35, 3.4, color=C["warn"], lw=1.6)
    arrow(ax, 3.0, 2.3, 3.35, 1.2, color=C["warn"], lw=1.6)
    arrow(ax, 6.3, 3.3, 6.65, 2.7, color=C["warn"], lw=1.6)
    arrow(ax, 6.3, 1.1, 6.65, 2.1, color=C["warn"], lw=1.6)
    ax.text(6.0, 4.45, "图4-8  MLCC(BME) 绝缘电阻退化机理示意（氧空位迁移模型）", fontsize=10.8, weight="bold", ha="center")
    save(fig, "fig4_8_mlcc_ir.png")

# ============ 图4-9 钽电容 MnO2 vs 聚合物机理对比 ============
def fig_4_9():
    fig, (a1,a2)=plt.subplots(1,2, figsize=(10.4,4.4))
    for ax in (a1,a2): noaxis(ax); ax.set_xlim(0,10); ax.set_ylim(0,6)
    # MnO2
    a1.add_patch(Rectangle((1,2),8,1.2, fc=C["ta"], ec="#2a6f80"))
    a1.add_patch(Rectangle((1,3.2),8,0.5, fc=C["diel"], ec="#444"))
    a1.add_patch(Rectangle((1,3.7),8,1.0, fc="#7f4f2a", ec="#444"))
    a1.text(5,2.6,"Ta 阳极", ha="center", color="white", fontsize=9)
    a1.text(5,3.45,"Ta₂O₅", ha="center", fontsize=8.5)
    a1.text(5,4.2,"MnO₂ 阴极", ha="center", color="white", fontsize=9)
    a1.text(5,5.1,"(a) MnO₂: 缺陷处放热反应\n→局部点燃/热失控", ha="center", fontsize=9.0, weight="bold", color=C["warn"])
    a1.text(5,1.3,"自愈伴随放热(富氧)，浪涌下易点燃", ha="center", fontsize=7.8, color="#666")
    # 聚合物
    a2.add_patch(Rectangle((1,2),8,1.2, fc=C["ta"], ec="#2a6f80"))
    a2.add_patch(Rectangle((1,3.2),8,0.5, fc=C["diel"], ec="#444"))
    a2.add_patch(Rectangle((1,3.7),8,1.0, fc=C["cathode"], ec="#444"))
    a2.text(5,2.6,"Ta 阳极", ha="center", color="white", fontsize=9)
    a2.text(5,3.45,"Ta₂O₅", ha="center", fontsize=8.5)
    a2.text(5,4.2,"PEDOT 聚合物阴极", ha="center", color="white", fontsize=8.6)
    a2.text(5,5.1,"(b) 聚合物: 缺陷处去掺杂绝缘化\n→非点燃式自愈", ha="center", fontsize=9.0, weight="bold", color=C["good"])
    a2.text(5,1.3,"ESR更低，但耐压/高温裕度与去掺杂为新瓶颈", ha="center", fontsize=7.6, color="#666")
    fig.suptitle("图4-9  固体钽电容阴极机理对比：MnO₂ vs 导电聚合物", fontsize=11.6, weight="bold", y=1.0)
    save(fig, "fig4_9_ta_mechanism.png")

# ============ 图4-10 薄膜金属化层电腐蚀/自愈机理 ============
def fig_4_10():
    fig, ax = newfig(9.4, 4.4); noaxis(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    box(ax, 0.3, 1.9, 2.7, 1.3, "缺陷/弱点击穿\n(局部强场)", fc=C["fillB"], fs=9.0)
    box(ax, 3.4, 1.9, 2.7, 1.3, "弧光等离子体\n金属化层蒸发退缩", fc=C["fillC"], fs=8.8)
    box(ax, 6.5, 3.1, 2.7, 1.1, "隔离故障点(自愈)\n容量微损", fc="#ebf1de", fs=8.6)
    box(ax, 6.5, 0.7, 2.7, 1.1, "湿热下金属化层\n电化学腐蚀(容量持续↓)", fc="#f2dcdb", fs=8.4)
    arrow(ax, 3.0, 2.55, 3.35, 2.55, color=C["warn"], lw=1.6)
    arrow(ax, 6.1, 2.7, 6.45, 3.4, color=C["good"], lw=1.6)
    arrow(ax, 6.1, 2.4, 6.45, 1.2, color=C["warn"], lw=1.6)
    ax.text(6.0, 4.5, "图4-10  金属化薄膜电容自愈与电化学腐蚀机理示意", fontsize=11.4, weight="bold", ha="center")
    save(fig, "fig4_10_film_mechanism.png")

if __name__ == "__main__":
    fns=[fig_3_1,fig_3_2,fig_3_3,fig_3_4,fig_3_5,fig_3_6,fig_3_7,fig_3_8,fig_3_9,fig_3_10,
         fig_4_1,fig_4_2,fig_4_3,fig_4_4,fig_4_5,fig_4_6,fig_4_7,fig_4_8,fig_4_9,fig_4_10]
    for fn in fns:
        fn(); print("OK", fn.__name__)
