"""PRISMA + Snowballing flow diagram (v3)
Two-stage horizontal flow inspired by Ali et al. Fig 3.
White background, colorful boxes, gradient stage chevrons.
Output: overleaf_outline_dev/figures/fig_method_v2.{pdf,png}"""
import json, re, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
from matplotlib.colors import LinearSegmentedColormap

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"

# ── Verify numbers ──
note = re.sub(r"\s+", " ", open(f"{P}/overleaf_outline_dev/supplementary.tex").read())
for s in ["30 Boolean queries", "26 queries", "87 foundational papers",
          "34 papers from arXiv", "1,859 records", "598 records",
          "208 records were selected", "207 studies", "116 core studies (113",
          "34 studies on unlearning methods", "21 on models and application settings",
          "14 benchmark studies", "12 on privacy, security and governance",
          "10 previous surveys", "1,502 records"]:
    assert s in note, f"Missing: {s}"
rm = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(rm["rows"], rm["row_totals"]))
stg = {"Before": rt["Localize"],
       "During": sum(rt[k] for k in ["Guide: attribution and saliency",
                     "Guide: influence and data attribution",
                     "Guide: SAEs and concepts", "Monitor"]),
       "After": sum(rt[k] for k in ["Diagnose representations",
                    "Verify and audit", "Stress-test residual knowledge"]),
       "Across": sum(rt[k] for k in ["Mechanistic analysis",
                     "Unlearning used for explanation"])}
assert sum(stg.values()) == 116

# ── Figure setup ──
FW, FH = 15.5, 11.5
fig = plt.figure(figsize=(FW, FH))
ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
ax.set_xlim(0, FW); ax.set_ylim(0, FH)
ax.axis("off"); fig.patch.set_facecolor("white")

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})

# ── Palette (bright Material Design pastels on white) ──
C = dict(
    src_fill="#FFCCBC", src_bdr="#BF360C",      # coral
    mrg_fill="#BBDEFB", mrg_bdr="#1565C0",      # blue
    scr_fill="#FFF9C4", scr_bdr="#F57F17",      # amber
    sel_fill="#C8E6C9", sel_bdr="#2E7D32",      # green
    api_fill="#E1BEE7", api_bdr="#6A1B9A",      # purple
    cit_fill="#F8BBD0", cit_bdr="#AD1457",      # pink
    rel_fill="#FFE0B2", rel_bdr="#E65100",      # orange
    ver_fill="#B2DFDB", ver_bdr="#00695C",      # teal
    final="#00897B",                             # final teal
    dark="#212121", grey="#616161", light="#9E9E9E",
)

# ── Helpers ──
def rbox(x, y, w, h, fc, ec, lw=1.8, r=0.12):
    ax.add_patch(FancyBboxPatch((x,y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=3))

def txt(x, y, s, **kw):
    d = dict(ha="center", va="center", fontsize=8, color=C["dark"], zorder=5)
    d.update(kw); ax.text(x, y, s, **d)

def harrow(x0, y, x1, color="#757575", lw=2.5):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                        mutation_scale=15, shrinkA=3, shrinkB=3), zorder=2)

def varrow(x, y0, y1, color="#757575", lw=2.0):
    ax.annotate("", xy=(x, y1), xytext=(x, y0),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                        mutation_scale=13, shrinkA=3, shrinkB=3), zorder=2)

def gradient_chevron(x, y, w, h, c1, c2, label):
    tip = h * 0.55
    verts = [(x+tip, y), (x+w-tip, y), (x+w, y+h/2),
             (x+w-tip, y+h), (x+tip, y+h), (x, y+h/2)]
    cmap = LinearSegmentedColormap.from_list("g", [c1, c2])
    grad = np.linspace(0, 1, 256).reshape(1, -1)
    im = ax.imshow(np.vstack([grad]*2), aspect="auto",
                   extent=[x, x+w, y, y+h], cmap=cmap, zorder=2)
    poly = Polygon(verts, transform=ax.transData, fc="none", ec="none")
    ax.add_patch(poly); im.set_clip_path(poly)
    ax.add_patch(Polygon(verts, fill=False, ec="white", lw=2, zorder=3, alpha=0.5))
    txt(x+w/2, y+h/2, label, fontsize=11, fontweight="bold", color="white", zorder=4)

