"""Fig. 2: overview of XAI x MU research, generated from the literature collection.

a  articles per year: all machine-unlearning (MU) papers in the collection, and the
   117 core XAI-for-MU studies selected for this Review
b  chord diagram linking LDA topics to their top words (abstracts of MU + XAI papers)
c  word cloud (same corpus)
d  most frequent terms, e  most frequent 2-3-word phrases (same corpus)

Inputs: work/data/candidates.json (1,859 candidates, OpenAlex + arXiv, 13 Oct 2026)
        XAI_MU_literature.xlsx (sheet 'Selected papers')
Output: overleaf_outline/figures/fig2_landscape.pdf (+ .png) and work/data/fig2_numbers.json
"""
import collections, json, math, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Wedge
from openpyxl import load_workbook
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import LatentDirichletAllocation
from wordcloud import WordCloud

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
OUT = f"{P}/overleaf_outline/figures"
import os; os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6})
NAVY, BLUE, ORANGE, GREY = "#23395B", "#4C78A8", "#E07B39", "#9AA5B1"
PALETTE = ["#23395B", "#4C78A8", "#72B7B2", "#E07B39", "#B279A2", "#54A24B"]

cand = json.load(open(f"{P}/work/data/candidates.json"))
is_true = lambda v: v is True or v == "True"
# keep machine-learning papers only: the keyword "unlearning" also matches education,
# psychology and organisation studies ("unlearning cynicism", "organizational routines")
ML = re.compile(r"neural|deep|llm|language model|diffusion|classif|training|machine learning|transformer|gradient|"
                r"machine unlearning|federated|parameter|network|saliency|dataset|model weights", re.I)
ml_text = lambda x: ML.search((x.get("title") or "") + " " + (x.get("abstract") or ""))
mu = [x for x in cand if is_true(x["mu"]) and ml_text(x)]
mu_xai = [x for x in mu if is_true(x["xai"])]

ws = load_workbook(f"{P}/XAI_MU_literature.xlsx", read_only=True)["Selected papers"]
rows = list(ws.iter_rows(values_only=True)); H = rows[0]
core = [dict(zip(H, r)) for r in rows[1:] if str(r[1]).startswith("4.")]

YEARS = list(range(2016, 2027))
mu_y = collections.Counter(int(x["year"]) for x in mu)
core_y = collections.Counter(int(r["Year"]) for r in core)

# ---------- text corpus ----------
EXTRA = set("""paper propose proposed proposes method methods approach approaches results result show shows shown
work works existing based using use used new novel also however furthermore moreover address addresses addressing
achieve achieves achieved demonstrate demonstrates demonstrated study studies present presents introduce introduces
provide provides different various specific significant significantly effective effectively extensive experiments
experimental framework frameworks performance high low large can may well while thus via within without across
including first two three one key recent recently remain remains often widely even still ability able problem
problems challenge challenges paradigm known make makes making leads lead help helps allow allows enable enables
need needs non pre code available github com https http www et al""".split())
STOP = list(ENGLISH_STOP_WORDS | EXTRA)
# b-e use the 208 papers selected for this Review (curated, all on topic)
sel = [dict(zip(H, r)) for r in rows[1:]]   # text corpus = all 208 selected records (incl. one preprint/journal pair)
docs = [re.sub(r"\s+", " ", (r["Title"] or "") + ". " + (r["Abstract"] or "")) for r in sel]
docs = [re.sub(r"\(\s*[A-Za-z\-]+\s*\)", " ", d) for d in docs]   # drop "(LLMs)"-style acronyms
docs = [re.sub(r"[^A-Za-z\- ]", " ", d).lower() for d in docs]
docs = [d.replace("right to be forgotten", "right-to-be-forgotten") for d in docs]
PLURAL = {"models": "model", "concepts": "concept", "llms": "llm", "attacks": "attack", "networks": "network",
          "features": "feature", "explanations": "explanation", "methods": "method", "samples": "sample"}
docs = [" ".join(PLURAL.get(w, w) for w in d.split()) for d in docs]

