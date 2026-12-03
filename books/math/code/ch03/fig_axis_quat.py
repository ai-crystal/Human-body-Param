# -*- coding: utf-8 -*-
"""数学册第 3 章新增插图：轴角分解、四元数的双覆盖。"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(BOOK), "code"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch
import figstyle as fs

FIGDIR = os.path.join(BOOK, "images")


def fig_axis():
    """图 3-2：把 p 拆成沿轴与垂直轴两部分，只有垂直部分被转动。"""
    fig, ax = plt.subplots(figsize=(5.8, 3.9))
    ax.set_xlim(-1.55, 1.75)
    ax.set_ylim(-0.75, 2.05)
    ax.set_aspect("equal")
    ax.axis("off")

    A, B = 0.82, 0.23           # 圆盘（椭圆）的半轴
    H = 0.62                    # 圆盘所在高度（沿轴的分量长度）

    def disk(deg):
        r = np.deg2rad(deg)
        return np.array([A * np.cos(r), H + B * np.sin(r)])

    # 转轴
    ax.annotate("", xy=(0, 1.42), xytext=(0, -0.62),
                arrowprops=dict(arrowstyle="-|>", color=fs.INK, lw=1.6))
    ax.text(0.07, 1.16, "转轴 $\mathbf{n}$", fontsize=9.0, color=fs.INK, va="center")

    # 圆盘轮廓（画在沿轴分量所在的高度）
    ang = np.linspace(0, 2 * np.pi, 300)
    ax.plot(A * np.cos(ang), H + B * np.sin(ang), color="#D6DBE1", lw=1.0, ls=(0, (4, 3)))
    ax.text(-1.52, -0.10, "垂直于轴的圆盘", fontsize=7.6, color=fs.FAINT, va="top")

    par = np.array([0.0, H])
    phi0, dphi = 46.0, -62.0
    perp, perp_r = disk(phi0), disk(phi0 + dphi)
    p, pr = perp, perp_r          # 圆盘上的点本身就含了沿轴分量

    # 沿轴分量（从原点沿轴到圆盘中心）
    ax.annotate("", xy=par, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=fs.BLUE, lw=1.5))
    ax.text(-0.13, H * 0.52, "$\mathbf{p}_{\parallel}$", fontsize=8.8,
            color=fs.BLUE, ha="right")

    # 垂直分量：从圆盘中心指向 p
    ax.annotate("", xy=p, xytext=par,
                arrowprops=dict(arrowstyle="-|>", color=fs.GREEN, lw=1.5))
    mid = (par + p) / 2
    ax.text(mid[0] - 0.02, mid[1] + 0.16, "$\mathbf{p}_{\perp}$", fontsize=8.8,
            color=fs.GREEN, ha="center")

    # 原来的 p 与转动后的 p'
    ax.annotate("", xy=p, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=fs.ACCENT, lw=1.8))
    ax.text(p[0] + 0.06, p[1] + 0.12, "$\mathbf{p}$", fontsize=9.6, color=fs.ACCENT)
    ax.annotate("", xy=pr, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=fs.PURPLE, lw=1.8))
    ax.text(pr[0] + 0.06, pr[1] - 0.14, "$\mathbf{p}'$", fontsize=9.6, color=fs.PURPLE)

    # 圆盘上的转角弧
    arc = np.linspace(np.deg2rad(phi0 + dphi), np.deg2rad(phi0), 60)
    ax.plot(A * 1.05 * np.cos(arc), H + B * 1.05 * np.sin(arc), color=fs.PURPLE, lw=1.2)
    midang = np.deg2rad(phi0 + dphi / 2)
    ax.text(A * 1.30 * np.cos(midang), H + B * 1.9 * np.sin(midang), "θ",
            fontsize=10.0, color=fs.PURPLE, ha="center")

    ax.text(-1.52, 2.00, "绕轴转，只动垂直于轴的那一半", fontsize=9.2, color=fs.INK, va="top")
    ax.text(-1.52, 1.80, "沿轴的分量 $\mathbf{p}_{\parallel}$ 原地不动，所以轴上的点永远不动",
            fontsize=7.6, color=fs.MUTED, va="top")

    fs.FIGDIR = FIGDIR
    fs.save(fig, "ch03", "fig03-02")


def fig_double_cover():
    """图 3-3：四元数的双覆盖与两条插值路径。"""
    fig, ax = plt.subplots(figsize=(5.6, 3.6))
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.45, 1.85)
    ax.set_aspect("equal")
    ax.axis("off")

    ang = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(ang), np.sin(ang), color="#D6DBE1", lw=1.1)

    def pt(deg, r=1.0):
        a = np.deg2rad(deg)
        return np.array([r * np.cos(a), r * np.sin(a)])

    d0, d1 = 8.0, 58.0
    q0, q1 = pt(d0), pt(d1)
    nq1 = pt(d1 + 180.0)

    # 短弧：正确的那一段（沿圆周，粗线）
    arc = np.linspace(np.deg2rad(d0), np.deg2rad(d1), 80)
    ax.plot(np.cos(arc), np.sin(arc), color=fs.ACCENT, lw=2.2, zorder=3)
    # 长弧：选错半球，绕大圈（画在略靠内的一圈，避免和圆周重合）
    long_arc = np.linspace(np.deg2rad(d1), np.deg2rad(d0 + 360), 300)
    ax.plot(0.88 * np.cos(long_arc), 0.88 * np.sin(long_arc), color=fs.FAINT,
            lw=1.2, ls=(0, (4, 3)), zorder=2)

    for p, name, col, off in [(q0, "$q_0$", fs.BLUE, (0.08, -0.20)),
                              (q1, "$q_1$", fs.ACCENT, (0.10, 0.10)),
                              (nq1, "$-q_1$", fs.ACCENT, (-0.16, -0.24))]:
        ax.plot([p[0]], [p[1]], marker="o", ms=7.5, color="white", mec=col, mew=1.9, zorder=5)
        ax.text(p[0] + off[0], p[1] + off[1], name, fontsize=9.2, color=col)

    ax.plot([q1[0], nq1[0]], [q1[1], nq1[1]], color=fs.FAINT, lw=0.8, ls=":", zorder=1)
    ax.text(0.0, -1.34, "对径的两点：同一个旋转", fontsize=7.8, color=fs.FAINT, ha="center")

    # 图例式说明，避免文字压在弧线上
    ax.plot([-1.48, -1.28], [1.30, 1.30], color=fs.ACCENT, lw=2.2)
    ax.text(-1.22, 1.30, "短弧：正确的一段", fontsize=7.8, color=fs.ACCENT, va="center")
    ax.plot([-1.48, -1.28], [1.12, 1.12], color=fs.FAINT, lw=1.2, ls=(0, (4, 3)))
    ax.text(-1.22, 1.12, "长弧：选错半球，绕远路", fontsize=7.8, color=fs.FAINT, va="center")

    ax.text(-1.52, 1.80, "四元数把每个旋转记了两次", fontsize=9.4, color=fs.INK, va="top")
    ax.text(-1.52, 1.60, "插值前先看 $q_0\cdot q_1$ 的符号，取绝对值大的那一段",
            fontsize=7.6, color=fs.MUTED, va="top")

    fs.FIGDIR = FIGDIR
    fs.save(fig, "ch03", "fig03-03")


if __name__ == "__main__":
    fig_axis()
    fig_double_cover()
