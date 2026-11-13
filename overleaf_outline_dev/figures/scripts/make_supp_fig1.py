"""Supplementary Fig. 1 (v2, session 6): the 116 core studies by (a) role of explainability in the unlearning lifecycle
and (b) explanation family among the studies that use explanations to guide unlearning. Both labels were assigned during
literature selection (XAI_MU_literature.xlsx). The keyword-based model-type panel of v1 was removed (unreliable labels).
Output: overleaf_outline/figures/supp_fig1.pdf (+ .png), work/data/supp_fig1_numbers.json"""
import collections, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import load_workbook
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.linewidth": 0.6})
ws = load_workbook(f"{P}/XAI_MU_literature.xlsx", read_only=True)["Selected papers"]
rows = list(ws.iter_rows(values_only=True)); H = rows[0]
core = [dict(zip(H, r)) for r in rows[1:] if str(r[1]).startswith("4.")]
ROLE = {"Localize": "Localize", "Guide: attribution/saliency": "Guide", "Guide: SAE/concept": "Guide",
        "Guide: influence/data attribution": "Guide", "Monitor": "Monitor", "Diagnose: representation": "Diagnose",
        "Verify / audit": "Verify and audit", "Stress-test: residual/recovery": "Stress-test",
        "Mechanistic / integrated": "Mechanistic analysis", "MU -> XAI (unlearning as explanation)": "Unlearning used\nfor explanation"}
FAM = {"Guide: attribution/saliency": "Attribution and saliency", "Guide: SAE/concept": "Sparse autoencoders\nand concepts",
       "Guide: influence/data attribution": "Influence and\ndata attribution"}
roles = collections.Counter(ROLE[r["Role / sub-topic"]] for r in core)
fams = collections.Counter(FAM[r["Role / sub-topic"]] for r in core if r["Role / sub-topic"] in FAM)
order_a = ["Localize", "Guide", "Monitor", "Diagnose", "Verify and audit", "Stress-test", "Mechanistic analysis", "Unlearning used\nfor explanation"]
order_b = ["Attribution and saliency", "Sparse autoencoders\nand concepts", "Influence and\ndata attribution"]
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": 0.75, "width_ratios": [1.25, 1]})
for ax, cnt, order, col, lab, xl in [(a, roles, order_a, "#4C78A8", "a", "Number of core studies"),
                                    (b, fams, order_b, "#E07B39", "b", "Number of guidance studies")]:
    items = [(n, cnt[n]) for n in order][::-1]
    ax.barh(range(len(items)), [v for _, v in items], color=col, height=0.68)
    ax.set_yticks(range(len(items))); ax.set_yticklabels([n for n, _ in items])
    for i, (_, v) in enumerate(items): ax.text(v + 0.4, i, str(v), va="center", fontsize=6.5)
    ax.set_xlabel(xl); ax.set_title(lab, loc="left", fontweight="bold", fontsize=9)
    ax.set_xlim(0, max(cnt.values()) * 1.15)
fig.savefig(f"{P}/overleaf_outline/figures/supp_fig1.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline/figures/supp_fig1.png", dpi=220, bbox_inches="tight")
json.dump({"roles": roles, "guide_families": fams, "n": len(core)}, open(f"{P}/work/data/supp_fig1_numbers.json", "w"), indent=1)
print(len(core), dict(roles), dict(fams))
