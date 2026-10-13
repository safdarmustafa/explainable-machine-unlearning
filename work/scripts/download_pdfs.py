"""Download open-access PDFs for every paper cited in paper.tex, sorted into reading levels.

Level 1 = read fully; Level 3 = foundations/benchmarks/surveys (abstract is enough);
Level 2 = everything else (check the cited line). Output: papers/<level>/<bibkey>.pdf
plus papers/need_library_access.md for anything that could not be fetched.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
D = f"{P}/overleaf_outline"
W = f"{P}/work"
OUT = f"{P}/papers"
UA = {"User-Agent": "Mozilla/5.0 (research literature download; contact via repository owner)"}

LEVEL1 = {
    "gao2026illusion", "fan2023salun", "zhuang2025seuf", "cywinski2025saeuron", "habbati2026gradient",
    "farrell2024applying", "xu2025unlearning", "vidal2025verifying", "lucki2024adversarial",
    "lee2025localization", "jia2024wagle", "hoang2025illuminating", "guo2024mechanistic",
    "cheng2026mechanistic", "goel2026auditing", "jang2026suppression", "hase2023localization",
    "ashuach2026crisp", "muhamed2025saes", "yong2026erased",
}
LEVEL3_SECTIONS = ("3. Fundamentals", "5. Benchmarks", "Intro: related surveys")
# Papers in references.bib (hand-entered) and other known arXiv versions
KNOWN_ARXIV = {
    "bourtoule2021machine": "1912.03817", "ginart2019making": "1907.05012", "guo2020certified": "1911.03030",
    "liu2025protecting": "2410.22108", "dontsov2025clear": "2410.18057", "schramowski2023safe": "2211.05105",
    "liu2015deep": "1411.7766", "selvaraju2017gradcam": "1610.02391", "graves2021amnesiac": "2010.10981",
    "foster2024fast": "2308.07707", "sommer2022athena": "2003.04247", "weng2025m": "2512.22877",
    "lee2025localization": "2505.16252", "cywinski2025saeuron": "2501.18052", "zhuang2025seuf": "2411.18797",
    "vidal2025verifying": None, "cheng2026mechanistic": None, "xue2026reliable": None,
    "nguyen2025survey": "2209.02299", "liu2025rethinking": "2402.08787", "maini2024tofu": "2401.06121",
    "shi2025muse": "2407.06460", "li2024wmdp": "2403.03218", "ribeiro2016why": "1602.04938",
    "lundberg2017unified": "1705.07874", "koh2017understanding": "1703.04730", "kim2018tcav": "1711.11279",
    "rudin2019stop": "1811.10154",
}
DIRECT = {"krizhevsky2009learning": "https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf"}

def fetch(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if not data.startswith(b"%PDF"):
        raise ValueError("not a PDF")
    open(path, "wb").write(data)
    return len(data)

def arxiv_search(title):
    words = [w for w in re.findall(r"[A-Za-z0-9]+", title) if len(w) > 3][:7]
    q = " AND ".join(f"ti:{w}" for w in words)
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 5})
    t = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read().decode()
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    for e in t.split("<entry>")[1:]:
        ti = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        if norm(ti)[:60] == norm(title)[:60]:
            return re.search(r"<id>http://arxiv.org/abs/([^<]+?)(v\d+)?</id>", e).group(1)
    return None

def main():
    tex = open(f"{D}/paper.tex").read()
    cited = sorted({k.strip() for m in re.findall(r"\\cite\{([^}]+)\}", tex) for k in m.split(",")})
    keys = json.load(open(f"{W}/data/keys.json"))
    alias = json.load(open(f"{W}/data/alias.json"))
    cand = {x["id"]: x for x in json.load(open(f"{W}/data/candidates.json"))}
    sel_ns = {}
    exec(open(f"{W}/scripts/selection.py").read(), sel_ns)
    SEL = sel_ns["SEL"]
    k2id = {alias.get(k, k): int(i) for i, k in keys.items()}
    bibtitles = {}
    for bib in ("references.bib", "references_collected.bib"):
        for k, t in re.findall(r"@\w+\{([^,]+),.*?title\s*=\s*\{+(.*?)\}+,", open(f"{D}/{bib}").read(), re.S):
            bibtitles[k] = re.sub(r"[{}\\]", "", t)

    manifest, missing = [], []
    for k in cited:
        i = k2id.get(k)
        sec = SEL.get(i, ("", ""))[0] if i is not None else ""
        level = "level1_full_read" if k in LEVEL1 else (
            "level3_abstract_ok" if (sec.startswith(LEVEL3_SECTIONS) or i is None) else "level2_check_line")
        os.makedirs(f"{OUT}/{level}", exist_ok=True)
        path = f"{OUT}/{level}/{k}.pdf"
        title = bibtitles.get(k) or (cand[i]["title"] if i is not None else k)
        if os.path.exists(path):
            manifest.append((k, level, "already", title)); continue
        src = None
        try:
            if k in DIRECT:
                src = DIRECT[k]
            else:
                aid = KNOWN_ARXIV.get(k)
                if aid is None and i is not None and cand[i].get("arxiv"):
                    aid = re.sub(r"v\d+$", "", cand[i]["arxiv"].rstrip("/").split("/abs/")[-1])
                if aid is None:
                    aid = arxiv_search(title); time.sleep(3)
                if aid:
                    src = f"https://arxiv.org/pdf/{aid}"
            if not src:
                raise ValueError("no open-access source found")
            n = fetch(src, path)
            manifest.append((k, level, src, title))
            print(f"OK   {level:20s} {k:32s} {n//1024:6d} KB", file=sys.stderr)
        except Exception as e:
            doi = (cand[i].get("doi") if i is not None else "") or ""
            missing.append((k, level, title, doi, str(e)))
            print(f"MISS {level:20s} {k:32s} {e}", file=sys.stderr)
        time.sleep(3)

    with open(f"{OUT}/need_library_access.md", "w") as f:
        f.write("# Papers that could not be downloaded automatically\n\n"
                "Get these through university library access, the authors' pages, or by emailing the authors.\n\n"
                "| Citation key | Level | Title | DOI / link | Reason |\n|---|---|---|---|---|\n")
        for k, lv, t, doi, why in missing:
            f.write(f"| `{k}` | {lv} | {t} | {doi} | {why} |\n")
    with open(f"{OUT}/manifest.tsv", "w") as f:
        f.write("key\tlevel\tsource\ttitle\n")
        for row in manifest:
            f.write("\t".join(row) + "\n")
    print(f"downloaded/present: {len(manifest)}  missing: {len(missing)}", file=sys.stderr)

if __name__ == "__main__":
    main()
