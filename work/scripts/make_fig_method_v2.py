"""PRISMA + Snowballing flow diagram for the XAI × MU Review.
Generates: overleaf_outline_dev/figures/fig_method_v2.pdf (+ .png)
Extends make_fig_method.py with the multi-API snowballing section."""
import json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
note = re.sub(r"\s+", " ", open(f"{P}/overleaf_outline_dev/supplementary.tex").read())
for s in ["30 Boolean queries", "26 queries", "87 foundational papers",
          "34 papers from arXiv", "1,859 records", "598 records",
          "208 records were selected", "207 studies",
          "116 core studies (113", "34 studies on unlearning methods",
          "21 on models and application settings", "14 benchmark studies",
          "12 on privacy, security and governance", "10 previous surveys",
          "1,502 records"]:
    assert s in note, f"Missing in supplementary.tex: {s}"

rm = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(rm["rows"], rm["row_totals"]))
stage = {
    "Before": rt["Localize"],
    "During": sum(rt[k] for k in ["Guide: attribution and saliency",
                                    "Guide: influence and data attribution",
                                    "Guide: SAEs and concepts", "Monitor"]),
    "After": sum(rt[k] for k in ["Diagnose representations",
                                   "Verify and audit",
                                   "Stress-test residual knowledge"]),
    "Across": sum(rt[k] for k in ["Mechanistic analysis",
                                    "Unlearning used for explanation"]),
}
assert sum(stage.values()) == 116

# ── Colors ──
INK    = "#1a2332"
GREY   = "#5a6a7e"
BLUE   = "#2563eb"
ORANGE = "#c4651a"
PURPLE = "#7c3aed"
GREEN  = "#059669"
TEAL   = "#0d9488"
RUBY   = "#a61040"
MUTED  = "#94a3b8"
# API colors
OA_C   = "#2f73d9"
AX_C   = "#c0392b"
S2_C   = "#0d8a80"
OC_C   = "#8344cc"
CN_C   = "#c4651a"
GOLD   = "#d97706"
# Dark bg for snowballing
DARK   = "#0b1221"
DARK2  = "#111d30"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})

# Taller figure to fit snowballing
fig = plt.figure(figsize=(7.2, 9.5))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 14.4)
ax.set_ylim(0, 19.0)
ax.axis("off")
fig.patch.set_facecolor("white")

def rbox(x, y, w, h, fc, ec, lw=1.0, z=2, alpha=1.0):
    p = FancyBboxPatch((x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.14",
        fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha)
    ax.add_patch(p)
    return p

def numbox(x, y, w, h, fc, ec, num, cap, numsize=11):
    rbox(x, y, w, h, fc, ec)
    ax.text(x + w/2, y + h - 0.33, num, ha="center", va="center",
            fontsize=numsize, fontweight="bold", color=ec, zorder=3)
    ax.text(x + w/2, y + (h - 0.62)/2 + 0.04, cap, ha="center", va="center",
            fontsize=5.9, color=INK, zorder=3, linespacing=1.12)

def arrow(x0, y0, x1, y1, c=GREY, lw=1.1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
        arrowprops=dict(arrowstyle="-|>", color=c, lw=lw,
                        shrinkA=0, shrinkB=0), zorder=1)

def darrow(x0, y0, x1, y1, c=GREY, lw=1.0):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
        arrowprops=dict(arrowstyle="-|>", color=c, lw=lw,
                        shrinkA=0, shrinkB=0, linestyle="dashed"), zorder=1)

# Y offsets (bottom-up coordinate, higher y = higher on page)
Y_TITLE = 18.3
Y_IDENT = 15.5   # identification phase top
Y_SCREEN = 11.5  # screening phase top
Y_SNOW   = 5.0   # snowballing phase top
Y_INCL   = 0.3   # inclusion phase top

# ════════════════════════════════════════════════════════════
# TITLE
# ════════════════════════════════════════════════════════════
ax.text(7.2, Y_TITLE + 0.4, "Collection and selection of the literature reviewed",
        ha="center", va="center", fontsize=11, fontweight="bold", color=INK)
