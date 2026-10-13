"""Prepare citation verification.

1. Extract text from every PDF in papers/*/ to work/fulltext/<key>.txt
2. Check that each PDF's first page matches the bibliography title (catches wrong downloads)
3. Split paper.tex into sentences; for every (sentence, cited key) pair, retrieve the
   top passages from that paper's full text by BM25 overlap.
Output: work/verify/title_check.tsv and work/verify/candidates.json
"""
import glob, json, math, os, re, sys
from collections import Counter
from pypdf import PdfReader

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
D = f"{P}/overleaf_outline"
FT = f"{P}/work/fulltext"
V = f"{P}/work/verify"
os.makedirs(FT, exist_ok=True); os.makedirs(V, exist_ok=True)
STOP = set("""a an the of for to in on and or with by from as at is are was were be been this that these those it its
we our their they which who whom than then such can may might also not no into over under between via using use used
more most less other both each only same while whereas however thus therefore because so very""".split())

def toks(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2]

# ---- 1+2: text extraction and title check ----
bibtitles = {}
for bib in ("references.bib", "references_collected.bib"):
    for k, t in re.findall(r"@\w+\{([^,]+),.*?title\s*=\s*\{+(.*?)\}+,", open(f"{D}/{bib}").read(), re.S):
        bibtitles[k] = re.sub(r"[{}\\]", "", t)
rows = []
for pdf in sorted(glob.glob(f"{P}/papers/*/*.pdf")):
    k = os.path.basename(pdf)[:-4]
    out = f"{FT}/{k}.txt"
    if not os.path.exists(out):
        try:
            r = PdfReader(pdf)
            text = "\n".join((pg.extract_text() or "") for pg in r.pages)
        except Exception as e:
            text = ""
            print("extract fail", k, e, file=sys.stderr)
        open(out, "w", encoding="utf-8", errors="ignore").write(text)
    text = open(out, encoding="utf-8", errors="ignore").read()
    first = " ".join(toks(text[:3000]))
    tw = set(toks(bibtitles.get(k, "")))
    hit = sum(1 for w in tw if w in first) / max(1, len(tw))
    rows.append((k, f"{hit:.2f}", len(text), bibtitles.get(k, "")[:90]))
with open(f"{V}/title_check.tsv", "w") as f:
    f.write("key\ttitle_word_match\tchars\tbib_title\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")

# ---- 3: sentences with citations ----
tex = open(f"{D}/paper.tex").read()
tex = tex.split("\\begin{document}", 1)[1]
tex = re.sub(r"(?<!\\)%.*", "", tex)
# keep table rows as their own "sentences"
units = []
for block in re.split(r"\n\s*\n", tex):
    if "\\cite" not in block:
        continue
    if "&" in block and "\\\\" in block:
        for line in block.split("\\\\"):
            if "\\cite" in line:
                units.append(("table", line))
        continue
    flat = re.sub(r"\s+", " ", block)
    flat = re.sub(r"([.;,])(\\cite\{[^}]+\})", r"\2\1", flat)  # move cite before punctuation
    for s in re.split(r"(?<=[.;])\s+(?=[A-Z\\])", flat):
        if "\\cite" in s:
            units.append(("text", s))

def clean(s):
    s = re.sub(r"\\cite(?:num)?\{[^}]+\}", "", s)
    s = re.sub(r"\\(runin|textbf|emph|textit|subsection\*?|section\*?)\{([^}]*)\}", r"\2", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)
    s = re.sub(r"[{}$~]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

# passages per paper (~120-word windows, 60-word stride) + BM25
cache = {}
def passages(k):
    if k in cache:
        return cache[k]
    path = f"{FT}/{k}.txt"
    if not os.path.exists(path):
        cache[k] = None; return None
    words = re.sub(r"\s+", " ", open(path, encoding="utf-8", errors="ignore").read()).split(" ")
    ps = [" ".join(words[i:i + 120]) for i in range(0, max(1, len(words) - 60), 60)]
    tk = [toks(p) for p in ps]
    df = Counter(w for t in tk for w in set(t))
    avg = sum(map(len, tk)) / max(1, len(tk))
    cache[k] = (ps, tk, df, avg); return cache[k]

def bm25(q, k, top=3):
    pp = passages(k)
    if pp is None:
        return None
    ps, tk, df, avg = pp
    N = len(ps); qs = set(toks(q)); scores = []
    for i, t in enumerate(tk):
        c = Counter(t); s = 0.0
        for w in qs:
            if w in c:
                idf = math.log(1 + (N - df[w] + .5) / (df[w] + .5))
                s += idf * c[w] * 2.2 / (c[w] + 1.2 * (.25 + .75 * len(t) / avg))
        scores.append((s, i))
    scores.sort(reverse=True)
    return [{"score": round(s, 1), "text": ps[i]} for s, i in scores[:top]]

items = []
for kind, s in units:
    keys = [k.strip() for m in re.findall(r"\\cite(?:num)?\{([^}]+)\}", s) for k in m.split(",")]
    c = clean(s)
    for k in keys:
        items.append({"id": len(items), "kind": kind, "key": k, "sentence": c, "n_keys": len(keys),
                      "passages": bm25(c, k)})
json.dump(items, open(f"{V}/candidates.json", "w"), indent=1)
print("pdfs:", len(rows), "citation instances:", len(items),
      "without full text:", sum(1 for x in items if x["passages"] is None), file=sys.stderr)
