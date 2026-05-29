"""
Generate original schematic figures for the SAPC (Stacked Aluminum Polymer
Solid Capacitor) reliability literature-review chapter.

All figures are ORIGINAL schematics drawn with matplotlib (no copyrighted
micrographs are reproduced). Where the conceptual content is adapted from a
published source, the caption in the .docx notes the source for the reader.

Note: figure labels use ASCII chemical/parameter notation (e.g. Al2O3, ESR0)
because the available CJK font face lacks Unicode sub/superscript glyphs.
Proper typographic subscripts are used in the Word body text instead.

Output: /projects/sandbox/gpt/report/figures_sapc/
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle

# ---- Chinese font setup -----------------------------------------------------
FONT_PATH = "/projects/sandbox/gpt/report/fonts/NotoSansCJKsc-Regular.ttf"
if os.path.exists(FONT_PATH):
    fm.fontManager.addfont(FONT_PATH)
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 11

FIG = "/projects/sandbox/gpt/report/figures_sapc"
os.makedirs(FIG, exist_ok=True)

NAVY = "#1F3A5F"

def save(fig, name):
    p = os.path.join(FIG, name)
    fig.savefig(p, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved:", p)

def rbox(ax, x, y, w, h, text, fc="#4C78A8", tc="white", fs=10, bold=True):
    r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                       facecolor=fc, edgecolor=NAVY, linewidth=1.2)
    ax.add_patch(r)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=tc, fontsize=fs, fontweight="bold" if bold else "normal")

def arrow(ax, x1, y1, x2, y2, color="#333", lw=1.6, style="->"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, lw=lw, color=color))

# =============================================================================
# Fig 1: SAPC position in the capacitor / polymer-capacitor family
# =============================================================================
fig, ax = plt.subplots(figsize=(11, 6))
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
rbox(ax, 4, 5.2, 2, 0.6, "电容器", "#2F4B7C")
lvl2 = [("陶瓷 MLCC", 0.4), ("薄膜电容", 2.4), ("电解电容", 4.4), ("超级电容", 6.7), ("钽电容", 8.6)]
for t, x in lvl2:
    rbox(ax, x, 3.9, 1.7, 0.7, t, "#4C78A8")
    ax.plot([5, x + 0.85], [5.2, 4.6], color="#555", lw=1.0)
elec = [("液态铝电解\n(Wet Al-E)", 2.9, "#F6B26B"),
        ("混合聚合物\n(Hybrid)", 4.5, "#F6B26B"),
        ("固态聚合物铝电解\n(Polymer Al-E)", 6.2, "#E06666")]
for t, x, c in elec:
    rbox(ax, x, 2.4, 1.55, 0.85, t, c, fs=8.5)
    ax.plot([5.25, x + 0.78], [3.9, 3.25], color="#555", lw=1.0)
rbox(ax, 5.2, 0.8, 3.0, 0.95,
     "叠层铝固态电容器 SAPC\n(Stacked Polymer Al-E Cap.)", "#990000", fs=9.5)
ax.plot([6.97, 6.7], [2.4, 1.75], color="#990000", lw=1.6)
ax.text(5.0, 0.25, "注:SAPC 以蚀刻铝箔为阳极、Al2O3 为介质、导电聚合物(PEDOT 等)为阴极,多个芯包叠层封装",
        ha="center", fontsize=8.5, color="#444")
ax.set_title("图 1  SAPC 在电容器家族中的定位(自绘示意图)", fontsize=13, pad=8)
save(fig, "fig01_sapc_family.png")

# =============================================================================
# Fig 2: SAPC stacked structure
# =============================================================================
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(0, 6)
ax.add_patch(Rectangle((0.7, 0.9), 4.4, 4.4, facecolor="#2b2b2b", edgecolor="#000", lw=1.5))
ax.text(2.9, 5.55, "环氧模塑封装体", ha="center", fontsize=10)
for i in range(5):
    y = 1.2 + i * 0.78
    ax.add_patch(Rectangle((1.1, y), 3.6, 0.5, facecolor="#9CC3E6", edgecolor="#1F3A5F"))
    ax.add_patch(Rectangle((1.1, y + 0.5), 3.6, 0.06, facecolor="#E06666"))
ax.text(2.9, 1.02, "叠层芯包 x N (并联)", ha="center", fontsize=9, color="white")
ax.add_patch(Rectangle((0.45, 1.0), 0.3, 4.2, facecolor="#C0C0C0", edgecolor="#333"))
ax.add_patch(Rectangle((5.05, 1.0), 0.3, 4.2, facecolor="#C0C0C0", edgecolor="#333"))
ax.text(0.6, 0.6, "阳极引脚 (+)", ha="center", fontsize=8.5)
ax.text(5.2, 0.6, "阴极引脚 (-)", ha="center", fontsize=8.5)
arrow(ax, 5.4, 3.1, 6.2, 3.1, lw=1.8)
ax.add_patch(Rectangle((6.4, 1.3), 4.2, 3.6, facecolor="#F7FAFD", edgecolor="#333"))
ax.text(8.5, 4.6, "单芯包局部放大(见图 3)", ha="center", fontsize=9.5)
labels = [("蚀刻铝阳极箔 (Al)", "#C8C8C8"),
          ("Al2O3 介质层", "#FFE0B2"),
          ("导电聚合物阴极 (PEDOT)", "#C5E0B4"),
          ("石墨层 (Graphite)", "#7f7f7f"),
          ("银浆阴极 (Ag)", "#BDBDBD")]
yy = 1.55
for t, c in labels:
    ax.add_patch(Rectangle((6.6, yy), 3.8, 0.5, facecolor=c, edgecolor="#555"))
    ax.text(8.5, yy + 0.25, t, ha="center", fontsize=8.5)
    yy += 0.58
ax.set_title("图 2  SAPC 叠层结构与芯包叠层方式(自绘示意图)", fontsize=13, pad=6)
save(fig, "fig02_sapc_structure.png")

# =============================================================================
# Fig 3: single core cross-section
# =============================================================================
fig, ax = plt.subplots(figsize=(10, 5.4))
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
ax.add_patch(Rectangle((1, 2.5), 8, 1.2, facecolor="#C8C8C8", edgecolor="#333"))
ax.text(5, 3.1, "蚀刻铝箔本体 (Al, 高比表面积)", ha="center", fontsize=9)
rng = np.random.default_rng(3)
for x in np.linspace(1.3, 8.7, 22):
    h = rng.uniform(0.5, 0.95)
    ax.add_patch(Rectangle((x, 3.7), 0.18, h, facecolor="#C8C8C8", edgecolor="#999"))
    ax.add_patch(Rectangle((x - 0.03, 3.7), 0.03, h, facecolor="#FFB74D"))
    ax.add_patch(Rectangle((x + 0.18, 3.7), 0.03, h, facecolor="#FFB74D"))
ax.add_patch(Rectangle((1, 3.7), 8, 1.4, facecolor="#C5E0B4", alpha=0.45, edgecolor="none"))
ax.text(5, 4.85, "导电聚合物阴极填充孔隙 (PEDOT:PSS / PEDOT)", ha="center", fontsize=9, color="#33691E")
ax.add_patch(Rectangle((1, 5.1), 8, 0.22, facecolor="#7f7f7f"))
ax.add_patch(Rectangle((1, 5.32), 8, 0.22, facecolor="#BDBDBD"))
ax.text(9.15, 5.21, "石墨", fontsize=8, va="center")
ax.text(9.15, 5.43, "银浆", fontsize=8, va="center")
arrow(ax, 3.0, 1.6, 2.3, 3.75, color="#E65100")
ax.text(3.1, 1.35, "Al2O3 阳极氧化介质层 (厚度正比于化成电压, 约数十 nm)",
        ha="left", fontsize=8.5, color="#E65100")
ax.text(5, 0.7, "电容量 C = e*e0*A/d ; 导电聚合物替代液态电解液作为真正阴极 -> 极低 ESR、无干涸",
        ha="center", fontsize=9, color="#444")
ax.set_title("图 3  SAPC 单芯包截面与材料层序(自绘示意图)", fontsize=13, pad=6)
save(fig, "fig03_core_cross_section.png")

# =============================================================================
# Fig 4: equivalent circuit + impedance-frequency comparison
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
ax = axes[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
ax.plot([0.4, 1.6], [2.5, 2.5], "k", lw=2)
xs = np.linspace(1.6, 2.8, 9); ys = 2.5 + 0.16 * np.array([0,1,-1,1,-1,1,-1,1,0])
ax.plot(xs, ys, "k", lw=2); ax.text(2.2, 3.0, "ESR", ha="center", fontweight="bold")
ax.plot([2.8, 3.0], [2.5, 2.5], "k", lw=2)
for i in range(4):
    ax.add_patch(Circle((3.15 + i*0.28, 2.6), 0.12, fill=False, lw=2))
ax.text(3.6, 3.0, "ESL", ha="center", fontweight="bold")
ax.plot([3.15+3*0.28+0.12, 4.6], [2.5, 2.5], "k", lw=2)
ax.plot([4.6,4.6],[2.85,2.15],"k",lw=3); ax.plot([4.85,4.85],[2.95,2.05],"k",lw=3)
ax.text(4.72, 3.25, "C", ha="center", fontweight="bold")
ax.plot([4.72,4.72],[2.85,3.9],"k",lw=1.6); ax.plot([4.72,7.0],[3.9,3.9],"k",lw=1.6)
yy = np.linspace(3.9, 1.1, 9); xx = 7.0 + 0.16*np.array([0,1,-1,1,-1,1,-1,1,0])
ax.plot(xx, yy, "k", lw=2); ax.text(7.65, 2.5, "R_leak", fontweight="bold")
ax.plot([4.72,4.72],[2.15,1.1],"k",lw=1.6); ax.plot([4.72,7.0],[1.1,1.1],"k",lw=1.6)
ax.plot([8.4,9.2],[2.5,2.5],"k",lw=2)
ax.plot([0.2,0.4],[2.5,2.5],"k",lw=2); ax.text(0.05,2.5,"+",fontsize=14,va="center")
ax.text(9.3,2.5,"-",fontsize=14,va="center")
ax.set_title("(a) SAPC 等效电路模型", fontsize=12)
ax = axes[1]
f = np.logspace(1, 7, 500); w = 2*np.pi*f
C = 100e-6
for ESR, ESL, lbl, col, ls in [(0.5, 30e-9, "液态铝电解 (ESR约0.5 ohm)", "tab:orange","--"),
                                (0.015, 3e-9, "SAPC (ESR约15 mohm)", "tab:blue","-")]:
    Z = np.sqrt(ESR**2 + (1/(w*C) - w*ESL)**2)
    ax.loglog(f, Z, ls, color=col, lw=2, label=lbl)
ax.set_xlabel("频率 f (Hz)"); ax.set_ylabel("|Z| (ohm)")
ax.grid(True, which="both", ls=":", alpha=0.5); ax.legend(fontsize=9)
ax.set_title("(b) 阻抗-频率特性对比 (C=100 uF)", fontsize=11)
fig.suptitle("图 4  SAPC 等效电路及其低 ESR 优势(自绘示意图)", fontsize=13, y=1.02)
save(fig, "fig04_equivalent_impedance.png")

# =============================================================================
# Fig 5: PEDOT granular-metal conduction & aging
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
for ax in axes:
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
rng = np.random.default_rng(7)
def grains(ax, radius, title):
    ax.add_patch(Rectangle((0.5, 0.7), 9, 4.6, facecolor="#FBFBF6", edgecolor="#999"))
    centers = [(x, y) for x in np.linspace(1.3, 8.7, 8) for y in np.linspace(1.3, 4.7, 4)]
    for (x, y) in centers:
        r = radius * rng.uniform(0.85, 1.1)
        ax.add_patch(Circle((x + rng.uniform(-0.1,0.1), y + rng.uniform(-0.1,0.1)),
                            r, facecolor="#3F51B5", edgecolor="#1A237E"))
    ax.set_title(title, fontsize=11)
grains(axes[0], 0.42, "(a) 初始:富 PEDOT 导电晶粒紧密相连\n(隧穿/跳跃输运, 电导率高)")
grains(axes[1], 0.30, "(b) 老化后:晶粒收缩 + 去掺杂\n(晶间势垒升高 -> 电导率下降 -> ESR 上升)")
axes[1].text(5, 0.2, "热氧化 / 湿气使 PSS 反离子与载流子减少, 颗粒间距增大",
             ha="center", fontsize=8.5, color="#B71C1C")
fig.suptitle("图 5  导电聚合物(PEDOT)颗粒金属导电模型与老化机理(自绘示意图,机理参考文献 [9][16])",
             fontsize=12, y=1.03)
save(fig, "fig05_pedot_granular.png")

# =============================================================================
# Fig 6: humid (THB) failure mechanism
# =============================================================================
fig, ax = plt.subplots(figsize=(10.5, 5.4))
ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(0, 6)
ax.add_patch(Rectangle((1, 1), 9, 3.6, facecolor="#ECEFF1", edgecolor="#333"))
ax.add_patch(Rectangle((2, 1.6), 7, 2.4, facecolor="#C5E0B4", edgecolor="#558B2F"))
ax.text(5.5, 3.7, "导电聚合物阴极芯包", ha="center", fontsize=9, color="#33691E")
for x in [1.3, 5.5, 9.7]:
    arrow(ax, x, 5.5, x, 4.65, color="#1565C0", lw=2)
ax.text(5.5, 5.7, "湿气沿封装界面/引脚渗入 (H2O)", ha="center", fontsize=9, color="#1565C0")
ax.plot([2.2, 4.0, 6.0], [2.0, 2.3, 2.0], color="#B71C1C", lw=2)
ax.text(4.0, 1.2, "界面分层 / 脱粘 (delamination)", ha="center", fontsize=8.5, color="#B71C1C")
rbox(ax, 0.6, 0.05, 2.1, 0.55, "PEDOT 去掺杂/溶胀", "#E06666", fs=8.5)
rbox(ax, 3.0, 0.05, 2.1, 0.55, "界面接触电阻↑", "#E06666", fs=8.5)
rbox(ax, 5.4, 0.05, 2.1, 0.55, "ESR 上升", "#CC0000", fs=8.5)
rbox(ax, 7.8, 0.05, 2.6, 0.55, "漏电流(LC)异常升高", "#CC0000", fs=8.5)
ax.set_title("图 6  SAPC 湿热环境(85C/85%RH)失效机理示意(自绘,机理参考 [3][7][11])",
             fontsize=12, pad=6)
save(fig, "fig06_humid_mechanism.png")

# =============================================================================
# Fig 7: ESR / LC degradation under THB
# =============================================================================
fig, ax1 = plt.subplots(figsize=(8.6, 4.8))
t = np.linspace(0, 2000, 400)
ESR = 1 + 0.0006*t + 4e-8*t**2
l1, = ax1.plot(t, ESR, "r-", lw=2, label="ESR / ESR0")
ax1.axhline(2, color="r", ls=":", lw=1); ax1.text(60, 2.05, "ESR 失效阈 (2x)", color="r", fontsize=9)
ax1.set_xlabel("85C/85%RH 试验时间 (h)"); ax1.set_ylabel("ESR 归一化", color="r")
ax1.tick_params(axis="y", labelcolor="r")
ax2 = ax1.twinx()
LC = 1 + 0.002*t + 1.2e-6*t**2
l2, = ax2.plot(t, LC, "b-", lw=2, label="LC / LC0")
ax2.set_ylabel("漏电流 LC 归一化", color="b"); ax2.tick_params(axis="y", labelcolor="b")
ax1.text(1000, 1.2, "电容量 C 基本稳定\n(聚合物不挥发)", fontsize=9, color="#2E7D32")
ax1.set_title("图 7  SAPC 湿热试验中 ESR 与漏电流的典型退化趋势(自绘示意,趋势依据 [3][7])",
              fontsize=11)
fig.legend(handles=[l1, l2], loc="center", bbox_to_anchor=(0.5, 0.02), ncol=2)
save(fig, "fig07_humid_degradation.png")

# =============================================================================
# Fig 8: thermo-oxidative degradation + Arrhenius
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
ax = axes[0]
t = np.linspace(0, 2000, 300)
for T, c in [(125, "tab:green"), (150, "tab:orange"), (175, "tab:red")]:
    k = {125: 3e-4, 150: 9e-4, 175: 2.4e-3}[T]
    ax.plot(t, np.exp(k*t), color=c, lw=2, label=f"{T} C")
ax.set_xlabel("高温储存时间 (h)"); ax.set_ylabel("电阻率 rho/rho0 (正比于 ESR)")
ax.set_title("(a) 导电聚合物电阻率随时间指数增长"); ax.legend(); ax.grid(ls=":", alpha=0.5)
ax = axes[1]
Tk = np.array([398, 423, 448])
rate = np.array([3e-4, 9e-4, 2.4e-3])
ax.plot(1000/Tk, np.log(rate), "o-", color=NAVY, lw=2, ms=7)
ax.set_xlabel("1000 / T  (1/K)"); ax.set_ylabel("ln(退化速率 k)")
ax.set_title("(b) 退化速率的 Arrhenius 关系 -> 活化能 Ea")
ax.grid(ls=":", alpha=0.5)
ax.text(0.45, 0.12, "斜率 = -Ea/kB", transform=ax.transAxes, fontsize=10, color="#B71C1C")
fig.suptitle("图 8  SAPC 高温热氧老化的速率特性与 Arrhenius 行为(自绘示意,机理参考 [9][13])",
             fontsize=12, y=1.03)
save(fig, "fig08_thermal_oxidation.png")

# =============================================================================
# Fig 9: ESR / C degradation trajectory at high temperature
# =============================================================================
fig, ax1 = plt.subplots(figsize=(8.6, 4.8))
t = np.linspace(0, 5000, 400)
ESR = 1 + 0.00018*t + 6e-9*t**2
l1, = ax1.plot(t, ESR, "r-", lw=2, label="ESR / ESR0")
ax1.axhline(2, color="r", ls=":", lw=1); ax1.text(80, 2.04, "ESR 失效阈 (2x)", color="r", fontsize=9)
ax1.set_xlabel("高温寿命试验时间 (h, T=Tmax)"); ax1.set_ylabel("ESR 归一化", color="r")
ax1.tick_params(axis="y", labelcolor="r")
ax2 = ax1.twinx()
Cr = 1 - 8e-6*t - 6e-10*t**2
l2, = ax2.plot(t, Cr, "b-", lw=2, label="C / C0")
ax2.axhline(0.8, color="b", ls=":", lw=1); ax2.text(80, 0.81, "电容失效阈 (80%)", color="b", fontsize=9)
ax2.set_ylabel("电容量归一化", color="b"); ax2.tick_params(axis="y", labelcolor="b")
ax1.set_title("图 9  SAPC 高温老化中 ESR 上升先于电容衰减的退化轨迹(自绘示意)", fontsize=11)
fig.legend(handles=[l1, l2], loc="center", bbox_to_anchor=(0.5, 0.02), ncol=2)
save(fig, "fig09_esr_c_hightemp.png")

# =============================================================================
# Fig 10: thermo-electro-mechanical multi-field coupling
# =============================================================================
fig, ax = plt.subplots(figsize=(10.5, 5.6))
ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(0, 6)
rbox(ax, 0.6, 4.4, 2.4, 1.0, "电应力\n(纹波电流, 偏压)", "#4C78A8", fs=9.5)
rbox(ax, 8.0, 4.4, 2.4, 1.0, "热应力\n(自发热 + 环境温度)", "#E69138", fs=9.5)
rbox(ax, 4.3, 0.5, 2.4, 1.0, "机械应力\n(CTE 失配, 振动)", "#6AA84F", fs=9.5)
rbox(ax, 4.0, 2.7, 3.0, 1.1, "SAPC 芯包\n多场耦合损伤", "#990000", fs=10)
for (x1,y1,x2,y2) in [(2.9,4.7,4.1,3.6),(8.1,4.7,6.9,3.6),(5.5,1.5,5.5,2.7)]:
    arrow(ax, x1, y1, x2, y2, lw=1.8, style="<->", color="#555")
ax.text(2.0, 3.7, "I^2 * ESR\n自发热", fontsize=8.5, color="#1565C0", ha="center")
ax.text(9.0, 3.7, "ESR↑->发热↑\n正反馈", fontsize=8.5, color="#B45309", ha="center")
ax.text(7.4, 1.6, "热膨胀->分层->\n接触电阻↑", fontsize=8.5, color="#2E7D32", ha="center")
ax.text(5.5, 5.7, "热-电-机械正反馈回路: 局部 ESR↑ -> 温升↑ -> 聚合物老化↑ -> ESR↑ (热失控风险)",
        ha="center", fontsize=9.5, color="#333")
ax.set_title("图 10  SAPC 热-电-机械多场耦合失效示意(自绘示意图)", fontsize=12, pad=6)
save(fig, "fig10_coupled_fields.png")

# =============================================================================
# Fig 11: accelerated life test stress profiles
# =============================================================================
fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
ax = axes[0]
ax.fill_between([0,1000],[85,85],color="#FFCDD2",alpha=0.4)
ax.axhline(85, color="r", lw=2)
ax.set_ylim(20,100); ax.set_xlim(0,1000)
ax.text(500, 90, "85 C / 85 %RH + 额定偏压", ha="center", fontsize=9)
ax.set_title("(a) THB 双85 试验 (JESD22-A101)", fontsize=10)
ax.set_xlabel("时间 (h)"); ax.set_ylabel("温度/湿度水平")
ax = axes[1]
ax.axhline(125, color="r", lw=2); ax.set_ylim(20,160); ax.set_xlim(0,2000)
ax.text(1000, 135, "Tmax + 额定/降额偏压", ha="center", fontsize=9)
ax.set_title("(b) 高温寿命 HTOL (JESD22-A108)", fontsize=10)
ax.set_xlabel("时间 (h)"); ax.set_ylabel("温度 (C)")
ax = axes[2]
tt = np.linspace(0, 6, 400); sq = 40*np.sign(np.sin(2*np.pi*tt)) + 65
ax.plot(tt, sq, color="#6A1B9A", lw=1.8); ax.set_xlim(0,6); ax.set_ylim(-40,140)
ax.text(3, 120, "-40 <-> +125 C 循环", ha="center", fontsize=9)
ax.set_title("(c) 温度循环 (JESD22-A104)", fontsize=10)
ax.set_xlabel("循环数"); ax.set_ylabel("温度 (C)")
fig.suptitle("图 11  SAPC 常用加速寿命试验应力剖面与对应标准(自绘示意图)", fontsize=12, y=1.05)
save(fig, "fig11_alt_profiles.png")

# =============================================================================
# Fig 12: life model comparison
# =============================================================================
fig, ax = plt.subplots(figsize=(8.6, 5))
T = np.arange(25, 130, 1)
L_arr = 5000 * 2 ** ((105 - T) / 10)
ax.semilogy(T, L_arr, "b-", lw=2, label="Arrhenius (温度, 10C 法则)")
for RH, c in [(50,"tab:green"),(85,"tab:red")]:
    L_peck = L_arr * (85/RH)**3.0
    ax.semilogy(T, L_peck, c, ls="--", lw=1.8, label=f"Peck (T-H, {RH}%RH)")
ax.set_xlabel("温度 T (C)"); ax.set_ylabel("预期寿命 L (h, 对数)")
ax.grid(True, which="both", ls=":", alpha=0.5); ax.legend(fontsize=9)
ax.set_title("图 12  SAPC 寿命-应力模型对比: Arrhenius / Peck(T-H) / Eyring(自绘示意图)",
             fontsize=11)
save(fig, "fig12_life_models.png")

# =============================================================================
# Fig 13: Weibull probability plot
# =============================================================================
fig, ax = plt.subplots(figsize=(8, 5.4))
rng = np.random.default_rng(2)
for beta, eta, lbl, c in [(2.6, 3000, "T1 (低应力)", "tab:blue"),
                          (2.8, 1300, "T2 (中应力)", "tab:orange"),
                          (3.0, 600,  "T3 (高应力)", "tab:red")]:
    u = rng.uniform(0.02, 0.98, 18)
    tt = np.sort(eta * (-np.log(1 - u)) ** (1 / beta))
    n = len(tt); F = (np.arange(1, n+1) - 0.3) / (n + 0.4)
    ax.plot(np.log(tt), np.log(np.log(1/(1-F))), "o-", color=c, ms=5, label=lbl)
ax.set_xlabel("ln(t)"); ax.set_ylabel("ln(ln(1/(1-F)))")
ax.grid(ls=":", alpha=0.5); ax.legend()
ax.set_title("图 13  不同应力水平下 SAPC 失效数据的威布尔概率图(模拟示意)", fontsize=11)
save(fig, "fig13_weibull.png")

# =============================================================================
# Fig 14: physics-of-failure flow
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 4.6))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 5)
steps = [(0.1, "使命剖面\n(T, RH, V, I_ripple, 振动)", "#B4C7E7"),
         (2.45, "应力分析\n电/热/湿/机械", "#B4C7E7"),
         (4.8, "失效机理\n聚合物热氧化/去掺杂/分层", "#F4B183"),
         (7.3, "寿命模型\nArrhenius/Peck/Eyring", "#C5E0B4"),
         (9.75, "可靠度评估\nWeibull, MTTF, FIT", "#FFD966")]
for x, t, c in steps:
    rbox(ax, x, 2.0, 2.15, 1.1, t, c, tc="#1A1A1A", fs=9)
for i in range(4):
    arrow(ax, steps[i][0]+2.15, 2.55, steps[i+1][0], 2.55, lw=1.8)
ax.text(6, 0.9, "反馈: 监测数据反演机理参数, 更新模型(数字孪生/预测性维护)",
        ha="center", fontsize=9.5, color="#444")
arrow(ax, 10.8, 2.0, 3.5, 1.2, color="#999", lw=1.2)
ax.set_title("图 14  基于失效物理(PoF)的 SAPC 可靠性分析流程(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig14_pof_flow.png")

# =============================================================================
# Fig 15: condition monitoring & RUL architecture
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 5))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 5)
rbox(ax, 0.2, 3.4, 2.3, 1.0, "在线测量\nV, I, T, 纹波", "#B4C7E7", tc="#111", fs=9)
rbox(ax, 2.9, 3.4, 2.3, 1.0, "信号处理\nFFT/小波/滤波", "#B4C7E7", tc="#111", fs=9)
rbox(ax, 5.6, 3.4, 2.3, 1.0, "参数辨识\nESR, C, R_leak", "#F4B183", tc="#111", fs=9)
rbox(ax, 8.3, 3.4, 2.8, 1.0, "健康指标 (HI/SOH)", "#C5E0B4", tc="#111", fs=9)
rbox(ax, 2.9, 1.0, 2.3, 1.0, "退化模型\n物理 + 数据驱动", "#F9CB9C", tc="#111", fs=9)
rbox(ax, 5.6, 1.0, 2.3, 1.0, "状态估计\nKF/粒子滤波/DL", "#F9CB9C", tc="#111", fs=9)
rbox(ax, 8.3, 1.0, 2.8, 1.0, "RUL 预测 -> 维护决策", "#FFD966", tc="#111", fs=9)
for (x1,y1,x2,y2) in [(2.5,3.9,2.9,3.9),(5.2,3.9,5.6,3.9),(7.9,3.9,8.3,3.9),
                      (9.7,3.4,9.7,2.0),(5.2,1.5,5.6,1.5),(7.9,1.5,8.3,1.5),
                      (4.05,3.4,4.05,2.0)]:
    arrow(ax, x1, y1, x2, y2, lw=1.5)
ax.set_title("图 15  SAPC 状态监测与剩余寿命(RUL)预测架构(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig15_cm_rul.png")

# =============================================================================
# Fig 16: research-gap -> chapter / future-work mapping
# =============================================================================
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 6)
gaps = [
    ("研究空白 G1: 湿热-去掺杂\n微观机理定量模型缺乏", "对应第 3 章 / 未来工作 (1)"),
    ("研究空白 G2: 高温热氧老化\n活化能与材料体系强相关", "对应第 4 章 / 未来工作 (2)"),
    ("研究空白 G3: 热-电-机械\n多场耦合模型尚不成熟", "对应第 5 章 / 未来工作 (3)"),
    ("研究空白 G4: 小样本/高可靠\n下寿命评估不确定性大", "对应第 6 章 / 未来工作 (4)"),
    ("研究空白 G5: 在线监测特征\n与 RUL 预测精度不足", "对应第 6-7 章 / 未来工作 (5)"),
]
y = 5.0
for g, m in gaps:
    rbox(ax, 0.4, y-0.45, 5.2, 0.85, g, "#E06666", tc="white", fs=9)
    rbox(ax, 6.4, y-0.45, 5.0, 0.85, m, "#4C78A8", tc="white", fs=9)
    arrow(ax, 5.6, y-0.02, 6.4, y-0.02, lw=1.6)
    y -= 1.05
ax.set_title("图 16  SAPC 可靠性研究空白与本文章节/未来工作的映射(自绘示意图)",
             fontsize=12, pad=6)
save(fig, "fig16_gap_map.png")

print("\nAll SAPC figures generated to:", FIG)
