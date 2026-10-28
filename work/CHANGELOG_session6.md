# Change log: session 6 (15 Oct 2026), audit-driven corrections

Backup of the whole manuscript folder, both spreadsheets and the verification files before any change: `work/backup_session6_*`.
Every change below was verified against the source named in the "Evidence" column, with the result noted per change.

## Phase 1: bibliographic corrections (applied)

| Audit ID | Ref. | Change | Evidence |
|---|---|---|---|
| R-01 | ahsan2026forget | arXiv preprint → WSDM 2026, pp. 1063–1067; full author list | Crossref doi:10.1145/3773966.3779386 |
| R-01 | to2025harry | arXiv preprint → Findings of EMNLP 2025, pp. 14427–14439; author "Thai Le" as published | Crossref doi:10.18653/v1/2025.findings-emnlp.778 |
| R-01 | huo2025mmunlearner | arXiv preprint → Findings of ACL 2025, pp. 7190–7206 | Crossref doi:10.18653/v1/2025.findings-acl.375 |
| R-02 | shokri2016membership | arXiv 2016 → IEEE S&P 2017, pp. 3–18, DOI; full author list | Crossref doi:10.1109/SP.2017.41 |
| R-02 | li2025sauce | arXiv → ICCV 2025, pp. 3023–3033; published author list is "Jiahui Geng and Qing Li" | CVF open-access page; Crossref doi:10.1109/ICCV51701.2025.00290 |
| R-02 | weng2025m | arXiv 2025 → WACV 2026, pp. 527–536 | Crossref doi:10.1109/WACV61042.2026.00059 |
| R-02 | patil2025unlearning | arXiv 2025 → TMLR 2024, OpenReview URL; full author list | OpenReview (accepted by TMLR, published 2024-12-21) |
| R-02 | jang2026suppression | **No change.** The audit finding was not confirmed: the S2-reported DOI returns 404 at doi.org and Crossref, and no official WWW 2026 record exists. | doi.org / Crossref 404; OpenAlex has the arXiv record only |
| R-03 | cui2026sae | Author 3 "Xiaomin Yang" → "Xingyi Yang" | arXiv:2606.18322 |
| R-03 | boglioni2026lacuna | Author 3 "Somasekhar Reddy" → "Siva Reddy" | arXiv:2607.02513 |
| R-03 | weng2025m | First author "Jian Weng" → "Ju-Hsuan Weng" | Crossref; arXiv |
| R-07 | Table 2 | UnLOK-VQA year 2025 → 2024 | OpenReview (TMLR, 2024-12-21) |
| R-08 | lee2025localization | Pages 21857–21869 → 21868–21880 | Crossref doi:10.18653/v1/2025.emnlp-main.1109 |
| R-17 | kurmanji2023towards | Added pp. 1957–1987 and DOI | Crossref doi:10.52202/075280-0095 |
| R-17 | kim2025selective | Added pp. 1–6 | Crossref |
| R-17 | arslan2026ultra | Added vol. 14, pp. 66955–66970 | Crossref |
| R-17 | lundberg2017unified | Added the official proceedings URL. **Pages not added**: the official NeurIPS BibTeX has no pages, so the missing pages were not an error. | papers.nips.cc page and BibTeX |

## Phase 2: scientific and textual corrections (applied)
Backup: `work/paper_before_phase2.tex`. Script: `work/fix_phase2.py`. No new reference was added. Five existing references gained an additional citation, each verified in the full text.

| Audit ID | Location | Change | Evidence / justification |
|---|---|---|---|
| R-11 (C-3) | Introduction, para 1 | "LLMs have been shown to memorize… [TOFU, MUSE]" → "the capacity of LLMs to memorize… has motivated dedicated unlearning benchmarks [TOFU, MUSE]" | Both papers state memorization as motivation, not as their own finding |
| R-15 (C-7) | Influence modality | The uncited "fragility" claim now reads "reliance on differentiability and convexity assumptions that deep networks do not satisfy" and cites Koh & Liang | Koh & Liang: "influence functions require expensive second derivative calculations and assume model differentiability and convexity" |
| R-20 | Fundamentals | "bounds the divergence" → "bounds, in the sense of differential privacy, how distinguishable M_u is from M_r" | Guo et al.: removal "up to a differentially private guarantee" |
| R-15 (C-5) | After equation (1) | "most explanation-based verification methods" → "explanation-based verification methods … for example as changes in heatmap coverage, attention shift or the attention assigned to trigger regions [Vidal; Hoang]" | Vidal: Heatmap Coverage, Attention Shift; Hoang: Trigger Attention Ratio |
| R-18 | Fundamentals bullet | Defined GA and NPO ("preference-based objectives" → "negative preference optimization (NPO)") | zhang2024negative is the NPO paper (already cited) |
| R-15 (C-8) | Task-vector bullet | Removed the uncited sentence "it can also be inspected to identify the components…" | No source supports it |
| R-18 | XAI-for-MU section | Defined RMU at first use | n/a |
| R-15 (C-6) | Integrated-explainability para | Removed the uncited claim "Most studies use explainability at a single stage…". A replacement count was drafted, then discarded: the "Mechanistic / integrated" category includes single-stage studies, so the count would not support the sentence. | Category membership checked in XAI_MU_literature.xlsx |
| R-05 | Integrated-explainability para | "unlearning a generated image reveals the training images" → "unlearning a generated sample reveals the training data …, for both images and music" | wang2024data and murata2026guda: images; choi2025large: music |
| R-11 (C-9) | Benchmarks | I2P "is widely used … nudity and violence" → "has been used to test whether unsafe concepts such as nudity have been erased [SalUn]" | SalUn tests I2P prompts in nudity categories |
| R-11 (C-4) | Performance results | "Only a minority of studies" → "Only four of the 20 studies in Table 1 report representation-level evaluation"; "residual class structure" → "residual information" | Table 1 Evaluation column: Gao, Jang, Goel and Lee include "Rep." |
| R-18 | Performance results | Defined MMLU | n/a |
| R-15 (C-10), R-11 (C-2) | Sequential requests | "may compound utility loss" (uncited) → "Existing algorithms often fail to accommodate successive unlearning requests without degrading utility [MUSE]". Cassano is now cited only for "a supervised SAE method has outperformed an unsupervised SAE baseline when concepts were removed successively". | MUSE: "cannot sustainably accommodate successive unlearning requests"; SAEmnesia Sec. 4.4 vs SAeUron |
| R-13 | Table 3 caption | Added how to read forget accuracy under random-data vs class forgetting | Fan Table A6: retrain forget acc. 94.76; class forgetting: retrain 0.00 |

