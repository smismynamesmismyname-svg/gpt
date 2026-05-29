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

# Robustly select an installed CJK sans face (the .ttc collection may register
# only under the JP/TC/KR name; the Han glyphs we need are shared across them).
_AVAILABLE = {f.name for f in fm.fontManager.ttflist}
_CJK = None
for _cand in ("Noto Sans CJK SC", "Noto Sans CJK JP", "Noto Sans CJK TC",
              "Noto Sans CJK KR", "WenQuanYi Zen Hei", "Source Han Sans SC",
              "Microsoft YaHei", "SimHei"):
    if _cand in _AVAILABLE:
        _CJK = _cand
        break
plt.rcParams["font.sans-serif"] = ([_CJK] if _CJK else []) + ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 11
print("Using CJK font for figures:", _CJK)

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
# Fig 16: research-gap -> chapter / future-work mapping (G1-G8)
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 7.2))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 8.6)
gaps = [
    ("G1 湿热-去掺杂/分层机理\n定量微观模型缺乏", "第 4 章 / 方向(1)"),
    ("G2 高温热氧活化能\n与材料/气密强相关、未标准化", "第 5 章 / 方向(1)"),
    ("G3 热-电-机械(-湿)\n多场耦合模型不成熟", "第 6,7 章 / 方向(2)"),
    ("G4 电应力与自愈\n定量描述不足", "第 6 章 / 方向(1)(2)"),
    ("G5 叠层结构级可靠性\n(一致性/均流/分层)", "第 2,7 章 / 方向(2)"),
    ("G6 小样本/变工况寿命评估\n范式与数据库缺乏", "第 8,9 章 / 方向(3)(4)"),
    ("G7 多尺度 PoF 与\n物理-数据融合未贯通", "第 10 章 / 方向(1)(5)"),
    ("G8 SAPC 专用监测与\nRUL/数字孪生处早期", "第 11 章 / 方向(5)"),
]
y = 8.0
for g, m in gaps:
    rbox(ax, 0.4, y-0.42, 6.2, 0.82, g, "#E06666", tc="white", fs=9)
    rbox(ax, 7.4, y-0.42, 4.2, 0.82, m, "#4C78A8", tc="white", fs=9)
    arrow(ax, 6.6, y-0.01, 7.4, y-0.01, lw=1.6)
    y -= 0.98
ax.set_title("图 16  SAPC 可靠性研究空白(G1-G8)与本文章节/未来方向的映射(自绘示意图)",
             fontsize=12, pad=6)
save(fig, "fig16_gap_map.png")

print("\nAll SAPC figures generated to:", FIG)



# =============================================================================
# Fig 17: application landscape & typical operating conditions
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 6))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 7)
rbox(ax, 4.7, 6.0, 2.6, 0.8, "SAPC 应用领域", "#2F4B7C", fs=11)
apps = [
    (0.4, "服务器/数据中心\n电源 + VRM", "#4C78A8", "中温, 大纹波, 长寿命"),
    (3.1, "汽车电子\nECU/DC-DC/48V", "#E69138", "高温, 振动, 温度循环"),
    (5.8, "新能源变流器\n光伏/储能", "#6AA84F", "宽温, 户外湿, 长寿命"),
    (8.5, "通信/工业\nSMPS", "#8E7CC3", "中温, 连续运行"),
    (10.6, "航天/高可靠", "#CC0000", "真空, 辐照, 高低温"),
]
for x, t, c, cond in apps:
    w = 2.4 if x < 10 else 1.3
    rbox(ax, x, 3.7, w, 1.1, t, c, fs=9)
    ax.plot([6.0, x + w/2], [6.0, 4.8], color="#888", lw=1.0)
    ax.text(x + w/2, 3.3, cond, ha="center", fontsize=7.8, color="#444")
ax.text(6.0, 1.8, "共性需求: 低 ESR + 大纹波电流 + 长寿命 + 高可靠 + 良性失效",
        ha="center", fontsize=10, color="#1F3A5F",
        bbox=dict(boxstyle="round", fc="#EEF3FA", ec="#4C78A8"))
ax.text(6.0, 0.8, "不同场景的温度/湿度/纹波/振动剖面差异 -> 主导失效机理与设计重点不同",
        ha="center", fontsize=9, color="#555")
ax.set_title("图 17  SAPC 应用领域与典型工况全景(自绘示意图)", fontsize=13, pad=6)
save(fig, "fig17_app_landscape.png")

# =============================================================================
# Fig 18: comparison of capacitor types (radar)
# =============================================================================
cats = ["容量密度", "低 ESR", "纹波能力", "高频特性", "耐压", "失效安全性"]
N = len(cats)
ang = np.linspace(0, 2*np.pi, N, endpoint=False).tolist(); ang += ang[:1]
def radar(vals):
    v = vals + vals[:1]; return v
data = {
    "MLCC":        [2, 5, 3, 5, 5, 2],
    "薄膜":         [1.5, 4, 4.5, 4, 5, 4],
    "液态铝电解":    [5, 1.5, 3, 2, 4, 3],
    "聚合物钽":      [4.5, 4.5, 4, 4, 3, 2.5],
    "SAPC":        [3.8, 5, 4.5, 4.5, 2.5, 4.5],
}
fig, ax = plt.subplots(figsize=(7.6, 6.4), subplot_kw=dict(polar=True))
colors = ["#9E9E9E", "#8E7CC3", "#E69138", "#6AA84F", "#CC0000"]
for (k, v), c in zip(data.items(), colors):
    lw = 2.6 if k == "SAPC" else 1.4
    ax.plot(ang, radar(v), color=c, lw=lw, label=k)
    if k == "SAPC":
        ax.fill(ang, radar(v), color=c, alpha=0.12)
