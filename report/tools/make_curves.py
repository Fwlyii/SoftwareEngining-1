#!/usr/bin/env python3
"""
重绘报告中的曲线类图表（燃尽、挣值、提交频次），采用克制的科研绘图规范：
  - 白底，只保留左、下坐标轴，刻度朝外，浅灰水平网格；
  - 黑、灰为主色，仅用一个强调色（报告主题橙 #C2570C）标出“实际值”；
  - 不使用阴影填充、气泡注释和渐变，数值标注直接写在数据点旁；
  - 图幅按 LaTeX 中的实际排版宽度设定，字号与正文图注（约 7.5 pt）一致；
  - 字体嵌入 tools/chart-fonts/ 下按图中字符裁剪的 FandolHei（TrueType，pdf.fonttype=42）；
    若修改图中文字出现缺字，请换用完整的 FandolHei TTF 重新裁剪。
用法：python3 tools/make_curves.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "figures", "charts")
FONT_DIRS = [os.path.join(ROOT, "tools", "chart-fonts")]
FONT_DIR = next(d for d in FONT_DIRS if os.path.isfile(os.path.join(d, "FandolHei-Regular.ttf")))
for f in ("FandolHei-Regular.ttf", "FandolHei-Bold.ttf"):
    fontManager.addfont(os.path.join(FONT_DIR, f))
REG = os.path.join(FONT_DIR, "FandolHei-Regular.ttf")
BOLD = os.path.join(FONT_DIR, "FandolHei-Bold.ttf")

plt.rcParams.update({
    "pdf.fonttype": 42, "font.family": "FandolHei", "font.size": 7.5,
    "axes.linewidth": 0.7, "axes.edgecolor": "#222222", "axes.labelcolor": "#222222",
    "xtick.color": "#222222", "ytick.color": "#222222",
    "xtick.direction": "out", "ytick.direction": "out",
    "xtick.major.size": 3, "ytick.major.size": 3, "xtick.major.width": 0.7, "ytick.major.width": 0.7,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "legend.fontsize": 7.2, "legend.handlelength": 2.0,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "axes.unicode_minus": False,
})

INK = "#1A1A1A"      # 实际值次要系列 / 文字
GRAY = "#7A7A7A"     # 计划、理想基准
LIGHT = "#BDBDBD"    # 分隔线
GRID = "#E6E6E6"
ACC = "#C2570C"      # 唯一强调色：实际值


def fp(size=7.5, bold=False):
    return FontProperties(fname=BOLD if bold else REG, size=size)


def axes_style(ax):
    ax.grid(axis="y", color=GRID, linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontproperties(fp(7.2))


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path)
    plt.close(fig)
    print("wrote", os.path.relpath(path, ROOT))


# ---------------------------------------------------------------- 单个 Sprint 的工时燃尽
def sprint_burndown(name, dates, actual, total):
    x = np.arange(len(dates))
    ideal = np.linspace(total, 0, len(dates))
    fig, ax = plt.subplots(figsize=(3.35, 2.05))
    ax.plot(x, ideal, ls=(0, (4, 2.5)), color=GRAY, lw=1.0, label="理想燃尽", zorder=2)
    ax.plot(x, actual, color=ACC, lw=1.4, marker="o", ms=3.4, mfc=ACC, mec="white", mew=0.5,
            label="实际剩余", zorder=3)
    for xi, yi, ii in zip(x, actual, ideal):
        dy = 4.2 if yi >= ii else -4.2
        ax.text(xi, yi + dy * total / 80, f"{yi:g}", ha="center", va="bottom" if dy > 0 else "top",
                fontproperties=fp(6.6), color=INK)
    ax.set_xticks(x)
    ax.set_xticklabels(dates)
    ax.set_xlim(-0.35, len(dates) - 0.65)
    ax.set_ylim(-total * 0.06, total * 1.14)
    ax.set_ylabel("剩余工时 (h)", fontproperties=fp(7.4))
    ax.set_xlabel("日期（11 月）", fontproperties=fp(7.4))
    axes_style(ax)
    ax.legend(loc="upper right", prop=fp(7.0))
    save(fig, name)


# ---------------------------------------------------------------- 全周期故事点燃尽
def story_burndown():
    days = np.arange(1, 20)
    pts = np.array([118, 115, 108, 104, 96, 88, 76, 68, 60, 54, 45, 36, 30, 22, 12, 6, 3, 1, 0], float)
    ideal = np.linspace(118, 0, 19)
    fig, ax = plt.subplots(figsize=(3.75, 2.25))
    for xv in (7.5, 12.5):
        ax.axvline(xv, color=LIGHT, ls=":", lw=0.9, zorder=1)
    for xc, lab in ((4.0, "Sprint 1"), (10.0, "Sprint 2"), (16.0, "Sprint 3")):
        ax.text(xc, 131, lab, ha="center", va="bottom", fontproperties=fp(7.0), color=GRAY)
    ax.plot(days, ideal, ls=(0, (4, 2.5)), color=GRAY, lw=1.0, label="理想燃尽", zorder=2)
    ax.plot(days, pts, color=ACC, lw=1.4, marker="o", ms=3.0, mfc=ACC, mec="white", mew=0.45,
            label="实际剩余故事点", zorder=3)
    for d, v, lab, tx, ty, ha in ((7, 76, "M2：76 点", 7.7, 86, "left"), (12, 36, "S2 末：36 点", 11.4, 24, "right"),
                                  (15, 12, "M3 封板：12 点", 14.2, 6.5, "right"), (19, 0, "M4", 18.85, 10.5, "center")):
        ax.plot([d], [v], marker="D", ms=3.6, color=INK, zorder=4)
        ax.text(tx, ty, lab, fontproperties=fp(6.8), color=INK, ha=ha)
    ax.set_xticks([1, 3, 5, 7, 9, 11, 13, 15, 17, 19])
    ax.set_xlim(0.4, 19.6)
    ax.set_ylim(-5, 140)
    ax.set_yticks([0, 30, 60, 90, 120])
    ax.set_xlabel("日期（11 月）", fontproperties=fp(7.4))
    ax.set_ylabel("剩余故事点", fontproperties=fp(7.4))
    axes_style(ax)
    ax.legend(loc="lower left", prop=fp(7.0), bbox_to_anchor=(0.0, 0.02))
    save(fig, "story-burndown-chart.pdf")


# ---------------------------------------------------------------- 挣值：累计曲线 + 绩效指数
def evm():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.25), gridspec_kw={"width_ratios": [1.25, 1.0]})
    fig.subplots_adjust(wspace=0.32)
    x = np.arange(4)
    lab = ["启动", "S1 末", "S2 末", "S3 末"]
    pv = np.array([0, 80.0, 148.0, 230.0])
    ev = np.array([0, 81.9, 159.8, 230.0])
    ac = np.array([0, 82.5, 152.5, 238.0])
    a1.plot(x, pv, ls=(0, (4, 2.5)), color=GRAY, lw=1.0, marker="o", ms=3.4, mfc="white", mec=GRAY, mew=0.9,
            label="PV 计划值", zorder=2)
    a1.plot(x, ac, color=INK, lw=1.2, marker="s", ms=3.3, mfc=INK, mec="white", mew=0.4,
            label="AC 实际成本", zorder=3)
    a1.plot(x, ev, color=ACC, lw=1.4, marker="o", ms=3.6, mfc=ACC, mec="white", mew=0.45,
            label="EV 挣值", zorder=4)
    a1.text(3.0, 238 + 9, "AC 238", fontproperties=fp(6.7), color=INK, ha="center")
    a1.set_xticks(x); a1.set_xticklabels(lab)
    a1.set_xlim(-0.2, 3.3); a1.set_ylim(-8, 268)
    a1.set_yticks([0, 60, 120, 180, 240])
    a1.set_ylabel("累计工时 (h)", fontproperties=fp(7.4))
    axes_style(a1)
    a1.legend(loc="upper left", prop=fp(7.0))
    a1.set_title("(a) 累计计划值、挣值与实际成本", fontproperties=fp(7.8, True), loc="left", pad=4)

    c = np.arange(3)
    cl = ["S1 末", "S2 末", "S3 末"]
    spi = np.array([1.02, 1.08, 1.00])
    cpi = np.array([0.99, 1.05, 0.97])
    a2.axhline(1.0, color=GRAY, lw=0.9, ls=(0, (4, 2.5)), zorder=1)
    a2.plot(c, spi, color=ACC, lw=1.3, marker="o", ms=3.8, mfc=ACC, mec="white", mew=0.45, label="SPI 进度绩效", zorder=3)
    a2.plot(c, cpi, color=INK, lw=1.2, marker="s", ms=3.4, mfc=INK, mec="white", mew=0.4, label="CPI 成本绩效", zorder=3)
    spi_pos = [(0.0, 1.02 + 0.008, "center", "bottom"),
               (1.0, 1.08 + 0.008, "center", "bottom"),
               (2.07, 1.00 + 0.005, "left", "bottom")]
    cpi_pos = [(0.0, 0.99 - 0.009, "center", "top"),
               (1.0, 1.05 - 0.015, "center", "top"),
               (2.0, 0.97 - 0.009, "center", "top")]
    for (sx, sy, sha, sva), s_, (cx, cy, cha, cva), c_ in zip(spi_pos, spi, cpi_pos, cpi):
        a2.text(sx, sy, f"{s_:.2f}", ha=sha, va=sva, fontproperties=fp(6.7), color=ACC,
                bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.82))
        a2.text(cx, cy, f"{c_:.2f}", ha=cha, va=cva, fontproperties=fp(6.7), color=INK,
                bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.82))
    a2.set_xticks(c); a2.set_xticklabels(cl)
    a2.set_xlim(-0.4, 2.4); a2.set_ylim(0.93, 1.14)
    a2.set_yticks([0.95, 1.00, 1.05, 1.10])
    a2.set_ylabel("绩效指数", fontproperties=fp(7.4))
    axes_style(a2)
    a2.legend(loc="upper center", ncol=2, prop=fp(6.9), columnspacing=1.0, handlelength=1.6, bbox_to_anchor=(0.5, 1.02))
    a2.set_title("(b) 进度与成本绩效指数", fontproperties=fp(7.8, True), loc="left", pad=4)
    save(fig, "evm-dashboard.pdf")


# ---------------------------------------------------------------- 每日提交频次
def git_daily():
    days = np.arange(1, 28)
    data = {1: 1, 3: 60, 4: 5, 5: 21, 6: 13, 7: 35, 8: 20, 9: 14, 11: 19, 12: 25, 14: 15, 15: 28, 16: 9}
    vals = np.array([data.get(d, 0) for d in days])
    fig, ax = plt.subplots(figsize=(5.7, 1.95))
    peaks = {3, 7, 15}
    cols = [ACC if d in peaks else "#8C8C8C" for d in days]
    ax.bar(days, vals, width=0.68, color=cols, edgecolor="none", zorder=2)
    for d in peaks:
        ax.text(d, data[d] + 1.5, str(data[d]), ha="center", va="bottom", fontproperties=fp(6.8), color=ACC)
    for xv in (7.5, 12.5, 16.5):
        ax.axvline(xv, color=LIGHT, ls=":", lw=0.9, zorder=1)
    for xc, lab in ((4.0, "S1 · 135 次"), (10.0, "S2 · 78 次"), (14.5, "S3 · 52 次"),
                    (22.0, "回归验证与归档（无新增提交）")):
        ax.text(xc, 68, lab, ha="center", va="bottom", fontproperties=fp(7.0), color=GRAY)
    ax.set_xlim(0.3, 27.7); ax.set_ylim(0, 74)
    ax.set_xticks([1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27])
    ax.set_yticks([0, 20, 40, 60])
    ax.set_xlabel("日期（11 月，合计 265 次提交）", fontproperties=fp(7.4))
    ax.set_ylabel("单日提交数", fontproperties=fp(7.4))
    axes_style(ax)
    save(fig, "git-daily.pdf")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sprint_burndown("burndown-s1.pdf", ["1", "2", "3", "4", "5", "6", "7"], [80, 70, 54, 45, 42, 22, 0], 80)
    sprint_burndown("burndown-s2.pdf", ["8", "9", "10", "11", "12"], [68, 54, 42, 20, 0], 68)
    sprint_burndown("burndown-s3.pdf", ["13", "14", "15", "16", "17", "18", "19"], [82, 68, 48, 26, 14, 6, 0], 82)
    story_burndown()
    evm()
    git_daily()
