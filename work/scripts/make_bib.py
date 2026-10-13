import json, re, os, unicodedata
S = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{S}/selection.py").read())
d = {x["id"]: x for x in json.load(open(f"{S}/candidates.json"))}
def ascii(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
def tex(s):
    s = s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")
    return s
used = {}
keys = {}
out = []
for i in SEL:
    x = d[i]
    auth = [a.strip() for a in (x.get("authors") or "").replace(" et al.", "").split(",") if a.strip()]
    last = re.sub(r"[^a-z]", "", ascii(auth[0].split()[-1]).lower()) if auth else "anon"
    fw = [w for w in re.findall(r"[a-z]+", ascii(x["title"]).lower()) if w not in {"a","an","the","on","of","for","to","is","via","in","and","with","do","does","are"}]
    k = f"{last}{x.get('year')}{fw[0] if fw else ''}"
    while k in used: k += "b"
    used[k] = 1; keys[i] = k
    a = " and ".join(auth) + (" and others" if "et al." in (x.get("authors") or "") else "")
    venue = x.get("venue") or ""
    if not venue or re.search(r"arxiv", venue, re.I):
        venue_f = f"  journal = {{arXiv preprint}},\n"
    else:
        venue_f = f"  journal = {{{tex(venue)}}},\n"
    link = x.get("doi") or ""
    doi = link.replace("https://doi.org/", "") if link else ""
    url = x.get("arxiv") or x.get("landing") or ""
    e = f"@article{{{k},\n  author = {{{tex(a)}}},\n  title = {{{{{tex(x['title'])}}}}},\n{venue_f}  year = {{{x.get('year')}}},\n"
    if doi: e += f"  doi = {{{doi}}},\n"
    elif url: e += f"  url = {{{url}}},\n"
    e += "}\n"
    out.append(e)
open("/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/references_collected.bib", "w").write(
    "% Auto-generated from the literature spreadsheet (OpenAlex/arXiv metadata).\n% VERIFY every entry (authors, venue, year) before submission.\n\n" + "\n".join(out))
json.dump({str(i): k for i, k in keys.items()}, open(f"{S}/keys.json", "w"))
print(len(out), "entries")
