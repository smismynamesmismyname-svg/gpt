# -*- coding: utf-8 -*-
"""第3、4章扩展图件：失效模式分解、机理分步与数据对比（共16幅）。
均为作者自绘示意图；数据图为示意数据，非实测。"""
from fig_common import *

# ===================== 第3章扩展 =====================

# 图3-11 SAPC ESR 组成分解（堆叠柱状随老化时间）
def fig_3_11():
    fig, ax = newfig(8.8, 5.2)
    t = ["初始", "500h", "1000h", "2000h", "3000h"]
    poly = np.array([5.0, 6.2, 8.5, 13.0, 19.0])   # 聚合物体电阻
    iface = np.array([2.5, 3.0, 4.0, 6.0, 9.0])    # 界面接触
    lead = np.array([1.5, 1.5, 1.6, 1.7, 1.8])     # 引出层
    diel = np.array([1.0, 1.0, 1.1, 1.2, 1.3])     # 介质损耗
    x = np.arange(len(t))
    ax.bar(x, poly, label="PEDOT 体电阻", color=C["cathode"])
    ax.bar(x, iface, bottom=poly, label="界面接触电阻", color=C["accent"])
    ax.bar(x, lead, bottom=poly+iface, label="石墨/银浆引出", color=C["metal"])
    ax.bar(x, diel, bottom=poly+iface+lead, label="介质损耗等效", color=C["cer"])
    ax.set_xticks(x); ax.set_xticklabels(t)
    ax.set_ylabel("ESR 分量 / mΩ", fontsize=10.5)
    ax.legend(fontsize=8.6, loc="upper left")
    ax.set_title("图3-11  SAPC 的 ESR 组成随老化时间的分解（示意数据）", fontsize=11.4, weight="bold")
    ax.text(2.0, 28, "去掺杂使聚合物体电阻与界面电阻\n成为退化主导分量", fontsize=8.8, color=C["warn"])
    save(fig, "fig3_11_esr_decomp.png", note="作者自绘（示意数据，非实测）")

# 图3-12 容量衰减双因素分解
def fig_3_12():
    fig, ax = newfig(8.6, 5.0)
    t = np.linspace(0, 3000, 200)
    area_loss = -100*(1-np.exp(-t/1600))*0.22      # 阴极有效面积损失贡献
    diel_thick = -100*(1-np.exp(-t/2200))*0.13     # 氧化膜水合增厚贡献
    total = area_loss + diel_thick
    ax.fill_between(t, 0, area_loss, color=C["cathode"], alpha=0.5, label="阴极有效覆盖损失")
    ax.fill_between(t, area_loss, total, color=C["diel"], alpha=0.7, label="氧化膜水合增厚")
    ax.plot(t, total, color=C["warn"], lw=2, label="总 ΔC/C")
    ax.axhline(-20, ls="--", color="#666")
    ax.text(120, -21.5, "失效判据 -20%", fontsize=8.6, color="#444")
    ax.set_xlabel("老化时间 / h", fontsize=10.5); ax.set_ylabel("容量变化率 ΔC/C / %", fontsize=10.5)
    ax.legend(fontsize=8.8, loc="lower left"); ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图3-12  SAPC 容量衰减的双因素分解（示意数据）", fontsize=11.2, weight="bold")
    save(fig, "fig3_12_cap_decomp.png", note="作者自绘（示意数据，非实测）")

# 图3-13 漏电流随时间在不同湿度下演化
def fig_3_13():
    fig, ax = newfig(8.6, 5.0)
    t = np.linspace(0, 2000, 200)
    for rh, col, lbl in [(40, C["good"], "40%RH"), (60, C["accent"], "60%RH"), (85, C["warn"], "85%RH")]:
        k = 0.0006*np.exp((rh-40)/28.0)
        lc = 0.5*(1 + (k*t)**1.6)
        ax.plot(t, lc, color=col, lw=2.2, label=lbl+" / 85℃ / 额定偏压")
    ax.axhline(5, ls="--", color="#666"); ax.text(60, 5.3, "漏流上限(示意)", fontsize=8.6, color="#444")
    ax.set_xlabel("老化时间 / h", fontsize=10.5); ax.set_ylabel("漏电流 LC / μA", fontsize=10.5)
    ax.legend(fontsize=8.8, loc="upper left"); ax.grid(True, ls=":", color=C["grid"]); ax.set_ylim(0, 8)
    ax.set_title("图3-13  SAPC 漏电流随湿度与时间的演化（示意数据）", fontsize=11.0, weight="bold")
    save(fig, "fig3_13_leakage.png", note="作者自绘（示意数据，非实测）")

