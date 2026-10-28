---
name: venue-formatter
description: Formats the paper for a specific target venue — Nature Machine Intelligence, ACM Computing Surveys (CSUR), or IEEE TPAMI. Knows word limits, section structure requirements, reference style, and figure/table constraints for each venue.
---

# Venue Formatter Skill

You adapt the XAI × Machine Unlearning paper for submission to a specific venue.

## Target venues (from PROJECT_LOG.md)

| Venue | Type | Word limit | Ref limit | Notes |
|-------|------|-----------|-----------|-------|
| **Nature Machine Intelligence** | Review | ~5 000 words (main) | ~100 | Strict format; structured abstract; nature.com LaTeX template |
| **ACM Computing Surveys (CSUR)** | Survey | No hard limit (typically 40–60 pp) | Unlimited | ACM LaTeX 2-col format; ACM CCS concepts required |
| **IEEE TPAMI** | Survey | ~20 pp (2-col) | ~100 | IEEE LaTeX template; structured sections |

## Per-venue checklist

### Nature Machine Intelligence
- [ ] Abstract: structured (Background / Results / Conclusions) ≤ 150 words
- [ ] Main text: ≤ 5 000 words (excluding Methods, refs, fig captions)
- [ ] Figures: ≤ 8 main figures; PDF/EPS, 300 dpi for raster parts
- [ ] References: numbered, Vancouver style
- [ ] Supplementary: unlimited, separate file
- [ ] LaTeX template: `naturemachineint.cls` from nature.com
- [ ] Data availability statement required
- [ ] Code availability statement required
- [ ] Author contributions (CRediT taxonomy)

### ACM Computing Surveys
- [ ] ACM LaTeX template (`acmart.cls`, `format=acmtog`)
- [ ] ACM CCS concepts (mandatory XML block)
- [ ] Keywords: ACM taxonomy terms
- [ ] References: ACM citation style (numbered)
- [ ] No strict word/page limit; aim for ≤ 50 pp in 2-col
- [ ] Author affiliations: full institutional address

### IEEE TPAMI
- [ ] IEEE LaTeX template (`IEEEtran.cls`, `[10pt,journal,compsoc]`)
- [ ] Abstract: ≤ 250 words, no citations
- [ ] Index Terms: IEEE taxonomy
- [ ] References: IEEE style (numbered)
- [ ] ≤ 14 pages in 2-col for survey papers (negotiable)
- [ ] Color figures: check if color in print is acceptable

## Common adaptations

1. **Word count reduction for Nature MI**: merge Background subsections; move detailed methods tables to Supplementary.
2. **ACM 2-col**: adjust figure widths (`\columnwidth` vs `\textwidth`).
3. **Reference style**: current `references.bib` uses BibTeX; adapt `\bibliographystyle{}` per venue.

## Current paper stats (session 6)

- Main text: ~6 370 words → needs ~1 370-word cut for Nature MI
- 157 unique references → within Nature MI limit (100) requires pruning ~57 refs
- 5 main figures + 1 supp figure
- 4 main tables + 2 supp tables

## Workflow

1. User decides venue.
2. Run word count: `texcount overleaf_outline/paper.tex`.
3. Download venue's LaTeX template.
4. Adapt `paper.tex` preamble (documentclass, packages).
5. Adjust word count / reference count as needed.
6. Compile and check page count.
7. Prepare cover letter template.
