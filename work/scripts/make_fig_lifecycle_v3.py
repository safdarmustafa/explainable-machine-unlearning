"""Lifecycle ring v3: 8 pentagon nodes with 10 MEANINGFUL relationship arrows.
Arrows routed carefully to avoid crossing through nodes.

Data from work/data/fig_rolemap_numbers.json.
Merges: SAE & Concepts (18) + Monitor (3) = 21;
        Mechanistic analysis (10) + Unlearning as explanation (5) = 15.

Output: overleaf_outline_dev/figures/fig_lifecycle.pdf (+ .png)
"""

import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Polygon, FancyArrowPatch, Circle, Arc, Patch)
import matplotlib.patheffects as pe
import numpy as np

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
d = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(d["rows"], d["row_totals"]))
assert sum(rt.values()) == 116

# ── node definitions ──
# (label, count, phase, fill, edge)
NODES = [
    ("Localize",               15, "Before",  "#E8A87C", "#C07040"),   # 0  top
    ("Attribution\n& Saliency",12, "During",  "#D4B8E0", "#9B78B8"),   # 1  upper-right
    ("Influence\nAttribution",  6, "During",  "#C99BBB", "#A07098"),   # 2  right
    ("SAE &\nConcepts",        21, "During",  "#C07EA8", "#904878"),   # 3  lower-right
    ("Diagnose\nRepr.",        13, "After",   "#88C0D0", "#4898B0"),   # 4  bottom
    ("Verify\n& Audit",        14, "After",   "#6BAFA0", "#3A8878"),   # 5  lower-left
    ("Stress-test\nRecovery",  20, "After",   "#6C9B7D", "#3A7858"),   # 6  left
    ("Mechanistic\nAnalysis",  15, "Across",  "#A3BE8C", "#6A9858"),   # 7  upper-left
]
assert sum(c for _, c, *_ in NODES) == 116

N = 8
R  = 4.0      # ring radius
SZ = 1.22     # pentagon size
HUB_R = 1.40  # hub radius

# Angles: clockwise from top
angles = [np.pi/2 - i * 2*np.pi/N for i in range(N)]
pos = [(R*np.cos(a), R*np.sin(a)) for a in angles]

# ── 10 meaningful relationship arrows ──
# (from_idx, to_idx, label, arc3_rad, label_t, label_nudge_dx, label_nudge_dy)
# rad > 0 = curve LEFT of start→end direction
# label_t: position along Bezier (0=start, 1=end; default 0.5)
# label_nudge: manual (dx,dy) to move label away from nearby nodes
ARROWS = [
    (0, 1, "identifies for",  0.15, 0.5,  0.3,  0.3),
    (0, 3, "targets",         0.40, 0.45, 0.4,  0.0),
    (1, 4, "reveals",         0.40, 0.50, 0.4,  0.0),
    (2, 4, "traces",          0.20, 0.35, 0.5,  0.3),
    (3, 5, "enables",        -0.22, 0.50, 0.0,  0.35),
    (4, 5, "informs",         0.15, 0.50,-0.15,-0.3),
    (5, 6, "triggers",        0.15, 0.50,-0.35, 0.0),
    (6, 0, "reveals gaps",    0.50, 0.25,-0.6,  0.3),
    (7, 1, "enriches",       -0.20, 0.50, 0.0,  0.45),
    (7, 5, "validates",      -0.35, 0.35, 0.7,  0.3),
]

# ── phase arcs ──
PHASE_ARCS = [
    ("Before\nunlearning",   "#C07040", 75,  105),
    ("During\nunlearning",   "#904878", 300,   60),
    ("After\nunlearning",    "#3A8878", 165,  285),
    ("Across the\nlifecycle","#6A9858", 120,  150),
]

# ══════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(10, 10), facecolor="white")
ax.set_xlim(-7.2, 7.2)
ax.set_ylim(-7.5, 7.2)
ax.set_aspect("equal")
ax.axis("off")
plt.rcParams.update({"font.family": "DejaVu Sans"})

# ── pentagon helper ──
def pentagon_vertices(cx, cy, sz, outward_angle):
    return [(cx + sz*np.cos(outward_angle + k*2*np.pi/5),
             cy + sz*np.sin(outward_angle + k*2*np.pi/5))
            for k in range(5)]

# ── phase arcs ──
ARC_R = R + SZ + 0.50
for label, col, th1, th2 in PHASE_ARCS:
    arc = Arc((0, 0), 2*ARC_R, 2*ARC_R, angle=0,
              theta1=th1, theta2=th2,
              color=col, lw=5.5, alpha=0.45, zorder=1, capstyle="round")
    ax.add_patch(arc)
    if th2 < th1:
        mid_deg = (th1 + th2 + 360) / 2
        if mid_deg >= 360: mid_deg -= 360
    else:
        mid_deg = (th1 + th2) / 2
    mr = np.radians(mid_deg)
    lx, ly = (ARC_R + 0.65)*np.cos(mr), (ARC_R + 0.65)*np.sin(mr)
    ax.text(lx, ly, label, fontsize=7.8, fontweight="bold",
            ha="center", va="center", color=col, alpha=0.80,
            zorder=1, linespacing=0.95)