## Phase 3: methodology and supplementary material (applied)
Backups: `work/paper_before_phase3.tex`, `work/supplementary_before_phase3.tex`, `work/references*_before_phase3.bib`. Old generator scripts kept as `*_v1.py`.

| Audit ID | Change | Evidence / justification |
|---|---|---|
| R-04 | Supplementary Table 1 now uses the year of each record in the collection, the same basis as Fig. 2a. The yearly counts now match Fig. 2a exactly (2021: 1, 2022: 2, 2023: 3, 2024: 15, 2025: 40, 2026: 55; 2025–2026 = 95). The caption explains the difference from the reference-list years. | Recounted from the regenerated table |
| R-09 | The Supplementary Table 1 generator matches studies to references by DOI/arXiv identifier (with the S2 external IDs), falling back to the title. Cheng et al. now shows ref. 39. 88 core studies are cited in the main text. | `make_supp_table1.py`; output checked |
| R-14 | Category labels are aligned with the core-study definition: Localize; Guide (three explanation families); Monitor; Diagnose; Verify and audit; Stress-test; Mechanistic analysis; Unlearning used for explanation. The definition (Introduction, Supp. Note 1) now names mechanistic analyses. Supp. Fig. 1 now shows (a) lifecycle role and (b) explanation family of the 36 guidance studies. The keyword-based model-type panel was removed. | Labels from XAI_MU_literature.xlsx; counts sum to 116 |
| R-06 | Supplementary Note 1 was rewritten to describe only what the scripts did: 27 of 30 OpenAlex queries use the unlearning term set; 25 of 26 arXiv queries contain "unlearning" (one targets explanation privacy); records were merged on matching titles. **New Supplementary Table 2** lists all 56 queries verbatim (generated from collect.py / collect_arxiv.py). | Scripts parsed with `ast` |
| R-06 (new finding) | The old note implied that all 208 selected records came from the 598 screened records. In fact 137 did, including 113 of the 116 core studies; background, benchmark and other studies were selected from the full collection and title searches. The note now states this. | Recomputed from candidates.json and the spreadsheet |
| R-10 | New Supplementary Note 2 documents the preprocessing and the LDA settings (K = 6, min_df 4, max_df 0.35, 1,019 terms, batch VI, 150 iterations, seed 1). A 20-seed stability check (`lda_stability.py`) showed only T1 (concept erasure / diffusion) recurring (13/19), T2 3/19 and the others 0/19. The Introduction now interprets only T1, and the Fig. 2b caption states that topics are from one initialization. | `work/data/lda_stability.json` |
| R-16 | Venues confirmed on official records and updated: Sundararajan (PMLR 70, pp. 3319–3328); Park (PMLR 202, pp. 27074–27113); Guo (ICML 2025, PMLR 267, pp. 20964–20992); Cunningham (ICLR 2024, OpenReview; the published author order Huben, Cunningham, Riggs Smith, Ewart, Sharkey is used); Torkzadehmahani and Rezaei (TMLR 2025, OpenReview); Kassem (EMNLP 2025, pp. 32238–32251, DOI); Yoon (EMNLP 2025, pp. 5239–5258, DOI); TINA (CVPR 2026, pp. 30076–30086, CVF); EMMA (CVPR 2026, pp. 37247–37257, CVF). Xu, Cassano, Murata (ICML 2026), Gao (AISTATS 2026), Yang (ICLR 2026), Muhamed (COLM 2025), SalUn (ICLR 2024) and Choi (ICLR 2025) now carry their OpenReview record instead of the arXiv identifier. Ko and Lee (EMNLP 2026, not yet published) are marked "To appear". | `work/fix_phase3_venues.txt`, `work/fix_phase3_openreview.json` |
| R-16 (kept) | Simonyan 2013 and Wang 2022 (IOI) remain arXiv preprints: no official proceedings record could be retrieved. | OpenReview search; arXiv record |

## Phase 4: figures and captions (applied)
Backup: `work/paper_before_phase4.tex`. All changes applied to `paper.tex`.

| Change | Detail |
|---|---|
| Title | "Machine unlearning characterization and verification…" → "Trust but verify machine unlearning with explainable artificial intelligence" |
| Fig. 3 text (line 466) | "expert attribution" → "neuron attribution" (aligns with Table 2 row label) |
| Fig. 3 caption | Removed "MoE, mixture-of-experts;" (MoE not present in regenerated figure) |
| Table 2 caption | "Benchmark datasets" → "Representative benchmark datasets" (parallel with Table 1) |
| Fig. 4 caption | Added "(G)" annotation to outer-ring description (matches the badge in the regenerated figure) |
| Fig. 5 caption | Hub description changed from "auditable explainable unlearning" → "trustworthy explainable unlearning, as in Fig.~\ref{fig:challenges}" (consistent with Fig. 4 hub label) |
