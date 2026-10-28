"""Fig. 5 (v2, 15 Oct 2026): future-directions wheel for explainable machine unlearning.

Layout inspired by the user's reference (concentric, colour-coded boxes joined by curved arrows).
Every label is taken from the section 'Future challenges and directions' in paper.tex:
  hub        = goal stated in the closing paragraph (assurance science of machine forgetting)
  inner ring = the seven evidence channels of the evidence-fusion equation E_MU
  band       = the two subsections (evidence-related; model and integration) plus the closing
               run-ins (causal/mechanistic interpretability, human judgement, governance)
  outer ring = one box per run-in paragraph, with the open direction stated there.
No data are plotted. The v1 staircase is kept in make_fig5_v1_staircase.py.
Output: overleaf_outline/figures/fig5_roadmap.pdf (+ .png)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge, Circle, FancyArrowPatch
from matplotlib.colors import to_rgb

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 6,
                     "mathtext.fontset": "dejavusans"})
INK = "#1F2937"


def tint(c, f):
    r, g, b = to_rgb(c)
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def shade(c, f):
    r, g, b = to_rgb(c)
    return (r * (1 - f), g * (1 - f), b * (1 - f))


# ---------------------------------------------------------------- content (from paper.tex)
# IDs match Fig. 4 (challenges 1-7 and A-C); "G" marks the cross-cutting ring of Fig. 4
CLUSTERS = [
    ("Evidence-related challenges", "#2563EB", [
        ("1", "Standardized\nbenchmarks",
         "jointly test forgetting, utility,\nprivacy, explanations, recovery"),
        ("2", "Privacy leakage and\nauditing silos",
         "explanations and unlearning leak\nmembership; owner lacks access"),
        ("3", "Privacy-preserving\naudit explanations",
         "evidence of deletion without\nre-exposing deleted data"),
        ("4", "Black-box and\nthird-party auditing",
         "what an API-only auditor\ncan establish"),
        ("5", "Diverse, calibrated\nevidence",
         "which decodability is residual;\nrecovery tests as standard"),
        ("6", "Sequential and\ncontinual requests",
         "track forgetting, utility and\nexplanations over sequences"),
        ("7", "Faithful, stable\nexplanations",
         "validate explanation shift against\nindependent forgetting criteria"),
    ]),
    ("Foundation models and scale", "#EA580C", [
        ("A", "Foundation\nmodels and scale",
         "retraining references and recovery\ntests become costly"),
        ("A", "Large language\nmodels",
         "multi-hop recovery;\nreasoning traces"),
        ("A", "Diffusion and\ngenerative models",
         "ground erasure in the denoising\nnetwork, not the text interface"),
        ("A", "Multimodal and\ncompound AI systems",
         "cross-modal consistency; deletion\nacross retrieval, memory, tools"),
    ]),
    ("Integration and governance", "#059669", [
        ("B", "Advanced\nevidence fusion",
         "calibrate, weight and combine\nchannels; resolve disagreements"),
        ("C", "Causal and mechanistic\ninterpretability",
         "interventional tests of features,\nexperts and circuits"),
        ("G", "Human-centred\nauditing",
         "do explanations help auditors\ndetect failed unlearning?"),
        ("G", "Governance and\nshared standards",
         "unlearning is not legal compliance;\njoint standards with regulators"),
    ]),
]
CHANNELS = [("Behaviour", "#64748B"), ("XAI\n($\\Delta_E$)", "#7C3AED"), ("Represen-\ntation", "#0891B2"),
            ("Privacy", "#DB2777"), ("Recovery", "#DC2626"), ("Reference", "#CA8A04"), ("Formal", "#16A34A")]

# ---------------------------------------------------------------- geometry
R_HUB, R_IN, R_OUT = 1.2, 1.28, 2.22          # hub disc, channel donut
R_BAND_IN, R_BAND_OUT = 2.4, 2.72              # cluster band
BW, BH = 2.45, 0.92                             # box size
XC = 4.85                                       # column centres at +/- XC
YTOP = 4.15
# box centres: evidence = left column; model = right column (top); causal = right column (bottom)
pos = [[(-XC, YTOP - i * (2 * YTOP) / 6) for i in range(7)],
       [(XC, YTOP - i * 1.19) for i in range(4)],
       [(XC, -YTOP + (3 - i) * 1.19) for i in range(4)]]
angles = [[np.degrees(np.arctan2(y, x)) % 360 for x, y in col] for col in pos]
angles[1] = [((t + 180) % 360) - 180 for t in angles[1]]
angles[2] = [((t + 180) % 360) - 180 for t in angles[2]]
slot = 12.0

fig, ax = plt.subplots(figsize=(7.2, 5.62))
ax.set_xlim(-6.2, 6.2); ax.set_ylim(-4.75, 4.75); ax.set_aspect("equal"); ax.axis("off")

# soft background halo
for r, al in [(3.35, 0.05), (3.0, 0.06)]:
    ax.add_patch(Circle((0, 0), r, fc="#E0E7FF", ec="none", alpha=al, zorder=0))

# ---------------------------------------------------------------- cluster band (arcs) + curved text
for (name, col, items), group in zip(CLUSTERS, angles):
    th1, th2 = {0: (92, 268), 1: (3, 88), 2: (-88, -3)}[[c[0] for c in CLUSTERS].index(name)]
    ax.add_patch(Wedge((0, 0), R_BAND_OUT, th1, th2, width=R_BAND_OUT - R_BAND_IN,
                       fc=col, ec="white", lw=1.2, zorder=3))
    # curved label along the band
    mid = (th1 + th2) / 2
    rr = (R_BAND_IN + R_BAND_OUT) / 2
    txt = name.upper()
    flip = np.sin(np.radians(mid)) < -0.05     # bottom half: read left-to-right
    for k, ch in enumerate(txt):
        off = (k - (len(txt) - 1) / 2) * (2.15 if len(txt) > 24 else 2.75)
        th = mid + off if flip else mid - off
        x, y = rr * np.cos(np.radians(th)), rr * np.sin(np.radians(th))
        rot = th + 90 if flip else th - 90
        ax.text(x, y, ch, rotation=rot, ha="center", va="center", fontsize=5.2,
                color="white", fontweight="bold", zorder=4, rotation_mode="anchor")

# ---------------------------------------------------------------- evidence-channel donut
n = len(CHANNELS)
for i, (lab, col) in enumerate(CHANNELS):
    t1 = 90 - i * 360 / n + 360 / n / 2 - 360 / n
    t2 = t1 + 360 / n
    ax.add_patch(Wedge((0, 0), R_OUT, t1, t2, width=R_OUT - R_IN, fc=tint(col, 0.15),
                       ec="white", lw=1.4, zorder=3))
    tm = np.radians((t1 + t2) / 2); rm = (R_IN + R_OUT) / 2
    ax.text(rm * np.cos(tm), rm * np.sin(tm), lab, ha="center", va="center", fontsize=6.0,
            color="white", fontweight="bold", zorder=4, linespacing=0.95)

# hub
ax.add_patch(Circle((0, 0), R_HUB, fc="#0F172A", ec="white", lw=1.5, zorder=5))
ax.add_patch(Circle((0, 0), R_HUB - 0.07, fc="none", ec="#38BDF8", lw=0.6, zorder=6))
ax.text(0, 0.5, "$\\mathcal{E}_{MU}$", ha="center", va="center", fontsize=10, color="#7DD3FC", zorder=6)
ax.text(0, 0.02, "Trustworthy\nexplainable\nunlearning", ha="center", va="center", fontsize=7.4,
        color="white", fontweight="bold", zorder=6, linespacing=1.05)
ax.text(0, -0.64, "assurance science\nof machine forgetting", ha="center", va="center", fontsize=4.6,
        color="#CBD5E1", style="italic", zorder=6, linespacing=1.0)

# ---------------------------------------------------------------- outer boxes, connectors, arrows
num = 0
centres = []
for (name, col, items), group, pts in zip(CLUSTERS, angles, pos):
    cpts = []
    for (bid, title, sub), th, (cx, cy) in zip(items, group, pts):
        num += 1
        t = np.radians(th)
        cpts.append((cx, cy, th))
        # connector: inner-edge midpoint of the box -> point on the band
        sx = np.sign(cx)
        p1 = (cx - sx * BW / 2, cy)
        tt = np.arctan2(cy, p1[0])
        p0 = (R_BAND_OUT * np.cos(tt), R_BAND_OUT * np.sin(tt))
        ax.add_patch(FancyArrowPatch(p1, p0, arrowstyle="-|>", mutation_scale=6, lw=0.9,
                                     color=tint(col, 0.25), zorder=2, shrinkA=0, shrinkB=1))
        ax.add_patch(Circle(p0, 0.05, fc=col, ec="white", lw=0.5, zorder=4))
        # box with coloured header strip
        ax.add_patch(FancyBboxPatch((cx - BW / 2, cy - BH / 2), BW, BH,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=tint(col, 0.9), ec=col, lw=0.9, zorder=5))
        ax.text(cx + 0.1, cy + BH / 2 - 0.08, title, ha="center", va="top", fontsize=6.0,
                color=shade(col, 0.45), fontweight="bold", zorder=7, linespacing=0.98)
        ax.text(cx, cy - BH / 2 + 0.07, sub, ha="center", va="bottom", fontsize=4.85,
                color=INK, zorder=7, linespacing=1.02)
        # number badge
        bx, by = cx - BW / 2 + 0.02, cy + BH / 2 - 0.02
        ax.add_patch(Circle((bx, by), 0.15, fc=col, ec="white", lw=0.8, zorder=8))
        ax.text(bx, by, bid, ha="center", va="center", fontsize=5.4, color="white",
                fontweight="bold", zorder=9)
    centres.append((col, cpts))

# curved flow arrows between consecutive boxes of a column (on the outer side)
for col, cpts in centres:
    for (x0, y0, _), (x1, y1, _) in zip(cpts[:-1], cpts[1:]):
        sx = np.sign(x0)
        xa = x0 + sx * BW * 0.30
        p0, p1 = (xa, y0 - BH / 2 - 0.02), (xa, y1 + BH / 2 + 0.02)
        rad = 0.45 if sx < 0 else -0.45
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>",
                                     mutation_scale=6.5, lw=0.95, color=col, zorder=4, shrinkA=0, shrinkB=0))

fig.savefig(f"{OUT}/fig5_roadmap.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig(f"{OUT}/fig5_roadmap.png", dpi=300, bbox_inches="tight", pad_inches=0.03)
print("saved")
