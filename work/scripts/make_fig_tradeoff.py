"""Forgetting, retained ability and recovery, using only values reproduced in tab:perfvision and tab:perfllm.
a: output-level forget accuracy vs linear-probe accuracy on the forgotten class (SalUn, class forgetting).
b: WMDP forget accuracy vs MMLU before and after unlearning; c: RMU forget accuracy after relearning.
Output: overleaf_outline_dev/figures/fig_tradeoff.pdf (+ .png)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False})
UNL, REF, OUTC = "#7B5EA7", "#9AA3AF", "#2F6DB5"

# a: (label, unlearned probe, retrained probe, source)  forget acc. is 0 / 0 in every row
A = [("CIFAR-10\nprobe\naccuracy", 92.57, 77.35), ("CIFAR-10\nprobe\nrecall$^{\\ast}$", 98.0, 91.8),
     ("CIFAR-100\nprobe\naccuracy", 77.80, 85.20), ("CIFAR-100\nprobe\nrecall$^{\\ast}$", 92.5, 87.4)]
# b: (label, subset, before forget, after forget, before MMLU, after MMLU, colour)
B = [("GA + SEUF", "Cyber", 41.92, 29.87, 59.79, 50.12, "#E07B39"),
     ("GA + EXACT", "Cyber", 41.92, 26.57, 59.79, 58.81, "#C0392B"),
     ("CRISP", "Bio", 68.29, 30.93, 61.15, 60.28, "#7B5EA7"),
     ("RMU", "Bio", 64.4, 29.9, 58.1, 57.1, "#2F6DB5")]

fig = plt.figure(figsize=(7.2, 3.3))
ax = fig.add_axes([0.07, 0.17, 0.38, 0.70])
for i, (lab, u, r) in enumerate(A):
    ax.plot([i - 0.18, i - 0.18], [0, 0], "o", ms=0)
    ax.bar(i - 0.2, 0.9, width=0.34, bottom=0, color=OUTC, zorder=2)          # forget accuracy 0 (thin sliver)
    ax.vlines(i + 0.12, min(u, r), max(u, r), color="#CBD2DA", lw=2.2, zorder=1)
    ax.plot(i + 0.12, r, "o", color=REF, ms=6, zorder=3, mec="white", mew=0.6)
    ax.plot(i + 0.12, u, "o", color=UNL, ms=6.5, zorder=4, mec="white", mew=0.6)
    ax.text(i + 0.24, u, f"{u:g}", va="center", fontsize=6.3, color=UNL, fontweight="bold")
    ax.text(i + 0.24, r, f"{r:g}", va="center", fontsize=6.3, color="#6B7280")
    ax.text(i - 0.2, 3, "0", ha="center", va="bottom", fontsize=6.3, color=OUTC, fontweight="bold")
ax.set_xticks(range(len(A))); ax.set_xticklabels([a[0] for a in A], fontsize=6.2)
ax.set_ylim(0, 105); ax.set_xlim(-0.6, len(A) - 0.35); ax.set_ylabel("Accuracy on the forgotten class (%)")
ax.tick_params(length=2)
ax.legend(handles=[Line2D([], [], marker="s", ls="", color=OUTC, label="Output: forget accuracy (unlearned and retrained)"),
                   Line2D([], [], marker="o", ls="", color=UNL, label="Linear probe, unlearned (SalUn)"),
                   Line2D([], [], marker="o", ls="", color=REF, label="Linear probe, retrained reference")],
          loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=1, frameon=False, fontsize=6.2, handletextpad=0.3)
ax.text(-0.13, 1.2, "a", transform=ax.transAxes, fontsize=10, fontweight="bold")

bx = fig.add_axes([0.58, 0.17, 0.40, 0.56])
bx.axvline(25, color="#9AA3AF", lw=0.8, ls=(0, (3, 2)))
bx.text(25.6, 61.6, "chance\n(25%)", fontsize=5.8, color="#6B7280", va="bottom")
for lab, sub, f0, f1, m0, m1, c in B:
    mk = "o" if sub == "Cyber" else "s"
    bx.annotate("", xy=(f1, m1), xytext=(f0, m0), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.2, shrinkA=3, shrinkB=3))
    bx.plot(f0, m0, mk, mfc="white", mec=c, ms=5.5, mew=1.1)
    bx.plot(f1, m1, mk, color=c, ms=5.5, mec="white", mew=0.5)
    off = {"GA + SEUF": (1.2, 0.0), "GA + EXACT": (0.9, -0.75), "CRISP": (0.9, 0.6), "RMU": (0.9, -1.2)}[lab]
    bx.text(f1 + off[0], m1 + off[1], f"{lab} ({sub})", fontsize=6.2, color=c, fontweight="bold", va="center",
            ha="left" if off[0] > 0 else "right", bbox=dict(fc="white", ec="none", pad=0.4), zorder=5)
bx.set_xlim(18, 72); bx.set_ylim(48.5, 62.5)
bx.set_xlabel("WMDP forget accuracy (%)"); bx.set_ylabel("MMLU accuracy (%)")
bx.tick_params(length=2)
bx.legend(handles=[Line2D([], [], marker="o", ls="", mfc="white", mec="#4A5568", label="before unlearning"),
                   Line2D([], [], marker="o", ls="", color="#4A5568", label="after unlearning")],
          loc="lower right", frameon=False, fontsize=6.2, handletextpad=0.2)
bx.text(-0.16, 1.50, "b", transform=bx.transAxes, fontsize=10, fontweight="bold")

# c: recovery strip for RMU on WMDP-Bio
cx = fig.add_axes([0.58, 0.84, 0.40, 0.07], sharex=bx)
cx.axis("off"); cx.set_ylim(-1, 1)
cx.hlines(0, 18, 72, color="#E5E7EB", lw=4)
for x, lab, c in [(64.4, "before", "#9AA3AF"), (29.9, "after RMU", "#2F6DB5"), (62.4, "after relearning\non 5 samples", "#C0392B")]:
    cx.plot(x, 0, "o", color=c, ms=6, mec="white", mew=0.6, zorder=3)
    cx.text(x, 0.75 if lab != "before" else -0.85, f"{lab}: {x:g}%", ha="center", va="bottom" if lab != "before" else "top",
            fontsize=5.8, color=c)
cx.annotate("", xy=(61.6, 0), xytext=(30.7, 0), arrowprops=dict(arrowstyle="-|>", color="#C0392B", lw=1, ls="--"))
cx.text(18, 0, "RMU\nrecovery", fontsize=6, color="#4A5568", ha="right", va="center", fontweight="bold")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_tradeoff.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_tradeoff.png", dpi=300, bbox_inches="tight")
