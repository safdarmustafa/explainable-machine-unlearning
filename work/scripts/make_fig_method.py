"""Flow of literature collection and selection. Every number is stated in Supplementary Note 1
(overleaf_outline_dev/supplementary.tex) or in work/data/fig_rolemap_numbers.json; the script checks them.
Output: overleaf_outline_dev/figures/fig_method.pdf (+ .png)"""
import json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
note = re.sub(r"\s+", " ", open(f"{P}/overleaf_outline_dev/supplementary.tex").read())
for s in ["30 Boolean queries", "26 queries", "87 foundational papers", "34 papers from arXiv", "1,859 records",
          "598 records", "208 records were selected", "207 studies", "116 core studies (113", "34 studies on unlearning methods",
          "21 on models and application settings", "14 benchmark studies", "12 on privacy, security and governance",
          "10 previous surveys", "1,502 records"]:
    assert s in note, s
rm = json.load(open(f"{P}/work/data/fig_rolemap_numbers.json"))
rt = dict(zip(rm["rows"], rm["row_totals"]))
stage = {"Before": rt["Localize"],
         "During": sum(rt[k] for k in ["Guide: attribution and saliency", "Guide: influence and data attribution", "Guide: SAEs and concepts", "Monitor"]),
         "After": sum(rt[k] for k in ["Diagnose representations", "Verify and audit", "Stress-test residual knowledge"]),
         "Across": sum(rt[k] for k in ["Mechanistic analysis", "Unlearning used for explanation"])}
assert sum(stage.values()) == 116

INK, GREY = "#2D3748", "#6B7280"
BLUE, ORANGE, PURPLE, GREEN, TEAL = "#2F6DB5", "#E07B39", "#7B5EA7", "#3C8D3C", "#1F8A8A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
fig = plt.figure(figsize=(7.2, 3.9))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 14.4); ax.set_ylim(0, 7.8); ax.axis("off")

def rbox(x, y, w, h, fc, ec, lw=1.0, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14", fc=fc, ec=ec, lw=lw, zorder=z))

def numbox(x, y, w, h, fc, ec, num, cap):
    rbox(x, y, w, h, fc, ec)
    ax.text(x + w / 2, y + h - 0.33, num, ha="center", va="center", fontsize=11, fontweight="bold", color=ec, zorder=3)
    ax.text(x + w / 2, y + (h - 0.62) / 2 + 0.04, cap, ha="center", va="center", fontsize=5.9, color=INK, zorder=3, linespacing=1.12)

def arrow(x0, y0, x1, y1, c=GREY):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.1, shrinkA=0, shrinkB=0), zorder=1)

for yc, h, lab in [(6.55, 1.5, "Identification"), (3.85, 3.0, "Screening"), (1.0, 1.4, "Inclusion")]:
    ax.add_patch(FancyBboxPatch((0.12, yc - h / 2), 0.42, h, boxstyle="round,pad=0,rounding_size=0.1", fc="#EDF1F6", ec="none"))
    ax.text(0.33, yc, lab, rotation=90, ha="center", va="center", fontsize=6.6, fontweight="bold", color=INK)

# identification
for x, name, txt in [(0.8, "OpenAlex", "30 Boolean queries on\ntitles and abstracts\n+ 87 foundational papers\nby exact-title search"),
                     (4.1, "arXiv API", "26 queries on abstracts\n+ 34 papers by\nexact-title search")]:
    rbox(x, 5.8, 3.0, 1.5, "white", BLUE)
    ax.add_patch(FancyBboxPatch((x, 7.0), 3.0, 0.3, boxstyle="round,pad=0,rounding_size=0.14", fc=BLUE, ec="none", zorder=2.5))
    ax.text(x + 1.5, 7.15, name, ha="center", va="center", color="white", fontweight="bold", fontsize=6.8, zorder=3)
    ax.text(x + 1.5, 6.4, txt, ha="center", va="center", fontsize=5.9, color=INK, zorder=3, linespacing=1.12)
