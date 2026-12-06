#!/usr/bin/env python3
"""
Generate the publication-grade vector Teaser figure (figures/report/teaser.pdf)
for the Tianjin University SE1 Course Design Report ("轻量级外卖服务平台").

v2 refinements:
  - Print-scale optimized typography (+28-35% legibility for A4 width ~6.16 in)
  - Eliminated FandolHei wide-dot spacing around U+00B7 (crisp tight interpuncts)
  - Symmetrically centered Top-Center Brand Crest & all three Cutout Wing Headers
  - Refined nested donut leader routing, widened pyramid crown, inline burndown legend
  - Full-height unclipped smart-crop on Admin Dashboard & crisp AI boundary arrows
"""
import os
import math
import numpy as np
from PIL import Image, ImageDraw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Wedge, FancyArrowPatch
from matplotlib.font_manager import FontProperties, fontManager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "setup", "report-fonts")
SCR_DIR = os.path.join(ROOT, "figures", "screenshots")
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
# Unified Dual-Tone Academic Palette (TianDa Blue + Academic Bronze)
# =====================================================================
BLUE       = "#00558C"
BLUE_MID   = "#2F6F9E"
BLUE_LIGHT = "#6F9EC2"
BLUE_PALE  = "#E8F2FA"
BLUE_BG    = "#F5F9FC"
BLUE_EDGE  = "#85AECA"

BRONZE       = "#B87333"
BRONZE_MID   = "#CE9155"
BRONZE_LIGHT = "#E4B98B"
BRONZE_PALE  = "#FAF0E4"
BRONZE_BG    = "#FCF8F3"
BRONZE_EDGE  = "#D6AC80"

SLATE_DARK = "#1A2A3A"
INK        = "#1B2430"
BODY       = "#364554"
MUTED      = "#5C6D7E"
WHITE      = "#FFFFFF"


def rbox(ax, x, y, w, h, r=1.2, fc=WHITE, ec="none", lw=0.75, ls="-", zorder=2, alpha=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        zorder=zorder, alpha=alpha,
    )
    ax.add_patch(patch)
    return patch


def section_header_rule(ax, x0, x1, y, title, bg_col, text_col=INK, line_col="#BCCBD8", fsize=9.2):
    xm = 0.5 * (x0 + x1)
    ax.plot([x0, x1], [y, y], color=line_col, lw=0.8, ls=(0, (2.2, 2.2)), zorder=4)
    ax.text(
        xm, y, f" {title} ",
        ha="center", va="center", fontproperties=fp(fsize, True), color=text_col,
        bbox=dict(fc=bg_col, ec="none", pad=1.2), zorder=5,
    )


def cutout_wing_header(ax, xc, y_top, main_txt, pill_txt, main_col, pill_bg, pill_ec,
                       main_w_est=14.5, pill_w=13.4):
    """ZhiWei-style floating header symmetrically centered over the top dashed border."""
    gap = 1.4
    tot_w = main_w_est + gap + pill_w
    x_start = xc - tot_w / 2.0
    # Pure white eraser bar masking the dashed border
    rbox(ax, x_start - 1.8, y_top - 2.4, tot_w + 3.6, 4.8, r=1.0, fc=WHITE, ec="none", zorder=6)
    ax.text(
        x_start + main_w_est, y_top + 0.1, main_txt,
        ha="right", va="center", fontproperties=fp(14.0, True), color=main_col, zorder=7,
    )
    px = x_start + main_w_est + gap
    ph = 4.1
    rbox(ax, px, y_top - ph / 2.0 + 0.05, pill_w, ph, r=1.8, fc=pill_bg, ec=pill_ec, lw=0.8, zorder=7)
    ax.text(
        px + pill_w / 2.0, y_top + 0.05, pill_txt,
        ha="center", va="center", fontproperties=fp(9.0, True), color=main_col, zorder=8,
    )


def draw_brand_emblem(ax, cx, cy, R=5.7):
    """Minimalist scholarly double-hexagon architectural emblem in TianDa Blue & Bronze."""
    angles = np.linspace(math.pi / 6, 2 * math.pi + math.pi / 6, 7)[:-1]
    pts_out = np.column_stack([cx + R * np.cos(angles), cy + R * np.sin(angles)])
    ax.add_patch(Polygon(pts_out, closed=True, fc=BLUE, ec=SLATE_DARK, lw=0.55, zorder=5))

    # Crisp geometric facets
    ax.add_patch(Polygon(np.array([[cx, cy], pts_out[1], pts_out[2]]),
                         closed=True, fc=BLUE_MID, ec="none", alpha=0.58, zorder=6))
    ax.add_patch(Polygon(np.array([[cx, cy], pts_out[0], pts_out[1]]),
                         closed=True, fc=BLUE_LIGHT, ec="none", alpha=0.38, zorder=6))
    ax.add_patch(Polygon(np.array([[cx, cy], pts_out[4], pts_out[5]]),
                         closed=True, fc=SLATE_DARK, ec="none", alpha=0.22, zorder=6))

    # Inner crisp white hexagon
    R2 = R * 0.67
    pts_mid = np.column_stack([cx + R2 * np.cos(angles), cy + R2 * np.sin(angles)])
    ax.add_patch(Polygon(pts_mid, closed=True, fc=WHITE, ec="none", zorder=7))

    # Bronze directional loop ring + 4 cardinal role nodes
    ax.add_patch(Circle((cx, cy), R * 0.44, fc="none", ec=BRONZE, lw=1.8, zorder=8))
    for k, ang in enumerate([0, math.pi / 2, math.pi, 3 * math.pi / 2]):
        dx, dy = R * 0.44 * math.cos(ang), R * 0.44 * math.sin(ang)
        c = BLUE if k % 2 == 0 else BRONZE
        ax.add_patch(Circle((cx + dx, cy + dy), R * 0.115, fc=c, ec=WHITE, lw=0.6, zorder=9))

    # Central diamond hub (Order Spine)
    R3 = R * 0.18
    pts_core = np.array([[cx, cy + R3], [cx + R3, cy], [cx, cy - R3], [cx - R3, cy]])
    ax.add_patch(Polygon(pts_core, closed=True, fc=BLUE, ec="none", zorder=10))