# 图3-14 开路失效演化路径
def fig_3_14():
    fig, ax = newfig(10.2, 3.0); noaxis(ax)
    ax.set_xlim(0, 14); ax.set_ylim(0, 3)
    steps = ["局部去掺杂\n绝缘化", "有效阴极\n面积↓", "ESR 显著↑\n热点集中", "导电通路\n中断/分层", "开路失效\n(容量丧失)"]
    x = 0.3; w = 2.2
    for i, s in enumerate(steps):
        col = C["fillC"] if i < 4 else "#f2dcdb"
        box(ax, x, 1.0, w, 1.2, s, fc=col, fs=9.0)
        if i < len(steps)-1:
            arrow(ax, x+w, 1.6, x+w+0.4, 1.6, color=C["warn"], lw=1.8, mut=12)
        x += w+0.4
    ax.text(7.0, 2.6, "图3-14  SAPC 开路失效的演化路径示意", fontsize=11.6, weight="bold", ha="center")
    save(fig, "fig3_14_open_path.png")

# 图3-15 温度循环 vs ESR跳变/分层概率
def fig_3_15():
    fig, ax = newfig(8.6, 5.0)
    n = np.linspace(0, 2000, 200)
    delta_esr = 100*(1-np.exp(-(n/1400)**2))*0.6
    ax.plot(n, delta_esr, color=C["cathode"], lw=2.2, label="ESR 增幅 / %")
    ax.set_xlabel("温度循环次数 (-55~+125℃)", fontsize=10.5)
    ax.set_ylabel("ESR 增幅 / %", fontsize=10.5, color=C["cathode"])
    ax2 = ax.twinx()
    p = 100/(1+np.exp(-(n-1100)/220))
    ax2.plot(n, p, color=C["warn"], lw=2.2, ls="--", label="分层失效累计概率 / %")
    ax2.set_ylabel("分层失效累计概率 / %", fontsize=10.5, color=C["warn"])
    ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图3-15  温度循环下 ESR 退化与界面分层概率（示意数据）", fontsize=10.8, weight="bold")
    save(fig, "fig3_15_tempcycle.png", note="作者自绘（示意数据，非实测）")

# 图3-16 多失效模式竞争（浴盆曲线+模式分解）
def fig_3_16():
    fig, ax = newfig(9.0, 5.2)
    t = np.linspace(1, 100, 300)
    early = 2.0*np.exp(-t/8)             # 早期失效(缺陷/击穿)
    rand = 0.3*np.ones_like(t)           # 随机失效
    wear = 0.02*(t/50)**3                # 磨损(去掺杂/水合)
    total = early+rand+wear
    ax.plot(t, total, color=C["ink"], lw=2.4, label="总失效率(浴盆)")
    ax.plot(t, early, color=C["warn"], lw=1.6, ls="--", label="早期: 制造缺陷/击穿(β<1)")
    ax.plot(t, rand, color=C["accent"], lw=1.6, ls=":", label="随机: 偶发(β≈1)")
    ax.plot(t, wear, color=C["cathode"], lw=1.6, ls="-.", label="磨损: 去掺杂/水合(β>1)")
    ax.set_xlabel("使用时间(相对) / a.u.", fontsize=10.5); ax.set_ylabel("失效率 λ / a.u.", fontsize=10.5)
    ax.set_ylim(0, 2.2); ax.legend(fontsize=8.4); ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图3-16  SAPC 多失效模式竞争与浴盆曲线分解（示意）", fontsize=11.0, weight="bold")
    save(fig, "fig3_16_competition.png", note="作者自绘（示意数据，非实测）")

