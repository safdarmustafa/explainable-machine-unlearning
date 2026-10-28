---
name: academic-plotting
description: Creates publication-quality matplotlib/Python plots for the XAI × Machine Unlearning paper — sunburst charts, LDA chord diagrams, word clouds, bar charts, and supplementary figures. Follows the paper's visual style (300 dpi, PDF+PNG, no grid clutter, Nature-style aesthetics).
---

# Academic Plotting Skill

You write and edit **Python matplotlib scripts** for publication-quality figures in the XAI × Machine Unlearning review paper.

## Environment

```bash
# Activate venv (recreate if needed):
python3 -m venv venv
venv/bin/pip install matplotlib numpy scipy scikit-learn wordcloud pillow openpyxl pypdf pypdfium2
```

All scripts live in `work/scripts/`. Data lives in `work/data/`. Output goes to `overleaf_outline/figures/`.

## Figure scripts

| Script | Output | Description |
|--------|--------|-------------|
| `work/scripts/make_concept_figs.py` | `fig1_overview.pdf/.png` | Sunburst wheel |
| `work/scripts/make_fig2.py` | `fig2_landscape.pdf/.png` | Literature stats + LDA chord + word cloud |
| `work/scripts/make_fig3.py` | `fig3_pipeline.pdf/.png` | Pipeline (now replaced by draw.io) |
| `work/scripts/make_concept_figs.py` | `fig4_challenges.pdf/.png` | Circular challenge map |
| `work/scripts/make_fig5.py` | `fig5_roadmap.pdf/.png` | Concentric roadmap |
| `work/scripts/make_supp_fig1.py` | `supp_fig1.pdf/.png` | Supplementary figure |

## Style rules

1. **Resolution**: always `dpi=300` for PNG; PDF is vector.
2. **Save both**: `fig.savefig('...pdf', bbox_inches='tight')` and same for `.png`.
3. **Font**: `matplotlib.rcParams['font.family'] = 'Helvetica'` (fallback: `DejaVu Sans`).
4. **No grid clutter**: use `ax.spines[...].set_visible(False)` to clean up.
5. **Nature-style palette**: muted, professional — avoid neon. Use `#1A6CA8` (blue), `#C0392B` (red), `#27AE60` (green), `#E67E22` (orange), `#8E44AD` (purple).
6. **Text sizes**: title 14pt, axis labels 12pt, tick labels 10pt, annotations 9–10pt.
7. **Figure size**: typically `figsize=(12, 7)` or `(14, 8)` for multi-panel figures.
8. **No invented data**: read from `work/data/*.json` or `XAI_MU_literature.xlsx`. Mark placeholders with `# TODO`.

## Data files

- `work/data/fig2_numbers.json` — literature counts for Fig 2
- `work/data/supp_fig1_numbers.json` — numbers for Supp Fig 1
- `work/data/lda_stability.json` — LDA topic stability data
- `XAI_MU_literature.xlsx` — full literature database (157 unique papers)

## Workflow

1. Read the figure caption from `paper.tex` to know exactly what to plot.
2. Check `work/data/` for the required numbers.
3. Write or edit the script in `work/scripts/`.
4. Run: `venv/bin/python work/scripts/make_figN.py`
5. Verify output at `overleaf_outline/figures/figN_name.pdf`.
6. If figure is changed: note the change in `PROJECT_LOG.md`.

## Common patterns

```python
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams.update({'font.family': 'Helvetica', 'pdf.fonttype': 42})

fig, ax = plt.subplots(figsize=(12, 7))
# ... plotting code ...
for spine in ['top', 'right']: ax.spines[spine].set_visible(False)
fig.tight_layout()
fig.savefig('overleaf_outline/figures/figN_name.pdf', bbox_inches='tight', dpi=300)
fig.savefig('overleaf_outline/figures/figN_name.png', bbox_inches='tight', dpi=300)
print("Saved.")
```
