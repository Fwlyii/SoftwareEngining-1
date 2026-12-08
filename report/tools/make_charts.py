#!/usr/bin/env python3
"""
Generate publication-grade vector PDF charts for the SE1 course design report.
Modeled directly after ZhiWei's IEEE VIS / CHI publication chart grammar:
  - Monochrome-anchored scholarly palette: Ink Black (#181C24) + Neutral Grays
    (#5C636E, #8D949F, #C8CDD5) + ONE focal accent Deep TianDa Blue (#00558C)
    with muted cool-steel steps and ultra-restrained desaturated bronze (#9B6738)
    only where a secondary category genuinely requires semantic contrast.
  - Pure crisp white canvas (#FFFFFF), fine light-gray grid (#ECEEF2), dark
    charcoal left/bottom spines (0.75 pt), outward ticks, frameless legends.
  - Taut, crisp curves (lw=1.45), small solid geometric markers, direct plain-text
    typographic annotations (ZERO speech-bubble boxes, ZERO rainbow axvspan bands).
  - Embedded FandolHei TrueType glyphs (pdf.fonttype=42) matching XeLaTeX typography.
"""
import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.font_manager import FontProperties, fontManager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "setup", "report-fonts")
OUT_DIR = os.path.join(ROOT, "figures", "charts")
os.makedirs(OUT_DIR, exist_ok=True)

F_REG_PATH = os.path.join(FONT_DIR, "FandolHei-Regular.ttf")
F_BOLD_PATH = os.path.join(FONT_DIR, "FandolHei-Bold.ttf")
fontManager.addfont(F_REG_PATH)
fontManager.addfont(F_BOLD_PATH)

FP_REG = FontProperties(fname=F_REG_PATH)
FP_BOLD = FontProperties(fname=F_BOLD_PATH)

# =====================================================================
# Balanced Academic Palette (Orange Focal + Restrained Slate-Blue & Sage)
# =====================================================================
INK        = "#1E232A"   # Near-black primary titles / high-emphasis
CHARCOAL   = "#343B44"   # Dark neutral spines / text
GRAY_DARK  = "#5B626D"   # Secondary labels / dark neutral series
GRAY_MID   = "#8E96A2"   # Dashed ideal baselines / subtle pointers
GRAY_LIGHT = "#C9CFD8"   # Phase dividers / muted secondary bars
GRAY_BAND  = "#F3F5F8"   # Whisper-pale neutral reference band
GRID       = "#ECEFF3"   # Ultra-fine subtle paper grid

BLUE       = "#D9730D"   # Primary signature RT-EXPO-FT Academic Orange
BLUE_MID   = "#EB9234"   # Mid warm amber
BLUE_LIGHT = "#F5BF84"   # Soft apricot
BLUE_PALE  = "#FEF5E9"   # Warm cream wash

# Restrained complementary academic tones for clear multi-series hierarchy
SLATE      = "#1F4E78"   # Deep Academic Slate-Blue (cool anchor)
SLATE_MID  = "#4A82AE"   # Steel Blue
SLATE_SOFT = "#EEF4F9"   # Pale cool wash
SAGE       = "#2E7D6B"   # Muted Sage-Teal (3rd semantic category)
SAGE_MID   = "#5DA696"   # Soft Sage
SAGE_SOFT  = "#EEF6F4"   # Pale sage wash

BRONZE     = SLATE
BRONZE_MID = SLATE_MID
BRONZE_BG  = SLATE_SOFT

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": FP_REG.get_name(),
    "axes.unicode_minus": False,
    "axes.edgecolor": CHARCOAL,
    "axes.linewidth": 0.75,
    "xtick.color": GRAY_DARK,
    "ytick.color": GRAY_DARK,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def fp(size=8.5, bold=False):
    return FontProperties(fname=F_BOLD_PATH if bold else F_REG_PATH, size=size)


