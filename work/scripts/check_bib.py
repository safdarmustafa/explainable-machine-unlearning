"""Check every cited bib entry against Crossref (DOI) or arXiv (arXiv id).
Writes work/verify/bib_check.tsv: key, source, status, bib title/year/author vs remote."""
import re, json, time, difflib, urllib.request, urllib.parse, sys
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline"
tex = open(f"{P}/paper.tex").read()
cited = {k.strip() for m in re.findall(r"\\cite(?:num)?\{([^}]+)\}", tex) for k in m.split(",")}
entries = {}
for bib in ("references.bib", "references_collected.bib"):
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", open(f"{P}/{bib}").read(), re.S):
        body = m.group(3) + "\n"
        f = lambda n: (re.search(n + r"\s*=\s*\{(.*?)\},?\s*\n", body, re.S) or [None, ""])[1]
        entries.setdefault(m.group(2), dict(bib=bib, title=re.sub(r"[{}\\]", "", f("title")), year=f("year"),
                                             author=f("author"), doi=f("doi"), url=f("url") + " " + f("eprint") + " " + f("journal") + " " + f("note")))
def norm(t): return re.sub(r"[^a-z0-9 ]", "", t.lower())
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bibcheck/1.0"})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
rows = []
for k in sorted(cited):
    e = entries.get(k)
    if not e: rows.append([k, "", "MISSING", "", "", ""]); continue
    doi = e["doi"].replace("https://doi.org/", "").strip()
    arx = re.search(r"(\d{4}\.\d{4,5})", doi + " " + e["url"])
    remote = None; src = ""
    try:
        if doi and not doi.lower().startswith("10.48550"):
            j = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
            remote = dict(title=(j.get("title") or [""])[0], year=str((j.get("issued", {}).get("date-parts") or [[None]])[0][0]),
                          author=(j.get("author") or [{}])[0].get("family", "")); src = "crossref"
        elif arx:
            x = get("https://export.arxiv.org/api/query?id_list=" + arx.group(1))
            t = re.findall(r"<title>(.*?)</title>", x, re.S)
            au = re.findall(r"<name>(.*?)</name>", x)
            pub = re.search(r"<published>(\d{4})", x)
            remote = dict(title=re.sub(r"\s+", " ", t[1]) if len(t) > 1 else "", year=pub.group(1) if pub else "",
                          author=au[0].split()[-1] if au else ""); src = "arxiv"; time.sleep(3)
    except Exception as ex:
        rows.append([k, e["bib"], "LOOKUP-FAIL " + str(ex)[:40], e["title"][:80], "", ""]); continue
    if not remote:
        rows.append([k, e["bib"], "NO-ID", e["title"][:80], e["year"], ""]); continue
    sim = difflib.SequenceMatcher(None, norm(e["title"]), norm(remote["title"])).ratio()
    first = re.split(r"\s+and\s+", e["author"])[0] if e["author"] else ""
    au_ok = (not first) or (remote["author"] and norm(remote["author"]).split()[0] in norm(first)) if remote["author"] else True
    st = "OK" if sim > 0.9 and au_ok else ("TITLE?" if sim <= 0.9 else "AUTHOR?")
    yr = "" if not remote["year"] or remote["year"] == e["year"] else f"year bib {e['year']} vs {remote['year']}"
    rows.append([k, e["bib"], st + (" " + yr if yr else ""), e["title"][:90], remote["title"][:90], f"{src} sim={sim:.2f} first={first[:30]} remote={remote['author']}"])
    time.sleep(0.15)
with open("/Users/saifraza/Downloads/explainable-machine-unlearning/work/verify/bib_check.tsv", "w") as f:
    f.write("key\tbib\tstatus\tbib_title\tremote_title\tnote\n")
    for r in rows: f.write("\t".join(map(str, r)) + "\n")
from collections import Counter
print(len(cited), Counter(r[2].split()[0] for r in rows))
for r in rows:
    if not r[2].startswith("OK") or "year" in r[2]: print(r)
