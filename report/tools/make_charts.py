#!/usr/bin/env python3
"""
Generate publication-grade vector PDF charts for the SE1 course design report.
Design philosophy inspired by Zhiwei's zwstyle.py:
- TianDa Blue (#00558C) as primary accent + muted teal, amber, slate, rose
- Embedded FandolHei TrueType glyphs (pdf.fonttype=42) for 100% typographic harmony
- Clean spines, subtle grids, direct annotations, zero visual clutter
"""
import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle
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

# Unified Dual-Tone Academic Palette (One Cool + One Warm: TianDa Blue #00558C + Academic Bronze/Ochre #B87333)
# Poised, warm, editorial clarity without rainbow clutter!
BLUE       = "#00558C"   # Primary cool signature (TianDa Blue)
BLUE_MID   = "#3B78A8"   # Secondary cool steel blue
BLUE_LIGHT = "#7FAAC9"   # Tertiary cool ice blue
BLUE_SOFT  = "#EBF3F9"   # Pale cool surface tint
TEAL       = "#3B78A8"   # Steel blue (second cool tier)
TEAL_MID   = "#6C9CC2"
TEAL_SOFT  = "#EEF4F9"
AMBER      = "#B87333"   # Secondary warm signature (Academic Bronze / Muted Ochre)
AMBER_MID  = "#D49B63"   # Soft warm sand-ochre
AMBER_SOFT = "#FAF3EB"   # Pale warm parchment tint
ROSE       = "#A25B24"   # Deep burnt ochre (high-emphasis warm accent)
ROSE_SOFT  = "#F8ECE0"
PURPLE     = "#D49B63"   # Soft warm sand
PURPLE_MID = "#E3BC93"
SLATE      = "#334155"
INK        = "#1B2430"
MUTED      = "#556475"
GRID       = "#E5EBF0"
BG_LIGHT   = "#F7F9FB"

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": FP_REG.get_name(),
    "axes.unicode_minus": False,
    "axes.edgecolor": "#7E8E9E",
    "axes.linewidth": 0.75,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

def fp(size=9, bold=False):
    p = FontProperties(fname=F_BOLD_PATH if bold else F_REG_PATH, size=size)
    return p

def style_axes(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#8A9AA9")
    ax.spines["bottom"].set_color("#8A9AA9")
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.6, linestyle="-", zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=3, width=0.7, labelsize=8.5, colors=MUTED)
    for lbl in ax.get_xticklabels() + ax.get_yticklabels():
        lbl.set_fontproperties(fp(8.5))