def style_axes(ax, grid_axis="both"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(CHARCOAL)
    ax.spines["bottom"].set_color(CHARCOAL)
    ax.spines["left"].set_linewidth(0.75)
    ax.spines["bottom"].set_linewidth(0.75)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.55, linestyle="-", zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(direction="out", length=3.0, width=0.7, labelsize=8.0, colors=GRAY_DARK, pad=3.0)
    for lbl in ax.get_xticklabels() + ax.get_yticklabels():
        lbl.set_fontproperties(fp(8.0))


def save(fig, name, out_dir=OUT_DIR):
    path = os.path.join(out_dir, name)
    fig.savefig(path, format="pdf", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    print(f"Saved {os.path.relpath(path, ROOT)}")


# =====================================================================
# 1. Backlog Nested Dual-Ring Donut + Sprint Priority Bar (Ch2 §2.2.2)
# =====================================================================
def make_backlog_donut():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.9, 3.10), gridspec_kw={"width_ratios": [1.30, 1.0]})
    fig.subplots_adjust(wspace=0.22)

    # Monochrome-anchored TianDa Blue hierarchy (P0=Blue, P1=Charcoal, P2=Muted Gray-Bronze)
    inner_vals = [78, 30, 5]
    inner_colors = [BLUE, SLATE, SAGE]
    outer_vals = [39, 15, 14, 10, 16, 9, 5, 5]
    outer_labels = [
        "顾客点餐与认证\n39点 (34.5%)",
        "商家履约\n15点",
        "骑手配送\n14点",
        "平台治理\n10点",
        "资产优惠与偏好\n16点 (14.2%)",
        "数据看板\n9点",
        "AI 问答\n5点",
        "识菜/语音\n5点",
    ]
    outer_colors = [
        "#B55609", "#D9730D", "#EB9138", "#F6BA7C",
        "#1F4E78", "#4A82AE", "#8CB4D3",
        SAGE_MID,
    ]

    wedges_out, _ = ax1.pie(
        outer_vals, radius=1.02, startangle=90, counterclock=False,
        colors=outer_colors, wedgeprops=dict(width=0.26, edgecolor="white", linewidth=1.2)
    )
    wedges_in, _ = ax1.pie(
        inner_vals, radius=0.74, startangle=90, counterclock=False,
        colors=inner_colors, wedgeprops=dict(width=0.28, edgecolor="white", linewidth=1.4)
    )

    ax1.text(0, 0.08, "113 点", ha="center", va="center", fontproperties=fp(11.8, True), color=INK)
    ax1.text(0, -0.14, "22 项用户故事", ha="center", va="center", fontproperties=fp(7.3), color=GRAY_DARK)

    for w, txt in zip(wedges_in, ["P0\n69.0%", "P1\n26.5%", "P2"]):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        r = 0.60
        ax1.text(r * math.cos(ang), r * math.sin(ang), txt,
                 ha="center", va="center", fontproperties=fp(6.7, True), color="white", linespacing=1.04)

    manual_offsets = [
        (1.20, 0.44, "left"),
        (1.20, -0.44, "left"),
        (0.70, -1.16, "left"),
        (-0.24, -1.22, "right"),
        (-1.22, -0.46, "right"),
        (-1.22, 0.28, "right"),
        (-1.06, 0.88, "right"),
        (-0.48, 1.24, "right"),
    ]
    for w, lbl, (tx, ty, ha) in zip(wedges_out, outer_labels, manual_offsets):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        x0, y0 = 1.03 * math.cos(ang), 1.03 * math.sin(ang)
        x1, y1 = 1.11 * math.cos(ang), 1.11 * math.sin(ang)
        ax1.plot([x0, x1, tx * 0.95], [y0, y1, ty], color=GRAY_MID, lw=0.65, clip_on=False)
        ax1.text(tx, ty, lbl, ha=ha, va="center", fontproperties=fp(7.2), color=INK, linespacing=1.12)

    ax1.set_xlim(-1.90, 1.98)
    ax1.set_ylim(-1.42, 1.44)
    ax1.set_aspect("equal")
    ax1.set_title("(a) 需求优先级（内环）与业务域（外环）构成", fontproperties=fp(8.8, True), color=INK, pad=6)

    sprints = ["Sprint 3\n治理与 AI", "Sprint 2\n履约与资产", "Sprint 1\n核心下单"]
    y = np.arange(len(sprints))
    p0 = np.array([10, 26, 42])
    p1 = np.array([17, 14, 0])
    p2 = np.array([9, 0, 0])
    h = 0.45
    ax2.barh(y, p0, height=h, color=BLUE, label="P0 必选 (78 点)")
    ax2.barh(y, p1, left=p0, height=h, color=SLATE, label="P1 应选 (31 点)")
    ax2.barh(y, p2, left=p0+p1, height=h, color=SAGE, label="P2 可选 (9 点)")

    totals = p0 + p1 + p2
    days = ["7 天", "5 天", "7 天"]
    for i in range(len(y)):
        if p0[i] >= 10:
            ax2.text(p0[i]/2, y[i], f"{p0[i]}", ha="center", va="center", color="white", fontproperties=fp(7.8, True))
        if p1[i] >= 10:
            ax2.text(p0[i] + p1[i]/2, y[i], f"{p1[i]}", ha="center", va="center", color="white", fontproperties=fp(7.8, True))
        if p2[i] >= 6:
            ax2.text(p0[i] + p1[i] + p2[i]/2, y[i], f"{p2[i]}", ha="center", va="center", color="white", fontproperties=fp(7.8, True))
        ax2.text(totals[i] + 1.1, y[i], f"{totals[i]} 点 · {days[i]}", ha="left", va="center",
                 color=INK, fontproperties=fp(7.8))

    ax2.set_yticks(y)
    ax2.set_yticklabels(sprints, fontproperties=fp(8.1))
    ax2.set_xlim(0, 56)
    ax2.set_xlabel("过程基线故事点（合计 118 点，交付率 100%）", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax2, grid_axis="x")
    ax2.legend(loc="upper center", bbox_to_anchor=(0.48, -0.23), ncol=3, frameon=False,
               prop=fp(7.5), handlelength=1.1, columnspacing=0.9)
    ax2.set_title("(b) 三轮 Sprint 优先级收敛节奏", fontproperties=fp(8.8, True), color=INK, pad=6)

    save(fig, "backlog-donut.pdf")


# =====================================================================
# 2-4. Sprint 1 / 2 / 3 Paper-Grade Burndown Curves (Ch3)
# Unified ZhiWei style: crisp white canvas, fine x+y grid, taut BLUE curve
# with solid markers, dashed neutral ideal line, plain-text inflection label
# =====================================================================
def make_sprint_burndown(name, dates, actual, total_h, callout):
    fig, ax = plt.subplots(figsize=(4.15, 2.50))
    x = np.arange(len(dates))
    ideal = np.linspace(total_h, 0, len(dates))
    actual = np.array(actual, dtype=float)

    # Whisper-pale neutral variance band (rigorous, never loud orange/blue clash)
    ax.fill_between(x, ideal, actual, color=BLUE_PALE, alpha=0.55, zorder=1)

    ax.plot(x, ideal, linestyle="--", color=GRAY_MID, linewidth=1.1, label="理想基准线", zorder=2)
    ax.plot(x, actual, color=BLUE, linewidth=1.45, marker="o", markersize=4.3,
            markerfacecolor=BLUE, markeredgecolor="white", markeredgewidth=0.5,
            label="实际剩余工时", zorder=4)

    # Highlight inflection point with crisp Ink Black square + clean unboxed plain-text note
    cidx = callout["idx"]
    ax.plot([cidx], [actual[cidx]], marker="s", markersize=5.0, color=INK,
            markeredgecolor="white", markeredgewidth=0.5, zorder=5)

    for xi, yi in zip(x, actual):
        if xi == cidx:
            ax.annotate(
                callout["text"], xy=(xi, yi), xytext=callout["xytext"],
                textcoords="data", ha=callout.get("ha", "center"), va="center",
                fontproperties=fp(7.4, True), color=INK,
                arrowprops=dict(arrowstyle="-", color=GRAY_MID, lw=0.7, shrinkA=2, shrinkB=5),
                zorder=6,
            )
            # Clean numeric value opposite to pointer
            dy_num = -total_h * 0.095 if callout["xytext"][1] > yi else total_h * 0.065
            ax.text(xi, yi + dy_num, f"{int(yi)}", fontproperties=fp(7.3, True), color=INK, ha="center")
        elif xi == 0:
            ax.text(xi + 0.12, yi + total_h * 0.04, f"{int(yi)}", fontproperties=fp(7.3), color=CHARCOAL, ha="left")
        elif xi == len(x) - 1:
            ax.text(xi, yi + total_h * 0.055, "0", fontproperties=fp(7.3), color=CHARCOAL, ha="center")
        else:
            dy = total_h * 0.052 if yi >= ideal[xi] else -total_h * 0.088
            ax.text(xi, yi + dy, f"{int(yi)}", fontproperties=fp(7.2), color=GRAY_DARK, ha="center")

    ax.set_xticks(x)
    ax.set_xticklabels(dates, fontproperties=fp(7.9))
    ax.set_ylim(-total_h * 0.05, total_h * 1.15)
    ax.set_xlim(-0.22, len(dates) - 0.65)
    ax.set_ylabel("剩余工时 (h)", fontproperties=fp(8.0), color=GRAY_DARK)
    ax.set_xlabel("日期（11 月）", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax, grid_axis="both")
    ax.legend(loc="upper right", frameon=False, prop=fp(7.5), handlelength=1.8)
    save(fig, name)