ax.set_xticks(ang[:-1]); ax.set_xticklabels(cats, fontsize=10)
ax.set_yticks([1,2,3,4,5]); ax.set_yticklabels(["1","2","3","4","5"], fontsize=8)
ax.set_ylim(0, 5)
ax.legend(loc="upper right", bbox_to_anchor=(1.28, 1.12), fontsize=9)
ax.set_title("图 18  SAPC 与各类电容器综合性能对比(自绘示意, 5 分制定性评分)",
             fontsize=12, pad=18)
save(fig, "fig18_cap_compare.png")

# =============================================================================
# Fig 19: manufacturing process flow
# =============================================================================
fig, ax = plt.subplots(figsize=(12, 5.2))
ax.axis("off"); ax.set_xlim(0, 12.5); ax.set_ylim(0, 5)
steps = [
    "铝箔蚀刻\n(增大比表面积)",
    "阳极氧化(化成)\n生成 Al2O3 介质",
    "导电聚合物成型\n原位聚合/分散液浸渍",
    "石墨层 + 银浆\n阴极引出",
    "芯包叠层 +\n引线框架连接",
    "环氧模塑封装\n端子成型",
    "老化/再化成\n筛选分选",
]
x = 0.15; w = 1.62
for i, s in enumerate(steps):
    c = "#B4C7E7" if i in (0,1) else ("#F4B183" if i in (2,3) else "#C5E0B4")
    rbox(ax, x, 2.7, w, 1.3, s, c, tc="#111", fs=8.4)
    if i < len(steps) - 1:
        arrow(ax, x + w, 3.35, x + w + 0.12, 3.35, lw=1.6)
    x += w + 0.12
ax.text(6.2, 1.7, "关键可靠性影响点: 化成电压->介质厚度/耐压 ; 聚合物工艺->ESR/界面 ; "
        "封装->阻湿 ; 老化->漏电稳定",
        ha="center", fontsize=8.6, color="#B71C1C")
ax.set_title("图 19  SAPC 典型制造工艺流程(自绘示意图)", fontsize=13, pad=6)
save(fig, "fig19_process_flow.png")

# =============================================================================
# Fig 20: parameters vs temperature & frequency
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
ax = axes[0]
f = np.logspace(2, 7, 400)
for ESR0, c, lbl in [(0.012, "tab:blue", "SAPC (低 ESR)")]:
    Z = np.sqrt(ESR0**2 + (1/(2*np.pi*f*100e-6) - 2*np.pi*f*3e-9)**2)
    ax.loglog(f, Z, color=c, lw=2.2, label=lbl + " |Z|")
ax.axhline(0.012, color="tab:red", ls="--", lw=1.4, label="ESR 谷值")
ax.set_xlabel("频率 f (Hz)"); ax.set_ylabel("|Z| (ohm)")
ax.grid(True, which="both", ls=":", alpha=0.5); ax.legend(fontsize=8.5)
ax.set_title("(a) 阻抗-频率: 容性->谐振(谷=ESR)->感性", fontsize=10)
ax = axes[1]
T = np.linspace(-55, 125, 200)
esr_sapc = 1 + 0.02*np.exp(-(T+55)/40)         # 平缓
esr_wet = 1 + 6*np.exp(-(T+55)/22)             # 低温急升
ax.plot(T, esr_sapc, color="tab:blue", lw=2.2, label="SAPC ESR (平缓)")
ax.plot(T, esr_wet, color="tab:orange", lw=2.0, ls="--", label="液态铝 ESR (低温恶化)")
ax.set_xlabel("温度 (C)"); ax.set_ylabel("ESR / ESR(25C)")
ax.grid(ls=":", alpha=0.5); ax.legend(fontsize=8.5)
ax.set_title("(b) ESR-温度: SAPC 低温特性优", fontsize=10)
fig.suptitle("图 20  SAPC 的 ESR/阻抗随频率与温度的典型变化(自绘示意, 趋势依据 [6][66])",
             fontsize=12, y=1.03)
save(fig, "fig20_param_tempfreq.png")

# =============================================================================
# Fig 21: failure-mode classification tree
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 6))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 7)
rbox(ax, 4.8, 6.0, 2.4, 0.8, "SAPC 失效", "#2F4B7C", fs=11)
rbox(ax, 1.8, 4.3, 3.2, 0.9, "退化(wear-out)失效\n参数缓慢漂移", "#F4B183", tc="#111", fs=9)
rbox(ax, 7.0, 4.3, 3.2, 0.9, "突发(catastrophic)失效\n击穿/严重分层", "#E06666", fs=9)
ax.plot([6.0,3.4],[6.0,5.2],color="#888"); ax.plot([6.0,8.6],[6.0,5.2],color="#888")
for x, t in [(0.4,"ESR 上升\n(聚合物老化/分层)"), (3.1,"漏电流升高\n(介质/电化学)"),
             (5.8,"容量衰减\n(阴极脱接)")]:
    rbox(ax, x, 2.4, 2.4, 1.0, t, "#FCE5CD", tc="#111", fs=8.4)
    ax.plot([3.4, x+1.2],[4.3,3.4],color="#aaa",lw=0.9)
for x, t in [(8.2,"介质击穿\n(短路->自愈)"), (10.4,"开路\n(良性, 非燃爆)")]:
    rbox(ax, x, 2.4, 1.9, 1.0, t, "#F9CBCB", tc="#111", fs=8.4)
    ax.plot([8.6, x+0.95],[4.3,3.4],color="#aaa",lw=0.9)
ax.text(6.0, 1.2, "终态多为良性开路: 导电聚合物自愈(缺陷处绝缘化) + 阴极网络脱接, 无 MnO2 钽点燃风险",
        ha="center", fontsize=8.8, color="#1F3A5F",
        bbox=dict(boxstyle="round", fc="#EEF3FA", ec="#4C78A8"))