def rounded_crop_image(path, crop_box=None, radius_frac=0.04):
    im = Image.open(path).convert("RGBA")
    if crop_box is not None:
        im = im.crop(crop_box)
    w, h = im.size
    rad = max(6, int(min(w, h) * radius_frac))
    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([0, 0, w - 1, h - 1], radius=rad, fill=255)
    im.putalpha(mask)
    return np.asarray(im)


def place_device_frame(ax, img_arr, x, y, w, h, label, num_badge,
                       chrome="phone", caption_col=INK):
    """Place a crisp real screenshot inside a minimalist phone or browser bezel."""
    rbox(ax, x + 0.45, y - 0.45, w, h, r=1.15, fc="#1E293B", ec="none", alpha=0.09, zorder=4)

    if chrome == "phone":
        rbox(ax, x, y, w, h, r=1.15, fc="#243344", ec="#1A2634", lw=0.6, zorder=5)
        pad_x, pad_b, pad_t = 0.42, 0.48, 1.05
        ax.plot([x + w * 0.37, x + w * 0.63], [y + h - 0.54, y + h - 0.54],
                color="#64748B", lw=0.95, solid_capstyle="round", zorder=6)
        ix0, ix1 = x + pad_x, x + w - pad_x
        iy0, iy1 = y + pad_b, y + h - pad_t
    else:
        rbox(ax, x, y, w, h, r=1.0, fc="#243344", ec="#1A2634", lw=0.6, zorder=5)
        bar_h = 1.65
        for idx, dc in enumerate(["#D49B63", "#85AECA", "#64748B"]):
            ax.add_patch(Circle((x + 1.2 + idx * 1.15, y + h - bar_h / 2), 0.31, fc=dc, ec="none", zorder=6))
        rbox(ax, x + 5.0, y + h - bar_h + 0.35, w - 6.5, bar_h - 0.70, r=0.45,
             fc="#334559", ec="none", zorder=6)
        pad_x, pad_b = 0.40, 0.40
        ix0, ix1 = x + pad_x, x + w - pad_x
        iy0, iy1 = y + pad_b, y + h - bar_h

    rbox(ax, ix0, iy0, ix1 - ix0, iy1 - iy0, r=0.55, fc=WHITE, ec="none", zorder=6)
    ax.imshow(img_arr, extent=[ix0, ix1, iy0, iy1], aspect="auto", interpolation="antialiased", zorder=7)

    ax.text(
        x + w / 2, y - 2.05, f"{num_badge} {label}",
        ha="center", va="center", fontproperties=fp(8.4, True), color=caption_col, zorder=8,
    )


