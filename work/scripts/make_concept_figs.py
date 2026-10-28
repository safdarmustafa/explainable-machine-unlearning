"""Figs 1, 3 and 4: conceptual schematics (no data). Labels come from the figure
captions and section headings of paper.tex. Small plots inside Fig. 3 are schematic
illustrations and carry no values.
Output: overleaf_outline/figures/fig1_overview.pdf, fig3_pipeline.pdf, fig4_challenges.pdf (+ .png)
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, FancyBboxPatch, Rectangle, Polygon
from matplotlib.colors import to_rgb
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "mathtext.fontset": "dejavusans"})
NAVY = "#1F2F4D"
C = ["#3A6EA5", "#2A9D8F", "#E76F51", "#8E5C9E", "#5B8E3E"]   # a-e


def tint(col, f):
    r, g, b = to_rgb(col); return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(f"{OUT}/{name}.png", dpi=240, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def arc_text(ax, text, r, a_center, fs, color, weight="bold", spacing=1.0, flip=False):
    """Write text along a circular arc centred at angle a_center (degrees).
    flip=False reads clockwise (top half); flip=True reads counter-clockwise (bottom half)."""
    fig = ax.figure; pos = ax.get_position()
    xr = ax.get_xlim()[1] - ax.get_xlim()[0]; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    d_per_pt = max(xr / (pos.width * fig.get_figwidth() * 72), yr / (pos.height * fig.get_figheight() * 72))
    fp = FontProperties(family="DejaVu Sans", weight=weight)
    def adv(ch):   # advance width in points
        if ch == " ": return 0.32 * fs
        return TextPath((0, 0), ch, size=fs, prop=fp).get_extents().width + 0.12 * fs
    w = [adv(ch) * d_per_pt * spacing for ch in text]
    total = sum(w) / r * 180 / math.pi
    sign = 1 if flip else -1
    a = a_center - sign * total / 2
    for ch, wi in zip(text, w):
        da = wi / r * 180 / math.pi
        am = a + sign * da / 2
        x, y = r * math.cos(math.radians(am)), r * math.sin(math.radians(am))
        rot = am - 90 if not flip else am + 90
        ax.text(x, y, ch, rotation=rot, ha="center", va="center", fontsize=fs, color=color, fontweight=weight)
        a += sign * da


# =============================== Fig. 1: sunburst ===============================
dims = [("a", "Unlearning targets", ["Samples", "Classes", "Concepts", "Identities", "Factual\nknowledge"]),
        ("b", "Explanation families", ["Attribution &\nsaliency", "Influence-\nbased", "Concept-\nbased", "Representation\n& mechanistic"]),
        ("c", "Intervention loci", ["Data", "Objective", "Gradient", "Parameter", "Expert", "Representation", "Output"]),
        ("d", "Lifecycle roles", ["Localize", "Guide", "Monitor", "Diagnose", "Verify", "Stress-test"]),
        ("e", "Evidence of\nforgetting", ["Behavioural", "Explanation-\nderived", "Representation-\nlevel", "Privacy",
                                         "Recovery", "Reference-\nmodel", "Formal"])]
fig, ax = plt.subplots(figsize=(6.4, 6.4)); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)
R0, R1, R2, R3 = 0.62, 1.12, 1.18, 1.62
gap = 1.6
start = 90 + 36
span = 360 / len(dims)
for k, (lab, title, items) in enumerate(dims):
    a0 = start - k * span; a1 = a0 - span; col = C[k]
    ax.add_patch(Wedge((0, 0), R1, a1 + gap / 2, a0 - gap / 2, width=R1 - R0, fc=col, ec="white", lw=1.2))
    am = (a0 + a1) / 2
    flip = math.sin(math.radians(am)) < 0
    lines = f"{lab}  {title}".split("\n")
    rm = (R0 + R1) / 2
    if len(lines) == 1:
        arc_text(ax, lines[0], rm, am, 6.8, "white", flip=flip)
    else:   # first line on the outer arc when reading upright in the top half, inner arc in the bottom half
        r_first, r_second = (rm + 0.08, rm - 0.08) if not flip else (rm - 0.08, rm + 0.08)
        arc_text(ax, lines[0], r_first, am, 6.6, "white", flip=flip)
        arc_text(ax, lines[1], r_second, am, 6.6, "white", flip=flip)
    n = len(items); sub = (span - gap) / n
    for i, it in enumerate(items):
        b0 = a0 - gap / 2 - i * sub; b1 = b0 - sub
        ax.add_patch(Wedge((0, 0), R3, b1 + 0.6, b0 - 0.6, width=R3 - R2, fc=tint(col, 0.2 + 0.45 * (i % 2)),
                           ec="white", lw=0.8))
        bm = (b0 + b1) / 2; rad = math.radians(bm)
        rot = bm if math.cos(rad) >= 0 else bm + 180
        ha = "left" if math.cos(rad) >= 0 else "right"
        ax.text((R3 + 0.05) * math.cos(rad), (R3 + 0.05) * math.sin(rad), it, rotation=rot, rotation_mode="anchor",
                ha=ha, va="center", fontsize=6.6, color="#222222", linespacing=1.0)
        ax.add_patch(Circle(((R2 + R3) / 2 * math.cos(rad), (R2 + R3) / 2 * math.sin(rad)), 0.035,
                            fc="white", ec=col, lw=0.8))
ax.add_patch(Circle((0, 0), R0 - 0.04, fc=NAVY, ec="white", lw=1.5))
ax.add_patch(Circle((0, 0), R0 - 0.1, fc="none", ec=tint(NAVY, 0.5), lw=0.6, ls=(0, (2, 2))))
ax.text(0, 0.02, "Explainable\nmachine\nunlearning", ha="center", va="center", color="white", fontsize=9,
        fontweight="bold", linespacing=1.15)
save(fig, "fig1_overview")


# Fig. 3 is drawn by make_fig3.py (circular lifecycle loop).


# =============================== Fig. 4: challenge map ===============================
left = ["Standardized\nbenchmarks", "Privacy leakage &\nauditing silos", "Privacy-preserving\nexplanations",
        "Black-box &\nthird-party auditing", "Diverse evidence\nof forgetting", "Sequential &\ncontinual requests",
        "Explanation\nfaithfulness"]
right = ["Foundation models\nand scale", "Advanced\nevidence fusion", "Causal & mechanistic\ninterpretability"]
sub_right = ["LLMs", "Diffusion", "Multimodal"]
sub_left = ["Representation", "Recovery", "Reference & formal"]
BL, OR = "#3A6EA5", "#E76F51"
fig, ax = plt.subplots(figsize=(7.0, 5.6)); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.1, 2.15)
Ri, Rm, Ro, Rg = 0.62, 1.05, 1.52, 1.68
ax.add_patch(Wedge((0, 0), Rg + 0.2, 0, 360, width=0.2, fc=tint(NAVY, 0.12), ec="white", lw=1))
arc_text(ax, "HUMAN-CENTRED AUDITING AND GOVERNANCE", Rg + 0.1, 90, 6.2, "white")
ax.add_patch(Circle((-(Rg + 0.1), 0), 0.105, fc="white", ec=NAVY, lw=1.0, zorder=6))
ax.text(-(Rg + 0.1), 0, "G", ha="center", va="center", fontsize=7, fontweight="bold", color=NAVY, zorder=7)
arc_text(ax, "MACHINE LEARNING · SECURITY · LAW · POLICY", Rg + 0.1, 270, 5.8, "white", flip=True)
g = 1.4
la0, la1 = 96, 264
step = (la1 - la0) / len(left)
for i, txt in enumerate(left):
    b0 = la0 + i * step; b1 = b0 + step; bm = (b0 + b1) / 2
    ax.add_patch(Wedge((0, 0), Ro, b0 + g / 2, b1 - g / 2, width=Ro - Rm, fc=tint(BL, 0.12 * (i % 3)),
                       ec="white", lw=1))
    rad = math.radians(bm)
    ax.text((Rm + Ro) / 2 * math.cos(rad), (Rm + Ro) / 2 * math.sin(rad), str(i + 1), ha="center", va="center",
            color="white", fontsize=8, fontweight="bold")
    ex, ey = (Rg + 0.32) * math.cos(rad), (Rg + 0.32) * math.sin(rad)
    ax.text(ex, ey, txt, ha="right", va="center", fontsize=6.6, color="#1E1E1E", linespacing=1.05)
    if i == 4:
        ax.text(ex, ey - 0.27, " · ".join(sub_left), ha="right", va="center", fontsize=5.3, color=BL, style="italic")
ra0, ra1 = 84, -84
rstep = (ra0 - ra1) / len(right)
for i, txt in enumerate(right):
    b0 = ra0 - i * rstep; b1 = b0 - rstep; bm = (b0 + b1) / 2
    ax.add_patch(Wedge((0, 0), Ro, b1 + g / 2, b0 - g / 2, width=Ro - Rm, fc=tint(OR, 0.12 * i), ec="white", lw=1))
    rad = math.radians(bm)
    ax.text((Rm + Ro) / 2 * math.cos(rad), (Rm + Ro) / 2 * math.sin(rad), chr(65 + i), ha="center", va="center",
            color="white", fontsize=8, fontweight="bold")
    ex, ey = (Rg + 0.32) * math.cos(rad), (Rg + 0.32) * math.sin(rad)
    ax.text(ex, ey, txt, ha="left", va="center", fontsize=6.8, color="#1E1E1E", linespacing=1.05)
    if i == 0:
        ax.text(ex + 0.12, ey - 0.3, " · ".join(sub_right), ha="left", va="center", fontsize=5.6, color=OR, style="italic")
ax.add_patch(Wedge((0, 0), Rm - 0.03, 92, 268, width=Rm - Ri - 0.03, fc=tint(BL, -0.0), ec="white", lw=1.2))
ax.add_patch(Wedge((0, 0), Rm - 0.03, -88, 88, width=Rm - Ri - 0.03, fc=OR, ec="white", lw=1.2))
arc_text(ax, "EVIDENCE", (Ri + Rm) / 2, 180, 6.6, "white", flip=False)
arc_text(ax, "MODEL & INTEGRATION", (Ri + Rm) / 2, 0, 6.4, "white", flip=False)
ax.add_patch(Circle((0, 0), Ri - 0.05, fc=NAVY, ec="white", lw=1.4))
ax.text(0, 0, "Trustworthy\nexplainable\nunlearning", ha="center", va="center", color="white", fontsize=7.4,
        fontweight="bold", linespacing=1.1)
save(fig, "fig4_challenges")
print("ok")
