"""LDA stability check for Fig. 2b (session 6). Same corpus, preprocessing and settings as make_fig2.py;
only random_state varies (0-19). For each seed-1 topic, records in how many seeds a topic with Jaccard >= 0.5 over the
top-10 words reappears. Output: work/data/lda_stability.json"""
import re, json, numpy as np
from openpyxl import load_workbook
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import LatentDirichletAllocation
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
src = open(f"{P}/work/scripts/make_fig2.py").read()
EXTRA = set(re.search(r'EXTRA = set\("""(.*?)""".split\(\)\)', src, re.S).group(1).split())
STOP = list(ENGLISH_STOP_WORDS | EXTRA)
ws = load_workbook(f"{P}/XAI_MU_literature.xlsx", read_only=True)["Selected papers"]
rows = list(ws.iter_rows(values_only=True)); H = rows[0]
sel = [dict(zip(H, r)) for r in rows[1:]]
docs = [re.sub(r"\s+", " ", (r["Title"] or "") + ". " + (r["Abstract"] or "")) for r in sel]
docs = [re.sub(r"\(\s*[A-Za-z\-]+\s*\)", " ", d) for d in docs]
docs = [re.sub(r"[^A-Za-z\- ]", " ", d).lower() for d in docs]
docs = [d.replace("right to be forgotten", "right-to-be-forgotten") for d in docs]
PLURAL = {"models": "model", "concepts": "concept", "llms": "llm", "attacks": "attack", "networks": "network",
          "features": "feature", "explanations": "explanation", "methods": "method", "samples": "sample"}
docs = [" ".join(PLURAL.get(w, w) for w in d.split()) for d in docs]
GENERIC = list(set(STOP) | {"model", "data", "learning", "machine", "unlearning", "llm", "training", "information"})
v = CountVectorizer(stop_words=GENERIC, token_pattern=r"(?u)\b[a-z][a-z\-]{2,}\b", min_df=4, max_df=0.35)
X = v.fit_transform(docs); voc = np.array(v.get_feature_names_out())
def topics(seed, n=10):
    lda = LatentDirichletAllocation(n_components=6, random_state=seed, learning_method="batch", max_iter=150).fit(X)
    return [set(voc[c.argsort()[::-1][:n]]) for c in lda.components_]
ref = topics(1); ref4 = [list(voc[c.argsort()[::-1][:4]]) for c in LatentDirichletAllocation(n_components=6, random_state=1, learning_method="batch", max_iter=150).fit(X).components_]
seeds = [s for s in range(20) if s != 1]
rec = []
for i, t in enumerate(ref):
    hits = sum(1 for s in seeds if max(len(t & u) / len(t | u) for u in topics(s)) >= 0.5)
    rec.append({"topic": f"T{i+1}", "top4": ref4[i], "top10": sorted(t), "recurs_in": hits, "of": len(seeds)})
json.dump({"n_docs": len(docs), "vocab": len(voc), "settings": {"K": 6, "min_df": 4, "max_df": 0.35, "max_iter": 150, "learning_method": "batch", "seed_shown": 1},
           "topics": rec}, open(f"{P}/work/data/lda_stability.json", "w"), indent=1)
for r in rec: print(r["topic"], r["top4"], f'{r["recurs_in"]}/{r["of"]}')
print("docs", len(docs), "vocab", len(voc))