def make_all_sprint_burndowns():
    make_sprint_burndown(
        "burndown-s1.pdf",
        ["11.1", "11.2", "11.3", "11.4", "11.5", "11.6", "11.7"],
        [80, 70, 54, 45, 42, 22, 0], 80,
        {"idx": 4, "text": "快照与自取修复 (42 h)", "xytext": (4.55, 62), "ha": "center"}
    )
    make_sprint_burndown(
        "burndown-s2.pdf",
        ["11.8", "11.9", "11.10", "11.11", "11.12"],
        [68, 54, 42, 20, 0], 68,
        {"idx": 2, "text": "事务与样式隔离 (42 h)", "xytext": (2.38, 55), "ha": "center"}
    )
    make_sprint_burndown(
        "burndown-s3.pdf",
        ["11.13", "11.14", "11.15", "11.16", "11.17", "11.18", "11.19"],
        [82, 68, 48, 26, 14, 6, 0], 82,
        {"idx": 2, "text": "M3 封板 (48 h)", "xytext": (3.45, 60), "ha": "center"}
    )


# =====================================================================
# 5. WBS Proportional Area Treemap (Ch4 §4.1.1 — Monochrome-Anchored)
# =====================================================================
def make_wbs_treemap():
    fig, ax = plt.subplots(figsize=(7.6, 3.20))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 44)
    ax.axis("off")

    ax.add_patch(FancyBboxPatch((0.5, 37.6), 99.0, 5.6, boxstyle="round,pad=0.25,rounding_size=0.8",
                                fc=INK, ec="none"))
    ax.text(2.4, 40.4, "三级工作分解面积图（WBS）", va="center", ha="left",
            fontproperties=fp(9.4, True), color="white")
    ax.text(97.6, 40.4, "基准 230 h · 实际 238 h (+3.48%) · 118 故事点 · 15 子模块",
            va="center", ha="right", fontproperties=fp(7.5), color="#FDE9D2")

    gap = 1.6
    avail_w = 99.0 - 2 * gap
    cols = [
        {
            "title": "WBS-1.0 基础设施与核心下单",
            "meta": "80 h (34.8%) · Sprint 1 · 42 点",
            "w": avail_w * (80 / 230.0),
            "color": SLATE, "soft": "#F1F6FA", "ec": "#BDD1E3",
            "items": [
                ("1.1  SRS 与 17 张建模图", "T101", 10),
                ("1.2  elm_v2.sql 与增量迁移", "T102", 8),
                ("1.3  认证、店铺与菜品后端", "T103–104", 18),
                ("1.4  购物车与幂等下单事务", "T105", 20),
                ("1.5  顾客端核心页与单测", "T106–108", 24),
            ],
        },
        {
            "title": "WBS-2.0 履约、配送与资产",
            "meta": "68 h (29.6%) · Sprint 2 · 40 点",
            "w": avail_w * (68 / 230.0),
            "color": SAGE, "soft": "#F1F8F6", "ec": "#B8D9D0",
            "items": [
                ("2.1 商家接单出餐", "T201", 14),
                ("2.2 骑手乐观锁抢单", "T202", 14),
                ("2.3 钱包积分流水账", "T203", 14),
                ("2.4 商骑端页面评价", "T204–205", 14),
                ("2.5 登录视觉与联调", "T206–207", 12),
            ],
        },
        {
            "title": "WBS-3.0 治理、AI 与交付",
            "meta": "82 h (35.7%) · Sprint 3 · 36 点",
            "w": avail_w * (82 / 230.0),
            "color": BLUE, "soft": "#FEF6EC", "ec": "#ECC9A4",
            "items": [
                ("3.1  管理员审核与异常仲裁", "T301", 14),
                ("3.2  多模态 AI 与熔断降级", "T302–303", 16),
                ("3.3  高德地图与坐标距离", "T304", 10),
                ("3.4  四套主题与数据看板", "T305–306", 22),
                ("3.5  575 项回归与容器交付", "T307–308", 20),
            ],
        },
    ]

    x_cur = 0.5
    for c in cols:
        cw = c["w"]
        ax.add_patch(FancyBboxPatch((x_cur, 1.0), cw, 34.8, boxstyle="round,pad=0.2,rounding_size=0.8",
                                    fc=c["soft"], ec=c["ec"], lw=0.85))
        ax.add_patch(FancyBboxPatch((x_cur + 0.15, 30.3), cw - 0.3, 5.3, boxstyle="round,pad=0.1,rounding_size=0.65",
                                    fc=c["color"], ec="none"))
        ax.text(x_cur + cw/2, 33.7, c["title"], ha="center", va="center", fontproperties=fp(8.0, True), color="white")
        ax.text(x_cur + cw/2, 31.5, c["meta"], ha="center", va="center", fontproperties=fp(6.9), color="#FDEBD7")

        tot_h = sum(it[2] for it in c["items"])
        y_top = 29.4
        inner_gap = 0.7
        usable_h = 27.6 - inner_gap * (len(c["items"]) - 1)
        for idx, (label, code, hrs) in enumerate(c["items"]):
            bh = usable_h * (hrs / tot_h)
            yb = y_top - bh
            ax.add_patch(FancyBboxPatch((x_cur + 0.9, yb), cw - 1.8, bh,
                                        boxstyle="round,pad=0.1,rounding_size=0.4",
                                        fc="white", ec=c["ec"], lw=0.55))
            ax.add_patch(mpatches.Rectangle((x_cur + 0.95, yb + 0.35), 0.65, bh - 0.7, fc=c["color"], ec="none", alpha=0.85))
            ymid = yb + bh / 2
            ax.text(x_cur + 2.2, ymid, label, ha="left", va="center", fontproperties=fp(7.1, idx >= 3), color=INK)
            ax.text(x_cur + cw - 1.4, ymid, code, ha="right", va="center", fontproperties=fp(6.2), color=GRAY_DARK)
            y_top = yb - inner_gap

        x_cur += cw + gap

    save(fig, "wbs-treemap.pdf")


