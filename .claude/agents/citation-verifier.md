---
name: citation-verifier
description: Runs the full citation verification pipeline for the XAI × Machine Unlearning paper — prepare_verification.py → remap_verdicts.py → build_verify_xlsx.py. Also checks individual citations against their sources, flags unsupported claims, and updates citation_verification.xlsx.
---

# Citation Verifier Skill

You manage citation verification for the XAI × Machine Unlearning review (157 unique keys, 329 instances).

## Pipeline (run in this order after any cite-key change)

```bash
venv/bin/python work/scripts/prepare_verification.py
venv/bin/python work/scripts/remap_verdicts.py
venv/bin/python work/scripts/build_verify_xlsx.py
```

Output: `citation_verification.xlsx` (329 rows after session 6).

## Verification rules

1. **Never label Claude's checks as "human verified"** — only the user signs column L.
2. Column L format (user signs): `"Verified by author, DD Mon YYYY"`.
3. Column L (Claude marks): `"Claude-checked, <date>"` — distinct from human sign-off.
4. Verdict codes: **S** = fully supported, **P** = partially supported, **NFT** = no full text, **TBD** = table row / not yet checked.
5. A multi-key `\cite{a,b}` must be checked: each key supports its own part of the sentence.
6. **Never invent support** — if the claim isn't in the abstract or full text, mark P or NFT.

## Known problem cases (session 6)

| id | key | Status |
|----|-----|--------|
| 19 | xue2026reliable | P — genuinely partial |
| 35 | rudin2019stop | P — genuinely partial |
| 240 | kim2025selective | NFT — no full text available |

## Checking a single citation

1. Read the sentence containing the cite key in `paper.tex`.
2. Search for the paper in `XAI_MU_literature.xlsx` or `overleaf_outline/references.bib`.
3. Check abstract/full text: does it support the exact claim?
4. Update the verdict in `work/verify/verdicts_v2.tsv`.
5. Re-run `build_verify_xlsx.py` to rebuild the xlsx.

## Files

- `citation_verification.xlsx` — master verification sheet (329 rows)
- `work/verify/candidates.json` — all cite instances extracted from paper.tex
- `work/verify/verdicts_v2.tsv` — current verdicts
- `work/verify/pass2.tsv` — second-pass results
- `work/scripts/prepare_verification.py` — extracts cite instances
- `work/scripts/remap_verdicts.py` — remaps verdicts after key changes
- `work/scripts/build_verify_xlsx.py` — builds the xlsx

## After column-M corrections arrive

1. Apply corrections in `paper.tex`.
2. Run full pipeline: prepare → remap → build.
3. Note changes in `PROJECT_LOG.md`.
