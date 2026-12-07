#!/usr/bin/env python3
"""
Generate the publication-grade Teaser figure (figures/report/teaser.pdf) for the
Tianjin University SE1 Course Design Report ("轻量级外卖服务平台").

v7 — Image-Generator-Crafted & Refined Swiss Editorial Teaser:
  - Every non-curve, non-UI sub-visual is generated via image-generator in one unified
    flat-modern Two-Cool Swiss academic palette (Deep Navy #0E4A7B + Muted Pine-Teal
    #1E6F76 + Ink Charcoal #19202A on unified #F3F6FA / #FFFFFF planes), then refined
    with bilinear seamless RGBA extraction and exact sub-pixel FandolHei typography:
      1. v7_emblem.png      — Brand Crest geometric emblem
      2. v7_l1_orbit.png    — 4P 团队协同与四端业务边界
      3. v7_l2_donut.png    — Product Backlog 分解与 MoSCoW 双环
      4. v7_l3_pyramid.png  — 信息隐藏与四层架构金字塔
      5. v7_c2_rail.png     — “一笔订单”八态状态机主线与自取捷径
      6. v7_c3_ai.png       — 双维 AI 赋能与人机协同边界
      7. v7_r3_vmodel.png   — V 模型开发与验证镜像（TDD · DRE = 100%）
  - Center Top 2x2: Four ZhiWei IEEE-paper-grade quantitative charts (Burndown, EVM,
    RE = P x C contours, CI commit cadence) drawn via publication-grade Matplotlib.
  - Right Top/Mid: Five untouched real system UI screenshots in crisp minimalist bezels.
"""
import os
import math
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.font_manager import FontProperties, fontManager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "setup", "report-fonts")
SCR_DIR = os.path.join(ROOT, "figures", "screenshots")
ART_DIR = os.path.join(ROOT, "figures", "report", "teaser_assets")
OUT_PATH = os.path.join(ROOT, "figures", "report", "teaser.pdf")

F_REG_PATH = os.path.join(FONT_DIR, "FandolHei-Regular.ttf")
F_BOLD_PATH = os.path.join(FONT_DIR, "FandolHei-Bold.ttf")
fontManager.addfont(F_REG_PATH)
fontManager.addfont(F_BOLD_PATH)

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.unicode_minus": False,
    "figure.facecolor": "white",
})


def fp(size=9, bold=False):
    return FontProperties(fname=F_BOLD_PATH if bold else F_REG_PATH, size=size)


# =====================================================================
# Unified Two-Cool Swiss Academic Palette (Deep Navy + Muted Pine-Teal)
# =====================================================================
NAVY       = "#0E4A7B"
NAVY_MID   = "#346F9E"
NAVY_PALE  = "#E6EFF7"

TEAL       = "#1E6F76"
TEAL_MID   = "#4B939A"
TEAL_SOFT  = "#8EC0C4"

INK        = "#19202A"
CHARCOAL   = "#2F3844"
BODY       = "#3B4654"
MUTED      = "#606C7A"
GRAY_MID   = "#8E98A6"
GRAY_GRID  = "#EBEEF2"
GRAY_BAND  = "#F1F4F8"

PANEL_BG   = "#F3F6FA"
PANEL_EDGE = "#8FA7BF"
WHITE      = "#FFFFFF"


def box(ax, x, y, w, h, r=0.35, fc=WHITE, ec="none", lw=0.75, ls="-", zorder=2, alpha=1.0):
    if r <= 0.05:
        p = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder, alpha=alpha)
    else:
        p = FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0,rounding_size={r}",
            facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder, alpha=alpha,
        )
    ax.add_patch(p)
    return p


def open_column_header(ax, x0, x1, y_top, code_txt, title_txt, sub_txt, accent=NAVY):
    ax.add_patch(Rectangle((x0 + 0.3, y_top - 0.55), (x1 - x0) - 0.6, 0.55, fc=accent, ec="none", zorder=5))
    yt = y_top - 3.05
    ax.text(x0 + 1.6, yt, code_txt, ha="left", va="center", fontproperties=fp(11.4, True), color=accent, zorder=6)
    offset_x = 14.2 if len(code_txt) <= 8 else 16.5
    ax.text(x0 + offset_x, yt + 0.02, title_txt, ha="left", va="center", fontproperties=fp(9.6, True), color=INK, zorder=6)
    ax.text(x1 - 1.6, yt + 0.02, sub_txt, ha="right", va="center", fontproperties=fp(7.0, False), color=MUTED, zorder=6)
    ax.plot([x0 + 1.4, x1 - 1.4], [y_top - 5.15, y_top - 5.15], color="#BCCBD9", lw=0.85, zorder=4)