# =====================================================================
# 6. Member Hours Stacked Bar + Share Donut (Ch4 §4.1.2)
# =====================================================================
def make_member_hours():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.5, 2.72), gridspec_kw={"width_ratios": [1.45, 1.0]})
    fig.subplots_adjust(wspace=0.18)

    members = ["仲禹潼\n(QA/地图)", "赵紫怡\n(PO/数据)", "范文丽\n(前端/看板)", "李承文\n(SM/后端)"]
    s1 = np.array([17.0, 21.5, 21.0, 23.0])
    s2 = np.array([14.0, 15.0, 19.0, 22.0])
    s3 = np.array([20.0, 19.5, 23.0, 23.0])
    tot = s1 + s2 + s3
    y = np.arange(len(members))
    h = 0.50

    # ZhiWei monochrome-anchored TianDa Blue ramp: Ink Charcoal + TianDa Blue + Soft Steel Blue
    ax1.barh(y, s1, height=h, color=SLATE, label="Sprint 1 (82.5 h)")
    ax1.barh(y, s2, left=s1, height=h, color=SAGE, label="Sprint 2 (70.0 h)")
    ax1.barh(y, s3, left=s1+s2, height=h, color=BLUE, label="Sprint 3 (85.5 h)")

    ax1.axvline(59.5, color=GRAY_DARK, linestyle="--", linewidth=0.95, zorder=5)
    ax1.text(60.4, 3.48, "均值 59.5 h", fontproperties=fp(7.3), color=GRAY_DARK, va="center")

    for i in range(len(members)):
        ax1.text(s1[i]/2, y[i], f"{s1[i]:.1f}", ha="center", va="center", color="white", fontproperties=fp(7.3, True))
        ax1.text(s1[i]+s2[i]/2, y[i], f"{s2[i]:.1f}", ha="center", va="center", color="white", fontproperties=fp(7.3, True))
        ax1.text(s1[i]+s2[i]+s3[i]/2, y[i], f"{s3[i]:.1f}", ha="center", va="center", color=INK, fontproperties=fp(7.3, True))
        ax1.text(tot[i]+1.3, y[i], f"{tot[i]:.1f} h", ha="left", va="center", color=INK, fontproperties=fp(7.9, True),
                 bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.92), zorder=6)

    ax1.set_yticks(y)
    ax1.set_yticklabels(members, fontproperties=fp(8.0))
    ax1.set_xlim(0, 82)
    ax1.set_ylim(-0.55, 3.78)
    ax1.set_xlabel("实际投入工时 (h)", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax1, grid_axis="x")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.24), ncol=3, frameon=False, prop=fp(7.5), handlelength=1.1)
    ax1.set_title("(a) 四位成员三轮迭代工时堆叠分布", fontproperties=fp(8.8, True), pad=5)

    vals = [68.0, 63.0, 56.0, 51.0]
    names = ["李承文\n28.6%", "范文丽\n26.5%", "赵紫怡\n23.5%", "仲禹潼\n21.4%"]
    cols = [BLUE, SLATE, SAGE, GRAY_MID]
    wedges, _ = ax2.pie(vals, radius=0.95, startangle=90, counterclock=False, colors=cols,
                        wedgeprops=dict(width=0.33, edgecolor="white", linewidth=1.5))
    ax2.text(0, 0.08, "238.0 h", ha="center", va="center", fontproperties=fp(11.0, True), color=INK)
    ax2.text(0, -0.15, "全周期总工时", ha="center", va="center", fontproperties=fp(7.2), color=GRAY_DARK)

    for w, lbl in zip(wedges, names):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        x0, y0 = 0.97 * math.cos(ang), 0.97 * math.sin(ang)
        x1, y1 = 1.24 * math.cos(ang), 1.24 * math.sin(ang)
        ha = "left" if math.cos(ang) >= 0 else "right"
        ax2.plot([x0, x1 * 0.94], [y0, y1 * 0.94], color=GRAY_MID, lw=0.65)
        ax2.text(x1, y1, lbl, ha=ha, va="center", fontproperties=fp(7.6), color=INK)

    ax2.set_xlim(-1.65, 1.65)
    ax2.set_ylim(-1.35, 1.35)
    ax2.set_aspect("equal")
    ax2.set_title("(b) 团队工时占比结构", fontproperties=fp(8.8, True), pad=5)

    save(fig, "member-hours-chart.pdf")


