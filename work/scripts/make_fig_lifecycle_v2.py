"""Lifecycle ring: 8 pentagon nodes for XAI roles in machine unlearning,
arranged around a central 'Verified Forgetting' hub.  Inspired by the
trustworthiness-wheel design of the Ali et al. XAI paper.

Counts from work/data/fig_rolemap_numbers.json.
Merges: SAE & Concepts (18) + Monitor (3) = 21;
        Mechanistic analysis (10) + Unlearning as explanation (5) = 15.

Output: overleaf_outline_dev/figures/fig_lifecycle.pdf (+ .png)
"""

import json, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Polygon, FancyArrowPatch, Circle,
                                Arc, Patch, PathPatch)
from matplotlib.path import Path
import matplotlib.patheffects as pe
import numpy as np

# ── paths ──
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
d = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(d["rows"], d["row_totals"]))
assert sum(rt.values()) == 116

# ── node definitions ──
#   (label, count, phase, fill_colour, edge_colour)
NODES = [
    ("Localize",                    15, "Before",  "#E8A87C", "#C07040"),
    ("Attribution\n& Saliency",     12, "During",  "#D4B8E0", "#9B78B8"),
    ("Influence\nAttribution",       6, "During",  "#C99BBB", "#A07098"),
    ("SAE &\nConcepts",             21, "During",  "#C07EA8", "#904878"),
    ("Diagnose\nRepr.",              13, "After",   "#88C0D0", "#4898B0"),
    ("Verify\n& Audit",             14, "After",   "#6BAFA0", "#3A8878"),
    ("Stress-test\nRecovery",       20, "After",   "#6C9B7D", "#3A7858"),
    ("Mechanistic\nAnalysis",       15, "Across",  "#A3BE8C", "#6A9858"),
]
assert sum(c for _, c, *_ in NODES) == 116

N = len(NODES)

# ── layout constants ──
R       = 4.0       # ring radius
SZ      = 1.22      # pentagon "radius"
HUB_R   = 1.40      # hub inner radius
RING_LW = 10        # hub ring line-width

# node angles (clockwise from top)
angles = [np.pi/2 - i * 2*np.pi/N for i in range(N)]
pos    = [(R*np.cos(a), R*np.sin(a)) for a in angles]

# ── relationship labels (clockwise ring) ──
RELS = ["identifies for", "complements", "extends",
        "guides", "informs", "triggers", "motivates", "refines"]

# ── phase arcs (theta1→theta2 CCW, wider brackets) ──
PHASE_ARCS = [
    ("Before\nunlearning",   "#C07040", 75,  105),     # node 0 (90°)
    ("During\nunlearning",   "#904878", 300,   60),     # nodes 1-3 (45°,0°,315°)
    ("After\nunlearning",    "#3A8878", 165,  285),     # nodes 4-6 (270°,225°,180°)
    ("Across the\nlifecycle","#6A9858", 120,  150),     # node 7 (135°)
]

# ══════════════════════════════════════════════════════════════════════
# ── figure ──
fig, ax = plt.subplots(figsize=(10, 10), facecolor="white")
ax.set_xlim(-7.2, 7.2)
ax.set_ylim(-7.5, 7.2)
ax.set_aspect("equal")
ax.axis("off")
plt.rcParams.update({"font.family": "DejaVu Sans"})

# ── pentagon helper ──
def pentagon_vertices(cx, cy, sz, outward_angle):
    """Return 5 vertices with one point in the outward direction."""
    return [(cx + sz*np.cos(outward_angle + k*2*np.pi/5),
             cy + sz*np.sin(outward_angle + k*2*np.pi/5))
            for k in range(5)]

# ── draw phase arcs (outside ring) ──
ARC_R = R + SZ + 0.50
for label, col, th1, th2 in PHASE_ARCS:
    arc = Arc((0, 0), 2*ARC_R, 2*ARC_R, angle=0,
              theta1=th1, theta2=th2,
              color=col, lw=5.5, alpha=0.50, zorder=1,
              capstyle="round")
    ax.add_patch(arc)
    # label at arc midpoint
    if th2 < th1:
        mid_deg = (th1 + th2 + 360) / 2
        if mid_deg >= 360:
            mid_deg -= 360
    else:
        mid_deg = (th1 + th2) / 2
    mr = np.radians(mid_deg)
    lx, ly = (ARC_R + 0.65)*np.cos(mr), (ARC_R + 0.65)*np.sin(mr)
    ax.text(lx, ly, label, fontsize=7.8, fontweight="bold",
            ha="center", va="center", color=col, alpha=0.80,
            zorder=1, linespacing=0.95)

