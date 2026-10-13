"""Remap verdicts from the old citation_verification.xlsx (old ids) to the current candidates.json.
Match on citation key + most similar sentence. Writes work/verify/verdicts_v2.tsv with evidence text inline."""
import json, csv, difflib, sys
from openpyxl import load_workbook
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
old = []
ws = load_workbook(f"{P}/work/verify/citation_verification_backup_v2.xlsx").active
inv = {"Supported": "S", "Partly supported": "P", "Not supported": "N", "No full text yet": "NFT", "Placeholder (Table 3/4)": "TBD"}
for r in ws.iter_rows(min_row=2, values_only=True):
    old.append(dict(key=r[1], sent=r[4] or "", verdict=inv.get(r[5], r[5]), evidence=r[6] or "", note=r[7] or "", status=r[8] or "", used=False))
cand = json.load(open(f"{P}/work/verify/candidates.json"))
out, unmatched = [], []
for x in cand:
    best, bs = None, 0
    for o in old:
        if o["key"] != x["key"] or o["used"]: continue
        s = difflib.SequenceMatcher(None, o["sent"], x["sentence"]).ratio()
        if s > bs: best, bs = o, s
    if best and bs >= 0.5:
        best["used"] = True
        out.append([x["id"], best["verdict"], best["evidence"], best["note"], best["status"], f"{bs:.2f}"])
    else:
        out.append([x["id"], "NEW", "", "New citation instance after fixes; to verify", "", f"{bs:.2f}"])
        unmatched.append((x["id"], x["key"], x["sentence"][:120]))
with open(f"{P}/work/verify/verdicts_v2.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t"); w.writerow(["id", "verdict", "evidence_text", "note", "status", "match"])
    w.writerows(out)
print("new instances:", len(cand), "matched:", len(cand) - len(unmatched))
print("unmatched new:", unmatched)
print("old not reused:", [(o["key"], o["sent"][:80]) for o in old if not o["used"]])
print("low-sim matches:", [(r[0], r[5]) for r in out if r[1] != "NEW" and float(r[5]) < 0.9])