ax.set_title("图 21  SAPC 失效模式分类树(自绘示意, 依据 [2][6][32])", fontsize=12, pad=6)
save(fig, "fig21_failure_modes_tree.png")

# =============================================================================
# Fig 22: voltage-temperature derating curve
# =============================================================================
fig, ax = plt.subplots(figsize=(8.6, 5))
T = np.linspace(-55, 125, 200)
v_allow = np.ones_like(T)
v_allow[T > 85] = 1 - (T[T > 85] - 85) / (125 - 85) * 0.4   # 85C 以上线性降到 60%
ax.plot(T, v_allow*100, color="#1F3A5F", lw=2.4, label="允许工作电压 (%U_R)")
ax.fill_between(T, 0, v_allow*100, color="#C5E0B4", alpha=0.4)
ax.axhline(80, color="tab:blue", ls=":", lw=1.2)
ax.axhline(50, color="tab:red", ls=":", lw=1.2)
ax.text(-50, 82, "一般工业降额上限 ~80%", color="tab:blue", fontsize=8.5)
ax.text(-50, 52, "高可靠/航天更激进降额 ~50%", color="tab:red", fontsize=8.5)
ax.text(95, 50, "高温段进一步\n降压降纹波", color="#B71C1C", fontsize=8.5, ha="center")
ax.set_xlabel("环境/热点温度 (C)"); ax.set_ylabel("允许工作电压 (% 额定)")
ax.set_ylim(0, 110); ax.grid(ls=":", alpha=0.5); ax.legend(fontsize=9, loc="lower left")
ax.set_title("图 22  SAPC 电压-温度降额曲线示意(自绘, 依据 [38][40][55])", fontsize=11)
save(fig, "fig22_derating.png")

# =============================================================================
# Fig 23: DC bias / oxide field-induced degradation
# =============================================================================
fig, ax = plt.subplots(figsize=(10.5, 5)); ax.axis("off")
ax.set_xlim(0, 11); ax.set_ylim(0, 5.5)
ax.add_patch(Rectangle((1, 2.2), 9, 1.0, facecolor="#C8C8C8", edgecolor="#333"))
ax.text(5.5, 2.7, "铝阳极 (Al)", ha="center", fontsize=9)
ax.add_patch(Rectangle((1, 3.2), 9, 0.5, facecolor="#FFE0B2", edgecolor="#E65100"))
ax.text(5.5, 3.45, "Al2O3 介质 (场强 E = U/d)", ha="center", fontsize=8.5, color="#E65100")
ax.add_patch(Rectangle((1, 3.7), 9, 1.0, facecolor="#C5E0B4", edgecolor="#558B2F"))
ax.text(5.5, 4.2, "导电聚合物阴极 (PEDOT)", ha="center", fontsize=9, color="#33691E")
# defect site
ax.plot(4.0, 3.45, marker="*", color="#B71C1C", ms=18)
ax.annotate("缺陷/水解位点\n局部场强集中", xy=(4.0, 3.45), xytext=(1.6, 0.8),
            fontsize=8.2, color="#B71C1C",
            arrowprops=dict(arrowstyle="->", color="#B71C1C"))
ax.annotate("局部漏电/微击穿 -> 聚合物焦耳热\n-> 氧化分解绝缘化(自愈) -> 良性开路趋势",
            xy=(4.0, 3.95), xytext=(6.0, 0.8), fontsize=8.2, color="#1565C0",
            arrowprops=dict(arrowstyle="->", color="#1565C0"))
ax.text(5.5, 5.15, "直流偏压: 维持工作的条件, 也是介质场致退化与击穿的驱动力",
        ha="center", fontsize=9.5, color="#333")
ax.set_title("图 23  直流偏压下 Al2O3 介质局部场致退化与自愈机理(自绘, 参考 [7][8][20])",
             fontsize=11.5, pad=4)
save(fig, "fig23_bias_mechanism.png")

# =============================================================================
# Fig 24: ripple self-heating thermal model + positive feedback
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
ax = axes[0]; ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
rbox(ax, 0.5, 4.6, 3.0, 0.9, "纹波电流 I_rms", "#4C78A8", fs=9)
rbox(ax, 0.5, 3.1, 3.0, 0.9, "损耗 P=I^2*ESR", "#E69138", fs=9)
rbox(ax, 0.5, 1.6, 3.0, 0.9, "热点温升 dT=P*Rth", "#CC0000", fs=9)
arrow(ax, 2.0, 4.6, 2.0, 4.0); arrow(ax, 2.0, 3.1, 2.0, 2.5)
# RC thermal network
ax.plot([4.5,9.2],[3.0,3.0],"k",lw=1.5)
for i in range(3):
    ax.add_patch(Rectangle((5.0+i*1.3, 2.85),0.6,0.3, fill=False, lw=1.6))
    ax.text(5.3+i*1.3, 3.45, ["Rth1","Rth2","Rth3"][i], fontsize=8, ha="center")
ax.text(4.4, 3.3, "T_core", fontsize=8.5); ax.text(9.0, 3.3, "T_amb", fontsize=8.5)
ax.text(6.8, 2.2, "热路: 芯包->封装->环境", fontsize=8.5, color="#444", ha="center")
ax.set_title("(a) 自发热等效热路模型", fontsize=10)
ax = axes[1]
import matplotlib.patches as mp
ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
cyc = [("ESR 上升",1.6,4.4),("温升 增大",6.4,4.4),("聚合物老化\n加速",6.4,1.5),("(回到)ESR↑",1.6,1.5)]
for t,x,y in cyc:
    rbox(ax, x-1.3, y-0.45, 2.6, 0.9, t, "#990000", fs=8.6)