# ── draw centre arrows (node → hub, no labels) ──
for i, ((_, _, _, fc, ec), (x, y), a) in enumerate(
        zip(NODES, pos, angles)):
    s_r = R - SZ*np.cos(np.pi/5) - 0.05  # pentagon flat-base distance
    e_r = HUB_R + 0.28
    s = (s_r*np.cos(a), s_r*np.sin(a))
    e = (e_r*np.cos(a), e_r*np.sin(a))
    arrow = FancyArrowPatch(s, e, arrowstyle="-|>",
                            mutation_scale=16, color=ec, lw=2.8,
                            alpha=0.38, connectionstyle="arc3,rad=0",
                            zorder=2)
    ax.add_patch(arrow)

# ── draw between-node arrows + relationship labels ──
for i in range(N):
    j = (i + 1) % N
    xi, yi = pos[i]; xj, yj = pos[j]
    dx, dy = xj - xi, yj - yi
    dn = np.hypot(dx, dy)
    ux, uy = dx/dn, dy/dn

    s = (xi + SZ*1.05*ux, yi + SZ*1.05*uy)
    e = (xj - SZ*1.05*ux, yj - SZ*1.05*uy)
    fc_i = NODES[i][3]
    arrow = FancyArrowPatch(
        s, e, arrowstyle="-|>", mutation_scale=13,
        color=fc_i, lw=2.2, alpha=0.65,
        connectionstyle="arc3,rad=0.20", zorder=2)
    ax.add_patch(arrow)

    # label at midpoint, offset outward from centre
    mx, my = (s[0]+e[0])/2, (s[1]+e[1])/2
    mn = np.hypot(mx, my)
    if mn > 0.1:
        ox, oy = mx/mn * 0.6, my/mn * 0.6
    else:
        ox, oy = 0, 0.6
    ax.text(mx+ox, my+oy, RELS[i], fontsize=7, style="italic",
            ha="center", va="center", color="#444", zorder=4,
            path_effects=[pe.withStroke(linewidth=2.5, foreground="white")])

# ── draw pentagon nodes ──
for i, ((lab, cnt, ph, fc, ec), (x, y), a) in enumerate(
        zip(NODES, pos, angles)):
    # shadow (subtle)
    sv = [(vx+0.08, vy-0.08) for vx, vy in pentagon_vertices(x, y, SZ, a)]
    ax.add_patch(Polygon(sv, closed=True, fc="#00000015", ec="none", zorder=2.5))

    # main pentagon
    v = pentagon_vertices(x, y, SZ, a)
    pent = Polygon(v, closed=True, fc=fc, ec=ec, lw=2.8,
                   alpha=0.93, zorder=3)
    ax.add_patch(pent)

    # inner highlight (subtle lighter border)
    iv = pentagon_vertices(x, y, SZ*0.78, a)
    ax.add_patch(Polygon(iv, closed=True, fc="none", ec="#ffffff44",
                         lw=1.0, zorder=3.5))

    # text centre: shifted toward flat base (= toward centre)
    sh = 0.08 * SZ
    tx, ty = x - sh*np.cos(a), y - sh*np.sin(a)

    # label (bold, 2 lines max)
    ax.text(tx, ty + 0.25, lab, fontsize=9.2, fontweight="bold",
            ha="center", va="center", color="#2E3440", zorder=4,
            linespacing=0.90)
    # count number (large, coloured)
    ax.text(tx, ty - 0.45, str(cnt), fontsize=16, fontweight="bold",
            ha="center", va="center", color=ec, zorder=4)

# ── central hub ──
# outer ring
ax.add_patch(Circle((0, 0), HUB_R + 0.12, fc="none", ec="#4C566A",
                    lw=RING_LW, zorder=5))
# inner fill
ax.add_patch(Circle((0, 0), HUB_R, fc="#3B4252", ec="#2E3440",
                    lw=3, zorder=5))
# "116" and subtitle
ax.text(0, 0.22, "116", fontsize=28, fontweight="bold",
        ha="center", va="center", color="white", zorder=6)
ax.text(0, -0.28, "core studies", fontsize=9.5,
        ha="center", va="center", color="#D8DEE9", zorder=6)

# ── legend ──
phase_cols = [("Before", "#E8A87C"), ("During", "#C07EA8"),
              ("After", "#6BAFA0"), ("Across", "#A3BE8C")]
handles = [Patch(fc=c, ec="#444", lw=0.8, label=f"{p} unlearning")
           for p, c in phase_cols]
leg = ax.legend(handles=handles, loc="lower center",
                bbox_to_anchor=(0.5, -0.06), ncol=4, frameon=False,
                fontsize=8.5, handlelength=1.2, columnspacing=1.8)

# ── save ──
out = f"{P}/overleaf_outline_dev/figures"
fig.savefig(f"{out}/fig_lifecycle.pdf", bbox_inches="tight", facecolor="white")
fig.savefig(f"{out}/fig_lifecycle.png", dpi=300, bbox_inches="tight", facecolor="white")
print("Done – fig_lifecycle.pdf / .png saved")