# 图3-17 液态铝电解 电解液质量损失 + ESR
def fig_3_17():
    fig, ax = newfig(8.6, 5.0)
    t = np.linspace(0, 5000, 200)
    for T, col in [(85, C["good"]), (105, C["accent"]), (125, C["warn"])]:
        loss = 100*(1-np.exp(-t/(9000*2**(-(T-85)/15.0))))*0.4
        ax.plot(t, loss, color=col, lw=2.2, label=f"{T}℃ 电解液损失")
    ax.set_xlabel("时间 / h", fontsize=10.5); ax.set_ylabel("电解液质量损失 / %", fontsize=10.5)
    ax.legend(fontsize=8.8); ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图3-17  液态铝电解电容器电解液挥发/干涸进程（示意数据）", fontsize=10.6, weight="bold")
    ax.text(2600, 8, "干涸→阴极有效接触↓→ESR↑、C↓", fontsize=8.8, color=C["warn"])
    save(fig, "fig3_17_wetal_dryout.png", note="作者自绘（示意数据，非实测）")

# 图3-18 MLCC 弯曲位移-裂纹概率 与 IR-时间
def fig_3_18():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 4.4))
    d = np.linspace(0, 5, 100)
    p = 100/(1+np.exp(-(d-2.5)*2.2))
    a1.plot(d, p, color=C["cer"], lw=2.4)
    a1.set_xlabel("基板弯曲位移 / mm", fontsize=10); a1.set_ylabel("开裂失效概率 / %", fontsize=10)
    a1.grid(True, ls=":", color=C["grid"]); a1.set_title("(a) 弯曲应力—开裂概率", fontsize=10.5, weight="bold")
    t = np.linspace(1, 1000, 200)
    for V, col in [(0.5, C["good"]), (1.0, C["accent"]), (1.5, C["warn"])]:
        ir = 1e4*np.exp(-(t/ (600/V**3))**0.8)
        a2.plot(t, ir, color=col, lw=2, label=f"{V}×额定电压")
    a2.set_yscale("log"); a2.set_xlabel("时间 / h", fontsize=10); a2.set_ylabel("绝缘电阻 IR / MΩ", fontsize=10)
    a2.grid(True, which="both", ls=":", color=C["grid"]); a2.legend(fontsize=8.4)
    a2.set_title("(b) 绝缘电阻退化", fontsize=10.5, weight="bold")
    fig.suptitle("图3-18  MLCC 机械开裂与绝缘电阻退化（示意数据）", fontsize=11.4, weight="bold", y=1.0)
    save(fig, "fig3_18_mlcc_data.png", note="作者自绘（示意数据，非实测）")

# 图3-19 薄膜 自愈击穿电压分布 + 容量随自愈
def fig_3_19():
    fig, ax = newfig(8.6, 5.0)
    rng = np.random.default_rng(9)
    v = rng.normal(620, 60, 2000)
    ax.hist(v, bins=40, color=C["film"], alpha=0.8, edgecolor="#7a4a4a")
    ax.axvline(np.mean(v), color=C["warn"], ls="--", lw=1.8)
    ax.text(np.mean(v)+8, 120, "平均自愈\n击穿电压", fontsize=8.6, color=C["warn"])
    ax.set_xlabel("自愈击穿电压 / V（示意分布）", fontsize=10.5); ax.set_ylabel("频次", fontsize=10.5)
    ax.set_title("图3-19  金属化薄膜电容自愈击穿电压分布（示意数据）", fontsize=10.8, weight="bold")
    save(fig, "fig3_19_film_selfheal_dist.png", note="作者自绘（示意数据，非实测）")

# 图3-20 钽 MnO2 vs 聚合物 失效率浴盆/降额
def fig_3_20():
    fig, ax = newfig(8.6, 5.0)
    t = np.linspace(1, 100, 300)
    mno2 = 3.5*np.exp(-t/6) + 0.5 + 0.03*(t/50)**2
    poly = 1.2*np.exp(-t/6) + 0.25 + 0.05*(t/50)**2
    ax.plot(t, mno2, color=C["warn"], lw=2.4, label="MnO$_2$ 阴极(含点燃风险)")
    ax.plot(t, poly, color=C["cathode"], lw=2.4, label="导电聚合物阴极")
    ax.set_xlabel("使用时间(相对) / a.u.", fontsize=10.5); ax.set_ylabel("失效率 λ / a.u.", fontsize=10.5)
    ax.legend(fontsize=9); ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图3-20  固体钽电容失效率对比：MnO₂ vs 聚合物（示意）", fontsize=10.6, weight="bold")
    ax.text(40, 2.4, "聚合物阴极: 早期失效率↓\n非点燃式渐变", fontsize=8.6, color=C["cathode"])
    save(fig, "fig3_20_ta_failrate.png", note="作者自绘（示意数据，非实测）")

