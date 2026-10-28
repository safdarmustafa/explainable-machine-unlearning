"""Build citation_verification.xlsx: one row per citation instance in paper.tex.
Columns: draft sentence, evidence from the cited paper, Claude's first-pass verdict, Claude's second-pass
check, and the author's 'Human verified' / 'Your correction' columns.
Column L comes from work/verify/human_signoff.tsv (the author's own sign-off; never Claude's verdict)."""
import csv, json
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
clean = lambda t: ILLEGAL_CHARACTERS_RE.sub('', t) if isinstance(t, str) else t
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
cand = {str(x["id"]): x for x in json.load(open(f"{P}/work/verify/candidates.json"))}
ver = {r["id"]: r for r in csv.DictReader(open(f"{P}/work/verify/verdicts_v2.tsv"), delimiter="\t")}
p2 = {r["id"]: r for r in csv.DictReader(open(f"{P}/work/verify/pass2.tsv"), delimiter="\t")}
try:
    hs = {r["id"]: r["signoff"] for r in csv.DictReader(open(f"{P}/work/verify/human_signoff.tsv"), delimiter="\t")}
except FileNotFoundError:
    hs = {}
LABEL = {"S": "Supported", "P": "Partly supported (fixed in draft)", "N": "Not supported", "NFT": "No full text", "TBD": "Placeholder"}
level = {}
for line in open(f"{P}/papers/manifest.tsv").read().splitlines()[1:]:
    k, lv = line.split("\t")[:2]; level[k] = lv
wb = Workbook(); ws = wb.active; ws.title = "Citation checks"
H = ["#", "Citation key", "Reading level", "Where", "Draft sentence", "Evidence from paper", "Pre-check 1",
     "Pre-check 1 note", "Draft status", "Pre-checks 2+3", "Pre-check 2/3 comment",
     "HUMAN VERIFIED (your initials + date)", "Your correction / comment"]
ws.append(H)
for j, c in enumerate(ws[1], 1):
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="7B2D26" if j >= 12 else "1F3864")
    c.alignment = Alignment(wrap_text=True, vertical="center")
for i in sorted(cand, key=int):
    x = cand[i]; v = ver.get(i, {}); q = p2.get(i, {})
    ws.append([clean(c) for c in [int(i) + 1, x["key"], level.get(x["key"], "abstract only"),
               "Table" if x["kind"] == "table" else "Text", x["sentence"], q.get("evidence", v.get("evidence_text", "")),
               LABEL.get(v.get("verdict", ""), v.get("verdict", "")), v.get("note", ""), v.get("status", ""),
               q.get("claude_check", ""), q.get("claude_comment", ""), hs.get(i, ""), ""]])
    rr = ws.max_row
    ws.cell(rr, 10).fill = PatternFill("solid", fgColor="E2EFDA" if q.get("claude_check") == "OK" else "FFE699")
    for col in (12, 13): ws.cell(rr, col).fill = PatternFill("solid", fgColor="FDF2F0")
for j, w in enumerate([5, 22, 16, 7, 60, 70, 16, 40, 20, 12, 45, 22, 30], 1):
    ws.column_dimensions[get_column_letter(j)].width = w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
s2 = wb.create_sheet("Summary")
s2.append(["Status of citation verification (15 Oct 2026)"]); s2["A1"].font = Font(bold=True, size=13)
cnt = Counter(p2[i]["claude_check"] for i in p2)
s2.append([]); s2.append(["Citation instances", len(cand)])
s2.append(["Pre-checks 2+3: OK", cnt.get("OK", 0)]); s2.append(["Pre-checks 2+3: ⚠ check", cnt.get("⚠ check", 0)])
n_signed = sum(1 for v in hs.values() if v.startswith("Verified by author"))
n_pend = sum(1 for v in hs.values() if v.startswith("PENDING"))
s2.append(["Human verified (author sign-off, column L)", f"{n_signed} signed; {n_pend} pending re-check"])
s2.append([])
for t in ["Columns G-K are pre-checks of each sentence against the cited source; a row counts as verified only with the author's sign-off in column L.",
          "A row counts as human-verified only after the author reads the sentence and evidence and writes initials + date in column L.",
          "Suggested order: (1) all '⚠ check' rows (filter column J); (2) Level-1 papers (column C = level1_full_read); (3) the rest.",
          "If a claim is wrong, write the correction in column M; the draft and this sheet are then updated."]:
    s2.append([t])
s2.column_dimensions["A"].width = 110; s2.column_dimensions["B"].width = 28
wb.save(f"{P}/citation_verification.xlsx"); print("saved", ws.max_row - 1, "rows", dict(cnt))
