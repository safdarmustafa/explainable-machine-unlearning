# Project log: narrative Review on Explainable AI × Machine Unlearning

Last updated: **14 October 2026** (end of session 3b; the user resumes tomorrow)
Owner: the user (PhD student; supervisor wrote the original outline). Replies to the user are in **Hinglish**.

---

## 0. CURRENT STATUS (read this first): 14 Oct 2026, end of day

**The draft is complete apart from the user's tasks below.** Estimated readiness: **~85–90%**. The content is done; human citation sign-off, the Fig. 3 export, the back matter, the supervisor's review and venue formatting remain.

**RESUME HERE (next session):**
1. Ask the user what they finished: sheet signing, Fig. 3 draw.io export, back matter.
2. If `citation_verification.xlsx` column M has corrections, apply them in `paper.tex`. Then re-run `prepare_verification.py` → `remap_verdicts.py` (only if ids shift) → `build_verify_xlsx.py`.
3. If a new `figures/fig3_pipeline.pdf` arrives, look at it and update the Fig. 3 caption to match.
4. Recompile (Tectonic), rebuild `overleaf_outline.zip`, update this log.

| Part | Status |
|---|---|
| Text | All sections written and polished in the template's tone; ~6,370 words of main text. No em-dashes. Structure mirrors the template exactly (see §3). |
| Citations | 158 unique, all resolve. 325 citation instances: Claude 2nd pass gives **312 OK, 13 ⚠** (`citation_verification.xlsx`). **0 human-verified so far** (column L is the user's to sign). |
| Bibliography | Checked against Crossref/arXiv (`work/verify/bib_check.tsv`). Non-ASCII characters escaped. |
| Tables 1–4 | Filled and verified from the full papers. **Plain booktabs style since 14 Oct** (no colours; bold header, italic category rows, `\toprule/\midrule/\bottomrule`). Table 4 has panels **a** TOFU and **b** WMDP. |
| Fig. 1 | Sunburst wheel (`make_concept_figs.py`). Done. |
| Fig. 2 | Literature statistics, LDA chord diagram, word cloud, terms, phrases (`make_fig2.py`). Approved by the user. |
| Fig. 3 | **Pending: user edits `fig3_pipeline.drawio`** (draw.io, in the user's reference-pipeline style with real TOFU samples) and exports it to `figures/fig3_pipeline.pdf`. The matplotlib PDF currently in the paper is a placeholder. Recheck the Fig. 3 caption after export. |
| Fig. 4 | Circular challenge map (`make_concept_figs.py`). Done. |
| Fig. 5 | **New backbone figure** (`make_fig5.py`): an evidence roadmap/staircase. Steps are behavioural → explanation shift → representation → recovery → reference & formal, with an "Auditable unlearning" top step and a cross-cutting band. Every label is taken from the Future-challenges text. It sits in the evidence-fusion run-in; a `\FloatBarrier` before the Conclusion keeps it in the section. |
| Supplementary | `supplementary.tex` with Supp. Fig. 1 (`make_supp_fig1.py`). |
| Compile | Clean (Tectonic). Preview: `work/paper_preview.pdf`. |

**User's remaining tasks**
1. Sign `citation_verification.xlsx`: filter column J for the 13 ⚠ rows first, then the rest; initials and date go in column L, corrections in column M.
2. Finish Fig. 3 in draw.io and export the PDF.
3. Back matter in `paper.tex`: author names and affiliations (placeholders "Author One/Two/Three"), corresponding author and email, author contributions (`\todo`), supplementary link (`\todo`).
4. Send `work/paper_preview.pdf` and the xlsx to the supervisor. Decide the venue (Nature MI / ACM CSUR / TPAMI) and confirm the depth of the methods coverage.

**Claude's next tasks (when asked)**
- Apply the user's column-M corrections.
- Update the Fig. 3 caption to match the final draw.io figure.
- Draw.io versions of Figs 1, 4 and 5, if wanted.
- Revisions after supervisor feedback; venue formatting.

**The 13 ⚠ rows:**
- 7 rows checked from the abstract only (kim2025selective ×2, balan2025towards, murugan2026patient, meng2022active ×2, sehgal2026forgetting).
- 2 derived Table 3 cells (forget acc = 100 − UA).
- 1 row where "explanation drift" is our projection (cassano2025saemnesia).
- 2 legal-clause rows that contain our own argument (feretzakis2025gdpr, zhang2024right).
- 1 row where yu2025forgetme's evidence comes from the poster version while the bib cites the EAAI journal version.

**Rules learned in sessions 2–3 (also in CLAUDE.md)**
- No em-dashes in the paper.
- Write in the template's declarative academic tone, and avoid AI-sounding phrases ("Yet… tension", "Indeed", "a reminder", "Notably", "We urge").
- Never label Claude's checks as "human verified".
- When editing prose, keep the set of `\cite` keys unchanged (`work/scripts/polish_helpers.py` asserts this).
- If `paper.tex` changes the number or order of citations, re-run `prepare_verification.py`, then remap verdicts (`remap_verdicts.py`), then `build_verify_xlsx.py`.

**Environment (temporary; recreate in a new session):**
- venv in the scratchpad: `python3 -m venv venv && venv/bin/pip install pypdf openpyxl matplotlib scikit-learn wordcloud pillow pypdfium2`.
- LaTeX: download the standalone Tectonic 0.15.0 (aarch64-apple-darwin) from GitHub releases and run `tectonic -X compile paper.tex` in a copy of `overleaf_outline/`.

---

## 1. Goal

The supervisor wrote an outline for a **systematic scoping review** on explainable/interpretable machine unlearning (`mul xai outline by sir.pdf`). The user wants to turn it into a **narrative review** that copies the **structure and writing style** of the Tanveer-group *Nature Mental Health* reviews, with all content about MU + XAI.

**Rules the user set (keep following them):**
- Replicate the structure exactly: sections, sub-sections, bold run-in headings and their nesting, paragraph flow, figure and table pattern.
- Copy the **storytelling and writing style**, never the sentences. All text must be original (plagiarism risk otherwise).
- **Everything must be authentic.** No invented numbers, links or claims. Cite only what a source supports, and mark gaps as `--` or `\todo{}`.
- The paper will be written in **Overleaf**.

---

## 2. Files in this folder

| Path | What it is |
|---|---|
| `mul xai outline by sir.pdf` | Supervisor's original outline (systematic scoping review, 15 sections, RQ table, PRISMA, appendices). 24 references. |
| `tanv bhai Nature paper.pdf` | **Primary template.** Lu, Cho et al., "Depression and anxiety characterization and detection with multimodal deep learning", *Nature Mental Health* (2026), doi:10.1038/s44220-026-00632-6. 156 refs. |
| `3486_2_merged_1773170778.pdf` | Submitted-manuscript version of the same depression paper (with line numbers). Not a separate paper. |
| `s44220-024-00237-x.pdf` | Secondary template. Tanveer et al., "Ensemble deep learning for Alzheimer's disease characterization and estimation", *Nature Mental Health* 2, 655–667 (2024). 99 refs. |
| `XAI_MU_literature.xlsx` | Literature spreadsheet: 208 selected papers + all 1,859 candidates. Sheets: How to use / Selected papers / Counts / All candidates. Empty note columns (XAI method, unlearning target, dataset, model, evaluation, main finding) = Table 1 columns. |
| `overleaf_outline/main.tex` | **New outline** in narrative format. Grey "Plan" boxes say which template element each part copies (`\showplanfalse` hides them). |
| `overleaf_outline/paper.tex` | **Full draft**, polished 14 Oct (~6,370 words main text, 158 citations, 4 figures, 4 tables). Set as main document in Overleaf. |
| `overleaf_outline/supplementary.tex` | Supplementary information (Supp. Fig. 1). Compile separately. |
| `overleaf_outline/figures/` | fig1_overview, fig2_landscape, fig3_pipeline (+ `.drawio`), fig4_challenges, supp_fig1 (PDF + PNG). |
| `fig3_pipeline.drawio` | Editable Fig. 3 for draw.io (copy of the one in `figures/`). |
| `citation_verification.xlsx` | One row per citation instance: sentence, evidence, Claude's 1st and 2nd passes, empty HUMAN VERIFIED column. |
| `papers/` | Cited PDFs (`level1_full_read`, `level2_check_line`, `level3_abstract_ok`) + `manifest.tsv`; `need_library_access.md` (all done). |
| `work/verify/` | `candidates.json`, `verdicts_v2.tsv`, `pass2.tsv`, `bib_check.tsv`, xlsx backups. `work/abstracts/` = abstracts for paywalled papers. |
| `overleaf_outline/references.bib` | Hand-checked entries: the supervisor's references + 5 dataset references for Table 2. |
| `overleaf_outline/references_collected.bib` | Auto-generated entries from OpenAlex/arXiv; cited ones checked against Crossref/arXiv on 13 Oct (fixes listed in Session 2b). |
| `overleaf_outline.zip` | Zip of `overleaf_outline/` for Overleaf upload (rebuild after edits: `zip -rq overleaf_outline.zip overleaf_outline`). |
| `work/scripts/` | Python scripts used today (see §5). |
| `work/data/candidates.json` | All 1,859 candidates with metadata and abstracts (field `id` = row id used in `selection.py`). |
| `work/data/keys.json` | Map candidate id → BibTeX key. `alias.json` = keys renamed/merged during bib cleanup. |
| `work/data/core_abstracts.txt` | Abstracts of the core + benchmark papers, grouped by lifecycle role, with BibTeX keys. The draft was written from these. |
| `work/template_text/` | Plain-text extractions of the template PDFs (`tanv.txt` = published depression paper, `p3486.txt` = manuscript, `s44220.txt` = Alzheimer's paper). |

---

## 3. Template structure (depression paper) and our mapping

The template has **4 figures and 4 tables, no boxes**. Its "Advantages and limitations" part is a **bullet list**, not a table.

| Template element | Our version (in `paper.tex`) |
|---|---|
| Abstract, 1 paragraph ~200 words | Same pattern, about MU + XAI |
| Introduction, **8 paragraphs**, no sub-headings: burden → existing tools → integrating heterogeneous info (RDoC) → dimensional framework → "This Review investigates…" → advances in AI → inadequacy of unimodal methods → "Figure 2 provides a statistical overview…" | burden of forgetting (GDPR, copyright, WMDP) → limits of exact/certified/approximate MU and output metrics → forgetting as multi-evidence → lifecycle view (Fig. 1) → "This Review investigates…" → advances in XAI → XAI entering unlearning; localization doubts → literature statistics (Fig. 2) |
| Fig. 1, panels a–e (modalities, embeddings, fusion, extractors, RCTs) | a targets, b explanation families, c intervention loci, d lifecycle roles, e evidence of forgetting |
| Fig. 2, panels a–e (articles/year, LDA chord diagram, word cloud, frequent terms, 2–3-word phrases) | Same panels, to be generated from the spreadsheet |
| **Data modalities** → Visual / Text / Audio / Signal | **Explanation modalities** → Attribution & saliency / Example- & influence-based / Concept-based / Representation & mechanistic |
| **Fundamentals of multimodal DL** → Overview / Advantages & limitations (bullets) → Fig. 3 | **Fundamentals of explainable MU** → Overview (D = D_r ∪ D_f, M_u, M_r, ΔE) / Advantages & limitations of unlearning mechanisms (6 bullets) → Fig. 3 pipeline |
| **MDL for depression & anxiety detection** → intro (explains Table 1 + evaluation abbreviations) → Depression detection (run-ins: Behavioral data…, Neuroimaging data…) → Anxiety detection → Integrated detection; Table 1 | **XAI for MU characterization and verification** → Explainability-guided unlearning (run-ins: Explainability for localizing unlearning targets; …for guiding unlearning interventions) → Explainability-based verification → Integrated explainability across the lifecycle; Table 1 |
| **Benchmark datasets** → 2 intro paragraphs → depression datasets / anxiety datasets / other datasets / performance results; Table 2 (8 columns), Tables 3–4 (performance) | Classification & vision / Language-model / Other (generative + multimodal) / Performance results; Table 2, Tables 3–4 |
| **Future challenges & directions** → intro + Fig. 4 → Data-related challenges (Large-scale benchmark datasets; Privacy, data silos…[nested: Federated learning…; Meta-learning…]; Diverse data modalities [nested: Molecular; Physiological; Neuroimaging]; Handling missing data; Dataset bias) → Model & integration challenges (Foundation models [nested: Text; Speech; Vision & multimodal]; Advanced feature fusion; Interpretability & explainability + 3 un-headed paragraphs: "Recent studies…", "Looking ahead…", "Last but not least…") | Evidence-related challenges (Standardized benchmarks; Privacy leakage, auditing silos… [nested: Privacy-preserving explanations; Black-box & third-party auditing]; Diverse evidence of forgetting [nested: Representation-level; Recovery & adversarial; Reference-model & formal]; Sequential & continual unlearning; Explanation faithfulness) → Model & integration challenges (Foundation models & scale [nested: LLMs; Diffusion & generative; Multimodal & compound AI]; Advanced evidence-fusion; Causal & mechanistic interpretability + same 3 paragraphs → human auditing, governance) |
| Conclusion, 3 paragraphs ("A major barrier is…", "We urge the prioritization of…") | Same 3-paragraph pattern |
| Back matter: Reporting summary, References, Author contributions, Competing interests, Additional information | Same |

**Adaptation agreed with the user (tell the supervisor):** the supervisor's evidence-assurance framework and six lifecycle roles have no slot in the template. To keep exactly 4 tables, the evidence layers are written into the verification subsection and the challenges run-ins, and the six roles are covered inside the three core subsections. Medical-only elements were replaced: RCT panel → evidence of forgetting; clinical translation → governance and human auditing; "Assessment tool(s)" → "Assessment metric(s)".

**Target journal:** not *Nature Mental Health*. ML venues such as *Nature Machine Intelligence*, *ACM Computing Surveys* or *IEEE TPAMI*. The supervisor decides.

---

## 4. How the literature was collected (13 Oct 2026)

Funnel: **1,859 unique candidates → 598 flagged (unlearning + XAI term) → 208 selected → 153 cited in the draft.**

1. **OpenAlex** (`work/scripts/collect.py`): ~30 boolean topic searches on title+abstract, one per outline section (e.g. unlearning AND attribution/saliency; AND sparse autoencoder/mechanistic/circuit; AND verification/audit; AND relearning/recovery; benchmarks; LLM/diffusion/graph/federated/recommender/multimodal; governance). Plus ~85 exact-title lookups of foundation papers (LIME, SHAP, Grad-CAM, SISA, TOFU, …).
2. **OpenAlex retry + citation snowballing** (`collect2.py`): **failed with HTTP 429 (rate limit)**. Snowballing from seed papers was NOT done. Gap: check Google Scholar "Cited by" for the seeds (Vidal 2025, SAeUron, SEUF, Lee 2025 localization, Cheng 2026 circuits, Guo 2024 mechanistic, Xue 2026 survey).
3. **arXiv API** (`collect_arxiv.py`): 26 targeted searches (abs:unlearning AND explainab*/interpretab*/attribution/saliency/influence function/localization/sparse autoencoder/mechanistic/circuit/probing/residual knowledge/mixture-of-experts/verification/auditing/relearning/recovery/counterfactual) + title lookups of papers missing from OpenAlex. Not found on arXiv (add by hand if needed): *Privacy Risks of Explaining ML Models*, *Jogging the Memory of Unlearned LLMs*, *Machine Unlearning Doesn't Do What You Think*, *Towards Monosemanticity*.
4. **Screening**: `screen.py` flags MU + XAI terms; then all 598 flagged titles were read by hand and off-topic ones dropped (psychology/organizational "unlearning", neuroscience circuits, etc.). Final selection with section/role labels is in `selection.py`.
5. Not searched directly: Google Scholar, Scopus, IEEE Xplore (no free scripted access). DBLP blocks scripts. Semantic Scholar API was rate-limited.

**Selected 208 by section:** core XAI×MU 117 (stress-test 20, SAE/concept guide 18, localize 15, verify/audit 15, diagnose 13, attribution/saliency guide 12, mechanistic/integrated 10, influence guide 6, MU→XAI 5, monitor 3) · fundamentals 34 · models & settings 21 · benchmarks 14 · privacy/security/governance 12 · surveys 10.
**Quality:** 115 peer-reviewed (95 with a venue + 20 "accepted" per arXiv comment), 93 preprints (red in the spreadsheet).
**Real numbers used in the Introduction / Fig. 2 text:** ML-unlearning papers in the collection = 34 (2020) → 428 (2025) → 538 (2026 so far); 95 of the 117 core studies are from 2025–2026.

**How the template authors collected papers:** neither template paper states a database, keywords or date range. The depression paper says only "literature review/collection" by 6–7 authors (Author contributions) and shows Fig. 2 from "articles published in peer-reviewed journals". Our process is documented and more transparent. In the paper, add just one line in the Fig. 2 caption, e.g. *"Literature was collected from OpenAlex and arXiv on 13 October 2026."* Don't add a methods section (it would read like a systematic review). Keep the spreadsheet as a supplementary file.

---

## 5. Scripts (`work/scripts/`)

Each script reads/writes files **in its own directory**. To rerun, copy `work/data/*.json` next to the scripts, create a venv (`python3 -m venv venv && venv/bin/pip install pypdf openpyxl`), and run with `venv/bin/python -I`.

| Script | Purpose |
|---|---|
| `collect.py` | OpenAlex topic searches + title lookups → `candidates.json` |
| `collect2.py` | Retry lookups + snowballing (hit rate limit) |
| `collect_arxiv.py` | arXiv searches + title lookups, merged into `candidates.json` |
| `screen.py` | Adds `mu` / `xai` relevance flags |
| `selection.py` | Hand-curated `SEL` dict: candidate id → (paper section, role) |
| `build_xlsx.py` | Builds `XAI_MU_literature.xlsx` (writes to the project folder) |
| `make_bib.py` | Generates `references_collected.bib` + `keys.json` |
| `fixbib.py` | Fixes bad keys, removes duplicates of `references.bib`, writes `alias.json` |
| `grep_html.py` | Searches downloaded arXiv HTML full texts (used to verify Table 2 numbers) |

---

## 6. Table 2 (datasets): verified facts

Same 8 columns as the template: Category | Database | Development year | Number of samples | Modals | Assessment metric(s) | Database link | Reference. Every value was checked on 13 Oct 2026 against the original paper, the official page or the Hugging Face datasets API, and every link returned HTTP 200.

| Dataset | Year | Samples (source) | Link |
|---|---|---|---|
| CIFAR-10 / CIFAR-100 | 2009 | 60,000 images; 10 / 100 classes (official page) | cs.toronto.edu/~kriz/cifar.html |
| CelebA | 2015 | 202,599 images; 10,177 identities; 40 attributes (official page) | mmlab.ie.cuhk.edu.hk/projects/CelebA.html |
| TOFU | 2024 | 200 profiles; 4,000 QA (paper + HF `full`=4000) | huggingface.co/datasets/locuslab/TOFU |
| MUSE | 2024 | News + Harry Potter books corpora; six properties (paper) | muse-bench.github.io |
| WMDP | 2024 | 3,668 MCQs: bio 1,273, chem 408, cyber 1,987 (HF) | wmdp.ai |
| RWKU | 2024 | 200 targets; 3-level forget probes, 4 MIA, 9 adversarial probes (paper) | rwku-bench.github.io |
| R-TOFU | 2025 | 4,000 fictitious + 4,000 real-author questions with CoT (paper) | arxiv.org/abs/2505.15214 (HF `sangyon/R-TOFU` provenance unconfirmed) |
| I2P | 2022 | 4,703 prompts (paper + HF) | huggingface.co/datasets/AIML-TUDA/i2p |
| UnlearnCanvas | 2024 | 60 styles × 20 object classes; 20 seed images/class; 7 metrics (paper) | unlearn-canvas.netlify.app |
| EMMA | 2025 | 206 concept categories, 5 domains, 13 metrics (paper) | github.com/lobsterlulu/EMMA |
| LU-500 | 2026 | ~10,000 text–logo pairs (paper) | arxiv.org/abs/2607.24101; HF `weizhihao1/LU-500` is NOT by the paper's authors, so not used |
| UnLOK-VQA | 2025 | 500 human-verified samples (paper) | github.com/Vaidehi99/UnLOK-VQA |
| MLLMU-Bench | 2024 | 653 profiles (500 fictitious, 153 celebrities); 20,754 questions; 1,153 images (paper) | huggingface.co/datasets/MLLMMU/MLLMU-Bench |
| CLEAR | 2024 | 200 authors; 4,000 text QA; 3,770 image–caption pairs (paper) | huggingface.co/datasets/therem/CLEAR |
| PRMU | 2026 | not reported (`--`) | github.com/2231122/PRMU |

Removed from Table 2: **MMUnlearner** (a method, not a dataset), **RUB** (data not released), **M-ErasureBench** (no public data; size unclear), **Waterbirds** (replaced by CelebA). All four are still discussed in the text.

---

## 7. Status and next steps (historical, session 1; see §0 for current status)

**Done:** outline (`main.tex`), full draft (`paper.tex`), spreadsheet, bibliography (217 keys, 0 missing citations, 0 duplicates), Table 2 verified. LaTeX was **not compiled locally** (no TeX installed). Compile in Overleaf with pdfLaTeX + BibTeX.

**To do (in priority order):**
1. **Tables 3–4 (performance)**: extract numbers from the full papers only (SalUn, Gao 2026, Habbati 2026 on CIFAR; Kim 2025, WAGLE, SEUF, Farrell 2024, CRISP, Łucki 2024 on TOFU/WMDP). Never estimate. Only two values are filled in: Kim 2025 forget quality 0.99 (TOFU 1%); Jang 2025 prompt attacks restore 57.3%.
2. **Fig. 2**: generate from the spreadsheet (articles/year, LDA chord diagram, word cloud, frequent terms, bigrams/trigrams), then replace the `\todo` in Introduction paragraph 8.
3. **Figs 1, 3, 4**: draw them (the legends are already written in `paper.tex`).
4. **Supplementary Fig. 1**: distribution of explanation families / model types / lifecycle roles.
5. Clear the 10 red `\todo{}` markers in `paper.tex`.
6. The user should read the ~50 core papers in full and check every claim (the draft was written from abstracts). Two claims were already softened because abstracts were truncated (SEUF router anchoring; scope of Guo 2024 robustness).
7. Verify every entry in `references_collected.bib`; prefer the peer-reviewed version over arXiv.
8. Fill the citation-snowballing gap (Google Scholar "Cited by" for the seed papers).
9. Confirm the switch from systematic to narrative review with the supervisor, and choose the target journal.

**Open question raised by a research mate:** "narrative review won't work because the Tanveer papers are medical." Answer given: a narrative review is a methodology, not a field. MU narrative-style surveys already exist (Nguyen et al. ACM TIST; Liu et al. Nature MI; Xue et al. ACM CSUR). Only the medical-specific parts needed adapting (done), and the journal must be an ML venue.

---

## Session 1 addendum: PDFs + citation verification (13 Oct 2026)

- `papers/`: 144/153 cited PDFs downloaded (level1_full_read 20, level2_check_line, level3_abstract_ok). `papers/need_library_access.md` lists 9 paywalled ones (5 IEEE) with exact save names. All 144 passed a title-match check.
- `work/verify/verdicts.tsv`: **all 304 citation instances checked** against full text (S = supported, P = partly, N = not supported, NFT = no full text yet, TBD = Table 3/4 placeholder). Scripts: `work/scripts/download_pdfs.py`, `prepare_verification.py`, `show_batch.py`, `grep_ft.py`.
- **Draft fixes: DONE (13 Oct, session 1b)**; backup of the earlier draft is in `work/paper_before_fixes.tex`. Fixed items were: #19 forgetting-as-properties sentence (attribute only the multi-evidence view to Xue); #35 Rudin: 'not a causal account' → 'can be unfaithful'; #52 and #284 Adebayo: drop 'baselines/layers/prompts/seeds' or add proper cites; #89 add zhang2024negative for instability; **#267 Tracer (deng2026your) is NOT black-box (uses weight footprints): fix the black-box sentence**; #282 'explanation drift' → 'may'.
- Restorable details confirmed by full text: SEUF router anchor loss (#39); Guo 2024 robust across input/output formats and resists relearning (#168).
- Table updates confirmed from papers: SEUF also uses RWKU; RWKU 13,131 forget / 11,379 neighbour probes; PRMU 1,080 public figures, 50,649 textual / 41,303 visual probes.
- Also done in session 1b: restored SEUF anchor-loss and Guo 2024 details; Table 1 SEUF row now 'WMDP, RWKU'; Table 2 RWKU and PRMU sizes filled from the papers; Fig. 2 caption now states 'Literature was collected from OpenAlex and arXiv on 13 October 2026'; zip rebuilt; all 153 citations resolve.
- `citation_verification.xlsx` (project root): all 304 citation instances with draft sentence, evidence passage, verdict, note, draft status and empty 'Your check' columns for the user. Built by `work/scripts/build_verify_xlsx.py`.
- **Next:** (1) user downloads the 9 PDFs listed in `papers/need_library_access.md` → re-run `prepare_verification.py`, check the 14 NFT instances (incl. Kim 2025's 0.99 in Table 4), rebuild the xlsx; (2) extract Tables 3–4 numbers from full PDFs (never estimate); (3) generate Fig. 2; (4) draw Figs 1, 3, 4; (5) clear remaining `\todo{}` markers in paper.tex.

---

## Session 2 (13 Oct 2026, evening)

- User downloaded 3 paywalled PDFs into `Paywalled pdfs/` (originals left there). Checked title pages, copied with the right names: `cao2015towards`, `arslan2026ultra`, `feretzakis2025gdpr`. Added them to `papers/manifest.tsv`; `need_library_access.md` now shows 6 remaining (kim2025selective, balan2025towards, murugan2026patient, wang2026exact, meng2022active, sehgal2026forgetting).
- **Verdict ids:** `verdicts.tsv` used the old 304-instance ids (from before the fixes). The draft now has 305 instances. New file `work/verify/verdicts_v2.tsv` (evidence text inline) was built by `work/scripts/remap_verdicts.py`, matching key + sentence against the backup `work/verify/citation_verification_backup_v1.xlsx`. Old file kept as `verdicts_v1_oldids.tsv`. `build_verify_xlsx.py` now reads `verdicts_v2.tsv`. **Use verdicts_v2 from now on.** If paper.tex changes the number of citations, remap again.
- Newly verified (S): ids 0, 5, 89 (zhang2024negative, added in fix #89), 260, 266–268 (rewritten Tracer sentence), 297, 303.
- **Fix:** intro sentence (paper.tex ~l.72). Neither source says the CCPA gives an erasure right. Now reads: "GDPR gives … right to have their data erased, it has shaped later privacy laws such as the CCPA, and courts and regulators have yet to settle how that right applies to the models…" (Feretzakis p.2, p.18–19).
- Totals: S 280, P 6 (all fixed earlier), NFT 9, TBD 10. 153 citations resolve. Zip and `citation_verification.xlsx` rebuilt.
- Discussed with the user: (a) Table 2 explained; (b) coverage gap: missing unlearning method families (distillation/SCRUB, certified removal Guo 2020/Golatkar 2020, task vectors, in-context unlearning, ESD for diffusion, federated), to be added as bullets in "Advantages and limitations…" after verifying each paper; (c) it is a narrative review, never call it systematic; (d) progress ~50–55%.
- Open question: R-TOFU row links to arXiv without a `†`. Check for an official release.
- **Later in session 2:** the user said the remaining papers ask for payment. Decision: verify from abstracts (Semantic Scholar API; saved in `work/abstracts/<key>.txt` with DOI and date). All claims citing kim2025selective, balan2025towards, murugan2026patient, meng2022active and sehgal2026forgetting are stated in the abstracts (verdict S, status "Abstract-level check").
  - Fix: Balan uses **Grad-CAM** heatmaps on ViT, not "attention heatmaps". Text corrected.
  - Kim 2025 abstract confirms FQ 0.99 **and model utility 0.61** (TOFU 1%). 0.61 added to the text and to the Table 4 "Model utility" cell.
  - EXACT (wang2026exact) is open access (CC BY-NC-ND), but Springer blocks scripts. The user should download it in a browser. It is the only NFT left (ids 109, 181).
  - Totals: S 287, P 6 (fixed), NFT 2, TBD 10. Zip and xlsx rebuilt.
- EXACT PDF received (Springer OA) → `papers/level2_check_line/wang2026exact.pdf`. Text claim S. Table 1 row corrected: "Hazardous knowledge | WMDP | MoE LLM | Out., Rec." (paper: WMDP-Bio and WMDP-Cyber, Qwen1.5-MoE and DeepSeek-V2-Lite, adversarial expert-forcing recovery test). **No NFT left.** Totals: S 289, P 6 (fixed), TBD 10 (Tables 3–4 placeholders). The paper's own Table 1 has WMDP-Cyber FA/UT numbers that can be used for our Table 4 later.

---

## Session 2b (13 Oct 2026, night): "finish all remaining work"

**Status: the draft is complete apart from back matter.** ~6,200 words of main text, 158 unique citations, 4 figures, 4 tables, a separate supplementary file. Compiles cleanly. Only 3 `\todo{}` markers remain (author contributions, supplementary link, corresponding author), and the user or the supervisor must fill them. Preview PDFs: `work/paper_preview.pdf`, `work/supplementary_preview.pdf`. Backups: `work/paper_before_session2_methods.tex`, `work/paper_before_table_polish.tex`, `work/references*_before_bibcheck.bib`.

### Content added
- **Missing unlearning method families** were added to "Advantages and limitations…", after downloading and verifying each paper from arXiv (venues checked):
  - new bullet "Distillation-based unlearning": SCRUB (kurmanji2023towards, NeurIPS 2023), Bad Teacher (chundawat2023can, AAAI 2023), ESD (gandikota2023erasing, ICCV 2023);
  - new bullet "Task-vector negation" (ilharco2023editing, ICLR 2023);
  - Fisher/second-order scrubbing added to the influence bullet (golatkar2020eternal, CVPR 2020);
  - in-context unlearning added to the representation bullet (pawelczyk2024incontext, ICML 2024).
  - Guo 2020 was already cited.
- **Tables 3–4 filled from full texts.** Every value is copied from a source table, and the source is named in a comment above the tables.
  - Table 3 (cells are "unlearned / retrained"): SalUn (Fan Table A6/A8; forget acc = 100 − UA, footnoted), Gao Table 1 (linear-probe forget acc), Habbati Table 4 (probe recall).
  - Table 4 is now two panels:
    - a, TOFU: Kim (abstract), WAGLE Table 1.
    - b, WMDP: SEUF Table 3, EXACT Table 1, CRISP Table 1, Łucki Table 1.
  - Farrell 2024 reports only plots, so it was removed from the table and its qualitative result is stated in the text.
  - **CRISP has no recovery test** (its "Rec." tag was removed). **SEUF has a GCG attack test** ("Rec." added).
- **Performance-results paragraph** written. Four wrong claims in my first version were caught and fixed against the tables: SalUn gap, "chance level", WAGLE FQ unchanged, SEUF MMLU loss.
- **Table 1 checked row by row against the full papers.** Datasets filled; evaluation tags corrected (Ko: Rec. via relearning attack; Jang 2026: ViT not CNN; Gao: Out., Rep.; etc.); caption abbreviations extended.
- **R-TOFU link** → https://huggingface.co/datasets/sangyon/R-TOFU (official, linked from the paper's project page; HTTP 200).

### Styling (user asked for "attractive, polished" tables)
- Nature-like captions: "Table 1 |" and "Fig. 1 |" (packages `caption`, `placeins`, `xcolor[table]`).
- Tables use a navy header row, light-blue category bands (replacing `multirow`), zebra rows and `\tablestyle`. Table 2 uses `\citenum` in the Ref. column. Table 4 is split into panels a/b.
- Floats are `[!tbp]`. A `\FloatBarrier` sits before "Future challenges" so Fig. 4 comes after Tables 2–4.

### Figures (`overleaf_outline/figures/`, scripts in `work/scripts/`)
- **Fig. 2** (`make_fig2.py`):
  - a, papers per year. MU papers in the collection after an ML-context filter (excludes education/psychology "unlearning"): 2020 = 30, 2025 = 414, 2026 = 519 up to 13 Oct. The 117 core studies are also shown (95 in 2025–26).
  - b–e are computed from the 208 selected papers: LDA with 6 topics (seed 1) shown as a chord diagram, plus a word cloud, top terms and top 2–3-word phrases.
  - **The intro numbers were changed to these reproducible values.** The old "34 in 2020" could not be reproduced from the data.
  - Numbers are saved in `work/data/fig2_numbers.json`.
  - The user approved Fig. 2.
- **Figs 1, 3, 4** (`make_concept_figs.py`, schematic, no data). The user rejected the first box/bullet version as "AI-generated", so all three were redesigned:
  - Fig. 1: sunburst wheel (a–e dimensions → items).
  - Fig. 3: illustrated 4-stage pipeline (network with localized nodes, masked edges, before/after attribution heatmaps, recovery curve; labelled "schematic, no data").
  - Fig. 4: circular challenge map (evidence 1–7 on the left, model A–C on the right, outer ring for governance).
  - The Fig. 4 caption was rewritten to match. Human-centred auditing and governance are cross-cutting; they are discussed in the Conclusion.
  - The old version is kept as `make_concept_figs_v1_boxes.py`.
- **Supplementary Fig. 1** (`make_supp_fig1.py`, in `supplementary.tex`): the 117 core studies by lifecycle role (spreadsheet) and model type (keyword rules, stated in the caption). The intro sentence now says "lifecycle role and model type", because explanation families were not coded.

### Bibliography
- `work/scripts/check_bib.py` checks every cited entry against Crossref (DOI) or arXiv. Results in `work/verify/bib_check.tsv`: **138 OK**, 19 hand-checked entries without a DOI, and Ribeiro (quote marks only).
- Fixed:
  - jia2024wagle: duplicated author; full author list and NeurIPS 37 from Crossref.
  - chen2021when: now ACM CCS 2021 (was a Figshare DOI).
  - lucki2024adversarial: TMLR 2025.
  - yoon2025rtofu: arXiv.
  - yu2025forgetme: journal version (EAAI 161) with its published title.
  - huutien2025understanding: it is a JAIST master's thesis, so the entry type is now `@mastersthesis`.
  - cheng2026mechanistic: published ACL Findings title.
  - Years: belinkov 2022, han 2026.
  - foster2024fast was already correct.
- All non-ASCII characters in the .bib files are now LaTeX escapes.

### Verification
- `prepare_verification.py` now also reads `\citenum`.
- `remap_verdicts.py` remaps from `work/verify/citation_verification_backup_v2.xlsx`.
- **325 instances: S 319, P 6 (all fixed earlier), no NFT, no TBD.** Abstract-only checks are still marked in the sheet.

### Tools
- LaTeX compiler: a standalone Tectonic binary in the session scratchpad (temporary). To recreate it, download `tectonic-0.15.0-aarch64-apple-darwin.tar.gz` from GitHub releases.
- The venv also needs `matplotlib scikit-learn wordcloud pillow pypdfium2`.

### Next (user/supervisor)
1. Fill the back matter (3 `\todo`).
2. Check `citation_verification.xlsx` ("Your check" column), at least the Level-1 papers and the rows added on 13 Oct.
3. Show the draft to sir: review type (narrative), venue, and whether the method coverage depth is enough.
4. Optional: Fig. 2 panel c/b could be enlarged; snowballing via OpenAlex was not done (rate limit).
- **Fig. 3 redesigned again** (user rejected the box version and the layer-card version; chose "circular lifecycle loop" when asked). The script is now `work/scripts/make_fig3.py`; the earlier version is kept as `make_fig3_v2_cards.py`, and `make_concept_figs.py` no longer draws Fig. 3.
  - Design: a central model disc with a glowing localized circuit inside a 4-segment arrow ring (Localize → Intervene → Verify → Stress-test → back), with an icon satellite for each stage, $D_f$/$D_r$ inputs, and an output "M_u + evidence report" released when no knowledge returns.
  - The caption was rewritten to describe the loop.
- **Fig. 3, user's reference style.** The user shared a pipeline figure from their earlier paper (tags, real sample rows, dashed groups, pills, arrows) and asked for that style.
  - `make_fig3.py` (matplotlib) now draws a worked example. The TOFU QA pairs are verbatim from HF locuslab/TOFU (forget01 row 2: Basil Mahfouz Al-Kuwaiti; retain99 row 1: Jaime Vasquez). The TOFU facts come from Maini 2024 (200 authors × 20 QA; Llama-2-7B/Phi-1.5; 1% = 40 QA = 2 authors). The "after" forget answer is illustrative and marked *.
  - The user said the arrows collide and asked for an **editable draw.io file**. `work/scripts/make_fig3_drawio.py` writes `overleaf_outline/figures/fig3_pipeline.drawio` (copy at the project root `fig3_pipeline.drawio`): 38 shapes and 12 connectors, all attached with orthogonal routing.
  - The user will edit it in draw.io and export a PDF to `figures/fig3_pipeline.pdf`, which overwrites the matplotlib version.
  - Earlier versions are kept: `make_fig3_v2_cards.py`, `make_fig3_v3_circular.py`.
  - The paper's Fig. 3 caption still describes the loop (Localize → Intervene → Verify → Stress-test). Recheck it once the final draw.io version is exported.
- **Citation check, 2nd pass (Claude), 13 Oct.** The user asked Claude to do the citation check. All 325 instances were re-read: sentence against evidence passage, with weak "well-known content" rows re-sourced from the full text. Results are in `work/verify/pass2.tsv` (script `build_verify_xlsx.py`, which now has columns J–M).
  - **311 OK, 14 ⚠ check:** 7 abstract-only (kim, balan, murugan, meng ×2, sehgal); 2 derived forget-acc cells (Table 3: 100 − UA); 1 cassano "explanation drift" projection; 2 legal-clause rows (our own argument); yu2025forgetme (evidence is from the poster version, bib cites the EAAI journal version); huutien2025understanding (a master's thesis; consider replacing it).
  - Fix: Liu 2025 shows recovery via minimal fine-tuning, so the diffusion sentence now reads "inversion attacks, adversarial prompts and minimal fine-tuning can exploit".
  - The user wanted the sheet labelled "human verified". Claude explained that its check is not human verification. Column L "HUMAN VERIFIED (initials + date)" is left empty for the user; only rows they sign count as human-verified.

## Session 3 (14 Oct 2026): replace thesis, remove em-dashes, polish language
- **Thesis replaced.** `huutien2025understanding` (a JAIST master's thesis) was replaced by the peer-reviewed **dang2025effects** (Dang et al., "On Effects of Steering Latent Representation for LLM Unlearning", AAAI-25, 39(22):23733–23742, doi:10.1609/aaai.v39i22.34544). The PDF is in `papers/level2_check_line/` and the claim was verified from the abstract (RMU steers forget representations to a random direction).
- **All em-dashes ("---") removed** from the paper body (23 occurrences), replaced by commas, parentheses, colons or "including/namely". CRediT roles were rewritten as "writing (original draft)".
- **Full language polish in the template's tone** (Nature Mental Health review: declarative, descriptive, frequent passive voice, no rhetorical flourishes).
  - Removed: "Yet … tension", "Indeed", "a reminder that", "Notably", "We urge", "Last but not least" (now "Finally").
  - Sections polished: abstract, introduction (8 paragraphs), modalities, fundamentals (incl. the bullets), XAI for MU, benchmarks, performance paragraph, future challenges, conclusion.
  - Every paragraph replacement was checked programmatically: the set of `\cite` keys is identical before and after. Facts and numbers are unchanged.
  - Helper: `work/scripts/polish_helpers.py`. Backup: `work/paper_before_polish.tex`.
- Verification sheet rebuilt (the sentences now show the polished wording): **312 OK, 13 ⚠** (id 105 is now OK). 158 citations resolve; the paper compiles; preview is `work/paper_preview.pdf`.

## Session 3b (14 Oct 2026): plain tables + Fig. 5
- The user asked for plain, perfect Overleaf-style tables. All colours were removed (`\rowcolor`, the tabhead/tabgroup/tabzebra colours and the zebra rows). `\hd` is now bold, `\grp` is italic, and `\tablestyle` = `\scriptsize` + arraystretch 1.25. Group rows are separated by `\midrule`.
  - Table 3: first column 2.75 cm, tabcolsep 2pt.
  - Table 4: panel labels now appear as bold "a TOFU" / "b WMDP" above each tabular.
  - Table 2: Ref column changed to `c` so the numbers align with the first line of each row.
- **Fig. 5 added** (`work/scripts/make_fig5.py`, `figures/fig5_roadmap.pdf`).
  - Step 1 shows a "Limitation" (output metrics capture outputs, not encoding).
  - Steps 2–5 show the open directions from the paper: validate explanation shift against independent criteria; calibrate decodability; recovery-aware evaluation; scale references.
  - The caption says the channels are complementary rather than strictly ordered.
- **Incident:** a bad edit script truncated `paper.tex` after the Table 3 caption. It was rebuilt from the intact head plus the tail of `work/paper_before_plain_tables.tex`, with this session's changes re-applied by script. A diff against the backup shows identical prose except the two intended insertions, and identical citation keys. The truncated copy is kept as `work/paper_truncated_debug.tex`.
- Compiles cleanly (31 pages; Fig. 5 on p. 19, before the Conclusion). The 325 citation ids are stable and the verification sheet was rebuilt.

## Session 3c (14 Oct 2026): folder renamed + GitHub prep
- **Project folder renamed** `~/Downloads/fwdnaturereviewpaper` → **`~/Downloads/explainable-machine-unlearning`** to match the GitHub repo https://github.com/safdarmustafa/explainable-machine-unlearning (private; the user runs all git commands).
  - Hardcoded paths in all 20 `work/scripts/*.py` were updated to the new folder.
  - Open Claude Code in the new folder from now on.
- Added `.gitignore`. It excludes `papers/`, `Paywalled pdfs/`, `work/fulltext/`, `work/abstracts/`, all PDFs except `overleaf_outline/figures/*.pdf`, the zip, previews, backups and LaTeX aux files. Tracked set checked: 68 files, about 8.6 MB.
- Added `README.md` (repo layout and build instructions).
