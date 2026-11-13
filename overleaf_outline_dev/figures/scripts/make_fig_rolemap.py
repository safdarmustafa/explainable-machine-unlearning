"""Role x model-family map of the 116 core studies.
Rows: lifecycle role assigned during selection (XAI_MU_literature.xlsx, 'Role / sub-topic').
Columns: model family read from each abstract (work/data/core_model_labels.csv; a study may count in two families).
Output: overleaf_outline_dev/figures/fig_rolemap.pdf (+ .png), work/data/fig_rolemap_numbers.json"""
import collections, csv, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Rectangle, FancyBboxPatch
from openpyxl import load_workbook

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
OUT = f"{P}/overleaf_outline_dev/figures"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.linewidth": 0.6})

ws = load_workbook(f"{P}/XAI_MU_literature.xlsx", read_only=True)["Selected papers"]
rows = list(ws.iter_rows(values_only=True)); H = rows[0]
core = [dict(zip(H, r)) for r in rows[1:] if str(r[1]).startswith("4.")]
lab = {int(r["id"]): r["model_family"].split(";") for r in csv.DictReader(open(f"{P}/work/data/core_model_labels.csv"))}
assert len(core) == 116 and all(int(r["#"]) in lab for r in core)

ROWS = [("Localize", "Localize", "Before"),
        ("Guide: attribution/saliency", "Guide: attribution and saliency", "During"),
        ("Guide: influence/data attribution", "Guide: influence and data attribution", "During"),
        ("Guide: SAE/concept", "Guide: SAEs and concepts", "During"),
        ("Monitor", "Monitor", "During"),
        ("Diagnose: representation", "Diagnose representations", "After"),
        ("Verify / audit", "Verify and audit", "After"),
        ("Stress-test: residual/recovery", "Stress-test residual knowledge", "After"),
        ("Mechanistic / integrated", "Mechanistic analysis", "Across"),
        ("MU -> XAI (unlearning as explanation)", "Unlearning used for explanation", "Across")]
COLS = [("LLM", "Language\nmodels"), ("MLLM/VLM", "Multimodal\nmodels"), ("Diffusion", "Diffusion,\ngenerative"),
        ("Vision", "Vision\nclassifiers"), ("Graph", "Graph\nnetworks"), ("Other", "Other or\nnot stated")]
PHASE = {"Before": ("#E07B39", "Before\nunlearning"), "During": ("#7B5EA7", "During\nunlearning"),
         "After": ("#2F6DB5", "After\nunlearning"), "Across": ("#3C8D3C", "Across the\nlifecycle")}

M = np.zeros((len(ROWS), len(COLS)), int)
rowtot = collections.Counter()
for r in core:
    i = [k for k, _, _ in ROWS].index(r["Role / sub-topic"])
    rowtot[i] += 1
    for fam in lab[int(r["#"])]:
        M[i, [k for k, _ in COLS].index(fam)] += 1
coltot = M.sum(0)
json.dump({"matrix": M.tolist(), "rows": [n for _, n, _ in ROWS], "cols": [k for k, _ in COLS],
           "row_totals": [rowtot[i] for i in range(len(ROWS))], "col_totals": coltot.tolist(), "n_studies": len(core)},
          open(f"{P}/work/data/fig_rolemap_numbers.json", "w"), indent=1)

fig = plt.figure(figsize=(7.2, 4.6))
ax = fig.add_axes([0.36, 0.08, 0.46, 0.70])
axt = fig.add_axes([0.36, 0.80, 0.46, 0.12], sharex=ax)
axr = fig.add_axes([0.835, 0.08, 0.13, 0.70], sharey=ax)
vmax = M.max()
for i, (_, name, ph) in enumerate(ROWS):
    base = np.array(to_rgb(PHASE[ph][0]))
    for j in range(len(COLS)):
        v = M[i, j]
        if v == 0:
            ax.add_patch(Rectangle((j - 0.47, i - 0.45), 0.94, 0.9, facecolor="#F4F4F4", edgecolor="#C9C9C9",
                                   lw=0.5, hatch="////", zorder=1))
            ax.text(j, i, "0", ha="center", va="center", color="#9A9A9A", fontsize=6.5, zorder=2)
            continue
        a = 0.18 + 0.82 * (v / vmax) ** 0.6
        col = 1 - a * (1 - base)
        ax.add_patch(FancyBboxPatch((j - 0.44, i - 0.42), 0.88, 0.84, boxstyle="round,pad=0,rounding_size=0.12",
                                    facecolor=col, edgecolor="white", lw=0.8, zorder=1))
        ax.text(j, i, str(v), ha="center", va="center", fontsize=7.5, fontweight="bold",
                color="white" if a > 0.55 else "#1E1E1E", zorder=2)
ax.set_xlim(-0.5, len(COLS) - 0.5); ax.set_ylim(len(ROWS) - 0.5, -0.5)
ax.set_xticks(range(len(COLS))); ax.set_xticklabels([n for _, n in COLS], fontsize=6.5)
ax.set_yticks(range(len(ROWS))); ax.set_yticklabels([n for _, n, _ in ROWS], fontsize=7)
ax.tick_params(length=0, pad=3)
for s in ax.spines.values(): s.set_visible(False)

# phase strip at the far left, in axes-fraction x so it clears the row labels
for ph, idx in collections.OrderedDict((ph, [i for i, r in enumerate(ROWS) if r[2] == ph]) for _, _, ph in ROWS).items():
    c, txt = PHASE[ph]
    y0, y1 = idx[0] - 0.44, idx[-1] + 0.44
    ax.add_patch(Rectangle((-0.64, y0), 0.014, y1 - y0, facecolor=c, edgecolor="none", clip_on=False,
                           transform=ax.get_yaxis_transform()))


# column totals (top) and row totals (right)
axt.bar(range(len(COLS)), coltot, color="#4A5568", width=0.62)
for j, v in enumerate(coltot): axt.text(j, v + 1, str(v), ha="center", va="bottom", fontsize=6.5)
axt.set_ylim(0, coltot.max() * 1.3); axt.axis("off")
axt.text(-0.62, coltot.max() * 0.45, "Studies per\nmodel family", fontsize=6.5, color="#4A5568", va="center", ha="right")
rt = [rowtot[i] for i in range(len(ROWS))]
axr.barh(range(len(ROWS)), rt, color=[PHASE[ph][0] for _, _, ph in ROWS], height=0.62)
for i, v in enumerate(rt): axr.text(v + 0.6, i, str(v), va="center", fontsize=6.5)
axr.set_xlim(0, max(rt) * 1.35); axr.axis("off")
axr.text(0, -0.75, "Studies per role", fontsize=6.5, color="#4A5568", va="bottom")
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=PHASE[k][0], label=PHASE[k][1].replace("\n", " ")) for k in PHASE],
           loc="lower center", bbox_to_anchor=(0.55, -0.075), ncol=4, frameon=False, fontsize=6.8,
           handlelength=1.2, columnspacing=1.6)
fig.savefig(f"{OUT}/fig_rolemap.pdf", bbox_inches="tight")
fig.savefig(f"{OUT}/fig_rolemap.png", dpi=300, bbox_inches="tight")
print(M, coltot, rt, sum(rt))
