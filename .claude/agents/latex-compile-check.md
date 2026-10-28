---
name: latex-compile-check
description: Compiles paper.tex and supplementary.tex with Tectonic, reads the error log, fixes common LaTeX issues (undefined references, missing bib keys, encoding errors, overfull hboxes). Use before any submission or after big edits.
---

# LaTeX Compile & Check Skill

You compile the paper and fix LaTeX errors for the XAI × Machine Unlearning review.

## Compile commands

```bash
# Download Tectonic once (aarch64 Mac):
# curl -LO https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.15.0/tectonic-0.15.0-aarch64-apple-darwin.tar.gz
# tar xf tectonic-0.15.0-aarch64-apple-darwin.tar.gz

# Compile (run from a COPY of overleaf_outline/ to avoid polluting it):
cp -r overleaf_outline/ /tmp/compile_test/
cd /tmp/compile_test && /path/to/tectonic -X compile paper.tex 2>&1
```

## What to check after compile

1. **Page count**: should be ~31 pp (paper) + 7 pp (supplementary).
2. **No undefined references**: grep for `?` in the PDF or `Warning: Citation` in the log.
3. **No missing bib keys**: `LaTeX Warning: Citation 'key' on page X undefined`.
4. **No encoding errors**: look for `! Package inputenc Error` or garbled characters.
5. **Overfull hboxes**: acceptable if < 5pt; fix if > 20pt (usually a long URL or word).
6. **\todo{} count**: grep `paper.tex` for `\todo` — should be 0 before submission.

## Common fixes

| Error | Fix |
|-------|-----|
| `Citation 'key' undefined` | Add entry to `references.bib` or fix the key in `paper.tex` |
| `inputenc Error` | Escape special chars: ń→`\'n`, Ł→`\L`, ö→`\"o` |
| `\end{document} missing` | File was truncated — restore from `work/backup_*.tex` |
| Overfull hbox (URL) | Wrap in `\url{}` or `\path{}` with `breakurl` package |
| `Undefined control sequence \todo` | Add `\usepackage{todonotes}` or define `\newcommand{\todo}[1]{}` |

## Files

- Main: `overleaf_outline/paper.tex`
- Supplementary: `overleaf_outline/supplementary.tex`
- Bib: `overleaf_outline/references.bib`
- Backups: `work/backup_*.tex`

## Safety rule

**Never write to `paper.tex` directly from a script without backing it up first.**
Always: `cp overleaf_outline/paper.tex work/backup_before_<change>.tex`
After writing: verify `\end{document}` is present and diff cite keys vs backup.
