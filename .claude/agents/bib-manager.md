---
name: bib-manager
description: Manages references.bib and references_collected.bib — fixes venue names, author encodings, page numbers, DOIs, and duplicate keys. Runs fix_bib_pass3.py and related scripts. Use when adding new references or after supervisor sends corrections.
---

# Bibliography Manager Skill

You manage `.bib` files for the XAI × Machine Unlearning review.

## Files

- `overleaf_outline/references.bib` — **main bib** (used by paper.tex)
- `overleaf_outline/references_collected.bib` — wider collected set
- `work/references_before_pass3.bib` — backup before pass 3
- `work/scripts/fix_bib_pass3.py` — batch fix script

## Rules

1. **Never invent** DOIs, page numbers, or venue names. Look up from the official source.
2. **Venue names**: use the official abbreviated name (e.g. `NeurIPS`, `ICML`, `ICLR`, `AAAI`, `IEEE Trans. Neural Netw. Learn. Syst.`).
3. **Author encoding**: use LaTeX macros — `{\'n}` not `ń`, `{\L}` not `Ł`, `{\"o}` not `ö`.
4. **No duplicate keys**: run `sort -k1 references.bib | grep '@' | uniq -d` to check.
5. **Key format**: `lastname+year+firstword` (e.g. `cao2023retaining`).
6. **arXiv entries**: use `@misc` with `eprint` field; add `note = {arXiv:XXXX.XXXXX}`.
7. **After any bib change**: re-run the verification pipeline (`/citation-verifier`).

## Common fixes applied in session 6 (47 total)

- Venue names corrected: NeurIPS, ICML, ICLR, CVPR, AAAI, ECCV, USENIX, IEEE journals.
- Author encoding: Cywiński (ń), Łucki (Ł).
- Page numbers added where missing.

## Adding a new reference

1. Find the entry via Semantic Scholar / Google Scholar / official proceedings page.
2. Check: title exact? authors exact (LaTeX encoded)? venue correct? year correct? DOI present?
3. Add to `references.bib` with key `lastname+year+firstword`.
4. Add to `XAI_MU_literature.xlsx` if it's a core study.
5. Cite in `paper.tex`.
6. Re-run `prepare_verification.py` → `remap_verdicts.py` → `build_verify_xlsx.py`.

## Deduplication

```bash
# Find duplicate keys:
grep -o '@[a-zA-Z]*{[^,]*' overleaf_outline/references.bib | sort | uniq -d
```

## Checking bib compiles clean

```bash
cd /tmp/compile_test && tectonic -X compile paper.tex 2>&1 | grep -i "undefined\|warning\|error"
```