def save(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, format="pdf", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print(f"Saved {name}")

# =====================================================================
# 1. Backlog Nested Dual-Ring Donut + Sprint Distribution (Ch2 §2.2.2)
# =====================================================================
def make_backlog_donut():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.9, 3.15), gridspec_kw={"width_ratios": [1.30, 1.0]})
    fig.subplots_adjust(wspace=0.22)

    # Inner ring: MoSCoW P0 / P1 / P2 (total 113 pts, 22 stories)
    inner_vals = [78, 30, 5]
    inner_colors = [BLUE, BLUE_MID, AMBER]
    # Outer ring: 8 domain slices matching P0(39+15+14+10=78), P1(16+9+5=30), P2(5)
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
        "#16649B", "#347DB0", "#5B9BC6", "#87B9DB",
        "#C38246", "#D49B63", "#E3B88C",
        "#9C5E26",
    ]

    # Draw outer ring
    wedges_out, _ = ax1.pie(
        outer_vals, radius=1.02, startangle=90, counterclock=False,
        colors=outer_colors, wedgeprops=dict(width=0.27, edgecolor="white", linewidth=1.3)
    )
    # Draw inner ring
    wedges_in, _ = ax1.pie(
        inner_vals, radius=0.73, startangle=90, counterclock=False,
        colors=inner_colors, wedgeprops=dict(width=0.29, edgecolor="white", linewidth=1.5)
    )

    # Center KPI callout
    ax1.text(0, 0.08, "113 点", ha="center", va="center", fontproperties=fp(12.5, True), color=BLUE)
    ax1.text(0, -0.13, "22 项用户故事", ha="center", va="center", fontproperties=fp(7.5), color=MUTED)

    # Inner ring labels positioned cleanly at r=0.585
    for w, txt, col in zip(wedges_in, ["P0\n69.0%", "P1\n26.5%", "P2"], ["white", "white", "white"]):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        r = 0.585
        ax1.text(r * math.cos(ang), r * math.sin(ang), txt,
                 ha="center", va="center", fontproperties=fp(6.8, True), color=col, linespacing=1.05)

    # Outer callout labels with clean non-overlapping leader lines
    manual_offsets = [
        (1.20, 0.44, "left"),    # 顾客点餐 39
        (1.20, -0.44, "left"),   # 商家履约 15
        (0.70, -1.16, "left"),   # 骑手配送 14
        (-0.24, -1.22, "right"), # 平台治理 10
        (-1.22, -0.46, "right"), # 资产优惠 16
        (-1.22, 0.28, "right"),  # 数据看板 9
        (-1.06, 0.88, "right"),  # AI 问答 5
        (-0.48, 1.24, "right"),  # 识菜/语音 5
    ]
    for w, lbl, (tx, ty, ha) in zip(wedges_out, outer_labels, manual_offsets):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        x0, y0 = 1.03 * math.cos(ang), 1.03 * math.sin(ang)
        x1, y1 = 1.11 * math.cos(ang), 1.11 * math.sin(ang)
        ax1.plot([x0, x1, tx * 0.95], [y0, y1, ty],
                 color="#94A3B8", lw=0.7, clip_on=False)
        ax1.text(tx, ty, lbl, ha=ha, va="center", fontproperties=fp(7.3), color=INK, linespacing=1.12)

    ax1.set_xlim(-1.90, 1.98)
    ax1.set_ylim(-1.42, 1.44)
    ax1.set_aspect("equal")
    ax1.set_title("(a) 需求优先级（内环）与业务域（外环）双环构成", fontproperties=fp(8.8, True), color=INK, pad=6)

    # Right panel: Sprint delivery cadence & priority structure (118 process baseline pts)
    sprints = ["Sprint 3\n治理与 AI", "Sprint 2\n履约与资产", "Sprint 1\n核心下单"]
    y = np.arange(len(sprints))
    # Exact process baseline per Ch4: S1=42 (all P0), S2=40 (P0=26, P1=14), S3=36 (P0=10, P1=17, P2=9) -> total P0=78, P1=31, P2=9 = 118
    p0 = np.array([10, 26, 42])
    p1 = np.array([17, 14, 0])
    p2 = np.array([9, 0, 0])
    h = 0.46
    ax2.barh(y, p0, height=h, color=BLUE, label="P0 必选 (78 点)")
    ax2.barh(y, p1, left=p0, height=h, color="#568DB5", label="P1 应选 (31 点)")
    ax2.barh(y, p2, left=p0+p1, height=h, color=AMBER, label="P2 可选 (9 点)")

    totals = p0 + p1 + p2
    days = ["7 天", "5 天", "7 天"]
    for i in range(len(y)):
        if p0[i] >= 10:
            ax2.text(p0[i]/2, y[i], f"{p0[i]}", ha="center", va="center", color="white", fontproperties=fp(8, True))
        if p1[i] >= 10:
            ax2.text(p0[i] + p1[i]/2, y[i], f"{p1[i]}", ha="center", va="center", color="white", fontproperties=fp(8, True))
        if p2[i] >= 6:
            ax2.text(p0[i] + p1[i] + p2[i]/2, y[i], f"{p2[i]}", ha="center", va="center", color="white", fontproperties=fp(8, True))
        ax2.text(totals[i] + 1.2, y[i], f"{totals[i]} 点 · {days[i]}", ha="left", va="center",
                 color=INK, fontproperties=fp(8, True))

    ax2.set_yticks(y)
    ax2.set_yticklabels(sprints, fontproperties=fp(8.4))
    ax2.set_xlim(0, 56)
    ax2.set_xlabel("过程基线故事点（合计 118 点，交付率 100%）", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax2, grid_axis="x")
    ax2.legend(loc="upper center", bbox_to_anchor=(0.48, -0.22), ncol=3, frameon=False,
               prop=fp(7.6), handlelength=1.1, columnspacing=0.9)
    ax2.set_title("(b) 三轮 Sprint 优先级收敛节奏", fontproperties=fp(9, True), color=INK, pad=6)

    save(fig, "backlog-donut.pdf")

# =====================================================================
# 2-4. Sprint 1 / 2 / 3 Shaded Burndown Charts (Ch3)
# =====================================================================
def make_sprint_burndown(name, dates, actual, total_h, color, callout):
    fig, ax = plt.subplots(figsize=(4.15, 2.55))
    x = np.arange(len(dates))
    ideal = np.linspace(total_h, 0, len(dates))
    actual = np.array(actual, dtype=float)

    # Shaded variance bands: above ideal (warm bronze = slower), below ideal (cool TianDa blue = faster)
    ax.fill_between(x, ideal, actual, where=(actual >= ideal), interpolate=True,
                    color=AMBER, alpha=0.14, zorder=1)
    ax.fill_between(x, ideal, actual, where=(actual <= ideal), interpolate=True,
                    color=BLUE, alpha=0.11, zorder=1)

    ax.plot(x, ideal, linestyle="--", color="#8A9AA9", linewidth=1.1, label="理想基准线", zorder=2)
    ax.plot(x, actual, color=color, linewidth=1.8, marker="o", markersize=4.6,
            markerfacecolor="white", markeredgewidth=1.4, label="实际剩余工时", zorder=4)

    # Direct numeric labels for key points
    for xi, yi in zip(x, actual):
        if xi == 0:
            ax.text(xi + 0.08, yi + total_h * 0.035, f"{int(yi)}", fontproperties=fp(7.5, True), color=color, ha="left")
        elif xi == len(x) - 1:
            ax.text(xi, yi + total_h * 0.05, "0", fontproperties=fp(7.5, True), color=color, ha="center")
        elif xi == callout["idx"]:
            ax.scatter([xi], [yi], color=color, s=28, zorder=5)
            ax.annotate(
                callout["text"], xy=(xi, yi), xytext=callout["xytext"],
                textcoords="data", ha=callout.get("ha", "left"), va="center",
                fontproperties=fp(7.3), color=INK,
                bbox=dict(boxstyle="round,pad=0.25", fc="#FFFDF8", ec=color, lw=0.7),
                arrowprops=dict(arrowstyle="->", color=color, lw=0.8, connectionstyle="arc3,rad=0.12")
            )
        else:
            offset = total_h * 0.055 if yi >= ideal[xi] else -total_h * 0.085
            ax.text(xi, yi + offset, f"{int(yi)}", fontproperties=fp(7.2), color=MUTED, ha="center")

    ax.set_xticks(x)
    ax.set_xticklabels(dates, fontproperties=fp(8))
    ax.set_ylim(-total_h * 0.04, total_h * 1.16)
    ax.set_xlim(-0.2, len(dates) - 0.65)
    ax.set_ylabel("剩余工时 (h)", fontproperties=fp(8.2), color=MUTED)
    ax.set_xlabel("日期（9 月）", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax, grid_axis="y")
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, framealpha=0.95, prop=fp(7.6))
    save(fig, name)