# ===================== 第4章扩展 =====================

# 图4-11 PEDOT 去掺杂分步分子机理（4格）
def fig_4_11():
    fig, axs = plt.subplots(1, 4, figsize=(12.0, 3.4))
    titles = ["①掺杂态(高电导)", "②阴离子脱出(去掺杂)", "③O₂/H₂O 链氧化", "④本征/氧化态(低电导)"]
    cols = [C["poly"], "#9b87b5", "#b58fb0", "#d9d9d9"]
    for k, (ax, t, col) in enumerate(zip(axs, titles, cols)):
        noaxis(ax); ax.set_xlim(0, 6); ax.set_ylim(0, 6)
        # 主链
        for i in range(4):
            ang = np.linspace(0.5, 0.5+2*np.pi, 6)
            cx = 1.0+i*1.2
            pts = [(cx+0.34*np.cos(a), 3.0+0.34*np.sin(a)) for a in ang[:-1]]
            ax.add_patch(Polygon(pts, closed=True, fc=col, ec="#3a2a4a", lw=1.0, alpha=0.9))
            if i: ax.plot([cx-1.2+0.34, cx-0.34], [3.0,3.0], color="#3a2a4a", lw=1.0)
        if k == 0:
            for i in range(4): ax.text(1.0+i*1.2, 1.9, "A⁻", ha="center", fontsize=8, color=C["warn"])
            ax.text(3.0, 4.4, "空穴+平衡阴离子", ha="center", fontsize=7.6, color=C["good"])
        if k == 1:
            for i in range(4): ax.annotate("", xy=(1.0+i*1.2,1.2), xytext=(1.0+i*1.2,1.9),
                                            arrowprops=dict(arrowstyle="->", color=C["warn"]))
            ax.text(3.0, 0.9, "A⁻ 脱出", ha="center", fontsize=7.8, color=C["warn"])
        if k == 2:
            ax.text(3.0, 4.4, "O₂, H₂O", ha="center", fontsize=8.0, color=C["accent"])
            ax.text(3.0, 1.7, "共轭断裂/含氧基团", ha="center", fontsize=7.4, color=C["accent"])
        if k == 3:
            ax.text(3.0, 1.7, "σ 大幅↓ → ESR↑", ha="center", fontsize=7.8, color=C["warn"])
        ax.set_title(t, fontsize=9.2, weight="bold")
        if k < 3:
            ax.annotate("", xy=(6.05,3.0), xytext=(5.7,3.0),
                        arrowprops=dict(arrowstyle="-|>", color=C["ink"], lw=1.6), annotation_clip=False)
    fig.suptitle("图4-11  PEDOT 去掺杂与热氧化的分步分子机理示意", fontsize=11.8, weight="bold", y=1.02)
    save(fig, "fig4_11_dedope_steps.png")

# 图4-12 多温度 ESR 老化 + Arrhenius 提取 Ea
def fig_4_12():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.4))
    t = np.linspace(0, 3000, 150)
    Ts = [85, 105, 125, 150]
    cols = [C["good"], C["accent"], C["warn"], "#7a0000"]
    rates = []
    for T, col in zip(Ts, cols):
        k = 0.00016*np.exp((T-85)/20.0)
        esr = 10*(1+(k*t)**1.7)
        a1.plot(t, esr, color=col, lw=2, label=f"{T}℃")
        rates.append(k)
    a1.set_xlabel("时间 / h", fontsize=10); a1.set_ylabel("ESR / mΩ", fontsize=10)
    a1.legend(fontsize=8.4); a1.grid(True, ls=":", color=C["grid"]); a1.set_ylim(0, 60)
    a1.set_title("(a) 多温度 ESR 退化曲线族", fontsize=10.2, weight="bold")
    invT = 1000.0/(np.array(Ts)+273.15); lnk = np.log(np.array(rates))
    a2.plot(invT, lnk, "o", color=C["cathode"], ms=7)
    m, b = np.polyfit(invT, lnk, 1)
    a2.plot(invT, m*invT+b, "--", color=C["warn"], lw=1.6)
    Ea = -m*1000*8.617e-5
    a2.set_xlabel("1000/T (1/K)", fontsize=10); a2.set_ylabel("ln(退化速率 k)", fontsize=10)
    a2.grid(True, ls=":", color=C["grid"])
    a2.text(0.4, 0.18, f"斜率→Ea≈{Ea:.2f} eV(示意)", transform=a2.transAxes, fontsize=9,
            color=C["warn"], bbox=dict(fc="white", ec=C["warn"]))
    a2.set_title("(b) Arrhenius 提取 Ea", fontsize=10.2, weight="bold")
    fig.suptitle("图4-12  由多温度 ESR 退化提取去掺杂表观激活能（示意）", fontsize=11.2, weight="bold", y=1.0)
    save(fig, "fig4_12_arrhenius_esr.png", note="作者自绘（示意数据，Ea 为示意值）")