# =====================================================================
# 7. Overall 118 Story-Point Burndown (Ch4 §4.1.4 — Paper-Grade!)
# Pure white canvas, crisp dotted phase dividers, ZERO rainbow stripes
# =====================================================================
def make_story_burndown():
    fig, ax = plt.subplots(figsize=(4.95, 2.75))
    days = np.arange(1, 20)
    pts = np.array([118,115,108,104,96,88,76,68,60,54,45,36,30,22,12,6,3,1,0], dtype=float)
    ideal = np.linspace(118, 0, 19)

    # Clean vertical dotted phase boundaries (ZhiWei style, NO pastel stripes!)
    for xv in [7.5, 12.5]:
        ax.axvline(xv, color=GRAY_LIGHT, linestyle=":", linewidth=0.95, zorder=1)
    ax.text(4.1, 125.5, "Sprint 1 (42 点)", ha="center", fontproperties=fp(7.4, True), color=GRAY_DARK)
    ax.text(10.0, 125.5, "Sprint 2 (40 点)", ha="center", fontproperties=fp(7.4, True), color=GRAY_DARK)
    ax.text(15.8, 125.5, "Sprint 3 (36 点)", ha="center", fontproperties=fp(7.4, True), color=GRAY_DARK)

    # Subtle monochrome cool variance ribbon
    ax.fill_between(days, ideal, pts, color=BLUE_PALE, alpha=0.55, zorder=1)

    ax.plot(days, ideal, linestyle="--", color=GRAY_MID, linewidth=1.1, label="理想燃尽基准线", zorder=2)
    ax.plot(days, pts, color=BLUE, linewidth=1.5, marker="o", markersize=3.6,
            markerfacecolor=BLUE, markeredgecolor="white", markeredgewidth=0.45,
            label="实际剩余故事点", zorder=4)

    # Milestones as crisp solid Ink Black diamonds with unboxed plain-text annotations
    milestones = [
        (7, 76, "M2: 76 点", (9.2, 91)),
        (12, 36, "S2 末: 36 点", (9.3, 21)),
        (15, 12, "M3 封板: 12 点", (16.4, 41)),
        (19, 0, "M4: 0", (18.2, 16)),
    ]
    for d, v, lbl, txtpos in milestones:
        ax.plot([d], [v], marker="D", markersize=4.8, color=INK,
                markeredgecolor="white", markeredgewidth=0.5, zorder=6)
        ax.annotate(lbl, xy=(d, v), xytext=txtpos, fontproperties=fp(7.3, True), color=INK, ha="center",
                    arrowprops=dict(arrowstyle="-", color=GRAY_MID, lw=0.65, shrinkA=2, shrinkB=5), zorder=6)

    ax.set_xticks(range(1, 20, 2))
    ax.set_xlim(0.6, 19.6)
    ax.set_ylim(-5, 134)
    ax.set_xlabel("日期（11 月）", fontproperties=fp(8.0), color=GRAY_DARK)
    ax.set_ylabel("剩余故事点", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax, grid_axis="both")
    ax.legend(loc="upper right", bbox_to_anchor=(0.99, 0.90), frameon=False, prop=fp(7.5), handlelength=1.8)
    save(fig, "story-burndown-chart.pdf")


# =====================================================================
# 8. EVM Two-Panel Scientific Dashboard (Ch4 §4.1.5 — ZhiWei Paper Style!)
# =====================================================================
def make_evm_dashboard():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.55, 2.72), gridspec_kw={"width_ratios": [1.22, 1.0]})
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Cumulative PV / EV / AC — 3 crystal-clear academic series
    x = np.array([0, 1, 2, 3])
    labels = ["11.1 启动", "Sprint 1 末", "Sprint 2 末", "Sprint 3 末"]
    pv = np.array([0, 80.0, 148.0, 230.0])
    ev = np.array([0, 81.9, 159.8, 230.0])
    ac = np.array([0, 82.5, 152.5, 238.0])

    ax1.plot(x, pv, linestyle="--", color=GRAY_MID, lw=1.15, marker="o", ms=3.8,
             mfc="white", mec=GRAY_MID, mew=1.0, label="PV 计划值", zorder=2)
    ax1.plot(x, ev, color=BLUE, lw=1.55, marker="o", ms=4.5,
             mfc=BLUE, mec="white", mew=0.5, label="EV 挣值", zorder=4)
    ax1.plot(x, ac, color=INK, lw=1.55, marker="s", ms=4.1,
             mfc=INK, mec="white", mew=0.5, label="AC 实际成本", zorder=3)

    # Direct clean unboxed annotations (ZERO speech-bubble borders!)
    ax1.annotate("SV = +11.8 h", xy=(2, 159.8), xytext=(2.25, 102),
                 fontproperties=fp(7.5, True), color=BLUE, ha="center",
                 arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.75, shrinkA=2, shrinkB=5))
    ax1.annotate("VAC = -8.0 h", xy=(3, 238.0), xytext=(2.10, 240),
                 fontproperties=fp(7.5, True), color=INK, ha="center",
                 arrowprops=dict(arrowstyle="-", color=INK, lw=0.75, shrinkA=2, shrinkB=5))

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontproperties=fp(7.9))
    ax1.set_ylim(-6, 274)
    ax1.set_xlim(-0.12, 3.24)
    ax1.set_ylabel("累计工时 (h)", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax1, grid_axis="both")
    ax1.legend(loc="upper left", frameon=False, prop=fp(7.4), handlelength=1.8)
    ax1.set_title("(a) PV / EV / AC 累计曲线与关键偏差", fontproperties=fp(8.8, True), pad=5)

    # Panel (b): SPI (TianDa Blue circle) vs CPI (Ink Black square) around 1.00
    cps = np.array([0, 1, 2])
    cp_lbl = ["Sprint 1 末", "Sprint 2 末", "Sprint 3 末"]
    spi = np.array([1.02, 1.08, 1.00])
    cpi = np.array([0.99, 1.05, 0.97])

    ax2.axhspan(0.95, 1.05, color=GRAY_BAND, zorder=0)
    ax2.axhline(1.00, color=GRAY_DARK, linestyle="--", linewidth=0.9, zorder=1)
    ax2.text(2.48, 1.052, "受控带 [0.95, 1.05]", ha="right", va="bottom", fontproperties=fp(6.8), color=GRAY_DARK)

    off = 0.13
    for i in range(3):
        ax2.plot([cps[i]-off, cps[i]-off], [1.0, spi[i]], color=BLUE, lw=1.55, zorder=3)
        ax2.plot([cps[i]-off], [spi[i]], marker="o", ms=5.0, color=BLUE,
                 mfc=BLUE, mec="white", mew=0.45, zorder=4, label="SPI 进度绩效" if i == 0 else None)
        dy_s = 0.008 if spi[i] >= 1.0 else -0.011
        ax2.text(cps[i]-off, spi[i]+dy_s, f"{spi[i]:.2f}", ha="center",
                 va="bottom" if spi[i] >= 1.0 else "top", fontproperties=fp(7.5, True), color=BLUE)

        ax2.plot([cps[i]+off, cps[i]+off], [1.0, cpi[i]], color=SLATE, lw=1.55, zorder=3)
        ax2.plot([cps[i]+off], [cpi[i]], marker="s", ms=4.5, color=SLATE,
                 mfc=SLATE, mec="white", mew=0.45, zorder=4, label="CPI 成本绩效" if i == 0 else None)
        dy_c = 0.008 if cpi[i] >= 1.0 else -0.009
        ax2.text(cps[i]+off, cpi[i]+dy_c, f"{cpi[i]:.2f}", ha="center",
                 va="bottom" if cpi[i] >= 1.0 else "top", fontproperties=fp(7.5, True), color=SLATE)

    ax2.set_xticks(cps)
    ax2.set_xticklabels(cp_lbl, fontproperties=fp(7.9))
    ax2.set_xlim(-0.48, 2.55)
    ax2.set_ylim(0.92, 1.125)
    ax2.set_ylabel("绩效指数（>1.00 优于计划）", fontproperties=fp(8.0), color=GRAY_DARK)
    style_axes(ax2, grid_axis="y")
    ax2.legend(loc="lower left", frameon=False, prop=fp(7.4), handlelength=1.4)
    ax2.set_title("(b) 进度绩效 SPI 与成本绩效 CPI 偏离度", fontproperties=fp(8.8, True), pad=5)

    save(fig, "evm-dashboard.pdf")


