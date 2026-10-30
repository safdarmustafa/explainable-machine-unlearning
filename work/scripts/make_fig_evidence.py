"""Where each layer of evidence inspects the model, with one reported example per layer and the number of the
20 representative studies (tab:studies) that report it. Counts are parsed from overleaf_outline_dev/main.tex.
Example values are those already reported in the text: SalUn class forgetting on CIFAR-10 (gao2026illusion),
RMU on WMDP-Bio (lucki2024adversarial), certified circuit edits (uddin2026certified).
Output: overleaf_outline_dev/figures/fig_evidence.pdf (+ .png)"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Ellipse
from matplotlib.colors import LinearSegmentedColormap

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
t = open(f"{P}/overleaf_outline_dev/main.tex").read()
s = t[t.index(r"\label{tab:studies}"):t.index(r"\end{tabularx}", t.index(r"\label{tab:studies}"))]
rows = [r for r in s.split("\\\\") if r"\cite{" in r]
out = rep = rec = formal = all3 = 0
for r in rows:
    if "Formal" in r: formal += 1; continue
    o, p_, c = ["checkmark" in x for x in r.split("&")[4:7]]
    out += o; rep += p_; rec += c; all3 += o and p_ and c
N = len(rows); assert N == 20

BLUE, ORANGE, PURPLE, GREEN = "#2F6DB5", "#E07B39", "#7B5EA7", "#3C8D3C"
INK, GREY, LIGHT = "#2D3748", "#8A94A6", "#E7EBF0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
fig = plt.figure(figsize=(7.4, 4.0))
ax = fig.add_axes([0, 0, 0.66, 1]); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
ASP = (4.0 / 6.2) / (7.4 * 0.66 / 10)  # x-units per y-unit for round markers

def box(x, y, w, h, fc, ec, lw=0.8, r=0.12, z=2, a=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=z, alpha=a))

# ---- the model: input, five hidden layers, output head
LX = [2.35, 3.25, 4.15, 5.05, 5.95]; NY = np.linspace(2.05, 4.15, 5); Y0, Y1 = 1.75, 4.45
box(0.25, 2.6, 1.35, 1.0, "white", "#B8C0CC")
ax.text(0.92, 3.27, "Input", ha="center", fontsize=6.6, fontweight="bold", color=INK)
ax.text(0.92, 2.88, "query from\nthe forget set", ha="center", va="center", fontsize=5.6, color=GREY, linespacing=1.0)
box(1.95, Y0 - 0.12, 4.4, Y1 - Y0 + 0.24, "#F6F8FB", "#C9D1DC", lw=0.8, r=0.2, z=0)
ax.text(4.15, Y1 + 0.03, "hidden layers (weights and activations)", ha="center", fontsize=5.5, color=GREY, style="italic")
circuit = {(1, 1), (1, 3), (2, 2), (2, 3)}           # units highlighted as the certified circuit
for i in range(len(LX) - 1):
    for a in range(5):
        for b in range(5):
            on = (i, a) in circuit and (i + 1, b) in circuit
            ax.plot([LX[i], LX[i + 1]], [NY[a], NY[b]], color=GREEN if on else "#D5DBE3",
                    lw=1.3 if on else 0.35, zorder=1 if not on else 2.5)
for i, x in enumerate(LX):
    for a, y in enumerate(NY):
        on = (i, a) in circuit
        ax.add_patch(Ellipse((x, y), 0.26 * ASP, 0.26, fc=GREEN if on else "white", ec=GREEN if on else "#7D8796", lw=0.8, zorder=3))
ax.annotate("", xy=(LX[0] - 0.2, 3.1), xytext=(1.6, 3.1), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9))
# output head
box(6.6, 2.55, 0.95, 1.1, "white", BLUE, lw=1.1)
ax.text(7.07, 3.25, "Output", ha="center", fontsize=6.4, fontweight="bold", color=BLUE)
ax.text(7.07, 2.85, "predictions", ha="center", va="center", fontsize=5.6, color=GREY, linespacing=1.0)
ax.annotate("", xy=(6.6, 3.1), xytext=(LX[-1] + 0.2, 3.1), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9))

def callout(x, y, w, h, col, title, lines, ex):
    h = 0.44 + 0.155 * (lines.count("\n") + 1) + 0.14 + 0.155 * (ex.count("\n") + 1) + 0.04
    box(x, y, w, h, "white", col, lw=1.1, r=0.1, z=4)
    ax.add_patch(Rectangle((x, y + h - 0.3), w, 0.3, fc=col, ec="none", zorder=4.5))
    ax.text(x + 0.1, y + h - 0.15, title, va="center", fontsize=6.5, fontweight="bold", color="white", zorder=5)
    ax.text(x + 0.1, y + h - 0.42, lines, va="top", fontsize=5.7, color=INK, zorder=5, linespacing=1.15)
    ax.text(x + 0.1, y + 0.08, ex, va="bottom", fontsize=5.7, color=col, fontweight="bold", zorder=5, linespacing=1.1)

# 1 output-level (blue), right of the output head
callout(7.62, 3.95, 2.36, 1.45, BLUE, "1  Output-level", "Score the answers of the\nmodel on the forget and\nretain sets",
        "forget accuracy: 0%")
ax.plot([7.55, 7.62], [3.4, 4.0], color=BLUE, lw=0.9)
# 2 representation-level (purple): probe on layer 4
px, py = LX[3], NY[0]
ax.add_patch(Ellipse((px, 1.05), 0.44 * ASP, 0.44, fc="white", ec=PURPLE, lw=1.4, zorder=4))
ax.plot([px + 0.15, px + 0.32], [1.05 - 0.15, 1.05 - 0.32], color=PURPLE, lw=1.6, zorder=4)
ax.plot([px, px], [1.27, py - 0.13], color=PURPLE, lw=1.0, ls=(0, (2, 1.5)), zorder=3)
callout(5.6, 0.12, 3.05, 1.35, PURPLE, "2  Representation-level", "Train a linear probe on the\nfeatures of the unlearned model",
        "same model, probe: 92.57%\n(retrained reference: 77.35%)")
ax.plot([px + 0.22, 5.6], [1.05, 0.95], color=PURPLE, lw=0.9)
# 3 recovery (orange): relearning loop over the top
arc = FancyArrowPatch((7.1, 3.66), (LX[2], Y1 + 0.15), connectionstyle="arc3,rad=0.38",
                      arrowstyle="-|>,head_width=3.5,head_length=5", color=ORANGE, lw=1.5, ls="--", zorder=3)
ax.add_patch(arc)
callout(0.12, 4.68, 3.3, 1.45, ORANGE, "3  Recovery testing", "Fine-tune on a few forget samples\nor attack with adversarial prompts",
        "RMU, WMDP-Bio: 29.9% → 62.4%\nafter fine-tuning on 5 samples")
# 4 formal (green): the highlighted circuit
callout(0.12, 0.12, 3.0, 1.3, GREEN, "4  Formal certification", "Prove that an edit to a circuit\nremoves the target behaviour",
        "certified circuit edits, under\nstated assumptions")
ax.plot([3.12, LX[1] - 0.05], [0.9, NY[1] - 0.14], color=GREEN, lw=0.9)

# access ribbon
cm = LinearSegmentedColormap.from_list("acc", ["#DCE6F2", "#2D3748"])
ax.imshow(np.linspace(0, 1, 256)[None, :], extent=(3.75, 9.95, 5.72, 5.92), cmap=cm, aspect="auto", zorder=1)
ax.text(3.8, 5.82, "black-box queries", va="center", fontsize=5.6, color=INK, zorder=2)
ax.text(9.9, 5.82, "white-box weights", va="center", ha="right", fontsize=5.6, color="white", zorder=2)
ax.text(6.85, 6.05, "access required", ha="center", fontsize=5.8, color=GREY, style="italic")

# ---- right panel: waffle of the 20 representative studies
bx = fig.add_axes([0.685, 0.06, 0.305, 0.88]); bx.set_xlim(0, 10); bx.set_ylim(0, 10); bx.axis("off")
bx.text(0, 9.75, "Representative studies\nreporting each layer", fontsize=7, fontweight="bold", color=INK, va="top")
L = [("1  Output-level", out, BLUE), ("2  Representation-level", rep, PURPLE),
     ("3  Recovery testing", rec, ORANGE), ("4  Formal certification", formal, GREEN)]
for k, (name, n, col) in enumerate(L):
    y = 7.55 - k * 1.85
    bx.text(0, y + 0.55, name, fontsize=6.3, color=col, fontweight="bold")
    bx.text(10, y + 0.55, f"{n} of {N}", fontsize=6.6, color=col, fontweight="bold", ha="right")
    for j in range(N):
        cx = (j % 10) * 1.0; cy = y - (j // 10) * 0.62
        bx.add_patch(FancyBboxPatch((cx + 0.06, cy - 0.22), 0.82, 0.48, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=col if j < n else LIGHT, ec="none"))
bx.add_patch(FancyBboxPatch((0, 0.0), 10, 0.85, boxstyle="round,pad=0,rounding_size=0.2", fc="#FBECEC", ec="#E3B4B4", lw=0.6))
bx.text(5, 0.43, f"{all3} of the {N - formal} empirical studies report\noutput, representation and recovery evidence",
        ha="center", va="center", fontsize=5.9, color="#8E1B1B", fontweight="bold")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_evidence.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_evidence.png", dpi=300, bbox_inches="tight")
print(dict(out=out, rec=rec, rep=rep, formal=formal, all3=all3))