# ── hub arrows (thin, no labels) ──
for i, ((_, _, _, fc, ec), (x, y), a) in enumerate(zip(NODES, pos, angles)):
    s_r = R - SZ*np.cos(np.pi/5) - 0.05
    e_r = HUB_R + 0.28
    s = (s_r*np.cos(a), s_r*np.sin(a))
    e = (e_r*np.cos(a), e_r*np.sin(a))
    ax.add_patch(FancyArrowPatch(s, e, arrowstyle="-|>",
                 mutation_scale=14, color=ec, lw=2.2, alpha=0.30,
                 connectionstyle="arc3,rad=0", zorder=1.5))

# ── relationship arrows (10 meaningful connections) ──
def boundary_point(node_idx, toward_idx):
    """Point on node's pentagon boundary facing toward another node."""
    x0, y0 = pos[node_idx]
    x1, y1 = pos[toward_idx]
    dx, dy = x1 - x0, y1 - y0
    dn = np.hypot(dx, dy)
    ux, uy = dx/dn, dy/dn
    # Use apothem-ish distance (between vertex and flat-base distance)
    edge_dist = SZ * 0.90
    return (x0 + edge_dist*ux, y0 + edge_dist*uy)

for (i, j, label, rad, lt, ndx, ndy) in ARROWS:
    s = boundary_point(i, j)
    e = boundary_point(j, i)
    ec_i = NODES[i][4]

    arrow = FancyArrowPatch(
        s, e, arrowstyle="-|>", mutation_scale=14,
        color=ec_i, lw=2.4, alpha=0.65,
        connectionstyle=f"arc3,rad={rad}", zorder=2)
    ax.add_patch(arrow)

    # ── label along quadratic Bezier at parameter t ──
    sx, sy = s; ex, ey = e
    dx, dy = ex-sx, ey-sy
    dn = np.hypot(dx, dy)
    px, py = -dy/dn, dx/dn          # perpendicular left
    # control point for arc3
    cmx, cmy = (sx+ex)/2, (sy+ey)/2
    cx = cmx + px * rad * dn
    cy = cmy + py * rad * dn
    # Bezier B(t) = (1-t)^2 P0 + 2t(1-t) P1 + t^2 P2
    t = lt
    bx = (1-t)**2 * sx + 2*t*(1-t) * cx + t**2 * ex
    by = (1-t)**2 * sy + 2*t*(1-t) * cy + t**2 * ey
    # manual nudge
    bx += ndx; by += ndy
    ax.text(bx, by, label, fontsize=7, style="italic",
            ha="center", va="center", color="#444", zorder=4,
            path_effects=[pe.withStroke(linewidth=3, foreground="white")])

# ── pentagon nodes (drawn LAST so they're on top of arrows) ──
for i, ((lab, cnt, ph, fc, ec), (x, y), a) in enumerate(
        zip(NODES, pos, angles)):
    # shadow
    sv = [(vx+0.08, vy-0.08) for vx, vy in pentagon_vertices(x, y, SZ, a)]
    ax.add_patch(Polygon(sv, closed=True, fc="#00000015", ec="none", zorder=2.5))
    # main pentagon
    v = pentagon_vertices(x, y, SZ, a)
    ax.add_patch(Polygon(v, closed=True, fc=fc, ec=ec, lw=2.8,
                         alpha=0.93, zorder=3))
    # inner highlight
    iv = pentagon_vertices(x, y, SZ*0.78, a)
    ax.add_patch(Polygon(iv, closed=True, fc="none", ec="#ffffff44",
                         lw=1.0, zorder=3.5))
    # text shift toward flat base
    sh = 0.08 * SZ
    tx, ty = x - sh*np.cos(a), y - sh*np.sin(a)
    ax.text(tx, ty + 0.25, lab, fontsize=9.2, fontweight="bold",
            ha="center", va="center", color="#2E3440", zorder=4,
            linespacing=0.90)
    ax.text(tx, ty - 0.45, str(cnt), fontsize=16, fontweight="bold",
            ha="center", va="center", color=ec, zorder=4)

# ── central hub ──
ax.add_patch(Circle((0, 0), HUB_R + 0.12, fc="none", ec="#4C566A",
                    lw=10, zorder=5))
ax.add_patch(Circle((0, 0), HUB_R, fc="#3B4252", ec="#2E3440",
                    lw=3, zorder=5))
ax.text(0, 0.22, "116", fontsize=28, fontweight="bold",
        ha="center", va="center", color="white", zorder=6)
ax.text(0, -0.28, "core studies", fontsize=9.5,
        ha="center", va="center", color="#D8DEE9", zorder=6)

# ── legend ──
phase_cols = [("Before", "#E8A87C"), ("During", "#C07EA8"),
              ("After", "#6BAFA0"), ("Across", "#A3BE8C")]
handles = [Patch(fc=c, ec="#444", lw=0.8, label=f"{p} unlearning")
           for p, c in phase_cols]
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.06),
          ncol=4, frameon=False, fontsize=8.5, handlelength=1.2, columnspacing=1.8)

# ── save ──
out = f"{P}/overleaf_outline_dev/figures"
fig.savefig(f"{out}/fig_lifecycle.pdf", bbox_inches="tight", facecolor="white")
fig.savefig(f"{out}/fig_lifecycle.png", dpi=300, bbox_inches="tight", facecolor="white")
print("Done – fig_lifecycle v3 saved")