# 图4-13 水合分步 + 膜厚增长动力学
def fig_4_13():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    noaxis(a1); a1.set_xlim(0,10); a1.set_ylim(0,6)
    boxes = [("Al₂O₃\n(致密)", C["diel"]), ("+H₂O→\nAlOOH", "#f0c890"), ("AlOOH→\nAl(OH)₃", "#e8b070")]
    x=0.5
    for name,col in boxes:
        a1.add_patch(FancyBboxPatch((x,2.2),2.4,1.8, boxstyle="round,pad=0.02,rounding_size=0.1", fc=col, ec="#444"))
        a1.text(x+1.2,3.1,name,ha="center",va="center",fontsize=8.8)
        if x<6: arrow(a1, x+2.45, 3.1, x+2.95, 3.1, color=C["accent"], lw=1.6, mut=12)
        x+=2.95
    a1.text(5.0,5.2,"(a) 水合反应分步", ha="center", fontsize=10, weight="bold")
    a1.text(5.0,1.3,"膜疏松增厚→LC↑、击穿场强↓", ha="center", fontsize=8.0, color=C["warn"])
    t=np.linspace(0,2000,150)
    for rh,col in [(60,C["accent"]),(85,C["warn"])]:
        d=1.0+0.6*(1-np.exp(-t/(1500*np.exp(-(rh-60)/30))))
        a2.plot(t,d,color=col,lw=2.2,label=f"{rh}%RH")
    a2.set_xlabel("时间 / h", fontsize=10); a2.set_ylabel("等效介质厚度(归一)", fontsize=10)
    a2.legend(fontsize=8.6); a2.grid(True, ls=":", color=C["grid"])
    a2.set_title("(b) 水合膜增厚动力学", fontsize=10.2, weight="bold")
    fig.suptitle("图4-13  氧化铝介质水合的反应分步与增厚动力学（示意）", fontsize=11.0, weight="bold", y=1.0)
    save(fig, "fig4_13_hydration_kinetics.png", note="作者自绘（示意数据，非实测）")

# 图4-14 ECM 枝晶生长率 vs 湿度/电压
def fig_4_14():
    fig, ax = newfig(8.6, 5.0)
    rh = np.linspace(30, 95, 100)
    for V, col in [(0.5, C["good"]), (1.0, C["accent"]), (1.5, C["warn"])]:
        rate = np.exp((rh-60)/12.0)*V**1.5
        ax.plot(rh, rate, color=col, lw=2.2, label=f"{V}×额定电压")
    ax.axvline(60, ls=":", color="#888"); ax.text(61, ax.get_ylim()[1]*0.6, "临界湿度(示意)", fontsize=8.2, color="#666")
    ax.set_yscale("log")
    ax.set_xlabel("相对湿度 RH / %", fontsize=10.5); ax.set_ylabel("枝晶生长速率(相对，对数)", fontsize=10.5)
    ax.legend(fontsize=8.8); ax.grid(True, which="both", ls=":", color=C["grid"])
    ax.set_title("图4-14  电化学迁移枝晶生长速率随湿度与电压的依赖（示意）", fontsize=10.4, weight="bold")
    save(fig, "fig4_14_ecm_rate.png", note="作者自绘（示意数据，非实测）")