def numbox(x, y, w, h, fc, ec, number, caption_lines):
    rbox(x, y, w, h, fc, ec)
    txt(x+w/2, y+h*0.62, number, fontsize=20, fontweight="bold",
        fontfamily="DejaVu Sans Mono", color=ec)
    for i, line in enumerate(caption_lines):
        txt(x+w/2, y+h*0.28 - i*0.28, line, fontsize=6.8, color=C["grey"])

# ── Layout constants ──
BW = 3.15   # box width
GAP = 0.45  # gap between boxes
bx = [0.3, 0.3+BW+GAP, 0.3+2*(BW+GAP), 0.3+3*(BW+GAP)]  # [0.3, 3.9, 7.5, 11.1]

# Y positions (carefully spaced, bottom-up)
Y_TITLE   = 10.15
Y_S1_CHV  = 9.0    # Stage I chevron bottom (top = 9.65)
Y_S1_BOX  = 6.65   # Stage I boxes bottom (top = 8.75)
Y_S1_NOTE = 6.15   # side notes
Y_S2_CHV  = 5.2    # Stage II chevron bottom
Y_S2_BOX  = 3.0    # Stage II boxes bottom (top = 4.9)
Y_FINAL   = 2.0    # final banner
Y_COMP    = 1.55   # composition bar
Y_LIFE    = 0.35   # lifecycle bar

S1_BH = 2.1   # Stage I box height
S2_BH = 1.9   # Stage II box height

# ═══════════════════════════════════════════════════════
# TITLE
# ═══════════════════════════════════════════════════════
txt(FW/2, Y_TITLE, "Collection and selection of the literature reviewed",
    fontsize=14, fontweight="bold")
txt(FW/2, Y_TITLE-0.35, "Searched on 13 October 2026  ·  Snowballing completed 1 November 2026",
    fontsize=7.5, color=C["grey"], style="italic")

# ═══════════════════════════════════════════════════════
# STAGE I CHEVRON BAR
# ═══════════════════════════════════════════════════════
gradient_chevron(0.1, Y_S1_CHV, FW-0.2, 0.65, "#1565C0", "#00838F",
                 "STAGE I  :  SEARCH  AND  SELECTION")

# ═══════════════════════════════════════════════════════
# STAGE I BOXES
# ═══════════════════════════════════════════════════════
# Box 1: Sources
rbox(bx[0], Y_S1_BOX, BW, S1_BH, C["src_fill"], C["src_bdr"])
txt(bx[0]+BW/2, Y_S1_BOX+S1_BH-0.28, "Incorporated Databases",
    fontsize=8, fontweight="bold", color=C["src_bdr"])
txt(bx[0]+BW/2, Y_S1_BOX+S1_BH-0.65, "OpenAlex", fontsize=8.5,
    fontweight="bold", color="#1565C0")
txt(bx[0]+BW/2, Y_S1_BOX+S1_BH-0.95, "30 queries + 87 foundational",
    fontsize=6.5, color=C["grey"])
txt(bx[0]+BW/2, Y_S1_BOX+S1_BH-1.30, "arXiv API", fontsize=8.5,
    fontweight="bold", color="#C62828")
txt(bx[0]+BW/2, Y_S1_BOX+S1_BH-1.60, "26 queries + 34 exact-title",
    fontsize=6.5, color=C["grey"])

# Arrow 1→2
harrow(bx[0]+BW, Y_S1_BOX+S1_BH/2, bx[1], C["src_bdr"])

# Box 2: Merged
numbox(bx[1], Y_S1_BOX, BW, S1_BH, C["mrg_fill"], C["mrg_bdr"],
       "1,859", ["records after merging", "identical titles"])

# Arrow 2→3
harrow(bx[1]+BW, Y_S1_BOX+S1_BH/2, bx[2], C["mrg_bdr"])

# Box 3: Screened
numbox(bx[2], Y_S1_BOX, BW, S1_BH, C["scr_fill"], C["scr_bdr"],
       "598", ["with unlearning + explainability", "term; screened by title/abstract"])

# Arrow 3→4
harrow(bx[2]+BW, Y_S1_BOX+S1_BH/2, bx[3], C["scr_bdr"])

# Box 4: Selected
numbox(bx[3], Y_S1_BOX, BW, S1_BH, C["sel_fill"], C["sel_bdr"],
       "208", ["records selected", "(207 studies)"])