# =====================================================================
# 9. Risk Exposure Contour Plane (Ch4 §4.2.1 — Clean Scientific Contours!)
# Pure monochrome cool-gray iso-RE contours + unboxed academic labels
# =====================================================================
def make_risk_quadrant():
    fig, ax = plt.subplots(figsize=(7.2, 3.25))

    C_grid, P_grid = np.meshgrid(np.linspace(0.5, 3.55, 220), np.linspace(0.05, 0.92, 180))
    RE_grid = P_grid * C_grid
    # Whisper-clean monochromatic white -> pale cool gray (NO yellow/brown heatmap smudge!)
    cmap = LinearSegmentedColormap.from_list("re_mono", ["#FFFFFF", "#FFF9F2", "#FEF2E2", "#FBE4C8"])
    ax.imshow(RE_grid, origin="lower", extent=[0.5, 3.55, 0.05, 0.92], aspect="auto", cmap=cmap, alpha=0.85, zorder=0)

    cs = ax.contour(C_grid, P_grid, RE_grid, levels=[0.5, 1.0, 1.5, 2.0],
                    colors=[GRAY_LIGHT, GRAY_MID, BLUE_MID, INK], linewidths=[0.75, 0.85, 0.9, 1.0],
                    linestyles="--", zorder=1)
    ax.clabel(cs, fmt="RE=%.1f", inline=True, fontsize=7.1, inline_spacing=4)

    for xv in [1.5, 2.5]:
        ax.axvline(xv, color="white", lw=1.1, zorder=1)
    for yv in [0.25, 0.55]:
        ax.axhline(yv, color="white", lw=1.1, zorder=1)

    groups = [
        {"C": 3.0, "P": 0.70, "n": 1, "col": "#B83B28",
         "title": "R001 · 接口与状态", "ids": "RE = 2.1（第一优先）", "dx": -0.18, "dy": 0.135, "ha": "right"},
        {"C": 2.0, "P": 0.70, "n": 2, "col": BLUE,
         "title": "R005, R009 · 模型/合并", "ids": "RE = 1.4（持续监控）", "dx": -0.22, "dy": 0.0, "ha": "right"},
        {"C": 3.0, "P": 0.40, "n": 6, "col": SLATE,
         "title": "R002–004, 007, 010–011", "ids": "RE = 1.2（交易并发防线）", "dx": -0.02, "dy": -0.22, "ha": "center"},
        {"C": 2.0, "P": 0.40, "n": 3, "col": SAGE,
         "title": "R006, R008, R012", "ids": "RE = 0.8（降级兜底）", "dx": -0.10, "dy": -0.22, "ha": "center"},
    ]

    for g in groups:
        sz = 240 + g["n"] * 120
        ax.scatter([g["C"]], [g["P"]], s=sz, color=g["col"], alpha=0.92, edgecolors="white", linewidths=1.5, zorder=4)
        ax.text(g["C"], g["P"], f"{g['n']} 项", ha="center", va="center",
                fontproperties=fp(8.0, True), color="white", zorder=5)
        ax.annotate(
            f"{g['title']}\n{g['ids']}",
            xy=(g["C"], g["P"]),
            xytext=(g["C"] + g["dx"], g["P"] + g["dy"]),
            ha=g["ha"], va="center", fontproperties=fp(7.5), color=INK,
            bbox=dict(fc="#FFFBF6", ec="none", pad=1.2, alpha=0.86),
            arrowprops=dict(arrowstyle="-", color=GRAY_MID, lw=0.75, shrinkA=3, shrinkB=13),
            zorder=6,
        )

    ax.text(0.98, 0.14, "低风险区（无登记）", ha="center", va="center", fontproperties=fp(7.4), color=GRAY_MID)

    ax.set_xticks([1.0, 2.0, 3.0])
    ax.set_xticklabels(["低影响 (C=1)", "中影响 (C=2)", "高影响 (C=3)"], fontproperties=fp(8.2, True), color=INK)
    ax.set_yticks([0.15, 0.40, 0.70])
    ax.set_yticklabels(["低概率\n(P=0.15)", "中概率\n(P=0.40)", "高概率\n(P=0.70)"], fontproperties=fp(8.0, True), color=INK)
    ax.set_xlim(0.5, 3.52)
    ax.set_ylim(0.05, 0.92)
    ax.set_xlabel("影响程度 C（圆面积对应象限风险条目数）", fontproperties=fp(8.0), color=GRAY_DARK, labelpad=5)
    ax.set_ylabel("发生概率 P", fontproperties=fp(8.0), color=GRAY_DARK)
    for sp in ax.spines.values():
        sp.set_color(CHARCOAL)
        sp.set_linewidth(0.75)
    ax.tick_params(length=0)
    save(fig, "risk-quadrant.pdf")


