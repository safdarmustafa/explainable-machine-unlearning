"""Field-by-field audit of the 157 references against arXiv, Crossref and Semantic Scholar records (raw/ folder)."""
import json, re, difflib, unicodedata, csv
A = "/Users/saifraza/Downloads/explainable-machine-unlearning/work/audit"
refs = json.load(open(f"{A}/refs.json")); ax = json.load(open(f"{A}/raw/arxiv.json"))
cr = json.load(open(f"{A}/raw/crossref.json")); s2 = json.load(open(f"{A}/raw/s2.json"))
def norm(t):
    t = unicodedata.normalize("NFKD", re.sub(r"\\[a-zA-Z]+|[{}\\]", "", t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()
def fam(n):
    n = re.sub(r"[{}\\'`\"^~]", "", n).strip()
    if "," in n: n = n.split(",")[0]
    else: n = n.split()[-1] if n.split() else n
    return unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower().replace("-", "")
rows = []
for r in refs:
    k = r["key"]; issues = []; src = ""; off = None
    bib_auth = [a.strip() for a in re.split(r"\s+and\s+", r.get("author", "")) if a.strip()]
    others = "others" in bib_auth; bib_auth = [a for a in bib_auth if a != "others"]
    venue = r.get("journal") or r.get("booktitle") or r.get("institution") or ""
    if r.get("doi") and "arxiv" not in r["doi"].lower() and r["doi"] in cr:
        c = cr[r["doi"]]; src = f"Crossref doi:{r['doi']}"
        off = dict(title=c["title"], authors=c["authors"], year=str(c["year"]), venue=c["container"] or c.get("event") or "")
    elif r["arxiv"] and r["arxiv"] in ax:
        a = ax[r["arxiv"]]; src = f"arXiv:{r['arxiv']}"
        off = dict(title=a["title"], authors=a["authors"], year=a["published"][:4], venue="arXiv")
    s2rec = s2.get("ARXIV:" + r["arxiv"]) if r["arxiv"] else s2.get("DOI:" + r.get("doi", ""))
    if off:
        sim = difflib.SequenceMatcher(None, norm(r.get("title")), norm(off["title"])).ratio()
        if sim < 0.9: issues.append(f"title differs (sim {sim:.2f}): official '{off['title']}'")
        oa = [fam(x) for x in off["authors"]]; ba = [fam(x) for x in bib_auth]
        if ba and oa:
            if ba[0] != oa[0]: issues.append(f"first author: bib '{bib_auth[0]}' vs official '{off['authors'][0]}'")
            if not others and len(ba) != len(oa): issues.append(f"author count: bib {len(ba)} (no 'others') vs official {len(oa)}")
            for i, b in enumerate(ba[:len(oa)]):
                if i and b != oa[i]: issues.append(f"author {i+1}: bib '{bib_auth[i]}' vs official '{off['authors'][i]}'"); break
        if r.get("year") and off["year"] and r["year"] != off["year"]:
            issues.append(f"year: bib {r['year']} vs {src.split()[0]} {off['year']}")
    if r["arxiv"] and r["arxiv"] in ax:
        a = ax[r["arxiv"]]
        pub = ""
        if a["journal_ref"]: pub = "journal_ref: " + a["journal_ref"]
        elif re.search(r"accepted|published|to appear|proceedings|ICML|ICLR|NeurIPS|CVPR|ICCV|ECCV|ACL|EMNLP|NAACL|AAAI|IJCAI|KDD|TMLR|COLM|AISTATS|USENIX|Findings", a["comment"], re.I):
            pub = "comment: " + a["comment"][:110]
        if s2rec and (s2rec.get("venue") or "") and not re.search(r"arxiv|corr", s2rec.get("venue", ""), re.I):
            pub += (" | " if pub else "") + "S2 venue: " + s2rec["venue"]
        if pub and re.search(r"arxiv preprint", venue, re.I):
            issues.append("cited as arXiv preprint but a venue is recorded -> " + pub)
        elif pub: issues.append("INFO venue evidence -> " + pub)
    rows.append(dict(num=r["num"], key=k, title=r.get("title", ""), bib_venue=venue, bib_year=r.get("year", ""),
                     source=src or "(no DOI/arXiv: see manual checks)", issues=" ; ".join(issues)))
json.dump(rows, open(f"{A}/ref_audit_auto.json", "w"), indent=1)
real = [x for x in rows if x["issues"] and not all(i.startswith("INFO") for i in x["issues"].split(" ; "))]
print("refs", len(rows), "with flags", len(real))
for x in real: print(f"[{x['num']}] {x['key']}: {x['issues'][:300]}")