def make_all_sprint_burndowns():
    make_sprint_burndown(
        "burndown-s1.pdf",
        ["9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7"],
        [80, 70, 54, 45, 42, 22, 0], 80, BLUE,
        {"idx": 4, "text": "快照与自取修复 (42 h)", "xytext": (4.55, 59), "ha": "center"}
    )
    make_sprint_burndown(
        "burndown-s2.pdf",
        ["9.8", "9.9", "9.10", "9.11", "9.12"],
        [68, 54, 42, 20, 0], 68, TEAL,
        {"idx": 2, "text": "事务与样式隔离 (42 h)", "xytext": (2.40, 54), "ha": "center"}
    )
    make_sprint_burndown(
        "burndown-s3.pdf",
        ["9.13", "9.14", "9.15", "9.16", "9.17", "9.18", "9.19"],
        [82, 68, 48, 26, 14, 6, 0], 82, AMBER,
        {"idx": 2, "text": "M3 封板 (48 h)", "xytext": (3.45, 56), "ha": "center"}
    )

# =====================================================================
# 5. WBS Proportional Area Treemap (Ch4 §4.1.1 — replaces blurry PNG!)
# =====================================================================
def make_wbs_treemap():
    fig, ax = plt.subplots(figsize=(7.6, 3.25))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 44)
    ax.axis("off")

    # Top root header bar
    root_box = FancyBboxPatch((0.5, 37.5), 99.0, 5.8, boxstyle="round,pad=0.3,rounding_size=1.0",
                              fc=BLUE, ec="none")
    ax.add_patch(root_box)
    ax.text(2.5, 40.4, "三级工作分解面积图（WBS）", va="center", ha="left",
            fontproperties=fp(9.6, True), color="white")
    ax.text(97.5, 40.4, "基准 230 h · 实际 238 h (+3.48%) · 118 故事点 · 15 子模块",
            va="center", ha="right", fontproperties=fp(7.6), color="#DCEAF5")

    # 3 Sprint columns proportional to planned hours: 80 / 230 = 34.78%, 68 / 230 = 29.57%, 82 / 230 = 35.65%
    gap = 1.6
    avail_w = 99.0 - 2 * gap
    cols = [
        {
            "title": "WBS-1.0 基础设施与核心下单",
            "meta": "80 h (34.8%) · Sprint 1 · 42 点",
            "w": avail_w * (80 / 230.0),
            "color": BLUE, "soft": BLUE_SOFT,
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
            "color": TEAL, "soft": TEAL_SOFT,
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
            "color": AMBER, "soft": AMBER_SOFT,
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
        # Outer column container
        ax.add_patch(FancyBboxPatch((x_cur, 1.0), cw, 34.8, boxstyle="round,pad=0.2,rounding_size=0.9",
                                    fc=c["soft"], ec=c["color"], lw=0.9))
        # Column header strip
        ax.add_patch(FancyBboxPatch((x_cur + 0.15, 30.3), cw - 0.3, 5.3, boxstyle="round,pad=0.1,rounding_size=0.7",
                                    fc=c["color"], ec="none"))
        ax.text(x_cur + cw/2, 33.7, c["title"], ha="center", va="center", fontproperties=fp(8.2, True), color="white")
        ax.text(x_cur + cw/2, 31.5, c["meta"], ha="center", va="center", fontproperties=fp(7.0), color="#EEF5FA")

        # Proportional stacked blocks inside column (y from 1.7 to 29.5 -> height 27.8)
        tot_h = sum(it[2] for it in c["items"])
        y_top = 29.4
        inner_gap = 0.7
        usable_h = 27.6 - inner_gap * (len(c["items"]) - 1)
        for idx, (label, code, hrs) in enumerate(c["items"]):
            bh = usable_h * (hrs / tot_h)
            yb = y_top - bh
            ax.add_patch(FancyBboxPatch((x_cur + 0.9, yb), cw - 1.8, bh,
                                        boxstyle="round,pad=0.12,rounding_size=0.5",
                                        fc="white", ec=c["color"], lw=0.55, alpha=0.96))
            # Left color pill indicator
            ax.add_patch(mpatches.Rectangle((x_cur + 0.95, yb + 0.35), 0.7, bh - 0.7, fc=c["color"], ec="none", alpha=0.85))
            ymid = yb + bh / 2
            ax.text(x_cur + 2.2, ymid, label, ha="left", va="center", fontproperties=fp(7.2, idx >= 3), color=INK)
            ax.text(x_cur + cw - 1.4, ymid, code, ha="right", va="center", fontproperties=fp(6.3), color=MUTED)
            y_top = yb - inner_gap

        x_cur += cw + gap

    save(fig, "wbs-treemap.pdf")

# =====================================================================
# 6. Member Hours Stacked Bar + Share Donut (Ch4 §4.1.2)
# =====================================================================
def make_member_hours():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.5, 2.75), gridspec_kw={"width_ratios": [1.45, 1.0]})
    fig.subplots_adjust(wspace=0.18)

    members = ["仲禹潼\n(QA/地图)", "赵紫怡\n(PO/数据)", "范文丽\n(前端/看板)", "李承文\n(SM/后端)"]
    s1 = np.array([17.0, 21.5, 21.0, 23.0])
    s2 = np.array([14.0, 15.0, 19.0, 22.0])
    s3 = np.array([20.0, 19.5, 23.0, 23.0])
    tot = s1 + s2 + s3
    y = np.arange(len(members))
    h = 0.52

    ax1.barh(y, s1, height=h, color=BLUE, label="Sprint 1 (82.5 h)")
    ax1.barh(y, s2, left=s1, height=h, color="#4F89B4", label="Sprint 2 (70.0 h)")
    ax1.barh(y, s3, left=s1+s2, height=h, color=AMBER, label="Sprint 3 (85.5 h)")

    # Mean line = 59.5h (restrained warm bronze dashed reference)
    ax1.axvline(59.5, color=ROSE, linestyle="--", linewidth=1.0, zorder=5)
    ax1.text(59.8, 3.48, "均值 59.5 h", fontproperties=fp(7.4, True), color=ROSE, va="center")

    for i in range(len(members)):
        ax1.text(s1[i]/2, y[i], f"{s1[i]:.1f}", ha="center", va="center", color="white", fontproperties=fp(7.4, True))
        ax1.text(s1[i]+s2[i]/2, y[i], f"{s2[i]:.1f}", ha="center", va="center", color="white", fontproperties=fp(7.4, True))
        ax1.text(s1[i]+s2[i]+s3[i]/2, y[i], f"{s3[i]:.1f}", ha="center", va="center", color="white", fontproperties=fp(7.4, True))
        ax1.text(tot[i]+1.3, y[i], f"{tot[i]:.1f} h", ha="left", va="center", color=INK, fontproperties=fp(8.1, True),
                 bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.88), zorder=6)

    ax1.set_yticks(y)
    ax1.set_yticklabels(members, fontproperties=fp(8.2))
    ax1.set_xlim(0, 82)
    ax1.set_ylim(-0.55, 3.75)
    ax1.set_xlabel("实际投入工时 (h)", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax1, grid_axis="x")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.24), ncol=3, frameon=False, prop=fp(7.5), handlelength=1.1)
    ax1.set_title("(a) 四位成员三轮迭代工时堆叠分布", fontproperties=fp(8.8, True), pad=5)

    # Right: Member contribution donut
    vals = [68.0, 63.0, 56.0, 51.0]
    names = ["李承文\n28.6%", "范文丽\n26.5%", "赵紫怡\n23.5%", "仲禹潼\n21.4%"]
    cols = [BLUE, "#4C87B2", AMBER, "#D49B63"]
    wedges, _ = ax2.pie(vals, radius=0.95, startangle=90, counterclock=False, colors=cols,
                        wedgeprops=dict(width=0.34, edgecolor="white", linewidth=1.6))
    ax2.text(0, 0.08, "238.0 h", ha="center", va="center", fontproperties=fp(11.5, True), color=BLUE)
    ax2.text(0, -0.14, "全周期总工时", ha="center", va="center", fontproperties=fp(7.4), color=MUTED)

    for w, lbl in zip(wedges, names):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        x0, y0 = 0.97 * math.cos(ang), 0.97 * math.sin(ang)
        x1, y1 = 1.24 * math.cos(ang), 1.24 * math.sin(ang)
        ha = "left" if math.cos(ang) >= 0 else "right"
        ax2.plot([x0, x1 * 0.94], [y0, y1 * 0.94], color="#94A3B8", lw=0.7)
        ax2.text(x1, y1, lbl, ha=ha, va="center", fontproperties=fp(7.8, True), color=INK)

    ax2.set_xlim(-1.65, 1.65)
    ax2.set_ylim(-1.35, 1.35)
    ax2.set_aspect("equal")
    ax2.set_title("(b) 团队工时占比结构", fontproperties=fp(8.8, True), pad=5)

    save(fig, "member-hours-chart.pdf")