ax.text(7.2, Y_TITLE, "Searched on 13 October 2026  ·  Snowballing completed 1 November 2026",
        ha="center", va="center", fontsize=6.5, color=GREY, style="italic")

# ════════════════════════════════════════════════════════════
# PHASE LABELS (vertical sidebar)
# ════════════════════════════════════════════════════════════
phases = [
    (Y_IDENT + 0.7, 2.6, "Identification", "#dae8fc", BLUE),
    (Y_SCREEN + 0.6, 4.5, "Screening",     "#e1d5e7", PURPLE),
    (Y_SNOW + 0.3,   5.5, "Snowballing",   "#fef3cd", GOLD),
    (Y_INCL + 0.2,   4.8, "Inclusion",     "#d5e8d4", GREEN),
]
for yc, h, lab, fc, tc in phases:
    ax.add_patch(FancyBboxPatch((0.08, yc - h/2), 0.42, h,
        boxstyle="round,pad=0,rounding_size=0.1", fc=fc, ec="none", alpha=0.5))
    ax.text(0.29, yc, lab, rotation=90, ha="center", va="center",
            fontsize=6.6, fontweight="bold", color=tc)

# ════════════════════════════════════════════════════════════
# IDENTIFICATION
# ════════════════════════════════════════════════════════════
for x, name, txt, col in [
    (0.8, "OpenAlex", "30 Boolean queries on\ntitles and abstracts\n+ 87 foundational papers\nby exact-title search", OA_C),
    (4.1, "arXiv API", "26 queries on abstracts\n+ 34 papers by\nexact-title search", AX_C)]:
    rbox(x, Y_IDENT - 0.7, 3.0, 1.5, "white", col)
    ax.add_patch(FancyBboxPatch((x, Y_IDENT + 0.5), 3.0, 0.3,
        boxstyle="round,pad=0,rounding_size=0.14", fc=col, ec="none", zorder=2.5))
    ax.text(x + 1.5, Y_IDENT + 0.65, name, ha="center", va="center",
            color="white", fontweight="bold", fontsize=6.8, zorder=3)
    ax.text(x + 1.5, Y_IDENT - 0.1, txt, ha="center", va="center",
            fontsize=5.9, color=INK, zorder=3, linespacing=1.12)

# merge lines
MX, MW = 2.2, 3.6
MC = MX + MW/2
arrow(2.3, Y_IDENT - 0.7, MC - 0.5, Y_IDENT - 1.3)
arrow(5.6, Y_IDENT - 0.7, MC + 0.5, Y_IDENT - 1.3)

# ════════════════════════════════════════════════════════════
# SCREENING
# ════════════════════════════════════════════════════════════
# 1,859
numbox(MX, Y_SCREEN + 2.3, MW, 1.0, "#EAF1FA", OA_C, "1,859",
       "records after merging identical titles")
# side branch to 1,502
arrow(MX + MW, Y_SCREEN + 2.8, 7.6, Y_SCREEN + 2.8)
numbox(7.6, Y_SCREEN + 2.3, 3.75, 1.0, "#F2F4F7", "#4A5568", "1,502",
       "with an unlearning and a machine-learning\nterm: used for the yearly counts")
# arrow down
arrow(MC, Y_SCREEN + 2.3, MC, Y_SCREEN + 1.8)
# 598
numbox(MX, Y_SCREEN + 0.5, MW, 1.3, "#F3EEF9", PURPLE, "598",
       "with an unlearning and an explainability\nterm; screened by title and abstract\nfor candidate core studies")
ax.text(MC - 0.15, Y_SCREEN + 0.15, "+ background, benchmark,\nmodel and governance studies\nfrom the full collection",
        fontsize=5.5, color=GREY, va="center", ha="right", style="italic")
# arrow down
arrow(MC, Y_SCREEN + 0.5, MC, Y_SCREEN - 0.05)
# 208
numbox(MX, Y_SCREEN - 1.45, MW, 1.4, "#EAF5EA", GREEN, "208",
       "records selected (207 studies; a\npreprint and its published version\ncounted once)", numsize=13)

