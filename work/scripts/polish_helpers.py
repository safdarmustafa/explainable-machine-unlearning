import re
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/paper.tex"
def cites(t): return sorted(set(re.findall(r"\\cite\{[^}]+\}", t)))
def repl_para(s, anchor, new):
    """Replace the blank-line-delimited paragraph containing `anchor` with `new` (citations must match)."""
    k = s.index(anchor)
    a = s.rfind("\n\n", 0, k) + 2
    b = s.find("\n\n", k)
    old = s[a:b]
    assert s.count(anchor) == 1, anchor
    assert cites(old) == cites(new), (anchor, set(cites(old)) ^ set(cites(new)))
    return s[:a] + new.strip("\n") + s[b:]