# =====================================================================
# 7. Overall 118 Story-Point Burndown with Sprint Bands (Ch4 §4.1.4)
# =====================================================================
def make_story_burndown():
    fig, ax = plt.subplots(figsize=(4.8, 2.75))
    days = np.arange(1, 20)
    pts = np.array([118,115,108,104,96,88,76,68,60,54,45,36,30,22,12,6,3,1,0], dtype=float)
    ideal = np.linspace(118, 0, 19)

    # Subtle Sprint vertical bands
    ax.axvspan(1, 7.5, color=BLUE, alpha=0.045, zorder=0)
    ax.axvspan(7.5, 12.5, color=TEAL, alpha=0.055, zorder=0)
    ax.axvspan(12.5, 19, color=AMBER, alpha=0.055, zorder=0)
    ax.text(4.2, 125, "Sprint 1 (42点)", ha="center", fontproperties=fp(7.4, True), color=BLUE)
    ax.text(10.0, 125, "Sprint 2 (40点)", ha="center", fontproperties=fp(7.4, True), color=TEAL)
    ax.text(15.8, 125, "Sprint 3 (36点)", ha="center", fontproperties=fp(7.4, True), color=AMBER)

    # Shaded deviation area
    ax.fill_between(days, ideal, pts, where=(pts >= ideal), interpolate=True, color=AMBER, alpha=0.14, zorder=1)
    ax.fill_between(days, ideal, pts, where=(pts <= ideal), interpolate=True, color=TEAL, alpha=0.16, zorder=1)

    ax.plot(days, ideal, linestyle="--", color="#8A9AA9", linewidth=1.05, label="理想燃尽基准线", zorder=2)
    ax.plot(days, pts, color=TEAL, linewidth=1.8, marker="o", markersize=3.8,
            markerfacecolor="white", markeredgewidth=1.2, label="实际剩余故事点", zorder=4)

    # Highlight milestones
    milestones = [
        (7, 76, "M2: 76 点", (8.8, 90)),
        (12, 36, "S2末: 36 点", (9.2, 20)),
        (15, 12, "M3封板: 12 点", (16.5, 42)),
        (19, 0, "M4: 0", (18.2, 16)),
    ]
    for d, v, lbl, txtpos in milestones:
        ax.scatter([d], [v], marker="D", s=26, color=BLUE if d in (7, 19) else AMBER, zorder=6)
        ax.annotate(lbl, xy=(d, v), xytext=txtpos, fontproperties=fp(7.2, True), color=INK, ha="center",
                    arrowprops=dict(arrowstyle="-", color="#94A3B8", lw=0.7))

    ax.set_xticks(range(1, 20, 2))
    ax.set_xlim(0.7, 19.5)
    ax.set_ylim(-5, 134)
    ax.set_xlabel("日期（9 月）", fontproperties=fp(8.2), color=MUTED)
    ax.set_ylabel("剩余故事点", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax, grid_axis="y")
    ax.legend(loc="upper right", bbox_to_anchor=(0.99, 0.89), frameon=True, facecolor="white",
              edgecolor=GRID, prop=fp(7.5))
    save(fig, "story-burndown-chart.pdf")