def sub_rule(ax, x0, x1, y, title, bg=PANEL_BG, col=INK):
    ax.plot([x0, x1], [y, y], color="#C3D0DD", lw=0.75, zorder=3)
    ax.text(0.5 * (x0 + x1), y, f"  {title}  ", ha="center", va="center",
            fontproperties=fp(8.4, True), color=col,
            bbox=dict(fc=bg, ec="none", pad=0.8), zorder=4)


def load_rgba(fname):
    return np.asarray(Image.open(os.path.join(ART_DIR, fname)).convert("RGBA"))


def load_crop_ui(path, crop_box=None):
    im = Image.open(path).convert("RGB")
    if crop_box is not None:
        im = im.crop(crop_box)
    return np.asarray(im)


def place_ui_frame(ax, img_arr, x, y, w, h, caption, chrome="phone", cap_col=INK):
    box(ax, x, y, w, h, r=0.45, fc="#232D3B", ec="#1A222D", lw=0.55, zorder=4)
    if chrome == "browser":
        bar_h = 1.45
        for idx, dc in enumerate(["#7E8B99", "#9CA7B4", "#B8C1CC"]):
            ax.add_patch(Circle((x + 1.05 + idx * 0.95, y + h - bar_h / 2), 0.24, fc=dc, ec="none", zorder=5))
        box(ax, x + 4.3, y + h - bar_h + 0.30, w - 5.2, bar_h - 0.60, r=0.25, fc="#344152", ec="none", zorder=5)
        ix0, ix1 = x + 0.28, x + w - 0.28
        iy0, iy1 = y + 0.28, y + h - bar_h
    else:
        bar_h = 0.82
        ax.plot([x + w * 0.40, x + w * 0.60], [y + h - 0.42, y + h - 0.42],
                color="#6D7A8A", lw=0.75, solid_capstyle="round", zorder=5)
        ix0, ix1 = x + 0.30, x + w - 0.30
        iy0, iy1 = y + 0.30, y + h - bar_h

    ax.add_patch(Rectangle((ix0, iy0), ix1 - ix0, iy1 - iy0, fc=WHITE, ec="none", zorder=5))
    ax.imshow(img_arr, extent=[ix0, ix1, iy0, iy1], aspect="auto", interpolation="antialiased", zorder=6)
    ax.text(x + w / 2, y - 1.75, caption, ha="center", va="center",
            fontproperties=fp(7.8, True), color=cap_col, zorder=7)