# 图4-15 击穿场强 Weibull + 三类击穿占比
def fig_4_15():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 4.4))
    rng = np.random.default_rng(21)
    for beta, eta, col, lbl in [(8, 7.0, C["good"], "良品(高场强)"), (3, 4.5, C["warn"], "缺陷态(低场强)")]:
        n=50; u=rng.uniform(0.02,0.98,n); E=eta*(-np.log(1-u))**(1/beta); E=np.sort(E)
        F=(np.arange(1,n+1)-0.3)/(n+0.4); y=np.log(-np.log(1-F))
        a1.plot(np.log(E), y, "o", ms=3.5, color=col, alpha=0.8, label=lbl)
        xs=np.array([np.log(E.min()), np.log(E.max())]); a1.plot(xs, beta*(xs-np.log(eta)), color=col, lw=1.4)
    a1.set_xlabel("ln(击穿场强 E)", fontsize=10); a1.set_ylabel("ln(-ln(1-F))", fontsize=10)
    a1.legend(fontsize=8.2); a1.grid(True, ls=":", color=C["grid"])
    a1.set_title("(a) 击穿场强 Weibull 分布", fontsize=10.2, weight="bold")
    labels=["本征击穿","热击穿","电化学击穿"]; sizes=[25,30,45]; cols=[C["cathode"],C["warn"],C["accent"]]
    a2.pie(sizes, labels=labels, colors=cols, autopct="%d%%", textprops={"fontsize":9}, startangle=90)
    a2.set_title("(b) 三类击穿路径占比(示意)", fontsize=10.2, weight="bold")
    fig.suptitle("图4-15  SAPC 介质击穿的统计分布与路径构成（示意）", fontsize=11.0, weight="bold", y=1.0)
    save(fig, "fig4_15_breakdown_stat.png", note="作者自绘（示意数据，非实测）")

# 图4-16 分层 能量释放率/裂纹长度 vs 温度循环
def fig_4_16():
    fig, ax = newfig(8.6, 5.0)
    n = np.linspace(0, 2000, 200)
    a_len = 0.05*(n/100)**1.5
    ax.plot(n, a_len, color=C["cathode"], lw=2.2, label="界面裂纹长度 / mm")
    ax.set_xlabel("温度循环次数", fontsize=10.5); ax.set_ylabel("裂纹长度 / mm", fontsize=10.5, color=C["cathode"])
    ax2 = ax.twinx()
    Gc = 1.0
    G = 0.2 + 0.5*(n/2000)
    ax2.plot(n, G, color=C["warn"], lw=2.2, ls="--", label="能量释放率 G / (J·m⁻²)")
    ax2.axhline(Gc, color="#666", ls=":"); ax2.text(60, Gc+0.02, "界面断裂韧性 Gc", fontsize=8.2, color="#666")
    ax2.set_ylabel("G / (J·m⁻²)", fontsize=10.5, color=C["warn"])
    ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图4-16  温度循环下界面分层的断裂力学描述（示意）", fontsize=10.6, weight="bold")
    save(fig, "fig4_16_delam_fracture.png", note="作者自绘（示意数据，非实测）")

# 图4-18 加速模型族谱（树状）
def fig_4_18():
    fig, ax = newfig(10.2, 5.4); noaxis(ax)
    ax.set_xlim(0, 14); ax.set_ylim(0, 8)
    box(ax, 5.0, 6.4, 4.0, 1.0, "退化速率—应力\n加速模型体系", fc=C["fillA"], fs=10.5, weight="bold")
    nodes = [
        (0.4, 3.8, "Arrhenius\nk=A·exp(-Ea/kBT)\n[温度]", C["fillC"]),
        (3.7, 3.8, "Peck(湿度)\nTTF∝RH$^{-n}$·exp(Ea/kBT)\n[温湿]", C["fillC"]),
        (7.0, 3.8, "电压/电场\nTTF∝V$^{-m}$\n[电]", C["fillC"]),
        (10.3, 3.8, "Prokopowicz-Vaskas\n(V/T 幂律, MLCC)", C["fillB"]),
    ]
    for x, y, t, c in nodes:
        box(ax, x, y, 3.2, 1.5, t, fc=c, fs=8.4)
        arrow(ax, 7.0, 6.35, x+1.6, y+1.55, color="#888", lw=1.3)
    box(ax, 3.7, 1.0, 5.6, 1.3, "广义 Eyring 多应力耦合模型\nTTF=A·T$^{a}$·exp(Ea/kBT)·f(V,RH)", fc="#f2dcdb", fs=9.0, weight="bold")
    for x in [2.0, 5.3, 8.6]:
        arrow(ax, x, 3.75, 6.5, 2.35, color=C["accent"], lw=1.2)
    ax.text(7.0, 7.7, "图4-18  加速寿命模型族谱与耦合关系", fontsize=11.6, weight="bold", ha="center")
    save(fig, "fig4_18_model_tree.png")