# =====================================================================
# 8. EVM Two-Panel Executive Dashboard (Ch4 §4.1.5)
# =====================================================================
def make_evm_dashboard():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.5, 2.75), gridspec_kw={"width_ratios": [1.22, 1.0]})
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Cumulative PV / EV / AC
    x = np.array([0, 1, 2, 3])
    labels = ["9.1 启动", "Sprint 1 末", "Sprint 2 末", "Sprint 3 末"]
    pv = np.array([0, 80.0, 148.0, 230.0])
    ev = np.array([0, 81.9, 159.8, 230.0])
    ac = np.array([0, 82.5, 152.5, 238.0])

    ax1.fill_between(x, pv, ev, color=TEAL, alpha=0.12, zorder=1)
    ax1.fill_between(x, ev, ac, where=(ac >= ev), interpolate=True, color=ROSE, alpha=0.14, zorder=1)

    ax1.plot(x, pv, linestyle="--", color="#7A8A9A", lw=1.2, marker="s", ms=4, label="PV 计划值", zorder=2)
    ax1.plot(x, ev, color=BLUE, lw=1.9, marker="o", ms=5, markerfacecolor="white", markeredgewidth=1.5, label="EV 挣值", zorder=4)
    ax1.plot(x, ac, color=AMBER, lw=1.9, marker="^", ms=5.2, label="AC 实际成本", zorder=3)

    ax1.annotate("SV +11.8 h", xy=(2, 159.8), xytext=(2.18, 96),
                 fontproperties=fp(7.6, True), color=BLUE, ha="center",
                 bbox=dict(boxstyle="round,pad=0.22", fc=BLUE_SOFT, ec=BLUE, lw=0.6),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.85))
    ax1.annotate("VAC -8.0 h", xy=(3, 238.0), xytext=(2.05, 236),
                 fontproperties=fp(7.6, True), color=AMBER, ha="center",
                 bbox=dict(boxstyle="round,pad=0.22", fc=AMBER_SOFT, ec=AMBER, lw=0.6),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=0.85))

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontproperties=fp(8))
    ax1.set_ylim(0, 276)
    ax1.set_xlim(-0.1, 3.24)
    ax1.set_ylabel("累计工时 (h)", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax1, grid_axis="y")
    ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID, prop=fp(7.4))
    ax1.set_title("(a) PV / EV / AC 累计曲线与偏差标注", fontproperties=fp(8.8, True), pad=5)

    # Panel (b): SPI & CPI Deviation Lollipop Chart around 1.00 baseline
    cps = np.array([0, 1, 2])
    cp_lbl = ["Sprint 1 末", "Sprint 2 末", "Sprint 3 末"]
    spi = np.array([1.02, 1.08, 1.00])
    cpi = np.array([0.99, 1.05, 0.97])

    ax2.axhspan(0.95, 1.05, color=TEAL, alpha=0.09, zorder=0)
    ax2.axhline(1.00, color=SLATE, linestyle="--", linewidth=1.0, zorder=1)
    ax2.text(0.50, 1.004, "基准 1.00", ha="center", va="bottom", fontproperties=fp(6.9), color=SLATE)
    ax2.text(-0.44, 1.053, "健康区间 [0.95, 1.05]", ha="left", va="bottom", fontproperties=fp(6.7), color=TEAL)

    off = 0.14
    for i in range(3):
        # SPI stem + dot
        ax2.plot([cps[i]-off, cps[i]-off], [1.0, spi[i]], color=BLUE, lw=2.2, zorder=3)
        ax2.scatter([cps[i]-off], [spi[i]], color=BLUE, s=46, zorder=4, label="SPI 进度绩效" if i==0 else None)
        dy_s = 0.008 if spi[i] >= 1.0 else -0.013
        ax2.text(cps[i]-off, spi[i]+dy_s, f"{spi[i]:.2f}", ha="center", va="bottom" if spi[i]>=1.0 else "top",
                 fontproperties=fp(7.8, True), color=BLUE)
        # CPI stem + dot
        ax2.plot([cps[i]+off, cps[i]+off], [1.0, cpi[i]], color=AMBER, lw=2.2, zorder=3)
        ax2.scatter([cps[i]+off], [cpi[i]], color=AMBER, marker="D", s=40, zorder=4, label="CPI 成本绩效" if i==0 else None)
        dy_c = 0.008 if cpi[i] >= 1.0 else -0.009
        ax2.text(cps[i]+off, cpi[i]+dy_c, f"{cpi[i]:.2f}", ha="center", va="bottom" if cpi[i]>=1.0 else "top",
                 fontproperties=fp(7.8, True), color=AMBER)

    ax2.set_xticks(cps)
    ax2.set_xticklabels(cp_lbl, fontproperties=fp(8))
    ax2.set_xlim(-0.5, 2.55)
    ax2.set_ylim(0.92, 1.125)
    ax2.set_ylabel("绩效指数（>1.00 优于计划）", fontproperties=fp(8.2), color=MUTED)
    style_axes(ax2, grid_axis="y")
    ax2.legend(loc="lower left", frameon=True, facecolor="white", edgecolor=GRID, prop=fp(7.4))
    ax2.set_title("(b) 进度绩效 SPI 与成本绩效 CPI 偏离度", fontproperties=fp(8.8, True), pad=5)

    save(fig, "evm-dashboard.pdf")