ax.text(3.95, 7.5, "searched on 13 October 2026", ha="center", fontsize=6.0, color=GREY, style="italic")
MX, MW = 2.2, 3.6; MC = MX + MW / 2
arrow(2.3, 5.8, MC - 0.5, 5.25); arrow(5.6, 5.8, MC + 0.5, 5.25)
numbox(MX, 4.25, MW, 1.0, "#EAF1FA", BLUE, "1,859", "records after merging identical titles")
arrow(MX + MW, 4.75, 7.6, 4.75)
numbox(7.6, 4.25, 3.75, 1.0, "#F2F4F7", "#4A5568", "1,502", "with an unlearning and a machine-learning\nterm: used for the yearly counts")
# screening
arrow(MC, 4.25, MC, 3.75)
numbox(MX, 2.45, MW, 1.3, "#F3EEF9", PURPLE, "598", "with an unlearning and an explainability\nterm; screened by title and abstract\nfor candidate core studies")
# inclusion
arrow(MC, 2.45, MC, 1.75)
ax.text(MC - 0.15, 2.1, "+ background, benchmark,\nmodel and governance studies\nfrom the full collection", fontsize=5.5, color=GREY, va="center", ha="right", style="italic")
numbox(MX, 0.35, MW, 1.4, "#EAF5EA", GREEN, "207", "studies selected (208 records; a\npreprint and its published version\ncounted once)")

# composition of the 207 studies
comp = [("Core studies", 116, ORANGE), ("Unlearning methods", 34, BLUE), ("Models and settings", 21, PURPLE),
        ("Benchmarks", 14, TEAL), ("Privacy, security, governance", 12, "#8E1B1B"), ("Previous surveys", 10, "#9AA3AF")]
x0, y0, W, H = 6.25, 1.05, 7.95, 0.5
arrow(MX + MW, 1.3, x0 - 0.05, 1.3)
cur = x0
for name, n, c in comp:
    w = W * n / 207
    ax.add_patch(FancyBboxPatch((cur + 0.02, y0), w - 0.04, H, boxstyle="round,pad=0,rounding_size=0.06", fc=c, ec="none"))
    ax.text(cur + w / 2, y0 + H / 2, str(n), ha="center", va="center", color="white", fontsize=6.6, fontweight="bold")
    cur += w
for k, (name, n, c) in enumerate(comp):
    lx = x0 + (k % 3) * 2.75; ly = 0.65 - (k // 3) * 0.3
    ax.add_patch(FancyBboxPatch((lx, ly - 0.08), 0.16, 0.16, boxstyle="round,pad=0,rounding_size=0.03", fc=c, ec="none"))
    ax.text(lx + 0.24, ly, name, va="center", fontsize=5.8, color=INK)
# core studies by lifecycle stage
cw = W * 116 / 207
for xx in (x0 + 0.02, x0 + cw - 0.02):
    ax.plot([xx, xx], [y0 + H + 0.04, 2.55], color=ORANGE, lw=0.7, ls=(0, (2, 1.5)))
sx = x0; stc = {"Before": ORANGE, "During": PURPLE, "After": BLUE, "Across": GREEN}
for k, v in stage.items():
    w = cw * v / 116
    ax.add_patch(FancyBboxPatch((sx + 0.02, 2.55), w - 0.04, 0.5, boxstyle="round,pad=0,rounding_size=0.06", fc=stc[k], ec="none"))
    ax.text(sx + w / 2, 2.8, f"{v}", ha="center", va="center", color="white", fontsize=6.6, fontweight="bold")
    ax.text(sx + w / 2, 3.22, k.lower(), ha="center", va="center", fontsize=5.9, color=stc[k], fontweight="bold")
    sx += w
ax.text(x0, 3.62, "Core studies by stage at which explanations are used", fontsize=6.4, color=INK, fontweight="bold")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_method.pdf", bbox_inches="tight")
fig.savefig(f"{P}/overleaf_outline_dev/figures/fig_method.png", dpi=300, bbox_inches="tight")
print(stage)
