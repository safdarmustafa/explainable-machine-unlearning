"""Lifecycle sunburst of the 116 core studies: inner ring = phase, outer ring = role.
Counts come from work/data/fig_rolemap_numbers.json (row_totals), built by make_fig_rolemap.py.
Output: overleaf_outline_dev/figures/fig_lifecycle.pdf (+ .png)"""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
d = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(d["rows"], d["row_totals"]))
assert sum(rt.values()) == d["n_studies"] == 116
PH = [("Before unlearning", "#E07B39", [("Localize", "Localize")]),
      ("During unlearning", "#7B5EA7", [("Guide: attribution and saliency", "Attribution,\nsaliency"),
                                        ("Guide: influence and data attribution", "Influence"),
                                        ("Guide: SAEs and concepts", "SAEs,\nconcepts"),
                                        ("Monitor", "Monitor")]),
      ("After unlearning", "#2F6DB5", [("Diagnose representations", "Diagnose\nrepresentations"),
                                       ("Verify and audit", "Verify,\naudit"),
                                       ("Stress-test residual knowledge", "Stress-test\nresidual\nknowledge")]),
      ("Across the lifecycle", "#3C8D3C", [("Mechanistic analysis", "Mechanistic\nanalysis"),
                                           ("Unlearning used for explanation", "Unlearning\nas explanation")])]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
fig, ax = plt.subplots(figsize=(5.2, 5.2))
inner_v, inner_c, outer_v, outer_c, outer_l = [], [], [], [], []
for ph, col, roles in PH:
    inner_v.append(sum(rt[r] for r, _ in roles)); inner_c.append(col)
    base = to_rgb(col)
    for k, (r, lab) in enumerate(roles):
        a = 0.95 - 0.5 * k / max(1, len(roles) - 1) if len(roles) > 1 else 0.95
        outer_v.append(rt[r]); outer_c.append(tuple(1 - a * (1 - c) for c in base)); outer_l.append(lab)
kw = dict(startangle=90, counterclock=False, wedgeprops=dict(edgecolor="white", linewidth=1.6))
w1, _ = ax.pie(inner_v, radius=0.62, colors=inner_c, wedgeprops=dict(width=0.30, edgecolor="white", linewidth=1.6),
               startangle=90, counterclock=False)
w2, _ = ax.pie(outer_v, radius=1.0, colors=outer_c, wedgeprops=dict(width=0.36, edgecolor="white", linewidth=1.6),
               startangle=90, counterclock=False)
import numpy as np
for w, (ph, col, roles), v in zip(w1, PH, inner_v):
    th = np.deg2rad((w.theta1 + w.theta2) / 2); r = 0.47
    ax.text(r * np.cos(th), r * np.sin(th), f"{v}", ha="center", va="center", color="white", fontsize=9, fontweight="bold")
for w, lab, v in zip(w2, outer_l, outer_v):
    th = np.deg2rad((w.theta1 + w.theta2) / 2)
    ax.text(0.82 * np.cos(th), 0.82 * np.sin(th), str(v), ha="center", va="center", fontsize=7.5, fontweight="bold",
            color="#1E1E1E")
    x, y = 1.13 * np.cos(th), 1.13 * np.sin(th)
    ax.text(x, y, lab, ha="left" if x > 0 else "right", va="center", fontsize=6.6, linespacing=1.0)
ax.text(0, 0.04, "116", ha="center", va="center", fontsize=13, fontweight="bold", color="#2D3748")
ax.text(0, -0.1, "core studies", ha="center", va="center", fontsize=6.6, color="#4A5568")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c, label=f"{p} ({v})") for (p, c, _), v in zip(PH, inner_v)], loc="lower center",
          bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False, fontsize=6.8, handlelength=1.2)
ax.set(aspect="equal", xlim=(-1.55, 1.55), ylim=(-1.3, 1.3))
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_lifecycle.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_lifecycle.png", dpi=300, bbox_inches="tight")
print(inner_v, outer_v)