uni = CountVectorizer(stop_words=STOP, token_pattern=r"(?u)\b[a-z][a-z\-]{2,}\b", min_df=2)
Xu = uni.fit_transform(docs); vocab = np.array(uni.get_feature_names_out())
freq = np.asarray(Xu.sum(0)).ravel()
top_terms = [(vocab[i], int(freq[i])) for i in freq.argsort()[::-1][:15]]

ngr = CountVectorizer(stop_words=STOP, ngram_range=(2, 3), token_pattern=r"(?u)\b[a-z][a-z\-]{2,}\b", min_df=2)
Xn = ngr.fit_transform(docs); nv = np.array(ngr.get_feature_names_out()); nf = np.asarray(Xn.sum(0)).ravel()
ranked = [(nv[i], int(nf[i])) for i in nf.argsort()[::-1][:60]]
tri = [(p_, c_) for p_, c_ in ranked if p_.count(" ") == 2]
# drop a 2-word phrase when a 3-word phrase containing it accounts for most of its uses
top_phr = [(p_, c_) for p_, c_ in ranked
           if not (p_.count(" ") == 1 and any(p_ in t_ and tc >= 0.75 * c_ for t_, tc in tri))][:15]

# ---------- LDA ----------
K, NW = 6, 4
GENERIC = list(set(STOP) | {"model", "data", "learning", "machine", "unlearning", "llm", "training", "information"})
ldav = CountVectorizer(stop_words=GENERIC, token_pattern=r"(?u)\b[a-z][a-z\-]{2,}\b", min_df=4, max_df=0.35)
Xl = ldav.fit_transform(docs); lvocab = np.array(ldav.get_feature_names_out())
lda = LatentDirichletAllocation(n_components=K, random_state=1, learning_method="batch", max_iter=150)
lda.fit(Xl)
topics = []
for k in range(K):
    idx = lda.components_[k].argsort()[::-1][:NW]
    topics.append([(lvocab[i], float(lda.components_[k][i])) for i in idx])

# ---------- figure ----------
fig = plt.figure(figsize=(7.2, 6.3))
gs0 = fig.add_gridspec(2, 1, height_ratios=[1, 1.45], hspace=0.3)
top = gs0[0].subgridspec(1, 2, width_ratios=[2.1, 1], wspace=0.12)
bot = gs0[1].subgridspec(1, 3, width_ratios=[1.35, 1, 1.15], wspace=0.95)

# a
ax = fig.add_subplot(top[0, 0])
x = np.arange(len(YEARS)); w = 0.4
ax.bar(x - w / 2, [mu_y[y] for y in YEARS], w, color=BLUE, label="Machine unlearning (collection)")
ax.bar(x + w / 2, [core_y[y] for y in YEARS], w, color=ORANGE, label="XAI for MU (core studies)")
for i, y in enumerate(YEARS):
    ax.text(i - w / 2, mu_y[y] + 8, str(mu_y[y]), ha="center", fontsize=5.5, color=NAVY)
    if core_y[y]: ax.text(i + w / 2, core_y[y] + 8, str(core_y[y]), ha="center", fontsize=5.5, color=ORANGE)
ax.set_xticks(x); ax.set_xticklabels([str(y) if y < 2026 else "2026*" for y in YEARS])
ax.set_ylabel("Number of articles"); ax.legend(frameon=False, loc="upper left")
ax.set_title("a", loc="left", fontweight="bold", fontsize=9)

# c word cloud
axc = fig.add_subplot(top[0, 1])
wfreq = {vocab[i]: int(freq[i]) for i in freq.argsort()[::-1][:120]}
cmap = matplotlib.colors.LinearSegmentedColormap.from_list("n", [NAVY, BLUE, "#72B7B2", ORANGE])
wc = WordCloud(width=900, height=820, margin=4, max_font_size=150, min_font_size=9, background_color="white", colormap=cmap, random_state=1,
               prefer_horizontal=0.9).generate_from_frequencies(wfreq)