arrow(ax,2.9,4.4,5.1,4.4); arrow(ax,6.4,3.95,6.4,2.0)
arrow(ax,5.1,1.5,2.9,1.5); arrow(ax,1.6,2.0,1.6,3.95)
ax.text(4.0,3.0,"正反馈\n(热失控风险)",ha="center",fontsize=10,color="#B71C1C",fontweight="bold")
ax.set_title("(b) ESR-温升正反馈回路", fontsize=10)
fig.suptitle("图 24  纹波电流自发热与 ESR-温升正反馈(自绘示意, 机理参考 [40][41][70])",
             fontsize=12, y=1.03)
save(fig, "fig24_ripple_selfheat.png")

# =============================================================================
# Fig 25: reflow temperature profile
# =============================================================================
fig, ax = plt.subplots(figsize=(9, 4.8))
t = np.linspace(0, 360, 400)
T = np.piecewise(t,
    [t < 90, (t >= 90) & (t < 180), (t >= 180) & (t < 240),
     (t >= 240) & (t < 300), t >= 300],
    [lambda t: 25 + (150-25)/90*t,
     lambda t: 150 + (180-150)/90*(t-90),
     lambda t: 180 + (255-180)/60*(t-180),
     lambda t: 255 - (255-180)/60*(t-240),
     lambda t: 180 - (180-40)/60*(t-300)])
ax.plot(t, T, color="#CC0000", lw=2.4)
ax.axhline(217, color="tab:blue", ls=":", lw=1.2); ax.text(5, 220, "液相线 ~217C", color="tab:blue", fontsize=8.5)
ax.axhline(255, color="#B71C1C", ls=":", lw=1.0); ax.text(250, 258, "峰值 ~245-260C", color="#B71C1C", fontsize=8.5, ha="center")
ax.fill_between(t, 25, T, where=(T>=180), color="#FCE5CD", alpha=0.5)
ax.annotate("预热", (45,90), fontsize=8.5, ha="center")
ax.annotate("均热", (135,165), fontsize=8.5, ha="center")
ax.annotate("回流(峰值)", (240,235), fontsize=8.5, ha="center")
ax.annotate("冷却", (330,120), fontsize=8.5, ha="center")
ax.set_xlabel("时间 (s)"); ax.set_ylabel("温度 (C)")
ax.grid(ls=":", alpha=0.5)
ax.set_title("图 25  无铅再流焊温度曲线及其热-机械影响(自绘, 依据 [6][35])", fontsize=11)
save(fig, "fig25_reflow_profile.png")

# =============================================================================
# Fig 26: surge / inrush current & reverse voltage
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.2))
ax = axes[0]
t = np.linspace(0, 5, 500)
i = 8*np.exp(-t/0.4)*(t>=0)
ax.plot(t, i, color="#1565C0", lw=2.2)
ax.fill_between(t, 0, i, color="#BBDEFB", alpha=0.5)
ax.set_xlabel("时间 (ms)"); ax.set_ylabel("浪涌电流 (A, 示意)")
ax.set_title("(a) 上电浪涌(inrush): 瞬时大电流 -> ESR/引线发热", fontsize=9.5)
ax.grid(ls=":", alpha=0.5)
ax = axes[1]; ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,5)
rbox(ax, 0.4, 3.4, 2.6, 1.0, "浪涌/通断", "#4C78A8", fs=9)
rbox(ax, 0.4, 1.4, 2.6, 1.0, "反向电压", "#E69138", fs=9)
rbox(ax, 3.8, 3.4, 2.6, 1.0, "局部发热/\n自愈消耗", "#F4B183", tc="#111", fs=9)
rbox(ax, 3.8, 1.4, 2.6, 1.0, "氧化膜整流\n特性破坏", "#F4B183", tc="#111", fs=9)
rbox(ax, 7.2, 2.4, 2.6, 1.0, "漏电↑/击穿\n(良性开路)", "#CC0000", fs=9)
arrow(ax,3.0,3.9,3.8,3.9); arrow(ax,3.0,1.9,3.8,1.9)
arrow(ax,6.4,3.9,7.2,3.0); arrow(ax,6.4,1.9,7.2,2.8)
ax.set_title("(b) 浪涌/反压的失效路径(无点燃风险)", fontsize=9.5)
fig.suptitle("图 26  浪涌/通断电流与反向电压下的应力与失效(自绘, 依据 [8][19][38])",
             fontsize=12, y=1.02)
save(fig, "fig26_surge_inrush.png")

# =============================================================================
# Fig 27: thermal cycling -> delamination crack growth
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.4))
ax = axes[0]; ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,5)
layers = [("引线框架/封装", "#BDBDBD", 3.9), ("银浆/石墨", "#9E9E9E", 3.3),
          ("导电聚合物", "#C5E0B4", 2.7), ("Al2O3 介质", "#FFE0B2", 2.4),
          ("铝阳极", "#C8C8C8", 1.6)]
for t,c,y in layers:
    ax.add_patch(Rectangle((1.2, y), 7.6, 0.55, facecolor=c, edgecolor="#555"))
    ax.text(9.0, y+0.27, t, fontsize=7.6, va="center")
# crack
ax.plot([3.0,3.6,4.1,4.8],[2.95,3.05,2.98,3.08], color="#B71C1C", lw=2.2)
ax.annotate("界面分层/裂纹\n(CTE 失配剪应力)", xy=(3.9,3.0), xytext=(1.2,0.6),
            fontsize=8, color="#B71C1C", arrowprops=dict(arrowstyle="->", color="#B71C1C"))
ax.set_title("(a) 层间 CTE 失配 -> 界面分层", fontsize=10)
ax = axes[1]
N = np.linspace(0, 3000, 200)
for dT, c in [(100,"tab:green"),(165,"tab:orange"),(200,"tab:red")]:
    a = 0.02*(dT/100)**2.0*N    # crack length vs cycles (示意)
    ax.plot(N, a, color=c, lw=2, label=f"dT={dT}C")
