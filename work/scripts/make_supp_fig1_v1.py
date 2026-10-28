"""Supplementary Fig. 1: the 117 core XAI-for-MU studies by (a) role in the unlearning
lifecycle (sub-topic assigned during selection, XAI_MU_literature.xlsx) and (b) model type,
assigned by keyword rules on title + abstract (first matching rule wins).
Output: overleaf_outline/figures/supp_fig1.pdf (+ .png), work/data/supp_fig1_numbers.json
"""
import collections, json, re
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
roles = collections.Counter(r["Role / sub-topic"].replace("->", "→") for r in core)

RULES = [("Multimodal LLM / VLM", r"multimodal|vision[- ]language|\bmllm|\bvlm|\bclip\b"),
         ("Diffusion / text-to-image", r"diffusion|text-to-image|image generation|generative model"),
         ("Large language model", r"language model|\bllm|\bgpt|llama|transformer-based language"),
         ("Graph neural network", r"graph neural|\bgnn"),
         ("Vision classifier", r"image classif|\bcnn|resnet|\bvit\b|vision transformer|cifar|imagenet|convolutional"),
         ("Other or unspecified", r".")]
def mtype(r):
    t = ((r["Title"] or "") + " " + (r["Abstract"] or "")).lower()
    return next(name for name, pat in RULES if re.search(pat, t))
models = collections.Counter(mtype(r) for r in core)

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.6), gridspec_kw={"wspace": 0.9})
for ax, cnt, col, lab, order in [(a, roles, "#4C78A8", "a", None), (b, models, "#E07B39", "b", [n for n, _ in RULES])]:
    items = sorted(cnt.items(), key=lambda kv: kv[1]) if order is None else [(n, cnt[n]) for n in order][::-1]
    ax.barh(range(len(items)), [v for _, v in items], color=col, height=0.7)
    ax.set_yticks(range(len(items))); ax.set_yticklabels([n for n, _ in items])
    for i, (_, v) in enumerate(items): ax.text(v + 0.3, i, str(v), va="center", fontsize=6)
    ax.set_xlabel("Number of core studies"); ax.set_title(lab, loc="left", fontweight="bold", fontsize=9)
fig.savefig(f"{P}/overleaf_outline/figures/supp_fig1.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline/figures/supp_fig1.png", dpi=220, bbox_inches="tight")
json.dump({"roles": roles, "models": models, "n": len(core), "rules": RULES}, open(f"{P}/work/data/supp_fig1_numbers.json", "w"), indent=1)
print(len(core), dict(roles), dict(models))