# =====================================================================
# 9. Risk Quadrant Bubble Heatmap with Iso-RE Contours (Ch4 §4.2.1)
# =====================================================================
def make_risk_quadrant():
    fig, ax = plt.subplots(figsize=(7.2, 3.35))

    # Background smooth RE = P * C heatmap across C in [0.5, 3.5], P in [0.05, 0.90]
    C_grid, P_grid = np.meshgrid(np.linspace(0.5, 3.55, 220), np.linspace(0.05, 0.92, 180))
    RE_grid = P_grid * C_grid
    # Dual-tone cool-to-warm academic risk heatmap (pure white -> ice blue -> soft warm parchment -> muted ochre)
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("risk_dualtone", ["#FFFFFF", "#F4F8FB", "#FBF5EC", "#F3E1CC", "#E5C39F"])
    ax.imshow(RE_grid, origin="lower", extent=[0.5, 3.55, 0.05, 0.92], aspect="auto", cmap=cmap, alpha=0.88, zorder=0)

    # Iso-RE dashed contour curves
    cs = ax.contour(C_grid, P_grid, RE_grid, levels=[0.5, 1.0, 1.5, 2.0],
                    colors=["#9AA8B6", "#6D859B", "#B87333", "#96531E"], linewidths=0.8, linestyles="--", zorder=1)
    ax.clabel(cs, fmt="RE=%.1f", inline=True, fontsize=7.2, inline_spacing=4)

    # Subtle 3x3 quadrant dividers
    for xv in [1.5, 2.5]:
        ax.axvline(xv, color="white", lw=1.2, alpha=0.88, zorder=1)
    for yv in [0.25, 0.55]:
        ax.axhline(yv, color="white", lw=1.2, alpha=0.88, zorder=1)

    # Exact 4 risk groups in Cool TianDa-Blue + Warm Bronze hierarchy
    groups = [
        {"C": 3.0, "P": 0.70, "n": 1, "re": 2.1, "col": "#9E5624",
         "title": "R001 · 接口与状态", "ids": "RE=2.1 · 第一优先", "dx": -0.10, "dy": 0.135, "ha": "right"},
        {"C": 2.0, "P": 0.70, "n": 2, "re": 1.4, "col": AMBER,
         "title": "R005, R009 · 模型/合并", "ids": "RE=1.4 · 持续监控", "dx": -0.20, "dy": 0.0, "ha": "right"},
        {"C": 3.0, "P": 0.40, "n": 6, "re": 1.2, "col": BLUE,
         "title": "R002–004, 007, 010–011", "ids": "RE=1.2 · 交易并发防线", "dx": -0.02, "dy": -0.22, "ha": "center"},
        {"C": 2.0, "P": 0.40, "n": 3, "re": 0.8, "col": BLUE_MID,
         "title": "R006, R008, R012", "ids": "RE=0.8 · 降级兜底", "dx": -0.10, "dy": -0.22, "ha": "center"},
    ]

    for g in groups:
        sz = 260 + g["n"] * 135
        ax.scatter([g["C"]], [g["P"]], s=sz, color=g["col"], alpha=0.86, edgecolors="white", linewidths=1.8, zorder=4)
        ax.text(g["C"], g["P"], f"{g['n']} 项", ha="center", va="center",
                fontproperties=fp(8.2, True), color="white", zorder=5)
        ax.annotate(
            f"{g['title']}\n{g['ids']}",
            xy=(g["C"], g["P"]),
            xytext=(g["C"] + g["dx"], g["P"] + g["dy"]),
            ha=g["ha"], va="center", fontproperties=fp(7.6), color=INK,
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=g["col"], lw=0.85, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color=g["col"], lw=0.9, shrinkA=4, shrinkB=12),
            zorder=6
        )

    ax.text(0.98, 0.14, "低风险区（无登记）", ha="center", va="center",
            fontproperties=fp(7.6), color="#8A9AA9")

    ax.set_xticks([1.0, 2.0, 3.0])
    ax.set_xticklabels(["低影响 (C=1)", "中影响 (C=2)", "高影响 (C=3)"], fontproperties=fp(8.6, True))
    ax.set_yticks([0.15, 0.40, 0.70])
    ax.set_yticklabels(["低概率\n(P=0.15)", "中概率\n(P=0.40)", "高概率\n(P=0.70)"], fontproperties=fp(8.4, True))
    ax.set_xlim(0.5, 3.52)
    ax.set_ylim(0.05, 0.92)
    ax.set_xlabel("影响程度 C（气泡大小表示该象限风险条目数）", fontproperties=fp(8.4), color=MUTED, labelpad=5)
    ax.set_ylabel("发生概率 P", fontproperties=fp(8.4), color=MUTED)
    for sp in ax.spines.values():
        sp.set_color("#CBD5E1")
        sp.set_linewidth(0.8)
    ax.tick_params(length=0)
    save(fig, "risk-quadrant.pdf")