ax.axhline(5, color="k", ls=":", lw=1); ax.text(50, 5.1, "分层失效阈(示意)", fontsize=8)
ax.set_xlabel("温度循环数 N"); ax.set_ylabel("分层/裂纹长度 (示意)")
ax.legend(fontsize=8.5); ax.grid(ls=":", alpha=0.5)
ax.set_title("(b) 裂纹随循环数扩展 (Coffin-Manson 型)", fontsize=10)
fig.suptitle("图 27  温度循环下界面分层与裂纹扩展(自绘示意, 参考 [11][51])", fontsize=12, y=1.02)
save(fig, "fig27_thermal_cycle_crack.png")

# =============================================================================
# Fig 28: multiphysics coupling framework
# =============================================================================
fig, ax = plt.subplots(figsize=(11, 6)); ax.axis("off")
ax.set_xlim(0, 11); ax.set_ylim(0, 6.5)
rbox(ax, 0.4, 5.2, 2.6, 0.9, "电路/损耗模型\nESR 损耗", "#4C78A8", fs=8.6)
rbox(ax, 4.2, 5.2, 2.6, 0.9, "热场模型\n热点温度", "#E69138", fs=8.6)
rbox(ax, 8.0, 5.2, 2.6, 0.9, "热-机械模型\n界面应力/分层", "#6AA84F", fs=8.6)
rbox(ax, 2.2, 2.9, 2.6, 0.9, "湿气扩散模型\n芯包含水量", "#8E7CC3", fs=8.6)
rbox(ax, 6.2, 2.9, 2.6, 0.9, "失效物理/退化\nESR(t),LC(t),C(t)", "#CC0000", fs=8.6)
rbox(ax, 4.2, 0.7, 2.6, 0.9, "寿命/RUL 分布", "#FFD966", tc="#111", fs=8.6)
arrow(ax,3.0,5.65,4.2,5.65); arrow(ax,6.8,5.65,8.0,5.65)
arrow(ax,5.5,5.2,5.5,3.8, color="#888"); arrow(ax,9.3,5.2,7.5,3.8, color="#888")
arrow(ax,3.5,2.9,5.0,2.9, color="#888")
arrow(ax,7.0,2.9,5.8,1.6); 
arrow(ax,6.2,3.35,3.0,5.2, style="<-", color="#B71C1C", lw=1.4)
ax.text(2.2,4.4,"分层/老化反馈修正 ESR/损耗 (闭环)", fontsize=8.2, color="#B71C1C")
ax.set_title("图 28  SAPC 电-热-机械(-湿)多物理场耦合建模框架(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig28_multiphysics.png")

# =============================================================================
# Fig 29: test standard hierarchy
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 5.6)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 6)
rbox(ax, 0.4, 4.6, 3.4, 1.0, "产品分规范\nIEC 60384-25/26", "#B4C7E7", tc="#111", fs=9)
rbox(ax, 4.3, 4.6, 3.4, 1.0, "试验方法\nJESD22-A101/104/108", "#F4B183", tc="#111", fs=9)
rbox(ax, 8.2, 4.6, 3.4, 1.0, "失效模型\nJEP122", "#C5E0B4", tc="#111", fs=9)
rbox(ax, 2.4, 2.6, 3.4, 1.0, "车规鉴定\nAEC-Q200 Rev.E", "#FFD966", tc="#111", fs=9)
rbox(ax, 6.4, 2.6, 3.4, 1.0, "航天评估\nNASA NEPP/降额", "#F9CB9C", tc="#111", fs=9)
rbox(ax, 4.3, 0.6, 3.4, 1.0, "SAPC 可靠性鉴定方案", "#990000", fs=9.5)
for x in (2.1,4.1,9.9):
    arrow(ax, x, 4.6, x*0+ (4.0 if x<5 else 7.0) , 3.6, color="#999", lw=1.0)
arrow(ax, 4.1, 2.6, 5.4, 1.6, color="#888"); arrow(ax, 8.1, 2.6, 6.6, 1.6, color="#888")
ax.text(6.0, 5.75, "层级: 产品规范 + 试验方法 + 失效模型 -> 应用级鉴定(车规/航天)",
        ha="center", fontsize=9, color="#333")
ax.set_title("图 29  SAPC 可靠性试验标准体系与适用范围(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig29_test_standard_map.png")

# =============================================================================
# Fig 30: HAST / HALT profiles
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
ax = axes[0]
ax.axhline(130, color="tab:red", lw=2); ax.set_ylim(60,150); ax.set_xlim(0,200)
ax.fill_between([0,200],[130,130],color="#FFCDD2",alpha=0.3)
ax.text(100, 138, "130C / 85%RH (+加压) 偏压", ha="center", fontsize=9)
ax.set_xlabel("时间 (h)"); ax.set_ylabel("温度 (C)")
ax.set_title("(a) HAST 高加速应力(数十-数百小时)", fontsize=10)
ax = axes[1]
t = np.linspace(0, 8, 600)
T = 40*np.sign(np.sin(2*np.pi*t/1.0)) + 40 + 8*np.sin(2*np.pi*t/0.05)
ax.plot(t, T, color="#6A1B9A", lw=1.0)
ax.set_xlim(0,8); ax.set_ylim(-60,140)
ax.text(4, 120, "快速温变 + 振动叠加", ha="center", fontsize=9)
ax.set_xlabel("时间"); ax.set_ylabel("温度 (C)")
ax.set_title("(b) HALT 暴露设计薄弱点(非外推寿命)", fontsize=10)
fig.suptitle("图 30  HAST/HALT 强化应力试验剖面(自绘示意, 依据 [18][48])", fontsize=12, y=1.04)
save(fig, "fig30_hast_halt.png")

