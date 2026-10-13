"""Figs 1, 3 and 4: conceptual schematics. Content is taken verbatim from the
figure captions and section headings of paper.tex (no data).
Output: overleaf_outline/figures/fig1_overview.pdf, fig3_pipeline.pdf, fig4_challenges.pdf (+ .png)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
NAVY, BLUE, TEAL, ORANGE, PURPLE, GREEN, GREY = "#23395B", "#4C78A8", "#3E9C97", "#E07B39", "#8E5C9E", "#54A24B", "#5B6770"
LIGHT = {NAVY: "#E3E8F0", BLUE: "#E4ECF5", TEAL: "#E1F1F0", ORANGE: "#FBEADF", PURPLE: "#EFE6F3", GREEN: "#E6F2E3"}


def card(ax, x, y, w, h, title, items, col, label=None, fs=6.6, title_fs=7.4, head=0.16):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.025",
                                fc=LIGHT[col], ec=col, lw=0.9))
    ax.add_patch(FancyBboxPatch((x, y + h - head), w, head, boxstyle="round,pad=0,rounding_size=0.025",
                                fc=col, ec=col, lw=0.9))
    ax.text(x + w / 2, y + h - head / 2, title, ha="center", va="center", color="white",
            fontsize=title_fs, fontweight="bold")
    if label:
        ax.text(x + 0.012, y + h + 0.012, label, ha="left", va="bottom", fontsize=9, fontweight="bold", color="black")
    # items may contain "\n" for wrapped lines; vertical space is shared by line count
    lines = [it.count("\n") + 1 for it in items]
    unit = (h - head - 0.04) / max(sum(lines) + 0.6 * (len(items) - 1), 1)
    ytop = y + h - head - 0.02
    for it, n in zip(items, lines):
        indent = 0.035 if it.startswith("  ") else 0.016
        bullet = "–" if it.startswith("  ") else "•"
        txt = it.strip().replace("\n", "\n   ")
        ax.text(x + indent, ytop - unit * n / 2, f"{bullet} {txt}", ha="left", va="center", fontsize=fs,
                color="#1E1E1E", linespacing=1.25)
        ytop -= unit * (n + 0.6)


def arrow(ax, x0, y0, x1, y1, col=GREY, lw=1.2, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=9, color=col, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0))


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.pdf", bbox_inches="tight")
    fig.savefig(f"{OUT}/{name}.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


# ---------------- Fig. 1 ----------------
fig, ax = plt.subplots(figsize=(7.2, 3.3)); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
ax.add_patch(FancyBboxPatch((0.0, 0.88), 1.0, 0.1, boxstyle="round,pad=0,rounding_size=0.02", fc=NAVY, ec=NAVY))
ax.text(0.5, 0.93, "Explainable machine unlearning", ha="center", va="center", color="white", fontsize=9, fontweight="bold")
cols = [
    ("a", "Unlearning\ntargets", ["Samples", "Classes", "Concepts", "Identities", "Factual knowledge"], BLUE),
    ("b", "Explanation\nfamilies", ["Attribution and\nsaliency", "Influence-based", "Concept-based", "Mechanistic"], TEAL),
    ("c", "Intervention\nloci", ["Data", "Objective", "Gradient", "Parameter", "Expert", "Representation", "Output"], ORANGE),
    ("d", "Lifecycle\nroles", ["Localize", "Guide", "Monitor", "Diagnose", "Verify", "Stress-test"], PURPLE),
    ("e", "Evidence of\nforgetting", ["Behavioural", "Explanation-\nderived", "Representation-\nlevel", "Privacy", "Recovery",
                                     "Reference-model", "Formal"], GREEN),
]
W, G = 0.184, 0.0175
for i, (lab, title, items, col) in enumerate(cols):
    x = i * (W + G)
    card(ax, x, 0.02, W, 0.76, title, items, col, label=lab, head=0.15, fs=6.4, title_fs=7)
    if i < 4:
        arrow(ax, x + W + 0.002, 0.40, x + W + G - 0.002, 0.40)
save(fig, "fig1_overview")

# ---------------- Fig. 3 ----------------
fig, ax = plt.subplots(figsize=(7.2, 2.7)); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
stages = [
    ("1  Localize", ["SAE features or\nexpert attribution", "Components linked\nto $D_f$"], BLUE),
    ("2  Targeted\nintervention", ["Updates restricted\nto these components", "Retained knowledge\n($D_r$) preserved"], ORANGE),
    ("3  Explanation and\nbehavioural checks", ["Attribution shift", "Representation\nprobes", "Behavioural tests"], TEAL),
    ("4  Recovery\nstress-test", ["Relearning", "Adversarial prompts", "Detect recoverable\nknowledge"], PURPLE),
]
W, G = 0.208, 0.05
for i, (title, items, col) in enumerate(stages):
    x = 0.005 + i * (W + G)
    card(ax, x, 0.08, W, 0.62, title, items, col, head=0.17, title_fs=6.8, fs=6.3)
    if i < 3:
        arrow(ax, x + W + 0.004, 0.39, x + W + G - 0.004, 0.39, col=NAVY, lw=1.4)
# inputs
for x, txt in [(0.005, "Original model $M$"), (0.14, "Forget set $D_f$"), (0.268, "Retain set $D_r$")]:
    ax.add_patch(FancyBboxPatch((x, 0.84), 0.125, 0.11, boxstyle="round,pad=0,rounding_size=0.02",
                                fc="white", ec=GREY, lw=0.8))
    ax.text(x + 0.0625, 0.895, txt, ha="center", va="center", fontsize=6)
arrow(ax, 0.0675, 0.835, 0.0675, 0.71, col=GREY)
arrow(ax, 0.17, 0.835, 0.17, 0.71, col=GREY)
arrow(ax, 0.3305, 0.835, 0.3305, 0.71, col=GREY)
ax.add_patch(FancyBboxPatch((0.755, 0.84), 0.24, 0.11, boxstyle="round,pad=0,rounding_size=0.02",
                            fc=LIGHT[GREEN], ec=GREEN, lw=0.9))
ax.text(0.875, 0.895, "Unlearned model $M_u$ + evidence", ha="center", va="center", fontsize=6)
arrow(ax, 0.875, 0.71, 0.875, 0.835, col=GREEN)
save(fig, "fig3_pipeline")

# ---------------- Fig. 4 ----------------
fig, ax = plt.subplots(figsize=(7.2, 3.9)); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
left = ["Standardized benchmarks for explainable unlearning",
        "Privacy leakage, auditing silos and\ntrustworthy verification",
        "Privacy-preserving explanations for unlearning audits",
        "Black-box and third-party auditing",
        "Diverse evidence of forgetting",
        "  Representation-level evidence",
        "  Recovery and adversarial evidence",
        "  Reference-model and formal evidence",
        "Sequential and continual unlearning requests",
        "Explanation faithfulness and instability"]
right = ["Foundation models and scale",
         "  Large language models",
         "  Diffusion and generative models",
         "  Multimodal and compound AI systems",
         "Advanced evidence-fusion techniques",
         "Causal and mechanistic interpretability"]
card(ax, 0.0, 0.2, 0.49, 0.78, "Evidence-related challenges", left, BLUE, head=0.09, fs=6.6)
card(ax, 0.51, 0.2, 0.49, 0.78, "Model and integration challenges", right, ORANGE, head=0.09, fs=6.6)
ax.add_patch(FancyBboxPatch((0.0, 0.02), 1.0, 0.13, boxstyle="round,pad=0,rounding_size=0.02", fc=LIGHT[NAVY], ec=NAVY, lw=0.9))
ax.text(0.5, 0.105, "Cross-cutting: human-centred auditing and governance", ha="center", va="center",
        fontsize=7.2, fontweight="bold", color=NAVY)
ax.text(0.5, 0.055, "Collaboration between machine learning, security, law and policy", ha="center", va="center",
        fontsize=6.6, color="#1E1E1E")
save(fig, "fig4_challenges")
print("ok")
