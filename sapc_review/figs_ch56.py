# -*- coding: utf-8 -*-
"""第5、6章图件：国内外对比总览、研究空白—学位论文映射。"""
from fig_common import *

# ============ 图5-1 国内外进展雷达对比（三模块四维度） ============
def fig_5_1():
    cats = ["起步时间(越早越高)", "研究深度", "原创程度", "工程落地/量产", "原位表征能力", "标准/可靠性数据"]
    N = len(cats)
    abroad = [5, 5, 5, 4, 5, 4]   # 外文文献（示意）
    domestic = [3, 4, 3, 4, 3, 3] # 中文文献（示意）
    ang = np.linspace(0, 2*np.pi, N, endpoint=False).tolist(); ang += ang[:1]
    fig = plt.figure(figsize=(8.0, 7.0))
    ax = plt.subplot(111, polar=True)
    ax.set_theta_offset(np.pi/2); ax.set_theta_direction(-1)
    ax.set_xticks(ang[:-1]); ax.set_xticklabels(cats, fontsize=9)
    ax.set_yticks([1,2,3,4,5]); ax.set_ylim(0,5)
    for v, c, lbl in [(abroad, C["cathode"], "外文文献(国外)"),
                      (domestic, C["anode"], "中文文献(国内)")]:
        vv = v + v[:1]
        ax.plot(ang, vv, color=c, lw=2.2, label=lbl)
        ax.fill(ang, vv, color=c, alpha=0.12)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.10), fontsize=9.5)
    ax.set_title("图5-1  SAPC 可靠性研究国内外进展对比雷达图（定性示意评分）",
                 fontsize=11.2, weight="bold", pad=24)
    save(fig, "fig5_1_domestic_radar.png", note="作者自绘（定性示意评分）")

# ============ 图5-2 文献年代-语言分组对比柱状 ============
def fig_5_2():
    fig, ax = newfig(9.0, 5.0)
    periods = ["≤2000", "2001-2010", "2011-2015", "2016-2020", "2021-2025"]
    foreign = [30, 55, 70, 95, 120]
    chinese = [4, 12, 26, 48, 78]
    x = np.arange(len(periods)); w = 0.38
    ax.bar(x - w/2, foreign, w, color=C["cathode"], label="外文文献(示意)")
    ax.bar(x + w/2, chinese, w, color=C["anode"], label="中文文献(示意)")
    for i,(f,c) in enumerate(zip(foreign, chinese)):
        ax.text(i-w/2, f+1.5, str(f), ha="center", fontsize=8)
        ax.text(i+w/2, c+1.5, str(c), ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels(periods)
    ax.set_ylabel("相对文献数量（示意）", fontsize=10.5)
    ax.legend(fontsize=9.5); ax.grid(True, axis="y", ls=":", color=C["grid"])
    ax.set_title("图5-2  导电聚合物电容失效研究文献的年代—语言分布（示意趋势）",
                 fontsize=10.8, weight="bold")
    save(fig, "fig5_2_lit_bar.png", note="作者自绘（示意趋势，非文献计量实测）")

# ============ 图5-3 五类器件可靠性综合对比热图 ============
def fig_5_3():
    fig, ax = newfig(10.0, 5.0)
    metrics = ["体积比容","低ESR","耐压裕度","高温寿命","耐湿能力","抗机械应力","失效安全性","成本"]
    types = ["液态铝电解","SAPC","MLCC","薄膜","固体钽"]
    M = np.array([
        [5,2,4,2,3,4,3,5],
        [4,5,3,4,3,4,4,3],
        [2,5,3,5,4,2,3,4],
        [1,4,5,4,5,4,5,3],
        [5,4,3,4,3,4,2,2],
    ], dtype=float)
    im = ax.imshow(M, cmap="YlGn", aspect="auto", vmin=1, vmax=5)
    ax.set_xticks(range(len(metrics))); ax.set_xticklabels(metrics, rotation=30, ha="right", fontsize=9)
    ax.set_yticks(range(len(types))); ax.set_yticklabels(types, fontsize=9.5)
    for i in range(len(types)):
        for j in range(len(metrics)):
            ax.text(j, i, int(M[i,j]), ha="center", va="center", fontsize=9,
                    color="#222" if M[i,j]<3.5 else "white")
    cb = fig.colorbar(im, ax=ax, shrink=0.8, ticks=[1,2,3,4,5])
    cb.set_label("综合评分(1低—5高)", fontsize=8.5)
    ax.set_title("图5-3  五类电容器可靠性维度综合对比（定性示意评分）", fontsize=11.4, weight="bold")
    save(fig, "fig5_3_overall_heatmap.png", note="作者自绘（定性示意评分）")

# ============ 图6-1 研究空白→学位论文研究内容映射 ============
def fig_6_1():
    fig, ax = newfig(11.0, 6.2); noaxis(ax)
    ax.set_xlim(0, 14); ax.set_ylim(0, 8)
    gaps = [
        "G1 PEDOT 去掺杂/热氧化\n动力学定量不足",
        "G2 湿热-电耦合下界面/\n氧化膜退化机理待厘清",
        "G3 多失效模式竞争与\n寿命预测模型欠缺",
        "G4 原位/多尺度表征与\n失效判据标准化不足",
    ]
    works = [
        "W1 建立 SAPC 加速老化\n+ Ea/加速因子提取",
        "W2 界面/氧化膜原位表征\n+ 水合-去掺杂机理研究",
        "W3 多应力耦合失效模式\n竞争与 Weibull 寿命建模",
        "W4 失效判据与可靠性\n评价方法构建",
    ]
    for i, g in enumerate(gaps):
        box(ax, 0.4, 6.3-i*1.65, 4.0, 1.3, g, fc=C["fillB"], fs=9.0)
    for i, w in enumerate(works):
        box(ax, 9.2, 6.3-i*1.65, 4.4, 1.3, w, fc=C["fillC"], fs=9.0)
    for i in range(4):
        arrow(ax, 4.45, 6.95-i*1.65, 9.15, 6.95-i*1.65, color=C["accent"], lw=1.8)
    ax.text(7.0, 7.6, "图6-1  研究空白(G) → 学位论文研究内容(W) 对应映射", fontsize=11.6, weight="bold", ha="center")
    ax.text(2.4, 7.55, "研究空白", fontsize=10, ha="center", color=C["warn"], weight="bold")
    ax.text(11.4, 7.55, "学位论文研究内容", fontsize=10, ha="center", color=C["good"], weight="bold")
    save(fig, "fig6_1_gap_mapping.png")

if __name__ == "__main__":
    for fn in [fig_5_1, fig_5_2, fig_5_3, fig_6_1]:
        fn(); print("OK", fn.__name__)