# =============================================================================
# Fig 31: acceleration factor / Weibull-Arrhenius
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
ax = axes[0]
Tuse = np.linspace(40, 120, 100)
for Ea, c in [(0.4,"tab:green"),(0.6,"tab:orange"),(0.9,"tab:red")]:
    AF = np.exp(Ea/8.617e-5*(1/(Tuse+273.15) - 1/(125+273.15)))
    ax.semilogy(Tuse, AF, color=c, lw=2, label=f"Ea={Ea} eV")
ax.set_xlabel("使用温度 (C)  [应力温度=125C]"); ax.set_ylabel("加速因子 AF (对数)")
ax.legend(fontsize=8.5); ax.grid(True, which="both", ls=":", alpha=0.5)
ax.set_title("(a) Arrhenius 加速因子随 Ea/温度", fontsize=10)
ax = axes[1]
Tk = np.array([398, 423, 448, 473])
eta = np.array([8000, 2600, 950, 380])    # 特征寿命 vs 温度 (示意)
ax.plot(1000/Tk, np.log(eta), "o-", color=NAVY, lw=2, ms=7)
ax.set_xlabel("1000/T (1/K)"); ax.set_ylabel("ln(特征寿命 eta)")
ax.grid(ls=":", alpha=0.5)
ax.text(0.4, 0.85, "斜率 ~ Ea/kB\n外推使用温度寿命", transform=ax.transAxes,
        fontsize=9, color="#B71C1C")
ax.set_title("(b) Weibull-Arrhenius 外推", fontsize=10)
fig.suptitle("图 31  加速因子与 Weibull-Arrhenius 外推(自绘示意, 依据 [13][49][53])",
             fontsize=12, y=1.03)
save(fig, "fig31_accel_factor.png")

# =============================================================================
# Fig 32: bathtub curve
# =============================================================================
fig, ax = plt.subplots(figsize=(9, 4.8))
t = np.linspace(0.05, 10, 500)
early = 0.8*np.exp(-t/0.8)
rand = 0.08*np.ones_like(t)
wear = 0.01*np.exp((t-6)/1.2)
ax.plot(t, early+rand+wear, color="#1F3A5F", lw=2.4)
ax.plot(t, early+rand, color="tab:blue", ls=":", lw=1.2)
ax.plot(t, rand+wear, color="tab:red", ls=":", lw=1.2)
ax.fill_between(t, 0, early+rand+wear, where=(t>5.2), color="#FCE5CD", alpha=0.5)
ax.text(0.6, 0.7, "早期失效\n(筛选剔除)", fontsize=8.5, color="tab:blue")
ax.text(3.0, 0.16, "随机失效 (偶然)", fontsize=8.5, color="#444")
ax.text(7.2, 0.6, "退化失效\nSAPC 主导区\n(聚合物老化/分层)", fontsize=8.5, color="#B71C1C", ha="center")
ax.set_xlabel("时间"); ax.set_ylabel("失效率 lambda(t)")
ax.set_ylim(0, 1.0); ax.set_xticks([]); ax.grid(ls=":", alpha=0.4)
ax.set_title("图 32  浴盆曲线与 SAPC 的退化(wear-out)失效区(自绘示意, 依据 [14][50])", fontsize=11)
save(fig, "fig32_bathtub.png")

# =============================================================================
# Fig 33: Wiener / Gamma degradation paths + RUL distribution
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
rng = np.random.default_rng(11)
ax = axes[0]
t = np.linspace(0, 100, 200)
for _ in range(6):
    drift = 0.01*np.exp(rng.uniform(-0.1,0.1))
    path = 1 + drift*t + np.cumsum(rng.normal(0, 0.02, len(t)))
    ax.plot(t, path, lw=1.0, alpha=0.8)
ax.axhline(2.0, color="r", ls="--", lw=1.4); ax.text(2, 2.04, "ESR 失效阈 (2x)", color="r", fontsize=8.5)
ax.set_xlabel("时间 (a.u.)"); ax.set_ylabel("ESR/ESR0 (健康指标)")
ax.set_title("(a) 退化路径(Wiener 含噪 / Gamma 单调)", fontsize=10)
ax.grid(ls=":", alpha=0.4)
ax = axes[1]
x = np.linspace(40, 120, 300)
mu, s = 78, 9
pdf = np.exp(-(x-mu)**2/(2*s**2))/(s*np.sqrt(2*np.pi))
ax.plot(x, pdf, color=NAVY, lw=2.2)
ax.fill_between(x, 0, pdf, where=(x>=66)&(x<=90), color="#C5E0B4", alpha=0.5)
ax.axvline(mu, color="r", ls="--", lw=1.2); ax.text(mu+1, pdf.max()*0.9, "RUL 中位", color="r", fontsize=8.5)
ax.text(67, pdf.max()*0.3, "90% 置信区间", fontsize=8.5, color="#33691E")
ax.set_xlabel("剩余寿命 RUL (a.u.)"); ax.set_ylabel("概率密度")
ax.set_title("(b) 首达阈值 -> RUL 分布(含不确定性)", fontsize=10)
fig.suptitle("图 33  Wiener/Gamma 退化路径与 RUL 分布(自绘示意, 依据 [43][44][45])",
             fontsize=12, y=1.03)
save(fig, "fig33_degradation_paths.png")

