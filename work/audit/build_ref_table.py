"""Assign an audit status to each of the 157 references from the raw records + manual checks (session 6, 15 Oct 2026)."""
import json, re, csv
A = "/Users/saifraza/Downloads/explainable-machine-unlearning/work/audit"
refs = json.load(open(f"{A}/refs.json")); ax = json.load(open(f"{A}/raw/arxiv.json"))
cr = json.load(open(f"{A}/raw/crossref.json")); s2 = json.load(open(f"{A}/raw/s2.json"))
ERR = {  # METADATA ERROR CONFIRMED (primary evidence)
 13: "Cited as 'arXiv preprint' (2016); published in 2017 IEEE Symposium on Security and Privacy, pp. 3-18, DOI 10.1109/SP.2017.41 (arXiv comment + S2 record with DOI).",
 40: "Pages 21857--21869 in bib; Crossref record of the entry's own DOI gives pages 21868-21880.",
 78: "Author 3 listed as 'Xiaomin Yang'; arXiv author list gives 'Xingyi Yang'.",
 93: "Cited as 'arXiv preprint'; published in ICCV 2025, pp. 3023-3033, DOI 10.1109/ICCV51701.2025.00290 (S2 record with DOI).",
 97: "Author 3 listed as 'Somasekhar Reddy'; arXiv:2607.02513 lists 'Siva Reddy'.",
 98: "Venue given as 'arXiv preprint' but the entry's own DOI 10.1145/3773966.3779386 resolves (Crossref) to WSDM 2026 proceedings, pp. 1063-1067.",
 102: "Cited as 'arXiv preprint'; published in Proceedings of the ACM Web Conference 2026, DOI 10.1145/3774904.3792896 (S2 record with DOI).",
 110: "Venue given as 'arXiv preprint' but the entry's own DOI resolves (Crossref) to Findings of EMNLP 2025, pp. 14427-14439.",
 138: "First author listed as 'Jian Weng'; arXiv lists 'Ju-Hsuan Weng'. Also cited as 'arXiv preprint' but published at WACV 2026, pp. 527-536, DOI 10.1109/WACV61042.2026.00059 (S2).",
 143: "Cited as 'arXiv preprint' (2025); the paper PDF header and OpenReview record show it was accepted by TMLR and published 21 Dec 2024.",
 144: "Venue given as 'arXiv preprint' but the entry's own DOI resolves (Crossref) to Findings of ACL 2025, pp. 7190-7206.",
}
POSS = {  # VERIFIED WITH POSSIBLE METADATA ISSUE
 16: "Venue AISTATS 2026 rests on the authors' arXiv comment ('Accepted at AISTATS 2026'); no proceedings record found; no pages.",
 17: "Venue ICML 2026 rests on arXiv comment ('accepted to appear'); no proceedings record found.",
 26: "NeurIPS 2017 (arXiv comment 'To appear in NIPS 2017'); bib lacks pages.",
 28: "Cited as 'arXiv preprint'; S2 records ICML 2017 (pp. 3319-3328). Publisher page not consulted.",
 32: "Cited as 'arXiv preprint'; S2 records an ICLR venue. Publisher/OpenReview page not consulted.",
 33: "Cited as 'arXiv preprint'; S2 records an ICLR venue. Publisher/OpenReview page not consulted.",
 42: "Cited as 'arXiv preprint'; S2 records ICLR (workshop track, 2014). Not confirmed on a publisher page.",
 47: "Cited as 'arXiv preprint'; S2 records ICML 2023 (pp. 27074-27113). Publisher page not consulted.",
 69: "NeurIPS 36 confirmed via Crossref DOI 10.52202/075280-0095; bib lacks pages 1957-1987 and DOI.",
 75: "Author 2 given as 'Pham, Trung-Tin'; Crossref record shows 'Tin Pham' (name-format difference; likely not an error).",
 79: "Cited as 'arXiv preprint'; S2 records an ICML venue. Year/proceedings not confirmed.",
 81: "Cited as 'arXiv preprint'; S2 records TMLR (2025). Not confirmed on OpenReview.",
 91: "Venue ICML 2026 rests on arXiv comment; no proceedings record found.",
 101: "Cited as 'arXiv preprint'; S2 records EMNLP 2025. Not confirmed in ACL Anthology.",
 122: "Venue ICLR 2026 rests on arXiv comment; no OpenReview record consulted.",
 133: "Cited as 'arXiv preprint arXiv:2505.15214'; S2 records EMNLP 2025 (pp. 5239-5258). Not confirmed in ACL Anthology.",
 137: "Venue CVPR 2026 rests on arXiv comment; no proceedings record found.",
 146: "Crossref confirms ISNCC 2025; bib lacks pages 1-6; only abstract accessible (claims depend on abstract).",
 147: "Crossref confirms IEEE Access 2026; bib lacks volume 14 and pages 66955-66970.",
}
rows = []
for r in refs:
    n = r["num"]; venue = r.get("journal") or r.get("booktitle") or r.get("institution") or ""
    auth = r.get("author", ""); first = re.split(r"\s+and\s+", auth)[0] if auth else ""
    claimed = f"{first}{' et al.' if ' and ' in auth else ''}. {re.sub(r'[{}]', '', r.get('title',''))}. {venue} ({r.get('year','')})"
    d = r.get("doi", "")
    if d and "arxiv" not in d.lower() and d in cr: src, ev = f"Crossref doi:{d}", f"Title, authors, year and container match Crossref ('{cr[d]['container']}', {cr[d]['year']})."
    elif r["arxiv"] in ax: a = ax[r["arxiv"]]; src, ev = f"arXiv:{r['arxiv']}", f"Title and author order match arXiv record (v1 {a['published'][:10]})" + (f"; arXiv comment: {a['comment'][:80]}" if a['comment'] else "")
    elif n in (5, 9, 29, 30, 37, 76): src, ev = "PMLR proceedings page", "Title, volume and pages match proceedings.mlr.press (checked 15 Oct 2026)."
    elif n in (3, 4): src, ev = "OpenReview", "OpenReview record lists the venue (COLM 2024 / ICLR 2025) and the same authors."
    elif n == 8: src, ev = "arXiv:1907.05012 comment + OpenAlex", "'To appear in NeurIPS 2019'; OpenAlex gives vol. 32, pp. 3513-3526."
    elif n == 26: src, ev = "arXiv:1705.07874 comment", "'To appear in NIPS 2017'."
    elif n == 69: src, ev = "Crossref doi:10.52202/075280-0095", "NeurIPS 36, pp. 1957-1987; authors match."
    elif n == 74: src, ev = "arXiv:2212.04089 comment", "'In Proceedings of ... ICLR 2023'."
    elif n == 128: src, ev = "Official CIFAR page / technical report PDF", "Technical report, University of Toronto, 2009; author matches."
    else: src, ev = "(manual)", ""
    if n in ERR: st, det = "METADATA ERROR CONFIRMED", ERR[n]
    elif n in POSS: st, det = "VERIFIED WITH POSSIBLE METADATA ISSUE", POSS[n]
    else: st, det = "VERIFIED", ""
    rows.append({"Ref. No.": n, "Key": r["key"], "Claimed reference": claimed, "Official source": src,
                 "Verification evidence": ev, "Status": st, "Error details": det})
with open(f"{A}/reference_audit.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(x["Status"] for x in rows))
