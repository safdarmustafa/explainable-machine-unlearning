import re, json, os
S = os.path.dirname(os.path.abspath(__file__))
D = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline"
man = open(f"{D}/references.bib").read()
col = open(f"{D}/references_collected.bib").read()

def entries(t):
    return re.findall(r"(@\w+\{([^,]+),.*?\n\}\n)", t, re.S)

def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())

def title(e):
    return norm(re.search(r"title\s*=\s*\{(.*?)\},\n", e, re.S).group(1))

mtitles = {title(e): k for e, k in entries(man)}
fix = {
    "2025unlearning": ("sun2025unlearning", "Sun, Guangzhi and Manakul, Potsawee and Zhan, Xiao and Gales, Mark",
                       "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing"),
    "2025r": ("yoon2025rtofu", "Yoon, Sangyeon and Jeung, Wonje and No, Albert", None),
    "ucki2024adversarial": ("lucki2024adversarial",
                            r"{\L}ucki, Jakub and Wei, Boyi and Huang, Yangsibo and Henderson, Peter and Tram{\`e}r, Florian and Rando, Javier",
                            "Transactions on Machine Learning Research"),
}
out, alias = [], {}
for e, k in entries(col):
    if title(e) in mtitles:
        alias[k] = mtitles[title(e)]
        continue
    if k == "shi2024muse":
        alias[k] = "shi2025muse"
        continue
    if k in fix:
        nk, au, ven = fix[k]
        alias[k] = nk
        e = e.replace("{" + k + ",", "{" + nk + ",", 1)
        e = re.sub(r"author = \{.*?\},\n", lambda m: "author = {" + au + "},\n", e, count=1)
        if ven:
            e = re.sub(r"journal = \{.*?\},\n", lambda m: "journal = {" + ven + "},\n", e, count=1)
    out.append(e)
open(f"{D}/references_collected.bib", "w").write(
    "% Auto-generated from the literature spreadsheet (OpenAlex/arXiv metadata).\n"
    "% VERIFY every entry (authors, venue, year) before submission.\n"
    "% Entries duplicated in references.bib were removed.\n\n" + "\n".join(out))
json.dump(alias, open(f"{S}/alias.json", "w"), indent=0)
print(len(out), "kept; aliases:", alias)