# =============================================================================
# Fig 34: physics-data fusion digital twin
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 5.4)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 6)
rbox(ax, 0.3, 4.4, 2.6, 1.0, "物理实体 SAPC\n(传感: V/I/T)", "#B4C7E7", tc="#111", fs=8.6)
rbox(ax, 3.3, 4.4, 2.6, 1.0, "数据采集/特征\nESR,C 在线辨识", "#B4C7E7", tc="#111", fs=8.6)
rbox(ax, 0.3, 1.6, 2.6, 1.0, "PoF/电-热模型\n(结构+约束)", "#C5E0B4", tc="#111", fs=8.6)
rbox(ax, 3.3, 1.6, 2.6, 1.0, "状态估计\nKF/PF 更新参数", "#F4B183", tc="#111", fs=8.6)
rbox(ax, 6.6, 3.0, 2.6, 1.1, "数字孪生\n(虚拟镜像)", "#8E7CC3", fs=9)
rbox(ax, 9.5, 4.4, 2.2, 1.0, "RUL + 置信区间", "#FFD966", tc="#111", fs=8.6)
rbox(ax, 9.5, 1.6, 2.2, 1.0, "维护/降额决策", "#FFD966", tc="#111", fs=8.6)
arrow(ax,2.9,4.9,3.3,4.9); arrow(ax,2.9,2.1,3.3,2.1)
arrow(ax,5.9,4.9,6.6,3.9); arrow(ax,5.9,2.1,6.6,3.3)
arrow(ax,9.2,3.7,9.5,4.6); arrow(ax,9.2,3.4,9.5,2.1)
arrow(ax,10.6,1.6,10.6,1.2, color="#888"); 
ax.annotate("反馈优化", xy=(1.6,4.4), xytext=(1.6,3.0),
            fontsize=8, color="#B71C1C", ha="center",
            arrowprops=dict(arrowstyle="->", color="#B71C1C"))
ax.set_title("图 34  SAPC 物理-数据融合的数字孪生/RUL 架构(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig34_digital_twin.png")

# =============================================================================
# Fig 35: mission profiles (server / automotive / PV)
# =============================================================================
fig, axes = plt.subplots(3, 1, figsize=(9, 6.6), sharex=True)
t = np.linspace(0, 48, 600)
# server: steady ~ 55C with small load steps
srv = 55 + 5*np.sign(np.sin(2*np.pi*t/3)) + rng.normal(0,0.6,len(t))
axes[0].plot(t, srv, color="#4C78A8", lw=1.0); axes[0].set_ylim(20,130)
axes[0].set_ylabel("T (C)"); axes[0].set_title("服务器/VRM: 中温稳态 + 负载阶跃 (大纹波)", fontsize=10)
# automotive: cold start to hot, cycling
auto = 25 + 90*(1/(1+np.exp(-(t-6)/2))) + 18*np.sin(2*np.pi*t/8)
auto[t>30] = auto[t>30] - 40*(1/(1+np.exp(-(t[t>30]-36)/2)))
axes[1].plot(t, auto, color="#E69138", lw=1.2); axes[1].set_ylim(-50,140)
axes[1].set_ylabel("T (C)"); axes[1].set_title("汽车: 冷启动->高温, 温度循环 + 振动", fontsize=10)
# PV: diurnal
pv = 30 + 35*np.clip(np.sin(2*np.pi*(t-6)/24),0,None) - 5
axes[2].plot(t, pv, color="#6AA84F", lw=1.4); axes[2].set_ylim(0,90)
axes[2].set_ylabel("T (C)"); axes[2].set_xlabel("时间 (h)")
axes[2].set_title("光伏/储能: 昼夜温度循环 + 户外湿度 (长寿命)", fontsize=10)
for a in axes: a.grid(ls=":", alpha=0.4)
fig.suptitle("图 35  服务器/汽车/光伏三类典型应用任务剖面(自绘示意, 依据 [42][54][55])",
             fontsize=12, y=1.0)
fig.tight_layout(rect=[0,0,1,0.96])
save(fig, "fig35_mission_profiles.png")

# =============================================================================
# Fig 36: research timeline & institution landscape
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 5.2)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 5.5)
ax.annotate("", xy=(11.6, 1.2), xytext=(0.4, 1.2),
            arrowprops=dict(arrowstyle="->", lw=2, color="#333"))
phases = [
    (1.4, "2000-2010\n材料/电导率/\n基础特性", "#B4C7E7"),
    (5.0, "2010s\n失效机理/湿热/\n高温试验(CALCE,NEPP,KEMET)", "#F4B183"),
    (9.0, "2020s-\n叠层器件/多场耦合/\n监测RUL/航天替代钽", "#C5E0B4"),
]
for x, t, c in phases:
    rbox(ax, x-1.4, 2.4, 3.0, 1.4, t, c, tc="#111", fs=8.6)
    ax.plot([x, x], [1.2, 2.4], color="#333", lw=1.2)
    ax.plot(x, 1.2, "o", color="#333", ms=8)
for x, yr in [(1.4,"2000"),(5.0,"2015"),(9.0,"2024")]:
    ax.text(x, 0.7, yr, ha="center", fontsize=9)
ax.text(6.0, 4.6, "趋势: 由材料->器件级机理->多应力耦合与寿命预测->高可靠应用",
        ha="center", fontsize=9.5, color="#1F3A5F")
ax.set_title("图 36  SAPC 可靠性研究发展时间线与机构格局(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig36_research_timeline.png")

# =============================================================================
# Fig 37: research roadmap
# =============================================================================
fig, ax = plt.subplots(figsize=(11.5, 6)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 6.5)
rbox(ax, 4.5, 5.4, 3.0, 0.9, "机理-模型-试验-预测 一体化", "#2F4B7C", fs=10)
layers = [
    (0.5, "材料/界面机理\n去掺杂/热氧化/分层", "#8E7CC3"),
    (4.5, "器件级多物理场\n+ 寿命模型", "#6AA84F"),
    (8.5, "状态监测 + RUL\n+ 数字孪生", "#FFD966"),
]
for x, t, c in layers:
    tc = "#111" if c == "#FFD966" else "white"
    rbox(ax, x, 3.4, 3.0, 1.2, t, c, tc=tc, fs=9)
