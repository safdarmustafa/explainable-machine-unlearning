import json, re, sys, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
S = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{S}/selection.py").read())
d = {x["id"]: x for x in json.load(open(f"{S}/candidates.json"))}
VENUE_RX = re.compile(r"(NeurIPS|ICML|ICLR|ACL|EMNLP|NAACL|CVPR|ICCV|ECCV|AAAI|IJCAI|KDD|WWW|SIGIR|CCS|USENIX|S&P|Security and Privacy|COLM|TMLR|Accepted|accepted|Proceedings|Findings)", re.I)
def status(x):
    v = (x.get("venue") or "")
    c = x.get("comment") or ""
    if v and not re.search(r"arxiv|ssrn|zenodo|research square|preprints|techrxiv|openreview", v, re.I):
        return "Peer-reviewed", v
    m = VENUE_RX.search(c)
    if m:
        return "Peer-reviewed (per arXiv comment)", c[:120]
    return "Preprint", v or "arXiv"
order = ["Intro: related surveys", "3. Fundamentals", "4. XAI for MU (core)", "5. Benchmarks & datasets", "6. Models & settings (challenges)", "6. Privacy, security, governance"]
rows = []
for i, (sec, role) in SEL.items():
    x = d[i]
    st, ven = status(x)
    link = x.get("doi") or x.get("arxiv") or x.get("landing") or ""
    rows.append([sec, role, x["title"], x.get("authors", ""), x.get("year"), ven, st, x.get("cited_by"), link, x.get("abstract", "")])
rows.sort(key=lambda r: (order.index(r[0]), r[1], -(r[4] or 0)))

wb = Workbook()
hdr_fill = PatternFill("solid", fgColor="1F3864"); hdr_font = Font(bold=True, color="FFFFFF")
def sheet(ws, header, data, widths):
    ws.append(header)
    for c in ws[1]:
        c.fill = hdr_fill; c.font = hdr_font; c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in data: ws.append(r)
    for j, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "D2"; ws.auto_filter.ref = ws.dimensions
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=False, vertical="top")

ws = wb.active; ws.title = "Selected papers"
H = ["#", "Paper section", "Role / sub-topic", "Title", "Authors", "Year", "Venue", "Status", "Citations (OpenAlex)", "Link", "Keep? (Y/N)",
     "XAI method", "Unlearning target", "Dataset", "Model", "Evaluation", "Main finding (your notes)", "Abstract"]
data = [[n + 1] + r[:9] + ["", "", "", "", "", "", ""] + [r[9]] for n, r in enumerate(rows)]
sheet(ws, H, data, [5, 24, 26, 60, 26, 6, 30, 16, 9, 34, 8, 18, 18, 16, 14, 14, 30, 80])
for row in ws.iter_rows(min_row=2):
    if row[7].value == "Preprint": row[7].font = Font(color="C00000")

ws2 = wb.create_sheet("Counts")
ws2.append(["Paper section", "Role / sub-topic", "Papers"])
from collections import Counter
cnt = Counter((r[0], r[1]) for r in rows)
for (s, r), n in sorted(cnt.items(), key=lambda k: (order.index(k[0][0]), k[0][1])): ws2.append([s, r, n])
ws2.append(["TOTAL", "", len(rows)])
for c in ws2[1]: c.fill = hdr_fill; c.font = hdr_font
ws2.column_dimensions["A"].width = 34; ws2.column_dimensions["B"].width = 36

ws3 = wb.create_sheet("All candidates")
allr = []
for x in d.values():
    st, ven = status(x)
    allr.append([x["id"], "YES" if x["id"] in SEL else "", x["title"], x.get("year"), ven, st, x.get("cited_by"), ", ".join(x.get("tags", [])),
                 x.get("doi") or x.get("arxiv") or x.get("landing") or ""])
allr.sort(key=lambda r: (r[1] != "YES", -(r[3] or 0)))
sheet(ws3, ["id", "Selected", "Title", "Year", "Venue", "Status", "Citations", "Search tags", "Link"], allr, [6, 9, 70, 6, 30, 16, 9, 40, 40])

ws4 = wb.create_sheet("How to use")
for line in [
    "Literature for the narrative Review: Explainable AI x Machine Unlearning",
    "Collected 13 Oct 2026 from OpenAlex (topic searches + exact-title lookups) and the arXiv API (core XAI x MU searches).",
    "1,859 unique candidates were screened by title (and abstract where needed); the 'Selected papers' sheet holds the shortlist.",
    "",
    "What to do:",
    "1. Go through 'Selected papers'. Read each abstract; put Y or N in 'Keep?'.",
    "2. For kept core papers (section 4), read the full paper and fill the grey columns: XAI method, Unlearning target, Dataset, Model, Evaluation, Main finding.",
    "   These columns are exactly Table 1 of the Review.",
    "3. Status in red = preprint. Prefer the peer-reviewed version when one exists; check Google Scholar for a later conference version.",
    "4. Citations come from OpenAlex and are empty for papers found only through arXiv.",
    "5. 'All candidates' lists everything collected, in case a section needs more papers.",
    "",
    "Caution: metadata comes from automated databases. Check the venue, year and authors of every paper before it goes into the reference list.",
]:
    ws4.append([line])
ws4.column_dimensions["A"].width = 140
wb.move_sheet("How to use", offset=-3)
out = "/Users/saifraza/Downloads/explainable-machine-unlearning/XAI_MU_literature.xlsx"
wb.save(out)
print("saved", out, len(rows), "selected;", Counter(r[6] for r in rows))