# =====================================================================
# 10. Codebase LOC Composition (Ch4 §4.3.1 — Monochrome-Anchored)
# =====================================================================
def make_loc_composition():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.1, 3.05), gridspec_kw={"width_ratios": [1.18, 1.15]})
    fig.subplots_adjust(wspace=0.44)

    inner_vals = [34860, 5941]
    inner_cols = [BLUE, SLATE]
    outer_vals = [18628, 11796, 1857, 1330, 1249, 4172, 1769]
    outer_cols = ["#B55609", "#D9730D", "#EB9234", "#F4B46A", "#F9D2A2", SLATE, SLATE_MID]

    w_out, _ = ax1.pie(outer_vals, radius=1.02, startangle=90, counterclock=False,
                       colors=outer_cols, wedgeprops=dict(width=0.26, edgecolor="white", lw=1.15))
    w_in, _ = ax1.pie(inner_vals, radius=0.74, startangle=90, counterclock=False,
                      colors=inner_cols, wedgeprops=dict(width=0.26, edgecolor="white", lw=1.4))

    ax1.text(0, 0.08, "40.8 KLOC", ha="center", va="center", fontproperties=fp(9.0, True), color=INK)
    ax1.text(0, -0.14, "447 个文件", ha="center", va="center", fontproperties=fp(6.6), color=GRAY_DARK)

    for w, lbl in zip(w_in, ["生产代码\n85.4%", "测试\n14.6%"]):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        r = 0.61
        ax1.text(r * math.cos(ang), r * math.sin(ang), lbl,
                 ha="center", va="center", fontproperties=fp(5.5, True), color="white", linespacing=1.02)

    annots = [
        (0, "Vue 组件\n45.7%", (1.16, 0.35), "left"),
        (1, "后端 Java\n28.9%", (-0.28, -1.24), "center"),
        (2, "JS/SQL/XML\n共 11.0%", (-1.18, -0.18), "right"),
        (5, "后端测试 10.2%", (-1.08, 0.72), "right"),
        (6, "前端测试 4.3%", (-0.36, 1.24), "right"),
    ]
    for idx, txt, (tx, ty), ha in annots:
        ang = math.radians(0.5 * (w_out[idx].theta1 + w_out[idx].theta2))
        x0, y0 = 1.03 * math.cos(ang), 1.03 * math.sin(ang)
        ax1.plot([x0, tx * 0.90 if ha != "center" else tx], [y0, ty * 0.92], color=GRAY_MID, lw=0.65)
        ax1.text(tx, ty, txt, ha=ha, va="center", fontproperties=fp(7.2), color=INK)

    ax1.set_xlim(-1.76, 1.72)
    ax1.set_ylim(-1.42, 1.42)
    ax1.set_aspect("equal")
    ax1.set_title("(a) 生产与测试代码双环占比（快照 6ddb219）", fontproperties=fp(8.8, True), pad=5)

    cats = ["MyBatis XML", "数据库 SQL", "前端测试 .mjs", "前端 JS 模块", "后端测试 Java", "后端 Java", "前端 Vue 组件"]
    locs = [1249, 1330, 1769, 1857, 4172, 11796, 18628]
    files = [14, 14, 28, 45, 55, 236, 55]
    is_test = [False, False, True, False, True, False, False]
    y = np.arange(len(cats))
    bar_cols = [SLATE if t else BLUE for t in is_test]

    ax2.barh(y, [v/1000 for v in locs], height=0.54, color=bar_cols, alpha=0.92)
    for i, (v, f) in enumerate(zip(locs, files)):
        ax2.text(v/1000 + 0.35, y[i], f"{v:,} 行 ({f} 文件)", ha="left", va="center",
                 fontproperties=fp(7.4, i >= 5), color=INK)

    ax2.set_yticks(y)
    ax2.set_yticklabels(cats, fontproperties=fp(7.9))
    ax2.set_xlim(0, 27.2)
    ax2.set_xlabel("非空代码规模 (KLOC)   [测产比 17.0%]", fontproperties=fp(7.9), color=GRAY_DARK)
    style_axes(ax2, grid_axis="x")
    p_prod = mpatches.Patch(color=BLUE, label="生产代码 (34.9 KLOC)")
    p_test = mpatches.Patch(color=SLATE, label="测试代码 (5.9 KLOC)")
    ax2.legend(handles=[p_prod, p_test], loc="lower right", frameon=False, prop=fp(7.3))
    ax2.set_title("(b) 七类代码模块规模与文件数分布", fontproperties=fp(8.8, True), pad=5)

    save(fig, "loc-composition.pdf")


