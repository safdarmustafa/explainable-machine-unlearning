"""Fig. 5: roadmap of evidence for forgetting claims (the Review's backbone figure).

Every label is taken from paper.tex: the evidence channels of the evidence-fusion equation in
'Future challenges and directions', the tools named in the corresponding run-in paragraphs, and
the open directions stated there. No data are plotted.
Output: overleaf_outline/figures/fig5_roadmap.pdf (+ .png)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Polygon
from matplotlib.colors import to_rgb

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 6, "mathtext.fontset": "dejavusans"})
NAVY, ACC, GREY, INK = "#1F3A68", "#C2571A", "#6B7280", "#1F2937"


def shade(f):  # light -> dark navy
    r, g, b = to_rgb(NAVY); return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


steps = [
    ("1", "Behavioural", ["Forget and retain accuracy", "Membership inference", "TOFU, MUSE, WMDP"],
     "captures outputs, not what\nthe model still encodes"),
    ("2", "Explanation shift", ["Attribution maps before", "and after unlearning", "Grad-CAM, SHAP, $\\Delta_E$"],
     "validate against independent\nforgetting criteria"),
    ("3", "Representation", ["Linear probes, CKA", "SAE restoration", "Information decomposition"],
     "calibrate which level of\ndecodability is residual"),
    ("4", "Recovery", ["Relearning, fine-tuning", "Quantization, paraphrase", "Adversarial prompts"],
     "make recovery-aware\nevaluation standard"),
    ("5", "Reference & formal", ["Retrained reference models", "Certified removal", "Certified mechanistic edits"],
     "scale references to\nfoundation models"),
]

fig = plt.figure(figsize=(7.2, 3.9))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 200); ax.set_ylim(0, 108); ax.axis("off")

X0, W, G = 4.0, 30.0, 2.2       # step columns
BASE, RISE = 10.0, 6.0          # baseline and rise per step
CARD_H = 34.0
for k, (num, title, tools, nxt) in enumerate(steps):
    x = X0 + k * (W + G)
    top = BASE + RISE * (k + 1)
    # riser block (the step itself)
    ax.add_patch(Rectangle((x, BASE), W, top - BASE, fc=shade(0.82 - 0.14 * k), ec="none", zorder=1))
    # card sitting on the step
    cy = top + 1.2
    ax.add_patch(FancyBboxPatch((x, cy), W, CARD_H, boxstyle="round,pad=0,rounding_size=1.0", fc="white",
                                ec=shade(0.35), lw=0.8, zorder=3))
    ax.add_patch(Rectangle((x, cy + CARD_H - 7.0), W, 7.0, fc=shade(0.12 + 0.0 * k), ec="none", zorder=4))
    ax.text(x + 2.2, cy + CARD_H - 3.5, num, ha="left", va="center", fontsize=8.5, fontweight="bold",
            color="white", zorder=5)
    ax.text(x + 6.5, cy + CARD_H - 3.5, title, ha="left", va="center", fontsize=6.3, fontweight="bold",
            color="white", zorder=5)
    for i, t in enumerate(tools):
        ax.text(x + 2.0, cy + CARD_H - 11.0 - i * 4.1, t, ha="left", va="center", fontsize=5.5, color=INK, zorder=5)
    ax.plot([x + 2.0, x + W - 2.0], [cy + 11.6, cy + 11.6], color="#D1D5DB", lw=0.6, zorder=5)
    ax.text(x + 2.0, cy + 8.9, "Limitation" if k == 0 else "Open direction", ha="left", va="center", fontsize=5.0,
            fontweight="bold",
            color=ACC, zorder=5)
    ax.text(x + 2.0, cy + 4.5, nxt, ha="left", va="center", fontsize=5.3, color=ACC, style="italic",
            linespacing=1.15, zorder=5)

# top platform: auditable unlearning
px = X0 + 5 * (W + G)
ptop = BASE + RISE * 6
ax.add_patch(Rectangle((px, BASE), 34.0, ptop - BASE, fc=NAVY, ec="none", zorder=1))
cy = ptop + 1.2
PH = CARD_H + 11.0
ax.add_patch(FancyBboxPatch((px, cy), 34.0, PH, boxstyle="round,pad=0,rounding_size=1.0", fc="#F4F6FA",
                            ec=NAVY, lw=1.1, zorder=3))
ax.text(px + 17.0, cy + PH - 4.5, "Auditable unlearning", ha="center", va="center", fontsize=7.4,
        fontweight="bold", color=NAVY, zorder=5)
lines = ["Evidence channels fused:", "$\\mathcal{E}_{MU}$ = {behaviour, XAI,", "representation, privacy,",
         "recovery, reference, formal}", "Privacy-preserving audits", "Third-party auditing"]
ax.plot([px + 2.5, px + 31.5], [cy + PH - 8.5, cy + PH - 8.5], color="#D1D5DB", lw=0.6, zorder=5)
for i, t in enumerate(lines):
    ax.text(px + 2.5, cy + PH - 12.0 - i * 3.9, t, ha="left", va="center", fontsize=5.4, color=INK, zorder=5)
ax.text(px + 2.5, cy + 4.0, "calibrate, weight and combine\nthe channels; shared standards", ha="left", va="center",
        fontsize=5.2, color=ACC, style="italic", linespacing=1.15, zorder=5)
ax.text(px + 2.5, cy + 8.6, "Open direction", ha="left", va="center", fontsize=5.0, fontweight="bold", color=ACC,
        zorder=5)

# axis: strength of evidence
ax.add_patch(FancyArrowPatch((X0, 5.0), (px + 34.0, 5.0), arrowstyle="-|>", mutation_scale=9, color=GREY, lw=1.0))
ax.text(X0, 2.0, "Output level", ha="left", va="center", fontsize=5.6, color=GREY)
ax.text(px + 34.0, 2.0, "Strength of evidence that the target is gone", ha="right", va="center", fontsize=5.6,
        color=GREY)
# 'today' marker on step 1
ax.add_patch(Polygon([(X0 + 15.0, BASE + RISE + 0.2), (X0 + 13.6, BASE + RISE + 2.6 + 0.0),
                      (X0 + 16.4, BASE + RISE + 2.6)], closed=True, fc=ACC, ec="none", zorder=6))
ax.text(X0 + W / 2, BASE + 2.9, "most current evaluations", ha="center", va="center", fontsize=5.3,
        color=ACC, fontweight="bold", zorder=6)

# cross-cutting band along the top
ax.add_patch(FancyBboxPatch((X0, 95.5), px + 34.0 - X0, 9.0, boxstyle="round,pad=0,rounding_size=1.0", fc="white",
                            ec=GREY, lw=0.7, ls=(0, (3, 2)), zorder=2))
ax.text(X0 + 2.5, 100.0, "Cross-cutting", ha="left", va="center", fontsize=6.0, fontweight="bold", color=INK)
cc = ["standardized benchmarks", "sequential and continual requests", "foundation-model scale",
      "causal and mechanistic tests", "human-centred evaluation"]
xx = X0 + 22.0
for t in cc:
    w = 1.08 * len(t) + 4.0
    ax.add_patch(FancyBboxPatch((xx, 97.4), w, 5.2, boxstyle="round,pad=0,rounding_size=2.0", fc="#F3F4F6",
                                ec="#9CA3AF", lw=0.6, zorder=3))
    ax.text(xx + w / 2, 100.0, t, ha="center", va="center", fontsize=5.3, color=INK, zorder=4)
    xx += w + 2.2

fig.savefig(f"{OUT}/fig5_roadmap.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig(f"{OUT}/fig5_roadmap.png", dpi=300, bbox_inches="tight", pad_inches=0.03)
print("ok")