# =====================================================================
# 10. Codebase LOC Nested Donut + Ranked Bar Chart (Ch4 §4.3.1 — NEW!)
# =====================================================================
def make_loc_composition():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.1, 3.1), gridspec_kw={"width_ratios": [1.18, 1.15]})
    fig.subplots_adjust(wspace=0.44)

    # Exact Table 4-6 numbers (total = 40,801 LOC: prod 34,860 + test 5,941)
    inner_vals = [34860, 5941]
    inner_cols = [BLUE, AMBER]
    outer_vals = [18628, 11796, 1857, 1330, 1249, 4172, 1769]
    outer_cols = ["#146094", "#367EB0", "#659FC8", "#91BCDA", "#BDD7EA", AMBER, "#D7A16B"]

    w_out, _ = ax1.pie(outer_vals, radius=1.02, startangle=90, counterclock=False,
                       colors=outer_cols, wedgeprops=dict(width=0.27, edgecolor="white", lw=1.2))
    w_in, _ = ax1.pie(inner_vals, radius=0.74, startangle=90, counterclock=False,
                      colors=inner_cols, wedgeprops=dict(width=0.22, edgecolor="white", lw=1.5))

    ax1.text(0, 0.08, "40.8 KLOC", ha="center", va="center", fontproperties=fp(9.6, True), color=BLUE)
    ax1.text(0, -0.14, "447 个文件", ha="center", va="center", fontproperties=fp(6.8), color=MUTED)

    for w, lbl in zip(w_in, ["生产代码\n85.4%", "测试\n14.6%"]):
        ang = math.radians(0.5 * (w.theta1 + w.theta2))
        r = 0.63
        ax1.text(r * math.cos(ang), r * math.sin(ang), lbl,
                 ha="center", va="center", fontproperties=fp(5.7, True), color="white", linespacing=1.02)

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
        ax1.plot([x0, tx * 0.90 if ha != "center" else tx], [y0, ty * 0.92], color="#94A3B8", lw=0.7)
        ax1.text(tx, ty, txt, ha=ha, va="center", fontproperties=fp(7.3), color=INK)

    ax1.set_xlim(-1.76, 1.72)
    ax1.set_ylim(-1.42, 1.42)
    ax1.set_aspect("equal")
    ax1.set_title("(a) 生产与测试代码双环占比（快照 6ddb219）", fontproperties=fp(8.8, True), pad=5)

    # Right: Ranked horizontal bars with file count & LOC
    cats = ["MyBatis XML", "数据库 SQL", "前端测试 .mjs", "前端 JS 模块", "后端测试 Java", "后端 Java", "前端 Vue 组件"]
    locs = [1249, 1330, 1769, 1857, 4172, 11796, 18628]
    files = [14, 14, 28, 45, 55, 236, 55]
    is_test = [False, False, True, False, True, False, False]
    y = np.arange(len(cats))
    bar_cols = [AMBER if t else BLUE for t in is_test]

    ax2.barh(y, [v/1000 for v in locs], height=0.56, color=bar_cols, alpha=0.90)
    for i, (v, f) in enumerate(zip(locs, files)):
        ax2.text(v/1000 + 0.35, y[i], f"{v:,} 行  ({f} 文件)", ha="left", va="center",
                 fontproperties=fp(7.5, i >= 5), color=INK)

    ax2.set_yticks(y)
    ax2.set_yticklabels(cats, fontproperties=fp(8.1))
    ax2.set_xlim(0, 26.8)
    ax2.set_xlabel("非空代码规模 (KLOC)   [测产比 17.0%]", fontproperties=fp(8.1), color=MUTED)
    style_axes(ax2, grid_axis="x")
    p_prod = mpatches.Patch(color=BLUE, label="生产代码 (34.9 KLOC)")
    p_test = mpatches.Patch(color=AMBER, label="测试代码 (5.9 KLOC)")
    ax2.legend(handles=[p_prod, p_test], loc="lower right", frameon=True, facecolor="white", edgecolor=GRID, prop=fp(7.3))
    ax2.set_title("(b) 七类代码模块规模与文件数分布", fontproperties=fp(8.8, True), pad=5)

    save(fig, "loc-composition.pdf")

