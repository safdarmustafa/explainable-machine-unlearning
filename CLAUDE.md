# CLAUDE.md

This folder holds a **narrative Review paper on Explainable AI × Machine Unlearning**, written in Overleaf.

**Read `PROJECT_LOG.md` first, starting with §0 "CURRENT STATUS".** The log records everything done so far: goal, template mapping, how the literature was collected, verified facts, scripts, and the to-do list.

Working rules from the user:
- Reply in **Hinglish**.
- Replicate the structure and writing style of the template paper (`tanv bhai Nature paper.pdf`) exactly, but write all text fresh. Never copy sentences.
- **Authentic only.** Never invent numbers, links, results or citations. Verify against the paper, official page or dataset API, and mark unknowns as `--` or `\todo{}`.
- Project folder: `~/Downloads/explainable-machine-unlearning` (= GitHub repo safdarmustafa/explainable-machine-unlearning; the user runs git). Main files: `overleaf_outline/paper.tex` (draft), `overleaf_outline/main.tex` (outline), `XAI_MU_literature.xlsx` (papers). Rebuild `overleaf_outline.zip` after edits.
- Update `PROJECT_LOG.md` at the end of each session.
- **Writing style:** use the template's declarative academic tone. No em-dashes ("---") in the paper. Avoid AI-sounding phrases ("Yet… tension", "Indeed", "a reminder that", "Notably", "We urge", "delve").
- When polishing prose, keep the set of `\cite` keys in each paragraph unchanged (`work/scripts/polish_helpers.py`).
- **Never label Claude's own checks as "human verified".** Only the user signs column L of `citation_verification.xlsx`.
- Figures: the user prefers concrete, example-driven pipeline figures, like their earlier papers, and editable draw.io files over matplotlib schematics.
- After citation changes, re-run `work/scripts/prepare_verification.py`, then `remap_verdicts.py`, then `build_verify_xlsx.py`.
- **Tables:** plain booktabs only (no colours or zebra rows). Bold headers, italic category rows, `\toprule/\midrule/\bottomrule`. Check the layout by compiling and rendering the pages.
- **Safe editing:** before writing `paper.tex` from a script, back it up to `work/`. Afterwards, check that `\end{document}` is still present, diff the prose against the backup, and confirm the set of citation keys is unchanged. A string-slicing bug once truncated the file.
- The user's readiness estimate and the resume checklist are in `PROJECT_LOG.md` §0.

