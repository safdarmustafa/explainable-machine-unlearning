import re, sys
k, pat = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
t = re.sub(r"\s+", " ", open(f"/Users/saifraza/Downloads/explainable-machine-unlearning/work/fulltext/{k}.txt", encoding="utf-8", errors="ignore").read())
for i, m in enumerate(re.finditer(pat, t, re.I)):
    if i >= n: break
    print(f"[{k}] ...{t[max(0, m.start()-200):m.end()+200]}...\n")
