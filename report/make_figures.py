"""
Generate figures for the capacitor reliability report.
All figures saved to /projects/sandbox/gpt/report/figures/
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import matplotlib.patches as mpatches

# Chinese font setup
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Noto Sans CJK TC", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 11

FIG_DIR = "/projects/sandbox/gpt/report/figures"
os.makedirs(FIG_DIR, exist_ok=True)

def save(fig, name):
    path = os.path.join(FIG_DIR, name)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("saved:", path)

# ---------------------------------------------------------------------------
# Fig 1: Capacitor classification tree
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 6))
ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 6)

def box(x, y, w, h, text, color="#4C78A8"):
    r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                       facecolor=color, edgecolor="#1F3A5F", linewidth=1.2)
    ax.add_patch(r)
    ax.text(x+w/2, y+h/2, text, ha="center", va="center",
            color="white", fontsize=10, fontweight="bold")

def line(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color="#333333", linewidth=1.0)

box(4, 5.1, 2, 0.7, "电容器", "#2F4B7C")
# Level 2
level2 = [("静电式\n(Electrostatic)", "#4C78A8", 0.3),
          ("电解式\n(Electrolytic)", "#4C78A8", 3.5),
          ("电化学式\n(EC/超级)", "#4C78A8", 6.7)]
for t, c, x in level2:
    box(x, 3.7, 2.5, 0.8, t, c)
    line(5, 5.1, x+1.25, 4.5)

# Level 3
leaf_spec = [
    (0.0, 2.2, "陶瓷\nMLCC", "#6FA8DC"),
    (1.4, 2.2, "薄膜\nPP/PET/PI", "#6FA8DC"),
    (2.8, 2.2, "云母/玻璃", "#6FA8DC"),
    (4.1, 2.2, "铝电解\nAl-EC", "#F6B26B"),
    (5.4, 2.2, "钽电解\nTa-MnO2", "#F6B26B"),
    (6.7, 2.2, "钽聚合物\nTa-Polymer", "#F6B26B"),
    (8.1, 2.2, "EDLC / 赝\n/ 混合式", "#93C47D"),
]
for x, y, t, c in leaf_spec:
    box(x, y, 1.3, 0.9, t, c)

# Connect level2 -> leaves
for lx_parent, _, _ in [(0.3, 0, 0)]:
    pass

# Static-> ceramic/film/mica
for i, x in enumerate([0.65, 2.05, 3.45]):
    line(1.55, 3.7, x, 3.1)
# Electro-> Al/Ta/TaPoly
for x in [4.75, 6.05, 7.35]:
    line(4.75, 3.7, x, 3.1)
# EC-> EDLC
line(7.95, 3.7, 8.75, 3.1)

ax.set_title("图1-1  电容器按电荷储存机理与介质材料的分类", fontsize=13, pad=8)
save(fig, "fig01_classification.png")

# ---------------------------------------------------------------------------
# Fig 2: Ragone plot
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.5, 6))
# Approximate envelopes (log-log)
def patch(x0, y0, w, h, c, lbl):
    r = Rectangle((x0, y0), w, h, facecolor=c, edgecolor="k", alpha=0.45)
    ax.add_patch(r)
    ax.text(x0+w/2, y0+h/2, lbl, ha="center", va="center", fontsize=10, fontweight="bold")

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(1e-3, 1e3); ax.set_ylim(1e0, 1e5)
# static cap: W/kg very high, Wh/kg very low
patch(1e-3, 5e3, 5e1, 5e4-5e3, "#A6CEE3", "静电电容器\n(陶瓷/薄膜)")
# EC: 1-10 Wh/kg, 1k-10k W/kg
patch(1, 1e3, 30, 1e4-1e3, "#B2DF8A", "超级电容器\n(EDLC/赝容)")
# Batteries: 10-300 Wh/kg, 10-1000 W/kg
patch(10, 10, 290, 990, "#FB9A99", "锂离子电池")
# Fuel cell
patch(100, 5, 900, 95, "#FDBF6F", "燃料电池")
ax.set_xlabel("比能量 Specific Energy  (Wh/kg)")
ax.set_ylabel("比功率 Specific Power  (W/kg)")
ax.set_title("图1-2  不同储能器件的 Ragone 图（定性范围）", fontsize=12)
ax.grid(True, which="both", ls=":", alpha=0.5)
save(fig, "fig02_ragone.png")

# ---------------------------------------------------------------------------
# Fig 3: Bathtub curve
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.5))
t = np.linspace(0.01, 10, 500)
h_infant = 1.2 * np.exp(-3*t)
h_const  = np.full_like(t, 0.08)
h_wear   = 0.002 * np.power(np.maximum(t-5, 0), 3)
h = h_infant + h_const + h_wear
ax.plot(t, h, color="#1F3A5F", linewidth=2.2)
ax.fill_between(t, h, 0, where=(t<1.5), color="#F4B183", alpha=0.5, label="早期失效期")
ax.fill_between(t, h, 0, where=((t>=1.5)&(t<6.5)), color="#9DC3E6", alpha=0.5, label="偶然失效期")
ax.fill_between(t, h, 0, where=(t>=6.5), color="#A9D18E", alpha=0.5, label="耗损失效期")
ax.set_xlabel("运行时间 t")
ax.set_ylabel("失效率 λ(t)")
ax.set_title("图2-1  电容器寿命周期的浴盆曲线（Bathtub Curve）")
ax.set_xticks([]); ax.set_yticks([])
ax.legend(loc="upper center")
ax.set_ylim(0, 1.3)
save(fig, "fig03_bathtub.png")

# ---------------------------------------------------------------------------
# Fig 4: Aluminum electrolytic capacitor structure (schematic)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.set_xlim(0, 10); ax.set_ylim(0, 6)
ax.axis("off")

# outer can
ax.add_patch(Rectangle((0.5, 0.5), 5.5, 5.0, facecolor="#DDDDDD",
                       edgecolor="#333", linewidth=1.5))
ax.text(3.25, 5.7, "铝壳 (Aluminum can)", ha="center", fontsize=10)

# winding indication
for i, col in enumerate(["#A6CEE3", "#F4B183", "#A6CEE3", "#F4B183",
                         "#A6CEE3", "#F4B183"]):
    ax.add_patch(Rectangle((0.8, 0.8+i*0.75), 4.9, 0.6, facecolor=col,
                           edgecolor="#555"))
ax.text(3.25, 3.25, "阳极箔 / 阴极箔 / 电解纸（卷绕）", ha="center",
        fontsize=10, color="#222")

# leads
ax.plot([2.2, 2.2], [5.5, 5.95], "k", linewidth=2)
ax.plot([4.3, 4.3], [5.5, 5.95], "k", linewidth=2)
ax.text(2.2, 6.0, "(+)", ha="center")
ax.text(4.3, 6.0, "(−)", ha="center")

# enlarged anode foil cross-section
ax.annotate("", xy=(6.5, 3), xytext=(5.95, 3),
            arrowprops=dict(arrowstyle="->", lw=1.5))
ax.add_patch(Rectangle((6.8, 1.8), 2.8, 2.4, facecolor="#EEF6FB",
                       edgecolor="#333"))
ax.text(8.2, 4.35, "阳极箔微观结构", ha="center", fontsize=10)
ax.add_patch(Rectangle((6.8, 1.8), 2.8, 0.5, facecolor="#C8C8C8"))
ax.text(8.2, 2.05, "铝箔本体 (Al)", ha="center", fontsize=9)
ax.add_patch(Rectangle((6.8, 2.3), 2.8, 0.25, facecolor="#FFE0B2"))
ax.text(8.2, 2.42, "Al₂O₃ 介质层 (< 1 μm)", ha="center", fontsize=9)
# electrolyte
ax.add_patch(Rectangle((6.8, 2.55), 2.8, 1.65, facecolor="#C8E6C9"))
ax.text(8.2, 3.4, "液态电解质\n(乙二醇/GBL/...)", ha="center", fontsize=9)

ax.set_title("图3-1  铝电解电容器典型结构示意图（卷绕式）", pad=8, fontsize=12)
save(fig, "fig04_alec_structure.png")

# ---------------------------------------------------------------------------
# Fig 5: AEC equivalent circuit and ESR vs frequency
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
# Left: equivalent circuit
ax = axes[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
# draw simple symbols
ax.plot([0.5, 2], [2.5, 2.5], "k", lw=2)  # wire
# ESR resistor
for i in range(6):
    ax.plot([2 + i*0.15, 2.075 + i*0.15],
            [2.5 + (0.15 if i%2==0 else -0.15)]*2, "k", lw=2)
ax.plot([2, 2+6*0.15], [2.5, 2.5], "k", lw=0)
ax.plot([2+6*0.15, 3.4], [2.5, 2.5], "k", lw=2)
ax.text(2.5, 3.1, "ESR", ha="center", fontweight="bold")
# ESL inductor
ax.text(4, 3.1, "ESL", ha="center", fontweight="bold")
ax.plot([3.4, 3.4+0.15], [2.5, 2.5], "k", lw=2)
for i in range(4):
    circle = plt.Circle((3.7+i*0.3, 2.6), 0.12, fill=False, lw=2)
    ax.add_patch(circle)
ax.plot([3.7+3*0.3+0.12, 5], [2.5, 2.5], "k", lw=2)
# capacitance C
ax.plot([5, 5], [2.8, 2.2], "k", lw=3)
ax.plot([5.2, 5.2], [2.9, 2.1], "k", lw=3)
ax.text(5.1, 3.2, "C", ha="center", fontweight="bold")
# leakage R_leak parallel
ax.plot([5, 5], [2.8, 4], "k", lw=2)
ax.plot([5.2, 5.2], [2.1, 0.7], "k", lw=2)
ax.plot([5, 7.5], [4, 4], "k", lw=2)
ax.plot([5.2, 7.5], [0.7, 0.7], "k", lw=2)
ax.plot([7.5, 7.5], [4, 0.7], "k", lw=2)
# Rleak
for i in range(6):
    ax.plot([7.5 + (0.15 if i%2==0 else -0.15), 7.5]*1,
            [2.7 - i*0.12, 2.7 - i*0.12 - 0.06], "k", lw=2)
ax.text(8.1, 2.5, "R_leak", fontweight="bold")
# terminals
ax.plot([0.2, 0.5], [2.5, 2.5], "k", lw=2); ax.text(0.05, 2.5, "+", fontsize=14)
ax.plot([5.1, 5.1], [2.8, 2.2], "", lw=0)
ax.plot([9.5, 9.8], [2.5, 2.5], "k", lw=2); ax.text(9.85, 2.5, "−", fontsize=14)
ax.plot([7.5, 9.5], [2.5, 2.5], "k", lw=2)
ax.set_title("(a) 铝电解电容器等效电路模型", fontsize=12)

# Right: |Z| vs f
ax = axes[1]
f = np.logspace(0, 8, 500)
C = 470e-6; ESR = 0.05; ESL = 20e-9
w = 2*np.pi*f
Zc = 1/(w*C); Zl = w*ESL
Zmag = np.sqrt(ESR**2 + (Zc - Zl)**2)
ax.loglog(f, Zmag, "b-", lw=2, label="|Z| (总阻抗)")
ax.loglog(f, Zc, "g--", lw=1.2, label="1/(ωC)")
ax.loglog(f, Zl, "r--", lw=1.2, label="ωL")
ax.axhline(ESR, color="purple", ls=":", lw=1.2, label="ESR")
ax.set_xlabel("频率 f (Hz)")
ax.set_ylabel("|Z| (Ω)")
ax.legend(loc="upper right", fontsize=9)
ax.grid(True, which="both", ls=":", alpha=0.5)
ax.set_title("(b) 阻抗-频率特性 (C=470 μF, ESR=50 mΩ, ESL=20 nH)", fontsize=11)
fig.suptitle("图3-2  铝电解电容器等效电路与阻抗-频率关系", fontsize=13, y=1.02)
save(fig, "fig05_aec_equivalent.png")

# ---------------------------------------------------------------------------
# Fig 6: Arrhenius lifetime model (L vs T)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))
T = np.arange(20, 115, 1)
T0 = 105; L0 = 2000
L = L0 * 2 ** ((T0 - T) / 10)
ax.semilogy(T, L, "b-", lw=2)
ax.axvline(T0, color="gray", ls=":"); ax.axhline(L0, color="gray", ls=":")
ax.scatter([T0], [L0], color="red", zorder=5)
ax.annotate(f"额定温度 {T0}°C, {L0} h", xy=(T0, L0),
            xytext=(70, 20000),
            arrowprops=dict(arrowstyle="->"))
# mark 10°C rule samples
for dT in [10, 20, 30]:
    Tp = T0 - dT
    Lp = L0 * 2 ** (dT/10)
    ax.scatter([Tp], [Lp], color="orange", zorder=5)
    ax.text(Tp-1, Lp*1.3, f"↓{dT}°C: ×{2**(dT/10):.0f}", ha="right", fontsize=9)
ax.set_xlabel("核心温度 T_c (°C)")
ax.set_ylabel("预期寿命 L (h)   [对数坐标]")
ax.set_title("图4-1  铝电解电容器寿命-温度关系（10°C 规则, 2×加速）")
ax.grid(True, which="both", ls=":", alpha=0.5)
save(fig, "fig06_arrhenius.png")

# ---------------------------------------------------------------------------
# Fig 7: Weibull plots for 3 shape parameters
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
t = np.linspace(0.01, 3, 400)
ax = axes[0]
for beta in [0.5, 1.0, 2.0, 3.5]:
    eta = 1.0
    f = (beta/eta)*(t/eta)**(beta-1)*np.exp(-(t/eta)**beta)
    ax.plot(t, f, lw=2, label=f"β = {beta}")
ax.set_xlabel("t / η"); ax.set_ylabel("f(t)")
ax.set_title("(a) 威布尔概率密度函数 f(t)")
ax.legend(); ax.grid(ls=":", alpha=0.5)

ax = axes[1]
for beta in [0.5, 1.0, 2.0, 3.5]:
    eta = 1.0
    h = (beta/eta)*(t/eta)**(beta-1)
    ax.plot(t, h, lw=2, label=f"β = {beta}")
ax.set_xlabel("t / η"); ax.set_ylabel("λ(t)")
ax.set_title("(b) 威布尔失效率函数 λ(t)")
ax.legend(); ax.grid(ls=":", alpha=0.5)
ax.set_ylim(0, 5)
fig.suptitle("图4-2  不同形状参数 β 下的威布尔分布特性", fontsize=13, y=1.02)
save(fig, "fig07_weibull.png")

# ---------------------------------------------------------------------------
# Fig 8: ESR and C degradation with aging
# ---------------------------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(8.5, 4.8))
t = np.linspace(0, 10000, 400)
ESR_ratio = 1 + 0.00015 * t + 0.000000008 * t**2
C_ratio   = 1 - 0.000015 * t - 0.0000000013 * t**2
l1, = ax1.plot(t, ESR_ratio, "r-", lw=2, label="ESR / ESR₀")
ax1.set_xlabel("老化时间 (h)")
ax1.set_ylabel("ESR 归一化值", color="r")
ax1.tick_params(axis="y", labelcolor="r")
ax1.axhline(2.0, color="r", ls=":", lw=1)
ax1.text(200, 2.05, "ESR 失效阈值 (2×初值)", color="r", fontsize=9)

ax2 = ax1.twinx()
l2, = ax2.plot(t, C_ratio, "b-", lw=2, label="C / C₀")
ax2.set_ylabel("电容量归一化值", color="b")
ax2.tick_params(axis="y", labelcolor="b")
ax2.axhline(0.8, color="b", ls=":", lw=1)
ax2.text(200, 0.81, "电容失效阈值 (80% 初值)", color="b", fontsize=9)

ax1.set_title("图4-3  铝电解电容器 ESR 与 C 随时间的退化轨迹（示意）")
fig.legend(handles=[l1, l2], loc="center", bbox_to_anchor=(0.5, 0.02), ncol=2)
save(fig, "fig08_esr_c_degradation.png")

# ---------------------------------------------------------------------------
# Fig 9: MLCC cross-section schematic
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5))
ax.set_xlim(0, 10); ax.set_ylim(0, 5)
ax.axis("off")

# body
ax.add_patch(Rectangle((1.5, 1.0), 7, 3, facecolor="#F2EDD7", edgecolor="#555",
                       linewidth=1.5))
# terminals
ax.add_patch(Rectangle((1.0, 0.9), 0.5, 3.2, facecolor="#B0B0B0",
                       edgecolor="#333"))
ax.add_patch(Rectangle((8.5, 0.9), 0.5, 3.2, facecolor="#B0B0B0",
                       edgecolor="#333"))
ax.text(1.25, 4.4, "端电极", ha="center", fontsize=9)
ax.text(8.75, 4.4, "端电极", ha="center", fontsize=9)

# internal electrodes alternating
n_layers = 10
y0, dy = 1.1, (4-1.1)/(n_layers)
for i in range(n_layers):
    yy = y0 + i*dy
    if i % 2 == 0:
        ax.add_patch(Rectangle((1.5, yy), 6.5, dy*0.35, facecolor="#4472C4",
                               edgecolor="none"))
    else:
        ax.add_patch(Rectangle((2.0, yy), 6.5, dy*0.35, facecolor="#ED7D31",
                               edgecolor="none"))

# labels
ax.text(5, 4.55, "陶瓷介质层 (BaTiO₃ 基)", ha="center", fontsize=10)
ax.annotate("内电极 (Ni / Ag–Pd)",
            xy=(5, 2.3), xytext=(5, 0.3),
            arrowprops=dict(arrowstyle="->"), ha="center", fontsize=10)
ax.set_title("图5-1  多层陶瓷电容器 (MLCC) 截面结构示意", fontsize=12)
save(fig, "fig09_mlcc_structure.png")

# ---------------------------------------------------------------------------
# Fig 10: MLCC failure modes illustration
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
for ax, title in zip(axes, [
    "(a) 弯曲裂纹 (Flex Crack)",
    "(b) 热冲击裂纹 (Thermal Crack)",
    "(c) 电极绝缘退化 (IR Drop)"]):
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.add_patch(Rectangle((1.5, 1.0), 7, 3, facecolor="#F2EDD7",
                           edgecolor="#555", linewidth=1.5))
    ax.add_patch(Rectangle((1.0, 0.9), 0.5, 3.2, facecolor="#B0B0B0"))
    ax.add_patch(Rectangle((8.5, 0.9), 0.5, 3.2, facecolor="#B0B0B0"))
    for i in range(10):
        yy = 1.1 + i*0.29
        if i % 2 == 0:
            ax.add_patch(Rectangle((1.5, yy), 6.5, 0.1, facecolor="#4472C4"))
        else:
            ax.add_patch(Rectangle((2.0, yy), 6.5, 0.1, facecolor="#ED7D31"))
    ax.set_title(title, fontsize=11)

# (a) crack from solder pad
axes[0].plot([1.7, 5.5, 7.9], [1.1, 2.2, 3.8], "k-", lw=2)
axes[0].annotate("", xy=(5.5, 2.2), xytext=(6.5, 0.4),
                 arrowprops=dict(arrowstyle="->", color="red"))
axes[0].text(6.6, 0.3, "PCB 弯曲应力方向", fontsize=9, color="red")

# (b) thermal cracks vertical
axes[1].plot([4, 4], [1.1, 3.9], "k-", lw=2)
axes[1].plot([6, 6], [1.1, 3.9], "k-", lw=2)
axes[1].text(5, 0.5, "快速温变 ΔT", fontsize=9, color="red")

# (c) leakage path (dashed)
axes[2].plot([3.2, 7.5], [2.4, 2.8], "r--", lw=2)
axes[2].text(5, 0.5, "内部漏电通道", fontsize=9, color="red")
fig.suptitle("图5-2  MLCC 典型失效模式示意", fontsize=13)
save(fig, "fig10_mlcc_failures.png")

# ---------------------------------------------------------------------------
# Fig 11: Film capacitor self-healing schematic
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for ax in axes:
    ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")

# common layers
def draw_film_layer(ax, highlight=None):
    # PP film
    ax.add_patch(Rectangle((0.5, 1.4), 9, 1.2, facecolor="#FFF2CC",
                           edgecolor="#555"))
    # metallization
    ax.add_patch(Rectangle((0.5, 2.5), 9, 0.1, facecolor="#C0C0C0"))
    ax.add_patch(Rectangle((0.5, 1.35), 9, 0.1, facecolor="#C0C0C0"))
    ax.text(5, 3.0, "金属化电极（铝/锌，约 20 nm）", ha="center", fontsize=9)
    ax.text(5, 1.1, "聚丙烯 (PP) 介质膜 (~ 3 μm)", ha="center", fontsize=9)

draw_film_layer(axes[0])
axes[0].set_title("(a) 正常工作")

draw_film_layer(axes[1])
# weak point arc
axes[1].plot([5, 5], [2.5, 1.35], color="red", lw=3)
axes[1].text(5.2, 2.0, "弱点击穿", color="red", fontsize=10)
axes[1].set_title("(b) 介质击穿")

draw_film_layer(axes[2])
# vaporized area
axes[2].add_patch(plt.Circle((5, 2.55), 0.6, facecolor="white",
                             edgecolor="red", lw=1.5))
axes[2].add_patch(plt.Circle((5, 1.35), 0.6, facecolor="white",
                             edgecolor="red", lw=1.5))
axes[2].text(5, 3.4, "金属蒸发区 (“自愈斑”)", ha="center",
             color="red", fontsize=9)
axes[2].set_title("(c) 自愈完成")
fig.suptitle("图6-1  金属化薄膜电容器自愈过程示意", fontsize=13)
save(fig, "fig11_film_selfhealing.png")

# ---------------------------------------------------------------------------
# Fig 12: Tantalum capacitor structure & field crystallisation
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
ax = axes[0]
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
ax.add_patch(Rectangle((1, 1), 8, 3, facecolor="#E1E1E1", edgecolor="#333"))
# Ta porous anode
ax.add_patch(Rectangle((1.3, 1.2), 3.5, 2.6, facecolor="#B4A7D6"))
ax.text(3.05, 4.1, "Ta 多孔阳极", ha="center", fontsize=10)
# Ta2O5
ax.add_patch(Rectangle((4.8, 1.2), 0.3, 2.6, facecolor="#FFD966"))
ax.text(4.95, 4.1, "Ta₂O₅", ha="center", fontsize=9)
# MnO2 / polymer
ax.add_patch(Rectangle((5.1, 1.2), 3.5, 2.6, facecolor="#A4C2F4"))
ax.text(6.85, 4.1, "MnO₂ / 导电聚合物", ha="center", fontsize=10)
# cathode
ax.add_patch(Rectangle((8.6, 1.2), 0.3, 2.6, facecolor="#666"))
ax.text(8.75, 4.1, "Ag/Pd", ha="center", fontsize=8)
ax.set_title("(a) 固体钽电容器结构", fontsize=11)

# right: field crystallisation
ax = axes[1]
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
ax.add_patch(Rectangle((1, 1.5), 8, 2, facecolor="#FFF2CC",
                       edgecolor="#555"))
ax.text(5, 3.7, "原始非晶态 Ta₂O₅ 介质层", ha="center", fontsize=10)
# crystallites growing
for x, r in [(3.0, 0.3), (5.0, 0.45), (6.5, 0.25), (7.5, 0.35)]:
    ax.add_patch(plt.Circle((x, 2.5), r, facecolor="#C9211E", alpha=0.7))
ax.text(5, 0.7, "随电场/温度/时间作用，结晶颗粒 (Ta 或 TaO 相) 形核长大 → 漏电激增",
        ha="center", fontsize=10, color="#7a1515")
ax.set_title("(b) 场致结晶 (Field Crystallization) 失效机理", fontsize=11)
fig.suptitle("图7-1  钽电容器结构与场致结晶失效机理", fontsize=13, y=1.02)
save(fig, "fig12_tantalum.png")

# ---------------------------------------------------------------------------
# Fig 13: Supercapacitor EDLC schematic
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5))
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
# current collectors
ax.add_patch(Rectangle((0.5, 1), 0.5, 3, facecolor="#555"))
ax.add_patch(Rectangle((9, 1), 0.5, 3, facecolor="#555"))
ax.text(0.75, 4.2, "集流体(+)", ha="center")
ax.text(9.25, 4.2, "集流体(−)", ha="center")

# electrodes (activated carbon)
for x0 in [1.0, 8.0]:
    for _ in range(30):
        rx, ry = np.random.uniform(x0+0.05, x0+1.2), np.random.uniform(1.1, 3.9)
        ax.add_patch(plt.Circle((rx, ry), 0.08, facecolor="#333",
                                edgecolor="none"))
ax.text(1.6, 0.6, "多孔碳电极", ha="center")
ax.text(8.6, 0.6, "多孔碳电极", ha="center")

# separator
ax.add_patch(Rectangle((4.9, 1), 0.2, 3, facecolor="#C0C0C0"))
ax.text(5.0, 4.2, "隔膜", ha="center", fontsize=9)

# ions
for x, sign in [(3.2, "+"), (3.6, "+"), (3.8, "+"), (2.8, "+")]:
    ax.text(x, 2.5, sign, color="red", fontsize=14, ha="center")
for x, sign in [(6.2, "−"), (6.6, "−"), (6.8, "−"), (7.0, "−")]:
    ax.text(x, 2.5, sign, color="blue", fontsize=14, ha="center")
ax.text(3.2, 0.5, "阳离子", color="red")
ax.text(6.6, 0.5, "阴离子", color="blue")

ax.set_title("图8-1  双电层超级电容器 (EDLC) 工作原理", fontsize=12)
save(fig, "fig13_edlc.png")

# ---------------------------------------------------------------------------
# Fig 14: Supercapacitor cycle life degradation
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.5, 4.8))
cycles = np.linspace(0, 1.0e6, 400)
# Capacitance loss 20% at 1e6 cycles typical
Cret = 100 - 20 * (cycles/1e6) - 3*np.log1p(cycles/1e5)
ax.plot(cycles/1e4, Cret, "b-", lw=2, label="电容保持率")

ax2 = ax.twinx()
ESR = 1 + 0.8 * (cycles/1e6) + 0.1*np.log1p(cycles/1e5)
ax2.plot(cycles/1e4, ESR, "r-", lw=2, label="ESR / ESR₀")

ax.set_xlabel("循环次数 (×10⁴)")
ax.set_ylabel("电容保持率 (%)", color="b"); ax.tick_params(axis="y", labelcolor="b")
ax2.set_ylabel("ESR 归一化", color="r"); ax2.tick_params(axis="y", labelcolor="r")
ax.axhline(80, color="b", ls=":", lw=1); ax.text(1, 81, "80% 电容截止线", fontsize=9, color="b")
ax2.axhline(2.0, color="r", ls=":", lw=1); ax2.text(70, 2.02, "2× ESR 截止线", fontsize=9, color="r")
ax.set_title("图8-2  EDLC 循环老化过程中 C 与 ESR 的典型演化趋势")
save(fig, "fig14_edlc_aging.png")

# ---------------------------------------------------------------------------
# Fig 15: Physics-of-failure flow
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 5))
ax.set_xlim(0, 11); ax.set_ylim(0, 5); ax.axis("off")
def pbox(x, y, w, h, t, c):
    r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                       facecolor=c, edgecolor="#222", linewidth=1.2)
    ax.add_patch(r)
    ax.text(x+w/2, y+h/2, t, ha="center", va="center", fontsize=10, fontweight="bold")
steps = [
    (0.1, "使用工况\n(V, I, T_amb, 振动...)", "#B4C7E7"),
    (2.4, "应力分析\n(电/热/机械/化学)", "#B4C7E7"),
    (4.7, "失效机理识别\n(电化学/TDDB/裂纹/晶化)", "#F4B183"),
    (7.0, "寿命模型\n(Arrhenius/Eyring/IPL)", "#C5E0B4"),
    (9.3, "可靠度评估\n(Weibull, FIT, MTTF)", "#FFD966"),
]
for x, t, c in steps:
    pbox(x, 2.0, 1.9, 1.1, t, c)
# arrows
for i in range(4):
    ax.annotate("", xy=(steps[i+1][0], 2.55), xytext=(steps[i][0]+1.9, 2.55),
                arrowprops=dict(arrowstyle="->", lw=1.6))
ax.set_title("图9-1  基于失效物理 (PoF) 的电容器可靠性分析流程", fontsize=12)
save(fig, "fig15_pof_flow.png")

# ---------------------------------------------------------------------------
# Fig 16: Weibull plot simulated data
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5.5))
rng = np.random.default_rng(0)
for beta, eta, label, color in [(3.5, 3000, "105°C / V_R",   "tab:blue"),
                                (3.2, 1400, "115°C / V_R",   "tab:orange"),
                                (3.0, 650,  "125°C / V_R",   "tab:red")]:
    u = rng.uniform(0.01, 0.99, 20)
    t = eta * (-np.log(1-u))**(1/beta)
    t.sort()
    n = len(t)
    F = (np.arange(1, n+1) - 0.3)/(n+0.4)      # median rank
    yy = np.log(np.log(1/(1-F)))
    xx = np.log(t)
    ax.plot(xx, yy, "o-", color=color, markersize=5, label=label)
ax.set_xlabel("ln(t)")
ax.set_ylabel("ln(ln(1/(1-F)))")
ax.set_title("图9-2  不同温度下电解电容器寿命数据的威布尔概率图 (模拟)")
ax.grid(ls=":", alpha=0.5); ax.legend()
save(fig, "fig16_weibull_plot.png")

# ---------------------------------------------------------------------------
# Fig 17: Condition monitoring architecture
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 5))
ax.set_xlim(0, 11); ax.set_ylim(0, 5); ax.axis("off")
pbox(0.2, 3.5, 2.2, 1.0, "在线测量\n(V, I, T)", "#B4C7E7")
pbox(2.8, 3.5, 2.2, 1.0, "信号处理\nFFT/小波", "#B4C7E7")
pbox(5.4, 3.5, 2.2, 1.0, "参数辨识\nC, ESR, R_leak", "#F4B183")
pbox(8.0, 3.5, 2.7, 1.0, "健康指标计算\n(HI, SOH)", "#C5E0B4")

pbox(2.8, 1.0, 2.2, 1.0, "失效模型\n(物理+数据)", "#F9CB9C")
pbox(5.4, 1.0, 2.2, 1.0, "卡尔曼/粒子滤波\n状态估计", "#F9CB9C")
pbox(8.0, 1.0, 2.7, 1.0, "剩余寿命 RUL 预测\n维修决策", "#FFD966")

for (x1,y1,x2,y2) in [(2.4,4.0,2.8,4.0),(5.0,4.0,5.4,4.0),(7.6,4.0,8.0,4.0),
                      (9.35,3.5,9.35,2.0),
                      (5.0,1.5,5.4,1.5),(7.6,1.5,8.0,1.5),
                      (4.0,3.5,4.0,2.0)]:
    ax.annotate("", xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle="->", lw=1.5))
ax.set_title("图10-1  电容器状态监测与剩余寿命预测的典型架构", fontsize=12)
save(fig, "fig17_cm_architecture.png")

print("All figures generated.")
