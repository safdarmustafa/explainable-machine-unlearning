"""Fig. 3: an example explainability-guided unlearning framework (schematic, no data).

Layer 'cards' of the model with a localized circuit; an attribution lens on the forget set;
a masked update on the localized units; an evidence dashboard; and a recovery stress-test
loop that either sends the model back to localization or releases M_u with an evidence report.
Output: overleaf_outline/figures/fig3_pipeline.pdf (+ .png)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyBboxPatch, FancyArrowPatch, Rectangle, PathPatch
from matplotlib.path import Path
from matplotlib.colors import to_rgb, LinearSegmentedColormap

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "mathtext.fontset": "dejavusans"})
NAVY, ORANGE, TEAL, PURPLE, GREEN, RED = "#1F2F4D", "#E76F51", "#2A9D8F", "#7B5EA7", "#4E9F3D", "#C8553D"
GREY, LGREY = "#8A94A3", "#D7DCE3"


def tint(c, f):
    r, g, b = to_rgb(c); return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def glow(ax, x, y, col, r=1.0, n=6, z=6):
    for i in range(n, 0, -1):
        ax.add_patch(Circle((x, y), r * (1 + 0.55 * i), fc=col, ec="none", alpha=0.07, zorder=z))
    ax.add_patch(Circle((x, y), r, fc=col, ec="white", lw=0.6, zorder=z + 1))


def badge(ax, x, y, n, col):
    ax.add_patch(Circle((x, y), 1.75, fc=col, ec="white", lw=1.2, zorder=20))
    ax.text(x, y - 0.05, str(n), ha="center", va="center", color="white", fontsize=8, fontweight="bold", zorder=21)


def arrow(ax, p0, p1, col, lw=1.4, rad=0.0, ls="-", z=5, ms=9):
    ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=ms,
                                 color=col, lw=lw, linestyle=ls, zorder=z, shrinkA=0, shrinkB=0))


fig = plt.figure(figsize=(7.2, 3.75))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 52); ax.axis("off")

# soft background panels
for x0, x1, col in [(0.5, 19.5, ORANGE), (20.5, 64.5, NAVY), (65.5, 99.5, TEAL)]:
    ax.add_patch(FancyBboxPatch((x0, 12.5), x1 - x0, 38.5, boxstyle="round,pad=0,rounding_size=2.2",
                                fc=tint(col, 0.94), ec=tint(col, 0.75), lw=0.7, zorder=0))

# ------------------------------------------------ model as layer cards
NL, ROWS, COLS = 6, 5, 3
X0, Y0, GAPX, H, DX, DY = 26.0, 17.5, 6.4, 20.0, 3.6, 5.0
def card_pt(l, r, c):
    # r: row (0 bottom), c: depth column
    u = (c + 0.5) / COLS; v = (r + 0.5) / ROWS
    return X0 + l * GAPX + u * DX, Y0 + v * H + u * DY
circuit = [(0, 3, 1), (1, 3, 0), (2, 2, 1), (3, 2, 2), (4, 1, 1), (5, 2, 1)]
cmap = LinearSegmentedColormap.from_list("c", ["#EEF1F6", "#DCE2EC"])
for l in range(NL):
    x = X0 + l * GAPX
    poly = [(x, Y0), (x + DX, Y0 + DY), (x + DX, Y0 + DY + H), (x, Y0 + H)]
    ax.add_patch(Polygon(poly, closed=True, fc=tint(NAVY, 0.88 - 0.04 * l), ec=tint(NAVY, 0.45), lw=0.8, zorder=2))
    for r in range(ROWS):
        for c in range(COLS):
            px, py = card_pt(l, r, c)
            on = (l, r, c) in circuit
            if not on:
                ax.add_patch(Circle((px, py), 0.42, fc="white", ec=GREY, lw=0.5, zorder=3))
# faint dense connections
rng = np.random.default_rng(3)
for l in range(NL - 1):
    for _ in range(14):
        a = card_pt(l, rng.integers(ROWS), rng.integers(COLS)); b = card_pt(l + 1, rng.integers(ROWS), rng.integers(COLS))
        ax.plot([a[0], b[0]], [a[1], b[1]], color=LGREY, lw=0.35, zorder=1.5)
# localized circuit with glow
pts = [card_pt(*p) for p in circuit]
xs, ys = zip(*pts)
for w, a in [(6, 0.08), (3.5, 0.15), (1.6, 1.0)]:
    ax.plot(xs, ys, color=ORANGE, lw=w, alpha=a, zorder=5, solid_capstyle="round")
for (px, py) in pts:
    glow(ax, px, py, ORANGE, r=0.62, n=4, z=6)
# masked-update marks on the circuit (step 2)
for (px, py) in pts:
    ax.add_patch(Circle((px, py), 1.25, fc="none", ec=RED, lw=0.6, ls=(0, (1.2, 1.0)), zorder=8))
ax.text(X0 + 2.5 * GAPX + DX / 2, Y0 + H + DY + 1.6, "model $M$, layers $\\ell_1 \\ldots \\ell_L$", ha="center",
        va="center", fontsize=6.4, color="#555555")
# D_r anchor
ax.add_patch(FancyBboxPatch((X0 + 0.0, 13.6), 15.0, 2.6, boxstyle="round,pad=0,rounding_size=1.2", fc="white",
                            ec=GREEN, lw=0.8, zorder=9))
ax.text(X0 + 7.5, 14.9, "$D_r$ anchors all other units", ha="center", va="center", fontsize=5.6, color=GREEN, zorder=10)
ax.add_patch(FancyBboxPatch((X0 + 17.5, 13.6), 16.6, 2.6, boxstyle="round,pad=0,rounding_size=1.2", fc="white",
                            ec=RED, lw=0.8, zorder=9))
ax.text(X0 + 25.8, 14.9, "update masked to the circuit", ha="center", va="center", fontsize=5.6, color=RED, zorder=10)
badge(ax, 23.2, 48.0, 2, ORANGE)
ax.text(25.5, 48.0, "Targeted intervention", ha="left", va="center", fontsize=7.6, fontweight="bold", color=NAVY)

# ------------------------------------------------ inputs + attribution lens (step 1)
badge(ax, 3.2, 48.0, 1, ORANGE)
ax.text(5.5, 48.0, "Localize", ha="left", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
chips = [("$D_f$", RED, 38.5), ("$D_f$", RED, 34.5), ("$D_r$", GREEN, 26.5), ("$D_r$", GREEN, 22.5)]
for lab, col, y in chips:
    ax.add_patch(FancyBboxPatch((2.2, y - 1.4), 5.4, 2.8, boxstyle="round,pad=0,rounding_size=1.3", fc=tint(col, 0.82),
                                ec=col, lw=0.8, zorder=4))
    ax.text(4.9, y, lab, ha="center", va="center", fontsize=6.6, color=col, fontweight="bold", zorder=5)
# lens
lx, ly = 12.6, 35.0
ax.add_patch(Circle((lx, ly), 3.4, fc=tint(ORANGE, 0.85), ec=ORANGE, lw=1.6, zorder=6))
ax.add_patch(Circle((lx, ly), 3.4, fc="none", ec="white", lw=0.6, zorder=7))
ax.plot([lx + 2.4, lx + 4.6], [ly - 2.4, ly - 4.6], color=ORANGE, lw=3.2, solid_capstyle="round", zorder=6)
for k, (dx_, dy_) in enumerate([(-1.2, 1.0), (0.6, 1.4), (1.3, -0.6), (-0.8, -1.2), (0.0, 0.0)]):
    ax.add_patch(Circle((lx + dx_, ly + dy_), 0.42 if k < 4 else 0.62, fc=ORANGE if k == 4 else "white", ec=ORANGE,
                        lw=0.6, zorder=8))
for y in (38.5, 34.5):
    arrow(ax, (7.8, y), (lx - 3.6, ly + (y - ly) * 0.3), tint(RED, 0.2), lw=1.0, ms=7)
ax.text(lx, 29.0, "SAE features or\nexpert attribution", ha="center", va="center", fontsize=5.8, color="#333333",
        linespacing=1.15)
# beam from lens to circuit
bx, by = pts[0]
beam = Polygon([(lx + 3.0, ly + 1.6), (bx - 0.4, by + 0.9), (bx - 0.4, by - 0.9), (lx + 3.0, ly - 1.6)], closed=True,
               fc=ORANGE, ec="none", alpha=0.13, zorder=4)
ax.add_patch(beam)
for y in (26.5, 22.5):
    arrow(ax, (7.8, y), (X0 - 0.4, Y0 + 6 + (y - 22.5) * 0.6), tint(GREEN, 0.25), lw=0.9, ms=7)

# ------------------------------------------------ evidence dashboard (step 3)
badge(ax, 68.2, 48.0, 3, TEAL)
ax.text(70.5, 48.0, "Explanation and behavioural checks", ha="left", va="center", fontsize=7.6, fontweight="bold",
        color=NAVY)
arrow(ax, (X0 + 5 * GAPX + DX + 1.2, 30.5), (67.6, 30.5), NAVY, lw=1.6, ms=10)
cards = [(36.6, "Attribution shift"), (26.2, "Representation probe"), (15.8, "Forget / retain behaviour")]
for y, title in cards:
    ax.add_patch(FancyBboxPatch((68.0, y - 1.0), 30.0, 9.4, boxstyle="round,pad=0,rounding_size=1.2", fc="white",
                                ec=tint(TEAL, 0.45), lw=0.7, zorder=3))
    ax.text(69.4, y + 7.0, title, ha="left", va="center", fontsize=6.2, fontweight="bold", color=TEAL, zorder=4)
# (i) heatmaps before/after
yy, xx = np.mgrid[0:9, 0:9]
before = np.exp(-((xx - 3.0) ** 2 + (yy - 5.0) ** 2) / 4.0)
after = 0.3 * np.exp(-((xx - 6.0) ** 2 + (yy - 2.5) ** 2) / 6.0)
hm = LinearSegmentedColormap.from_list("h", ["#FFFFFF", "#FCD9C4", ORANGE, "#8B2E16"])
for k, (arr, lab) in enumerate([(before, "before"), (after, "after")]):
    x0 = 70.0 + k * 13.5
    ax.imshow(arr, extent=(x0, x0 + 5.6, 36.4, 42.0), cmap=hm, vmin=0, vmax=1, zorder=4, origin="lower")
    ax.add_patch(Rectangle((x0, 36.4), 5.6, 5.6, fc="none", ec=GREY, lw=0.4, zorder=5))
    ax.text(x0 + 6.4, 39.2, lab, ha="left", va="center", fontsize=5.6, color="#444444", zorder=5)
arrow(ax, (80.4, 39.2), (82.9, 39.2), TEAL, lw=0.9, ms=6)
# (ii) probe accuracy across layers vs chance
lay = np.arange(6); probe = [0.92, 0.9, 0.86, 0.74, 0.52, 0.38]
px0, py0, pw, ph = 70.5, 26.6, 24.0, 5.6
ax.plot([px0, px0 + pw], [py0 + 0.25 * ph] * 2, color=GREY, lw=0.6, ls=(0, (2, 2)), zorder=4)
ax.text(px0 + pw + 0.4, py0 + 0.25 * ph, "chance", ha="left", va="center", fontsize=5, color=GREY, zorder=5)
ax.plot(px0 + lay / 5 * pw, py0 + np.array(probe) * ph, color=TEAL, lw=1.4, zorder=5, marker="o", ms=2.2)
ax.text(px0, py0 - 0.6, "layer $\\ell_1$", ha="left", va="top", fontsize=5, color="#555555")
ax.text(px0 + pw, py0 - 0.6, "$\\ell_L$", ha="right", va="top", fontsize=5, color="#555555")
# (iii) dumbbell forget vs retain
for k, (lab, a, b, col) in enumerate([("forget", 0.9, 0.12, RED), ("retain", 0.93, 0.9, GREEN)]):
    y = 19.7 - k * 2.6
    ax.text(70.0, y, lab, ha="left", va="center", fontsize=5.6, color="#444444", zorder=5)
    x_a, x_b = 76.0 + a * 19, 76.0 + b * 19
    ax.plot([x_a, x_b], [y, y], color=tint(col, 0.4), lw=1.6, zorder=4)
    ax.add_patch(Circle((x_a, y), 0.55, fc="white", ec=col, lw=0.9, zorder=5))
    ax.add_patch(Circle((x_b, y), 0.55, fc=col, ec=col, lw=0.9, zorder=5))
ax.text(97.4, 15.7, "○ $M$   ● $M_u$", ha="right", va="center", fontsize=5.2, color="#555555", zorder=5)

# ------------------------------------------------ recovery stress-test loop (step 4)
ax.add_patch(FancyBboxPatch((0.5, 0.6), 99.0, 10.8, boxstyle="round,pad=0,rounding_size=2.2", fc=tint(PURPLE, 0.93),
                            ec=tint(PURPLE, 0.6), lw=0.7, zorder=0))
badge(ax, 3.2, 6.0, 4, PURPLE)
ax.text(5.6, 7.6, "Recovery stress-test", ha="left", va="center", fontsize=7.6, fontweight="bold", color=NAVY)
ax.text(5.6, 4.0, "relearning · fine-tuning ·\nadversarial prompts", ha="left", va="center", fontsize=5.8,
        color="#444444", linespacing=1.2)
# decision diamond
dxm, dym = 52.0, 6.0
ax.add_patch(Polygon([(dxm - 7.5, dym), (dxm, dym + 4.2), (dxm + 7.5, dym), (dxm, dym - 4.2)], closed=True,
                     fc="white", ec=PURPLE, lw=1.0, zorder=6))
ax.text(dxm, dym, "knowledge\nrecovered?", ha="center", va="center", fontsize=5.8, color=PURPLE, fontweight="bold",
        zorder=7, linespacing=1.05)
arrow(ax, (67.6, 13.2), (dxm + 4.0, dym + 2.4), PURPLE, lw=1.3, rad=0.12, ms=8)
# yes -> back to localize
arrow(ax, (dxm - 7.6, dym), (13.5, 26.6), PURPLE, lw=1.2, rad=-0.35, ls=(0, (3, 2)), ms=8)
ax.text(36.5, 3.2, "yes: refine localization", ha="center", va="center", fontsize=5.8, color=PURPLE, style="italic")
# no -> release
ax.add_patch(FancyBboxPatch((66.0, 2.4), 32.5, 7.2, boxstyle="round,pad=0,rounding_size=1.6", fc=tint(GREEN, 0.85),
                            ec=GREEN, lw=1.0, zorder=6))
ax.text(82.25, 6.6, "$M_u$ + evidence report", ha="center", va="center", fontsize=7.2, fontweight="bold", color=NAVY,
        zorder=7)
ax.text(82.25, 4.0, "attribution · probes · behaviour · recovery", ha="center", va="center", fontsize=5.4,
        color="#333333", zorder=7)
arrow(ax, (dxm + 7.6, dym - 0.6), (65.8, 6.0), GREEN, lw=1.3, ms=8)
ax.text(61.2, 3.6, "no", ha="center", va="center", fontsize=5.8, color=GREEN, style="italic")

fig.savefig(f"{OUT}/fig3_pipeline.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig(f"{OUT}/fig3_pipeline.png", dpi=260, bbox_inches="tight", pad_inches=0.03)
print("ok")
