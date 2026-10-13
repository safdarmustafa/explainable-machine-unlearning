"""Fig. 3: an example explainability-guided unlearning framework, drawn as a circular
lifecycle loop (schematic, no data): 1 Localize -> 2 Intervene -> 3 Verify -> 4 Stress-test -> back.
Output: overleaf_outline/figures/fig3_pipeline.pdf (+ .png)
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Polygon, FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib.colors import to_rgb, LinearSegmentedColormap
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "mathtext.fontset": "dejavusans"})
NAVY, GREY = "#1F2F4D", "#8A94A3"
STAGE = [("Localize", "#E9A23B"), ("Intervene", "#E76F51"), ("Verify", "#2A9D8F"), ("Stress-test", "#7B5EA7")]
GREEN, RED = "#4E9F3D", "#C8553D"


def tint(c, f):
    r, g, b = to_rgb(c); return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def P(r, a):   # polar -> xy, angle in degrees
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


def arc_text(ax, text, r, a_center, fs, color, weight="bold", flip=False):
    fig = ax.figure; pos = ax.get_position()
    xr = ax.get_xlim()[1] - ax.get_xlim()[0]; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    d = max(xr / (pos.width * fig.get_figwidth() * 72), yr / (pos.height * fig.get_figheight() * 72))
    fp = FontProperties(family="DejaVu Sans", weight=weight)
    adv = lambda ch: (0.33 * fs if ch == " " else TextPath((0, 0), ch, size=fs, prop=fp).get_extents().width + 0.13 * fs)
    w = [adv(ch) * d for ch in text]
    total = sum(w) / r * 180 / math.pi
    sign = 1 if flip else -1
    a = a_center - sign * total / 2
    for ch, wi in zip(text, w):
        da = wi / r * 180 / math.pi; am = a + sign * da / 2
        x, y = P(r, am)
        ax.text(x, y, ch, rotation=(am + 90) if flip else (am - 90), ha="center", va="center", fontsize=fs,
                color=color, fontweight=weight, zorder=12)
        a += sign * da


fig, ax = plt.subplots(figsize=(7.2, 5.6))
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.25, 3.25); ax.set_ylim(-2.45, 2.6)

R_IN, R_OUT = 1.08, 1.42
GAP = 7.0
centres = [90, 0, -90, 180]          # clockwise from the top
for k, ((name, col), c) in enumerate(zip(STAGE, centres)):
    a_start, a_end = c + 45 - GAP / 2, c - 45 + GAP / 2 + 6     # room for the arrowhead
    ax.add_patch(Wedge((0, 0), R_OUT, a_end, a_start, width=R_OUT - R_IN, fc=col, ec="none", zorder=5))
    tip = c - 45 + GAP / 2
    ax.add_patch(Polygon([P(R_OUT + 0.12, a_end + 0.5), P((R_IN + R_OUT) / 2, tip), P(R_IN - 0.12, a_end + 0.5)],
                         closed=True, fc=col, ec="none", zorder=5))
    flip = math.sin(math.radians(c)) < -0.1
    arc_text(ax, name.upper(), (R_IN + R_OUT) / 2, c + 3, 7.6, "white", flip=flip)

# inner disc with model network
ax.add_patch(Circle((0, 0), 0.98, fc=tint(NAVY, 0.93), ec=tint(NAVY, 0.7), lw=0.8, zorder=3))
ax.add_patch(Circle((0, 0), 0.86, fc=NAVY, ec="none", zorder=4))
layers = [3, 4, 4, 3]
xs = np.linspace(-0.5, 0.5, len(layers))
pos = [[(x, (j - (n - 1) / 2) * 0.24) for j in range(n)] for x, n in zip(xs, layers)]
circ = [(0, 1), (1, 1), (2, 2), (3, 1)]
for l in range(len(layers) - 1):
    for a in pos[l]:
        for b in pos[l + 1]:
            ax.plot([a[0], b[0]], [a[1], b[1]], color="#4A5B7A", lw=0.5, zorder=4.5)
cp = [pos[l][j] for l, j in circ]
for w, al in [(5, 0.12), (2.6, 0.3), (1.3, 1)]:
    ax.plot(*zip(*cp), color="#F4A261", lw=w, alpha=al, zorder=5, solid_capstyle="round")
for l, col_ in enumerate(pos):
    for j, p in enumerate(col_):
        on = (l, j) in circ
        if on:
            for i in range(3, 0, -1):
                ax.add_patch(Circle(p, 0.045 * (1 + 0.6 * i), fc="#F4A261", ec="none", alpha=0.18, zorder=5.5))
        ax.add_patch(Circle(p, 0.045, fc="#F4A261" if on else "#DDE3EC", ec="none", zorder=6))
ax.text(0, 0.6, "$M \\rightarrow M_u$", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold", zorder=7)
ax.text(0, -0.62, "localized circuit", ha="center", va="center", color="#F4A261", fontsize=5.8, zorder=7)

# satellites: icon disc + badge + text
SR, ICON_R = 2.0, 0.36
desc = ["SAE features or expert attribution\nidentify the units that encode $D_f$",
        "Updates restricted to those units;\n$D_r$ preserves everything else",
        "Attribution shift, representation\nprobes and behavioural tests",
        "Relearning and adversarial prompts;\nif knowledge returns, localize again"]
for k, ((name, col), a) in enumerate(zip(STAGE, centres)):
    sr = SR if a in (90, -90) else 2.25
    cx, cy = P(sr, a)
    ax.add_patch(Circle((cx, cy), ICON_R + 0.06, fc=tint(col, 0.75), ec="none", zorder=7))
    ax.add_patch(Circle((cx, cy), ICON_R, fc="white", ec=col, lw=1.4, zorder=8))
    bx, by = cx - ICON_R * 0.75, cy + ICON_R * 0.75
    ax.add_patch(Circle((bx, by), 0.13, fc=col, ec="white", lw=1, zorder=11))
    ax.text(bx, by - 0.005, str(k + 1), ha="center", va="center", color="white", fontsize=7, fontweight="bold", zorder=12)
    r0 = R_OUT + 0.05; r1 = sr - ICON_R - 0.07
    ax.plot(*zip(P(r0, a), P(r1, a)), color=col, lw=1.0, zorder=6, ls=(0, (2, 1.5)))
    if k == 0:   # magnifier over units
        for dx, dy in [(-0.12, 0.08), (0.06, 0.12), (0.1, -0.06), (-0.06, -0.1)]:
            ax.add_patch(Circle((cx - 0.05 + dx, cy + 0.05 + dy), 0.035, fc="white", ec=GREY, lw=0.7, zorder=9))
        ax.add_patch(Circle((cx - 0.05, cy + 0.05), 0.045, fc=col, ec="none", zorder=9))
        ax.add_patch(Circle((cx - 0.05, cy + 0.05), 0.2, fc="none", ec=col, lw=1.8, zorder=9.5))
        ax.plot([cx + 0.09, cx + 0.22], [cy - 0.09, cy - 0.22], color=col, lw=3, solid_capstyle="round", zorder=9.5)
    elif k == 1:  # weight-update mask
        g = 5; s = 0.085
        on = {(1, 3), (2, 2), (2, 3), (3, 1)}
        for i in range(g):
            for j in range(g):
                x0 = cx - g * s / 2 + i * s; y0 = cy - g * s / 2 + j * s
                ax.add_patch(Rectangle((x0, y0), s * 0.86, s * 0.86, fc=col if (i, j) in on else "#E3E7EE",
                                       ec="none", zorder=9))
    elif k == 2:  # before/after attribution maps
        yy, xx = np.mgrid[0:7, 0:7]
        hm = LinearSegmentedColormap.from_list("h", ["#FFFFFF", tint(col, 0.5), col, "#0F5149"])
        for m, arr in enumerate([np.exp(-((xx - 2.5) ** 2 + (yy - 4) ** 2) / 3),
                                 0.25 * np.exp(-((xx - 4) ** 2 + (yy - 2) ** 2) / 6)]):
            x0 = cx - 0.27 + m * 0.3
            ax.imshow(arr, extent=(x0, x0 + 0.24, cy - 0.12, cy + 0.12), cmap=hm, vmin=0, vmax=1, origin="lower", zorder=9)
            ax.add_patch(Rectangle((x0, cy - 0.12), 0.24, 0.24, fc="none", ec=GREY, lw=0.5, zorder=9.5))
        ax.text(cx, cy - 0.2, "before  after", ha="center", va="center", fontsize=4.2, color="#555555", zorder=9.5)
    else:        # recovery curve with bolt
        t = np.linspace(0, 1, 40)
        ax.plot(cx - 0.22 + 0.42 * t, cy - 0.16 + 0.3 * (1 - np.exp(-4 * t)), color=col, lw=1.6, zorder=9)
        ax.plot([cx - 0.24, cx + 0.22], [cy - 0.17, cy - 0.17], color=GREY, lw=0.6, zorder=9)
        ax.plot([cx - 0.24, cx - 0.24], [cy - 0.17, cy + 0.18], color=GREY, lw=0.6, zorder=9)
        bolt = [(0.02, 0.2), (-0.06, 0.04), (0.0, 0.04), (-0.05, -0.1), (0.07, 0.07), (0.01, 0.07), (0.06, 0.2)]
        ax.add_patch(Polygon([(cx + 0.06 + x, cy + y) for x, y in bolt], closed=True, fc="#F4C430", ec=NAVY,
                             lw=0.4, zorder=10))
    if a in (90, -90):     # text to the right of the icon
        tx, ha = cx + ICON_R + 0.16, "left"
        ax.text(tx, cy + 0.05, name, ha=ha, va="bottom", fontsize=8, fontweight="bold", color=col, zorder=12)
        ax.text(tx, cy, desc[k], ha=ha, va="top", fontsize=6.2, color="#2B2B2B", linespacing=1.25, zorder=12)
    else:                  # text below the icon
        ax.text(cx, cy - ICON_R - 0.12, name, ha="center", va="top", fontsize=8, fontweight="bold", color=col, zorder=12)
        ax.text(cx, cy - ICON_R - 0.36, desc[k], ha="center", va="top", fontsize=6.2, color="#2B2B2B",
                linespacing=1.25, zorder=12)

# inputs (top-left) and output (bottom-right)
for i, (lab, col, sub) in enumerate([("$D_f$", RED, "forget set"), ("$D_r$", GREEN, "retain set")]):
    x0, y0 = -3.15, 2.3 - i * 0.42
    ax.add_patch(FancyBboxPatch((x0, y0 - 0.15), 1.05, 0.3, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=tint(col, 0.85), ec=col, lw=0.9, zorder=8))
    ax.text(x0 + 0.2, y0, lab, ha="center", va="center", fontsize=7.4, color=col, fontweight="bold", zorder=9)
    ax.text(x0 + 0.4, y0, sub, ha="left", va="center", fontsize=5.8, color="#333333", zorder=9)
lx, ly = P(SR, 90)
ax.add_patch(FancyArrowPatch((-2.05, 2.1), (lx - ICON_R - 0.1, ly + 0.05), connectionstyle="arc3,rad=-0.15",
                             arrowstyle="-|>", mutation_scale=10, color=NAVY, lw=1.2, zorder=7))
ex, ey = -3.15, -2.2
ax.add_patch(FancyBboxPatch((ex, ey - 0.21), 1.45, 0.44, boxstyle="round,pad=0,rounding_size=0.14",
                            fc=tint(GREEN, 0.82), ec=GREEN, lw=1.0, zorder=8))
ax.text(ex + 0.725, ey + 0.07, "$M_u$ + evidence report", ha="center", va="center", fontsize=6.6, fontweight="bold",
        color=NAVY, zorder=9)
ax.text(ex + 0.725, ey - 0.1, "released if no knowledge returns", ha="center", va="center", fontsize=5,
        color="#333333", zorder=9)
ax.add_patch(FancyArrowPatch((-2.25, -1.12), (ex + 0.725, ey + 0.25), connectionstyle="arc3,rad=0.15",
                             arrowstyle="-|>", mutation_scale=10, color=GREEN, lw=1.2, zorder=7))
ax.text(-2.3, -1.62, "no recovery", ha="left", va="center", fontsize=5.6, color=GREEN, style="italic", zorder=9)

fig.savefig(f"{OUT}/fig3_pipeline.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig(f"{OUT}/fig3_pipeline.png", dpi=260, bbox_inches="tight", pad_inches=0.03)
print("ok")