# ════════════════════════════════════════════════════════════
# SNOWBALLING — the centerpiece
# ════════════════════════════════════════════════════════════
SNOW_L, SNOW_R = 0.6, 14.0
SNOW_B, SNOW_T = Y_SNOW - 0.3, Y_SNOW + 5.3
# Dark background
ax.add_patch(FancyBboxPatch((SNOW_L, SNOW_B), SNOW_R - SNOW_L, SNOW_T - SNOW_B,
    boxstyle="round,pad=0,rounding_size=0.2", fc=DARK, ec="#1a2d4a", lw=1.5, zorder=1.5))

# Subtle dot pattern
for dx in range(0, 28):
    for dy in range(0, 12):
        px = SNOW_L + 0.5 + dx * 0.48
        py = SNOW_B + 0.3 + dy * 0.48
        if SNOW_L < px < SNOW_R and SNOW_B < py < SNOW_T:
            ax.plot(px, py, '.', color="#ffffff", markersize=0.3, alpha=0.06, zorder=1.6)

# Arrow from 208 box down to snowball section
arrow(MC, Y_SCREEN - 1.45, MC, SNOW_T + 0.05, c=GOLD, lw=2.0)

# Section title
ax.text(7.2, SNOW_T - 0.35, "CITATION SNOWBALLING", ha="center", va="center",
        fontsize=10, fontweight="bold", color=GOLD, zorder=3,
        path_effects=[pe.withStroke(linewidth=3, foreground=DARK)])
ax.text(7.2, SNOW_T - 0.7, "Forward and backward  ·  Multi-API approach",
        ha="center", va="center", fontsize=6.5, color="#5a7090", zorder=3)

# Hub badge
hub_y = SNOW_T - 1.3
rbox(4.5, hub_y - 0.25, 5.4, 0.55, DARK2, "#2a4a6a", lw=1.5, z=3)
ax.text(6.0, hub_y, "208", ha="center", va="center",
        fontsize=14, fontweight="bold", color="white",
        fontfamily="DejaVu Sans Mono", zorder=4)
ax.text(8.2, hub_y, "records snowballed", ha="center", va="center",
        fontsize=7.5, color="#a0b8d0", zorder=4)

# ── API Cards (2×2) ──
API_W, API_H = 5.8, 1.3
api_row1_y = hub_y - 2.0
api_row2_y = hub_y - 3.6

def api_card(x, y, name, color, stat_lines):
    rbox(x, y, API_W, API_H, DARK2, color, lw=1.5, z=2.5)
    # colored dot
    ax.plot(x + 0.25, y + API_H - 0.25, 'o', color=color, markersize=5, zorder=3,
            path_effects=[pe.withStroke(linewidth=1, foreground=DARK)])
    # name
    ax.text(x + 0.5, y + API_H - 0.25, name, ha="left", va="center",
            fontsize=7.5, fontweight="bold", color=color, zorder=3)
    # stats
    for i, (badge, val, unit) in enumerate(stat_lines):
        sy = y + API_H - 0.6 - i * 0.35
        if badge:
            badge_c = "#5a7090" if badge == "BACK" else GOLD
            badge_bg = "#1a2d4a" if badge == "BACK" else "#2a1e00"
            rbox(x + 0.2, sy - 0.12, 0.65, 0.24, badge_bg, "none", z=3)
            ax.text(x + 0.52, sy, f"{'←' if badge=='BACK' else '→'} {badge}",
                    ha="center", va="center", fontsize=4.5, fontweight="bold",
                    color=badge_c, zorder=4)
            vx = x + 1.0
        else:
            vx = x + 0.2
        ax.text(vx, sy, val, ha="left", va="center",
                fontsize=10, fontweight="bold", color="white",
                fontfamily="DejaVu Sans Mono", zorder=3)
        ax.text(vx + len(val) * 0.35 + 0.15, sy, unit, ha="left", va="center",
                fontsize=6, color="#5a7090", zorder=3)

