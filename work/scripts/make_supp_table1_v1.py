"""Supplementary Table 1: the 117 core studies (section '4. XAI for MU (core)' of XAI_MU_literature.xlsx).
Columns: first author and year, title, lifecycle role (assigned during selection), model type (same keyword
rules as Supplementary Fig. 1) and the reference number in the main text when the study is cited there.
Reference numbers are read from the compiled main paper (paper.bbl, unsrtnat order).
Usage: python make_supp_table1.py <path/to/paper.bbl>
Output: overleaf_outline/supp_table1.tex
"""
import difflib, re, sys, unicodedata
from openpyxl import load_workbook

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
bbl = open(sys.argv[1]).read()
refnum = {k: i + 1 for i, k in enumerate(re.findall(r"\\bibitem\[.*?\]\s*\{([^}]+)\}", bbl, re.S))}

def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()

ACC = {"`": "\u0300", "'": "\u0301", "^": "\u0302", '"': "\u0308", "~": "\u0303"}
def unlatex(t):
    t = re.sub(r"\{?\\([`'^\"~])\{?([A-Za-z])\}?\}?", lambda m: unicodedata.normalize("NFC", m.group(2) + ACC[m.group(1)]), t)
    return re.sub(r"[{}]", "", t.replace("\\L", "\u0141").replace("\\l", "\u0142"))
bibtitle, bibsurname, bibyear, bibnauth = {}, {}, {}, {}
for fn in ("references.bib", "references_collected.bib"):
    src = open(f"{P}/overleaf_outline/{fn}").read()
    for k, body in re.findall(r"@\w+\{([^,\s]+),(.*?)\n\}", src, re.S):
        t = re.search(r"\btitle\s*=\s*\{+(.*?)\}+,", body, re.S)
        if t: bibtitle[norm(re.sub(r"[{}\\]", "", t.group(1)))] = k
        a = re.search(r"\bauthor\s*=\s*\{(.*?)\},\s*\n", body, re.S)
        if a:
            first = re.split(r"\s+and\s+", a.group(1))[0].strip()
            sur = first.split(",")[0].strip() if "," in first else first.split()[-1]
            bibsurname[k] = unlatex(sur)
            names = re.split(r"\s+and\s+", a.group(1))
            bibnauth[k] = 2 if "others" in names or len(names) > 1 else 1
        y = re.search(r"\byear\s*=\s*\{(\d{4})\}", body)
        if y: bibyear[k] = y.group(1)

RULES = [("Multimodal LLM / VLM", r"multimodal|vision[- ]language|\bmllm|\bvlm|\bclip\b"),
         ("Diffusion / text-to-image", r"diffusion|text-to-image|image generation|generative model"),
         ("Large language model", r"language model|\bllm|\bgpt|llama|transformer-based language"),
         ("Graph neural network", r"graph neural|\bgnn"),
         ("Vision classifier", r"image classif|\bcnn|resnet|\bvit\b|vision transformer|cifar|imagenet|convolutional"),
         ("Other or unspecified", r".")]
SHORT = {"Multimodal LLM / VLM": "MLLM/VLM", "Diffusion / text-to-image": "Diffusion", "Large language model": "LLM",
         "Graph neural network": "GNN", "Vision classifier": "Vision", "Other or unspecified": "Other"}

def tex(t):
    t = unicodedata.normalize("NFC", t or "")
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
                 ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        t = t.replace(a, b)
    t = t.replace("\u2192", r"$\rightarrow$").replace("\u2013", "--").replace("\u2014", "--")
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", "``").replace("\u201d", "''")
    return re.sub(r"\s+", " ", t).strip()

ws = load_workbook(f"{P}/XAI_MU_literature.xlsx", read_only=True)["Selected papers"]
rows = list(ws.iter_rows(values_only=True)); H = rows[0]
core = [dict(zip(H, r)) for r in rows[1:] if str(r[1]).startswith("4.")]
ROLE_ORDER = ["Localize", "Guide: attribution/saliency", "Guide: SAE/concept", "Guide: influence/data attribution",
              "Monitor", "Diagnose: representation", "Verify / audit", "Stress-test: residual/recovery",
              "Mechanistic / integrated", "MU -> XAI (unlearning as explanation)"]
def role_key(r):
    rr = r["Role / sub-topic"]
    return (ROLE_ORDER.index(rr) if rr in ROLE_ORDER else 99, -int(r["Year"] or 0), r["Title"] or "")
core.sort(key=role_key)

out, matched, roles_seen = [], 0, []
for r in core:
    t = (r["Title"] or "") + " " + (r["Abstract"] or "")
    m = next(name for name, pat in RULES if re.search(pat, t.lower()))
    nt = norm(r["Title"]); key = bibtitle.get(nt)
    if key is None:
        best = difflib.get_close_matches(nt, list(bibtitle), n=1, cutoff=0.92)
        key = bibtitle[best[0]] if best else None
    ref = str(refnum[key]) if key in refnum else ""
    matched += bool(ref)
    first = (r["Authors"] or "").split(",")[0].strip().replace(" et al.", "")
    surname = bibsurname.get(key) or (first.split()[-1] if first else "--")
    if first == "Dang Huu-Tien": surname = "Dang"   # Vietnamese order: family name first
    role = r["Role / sub-topic"].replace("->", "\u2192")
    if role not in roles_seen:
        roles_seen.append(role)
        out.append(r"\multicolumn{4}{l}{\grp{" + tex(role) + "}} \\\\")
    year = bibyear.get(key) or r["Year"]
    nauth = bibnauth.get(key) or (2 if "," in (r["Authors"] or "") or "et al." in (r["Authors"] or "") else 1)
    who = f"{tex(surname)} et al." if nauth > 1 else tex(surname)
    out.append(f"{who} ({year}) & {tex(r['Title'])} & {ref} & {len(out)} \\\\")

# renumber the last column as a running study number
n = 0; final = []
for line in out:
    if line.startswith(r"\multicolumn"):
        final.append(line); continue
    n += 1
    final.append(re.sub(r"& \d+ \\\\$", "", line).rstrip())
    final[-1] = f"{n} & " + final[-1] + r" \\"
body = "\n".join(final)
tab = r"""{\scriptsize
\renewcommand{\arraystretch}{1.15}
\setlength{\tabcolsep}{3pt}
\begin{longtable}{r >{\raggedright\arraybackslash}p{3.1cm} >{\raggedright\arraybackslash}p{10.6cm} c}
\caption{\textbf{The 116 core studies that use explainability for machine unlearning.}
Studies are grouped by their role in the unlearning lifecycle, assigned during literature selection, and ordered by
year within each group. The year is that of the version cited in the main text, or of the record in the collection
for studies not cited there. Ref., reference number in the main text (blank if the study is not cited there). SAE,
sparse autoencoder; MU, machine unlearning; XAI, explainable artificial intelligence.}\label{tab:core}\\
\toprule
\textbf{\#} & \textbf{Study} & \textbf{Title} & \textbf{Ref.} \\
\midrule
\endfirsthead
\toprule
\textbf{\#} & \textbf{Study} & \textbf{Title} & \textbf{Ref.} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""" + body + "\n\\end{longtable}\n}\n"
open(f"{P}/overleaf_outline/supp_table1.tex", "w").write(tab)
print("core", len(core), "cited in main text", matched, "roles", roles_seen)