# =====================================================================
# 11. Test Coverage Breakdown + Mini Donut (Ch5 §5.1.3)
# =====================================================================
def make_test_coverage():
    fig = plt.figure(figsize=(5.15, 3.30))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.62, 0.82], wspace=0.12)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])

    labels = [
        "后端 AI 熔断与高德地图",
        "后端骑手、管理与审核",
        "后端认证、权限与边界",
        "后端交易、定价与快照",
        "前端 AI 与商家看板逻辑",
        "前端下单、定位与主题",
        "前端导航与安全契约",
    ]
    counts = [74, 78, 82, 106, 49, 84, 102]
    colors = [BLUE, BLUE, BLUE, BLUE, SLATE, SLATE, SLATE]
    y = np.array([0, 1, 2, 3, 4.55, 5.55, 6.55])

    ax1.axhline(3.78, color=GRAY_LIGHT, linestyle="--", lw=0.8)
    ax1.text(119, 3.96, "前端 · 235 项", ha="right", va="bottom", fontproperties=fp(7.2, True), color=SLATE)
    ax1.text(119, 3.60, "后端 · 340 项", ha="right", va="top", fontproperties=fp(7.2, True), color=BLUE)

    ax1.barh(y, counts, height=0.48, color=colors, alpha=0.92)
    for yi, c, col in zip(y, counts, colors):
        ax1.text(c + 2.5, yi, f"{c}", ha="left", va="center", fontproperties=fp(7.8, True), color=col)

    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontproperties=fp(7.7))
    ax1.set_xlim(0, 122)
    ax1.set_ylim(-0.6, 7.2)
    ax1.set_xlabel("自动化用例数（全部通过）", fontproperties=fp(7.9), color=GRAY_DARK)
    style_axes(ax1, grid_axis="x")

    ax2.pie([340, 235], radius=0.92, startangle=90, counterclock=False,
            colors=[BLUE, SLATE], wedgeprops=dict(width=0.31, edgecolor="white", lw=1.5))
    ax2.text(0, 0.12, "575", ha="center", va="center", fontproperties=fp(12.5, True), color=INK)
    ax2.text(0, -0.15, "100% 通过", ha="center", va="center", fontproperties=fp(7.1, True), color=SAGE)
    ax2.text(0, -1.24, "后端 340 (59.1%)\n53 个测试类", ha="center", va="top", fontproperties=fp(7.2, True), color=BLUE)
    ax2.text(0, 1.18, "前端 235 (40.9%)\n28 个测试文件", ha="center", va="bottom", fontproperties=fp(7.2, True), color=SLATE)
    ax2.set_xlim(-1.15, 1.15)
    ax2.set_ylim(-1.68, 1.62)
    ax2.set_aspect("equal")

    save(fig, "test-coverage-chart.pdf")


# =====================================================================
# 12. Daily Git Commit Cadence + Cumulative Curve (Ch3 §3.3.4)
# Pure white canvas, dotted Sprint boundaries, dual-axis cumulative trend
# =====================================================================
def make_git_daily():
    fig, ax = plt.subplots(figsize=(6.85, 2.30))
    days_active = [1, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16]
    counts      = [1, 60, 5, 21, 13, 35, 20, 14, 19, 25, 15, 28, 9]
    bar_cols = [SLATE if d <= 7 else (SAGE if d <= 12 else BLUE) for d in days_active]

    # Clean vertical dotted Sprint boundaries (NO pastel background stripes!)
    for xv in [7.5, 12.5, 19.5]:
        ax.axvline(xv, color=GRAY_LIGHT, linestyle=":", linewidth=0.95, zorder=1)
    ax.text(4.0, 69.5, "Sprint 1 (135 次)", ha="center", fontproperties=fp(7.3, True), color=SLATE)
    ax.text(10.0, 69.5, "Sprint 2 (78 次)", ha="center", fontproperties=fp(7.3, True), color=SAGE)
    ax.text(16.0, 69.5, "Sprint 3 (52 次)", ha="center", fontproperties=fp(7.3, True), color=BLUE)
    ax.text(23.6, 33, "11.17–11.27\n回归验证与\n报告归档", ha="center", va="center",
            fontproperties=fp(7.1), color=GRAY_MID)

    ax.bar(days_active, counts, width=0.62, color=bar_cols, alpha=0.92, zorder=3)
    for d, c in zip(days_active, counts):
        ax.text(d, c + 1.6, str(c), ha="center", va="bottom", fontproperties=fp(7.0, c >= 25), color=INK,
                bbox=dict(fc="white", ec="none", pad=0.35, alpha=0.88), zorder=5)

    ax.set_xticks(range(1, 28, 2))
    ax.set_xlim(0.2, 27.6)
    ax.set_ylim(0, 76)
    ax.set_xlabel("日期（2026 年 11 月，合计 265 次提交）", fontproperties=fp(7.9), color=GRAY_DARK)
    ax.set_ylabel("单日提交次数", fontproperties=fp(7.9), color=GRAY_DARK)
    style_axes(ax, grid_axis="y")

    # Subtle cumulative curve on clean right spine (classic MSR/SE paper cadence plot!)
    ax_r = ax.twinx()
    cum_days = np.arange(1, 20)
    day_map = dict(zip(days_active, counts))
    cum_vals = np.cumsum([day_map.get(int(d), 0) for d in cum_days])
    ax_r.plot(cum_days, cum_vals, color=GRAY_DARK, linestyle="--", linewidth=1.1,
              marker="o", markersize=2.6, markerfacecolor="white", markeredgewidth=0.85,
              label="累计提交", zorder=4)
    ax_r.text(19.3, 265, "累计 265", ha="left", va="center", fontproperties=fp(7.0, True), color=GRAY_DARK)
    ax_r.set_ylim(0, 315)
    ax_r.set_yticks([0, 100, 200, 265])
    ax_r.set_ylabel("累计提交次数", fontproperties=fp(7.8), color=GRAY_DARK)
    ax_r.spines["top"].set_visible(False)
    ax_r.spines["left"].set_visible(False)
    ax_r.spines["right"].set_color(GRAY_MID)
    ax_r.spines["right"].set_linewidth(0.65)
    ax_r.tick_params(direction="out", length=2.8, width=0.65, labelsize=7.6, colors=GRAY_DARK)
    for lbl in ax_r.get_yticklabels():
        lbl.set_fontproperties(fp(7.6))

    save(fig, "git-daily.pdf", out_dir=os.path.join(ROOT, "figures", "report"))


if __name__ == "__main__":
    make_backlog_donut()
    make_all_sprint_burndowns()
    make_wbs_treemap()
    make_member_hours()
    make_story_burndown()
    make_evm_dashboard()
    make_risk_quadrant()
    make_loc_composition()
    make_test_coverage()
    make_git_daily()
    print("ALL 12 PAPER-GRADE VECTOR CHARTS GENERATED SUCCESSFULLY!")