# OpenAlex
api_card(0.9, api_row1_y, "OpenAlex", OA_C, [
    (None, "183", "papers resolved"),
    ("BACK", "3,413", "references"),
])
# Semantic Scholar
api_card(7.5, api_row1_y, "Semantic Scholar", S2_C, [
    (None, "134", "papers checked"),
    ("FWD", "19,991", "citing papers"),
])
# OpenCitations
api_card(0.9, api_row2_y, "OpenCitations COCI", OC_C, [
    (None, "14", "papers via DOI"),
    ("FWD", "1,312", "citing papers"),
])
# Consensus
api_card(7.5, api_row2_y, "Consensus Search", CN_C, [
    (None, "11", "title searches"),
    ("FWD", "33", "sibling results"),
])

# Arrows from hub to API cards
for card_x in [0.9 + API_W/2, 7.5 + API_W/2]:
    arrow(7.2, hub_y - 0.25, card_x, api_row1_y + API_H, c="#2a4a6a", lw=1.2)

# ── Totals row ──
tot_y = api_row2_y - 0.9
rbox(1.2, tot_y, 5.5, 0.6, "#0f1825", "#1a2d4a", z=2.5)
ax.text(3.95, tot_y + 0.3, "~3,500", ha="center", va="center",
        fontsize=12, fontweight="bold", color="white",
        fontfamily="DejaVu Sans Mono", zorder=3)
ax.text(3.95, tot_y + 0.03, "backward references screened", ha="center", va="center",
        fontsize=5.8, color="#5a7090", zorder=3)

rbox(7.8, tot_y, 5.5, 0.6, "#0f1825", "#1a2d4a", z=2.5)
ax.text(10.55, tot_y + 0.3, "~21,300", ha="center", va="center",
        fontsize=12, fontweight="bold", color="white",
        fontfamily="DejaVu Sans Mono", zorder=3)
ax.text(10.55, tot_y + 0.03, "forward citations screened", ha="center", va="center",
        fontsize=5.8, color="#5a7090", zorder=3)

# ── Filter + Candidates ──
filt_y = tot_y - 0.6
rbox(4.7, filt_y, 5.0, 0.35, "#1a0a15", RUBY, lw=1.2, z=2.5)
ax.text(7.2, filt_y + 0.18, "XAI × MU relevance filter", ha="center", va="center",
        fontsize=7, fontweight="bold", color="#e86090", zorder=3)

cand_y = filt_y - 0.7
# 21 strongly relevant
rbox(2.5, cand_y, 2.5, 0.55, "#1a0a15", RUBY, lw=1.2, z=2.5)
ax.text(3.75, cand_y + 0.35, "21", ha="center", va="center",
        fontsize=12, fontweight="bold", color="#e86090",
        fontfamily="DejaVu Sans Mono", zorder=3)
ax.text(3.75, cand_y + 0.1, "strongly relevant", ha="center", va="center",
        fontsize=5.5, color="#a0506a", zorder=3)

# arrow
arrow(5.0, cand_y + 0.28, 5.8, cand_y + 0.28, c="#5a7090", lw=1.0)

# 18 already in collection
rbox(5.8, cand_y, 3.0, 0.55, "#081a12", GREEN, lw=1.2, z=2.5)
ax.text(7.3, cand_y + 0.35, "18", ha="center", va="center",
        fontsize=12, fontweight="bold", color="#40c880",
        fontfamily="DejaVu Sans Mono", zorder=3)
ax.text(7.3, cand_y + 0.1, "already in collection", ha="center", va="center",
        fontsize=5.5, color="#308060", zorder=3)

# +
ax.text(9.1, cand_y + 0.28, "+", ha="center", va="center",
        fontsize=8, color="#5a7090", zorder=3)

# 3 outside scope
rbox(9.5, cand_y, 2.3, 0.55, "#0f1825", "#2a3545", lw=1.0, z=2.5)
ax.text(10.65, cand_y + 0.35, "3", ha="center", va="center",
        fontsize=12, fontweight="bold", color="#5a7090",
        fontfamily="DejaVu Sans Mono", zorder=3)