# ── Side notes ──
txt(bx[1]+BW/2, Y_S1_NOTE, "1,502 with ML term (for yearly counts)",
    fontsize=6, color=C["light"], style="italic")
txt(bx[2]+BW/2, Y_S1_NOTE, "+ background, benchmark, model &",
    fontsize=5.5, color=C["light"], style="italic")
txt(bx[2]+BW/2, Y_S1_NOTE-0.22, "governance studies from full collection",
    fontsize=5.5, color=C["light"], style="italic")

# ── Vertical arrow from 208 down to Stage II ──
varrow(bx[3]+BW/2, Y_S1_BOX, Y_S2_CHV+0.65+0.1, "#2E7D32", lw=2.5)

# ═══════════════════════════════════════════════════════
# STAGE II CHEVRON BAR
# ═══════════════════════════════════════════════════════
gradient_chevron(0.1, Y_S2_CHV, FW-0.2, 0.65, "#6A1B9A", "#2E7D32",
                 "STAGE II  :  CITATION  SNOWBALLING  VERIFICATION")

# ═══════════════════════════════════════════════════════
# STAGE II BOXES
# ═══════════════════════════════════════════════════════
# Box 1: APIs
rbox(bx[0], Y_S2_BOX, BW, S2_BH, C["api_fill"], C["api_bdr"])
txt(bx[0]+BW/2, Y_S2_BOX+S2_BH-0.25, "Snowballing APIs",
    fontsize=8, fontweight="bold", color=C["api_bdr"])
apis = [("OpenAlex", "183 papers", "#1565C0"),
        ("Semantic Scholar", "134 papers", "#00695C"),
        ("OpenCitations", "14 papers", "#6A1B9A"),
        ("Consensus", "11 searches", "#E65100")]
for i, (name, count, col) in enumerate(apis):
    yy = Y_S2_BOX+S2_BH-0.58 - i*0.33
    txt(bx[0]+0.25, yy, name, fontsize=6.5, fontweight="bold", color=col, ha="left")
    txt(bx[0]+BW-0.25, yy, count, fontsize=6.5, color=C["grey"], ha="right")

# Arrow 1→2
harrow(bx[0]+BW, Y_S2_BOX+S2_BH/2, bx[1], C["api_bdr"])

# Box 2: Citations screened
numbox(bx[1], Y_S2_BOX, BW, S2_BH, C["cit_fill"], C["cit_bdr"],
       "~24,800", ["citations screened"])
txt(bx[1]+BW/2, Y_S2_BOX+0.32, "~3,500 backward + ~21,300 forward",
    fontsize=5.8, color=C["grey"])

# Arrow 2→3
harrow(bx[1]+BW, Y_S2_BOX+S2_BH/2, bx[2], C["cit_bdr"])

# Box 3: Relevant found
rbox(bx[2], Y_S2_BOX, BW, S2_BH, C["rel_fill"], C["rel_bdr"])
txt(bx[2]+BW/2, Y_S2_BOX+S2_BH-0.3, "XAI × MU Filter",
    fontsize=8, fontweight="bold", color=C["rel_bdr"])
txt(bx[2]+BW/2, Y_S2_BOX+S2_BH*0.55, "21", fontsize=18,
    fontweight="bold", fontfamily="DejaVu Sans Mono", color=C["rel_bdr"])
txt(bx[2]+BW/2, Y_S2_BOX+S2_BH*0.30, "strongly relevant found",
    fontsize=6.5, color=C["grey"])
txt(bx[2]+BW/2, Y_S2_BOX+0.35, "18 already in collection",
    fontsize=6.2, color="#2E7D32", fontweight="bold")
txt(bx[2]+BW/2, Y_S2_BOX+0.12, "3 outside scope",
    fontsize=6.2, color=C["light"])

# Arrow 3→4
harrow(bx[2]+BW, Y_S2_BOX+S2_BH/2, bx[3], C["rel_bdr"])

# Box 4: Verdict
rbox(bx[3], Y_S2_BOX, BW, S2_BH, C["ver_fill"], C["ver_bdr"])
txt(bx[3]+BW/2, Y_S2_BOX+S2_BH-0.3, "Verification Result",
    fontsize=8, fontweight="bold", color=C["ver_bdr"])
txt(bx[3]+BW/2, Y_S2_BOX+S2_BH*0.55, "✓", fontsize=28,
    fontweight="bold", color="#00897B")
