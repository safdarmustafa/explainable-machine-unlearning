"""Evidence layers for judging forgetting, with the number of the 20 representative studies (Table 1) reporting each.
Counts are parsed from the Out./Rep./Rec. columns of tab:studies in overleaf_outline_dev/main.tex.
Output: overleaf_outline_dev/figures/fig_evidence.pdf (+ .png)"""
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, FancyBboxPatch

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
t = open(f"{P}/overleaf_outline_dev/main.tex").read()
s = t[t.index(r"\label{tab:studies}"):t.index(r"\end{tabularx}", t.index(r"\label{tab:studies}"))]
rows = [r for r in s.split("\\\\") if r"\cite{" in r]
out = rep = rec = formal = all3 = 0
for r in rows:
    if "Formal" in r: formal += 1; continue
    o, p_, c = ["checkmark" in x for x in r.split("&")[4:7]]
    out += o; rep += p_; rec += c; all3 += o and p_ and c
N = len(rows)
assert N == 20

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
fig, ax = plt.subplots(figsize=(7.2, 3.9))
ax.set_xlim(-0.2, 11.4); ax.set_ylim(-0.6, 4.75); ax.axis("off")

LAYERS = [  # bottom to top
    ("Output-level evidence", "What does the model output?",
     "forget and retain accuracy, forget quality,\nmembership inference", "#2F6DB5", out),
    ("Recovery testing", "Does the target come back?",
     "relearning on a few samples,\nadversarial and jailbreak prompts", "#E07B39", rec),
    ("Representation-level evidence", "What does the model still encode?",
     "linear probes, SAE restoration, activation\npatching, information decomposition", "#7B5EA7", rep),
    ("Formal certification", "What can be proved?", "certified circuit edits", "#3C8D3C", formal),
]
cx, base_w, top_w, h, gap = 3.75, 6.6, 3.2, 1.0, 0.08
for k, (name, q, tools, col, n) in enumerate(LAYERS):
    y0, y1 = k * (h + gap), k * (h + gap) + h
    w0 = base_w - (base_w - top_w) * (y0 / (4 * (h + gap) - gap))
    w1 = base_w - (base_w - top_w) * (y1 / (4 * (h + gap) - gap))
    ax.add_patch(Polygon([(cx - w0 / 2, y0), (cx + w0 / 2, y0), (cx + w1 / 2, y1), (cx - w1 / 2, y1)],
                         closed=True, facecolor=col, edgecolor="white", lw=1.5, alpha=0.93))
    small = k == 3
    ax.text(cx, y1 - 0.2, name, ha="center", va="center", color="white", fontsize=7.6,
            fontweight="bold")
    ax.text(cx, (y0 + y1) / 2 + 0.02, q, ha="center", va="center", color="white", fontsize=6.6,
            style="italic")
    ax.text(cx, y0 + 0.24, tools, ha="center", va="center", color="white", fontsize=5.9,
            linespacing=1.05)
    # bar of reporting studies
    yb = (y0 + y1) / 2
    bx0, bscale = 7.75, 2.75 / N
    ax.add_patch(FancyBboxPatch((bx0, yb - 0.2), N * bscale, 0.4, boxstyle="round,pad=0,rounding_size=0.06",
                                facecolor="#EEF0F3", edgecolor="none"))
    if n:
        ax.add_patch(FancyBboxPatch((bx0, yb - 0.2), n * bscale, 0.4, boxstyle="round,pad=0,rounding_size=0.06",
                                    facecolor=col, edgecolor="none"))
    ax.text(bx0 + N * bscale + 0.12, yb, f"{n} of {N}", va="center", fontsize=7.2, fontweight="bold", color=col)
    ax.plot([cx + (w0 + w1) / 4 + 0.08, bx0 - 0.1], [yb, yb], color="#B8BEC7", lw=0.6, ls=(0, (2, 2)))

ax.text(7.75, 4 * (h + gap) - 0.02, "Representative studies\nreporting this layer", fontsize=6.8,
        color="#4A5568", fontweight="bold", va="bottom")
ax.text(7.75, -0.4, f"None of the {N - formal} empirical studies reports\noutput, representation and recovery\nevidence together ({all3} of {N - formal}).",
        fontsize=6.4, color="#8E1B1B", va="center")

# access arrow on the left
ax.add_patch(FancyArrowPatch((0.05, -0.15), (0.05, 4.2), arrowstyle="-|>,head_width=3,head_length=5",
                             color="#4A5568", lw=1.1))
ax.text(-0.05, 2.1, "Model access and inspection depth required", rotation=90, ha="right", va="center",
        fontsize=6.6, color="#4A5568")
ax.text(0.15, -0.12, "black-box queries", fontsize=5.8, color="#4A5568", va="bottom")
ax.text(0.15, 3.95, "white-box\nweights and\nactivations", fontsize=5.8, color="#4A5568", va="top")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_evidence.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_evidence.png", dpi=300, bbox_inches="tight")
print(dict(out=out, rec=rec, rep=rep, formal=formal, all3=all3, N=N))
