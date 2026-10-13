# Explainable Machine Unlearning: a narrative Review

LaTeX source, figures, and literature/verification data for a narrative Review on
**explainable and interpretable AI for machine unlearning**: characterizing, guiding and verifying forgetting.

> Status: draft under internal review (not yet submitted). Please do not redistribute.

## Repository layout
| Path | Contents |
|---|---|
| `overleaf_outline/paper.tex` | Main manuscript (set as main document in Overleaf) |
| `overleaf_outline/supplementary.tex` | Supplementary information |
| `overleaf_outline/references*.bib` | Bibliography |
| `overleaf_outline/figures/` | Figures 1–5 and Supplementary Fig. 1 (PDF/PNG); `fig3_pipeline.drawio` is editable |
| `XAI_MU_literature.xlsx` | Literature collection (1,859 candidates; 208 selected papers) |
| `citation_verification.xlsx` | Sentence-level citation verification sheet |
| `work/scripts/` | Python scripts for literature collection, figures and citation verification |
| `work/data/`, `work/verify/` | Collected metadata and verification records |
| `PROJECT_LOG.md` | Full project log (status, decisions, verified facts) |

## Build
Compile `overleaf_outline/paper.tex` with pdfLaTeX + BibTeX (Overleaf), or locally with
`tectonic -X compile paper.tex` inside `overleaf_outline/`.

Third-party PDFs used during the review are intentionally **not** included in this repository.