axc.imshow(wc, interpolation="bilinear"); axc.axis("off")
axc.set_title("c", loc="left", fontweight="bold", fontsize=9)

# b chord diagram (topics on the left arc, words on the right arc)
axb = fig.add_subplot(bot[0, 0]); axb.set_aspect("equal"); axb.axis("off")
axb.set_xlim(-1.25, 1.62); axb.set_ylim(-1.62, 1.62)
words = []
for k, t in enumerate(topics):
    for wd, v in t:
        if wd not in [w_ for w_, _ in words]: words.append((wd, k))
def arc_positions(n, a0, a1):
    return [math.radians(a0 + (a1 - a0) * (i + 0.5) / n) for i in range(n)]
tang = arc_positions(K, 110, 250); wang = arc_positions(len(words), 84, -84)
R = 1.0
tpos = {k: (R * math.cos(a), R * math.sin(a), a) for k, a in enumerate(tang)}
wpos = {wd: (R * math.cos(a), R * math.sin(a), a) for (wd, _), a in zip(words, wang)}
for k, (xk, yk, a) in tpos.items():
    axb.add_patch(Wedge((0, 0), R + 0.06, math.degrees(a) - 9, math.degrees(a) + 9, width=0.06, color=PALETTE[k]))
    axb.text((R + 0.12) * math.cos(a), (R + 0.12) * math.sin(a), f"T{k + 1}", ha="right", va="center",
             fontsize=7, color=PALETTE[k], fontweight="bold")
mx = max(v for t in topics for _, v in t)
for k, t in enumerate(topics):
    for wd, v in t:
        x0, y0, _ = tpos[k]; x1, y1, _ = wpos[wd]
        path = Path([(x0, y0), (0, 0), (x1, y1)], [Path.MOVETO, Path.CURVE3, Path.CURVE3])
        axb.add_patch(PathPatch(path, fc="none", ec=PALETTE[k], lw=0.6 + 3.0 * v / mx, alpha=0.55))
for wd, (xw, yw, a) in wpos.items():
    axb.plot([xw], [yw], "o", ms=2.5, color=GREY)
    axb.text((R + 0.06) * math.cos(a), (R + 0.06) * math.sin(a), wd, ha="left", va="center", fontsize=5.3,
             rotation=math.degrees(a), rotation_mode="anchor", color="#333333")
axb.set_title("b", loc="left", fontweight="bold", fontsize=9)

# d, e
for j, (data, lab, col) in enumerate([(top_terms, "d", BLUE), (top_phr, "e", ORANGE)]):
    axx = fig.add_subplot(bot[0, 1 + j])
    names = [n for n, _ in data][::-1]; vals = [v for _, v in data][::-1]
    axx.barh(range(len(names)), vals, color=col, height=0.7)
    axx.set_yticks(range(len(names))); axx.set_yticklabels(names, fontsize=5.8)
    axx.set_xlabel("Frequency"); axx.set_title(lab, loc="left", fontweight="bold", fontsize=9)

fig.savefig(f"{OUT}/fig2_landscape.pdf", bbox_inches="tight")
fig.savefig(f"{OUT}/fig2_landscape.png", dpi=220, bbox_inches="tight")
json.dump({"mu_per_year": {y: mu_y[y] for y in YEARS}, "core_per_year": {y: core_y[y] for y in YEARS},
           "n_mu": len(mu), "n_mu_xai": len(mu_xai), "n_core": len(core), "n_text_corpus": len(sel),
           "top_terms": top_terms, "top_phrases": top_phr,
           "lda_topics": [[w_ for w_, _ in t] for t in topics]},
          open(f"{P}/work/data/fig2_numbers.json", "w"), indent=1)
print(json.dumps({"n_mu": len(mu), "n_mu_xai": len(mu_xai), "n_core": len(core),
                  "mu": [mu_y[y] for y in YEARS], "core": [core_y[y] for y in YEARS]}))
print("terms", top_terms); print("phrases", top_phr)
for k, t in enumerate(topics): print("topic", k + 1, [w_ for w_, _ in t])