txt(bx[3]+BW/2, Y_S2_BOX+S2_BH*0.22, "Collection Confirmed",
    fontsize=7.5, fontweight="bold", color="#00695C")
txt(bx[3]+BW/2, Y_S2_BOX+0.12, "Comprehensive",
    fontsize=7, color="#00897B")

# ═══════════════════════════════════════════════════════
# FINAL RESULT BANNER
# ═══════════════════════════════════════════════════════
ban_w = 8.0
ban_x = (FW - ban_w) / 2
rbox(ban_x, Y_FINAL, ban_w, 0.55, "#E0F2F1", C["final"], lw=2.5, r=0.15)
txt(FW/2, Y_FINAL+0.28, "207  STUDIES  INCLUDED  IN  THE  REVIEW  (208 RECORDS)",
    fontsize=9.5, fontweight="bold", color=C["final"])

# Arrow from verdict down to final
varrow(bx[3]+BW/2, Y_S2_BOX, Y_FINAL+0.55+0.05, C["ver_bdr"], lw=2.5)

# ═══════════════════════════════════════════════════════
# COMPOSITION BAR
# ═══════════════════════════════════════════════════════
comp = [("Core studies", 116, "#FF8A65"),
        ("Unlearning methods", 34, "#42A5F5"),
        ("Models & settings", 21, "#AB47BC"),
        ("Benchmarks", 14, "#26A69A"),
        ("Privacy/security/gov.", 12, "#EF5350"),
        ("Previous surveys", 10, "#78909C")]

bar_x0, bar_w, bar_h = 0.3, FW-0.6, 0.42
cur = bar_x0
for name, n, col in comp:
    w = bar_w * n / 207
    ax.add_patch(FancyBboxPatch((cur+0.02, Y_COMP), w-0.04, bar_h,
        boxstyle="round,pad=0,rounding_size=0.05", fc=col, ec="none", zorder=3))
    if w > 0.7:
        txt(cur+w/2, Y_COMP+bar_h/2, str(n), fontsize=8, fontweight="bold",
            color="white")
    cur += w

# Legend (single row)
for i, (name, n, col) in enumerate(comp):
    lx = 0.3 + i * 2.55
    ly = Y_COMP - 0.25
    ax.add_patch(FancyBboxPatch((lx, ly-0.08), 0.18, 0.16,
        boxstyle="round,pad=0,rounding_size=0.03", fc=col, ec="none", zorder=3))
    txt(lx+0.28, ly, name, fontsize=5.8, color=C["dark"], ha="left")

# ═══════════════════════════════════════════════════════
# LIFECYCLE BAR
# ═══════════════════════════════════════════════════════
stg_colors = {"Before": "#FF8A65", "During": "#AB47BC",
              "After": "#42A5F5", "Across": "#26A69A"}
lc_w = bar_w * 116 / 207  # proportional to core studies
lc_x0 = 0.3
lc_h = 0.35

# Dashed lines connecting to composition bar
for xx in (lc_x0+0.02, lc_x0+lc_w-0.02):
    ax.plot([xx, xx], [Y_COMP, Y_LIFE+lc_h+0.04],
            color="#FF8A65", lw=0.8, ls=(0,(2,1.5)), zorder=1)

sx = lc_x0
for k, v in stg.items():
    w = lc_w * v / 116
    ax.add_patch(FancyBboxPatch((sx+0.02, Y_LIFE), w-0.04, lc_h,
        boxstyle="round,pad=0,rounding_size=0.04", fc=stg_colors[k], ec="none", zorder=3))
    txt(sx+w/2, Y_LIFE+lc_h/2, str(v), fontsize=7.5, fontweight="bold", color="white")
    txt(sx+w/2, Y_LIFE-0.18, k.lower(), fontsize=6.5, fontweight="bold",
        color=stg_colors[k])
    sx += w

txt(0.3, Y_LIFE+lc_h+0.18,
    "Core studies by stage at which explanations are used (n = 116)",
    fontsize=7, fontweight="bold", color=C["dark"], ha="left")

# ═══════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════
out = f"{P}/overleaf_outline_dev/figures"
fig.savefig(f"{out}/fig_method_v2.pdf", bbox_inches="tight", facecolor="white")
fig.savefig(f"{out}/fig_method_v2.png", dpi=300, bbox_inches="tight", facecolor="white")
print(f"Saved to {out}/fig_method_v2.pdf and .png")
print(f"Lifecycle: {stg}")
