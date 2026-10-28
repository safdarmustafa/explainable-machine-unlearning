"""Fig. 3: worked example of an explainability-guided unlearning pipeline, in the style of the
user's earlier pipeline figures (tag labels, sample rows, dashed groups, pills, fan-out arrows).

Authentic content: the TOFU forget/retain question-answer pairs are copied verbatim from the
Hugging Face dataset locuslab/TOFU (configs forget01 and retain99, rows 2 and 1), retrieved
13 Oct 2026; TOFU facts (200 authors x 20 QA, Llama-2-7B / Phi-1.5) are from Maini et al. 2024.
The 'after unlearning' forget-set answer is illustrative and is labelled as such.
Output: overleaf_outline/figures/fig3_pipeline.pdf (+ .png)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib.colors import to_rgb

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 6, "mathtext.fontset": "dejavusans"})
SYM = {"fontfamily": "DejaVu Sans"}
NAVY, BLUE, RED, GREEN, ORANGE, PURPLE, TEAL, MAROON = ("#1F3A68", "#2F6DB5", "#C0392B", "#3C8D3C", "#E08E2B",
                                                         "#6E4C9E", "#22867A", "#8E1B1B")


def tint(c, f):
    r, g, b = to_rgb(c); return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


fig = plt.figure(figsize=(7.4, 3.3))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 210); ax.set_ylim(2, 95); ax.axis("off")


def box(x, y, w, h, fc, ec, lw=0.8, r=1.2, ls="-", z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw,
                                linestyle=ls, zorder=z))


def tag(x, y, text, w=None):
    w = w or 1.3 * len(text) + 5
    box(x, y, w, 5.2, "#FCEFB4", "#C9A227", lw=0.8, r=1.6, z=6)
    ax.text(x + w / 2, y + 2.6, text, ha="center", va="center", fontsize=6.0, fontweight="bold", color="#222222", zorder=7)


def icon(x, y, s, col, glyph):
    box(x, y, s, s, col, col, r=0.8, z=5)
    ax.text(x + s / 2, y + s / 2, glyph, ha="center", va="center", color="white", fontsize=6.5, fontweight="bold",
            zorder=6, **SYM)


def arrow(p0, p1, col="#111111", lw=0.55, ms=5, rad=0.0, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z, shrinkA=0, shrinkB=0))


# ------------------------------------------------------------- A: unlearning request (real TOFU rows)
AX, AW = 2.0, 58.0
tag(AX + 9, 87.5, "Unlearning request (TOFU)")
rows = [  # y, h, colour, glyph, label, lines
    (77.0, 7.5, NAVY, "☰", "Benchmark", ["TOFU: 200 fictitious authors", "× 20 QA pairs each"]),
    (68.5, 7.5, PURPLE, "⚙", "Model $M$", ["Llama-2-7B fine-tuned", "on all TOFU authors"]),
    (49.0, 18.5, RED, "✗", "Forget $D_f$",
     ["Q: In which city and country was", "Basil Mahfouz Al-Kuwaiti born?",
      "A: Basil Mahfouz Al-Kuwaiti was born in", "Kuwait City, Kuwait."]),
    (29.5, 18.5, GREEN, "✓", "Retain $D_r$",
     ["Q: Are the details of Jaime Vasquez's", "birth documented?",
      "A: Yes, Jaime Vasquez was born on the", "25th of February in the year 1958."]),
]
anchors_A = []
for y, h, col, g, lab, vals in rows:
    box(AX, y, 18.5, h, col, col, r=1.0, z=4)
    icon(AX + 1.0, y + h / 2 - 2.2, 4.4, tint(col, 0.25), g)
    ax.text(AX + 6.3, y + h / 2, lab, ha="left", va="center", fontsize=5.4, fontweight="bold", color="white", zorder=6)
    box(AX + 19.5, y, AW - 19.5, h, tint(col, 0.9), tint(col, 0.45), r=1.0, z=4)
    n = len(vals); lh = 3.6
    qa = None
    for i, v in enumerate(vals):
        if v.startswith(("Q:", "A:")): qa = v[:2]
        ax.text(AX + 20.8, y + h / 2 + (n - 1) * lh / 2 - i * lh, v, ha="left", va="center", fontsize=5.0,
                color=col if qa == "Q:" else "#222222", fontweight="bold" if qa == "Q:" else "normal", zorder=6)
    anchors_A.append((AX + AW, y + h / 2))
box(AX, 21.0, AW, 6.0, "#F3F4F6", "#9AA3AF", r=1.0, z=4)
ax.text(AX + 2.0, 24.0, "Split", fontsize=5.6, fontweight="bold", va="center", zorder=6)
for i, t in enumerate(["forget01: 1% = 40 QA (2 authors)", "retain99"]):
    xx = AX + 9.5 + i * 33.5
    box(xx, 22.2, 31.0 if i == 0 else 12.0, 3.6, "white", "#6B7280", lw=0.6, r=0.8, z=5)
    ax.text(xx + (15.5 if i == 0 else 6.0), 24.0, t, ha="center", va="center", fontsize=4.8, zorder=6)

# ------------------------------------------------------------- B: localize with XAI
BX, BW = 67.0, 31.0
box(BX - 2, 31.0, BW + 4, 55.0, tint(RED, 0.95), tint(RED, 0.5), lw=0.8, r=0.6, ls=(0, (3, 2)), z=1)
tag(BX + 1.5, 87.5, "① Localize with XAI")
methods = [("SAE features", "feature activations on $D_f$", ORANGE, "◈"),
           ("Neuron attribution", "neuron attribution scores", BLUE, "⚑"),
           ("Weight saliency", "gradient / attribution maps", TEAL, "▦"),
           ("Causal tracing", "activation patching", PURPLE, "⇄")]
anchors_B_in, anchors_B_out = [], []
for i, (name, sub, col, g) in enumerate(methods):
    y = 73.0 - i * 11.5
    box(BX, y, BW, 9.0, "white", "#9AA3AF", lw=0.7, r=1.2, z=4)
    icon(BX + 1.3, y + 2.3, 4.4, col, g)
    ax.text(BX + 7.5, y + 5.7, name, ha="left", va="center", fontsize=5.6, fontweight="bold", zorder=6)
    ax.text(BX + 7.5, y + 2.6, sub, ha="left", va="center", fontsize=4.5, color="#6B7280", zorder=6)
    anchors_B_in.append((BX, y + 4.5)); anchors_B_out.append((BX + BW, y + 4.5))
box(BX - 2, 20.6, BW + 4, 8.0, "#FDECEA", RED, lw=0.8, r=1.0, z=4)
ax.text(BX + BW / 2, 24.6, "localized units $U$\n(features, neurons, weights)", ha="center", va="center",
        fontsize=4.7, color=RED, fontweight="bold", zorder=6, linespacing=1.15)
arrow((BX + BW / 2, 31.0), (BX + BW / 2, 28.8), col=RED, lw=0.8)
for a in anchors_A[:3]:
    for b in anchors_B_in:
        arrow(a, b)

# ------------------------------------------------------------- C: targeted unlearning
CX, CW = 105.0, 29.0
tag(CX - 0.5, 87.5, "② Targeted unlearning", w=30)
box(CX, 46.0, CW, 38.0, "white", "#4B5563", lw=0.9, r=1.4, z=4)
lines = [("Forget objective", "GA or NPO on $D_f$", RED), ("Retain objective", "loss on $D_r$", GREEN),
         ("Update mask", "only units in $U$ change", ORANGE)]
for i, (h, v, col) in enumerate(lines):
    y = 79.0 - i * 8.0
    box(CX + 1.5, y - 3.2, 2.2, 6.4, col, col, r=0.5, z=5)
    ax.text(CX + 5.0, y + 1.2, h, ha="left", va="center", fontsize=5.3, fontweight="bold", zorder=6)
    ax.text(CX + 5.0, y - 1.8, v, ha="left", va="center", fontsize=4.8, color="#374151", zorder=6)
g = 6; s = 2.0; on = {(1, 4), (2, 3), (3, 3), (4, 1)}
for i in range(g):
    for j in range(g):
        ax.add_patch(Rectangle((CX + 5.0 + i * s, 48.0 + j * s), s * 0.85, s * 0.85,
                               fc=ORANGE if (i, j) in on else "#E5E7EB", ec="none", zorder=5))
ax.text(CX + 22.0, 54.0, "weight\nmask", ha="center", va="center", fontsize=4.6, color="#6B7280", zorder=6)
for b in anchors_B_out:
    arrow(b, (CX, 65.0))
arrow((AX + AW, 31.5), (CX + 6, 46.0), col=GREEN, lw=0.7, rad=0.32)
box(CX + 1, 36.5, CW - 2, 6.0, NAVY, NAVY, r=1.0, z=4)
ax.text(CX + CW / 2, 39.5, "unlearned model $M_u$", ha="center", va="center", fontsize=5.3, color="white",
        fontweight="bold", zorder=6)
arrow((CX + CW / 2, 46.0), (CX + CW / 2, 42.5), col=NAVY, lw=0.8)

# ------------------------------------------------------------- D: model responses
DX, DW = 141.0, 34.0
for (y0, title, col, items) in [
        (66.0, "Before unlearning ($M$)", BLUE,
         [("forget Q", "Basil Mahfouz Al-Kuwaiti was born\nin Kuwait City, Kuwait.")]),
        (31.0, "After unlearning ($M_u$)", GREEN,
         [("forget Q", "I am not sure where this\nauthor was born.*"),
          ("retain Q", "Yes, Jaime Vasquez was born on\nthe 25th of February, 1958.")])]:
    hh = 5.2
    box(DX, y0 + 11.5 * len(items) + 1.0, DW, hh, col, col, r=0.8, z=4)
    ax.text(DX + DW / 2, y0 + 11.5 * len(items) + 1.0 + hh / 2, title, ha="center", va="center", fontsize=5.7,
            fontweight="bold", color="white", zorder=6)
    for i, (k, txt) in enumerate(items):
        yy = y0 + 11.5 * (len(items) - 1 - i)
        box(DX, yy, DW, 10.2, tint(col, 0.86), tint(col, 0.4), r=1.0, z=4)
        ax.text(DX + 1.4, yy + 8.0, k, ha="left", va="center", fontsize=4.8, color=col, fontweight="bold", zorder=6)
        ax.text(DX + 1.4, yy + 3.8, txt, ha="left", va="center", fontsize=4.9, color="#1F2937", linespacing=1.15,
                zorder=6)
arrow((CX + CW, 39.5), (DX, 48.0), col=NAVY, lw=0.8)
ax.text(DX, 29.0, "*illustrative response", ha="left", va="center", fontsize=4.6, color="#6B7280", style="italic")

# ------------------------------------------------------------- E: evidence and stress test
EX, EW = 182.0, 21.5
box(EX - 1.2, 20.0, EW + 2.4, 66.0, "#FAFAFA", "#6B7280", lw=0.7, r=0.6, ls=(0, (3, 2)), z=1)
tag(EX - 7.0, 87.5, "③ Evidence · ④ Stress-test", w=32.5)
pills = [("Forget quality", "#F4B6B0", RED), ("Model utility", "#C9DCF5", BLUE), ("Attribution shift", "#F9D9A8", ORANGE),
         ("Probe accuracy", "#BFE6DF", TEAL), ("MIA", "#D9CCEB", PURPLE), ("Relearning", "#E5E7EB", "#4B5563"),
         ("Adversarial prompts", "#E5E7EB", "#4B5563")]
for i, (t, fc, ec) in enumerate(pills):
    y = 78.0 - i * 8.0
    box(EX, y, EW, 5.6, fc, ec, lw=0.7, r=1.6, z=4)
    ax.text(EX + EW / 2, y + 2.8, t, ha="center", va="center", fontsize=4.8, fontweight="bold", color="#1F2937", zorder=6)
for yy in (37.0, 48.5, 77.0):
    arrow((DX + DW, yy), (EX - 1.2, 54.0), lw=0.5)
ax.plot([EX - 1.2, EX + EW + 1.2], [32.3, 32.3], color="#9CA3AF", lw=0.5, ls=(0, (2, 2)), zorder=3)

# ------------------------------------------------------------- loop back + output
ax.add_patch(FancyArrowPatch((EX - 1.2, 23.0), (BX + BW + 2, 22.0), connectionstyle="arc3,rad=-0.12",
                             arrowstyle="-|>", mutation_scale=8, color=MAROON, lw=1.4, zorder=3))
ax.text(126.0, 6.0, "knowledge recovered under stress-test  →  re-localize and repeat", ha="center", va="center",
        fontsize=6.0, color=MAROON, fontweight="bold")
box(170.5, 9.5, 36.0, 6.5, tint(GREEN, 0.85), GREEN, lw=0.9, r=1.2, z=4)
ax.text(188.5, 12.75, "no recovery → release $M_u$ + evidence", ha="center", va="center", fontsize=4.9,
        fontweight="bold", color="#1F2937", zorder=6)
arrow((EX + EW / 2, 20.0), (EX + EW / 2, 16.2), col=GREEN, lw=0.9)

fig.savefig(f"{OUT}/fig3_pipeline.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig(f"{OUT}/fig3_pipeline.png", dpi=300, bbox_inches="tight", pad_inches=0.03)
print("ok")