def build_teaser():
    # Logical canvas: 140 x 120 units -> 14.0 in x 12.0 in (aspect 1.167:1)
    # Scaled to .99\linewidth (443.5 pt) -> height 380 pt -> fills P.4 cleanly with zero spill!
    W, H = 140.0, 120.0
    fig = plt.figure(figsize=(14.0, 12.0), dpi=300)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(mpatches.Rectangle((0, 0), W, H, fc=WHITE, ec="none", zorder=0))

    # =================================================================
    # TOP-CENTER OPEN WHITE BRAND CREST (Symmetrically Centered in [46.0, 94.0])
    # =================================================================
    draw_brand_emblem(ax, cx=52.0, cy=109.2, R=5.65)
    ax.text(
        59.4, 112.4, "轻量级外卖服务平台",
        ha="left", va="center", fontproperties=fp(22.5, True), color=SLATE_DARK, zorder=6,
    )
    ax.text(
        59.6, 106.5, "四端协同·交易一致·敏捷工程·双维 AI",
        ha="left", va="center", fontproperties=fp(10.0, True), color=MUTED, zorder=6,
    )
    # Crisp dual-tone accent underline
    ax.plot([59.6, 75.8], [103.3, 103.3], color=BLUE, lw=1.7, solid_capstyle="round", zorder=6)
    ax.plot([76.8, 92.6], [103.3, 103.3], color=BRONZE, lw=1.7, solid_capstyle="round", zorder=6)
    ax.text(
        59.6, 100.6, "Lightweight Takeout Platform  |  天大软工 1 第十组",
        ha="left", va="center", fontproperties=fp(7.8, False), color="#758696", zorder=6,
    )

    # =================================================================
    # LEFT WING: SE1-Scope (Cool TianDa Blue Wing, Full Height)
    # =================================================================
    lx0, lx1 = 0.8, 44.4
    lw_w = lx1 - lx0
    rbox(ax, lx0, 1.0, lw_w, 114.6, r=2.1, fc=BLUE_BG, ec=BLUE_EDGE, lw=1.15, ls=(0, (4.2, 2.4)), zorder=1)
    cutout_wing_header(ax, (lx0 + lx1) / 2, 115.6, "SE1-Scope", "定义与建模", BLUE, BLUE_PALE, BLUE_EDGE,
                       main_w_est=13.5, pill_w=13.4)

    # ---- L1: 四端角色协同矩阵 (y = 83.2 .. 111.4)
    section_header_rule(ax, lx0 + 1.8, lx1 - 1.8, 110.8, "四端角色与需求边界", BLUE_BG, BLUE, "#A5C1D8", 9.2)

    roles = [
        ("顾客端", "选店·外送/自取·券积分", BLUE,       lx0 + 1.8,  100.0),
        ("商家端", "多店·库存限购·接单出餐", BRONZE,     lx0 + 22.3, 100.0),
        ("骑手端", "入驻·抢单取餐·坐标导航", BLUE_MID,   lx0 + 1.8,  90.6),
        ("管理端", "审核·异常仲裁·平台看板", SLATE_DARK, lx0 + 22.3, 90.6),
    ]
    cw_r, ch_r = 19.5, 8.0
    for rname, rdesc, rcol, rx, ry in roles:
        rbox(ax, rx, ry, cw_r, ch_r, r=0.95, fc=WHITE, ec="#CEDEEB", lw=0.7, zorder=3)
        rbox(ax, rx + 0.25, ry + 0.8, 0.9, ch_r - 1.6, r=0.35, fc=rcol, ec="none", zorder=4)
        ax.text(rx + 2.1, ry + 5.45, rname, ha="left", va="center", fontproperties=fp(9.8, True), color=rcol, zorder=5)
        ax.text(rx + 2.1, ry + 2.35, rdesc, ha="left", va="center", fontproperties=fp(7.35, False), color=BODY, zorder=5)

    # Compact 4-KPI stat ribbon (y = 83.0 .. 89.2)
    rbox(ax, lx0 + 1.8, 83.0, lw_w - 3.6, 6.1, r=0.95, fc=WHITE, ec="#C5D8E7", lw=0.7, zorder=3)
    kpis = [
        ("22 项", "用户故事", BLUE),
        ("23 张", "数据表",   BRONZE),
        ("135 个", "REST 接口", BLUE_MID),
        ("17 张", "UML 图",   SLATE_DARK),
    ]
    seg_w = (lw_w - 3.6) / 4.0
    for idx, (val, lbl, col) in enumerate(kpis):
        kx = lx0 + 1.8 + (idx + 0.5) * seg_w
        if idx > 0:
            ax.plot([lx0 + 1.8 + idx * seg_w, lx0 + 1.8 + idx * seg_w], [84.0, 88.1],
                    color="#DCE5EE", lw=0.7, zorder=4)
        ax.text(kx, 87.1, val, ha="center", va="center", fontproperties=fp(9.6, True), color=col, zorder=5)
        ax.text(kx, 84.45, lbl, ha="center", va="center", fontproperties=fp(7.3, False), color=MUTED, zorder=5)

    # ---- L2: REAL Nested Dual-Ring Donut (y = 44.2 .. 80.2)
    section_header_rule(ax, lx0 + 1.8, lx1 - 1.8, 79.8, "需求优先级与业务域双环", BLUE_BG, BLUE, "#A5C1D8", 9.2)

    dcx, dcy = (lx0 + lx1) / 2.0, 61.8
    r_out, w_out = 9.55, 2.55
    r_in,  w_in  = 6.80, 2.70

    inner_vals = [78, 30, 5]
    inner_cols = [BLUE, BLUE_MID, BRONZE]
    inner_lbls = [("P0\n69%", 7.2), ("P1\n27%", 7.0), ("P2", 6.2)]

    outer_vals = [39, 15, 14, 10, 25, 10]
    outer_cols = ["#135C92", "#3179AC", "#5796C1", "#85B5D7", "#C68649", "#A35E24"]
    outer_meta = [
        ("顾客点餐", "39点 (34.5%)", 33.8, 72.2, "left"),
        ("商家履约", "15点 (13.3%)", 34.2, 57.6, "left"),
        ("骑手配送", "14点 (12.4%)", 33.4, 48.6, "left"),
        ("平台治理", "10点 (8.8%)",  11.6, 48.6, "right"),
        ("资产与看板", "25点 (22.1%)", 10.7, 59.6, "right"),
        ("多模态 AI", "10点 (8.8%)",  11.6, 72.2, "right"),
    ]

    tot_pts = float(sum(outer_vals))
    ang_cur = 90.0
    outer_mids = []
    for val, col in zip(outer_vals, outer_cols):
        sweep = 360.0 * val / tot_pts
        t1, t2 = ang_cur - sweep, ang_cur
        ax.add_patch(Wedge((dcx, dcy), r_out, t1, t2, width=w_out,
                           fc=col, ec=WHITE, lw=1.15, zorder=4))
        outer_mids.append(0.5 * (t1 + t2))
        ang_cur = t1

    ang_cur = 90.0
    for val, col, (ilbl, fsz) in zip(inner_vals, inner_cols, inner_lbls):
        sweep = 360.0 * val / tot_pts
        t1, t2 = ang_cur - sweep, ang_cur
        ax.add_patch(Wedge((dcx, dcy), r_in, t1, t2, width=w_in,
                           fc=col, ec=WHITE, lw=1.25, zorder=5))
        mid = math.radians(0.5 * (t1 + t2))
        rm = r_in - w_in * 0.50
        ax.text(dcx + rm * math.cos(mid), dcy + rm * math.sin(mid), ilbl,
                ha="center", va="center", fontproperties=fp(fsz, True), color=WHITE,
                linespacing=1.0, zorder=6)
        ang_cur = t1

    ax.add_patch(Circle((dcx, dcy), r_in - w_in, fc=WHITE, ec="none", zorder=5))
    ax.text(dcx, dcy + 1.15, "113 点", ha="center", va="center", fontproperties=fp(11.0, True), color=BLUE, zorder=6)
    ax.text(dcx, dcy - 1.35, "22 故事", ha="center", va="center", fontproperties=fp(7.8, False), color=MUTED, zorder=6)

    for mid_deg, (t1_lbl, t2_lbl, tx, ty, ha) in zip(outer_mids, outer_meta):
        rad = math.radians(mid_deg)
        p0x, p0y = dcx + (r_out + 0.25) * math.cos(rad), dcy + (r_out + 0.25) * math.sin(rad)
        p1x, p1y = dcx + (r_out + 1.50) * math.cos(rad), dcy + (r_out + 1.50) * math.sin(rad)
        elbow_x = tx - 0.55 if ha == "left" else tx + 0.55
        ax.plot([p0x, p1x, elbow_x], [p0y, p1y, ty], color="#90A4B8", lw=0.72, zorder=5)
        ax.add_patch(Circle((p0x, p0y), 0.32, fc=BLUE_MID, ec="none", zorder=6))
        ax.text(tx, ty + 1.15, t1_lbl, ha=ha, va="center", fontproperties=fp(7.9, True), color=INK, zorder=6)
        ax.text(tx, ty - 1.10, t2_lbl, ha=ha, va="center", fontproperties=fp(6.9, False), color=MUTED, zorder=6)

    # ---- L3: REAL 4-Tier Tapered Architectural Pyramid (y = 2.8 .. 43.2)
    section_header_rule(ax, lx0 + 1.8, lx1 - 1.8, 42.6, "四层系统架构金字塔", BLUE_BG, BLUE, "#A5C1D8", 9.2)

    px_c = 11.3
    py_base, py_top = 11.2, 39.2
    total_ph = py_top - py_base
    half_base = 8.6
    gap_p = 0.72
    n_tiers = 4
    tier_h = (total_ph - gap_p * (n_tiers - 1)) / n_tiers

    tiers = [
        ("数据持久层", "MySQL 8 (23表)·条件更新与快照", BLUE),
        ("领域服务层", "计价结算·订单与配送状态机",     "#226A9E"),
        ("安全接入层", "Spring Security·JWT 角色鉴权",  "#548EB9"),
        ("表现层",     "Vue 3 SPA·33 视图·四套主题",    BRONZE),
    ]
    for i, (tname, tdesc, tcol) in enumerate(tiers):
        yb = py_base + i * (tier_h + gap_p)
        yt = yb + tier_h
        w_bot = half_base * (1.0 - 0.76 * (yb - py_base) / total_ph)
        w_top = half_base * (1.0 - 0.76 * (yt - py_base) / total_ph)
        if i == n_tiers - 1:
            w_top = 2.35  # wider truncated crown so 表现层 fits boldly
        poly = Polygon(
            [[px_c - w_bot, yb], [px_c + w_bot, yb], [px_c + w_top, yt], [px_c - w_top, yt]],
            closed=True, fc=tcol, ec=WHITE, lw=0.75, zorder=4,
        )
        ax.add_patch(poly)
        ym = 0.5 * (yb + yt)
        ax.text(px_c, ym, tname, ha="center", va="center",
                fontproperties=fp(8.0 if i < 3 else 7.6, True), color=WHITE, zorder=5)

        w_mid = 0.5 * (w_bot + w_top)
        ex0 = px_c + w_mid + 0.35
        ex1 = 21.6
        ax.plot([ex0, ex1], [ym, ym], color="#98B0C5", lw=0.75, ls=(0, (2.0, 1.5)), zorder=4)
        ax.add_patch(Circle((ex1, ym), 0.44, fc=tcol, ec=WHITE, lw=0.5, zorder=5))
        rbox(ax, 22.4, yb + 0.15, 20.2, tier_h - 0.3, r=0.75, fc=WHITE, ec="#D1DFEB", lw=0.6, zorder=3)
        ax.text(23.3, ym + 1.15, tname, ha="left", va="center", fontproperties=fp(8.1, True), color=tcol, zorder=5)
        ax.text(23.3, ym - 1.25, tdesc, ha="left", va="center", fontproperties=fp(6.85, False), color=BODY, zorder=5)

    # Bottom external-service decoupling bar inside left wing
    rbox(ax, lx0 + 1.8, 2.8, lw_w - 3.6, 6.2, r=0.95, fc=WHITE, ec=BRONZE_EDGE, lw=0.75, ls="--", zorder=3)
    ax.text((lx0 + lx1) / 2, 7.1, "外部能力解耦层·超时隔离与本地降级",
            ha="center", va="center", fontproperties=fp(8.0, True), color=BRONZE, zorder=4)
    ax.text((lx0 + lx1) / 2, 4.4, "DeepSeek 对话·DashScope 识菜语音·高德地图",
            ha="center", va="center", fontproperties=fp(7.2, False), color=MUTED, zorder=4)

    # =================================================================
    # CENTER STAGE: SE1-Process (Nested Beneath Brand Crest)
    # =================================================================
    cx0, cx1 = 46.0, 94.0
    cw_c = cx1 - cx0
    rbox(ax, cx0, 1.0, cw_c, 94.4, r=2.1, fc="#FAFCFE", ec="#92ADC3", lw=1.15, ls=(0, (4.2, 2.4)), zorder=1)
    cutout_wing_header(ax, (cx0 + cx1) / 2, 95.4, "SE1-Process", "过程与主线", BLUE, BLUE_PALE, BLUE_EDGE,
                       main_w_est=16.5, pill_w=13.4)

    # ---- C1: Two Embedded Native Vector Mini-Charts (y = 57.0 .. 91.2)
    c1_x0, c1_w = cx0 + 1.6, 25.4
    c1_y0, c1_h = 57.0, 34.2
    rbox(ax, c1_x0, c1_y0, c1_w, c1_h, r=1.1, fc=WHITE, ec="#CDDCE9", lw=0.75, zorder=2)
    rbox(ax, c1_x0 + 0.15, c1_y0 + c1_h - 4.8, c1_w - 0.3, 4.65, r=0.95, fc=BLUE_PALE, ec="none", zorder=3)
    ax.text(c1_x0 + 1.1, c1_y0 + c1_h - 2.45, "故事点燃尽 (118→0)",
            ha="left", va="center", fontproperties=fp(8.4, True), color=BLUE, zorder=4)
    ax.text(c1_x0 + c1_w - 1.0, c1_y0 + c1_h - 2.45, "238/230 h",
            ha="right", va="center", fontproperties=fp(7.8, True), color=BRONZE, zorder=4)

    bx0, by0, bw, bh = (c1_x0 + 3.4) / W, (c1_y0 + 3.8) / H, (c1_w - 4.4) / W, (c1_h - 10.2) / H
    ax_bd = fig.add_axes([bx0, by0, bw, bh], zorder=10)
    days = np.arange(1, 20)
    pts = np.array([118,115,108,104,96,88,76,68,60,54,45,36,30,22,12,6,3,1,0], dtype=float)
    ideal = np.linspace(118, 0, 19)
    ax_bd.axvspan(1, 7.5, color=BLUE, alpha=0.055, zorder=0)
    ax_bd.axvspan(7.5, 12.5, color=BLUE_MID, alpha=0.06, zorder=0)
    ax_bd.axvspan(12.5, 19, color=BRONZE, alpha=0.075, zorder=0)
    ax_bd.fill_between(days, ideal, pts, where=(pts >= ideal), interpolate=True, color=BRONZE, alpha=0.14, zorder=1)
    ax_bd.fill_between(days, ideal, pts, where=(pts <= ideal), interpolate=True, color=BLUE, alpha=0.13, zorder=1)
    ax_bd.plot(days, ideal, ls="--", color="#8C9EAE", lw=1.05, label="基准", zorder=2)
    ax_bd.plot(days, pts, color=BLUE, lw=1.8, marker="o", ms=2.6, mfc=WHITE, mew=1.0, label="实际", zorder=4)
    for d, v, lbl, ox, oy in [(7, 76, "M2", 1.3, 11), (12, 36, "S2末", -2.2, -16), (15, 12, "M3", 1.4, 17), (19, 0, "M4", -1.1, 15)]:
        ax_bd.scatter([d], [v], marker="D", s=18, color=BRONZE if d in (12, 15) else BLUE, zorder=6)
        ax_bd.text(d + ox, v + oy, lbl, fontproperties=fp(6.8, True), color=INK, ha="center", va="center", zorder=7)
    ax_bd.text(4.2, 124, "S1·42点", ha="center", fontproperties=fp(6.8, True), color=BLUE)
    ax_bd.text(10.0, 124, "S2·40点", ha="center", fontproperties=fp(6.8, True), color=BLUE_MID)
    ax_bd.text(15.8, 124, "S3·36点", ha="center", fontproperties=fp(6.8, True), color=BRONZE)
    ax_bd.set_xlim(0.8, 19.7)
    ax_bd.set_ylim(-6, 134)
    ax_bd.set_xticks([1, 7, 12, 15, 19])
    ax_bd.set_xticklabels(["9.1", "9.7", "9.12", "9.15", "9.19"], fontproperties=fp(6.8), color=MUTED)
    ax_bd.set_yticks([0, 40, 80, 120])
    ax_bd.set_yticklabels(["0", "40", "80", "120"], fontproperties=fp(6.8), color=MUTED)
    ax_bd.grid(axis="y", color="#E6EDF3", lw=0.55)
    ax_bd.spines["top"].set_visible(False)
    ax_bd.spines["right"].set_visible(False)
    ax_bd.spines["left"].set_color("#8E9FAF")
    ax_bd.spines["bottom"].set_color("#8E9FAF")
    ax_bd.spines["left"].set_linewidth(0.65)
    ax_bd.spines["bottom"].set_linewidth(0.65)
    ax_bd.tick_params(length=2.2, width=0.6, pad=1.8)
    ax_bd.legend(loc="lower left", bbox_to_anchor=(0.03, 0.02), frameon=False, prop=fp(6.6, True), handlelength=1.2, labelspacing=0.25, borderaxespad=0.2)
    ax_bd.set_facecolor(WHITE)

    # Right Mini-Card: EVM Performance + Process Metrics
    c2_x0, c2_w = c1_x0 + c1_w + 1.2, cw_c - 3.2 - c1_w - 1.2  # width 18.2
    rbox(ax, c2_x0, c1_y0, c2_w, c1_h, r=1.1, fc=WHITE, ec="#E3CEB6", lw=0.75, zorder=2)
    rbox(ax, c2_x0 + 0.15, c1_y0 + c1_h - 4.8, c2_w - 0.3, 4.65, r=0.95, fc=BRONZE_PALE, ec="none", zorder=3)
    ax.text(c2_x0 + 1.0, c1_y0 + c1_h - 2.45, "挣值绩效",
            ha="left", va="center", fontproperties=fp(8.4, True), color=BRONZE, zorder=4)
    ax.text(c2_x0 + c2_w - 0.9, c1_y0 + c1_h - 2.45, "CMM 3",
            ha="right", va="center", fontproperties=fp(7.6, True), color=BLUE, zorder=4)

    ex0, ey0, ew, eh = (c2_x0 + 3.4) / W, (c1_y0 + 11.6) / H, (c2_w - 4.1) / W, (c1_h - 17.8) / H
    ax_ev = fig.add_axes([ex0, ey0, ew, eh], zorder=10)
    cps = np.array([0, 1, 2])
    spi = np.array([1.02, 1.08, 1.00])
    cpi = np.array([0.99, 1.05, 0.97])
    ax_ev.axhspan(0.95, 1.05, color=BLUE, alpha=0.095, zorder=0)
    ax_ev.axhline(1.00, color="#64748B", ls="--", lw=0.8, zorder=1)
    ax_ev.plot(cps, spi, color=BLUE, lw=1.6, marker="o", ms=3.8, mfc=WHITE, mew=1.2, label="SPI", zorder=3)
    ax_ev.plot(cps, cpi, color=BRONZE, lw=1.6, marker="s", ms=3.5, mfc=WHITE, mew=1.2, label="CPI", zorder=3)
    ax_ev.text(2.10, 1.012, "1.00", fontproperties=fp(6.6, True), color=BLUE, ha="left", va="center")
    ax_ev.text(2.10, 0.964, "0.97", fontproperties=fp(6.6, True), color=BRONZE, ha="left", va="center")
    ax_ev.set_xlim(-0.28, 2.75)
    ax_ev.set_ylim(0.92, 1.15)
    ax_ev.set_xticks([0, 1, 2])
    ax_ev.set_xticklabels(["S1", "S2", "S3"], fontproperties=fp(6.8), color=MUTED)
    ax_ev.set_yticks([0.95, 1.00, 1.05, 1.10])
    ax_ev.set_yticklabels(["0.95", "1.00", "1.05", "1.10"], fontproperties=fp(6.4), color=MUTED)
    ax_ev.spines["top"].set_visible(False)
    ax_ev.spines["right"].set_visible(False)
    ax_ev.spines["left"].set_color("#8E9FAF")
    ax_ev.spines["bottom"].set_color("#8E9FAF")
    ax_ev.spines["left"].set_linewidth(0.65)
    ax_ev.spines["bottom"].set_linewidth(0.65)
    ax_ev.tick_params(length=2.0, width=0.6, pad=1.6)
    ax_ev.legend(loc="upper center", bbox_to_anchor=(0.48, 1.06), ncol=2, frameon=False,
                 prop=fp(6.6, True), handlelength=1.1, columnspacing=0.8)
    ax_ev.set_facecolor(WHITE)

    ax.plot([c2_x0 + 1.0, c2_x0 + c2_w - 1.0], [c1_y0 + 8.0, c1_y0 + 8.0], color="#EAE0D4", lw=0.7, zorder=3)
    pstats = [("265", "提交", BLUE), ("34", "评审PR", BRONZE), ("9次", "组会", BLUE_MID)]
    sw2 = (c2_w - 1.2) / 3.0
    for idx, (pv, pl, pc) in enumerate(pstats):
        px = c2_x0 + 0.6 + (idx + 0.5) * sw2
        ax.text(px, c1_y0 + 5.35, pv, ha="center", va="center", fontproperties=fp(9.4, True), color=pc, zorder=4)
        ax.text(px, c1_y0 + 2.35, pl, ha="center", va="center", fontproperties=fp(6.9, False), color=MUTED, zorder=4)

    # ---- C2: "一笔订单" 8-Stage Metro Spine & Consistency Mechanisms (y = 22.8 .. 54.8)
    m_x0, m_w = cx0 + 1.6, cw_c - 3.2
    m_y0, m_h = 22.8, 32.0
    rbox(ax, m_x0, m_y0, m_w, m_h, r=1.1, fc=WHITE, ec="#C6D9E8", lw=0.8, zorder=2)
    rbox(ax, m_x0 + 0.15, m_y0 + m_h - 4.9, m_w - 0.3, 4.75, r=0.95, fc=BLUE_PALE, ec="none", zorder=3)
    ax.text(m_x0 + 1.2, m_y0 + m_h - 2.5, "“一笔订单”八态履约主线",
            ha="left", va="center", fontproperties=fp(9.2, True), color=BLUE, zorder=4)
    ax.text(m_x0 + m_w - 1.1, m_y0 + m_h - 2.5, "四端共号·状态机受控",
            ha="right", va="center", fontproperties=fp(7.6, False), color=MUTED, zorder=4)

    rail_y = m_y0 + 18.7
    xs_nodes = np.linspace(m_x0 + 2.85, m_x0 + m_w - 2.85, 8)
    states = [
        ("0", "待支付", BLUE),
        ("1", "待接单", BRONZE),
        ("2", "制作中", BRONZE),
        ("3", "待抢单", BLUE_MID),
        ("4", "待取餐", BLUE_MID),
        ("5", "配送中", BLUE_MID),
        ("6", "已送达", BLUE_MID),
        ("7", "已完成", BLUE),
    ]
    for k in range(7):
        ax.annotate(
            "", xy=(xs_nodes[k + 1] - 1.78, rail_y), xytext=(xs_nodes[k] + 1.78, rail_y),
            arrowprops=dict(arrowstyle="-|>,head_width=0.15,head_length=0.24", color="#7993A8", lw=1.1),
            zorder=4,
        )
    spans = [
        (0, 0, "顾客", BLUE),
        (1, 2, "商家接单出餐", BRONZE),
        (3, 6, "骑手抢单·取餐·配送", BLUE_MID),
        (7, 7, "确认", BLUE),
    ]
    for i0, i1, slbl, scol in spans:
        x_l = xs_nodes[i0] - 1.35
        x_r = xs_nodes[i1] + 1.35
        by = rail_y + 2.75
        ax.plot([x_l, x_r], [by, by], color=scol, lw=1.5, solid_capstyle="round", zorder=4)
        ax.text(0.5 * (x_l + x_r), by + 1.75, slbl, ha="center", va="center",
                fontproperties=fp(7.4, True), color=scol, zorder=5)

    for (num, sname, scol), nx in zip(states, xs_nodes):
        ax.add_patch(Circle((nx, rail_y), 1.68, fc=scol, ec=WHITE, lw=0.85, zorder=6))
        ax.text(nx, rail_y + 0.04, num, ha="center", va="center",
                fontproperties=fp(8.2, True), color=WHITE, zorder=7)
        ax.text(nx, rail_y - 3.05, sname, ha="center", va="center",
                fontproperties=fp(7.25, True), color=INK, zorder=6)

    # Symmetric dashed bronze self-pickup arc: 2 -> 4 -> 7
    ay_arc = rail_y - 4.7
    ax.add_patch(FancyArrowPatch(
        (xs_nodes[2], ay_arc), (xs_nodes[4] - 0.25, ay_arc),
        connectionstyle="arc3,rad=0.21",
        arrowstyle="-|>,head_width=1.7,head_length=2.5",
        color=BRONZE, lw=1.0, ls="--", zorder=5,
    ))
    ax.add_patch(FancyArrowPatch(
        (xs_nodes[4] + 0.25, ay_arc), (xs_nodes[7], ay_arc),
        connectionstyle="arc3,rad=0.17",
        arrowstyle="-|>,head_width=1.7,head_length=2.5",
        color=BRONZE, lw=1.0, ls="--", zorder=5,
    ))
    ax.add_patch(Circle((xs_nodes[4], ay_arc), 0.35, fc=BRONZE, ec=WHITE, lw=0.4, zorder=6))
    ax.text(0.5 * (xs_nodes[3] + xs_nodes[6]), rail_y - 9.25, "自取捷径 2 → 4 → 7",
            ha="center", va="center", fontproperties=fp(7.2, True), color=BRONZE,
            bbox=dict(fc=WHITE, ec="none", pad=0.6), zorder=6)

    # Bottom mechanism pills inside C2 card
    sub_w = (m_w - 3.2) / 2.0
    rbox(ax, m_x0 + 1.0, m_y0 + 1.2, sub_w, 6.7, r=0.85, fc=BLUE_BG, ec="#C4D8E8", lw=0.65, zorder=3)
    ax.text(m_x0 + 1.9, m_y0 + 6.0, "交易一致性机制", ha="left", va="center", fontproperties=fp(7.9, True), color=BLUE, zorder=4)
    ax.text(m_x0 + 1.9, m_y0 + 3.1, "条件扣减·幂等防重·成交快照", ha="left", va="center", fontproperties=fp(7.05, False), color=BODY, zorder=4)

    rbox(ax, m_x0 + 2.2 + sub_w, m_y0 + 1.2, sub_w, 6.7, r=0.85, fc=BRONZE_BG, ec="#E2C9AC", lw=0.65, zorder=3)
    ax.text(m_x0 + 3.1 + sub_w, m_y0 + 6.0, "异常与取消闭环", ha="left", va="center", fontproperties=fp(7.9, True), color=BRONZE, zorder=4)
    ax.text(m_x0 + 3.1 + sub_w, m_y0 + 3.1, "8 取消退资产·9 管理员仲裁", ha="left", va="center", fontproperties=fp(7.05, False), color=BODY, zorder=4)

    # ---- C3: 双维 AI 赋能与信任边界护栏 (y = 2.8 .. 20.8)
    a_x0, a_w = cx0 + 1.6, cw_c - 3.2
    a_y0, a_h = 2.8, 18.0
    rbox(ax, a_x0, a_y0, a_w, a_h, r=1.1, fc=WHITE, ec="#C8D6E2", lw=0.8, zorder=2)
    section_header_rule(ax, a_x0 + 1.2, a_x0 + a_w - 1.2, a_y0 + a_h - 2.3,
                        "双维 AI 赋能与信任边界隔离", WHITE, SLATE_DARK, "#CBD5E1", 8.8)

    wing_w = 17.6
    rbox(ax, a_x0 + 1.1, a_y0 + 1.3, wing_w, 12.0, r=0.85, fc=BLUE_BG, ec=BLUE_EDGE, lw=0.7, zorder=3)
    ax.text(a_x0 + 1.1 + wing_w / 2, a_y0 + 11.1, "研发期·人机结对",
            ha="center", va="center", fontproperties=fp(8.4, True), color=BLUE, zorder=4)
    ax.text(a_x0 + 1.1 + wing_w / 2, a_y0 + 7.5, "核查→草稿→人工审计",
            ha="center", va="center", fontproperties=fp(7.2, False), color=BODY, zorder=4)
    rbox(ax, a_x0 + 2.0, a_y0 + 2.1, wing_w - 1.8, 3.3, r=0.65, fc=WHITE, ec="#C4D8E8", lw=0.55, zorder=4)
    ax.text(a_x0 + 1.1 + wing_w / 2, a_y0 + 3.75, "PR 复核 + 575 门禁",
            ha="center", va="center", fontproperties=fp(7.2, True), color=BLUE_MID, zorder=5)

    # Center vertical trust-boundary shield pillar with isolation ticks
    mid_x = a_x0 + a_w / 2
    rbox(ax, mid_x - 3.1, a_y0 + 1.6, 6.2, 11.4, r=0.85, fc=SLATE_DARK, ec="none", zorder=4)
    ax.text(mid_x, a_y0 + 9.2, "信任", ha="center", va="center", fontproperties=fp(7.9, True), color=WHITE, zorder=5)
    ax.text(mid_x, a_y0 + 6.7, "边界", ha="center", va="center", fontproperties=fp(7.9, True), color=WHITE, zorder=5)
    ax.text(mid_x, a_y0 + 3.7, "脱事务", ha="center", va="center", fontproperties=fp(6.8, True), color=BRONZE_LIGHT, zorder=5)
    # Minimalist double guardrail accent lines flanking the center pillar
    ax.plot([mid_x - 3.55, mid_x - 3.55], [a_y0 + 3.0, a_y0 + 11.6], color=BLUE, lw=1.0, ls=":", zorder=4)
    ax.plot([mid_x + 3.55, mid_x + 3.55], [a_y0 + 3.0, a_y0 + 11.6], color=BRONZE, lw=1.0, ls=":", zorder=4)

    rx_ai = a_x0 + a_w - 1.1 - wing_w
    rbox(ax, rx_ai, a_y0 + 1.3, wing_w, 12.0, r=0.85, fc=BRONZE_BG, ec=BRONZE_EDGE, lw=0.7, zorder=3)
    ax.text(rx_ai + wing_w / 2, a_y0 + 11.1, "运行时·多模态点餐",
            ha="center", va="center", fontproperties=fp(8.4, True), color=BRONZE, zorder=4)
    ax.text(rx_ai + wing_w / 2, a_y0 + 7.5, "问答·推荐·识菜·语音",
            ha="center", va="center", fontproperties=fp(7.2, False), color=BODY, zorder=4)
    rbox(ax, rx_ai + 0.9, a_y0 + 2.1, wing_w - 1.8, 3.3, r=0.65, fc=WHITE, ec="#E3C9AD", lw=0.55, zorder=4)
    ax.text(rx_ai + wing_w / 2, a_y0 + 3.75, "10 s 超时本地降级",
            ha="center", va="center", fontproperties=fp(7.2, True), color=BRONZE, zorder=5)

    # =================================================================
    # RIGHT WING: SE1-System (Warm Academic Bronze Wing, Full Height)
    # =================================================================
    rx0, rx1 = 95.6, 139.2
    rw_w = rx1 - rx0
    rbox(ax, rx0, 1.0, rw_w, 114.6, r=2.1, fc=BRONZE_BG, ec=BRONZE_EDGE, lw=1.15, ls=(0, (4.2, 2.4)), zorder=1)
    cutout_wing_header(ax, (rx0 + rx1) / 2, 115.6, "SE1-System", "实机与交付", BRONZE, BRONZE_PALE, BRONZE_EDGE,
                       main_w_est=15.0, pill_w=13.4)

    # ---- R1: 3 Crisp Framed Mobile Role Screenshots (y = 80.6 .. 111.4)
    section_header_rule(ax, rx0 + 1.8, rx1 - 1.8, 110.8, "四端主流程实机运行界面", BRONZE_BG, BRONZE, "#DAB995", 9.2)

    im_cust  = rounded_crop_image(os.path.join(SCR_DIR, "ui-customer-home.png"), radius_frac=0.04)
    im_merch = rounded_crop_image(os.path.join(SCR_DIR, "ui-merchant-workbench.png"), radius_frac=0.04)
    im_rider = rounded_crop_image(os.path.join(SCR_DIR, "ui-rider-dashboard.png"), radius_frac=0.04)
    # Full vertical smart-crop (0..1290) preserves bottom nav cleanly with zero grey margins
    im_admin = rounded_crop_image(os.path.join(SCR_DIR, "ui-admin-home.png"), crop_box=(440, 0, 1480, 1290), radius_frac=0.03)
    im_ai    = rounded_crop_image(os.path.join(SCR_DIR, "ui-ai-chat-qa.png"), radius_frac=0.04)

    pw_m, ph_m = 12.3, 23.2
    gap_m = (rw_w - 3.6 - 3 * pw_m) / 2.0
    ym_top = 84.4
    place_device_frame(ax, im_cust,  rx0 + 1.8,                    ym_top, pw_m, ph_m, "顾客点餐",   "①", chrome="phone", caption_col=BLUE)
    place_device_frame(ax, im_merch, rx0 + 1.8 + pw_m + gap_m,     ym_top, pw_m, ph_m, "商家工作台", "②", chrome="phone", caption_col=BRONZE)
    place_device_frame(ax, im_rider, rx0 + 1.8 + 2*(pw_m + gap_m), ym_top, pw_m, ph_m, "骑手配送",   "③", chrome="phone", caption_col=BLUE_MID)

    # ---- R2: Admin Dashboard (Browser Frame) + Multimodal AI (Phone Frame)
    section_header_rule(ax, rx0 + 1.8, rx1 - 1.8, 78.6, "平台治理看板与多模态 AI 助手", BRONZE_BG, BRONZE, "#DAB995", 9.2)

    yb_top = 46.8
    place_device_frame(ax, im_admin, rx0 + 1.8,        yb_top, 22.8, 28.6, "管理端数据看板", "④", chrome="browser", caption_col=SLATE_DARK)
    place_device_frame(ax, im_ai,    rx0 + 1.8 + 24.8, yb_top, 15.2, 28.6, "多模态 AI 助手", "⑤", chrome="phone",   caption_col=BRONZE)

    # ---- R3: Quality Gate (575/575) + Delivery Evidence + Dark Footer Pill (y = 2.8 .. 41.8)
    section_header_rule(ax, rx0 + 1.8, rx1 - 1.8, 41.4, "质量门禁与可复现交付闭环", BRONZE_BG, BRONZE, "#DAB995", 9.2)

    rbox(ax, rx0 + 1.8, 27.2, rw_w - 3.6, 11.8, r=1.0, fc=WHITE, ec="#E2CEB8", lw=0.75, zorder=3)
    ax.text(rx0 + 3.0, 36.4, "自动化回归门禁", ha="left", va="center", fontproperties=fp(8.8, True), color=INK, zorder=4)
    ax.text(rx1 - 3.0, 36.4, "575 / 575 (100%)", ha="right", va="center", fontproperties=fp(9.2, True), color=BLUE, zorder=4)

    bar_x, bar_y, bar_w, bar_h = rx0 + 3.0, 28.8, rw_w - 6.0, 5.4
    w_be = bar_w * (340.0 / 575.0)
    w_fe = bar_w - w_be
    rbox(ax, bar_x, bar_y, w_be, bar_h, r=0.85, fc=BLUE, ec="none", zorder=4)
    ax.add_patch(mpatches.Rectangle((bar_x + w_be - 0.85, bar_y), 0.85, bar_h, fc=BLUE, ec="none", zorder=4))
    rbox(ax, bar_x + w_be, bar_y, w_fe, bar_h, r=0.85, fc=BRONZE, ec="none", zorder=4)
    ax.add_patch(mpatches.Rectangle((bar_x + w_be, bar_y), 0.85, bar_h, fc=BRONZE, ec="none", zorder=4))
    ax.plot([bar_x + w_be, bar_x + w_be], [bar_y, bar_y + bar_h], color=WHITE, lw=1.3, zorder=5)

    ax.text(bar_x + w_be / 2, bar_y + bar_h / 2, "后端 340·53 类",
            ha="center", va="center", fontproperties=fp(8.1, True), color=WHITE, zorder=6)
    ax.text(bar_x + w_be + w_fe / 2, bar_y + bar_h / 2, "前端 235·28 文件",
            ha="center", va="center", fontproperties=fp(8.1, True), color=WHITE, zorder=6)

    ev_items = [
        ("40.8 KLOC", "447 源码与测试文件",   BLUE,       rx0 + 1.8,  18.6),
        ("12 / 12",   "缺陷与风险全量闭环",   BRONZE,     rx0 + 22.3, 18.6),
        ("25 张实证", "跨组双机实机验收截图", BLUE_MID,   rx0 + 1.8,  10.8),
        ("MySQL 8",   "独立 8.0.46 容器库",   SLATE_DARK, rx0 + 22.3, 10.8),
    ]
    ew_c, eh_c = 19.5, 6.7
    for ev_v, ev_d, ev_c, ex, ey in ev_items:
        rbox(ax, ex, ey, ew_c, eh_c, r=0.9, fc=WHITE, ec="#E3D2BE", lw=0.65, zorder=3)
        ax.text(ex + 1.3, ey + 4.5, ev_v, ha="left", va="center", fontproperties=fp(9.4, True), color=ev_c, zorder=4)
        ax.text(ex + 1.3, ey + 1.85, ev_d, ha="left", va="center", fontproperties=fp(7.1, False), color=MUTED, zorder=4)

    rbox(ax, rx0 + 1.8, 2.8, rw_w - 3.6, 6.2, r=1.1, fc=SLATE_DARK, ec="none", zorder=4)
    ax.text((rx0 + rx1) / 2, 5.9, "Docker Compose 一键冷启动·四端联调·全程可复现",
            ha="center", va="center", fontproperties=fp(8.4, True), color=WHITE, zorder=5)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    fig.savefig(OUT_PATH, format="pdf", dpi=300)
    plt.close(fig)
    print(f"Generated {OUT_PATH}")


if __name__ == "__main__":
    build_teaser()
