"""Supplementary Table 2: every literature search exactly as run (read from collect.py and collect_arxiv.py)."""
import ast, re
P = "/Users/saifraza/Downloads/explainable-machine-unlearning"
def lists(fn):
    tree = ast.parse(open(f"{P}/work/scripts/{fn}").read()); env = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("UNL", "QUERIES", "CORE"):
            env[node.targets[0].id] = eval(compile(ast.Expression(node.value), fn, "eval"), {}, env)
    return env
oa = lists("collect.py"); ax = lists("collect_arxiv.py")
UNL = oa["UNL"]
def tex(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}")]:
        t = t.replace(a, b)
    return t.replace('"', "''").replace("''", "``", 0)
def q(t):  # straight quotes -> typewriter
    return r"\texttt{" + tex(t).replace("''", '"') + "}"
rows = []
for i, (tag, query, pages, sort) in enumerate(oa["QUERIES"], 1):
    shown = query.replace(UNL, "U") if UNL in query else query
    rows.append(f"O{i} & {q(shown)} & {50*pages} & {'relevance' if 'relevance' in sort else 'citations'} \\\\")
for i, (tag, query) in enumerate(ax["CORE"], 1):
    rows.append(f"A{i} & {q(query)} & 100 & relevance \\\\")
out = r"""{\scriptsize
\renewcommand{\arraystretch}{1.12}
\setlength{\tabcolsep}{3pt}
\begin{longtable}{l >{\raggedright\arraybackslash}p{12.2cm} c l}
\caption{\textbf{Literature searches, reproduced exactly as run on 13 October 2026.}
O1--O""" + str(len(oa["QUERIES"])) + r""", OpenAlex searches of titles and abstracts (\texttt{title\_and\_abstract.search}); A1--A""" + str(len(ax["CORE"])) + r""", arXiv API searches of abstracts (\texttt{abs:}).
In the OpenAlex queries, U denotes the unlearning term set """ + q(UNL) + r""". Max., maximum number of records retrieved per query (OpenAlex pages of 50 records; arXiv results); Sort, order in which records were retrieved.
In addition, 87 foundational papers were retrieved from OpenAlex and 34 papers from arXiv by exact-title search.}\label{tab:queries}\\
\toprule
\textbf{ID} & \textbf{Query} & \textbf{Max.} & \textbf{Sort} \\
\midrule
\endfirsthead
\toprule
\textbf{ID} & \textbf{Query} & \textbf{Max.} & \textbf{Sort} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""" + "\n".join(rows) + "\n\\end{longtable}\n}\n"
open(f"{P}/overleaf_outline/supp_table2.tex", "w").write(out)
print(len(oa["QUERIES"]), len(ax["CORE"]), "U uses:", sum(1 for _, qq, _, _ in oa["QUERIES"] if UNL in qq))