def style_mini_axes(ax, grid_axis="both"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(CHARCOAL)
    ax.spines["bottom"].set_color(CHARCOAL)
    ax.spines["left"].set_linewidth(0.7)
    ax.spines["bottom"].set_linewidth(0.7)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRAY_GRID, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(direction="out", length=2.0, width=0.6, pad=1.5, colors=MUTED)
    ax.set_facecolor(WHITE)


def build_teaser():
    W, H = 140.0, 120.0
    fig = plt.figure(figsize=(14.0, 12.0), dpi=300)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((0, 0), W, H, fc=WHITE, ec="none", zorder=0))

    # =================================================================
    # TOP-CENTER BRAND CREST (Generated & Refined v7_emblem.png!)
    # =================================================================
    im_emb = load_rgba("v7_emblem.png")  # aspect 0.884
    em_h = 12.0
    em_w = em_h * (im_emb.shape[1] / im_emb.shape[0])  # ~10.61
    ax.imshow(im_emb, extent=[46.8, 46.8 + em_w, 102.9, 102.9 + em_h],
              aspect="auto", interpolation="antialiased", zorder=6)

    ax.text(59.5, 112.5, "轻量级外卖服务平台", ha="left", va="center",
            fontproperties=fp(22.4, True), color=INK, zorder=6)
    ax.text(59.7, 106.7, "4P 协同·CMM 3 敏捷过程·定量度量·双维 AI 赋能",
            ha="left", va="center", fontproperties=fp(9.4, True), color=BODY, zorder=6)
    ax.plot([59.7, 76.0], [103.6, 103.6], color=NAVY, lw=1.6, zorder=6)
    ax.plot([76.8, 92.8], [103.6, 103.6], color=TEAL, lw=1.6, zorder=6)
    ax.text(59.7, 101.0, "软件 = 程序 + 数据 + 文档  |  天津大学《软件工程 1》第十组",
            ha="left", va="center", fontproperties=fp(7.5, False), color=MUTED, zorder=6)

    # =================================================================
    # LEFT WING: SE-Scope (All 3 Sub-Visuals Generated & Refined!)
    # =================================================================
    lx0, lx1 = 0.8, 44.4
    lw_w = lx1 - lx0
    cx_l = (lx0 + lx1) / 2.0
    box(ax, lx0, 1.0, lw_w, 117.2, r=0.55, fc=PANEL_BG, ec=PANEL_EDGE, lw=0.95, zorder=1)
    open_column_header(ax, lx0, lx1, 118.2, "SE-Scope", "团队与建模", "4P·7W·模块化", accent=NAVY)

    # ---- L1: Complete Designer-Crafted 4P Role Orbit (v8_l1_orbit.png, EXACT native aspect 1.899!)
    sub_rule(ax, lx0 + 1.6, lx1 - 1.6, 110.2, "4P 团队协同与四端业务边界")

    im_l1 = load_rgba("v8_l1_orbit.png")
    l1_w = 40.4
    l1_h = l1_w / (im_l1.shape[1] / im_l1.shape[0])  # exact native height ~21.27 (ZERO stretching!)
    l1_x0 = cx_l - l1_w / 2.0
    l1_y0 = 87.2
    ax.imshow(im_l1, extent=[l1_x0, l1_x0 + l1_w, l1_y0, l1_y0 + l1_h],
              aspect="auto", interpolation="antialiased", zorder=3)

    ax.text(cx_l, 84.8, "4人跨职能自组织·通信链路 C=N(N-1)/2=6·规避团队毒性",
            ha="center", va="center", fontproperties=fp(6.5, True), color=CHARCOAL, zorder=5)

    # ---- L2: Generated & Refined Concentric Dual-Ring Donut (v7_l2_donut.png)
    sub_rule(ax, lx0 + 1.6, lx1 - 1.6, 81.8, "Product Backlog 分解与 MoSCoW 双环")

    im_l2 = load_rgba("v7_l2_donut.png")  # 918x917 (dead square!)
    dcx, dcy = cx_l, 63.2
    d_diam = 21.0
    r_out = d_diam * 0.482
    ax.imshow(im_l2, extent=[dcx - d_diam/2, dcx + d_diam/2, dcy - d_diam/2, dcy + d_diam/2],
              aspect="auto", interpolation="antialiased", zorder=3)

    ax.text(dcx, dcy + 1.20, "113 点", ha="center", va="center", fontproperties=fp(10.5, True), color=INK, zorder=6)
    ax.text(dcx, dcy - 1.30, "22 故事", ha="center", va="center", fontproperties=fp(7.4, False), color=MUTED, zorder=6)

    for deg, r_in_t, txt, fsz in [(-32.0, 5.55, "P0\n69%", 7.1), (150.0, 5.55, "P1\n27%", 6.9), (98.5, 5.75, "P2", 6.0)]:
        rad = math.radians(deg)
        ax.text(dcx + r_in_t * math.cos(rad), dcy + r_in_t * math.sin(rad), txt,
                ha="center", va="center", fontproperties=fp(fsz, True), color=WHITE, linespacing=1.0, zorder=6)

    # Calibrated outer leader angles matching v7_l2_donut.png slices cleanly
    outer_meta = [
        (36.0,   "顾客点餐", "35%", 34.4, 73.0, "left"),
        (-46.0,  "商家履约", "13%", 34.6, 57.6, "left"),
        (-95.0,  "骑手配送", "12%", 33.8, 49.6, "left"),
        (-138.0, "平台治理", "9%",  11.4, 49.6, "right"),
        (164.0,  "资产看板", "22%", 10.6, 61.8, "right"),
        (106.0,  "多模态AI", "9%",  11.4, 73.0, "right"),
    ]
    for mid_deg, t1_lbl, t2_lbl, tx, ty, ha in outer_meta:
        rad = math.radians(mid_deg)
        p0x, p0y = dcx + (r_out + 0.15) * math.cos(rad), dcy + (r_out + 0.15) * math.sin(rad)
        p1x, p1y = dcx + (r_out + 1.30) * math.cos(rad), dcy + (r_out + 1.30) * math.sin(rad)
        elbow_x = tx - 0.50 if ha == "left" else tx + 0.50
        ax.plot([p0x, p1x, elbow_x], [p0y, p1y, ty], color=GRAY_MID, lw=0.72, zorder=5)
        ax.add_patch(Circle((p0x, p0y), 0.28, fc=NAVY, ec=WHITE, lw=0.35, zorder=6))
        ax.text(tx, ty + 1.05, t1_lbl, ha=ha, va="center", fontproperties=fp(7.8, True), color=INK, zorder=6)
        ax.text(tx, ty - 1.05, t2_lbl, ha=ha, va="center", fontproperties=fp(7.1, True), color=MUTED, zorder=6)

    # ---- L3: Complete Designer-Crafted 4-Tier Architecture Pyramid (v8_l3_pyramid.png, EXACT native aspect 1.587!)
    sub_rule(ax, lx0 + 1.6, lx1 - 1.6, 44.4, "信息隐藏与四层架构金字塔")

    im_l3 = load_rgba("v8_l3_pyramid.png")
    l3_w = 40.4
    l3_h = l3_w / (im_l3.shape[1] / im_l3.shape[0])  # exact native height ~25.45 (ZERO stretching!)
    l3_x0 = cx_l - l3_w / 2.0
    l3_y0 = 13.8
    ax.imshow(im_l3, extent=[l3_x0, l3_x0 + l3_w, l3_y0, l3_y0 + l3_h],
              aspect="auto", interpolation="antialiased", zorder=3)

    ax.plot([lx0 + 1.8, lx1 - 1.8], [9.4, 9.4], color="#C3D0DD", lw=0.75, ls="--", zorder=3)
    ax.text(cx_l, 6.8, "外部能力隔离层·防控 ML 技术债与边界侵蚀",
            ha="center", va="center", fontproperties=fp(7.5, True), color=TEAL, zorder=4)
    ax.text(cx_l, 4.1, "DeepSeek 对话·DashScope 识菜语音·高德地图（超时降级）",
            ha="center", va="center", fontproperties=fp(6.75, False), color=MUTED, zorder=4)

    # =================================================================
    # CENTER STAGE: SE-Process (2x2 Paper Curves + Generated C2 & C3!)
    # =================================================================
    cx0, cx1 = 46.0, 94.0
    cw_c = cx1 - cx0
    box(ax, cx0, 1.0, cw_c, 96.4, r=0.55, fc=PANEL_BG, ec=PANEL_EDGE, lw=0.95, zorder=1)
    open_column_header(ax, cx0, cx1, 97.4, "SE-Process", "过程与度量", "CMM 3·Scrum·EVM·RMMM", accent=CHARCOAL)

    # ---- C1: 2x2 Four ZhiWei Paper-Grade Quantitative Charts (Keep Script-Plotted Curves!)
    g_pad = 1.4
    g_gap = 1.1
    card_w = (cw_c - 2 * g_pad - g_gap) / 2.0
    card_h = 20.6
    row_top_y = 70.0
    row_bot_y = 48.3
    col_l_x = cx0 + g_pad
    col_r_x = col_l_x + card_w + g_gap

    def paper_chart_frame(x, y, title, tag):
        box(ax, x, y, card_w, card_h, r=0.30, fc=WHITE, ec="#C8D4E0", lw=0.75, zorder=2)
        ax.text(x + 0.9, y + card_h - 1.55, title, ha="left", va="center", fontproperties=fp(7.6, True), color=INK, zorder=4)
        ax.text(x + card_w - 0.85, y + card_h - 1.55, tag, ha="right", va="center", fontproperties=fp(6.3, False), color=NAVY, zorder=4)
        ax.plot([x + 0.8, x + card_w - 0.8], [y + card_h - 3.0, y + card_h - 3.0], color="#E7EDF3", lw=0.6, zorder=3)

    # (a) Scrum Story-Point Burndown
    paper_chart_frame(col_l_x, row_top_y, "(a) Scrum 迭代燃尽", "PB→SB")
    ax_a = fig.add_axes([(col_l_x + 2.95) / W, (row_top_y + 2.55) / H,
                         (card_w - 3.65) / W, (card_h - 6.30) / H], zorder=10)
    days = np.arange(1, 20)
    pts = np.array([118,115,108,104,96,88,76,68,60,54,45,36,30,22,12,6,3,1,0], dtype=float)
    ideal = np.linspace(118, 0, 19)
    for xv in [7.5, 12.5]:
        ax_a.axvline(xv, color="#D0D8E2", ls=":", lw=0.75, zorder=1)
    ax_a.fill_between(days, ideal, pts, color=NAVY_PALE, alpha=0.65, zorder=1)
    ax_a.plot(days, ideal, ls="--", color=GRAY_MID, lw=0.9, label="理想", zorder=2)
    ax_a.plot(days, pts, color=NAVY, lw=1.35, marker="o", ms=2.1, mfc=NAVY, mec=WHITE, mew=0.35, label="实际", zorder=4)
    for d, v, lbl, ox, oy in [(7, 76, "M2", 1.5, 13), (12, 36, "S2", -2.2, -16), (15, 12, "M3", 1.6, 18), (19, 0, "M4", -1.2, 16)]:
        ax_a.plot([d], [v], marker="D", ms=3.3, color=INK, mec=WHITE, mew=0.4, zorder=6)
        ax_a.text(d + ox, v + oy, lbl, fontproperties=fp(5.8, True), color=INK, ha="center", va="center", zorder=7)
    ax_a.text(4.1, 123, "S1", ha="center", fontproperties=fp(5.8, True), color=CHARCOAL)
    ax_a.text(10.0, 123, "S2", ha="center", fontproperties=fp(5.8, True), color=CHARCOAL)
    ax_a.text(15.8, 123, "S3", ha="center", fontproperties=fp(5.8, True), color=CHARCOAL)
    ax_a.set_xlim(0.7, 19.8)
    ax_a.set_ylim(-6, 134)
    ax_a.set_xticks([1, 7, 12, 15, 19])
    ax_a.set_xticklabels(["9.1", "9.7", "9.12", "9.15", "9.19"], fontproperties=fp(5.7))
    ax_a.set_yticks([0, 40, 80, 120])
    ax_a.set_yticklabels(["0", "40", "80", "120"], fontproperties=fp(5.7))
    style_mini_axes(ax_a, "both")
    ax_a.legend(loc="lower left", bbox_to_anchor=(0.01, 0.0), frameon=False,
                prop=fp(5.7, True), handlelength=1.1, labelspacing=0.2)

    # (b) EVM Performance Index (SPI & CPI)
    paper_chart_frame(col_r_x, row_top_y, "(b) 挣值绩效 EVM", "SPI / CPI")
    ax_b = fig.add_axes([(col_r_x + 3.25) / W, (row_top_y + 2.55) / H,
                         (card_w - 4.00) / W, (card_h - 6.30) / H], zorder=10)
    cps = np.array([0, 1, 2])
    spi = np.array([1.02, 1.08, 1.00])
    cpi = np.array([0.99, 1.05, 0.97])
    ax_b.axhspan(0.95, 1.05, color=GRAY_BAND, zorder=0)
    ax_b.axhline(1.00, color=MUTED, ls="--", lw=0.8, zorder=1)
    ax_b.plot(cps, spi, color=NAVY, lw=1.4, marker="o", ms=3.5, mfc=NAVY, mec=WHITE, mew=0.4, label="SPI", zorder=3)
    ax_b.plot(cps, cpi, color=INK,  lw=1.4, marker="s", ms=3.2, mfc=INK,  mec=WHITE, mew=0.4, label="CPI", zorder=3)
    ax_b.text(2.08, 1.012, "1.00", fontproperties=fp(5.9, True), color=NAVY, ha="left", va="center")
    ax_b.text(2.08, 0.964, "0.97", fontproperties=fp(5.9, True), color=INK,  ha="left", va="center")
    ax_b.text(-0.18, 0.952, "受控带 [0.95,1.05]", fontproperties=fp(5.3), color=GRAY_MID, ha="left", va="bottom")
    ax_b.set_xlim(-0.28, 2.72)
    ax_b.set_ylim(0.92, 1.135)
    ax_b.set_xticks([0, 1, 2])
    ax_b.set_xticklabels(["S1末", "S2末", "S3末"], fontproperties=fp(5.8))
    ax_b.set_yticks([0.95, 1.00, 1.05, 1.10])
    ax_b.set_yticklabels(["0.95", "1.00", "1.05", "1.10"], fontproperties=fp(5.6))
    style_mini_axes(ax_b, "both")
    ax_b.legend(loc="upper center", bbox_to_anchor=(0.46, 1.07), ncol=2, frameon=False,
                prop=fp(5.8, True), handlelength=1.1, columnspacing=0.7)

    # (c) Risk Exposure Contour Plane (RE = P x C)
    paper_chart_frame(col_l_x, row_bot_y, "(c) 风险显露度 RE=P×C", "RMMM")
    ax_c = fig.add_axes([(col_l_x + 3.05) / W, (row_bot_y + 2.55) / H,
                         (card_w - 3.75) / W, (card_h - 6.30) / H], zorder=10)
    Cg, Pg = np.meshgrid(np.linspace(0.55, 3.45, 90), np.linspace(0.05, 0.90, 75))
    REg = Cg * Pg
    cmap_re = LinearSegmentedColormap.from_list("re_mini", ["#FFFFFF", "#F6F9FC", "#EBF1F7", "#DCE6F0"])
    ax_c.imshow(REg, origin="lower", extent=[0.55, 3.45, 0.05, 0.90], aspect="auto", cmap=cmap_re, zorder=0)
    cs = ax_c.contour(Cg, Pg, REg, levels=[0.5, 1.0, 1.5, 2.0],
                      colors=["#CBD4DF", GRAY_MID, NAVY_MID, INK], linewidths=[0.55, 0.65, 0.75, 0.85],
                      linestyles="--", zorder=1)
    ax_c.clabel(cs, fmt="%.1f", inline=True, fontsize=5.2, inline_spacing=2,
                manual=[(1.45, 0.34), (1.95, 0.51), (2.35, 0.63), (3.18, 0.63)])
    rgroups = [
        (3.0, 0.70, 52, INK,      "R001(2.1)", -0.18, 0.11, "right"),
        (2.0, 0.70, 68, NAVY,     "2项",       -0.25, 0.02, "right"),
        (3.0, 0.40, 115, TEAL,    "6项",        0.0, -0.22, "center"),
        (2.0, 0.40, 82, MUTED,    "3项",       -0.05,-0.22, "center"),
    ]
    for gx, gy, gsz, gcol, glbl, dx, dy, ha in rgroups:
        ax_c.scatter([gx], [gy], s=gsz, color=gcol, alpha=0.92, ec=WHITE, lw=0.9, zorder=4)
        ax_c.text(gx + dx, gy + dy, glbl, ha=ha, va="center", fontproperties=fp(5.5, True), color=INK,
                  bbox=dict(fc=WHITE, ec="none", pad=0.4, alpha=0.80), zorder=5)
    ax_c.set_xlim(0.55, 3.45)
    ax_c.set_ylim(0.05, 0.90)
    ax_c.set_xticks([1, 2, 3])
    ax_c.set_xticklabels(["C=1", "C=2", "C=3"], fontproperties=fp(5.7))
    ax_c.set_yticks([0.15, 0.40, 0.70])
    ax_c.set_yticklabels(["0.15", "0.40", "0.70"], fontproperties=fp(5.6))
    style_mini_axes(ax_c, None)

    # (d) CI Commit Cadence + Cumulative Curve
    paper_chart_frame(col_r_x, row_bot_y, "(d) 持续集成 CI 节拍", "SCM 基线")
    ax_d = fig.add_axes([(col_r_x + 2.85) / W, (row_bot_y + 2.55) / H,
                         (card_w - 4.85) / W, (card_h - 6.30) / H], zorder=10)
    d_act = [1, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16]
    d_cnt = [1, 60, 5, 21, 13, 35, 20, 14, 19, 25, 15, 28, 9]
    b_cols = [CHARCOAL if d <= 7 else (NAVY if d <= 12 else TEAL_MID) for d in d_act]
    for xv in [7.5, 12.5]:
        ax_d.axvline(xv, color="#D0D8E2", ls=":", lw=0.75, zorder=1)
    ax_d.bar(d_act, d_cnt, width=0.72, color=b_cols, alpha=0.92, zorder=3)
    ax_d.set_xlim(0.2, 18.2)
    ax_d.set_ylim(0, 74)
    ax_d.set_xticks([1, 5, 9, 13, 17])
    ax_d.set_xticklabels(["9.1", "9.5", "9.9", "9.13", "9.17"], fontproperties=fp(5.6))
    ax_d.set_yticks([0, 20, 40, 60])
    ax_d.set_yticklabels(["0", "20", "40", "60"], fontproperties=fp(5.6))
    style_mini_axes(ax_d, "y")

    ax_dr = ax_d.twinx()
    cum_d = np.arange(1, 18)
    dmap = dict(zip(d_act, d_cnt))
    cum_v = np.cumsum([dmap.get(int(x), 0) for x in cum_d])
    ax_dr.plot(cum_d, cum_v, color=CHARCOAL, ls="--", lw=1.0, marker="o", ms=2.0, mfc=WHITE, mew=0.65, zorder=4)
    ax_dr.set_ylim(0, 315)
    ax_dr.set_yticks([0, 135, 265])
    ax_dr.set_yticklabels(["0", "135", "265"], fontproperties=fp(5.4), color=MUTED)
    ax_dr.spines["top"].set_visible(False)
    ax_dr.spines["left"].set_visible(False)
    ax_dr.spines["right"].set_color(GRAY_MID)
    ax_dr.spines["right"].set_linewidth(0.6)
    ax_dr.tick_params(direction="out", length=1.8, width=0.55, pad=1.2, colors=MUTED)

    # ---- C2: Generated & Refined Flat Swiss 8-State Order Rail (v7_c2_rail.png)
    m_x0, m_w = cx0 + g_pad, cw_c - 2 * g_pad
    m_y0, m_h = 25.0, 21.8
    box(ax, m_x0, m_y0, m_w, m_h, r=0.30, fc=WHITE, ec="#C8D4E0", lw=0.75, zorder=2)
    ax.text(m_x0 + 1.0, m_y0 + m_h - 1.75, "“一笔订单”八态状态机主线",
            ha="left", va="center", fontproperties=fp(8.2, True), color=INK, zorder=4)
    ax.text(m_x0 + m_w - 1.0, m_y0 + m_h - 1.75, "一致性·可验证性原则",
            ha="right", va="center", fontproperties=fp(6.8, False), color=NAVY, zorder=4)
    ax.plot([m_x0 + 0.9, m_x0 + m_w - 0.9], [m_y0 + m_h - 3.25, m_y0 + m_h - 3.25], color="#E7EDF3", lw=0.6, zorder=3)

    im_c2 = load_rgba("v7_c2_rail.png")  # aspect 5.110
    r_w = m_w - 2.4  # 42.8
    r_h = r_w / (im_c2.shape[1] / im_c2.shape[0])  # ~8.38
    r_x0 = m_x0 + 1.2
    r_y0 = m_y0 + 4.95
    ax.imshow(im_c2, extent=[r_x0, r_x0 + r_w, r_y0, r_y0 + r_h],
              aspect="auto", interpolation="antialiased", zorder=4)

    # Calibrated exact circle centers from v7_c2_rail.png
    c2_uv = [
        (0.0523, 0.7327), (0.1801, 0.7327), (0.3079, 0.7286), (0.4357, 0.7327),
        (0.5635, 0.7122), (0.6913, 0.7327), (0.8191, 0.7327), (0.9465, 0.7245),
    ]
    xs_n = [r_x0 + u * r_w for u, _ in c2_uv]
    ys_n = [r_y0 + v * r_h for _, v in c2_uv]
    rail_cy = float(np.mean(ys_n))
    snames = ["待支付", "待接单", "制作中", "待抢单", "待取餐", "配送中", "已送达", "已完成"]

    for i0, i1, slbl, scol in [(0, 0, "顾客", NAVY), (1, 2, "商家接单出餐", TEAL), (3, 6, "骑手抢单·取餐·配送", NAVY_MID), (7, 7, "确认", NAVY)]:
        xl, xr = xs_n[i0] - 1.35, xs_n[i1] + 1.35
        by = rail_cy + 4.45
        ax.plot([xl, xr], [by, by], color=scol, lw=1.35, zorder=5)
        ax.text(0.5 * (xl + xr), by + 1.25, slbl, ha="center", va="center", fontproperties=fp(6.8, True), color=scol, zorder=6)

    for k, (nx, ny, sn) in enumerate(zip(xs_n, ys_n, snames)):
        ax.text(nx, ny + 0.05, str(k), ha="center", va="center", fontproperties=fp(8.0, True), color=WHITE, zorder=7)
        ax.text(nx, rail_cy + 2.85, sn, ha="center", va="center", fontproperties=fp(6.75, True), color=INK, zorder=7)

    ax.text(0.5 * (xs_n[3] + xs_n[6]) + 0.5, m_y0 + 4.15, "自取捷径 2 → 4 → 7",
            ha="center", va="center", fontproperties=fp(6.75, True), color=TEAL, zorder=7)

    ax.plot([m_x0 + 1.0, m_x0 + m_w - 1.0], [m_y0 + 3.05, m_y0 + 3.05], color="#E7EDF3", lw=0.65, zorder=3)
    ax.text(m_x0 + 1.2, m_y0 + 1.50, "■ 一致性：条件扣减·幂等防重·成交快照",
            ha="left", va="center", fontproperties=fp(6.65, True), color=NAVY, zorder=4)
    ax.text(m_x0 + m_w - 1.2, m_y0 + 1.50, "■ 异常闭环：8 取消退资产·9 管理员仲裁",
            ha="right", va="center", fontproperties=fp(6.65, True), color=TEAL, zorder=4)

    # ---- C3: Complete Designer-Crafted Dual-Track AI Boundary (v8_c3_ai.png, EXACT native aspect 1.938!)
    a_x0, a_w = cx0 + g_pad, cw_c - 2 * g_pad
    a_y0, a_h = 2.4, 21.2
    box(ax, a_x0, a_y0, a_w, a_h, r=0.30, fc=WHITE, ec="#C8D4E0", lw=0.75, zorder=2)
    ax.text(a_x0 + 1.0, a_y0 + a_h - 1.75, "双维 AI 赋能与人机协同边界",
            ha="left", va="center", fontproperties=fp(8.2, True), color=INK, zorder=4)
    ax.text(a_x0 + a_w - 1.0, a_y0 + a_h - 1.75, "AI 第五 P·防控 ML 技术债",
            ha="right", va="center", fontproperties=fp(6.8, False), color=TEAL, zorder=4)
    ax.plot([a_x0 + 0.9, a_x0 + a_w - 0.9], [a_y0 + a_h - 3.25, a_y0 + a_h - 3.25], color="#E7EDF3", lw=0.6, zorder=3)

    im_c3 = load_rgba("v8_c3_ai.png")
    c3_h = 16.8
    c3_w = c3_h * (im_c3.shape[1] / im_c3.shape[0])  # exact native width ~32.56 (ZERO stretching!)
    c3_x0 = a_x0 + (a_w - c3_w) / 2.0
    c3_y0 = a_y0 + 0.65
    ax.imshow(im_c3, extent=[c3_x0, c3_x0 + c3_w, c3_y0, c3_y0 + c3_h],
              aspect="auto", interpolation="antialiased", zorder=3)

    # =================================================================
    # RIGHT WING: SE-System (5 Untouched Real UIs + Generated V-MODEL!)
    # =================================================================
    rx0, rx1 = 95.6, 139.2
    rw_w = rx1 - rx0
    box(ax, rx0, 1.0, rw_w, 117.2, r=0.55, fc=PANEL_BG, ec=PANEL_EDGE, lw=0.95, zorder=1)
    open_column_header(ax, rx0, rx1, 118.2, "SE-System", "实机与验证", "Increment·V模型·DRE", accent=TEAL)

    sub_rule(ax, rx0 + 1.6, rx1 - 1.6, 110.2, "四端主流程实机运行增量")

    im_cust  = load_crop_ui(os.path.join(SCR_DIR, "ui-customer-home.png"))
    im_merch = load_crop_ui(os.path.join(SCR_DIR, "ui-merchant-workbench.png"))
    im_rider = load_crop_ui(os.path.join(SCR_DIR, "ui-rider-dashboard.png"))
    im_admin = load_crop_ui(os.path.join(SCR_DIR, "ui-admin-home.png"), crop_box=(440, 0, 1480, 1290))
    im_ai    = load_crop_ui(os.path.join(SCR_DIR, "ui-ai-chat-qa.png"))

    pw_m, ph_m = 12.2, 22.8
    gap_m = (rw_w - 3.6 - 3 * pw_m) / 2.0
    ym_top = 84.8
    place_ui_frame(ax, im_cust,  rx0 + 1.8,                    ym_top, pw_m, ph_m, "① 顾客点餐",   chrome="phone", cap_col=NAVY)
    place_ui_frame(ax, im_merch, rx0 + 1.8 + pw_m + gap_m,     ym_top, pw_m, ph_m, "② 商家工作台", chrome="phone", cap_col=TEAL)
    place_ui_frame(ax, im_rider, rx0 + 1.8 + 2*(pw_m + gap_m), ym_top, pw_m, ph_m, "③ 骑手配送",   chrome="phone", cap_col=NAVY_MID)

    sub_rule(ax, rx0 + 1.6, rx1 - 1.6, 79.4, "平台治理看板与多模态 AI 助手")

    yb_top = 48.2
    place_ui_frame(ax, im_admin, rx0 + 1.8,        yb_top, 22.6, 28.0, "④ 管理端数据看板", chrome="browser", cap_col=CHARCOAL)
    place_ui_frame(ax, im_ai,    rx0 + 1.8 + 24.8, yb_top, 15.2, 28.0, "⑤ 多模态 AI 助手", chrome="phone",   cap_col=TEAL)

    # ---- R3: Complete Designer-Crafted Unobstructed V-Model (v8_r3_vmodel.png, EXACT native aspect 1.585!)
    sub_rule(ax, rx0 + 1.6, rx1 - 1.6, 42.4, "V 模型开发与验证镜像（TDD·DRE = 100%）")

    im_vm = load_rgba("v8_r3_vmodel.png")
    vm_w = 40.4
    vm_h = vm_w / (im_vm.shape[1] / im_vm.shape[0])  # exact native height ~25.49 (ZERO stretching!)
    vm_x0 = (rx0 + rx1) / 2.0 - vm_w / 2.0
    vm_y0 = 12.0
    ax.imshow(im_vm, extent=[vm_x0, vm_x0 + vm_w, vm_y0, vm_y0 + vm_h],
              aspect="auto", interpolation="antialiased", zorder=3)

    # Clean bottom dark-ink delivery anchor strip
    box(ax, rx0 + 1.6, 2.4, rw_w - 3.2, 5.4, r=0.35, fc=INK, ec="none", zorder=4)
    ax.text((rx0 + rx1) / 2, 5.1, "CMM 3 规范归档·Docker 一键冷启动·软件全制品可复现",
            ha="center", va="center", fontproperties=fp(7.9, True), color=WHITE, zorder=5)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    fig.savefig(OUT_PATH, format="pdf", dpi=300)
    plt.close(fig)
    print(f"Generated v7 {OUT_PATH}")


if __name__ == "__main__":
    build_teaser()