ax.text(10.65, cand_y + 0.1, "outside scope", ha="center", va="center",
        fontsize=5.5, color="#5a7090", zorder=3)

# ── Verdict ──
verd_y = cand_y - 0.65
rbox(2.5, verd_y, 9.3, 0.4, "#081a12", GREEN, lw=1.5, z=2.5)
ax.text(7.15, verd_y + 0.2,
        "✓  Collection confirmed comprehensive — no missing XAI×MU study found",
        ha="center", va="center", fontsize=7, fontweight="bold",
        color="#40c880", zorder=3)

# Arrow from snowballing to inclusion
arrow(7.2, SNOW_B, 7.2, SNOW_B - 0.3, c=GREEN, lw=2.0)

# ════════════════════════════════════════════════════════════
# INCLUSION
# ════════════════════════════════════════════════════════════
incl_y = Y_INCL + 3.3
numbox(MX, incl_y, MW, 1.0, "#EAF5EA", GREEN, "207",
       "studies included in the Review\n(208 records)", numsize=13)

# Composition bar
comp = [
    ("Core studies", 116, ORANGE),
    ("Unlearning methods", 34, BLUE),
    ("Models and settings", 21, PURPLE),
    ("Benchmarks", 14, TEAL),
    ("Privacy, security, governance", 12, RUBY),
    ("Previous surveys", 10, MUTED),
]
x0, y0, W, H = 6.25, incl_y + 0.25, 7.55, 0.5
arrow(MX + MW, incl_y + 0.5, x0 - 0.05, incl_y + 0.5)
cur = x0
for name, n, c in comp:
    w = W * n / 207
    ax.add_patch(FancyBboxPatch((cur + 0.02, y0), w - 0.04, H,
        boxstyle="round,pad=0,rounding_size=0.06", fc=c, ec="none"))
    if w > 0.5:
        ax.text(cur + w/2, y0 + H/2, str(n), ha="center", va="center",
                color="white", fontsize=6.6, fontweight="bold")
    cur += w

# Legend
for k, (name, n, c) in enumerate(comp):
    lx = x0 + (k % 3) * 2.65
    ly = y0 - 0.4 - (k // 3) * 0.3
    ax.add_patch(FancyBboxPatch((lx, ly - 0.08), 0.16, 0.16,
        boxstyle="round,pad=0,rounding_size=0.03", fc=c, ec="none"))
    ax.text(lx + 0.24, ly, name, va="center", fontsize=5.8, color=INK)

# Lifecycle stage bar
cw = W * 116 / 207
for xx in (x0 + 0.02, x0 + cw - 0.02):
    ax.plot([xx, xx], [y0 + H + 0.04, incl_y + 1.9],
            color=ORANGE, lw=0.7, ls=(0, (2, 1.5)))

stc = {"Before": ORANGE, "During": PURPLE, "After": BLUE, "Across": GREEN}
sx = x0
for k, v in stage.items():
    w = cw * v / 116
    ax.add_patch(FancyBboxPatch((sx + 0.02, incl_y + 1.9), w - 0.04, 0.5,
        boxstyle="round,pad=0,rounding_size=0.06", fc=stc[k], ec="none"))
    ax.text(sx + w/2, incl_y + 2.15, f"{v}", ha="center", va="center",
            color="white", fontsize=6.6, fontweight="bold")
    ax.text(sx + w/2, incl_y + 2.55, k.lower(), ha="center", va="center",
            fontsize=5.9, color=stc[k], fontweight="bold")
    sx += w
ax.text(x0, incl_y + 2.95, "Core studies by stage at which explanations are used",
        fontsize=6.4, color=INK, fontweight="bold")

# ── Save ──
out = f"{P}/overleaf_outline_dev/figures"
fig.savefig(f"{out}/fig_method_v2.pdf", bbox_inches="tight", facecolor="white")
fig.savefig(f"{out}/fig_method_v2.png", dpi=300, bbox_inches="tight", facecolor="white")
print("Saved fig_method_v2.pdf and fig_method_v2.png")
print(f"Lifecycle stages: {stage}")
