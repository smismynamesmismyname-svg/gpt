# -*- coding: utf-8 -*-
"""通用绘图样式与辅助函数（中文字体、配色、基础图元）。
所有图均为作者自绘示意图；数据图为示意数据，非实测。"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, Ellipse, PathPatch
from matplotlib.path import Path
import numpy as np

# ---------- 中文字体 ----------
FONT_CANDIDATES = [
    "/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/google-noto-cjk/NotoSansCJK-Medium.ttc",
]
CJK_PATH = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)
if CJK_PATH:
    for p in set(FONT_CANDIDATES):
        if os.path.exists(p):
            try:
                fm.fontManager.addfont(p)
            except Exception:
                pass
    _fp = fm.FontProperties(fname=CJK_PATH)
    _name = _fp.get_name()
    matplotlib.rcParams["font.family"] = _name
    matplotlib.rcParams["font.sans-serif"] = [_name, "DejaVu Sans"]
matplotlib.rcParams["axes.unicode_minus"] = False
matplotlib.rcParams["savefig.dpi"] = 200
matplotlib.rcParams["figure.dpi"] = 120
matplotlib.rcParams["mathtext.fontset"] = "dejavusans"

FIGDIR = os.path.join(os.path.dirname(__file__), "figures")
os.makedirs(FIGDIR, exist_ok=True)

# ---------- 化学式下标/上标 → mathtext（CJK字体缺少这些字形） ----------
_SUB = {"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9"}
_SUP = {"⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9","⁻":"-","⁺":"+"}

def chem(s):
    """把字符串中的 Unicode 下标/上标转换为 mathtext，避免缺字形方块。"""
    if not isinstance(s, str) or ("$" in s):
        return s
    out = []
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        if ch in _SUB:
            j = i
            while j < n and s[j] in _SUB:
                j += 1
            out.append("$_{" + "".join(_SUB[c] for c in s[i:j]) + "}$")
            i = j
        elif ch in _SUP:
            j = i
            while j < n and s[j] in _SUP:
                j += 1
            out.append("$^{" + "".join(_SUP[c] for c in s[i:j]) + "}$")
            i = j
        else:
            out.append(ch)
            i += 1
    return "".join(out)

# 猴补丁：所有文本入口自动转换化学式
import matplotlib.axes as _maxes
import matplotlib.figure as _mfig

_orig_text = _maxes.Axes.text
def _text(self, x, y, s, *a, **k):
    return _orig_text(self, x, y, chem(s), *a, **k)
_maxes.Axes.text = _text

_orig_title = _maxes.Axes.set_title
def _set_title(self, label, *a, **k):
    return _orig_title(self, chem(label), *a, **k)
_maxes.Axes.set_title = _set_title

for _m in ("set_xlabel", "set_ylabel"):
    _o = getattr(_maxes.Axes, _m)
    def _mk(_o):
        def _f(self, label, *a, **k):
            return _o(self, chem(label), *a, **k)
        return _f
    setattr(_maxes.Axes, _m, _mk(_o))

_orig_annot = _maxes.Axes.annotate
def _annotate(self, text, *a, **k):
    return _orig_annot(self, chem(text), *a, **k)
_maxes.Axes.annotate = _annotate

_orig_suptitle = _mfig.Figure.suptitle
def _suptitle(self, t, *a, **k):
    return _orig_suptitle(self, chem(t), *a, **k)
_mfig.Figure.suptitle = _suptitle

# ---------- 配色 ----------
C = {
    "anode":   "#C0504D",   # 阳极/阀金属
    "diel":    "#F4B183",   # 介质氧化膜
    "cathode": "#4F81BD",   # 阴极/导电聚合物
    "poly":    "#8064A2",   # 聚合物
    "metal":   "#A6A6A6",   # 金属/电极
    "cer":     "#9BBB59",   # 陶瓷
    "film":    "#D99694",   # 薄膜
    "ta":      "#4BACC6",   # 钽
    "ink":     "#262626",
    "grid":    "#BFBFBF",
    "accent":  "#E36C09",
    "good":    "#2E7D32",
    "warn":    "#C62828",
    "box":     "#FFFFFF",
    "boxedge": "#404040",
    "fillA":   "#DCE6F1",
    "fillB":   "#FDE9D9",
    "fillC":   "#EBF1DE",
}

def newfig(w=8.4, h=5.4):
    fig, ax = plt.subplots(figsize=(w, h))
    return fig, ax

def noaxis(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)

def box(ax, x, y, w, h, text, fc="#FFFFFF", ec=None, fs=10, tc=None,
        rounded=0.02, lw=1.4, weight="normal", ha="center", va="center"):
    ec = ec or C["boxedge"]
    tc = tc or C["ink"]
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0.005,rounding_size={rounded}",
                       fc=fc, ec=ec, lw=lw, zorder=2)
    ax.add_patch(p)
    ax.text(x + w/2 if ha == "center" else x + 0.02,
            y + h/2, text, ha=ha, va=va, fontsize=fs, color=tc,
            weight=weight, zorder=3, wrap=True)
    return p

def arrow(ax, x1, y1, x2, y2, color=None, lw=1.8, style="-|>", ls="-", mut=14):
    color = color or C["ink"]
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                        mutation_scale=mut, lw=lw, color=color, ls=ls, zorder=1)
    ax.add_patch(a)
    return a

def layer(ax, x, y, w, h, color, label="", fs=9, tc=None, hatch=None, ec="#5a5a5a", alpha=1.0):
    r = Rectangle((x, y), w, h, fc=color, ec=ec, lw=1.0, hatch=hatch, zorder=2, alpha=alpha)
    ax.add_patch(r)
    if label:
        ax.text(x + w/2, y + h/2, label, ha="center", va="center",
                fontsize=fs, color=tc or C["ink"], zorder=3)
    return r

def title(ax, t, fs=12.5):
    ax.set_title(t, fontsize=fs, weight="bold", color=C["ink"], pad=10)

def source_note(fig, text="作者自绘", x=0.012, y=0.012, fs=7.5):
    fig.text(x, y, text, fontsize=fs, color="#7f7f7f", ha="left", va="bottom")

def save(fig, name, note="作者自绘", tight=True):
    source_note(fig, note)
    path = os.path.join(FIGDIR, name)
    if tight:
        fig.savefig(path, bbox_inches="tight", facecolor="white")
    else:
        fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path

def legend_patch(ax, items, loc="upper right", fs=8.5, ncol=1):
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=c, edgecolor="#5a5a5a", label=l) for l, c in items]
    ax.legend(handles=handles, loc=loc, fontsize=fs, framealpha=0.95, ncol=ncol)