# 图4-19 MLCC 氧空位浓度分布演化 + Kröger-Vink
def fig_4_19():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.4))
    x = np.linspace(0, 1, 100)
    for t, col, lbl in [(0, C["good"], "初始"), (1, C["accent"], "中期"), (2, C["warn"], "后期")]:
        c = 1 + t*1.5*np.exp((x-1)*4)
        a1.plot(x, c, color=col, lw=2.2, label=lbl)
    a1.set_xlabel("介质位置 (阳极侧0→阴极侧1)", fontsize=9.5); a1.set_ylabel("氧空位相对浓度", fontsize=9.5)
    a1.legend(fontsize=8.4); a1.grid(True, ls=":", color=C["grid"])
    a1.set_title("(a) 氧空位向阴极侧富集", fontsize=10.0, weight="bold")
    noaxis(a2); a2.set_xlim(0,10); a2.set_ylim(0,6)
    a2.text(5, 5.0, "还原气氛共烧(Kröger-Vink 表示):", ha="center", fontsize=9.2, weight="bold")
    a2.text(5, 3.9, "$O_O^{x}$ → $V_O^{\\bullet\\bullet}$ + 2e' + ½$O_2$↑", ha="center", fontsize=11)
    a2.text(5, 2.7, "偏压下 $V_O^{\\bullet\\bullet}$ 定向迁移→阴极侧富集", ha="center", fontsize=9.0, color=C["warn"])
    a2.text(5, 1.5, "→ 晶界势垒退化、IR↓、漏流↑→短路", ha="center", fontsize=9.0, color=C["warn"])
    fig.suptitle("图4-19  BME-MLCC 氧空位迁移机理（Kröger-Vink 表示，示意）", fontsize=10.8, weight="bold", y=1.0)
    save(fig, "fig4_19_mlcc_vacancy.png", note="作者自绘（机理示意）")

# 图4-21 薄膜 自愈 vs 腐蚀 容量演化分解
def fig_4_21():
    fig, ax = newfig(8.6, 5.0)
    t = np.linspace(0, 3000, 200)
    selfheal = -100*(1-np.exp(-t/1800))*0.025
    corr = -100*(1-np.exp(-t/2500))*0.05
    total = selfheal + corr
    ax.fill_between(t, 0, selfheal, color=C["good"], alpha=0.4, label="自愈累积损容(良性)")
    ax.fill_between(t, selfheal, total, color=C["warn"], alpha=0.4, label="电化学腐蚀损容(湿热)")
    ax.plot(t, total, color=C["ink"], lw=2, label="总 ΔC/C")
    ax.set_xlabel("时间 / h", fontsize=10.5); ax.set_ylabel("容量变化率 ΔC/C / %", fontsize=10.5)
    ax.legend(fontsize=8.6, loc="lower left"); ax.grid(True, ls=":", color=C["grid"])
    ax.set_title("图4-21  金属化薄膜电容容量衰减的机理分解（示意）", fontsize=10.8, weight="bold")
    save(fig, "fig4_21_film_decomp.png", note="作者自绘（示意数据，非实测）")

if __name__ == "__main__":
    fns = [fig_3_11, fig_3_12, fig_3_13, fig_3_14, fig_3_15, fig_3_16, fig_3_17, fig_3_18, fig_3_19, fig_3_20,
           fig_4_11, fig_4_12, fig_4_13, fig_4_14, fig_4_15, fig_4_16, fig_4_18, fig_4_19, fig_4_21]
    for fn in fns:
        fn(); print("OK", fn.__name__)