arrow(ax, 3.5, 4.0, 4.5, 4.0, lw=1.8); arrow(ax, 7.5, 4.0, 8.5, 4.0, lw=1.8)
rbox(ax, 2.5, 1.3, 3.0, 1.0, "多应力联合加速试验\n(数据标定)", "#F4B183", tc="#111", fs=8.6)
rbox(ax, 6.5, 1.3, 3.0, 1.0, "反哺设计/降额/选型", "#F9CB9C", tc="#111", fs=8.6)
arrow(ax, 4.0, 1.3, 6.0, 4.6, style="<-", color="#888", lw=1.2)
arrow(ax, 8.0, 1.3, 10.0, 3.4, style="<-", color="#888", lw=1.2)
ax.text(6.0, 0.5, "目标: 推动 SAPC 由 '能用' 走向 '可信赖'", ha="center",
        fontsize=10, color="#B71C1C", fontweight="bold")
ax.set_title("图 37  SAPC 可靠性研究路线图与未来方向(自绘示意图)", fontsize=12, pad=4)
save(fig, "fig37_roadmap.png")

print("\nAll SAPC figures (incl. fig17-37) generated to:", FIG)



# =============================================================================
# Fig 38: SAPC vs Hybrid polymer aluminum comparison (grouped bars)
# =============================================================================
fig, ax = plt.subplots(figsize=(9, 5))
metrics = ["ESR\n(越低越好)", "耐压", "耐湿", "高温能力", "纹波能力", "失效安全"]
sapc = [5.0, 2.5, 2.5, 3.5, 4.5, 4.5]
hyb  = [4.3, 3.5, 4.0, 4.5, 5.0, 4.0]
x = np.arange(len(metrics)); w = 0.38
ax.bar(x - w/2, sapc, w, label="固态 SAPC", color="#CC0000")
ax.bar(x + w/2, hyb,  w, label="混合聚合物铝", color="#4C78A8")
ax.set_xticks(x); ax.set_xticklabels(metrics, fontsize=9)
ax.set_ylabel("定性评分 (1-5)"); ax.set_ylim(0, 5.5)
ax.legend(fontsize=9); ax.grid(axis="y", ls=":", alpha=0.5)
ax.set_title("图 38  固态 SAPC 与混合聚合物铝电容特性对比(自绘示意, 依据 [54][55][57])",
             fontsize=11)
save(fig, "fig38_sapc_vs_hybrid.png")

# =============================================================================
# Fig 39: mechanism vs observable association matrix (heatmap)
# =============================================================================
mechs = ["热氧化", "去掺杂/溶胀", "界面分层", "氧化膜退化", "自愈消耗", "连接疲劳"]
obs = ["ESR↑", "LC↑", "C↓", "开路"]
M = np.array([
    [3, 0, 1, 1],   # 热氧化
    [3, 2, 1, 1],   # 去掺杂
    [3, 1, 1, 2],   # 分层
    [0, 3, 0, 1],   # 氧化膜退化
    [1, 0, 2, 1],   # 自愈
    [3, 0, 0, 3],   # 连接疲劳
])
fig, ax = plt.subplots(figsize=(7.6, 5.2))
im = ax.imshow(M, cmap="OrRd", aspect="auto", vmin=0, vmax=3)
ax.set_xticks(range(len(obs))); ax.set_xticklabels(obs, fontsize=10)
ax.set_yticks(range(len(mechs))); ax.set_yticklabels(mechs, fontsize=10)
for i in range(len(mechs)):
    for j in range(len(obs)):
        ax.text(j, i, ["—","弱","中","强"][M[i, j]], ha="center", va="center",
                fontsize=9, color="#222")
cbar = fig.colorbar(im, ax=ax, ticks=[0,1,2,3])
cbar.ax.set_yticklabels(["无","弱","中","强"], fontsize=8)
ax.set_xlabel("可观测参数"); ax.set_ylabel("失效机理")
ax.set_title("图 39  SAPC 失效机理-可观测参数关联矩阵(自绘示意, 依据 [2][6][13])",
             fontsize=11)
fig.tight_layout()
save(fig, "fig39_mechanism_matrix.png")

# =============================================================================
# Fig 40: RUL prediction uncertainty funnel (narrowing with more data)
# =============================================================================
fig, ax = plt.subplots(figsize=(9, 5))
t = np.linspace(0, 100, 400)
true = 1 + 0.00009*t**2
ax.plot(t, true, color="#1F3A5F", lw=2.2, label="真实退化(ESR/ESR0)")
ax.axhline(2.0, color="r", ls="--", lw=1.4); ax.text(2, 2.04, "失效阈 (2x)", color="r", fontsize=8.5)
# observation up to t_now
t_now = 60
ax.plot(t[t<=t_now], true[t<=t_now] + rng.normal(0,0.02,np.sum(t<=t_now)),
        ".", color="#333", ms=3, label="监测数据(至当前)")
ax.axvline(t_now, color="#888", ls=":", lw=1.2); ax.text(t_now+1, 1.05, "当前时刻", fontsize=8.5)
# prediction funnel
tf = t[t>=t_now]
center = 1 + 0.00009*tf**2
spread = 0.002*(tf - t_now)
ax.fill_between(tf, center-spread, center+spread, color="#C5E0B4", alpha=0.5,
                label="预测不确定带")
ax.plot(tf, center, color="#2E7D32", lw=1.6)
ax.set_xlabel("时间 (a.u.)"); ax.set_ylabel("健康指标 ESR/ESR0")
ax.set_ylim(0.9, 2.3); ax.legend(fontsize=8.5, loc="upper left")
ax.set_title("图 40  RUL 预测的不确定性带及其随数据增加而收窄(自绘示意, 依据 [43][44])",
             fontsize=11)
save(fig, "fig40_rul_uncertainty.png")

print("\nAll SAPC figures (incl. fig38-40) generated to:", FIG)
