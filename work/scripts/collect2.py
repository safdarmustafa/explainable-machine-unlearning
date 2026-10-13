"""Retry failed title lookups (fuzzy match, slow pacing) and snowball from core seeds."""
import json, os, re, sys, time
import collect as C

OUT = C.OUT
data = json.load(open(os.path.join(OUT, "candidates.json")))
have = {d["openalex"] for d in data}

log = open(os.path.join(OUT, "../tasks/bxdhyljvx.output")).read() if os.path.exists(os.path.join(OUT, "../tasks/bxdhyljvx.output")) else ""
failed = set(re.findall(r"NOT FOUND: (.*)", log))
todo = [(tag, t) for tag, t in C.TITLES if t in failed] if failed else C.TITLES

def words(s):
    return set(re.findall(r"[a-z0-9]+", (s or "").lower())) - {"a", "an", "the", "of", "for", "in", "on", "and", "to", "via", "with", "is"}

def lookup(t):
    q = re.sub(r"[^A-Za-z0-9 \-]", " ", t)
    for attempt in range(4):
        d = C.get({"search": q, "per-page": 10, "select": C.SEL})
        res = d.get("results", [])
        if res or attempt == 3:
            break
        time.sleep(5 * (attempt + 1))
    tw = words(t)
    best, score = None, 0
    for w in res:
        ww = words(w.get("title"))
        if not ww:
            continue
        j = len(tw & ww) / len(tw | ww)
        s = j + 0.0001 * min(w.get("cited_by_count") or 0, 1000)
        if j >= 0.8 and s > score:
            best, score = w, s
    return best

title_hits = {}
for tag, t in todo:
    w = lookup(t)
    if w:
        C.add(w, tag, "title-lookup")
        title_hits[t] = w["id"]
        print("found:", t[:70], "->", w["title"][:70], file=sys.stderr)
    else:
        print("STILL NOT FOUND:", t, file=sys.stderr)
    time.sleep(1.2)

for t in C.SEEDS:
    wid = title_hits.get(t)
    if not wid:
        # maybe it was found in the first run
        for d in data:
            if C.norm(d["title"]) == C.norm(t):
                wid = d["openalex"]
        if not wid:
            print("seed missing:", t, file=sys.stderr)
            continue
    short = wid.rsplit("/", 1)[-1]
    d = C.get({"filter": f"cites:{short}", "per-page": 100, "select": C.SEL})
    for w in d.get("results", []):
        C.add(w, "Snowball (cites core seed)", "forward:" + t[:40])
    print("forward", t[:40], len(d.get("results", [])), file=sys.stderr)
    time.sleep(1.2)
    full = C.get({"filter": f"openalex:{short}", "select": C.SEL}).get("results", [])
    refs = full[0].get("referenced_works", []) if full else []
    for i in range(0, len(refs), 50):
        chunk = "|".join(r.rsplit("/", 1)[-1] for r in refs[i:i + 50])
        d = C.get({"filter": f"openalex:{chunk}", "per-page": 50, "select": C.SEL})
        for w in d.get("results", []):
            C.add(w, "Snowball (cited by core seed)", "backward:" + t[:40])
        time.sleep(1.2)
    print("backward", t[:40], len(refs), file=sys.stderr)

# merge new finds into candidates.json
byid = {d["openalex"]: d for d in data}
for k, v in C.store.items():
    w = v["w"]
    if k in byid:
        byid[k]["tags"] = sorted(set(byid[k]["tags"]) | v["tags"])
        byid[k]["how"] = sorted(set(byid[k]["how"]) | v["how"])
        continue
    loc = w.get("primary_location") or {}
    venue = (loc.get("source") or {}).get("display_name") or ""
    for l in w.get("locations") or []:
        s = (l.get("source") or {}).get("display_name") or ""
        if s and "arxiv" not in s.lower() and "ssrn" not in s.lower() and "zenodo" not in s.lower():
            venue = s
            break
    arxiv = next((l.get("landing_page_url") for l in (w.get("locations") or []) if "arxiv.org" in (l.get("landing_page_url") or "")), "")
    authors = [a.get("author", {}).get("display_name", "") for a in (w.get("authorships") or [])]
    byid[k] = {
        "openalex": k, "title": w["title"], "year": w.get("publication_year"),
        "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""),
        "venue": venue, "type": w.get("type"), "doi": w.get("doi") or "", "arxiv": arxiv,
        "landing": loc.get("landing_page_url") or "", "cited_by": w.get("cited_by_count") or 0,
        "tags": sorted(v["tags"]), "how": sorted(v["how"]),
        "abstract": C.abstract(w.get("abstract_inverted_index")),
    }
json.dump(list(byid.values()), open(os.path.join(OUT, "candidates.json"), "w"), indent=1)
print("TOTAL unique:", len(byid), file=sys.stderr)