# =====================================================================
# 11. Test Coverage Mini Donut + Ranked Domain Lollipop Chart (Ch5 §5.1.3)
# =====================================================================
def make_test_coverage():
    fig = plt.figure(figsize=(5.1, 3.35))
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
    colors = [BLUE, BLUE, BLUE, BLUE, AMBER, AMBER, AMBER]
    y = np.array([0, 1, 2, 3, 4.55, 5.55, 6.55])

    # Horizontal divider between backend & frontend
    ax1.axhline(3.78, color="#CBD5E1", linestyle="--", lw=0.8)
    ax1.text(119, 3.96, "前端 · 235 项", ha="right", va="bottom", fontproperties=fp(7.2, True), color=AMBER)
    ax1.text(119, 3.60, "后端 · 340 项", ha="right", va="top", fontproperties=fp(7.2, True), color=BLUE)

    ax1.barh(y, counts, height=0.50, color=colors, alpha=0.90)
    for yi, c, col in zip(y, counts, colors):
        ax1.text(c + 2.5, yi, f"{c}", ha="left", va="center", fontproperties=fp(8.0, True), color=col)

    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontproperties=fp(7.8))
    ax1.set_xlim(0, 122)
    ax1.set_ylim(-0.6, 7.2)
    ax1.set_xlabel("自动化用例数（全部通过）", fontproperties=fp(8.0), color=MUTED)
    style_axes(ax1, grid_axis="x")

    # Right mini donut (Backend 59.1% vs Frontend 40.9%)
    wedges, _ = ax2.pie([340, 235], radius=0.92, startangle=90, counterclock=False,
                        colors=[BLUE, AMBER], wedgeprops=dict(width=0.32, edgecolor="white", lw=1.6))
    ax2.text(0, 0.12, "575", ha="center", va="center", fontproperties=fp(13, True), color=INK)
    ax2.text(0, -0.15, "100% 通过", ha="center", va="center", fontproperties=fp(7.2, True), color=BLUE)
    ax2.text(0, -1.24, "后端 340 (59.1%)\n53 个测试类", ha="center", va="top", fontproperties=fp(7.3, True), color=BLUE)
    ax2.text(0, 1.18, "前端 235 (40.9%)\n28 个测试文件", ha="center", va="bottom", fontproperties=fp(7.3, True), color=AMBER)
    ax2.set_xlim(-1.15, 1.15)
    ax2.set_ylim(-1.68, 1.62)
    ax2.set_aspect("equal")

    save(fig, "test-coverage-chart.pdf")

# =====================================================================
# 12. Daily Git Commit Cadence (Ch3 §3.3.4 — unified monochrome style!)
# =====================================================================
def make_git_daily():
    fig, ax = plt.subplots(figsize=(6.8, 2.25))
    days_active = [1, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16]
    counts      = [1, 60, 5, 21, 13, 35, 20, 14, 19, 25, 15, 28, 9]
    # Color bars by Sprint phase (S1=BLUE, S2=BLUE_MID, S3=AMBER warm bronze)
    bar_cols = [BLUE if d <= 7 else (BLUE_MID if d <= 12 else AMBER) for d in days_active]

    ax.axvspan(0.5, 7.5, color=BLUE, alpha=0.04, zorder=0)
    ax.axvspan(7.5, 12.5, color=BLUE_MID, alpha=0.05, zorder=0)
    ax.axvspan(12.5, 19.5, color=AMBER, alpha=0.06, zorder=0)
    ax.text(4.0, 69.5, "Sprint 1 (135 次)", ha="center", fontproperties=fp(7.2, True), color=BLUE)
    ax.text(10.0, 69.5, "Sprint 2 (78 次)", ha="center", fontproperties=fp(7.2, True), color=BLUE_MID)
    ax.text(16.0, 69.5, "Sprint 3 (52 次)", ha="center", fontproperties=fp(7.2, True), color=AMBER)
    ax.text(23.2, 34, "9.17–9.27\n回归验证与\n报告归档", ha="center", va="center",
            fontproperties=fp(7.1), color="#7D8C9B")

    ax.bar(days_active, counts, width=0.66, color=bar_cols, alpha=0.92, zorder=3)
    for d, c in zip(days_active, counts):
        ax.text(d, c + 1.5, str(c), ha="center", va="bottom", fontproperties=fp(7.1, c >= 25), color=INK)

    ax.set_xticks(range(1, 28, 2))
    ax.set_xlim(0.2, 27.6)
    ax.set_ylim(0, 76)
    ax.set_xlabel("日期（2026 年 9 月，合计 265 次提交）", fontproperties=fp(8.0), color=MUTED)
    ax.set_ylabel("提交次数", fontproperties=fp(8.0), color=MUTED)
    style_axes(ax, grid_axis="y")
    path = os.path.join(ROOT, "figures", "report", "git-daily.pdf")
    fig.savefig(path, format="pdf", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("Saved figures/report/git-daily.pdf")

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
    print("ALL 12 VECTOR CHARTS GENERATED SUCCESSFULLY!")
