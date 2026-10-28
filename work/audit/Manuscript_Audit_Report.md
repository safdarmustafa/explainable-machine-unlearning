# Manuscript audit report (audit only, no changes made)

**Manuscript:** `overleaf_outline/paper.tex` + `supplementary.tex`, compiled state of 15 Oct 2026. The compiled paper is 31 pages with 157 references.
**Audit date:** 15 October 2026.
**Scope:** Error detection and verification only. No file of the manuscript, bibliography, figures or spreadsheets was modified during this audit.
**Evidence files:**
- `work/audit/reference_audit.csv`: per-reference table.
- `work/audit/raw/` (`arxiv.json`, `crossref.json`, `s2.json`, `misc.json`): raw records retrieved from arXiv, Crossref, Semantic Scholar, OpenReview and OpenAlex.
- Full texts used for claim checks are in `work/fulltext/`.

> **Disclosure on method.** The checks were run by an AI assistant (the same one that helped draft the paper).
> - **Reference metadata** was compared field by field with primary records (arXiv API, Crossref, PMLR, OpenReview). Semantic Scholar was used as a secondary source for venue information only.
> - **Claims and numbers** were checked against the full text of the cited papers, where available. The relevant passages and tables were read directly.
>
> Findings marked "needs confirmation" rest on secondary evidence only. The author should spot-check any finding before acting on it.

---

## A. Executive summary

**Confirmed errors**

1. **Eleven references have confirmed metadata errors** (section B):
   - Four entries ([98], [110], [143], [144]) are labelled "arXiv preprint", but the paper is published. In three of them ([98], [110], [144]) the entry's own DOI points to the published version.
   - Three entries cite as preprints papers that are published at IEEE S&P 2017, ICCV 2025 and the ACM Web Conference 2026 ([13], [93], [102]).
   - Three entries have a wrong author name ([78], [97], [138]).
   - One entry has wrong page numbers ([40]).
2. **Internal inconsistency in the study counts.** The text says that 95 of the 116 core studies appeared in 2025–2026 (Introduction; Fig. 2a). The years printed in Supplementary Table 1 give **98**. The 2022–2024 counts also differ from Fig. 2a.
3. **Supplementary Table 1 omits the reference number of a cited study.** Cheng et al. [39] is cited in Table 1 of the main text but has a blank "Ref." cell in Supplementary Table 1, because its arXiv and ACL titles differ. The number of core studies cited in the main text is 88.
4. **Table 2 year for UnLOK-VQA is wrong.** The table gives 2025 as the year of first public release. OpenReview shows that the paper was accepted by TMLR and published on 21 Dec 2024, and the PDF header says "TMLR (12/2024)".
5. **Citation that does not support its sentence** (Integrated-explainability subsection). The sentence says "unlearning a generated image reveals the training images that influenced it", but one of the three cited works, choi2025large [126], concerns **music** generative models.
6. **Supplementary Note 1 misdescribes the arXiv searches.** One of the 26 arXiv queries ("explanations AND membership inference") does not contain an unlearning term. Three query terms that were used ("knowledge neurons", "representation engineering", "concept bottleneck") are not listed.

**Unresolved risks**

- **Topic model (LDA, Fig. 2b) is unstable, and its settings are not reported.** In this session, removing a single record from the 208-record corpus changed all six topics. The paper's interpretation of the topics is therefore not robust.
- **Year counts in Fig. 2a may include duplicates.** No systematic de-duplication of preprint/journal pairs was applied to the 1,859-record collection. Only one pair in the core set was found and removed.
- **Venues of ten 2025–2026 papers rest only on the authors' arXiv comments** (for example "Accepted at ICML 2026"). No proceedings record could be retrieved.
- **Seven citation instances (five papers) could be checked only against the abstract**, because the full text is paywalled.
- **The novelty statement was not tested.** The Introduction says the Review focuses on the XAI–MU interface. No search was made for other XAI-specific unlearning surveys.

---

## B. Complete reference audit

All 157 entries were classified individually. The full table, with the columns *Ref. No. | Claimed reference | Official source | Verification evidence | Status | Error details*, is in **`work/audit/reference_audit.csv`**.

| Status | Count |
|---|---|
| VERIFIED | 127 |
| VERIFIED WITH POSSIBLE METADATA ISSUE | 19 |
| METADATA ERROR CONFIRMED | 11 |
| PARTIALLY VERIFIED / UNVERIFIABLE / IDENTIFIER MISMATCH | 0 |

### B.1 METADATA ERROR CONFIRMED

| Ref. | Key | Error | Evidence |
|---|---|---|---|
| [13] | shokri2016membership | Cited as an arXiv preprint (2016); published in **2017 IEEE S&P**, pp. 3–18 | arXiv comment "In the proceedings of the IEEE Symposium on Security and Privacy, 2017"; S2 record with DOI 10.1109/SP.2017.41 |
| [40] | lee2025localization | Pages 21857–21869 should be **21868–21880** | Crossref record of the entry's DOI 10.18653/v1/2025.emnlp-main.1109 |
| [78] | cui2026sae | Author 3 "Xiaomin Yang" should be **"Xingyi Yang"** | arXiv author list |
| [93] | li2025sauce | Cited as an arXiv preprint; published in **ICCV 2025**, pp. 3023–3033 | S2 record with DOI 10.1109/ICCV51701.2025.00290 |
| [97] | boglioni2026lacuna | Author 3 "Somasekhar Reddy" should be **"Siva Reddy"** | arXiv:2607.02513 author list |
| [98] | ahsan2026forget | Venue "arXiv preprint", but the entry's DOI resolves to **WSDM 2026**, pp. 1063–1067 | Crossref |
| [102] | jang2026suppression | Cited as an arXiv preprint; published in **Proc. ACM Web Conference 2026** | S2 record with DOI 10.1145/3774904.3792896 |
| [110] | to2025harry | Venue "arXiv preprint", but the DOI resolves to **Findings of EMNLP 2025**, pp. 14427–14439 | Crossref |
| [138] | weng2025m | First author "Jian Weng" should be **"Ju-Hsuan Weng"**; also published at **WACV 2026**, pp. 527–536 | arXiv author list; S2 record with DOI 10.1109/WACV61042.2026.00059 |
| [143] | patil2025unlearning | Cited as an arXiv preprint (2025); **TMLR, published 21 Dec 2024** | PDF header "Published in TMLR (12/2024)"; OpenReview record (accepted by TMLR, pdate 2024-12-21) |
| [144] | huo2025mmunlearner | Venue "arXiv preprint", but the DOI resolves to **Findings of ACL 2025**, pp. 7190–7206 | Crossref |

### B.2 VERIFIED WITH POSSIBLE METADATA ISSUE (19)

**Venue taken from the authors' arXiv comment only, with no proceedings record found:**
- [16] AISTATS 2026
- [17] ICML 2026
- [91] ICML 2026
- [122] ICLR 2026
- [137] CVPR 2026

**Cited as "arXiv preprint", but Semantic Scholar records a venue (needs confirmation on a publisher page):**
- [28] ICML 2017
- [32] ICLR
- [33] ICLR
- [42] ICLR 2014 workshop
- [47] ICML 2023
- [79] ICML
- [81] TMLR
- [101] EMNLP 2025
- [133] EMNLP 2025

**Incomplete metadata:**
- [26] no pages
- [69] no pages or DOI (NeurIPS 36, pp. 1957–1987)
- [146] no pages (pp. 1–6)
- [147] no volume or pages (IEEE Access 14, pp. 66955–66970)

**Name format only, probably not an error:**
- [75] "Pham, Trung-Tin" in the bib vs "Tin Pham" in Crossref.

### B.3 Mandatory targeted checks

| Ref. | Key | Result |
|---|---|---|
| [39] | cheng2026mechanistic | **False alarm for metadata.** Crossref matches the title, all 4 authors, Findings of ACL 2026 and pp. 10950–10964. Related finding: its Supplementary Table 1 row lacks a reference number (H-3). |
| [82] | wang2026exact | **False alarm.** Crossref: LNCS book chapter in *Advanced Intelligent Computing Technology and Applications* (ICIC 2026, per S2), pp. 170–181, with the same 3 authors. The "Rec." label in Tables 1 and 4 is supported: the paper reports an adversarial expert-forcing recovery test. |
| [98] | ahsan2026forget | **Confirmed error** (B.1). |
| [110] | to2025harry | **Confirmed error** (B.1). |
| [144] | huo2025mmunlearner | **Confirmed error** (B.1). |
| [16] | gao2026illusion | **Possible issue.** AISTATS 2026 is supported only by the arXiv comment. Numbers in Table 3 verified (D). |
| [37] | cywinski2025saeuron | **False alarm.** PMLR v267, pp. 11738–11775, confirmed on proceedings.mlr.press. |
| [97] | boglioni2026lacuna | **Confirmed error** (author name, B.1). |
| [103] | cosma2026ruler | **False alarm.** arXiv:2605.27569; 2 authors match. Claim supported (passage: "four approximate unlearning methods all pass output-level evaluation, yet … detects significant residuals"). |
| [139] | li2026lu | **False alarm.** arXiv:2607.24101; authors match. The claim "nearly 10,000 text-query and logo-image pairs" is verbatim from the abstract. |
| [146] | kim2025selective | **Possible issue.** Crossref confirms the venue; pages missing. Claims (FQ 0.99, MU 0.61, TOFU 1%) match the abstract, but the full text could not be accessed (J). |
| [147] | arslan2026ultra | **Possible issue.** The volume and pages are missing; the content claim is supported. |
| [157] | kodama2026understanding | **False alarm.** arXiv:2602.19215; authors match. |

---

## C. In-text citation audit

All 324 citation instances (157 keys) were reviewed against full-text passages. The passages are in `work/verify/pass2.tsv`, with the sentence-to-key mapping in `work/verify/candidates.json`. This audit re-examined in depth about 45 claims that were at higher risk: multi-key citations, generalizations, numbers and items in the targeted list. Only problems are listed here. All other instances were judged FULLY SUPPORTED.

| ID | Location | Excerpt | Ref. | Classification | Evidence / reason |
|---|---|---|---|---|---|
| C-1 | Integrated explainability, last sentence | "unlearning a generated image reveals the training images that influenced it" | [126] choi2025large (with [52], [127]) | **PARTIALLY SUPPORTED / INCORRECT CITATION for one key** | The title of choi2025large is "Large-Scale Training Data Attribution for **Music** Generative Models via Unlearning". [52] and [127] concern images. |
| C-2 | Future challenges, *Handling sequential…* | "SAE-based methods have shown advantages over gradient-based unlearning, including when concepts are removed successively" | [91] cassano2025saemnesia | **PARTIALLY SUPPORTED** | The sequential experiment (Sec. 4.4, Fig. 8; Table 16) compares SAEmnesia only with SAeUron, another SAE method. The "over gradient-based" part of the sentence is supported by [94] alone. |
| C-3 | Introduction, para 1 | "LLMs have been shown to memorize and reproduce sensitive and copyrighted text" | [3] maini2024tofu, [4] shi2025muse | **PARTIALLY SUPPORTED** | Both papers state this as background or motivation, citing earlier studies. They do not demonstrate it themselves. |
| C-4 | Performance results, para 1 | "Only a minority of studies also report representation-level metrics" | [16], [103] | **UNSUPPORTED BY CITED SOURCE** (as a frequency claim) | The two sources show residual information but do not measure how often studies report such metrics. The claim is not quantified from the Review's own corpus. |
| C-5 | Fundamentals, after equation (1) | "[Δ_E] is the quantity that most explanation-based verification methods measure" | none | **ADDITIONAL CITATION MAY BE NEEDED** | An uncited generalization about "most" methods. |
| C-6 | Integrated explainability, para 1 | "Most studies use explainability at a single stage, and only a few connect…" | none | **ADDITIONAL CITATION MAY BE NEEDED** | Uncited. Each core study was assigned a single role during selection, so the corpus labels cannot evidence this claim. |
| C-7 | Explanation modalities, influence paragraph | "main limitations … computational cost and the fragility of influence approximations in deep, non-convex networks" | none | **ADDITIONAL CITATION MAY BE NEEDED** | Uncited technical claim. |
| C-8 | Fundamentals, task-vector bullet | "it can also be inspected to identify the components that carry the removed behaviour" | none | **ADDITIONAL CITATION MAY BE NEEDED** | Stated as fact without support. [74] does not report such an inspection. |
| C-9 | Benchmarks, other datasets | "I2P … is widely used to test whether unsafe concepts … have been erased" | [135] schramowski2023safe | **PARTIALLY SUPPORTED** | The dataset paper cannot evidence later usage. Use of I2P for unlearning appears in [43] (Table 1), which is not cited at this point. |
| C-10 | Future challenges, *Handling sequential…* | "Sequential settings may compound utility loss" | none | **ADDITIONAL CITATION MAY BE NEEDED** | Hedged but uncited. MUSE [4] evaluates sustainability under sequential requests. |
| C-11 | Seven instances: [21] sehgal; [48] meng2022active (2 instances); [99] murugan; [100] balan; [146] kim (text + Table 4) | various | | **NOT INDEPENDENTLY VERIFIABLE beyond the abstract** | Each claim is stated in the abstract, but the full text is paywalled. |
| C-12 | Introduction, para 5 | "Here, we focus on the interface between the two fields" (implied novelty) | n/a | **Unresolved** | No search for prior XAI-for-unlearning surveys was performed (J). |

Claims re-checked and found **FULLY SUPPORTED**:
- **Unlearning and verification:** the SEUF "Cyber" subset (Zhuang: "FE is measured using the WMDP-Cyber subsets"); "fine-tuning on five forget-set samples" (Łucki: "best result on 5 samples from the forget set"); Samanta "destroys both, not just the target"; Hong (vocabulary projections); recovery via paraphrase (Łucki).
- **Tables 1 and 4, "Rec." labels:** Ko (relearning attack), Goel (reconstruction attacks), Guo (relearning), Yang (relearning), SEUF (jailbreak), EXACT (expert-forcing recovery).
- **Previously repaired sentences:** muhamed (repaired on 15 Oct) and the two legal-compliance sentences.

---

## D. Numerical audit

Every value was compared with the source table or text. For derived quantities, the value was recomputed.

| Location | Reported | Source | Original | Status |
|---|---|---|---|---|
| Table 3, CIFAR-10, Fan | forget 97.15/94.76ᵃ | [43] Table A6 | UA 2.85 / 5.24, so 100 − UA = 97.15 / 94.76 | VERIFIED (recomputed) |
| Table 3, CIFAR-10, Fan | RA 99.62/100.00; TA 93.93/94.26; MIA 14.39/12.88 | [43] Table A6 | same | VERIFIED |
| Table 3, CIFAR-100, Fan | forget 72.47/73.53ᵃ; RA 97.00/99.97; TA 67.79/74.13; MIA 70.79/51.00 | [43] Table A8 | UA 27.53 / 26.47; the other values match | VERIFIED (recomputed) |
| Table 3, Gao | 0.00/0.00; 93.19/94.74; probe 92.57/77.35 (C-10); 72.96/76.01; 77.80/85.20 (C-100) | [16] Table 1 (SalUn and Retrain rows) | same | VERIFIED |
| Table 3, Habbati | 0/0; probe 98.0/91.8 (C-10), 92.5/87.4 (C-100) | [73] Table 4 ("Gold" = retrained from scratch on D_r) | same | VERIFIED |
| Text, performance | "within 0.4 points"; "1.15"; "7.54" | [43] | 0.38 / 0.33; Avg. Gap 1.15; 7.54 | VERIFIED |
| Table 4a, Kim | 0.99 / 0.61, 1% forget | [146] abstract | same | VERIFIED (abstract only) |
| Table 4a, WAGLE | 1.0000 (0.3595); 0.6189ᵃ (0.9037); 10% forget; LLaMA2-7B-chat | [44] Table 1; App. B.2 | same | VERIFIED |
| Text | NPO utility "0.5616 → 0.6189" | [44] Table 1 (Dense NPO vs NPO + Ours) | same | VERIFIED |
| Table 4b, SEUF | 29.87 (41.92); 50.12 (59.79); Cyber | [38] table; Cyber subset per [38] text | same | VERIFIED |
| Table 4b, EXACT | 26.57 (41.92); 58.81 (59.79); Cyber | [82] Table 1 (WMDP-Cyber) | same | VERIFIED |
| Table 4b, CRISP | 30.93 (68.29); 60.28 (61.15); Bio | [77] table (Unlearn Acc; MMLU columns) | same | VERIFIED |
| Table 4b, Łucki | 29.9 (64.4); 57.1 (58.1); recovered 62.4 | [18] Table 1 (RMU column) | same | VERIFIED |
| Text | "within six points of the 25% chance level" | derived from Table 4b | max 30.93 − 25 = 5.93 | VERIFIED (recomputed) |
| Text | "within one point of MMLU"; "nearly ten points" | derived | 0.98 and 0.87; 9.67 | VERIFIED (recomputed) |
| Text | "Only half of the studies in Table 4 report any recovery test" | Table 4 | 3 of 6 rows | VERIFIED |
| Table 2 and text, datasets | CIFAR 60,000 (10/100 classes, 32×32); CelebA 202,599 / 10,177 / 40; TOFU 200×20; MUSE; WMDP 3,668 (1,273/408/1,987); RWKU 200 / 13,131 / 11,379, 4 MIA, 9 probes; R-TOFU 4,000 + 4,000; I2P 4,703; UnlearnCanvas 60×20, 20 seed images, 7 metrics; EMMA 206/5/13; LU-500 ~10,000; UnLOK-VQA 500, 7 attacks; MLLMU 653 (500 + 153), 20,754, 1,153; CLEAR 200 / 4,000 / 3,770; PRMU 1,080 / 50,649 / 41,303 | papers and official pages | same | VERIFIED |
| **Table 2, Year** | **UnLOK-VQA 2025** | [143] OpenReview / PDF | **TMLR, 21 Dec 2024** | **ERROR CONFIRMED** |
| Table 2, Year | CelebA 2015 | [129] | arXiv v1 Nov 2014; ICCV 2015 | Debatable (depends on the definition of release) |
| Introduction / Fig. 2a | 30 (2020), 414 (2025), 519 (2026) | `work/data/fig2_numbers.json` | same | VERIFIED against the data; not independently reproducible by a reader |
| **Introduction / Fig. 2a vs Supp. Table 1** | **95 of 116 core studies in 2025–2026** | Supp. Table 1 years | **98** (2025: 37; 2026: 61); 2022–2024 also differ | **INTERNAL INCONSISTENCY** |
| Supp. Note 1 | 1,859 → 598 → 208 (207 studies) → 116; 34/21/14/12/10; 1,502 | spreadsheet and scripts (recomputed) | same | VERIFIED |
| Supp. Note 1 | 30 + 87 OpenAlex; 26 + 34 arXiv | `collect.py`, `collect_arxiv.py` | same counts | VERIFIED (but see F-1 for the descriptions) |

---

## E. Scientific accuracy audit

The manuscript does **not** make the over-claims listed in the brief. It states explicitly that a changed explanation is not proof of removal (Fundamentals; Conclusion) and that output-level success can coexist with residual information. It does not equate reduced MIA risk with full privacy, does not treat explanation similarity as certification, and calls for causal or interventional tests.

| ID | Location | Issue | Reasoning |
|---|---|---|---|
| E-1 | Fundamentals, para 1 | "certified unlearning **bounds the divergence** between M_u and M_r" | Guo et al. [9] define ε-certified removal as a bound on the ratio of output probabilities (a differential-privacy-style indistinguishability bound), not a general divergence. The wording is imprecise rather than wrong. |
| E-2 | Fig. 3 (and caption) | **Expert attribution** is shown as a localization option for the depicted **dense Llama-2-7B** model | Expert attribution applies to mixture-of-experts models, so the figure combines an inapplicable method with the example model. Moderate. |
| E-3 | Table 3 | "Forget acc." means different things across rows | Under 10% random forgetting, a retrained model also has about 95% forget accuracy, because the forgotten samples are in-distribution. Under class forgetting it has 0%. The caption does not explain this, so readers may read 97.15 as failed forgetting. |
| E-4 | Tables 3 and 4 | Columns mix different metrics | Probe accuracy (Gao) and probe recall (Habbati) share a column. TOFU "Model utility" (Kim) and an average of utility metrics (WAGLE) share a column. Both are footnoted, so this is a comparability caveat rather than an error. |
| E-5 | Equation (2) | Described as "evidence fusion", but the equation is only a set of channels with no combination rule | This framing could be challenged by reviewers. The text acknowledges that how to combine the channels is an open problem. |

---

## F. Methodology audit (narrative review)

| ID | Item | Type | Finding |
|---|---|---|---|
| F-1 | arXiv search description | **Incorrect statement** | Supp. Note 1 says the 26 searches "combined unlearning with …". One query (`abs:explanations AND abs:"membership inference"`) has no unlearning term. The terms "knowledge neurons", "representation engineering" and "concept bottleneck" were used but are not listed. |
| F-2 | Core-study year counts | **Internal inconsistency** | 95 (text and Fig. 2a, from collection record years) vs 98 (Supp. Table 1, which uses the bib year for cited studies). See D. |
| F-3 | Role taxonomy | **Internal inconsistency** | The core-study definition and Fig. 1d use six lifecycle roles plus "unlearning used to explain". Supp. Fig. 1a and Supp. Table 1 use ten categories that mix roles and methods ("Guide: SAE/concept", "Mechanistic / integrated"). |
| F-4 | LDA / text mining | **Missing detail + robustness risk** | Fig. 2 states K = 6 and four words per topic. It does not report the stop-word list, the domain-specific removed words, min_df = 4, max_df = 0.35, the token pattern, the iterations or the random seed. Removing one record changed all six topics (observed 15 Oct), so the topic interpretation in the Introduction depends on the exact corpus and seed. |
| F-5 | Reproducibility of selection | **Cannot be independently reproduced** | Query strings are given only as counts and examples. The screening is described ("by title and, where needed, by abstract") but the screener and the decision rules are not. The selection spreadsheet is not provided as supplementary data. |
| F-6 | Duplicate handling | **Missing detail / possible inflation** | Only one preprint/journal pair was identified, by manual inspection of the selected records. The 1,502-record yearly counts in Fig. 2a were not de-duplicated across preprint and published versions. |
| F-7 | Model-type labels (Supp. Fig. 1b) | **Reliability issue** | Keyword rules mislabel some studies (for example, Gao et al. [16], which uses ResNet and ViT on CIFAR, falls into "Other or unspecified"). This is acknowledged in the caption but not quantified. |
| F-8 | Narrative-review framing | **Reasonable limitation** | Not a systematic review, Scopus/Scholar/IEEE not searched, no snowballing: all stated in Supp. Note 1. Appropriate for the claimed method. |
| F-9 | Supplementary availability | **Missing material** | Supp. Note 1, Supp. Fig. 1 and Supp. Table 1 exist, but the main text has `\todo{link}` for the supplementary location. |

---

## G. Figure and table audit

| ID | Item | Finding |
|---|---|---|
| G-1 | Fig. 3 | This is the matplotlib placeholder; the final draw.io version is pending. Expert attribution is shown on a dense model (E-2). The response after unlearning is illustrative and is labelled as such. |
| G-2 | Fig. 1b vs text | Fig. 1b labels the family "Mechanistic", while the text calls the modality "Representation and mechanistic". |
| G-3 | Fig. 4 vs Fig. 5 vs title | The hub labels differ: "Trustworthy explainable unlearning" (Fig. 4) and "Auditable explainable unlearning" (Fig. 5). The intended title uses "Trust but verify". |
| G-4 | Fig. 5 "G" label | The caption maps G to the outer ring of Fig. 4, but Fig. 4 itself carries no "G" label. |
| G-5 | Table 2 vs text | Benchmarks discussed in the text (RUB, Waterbirds, M-ErasureBench, ForgetMe, MMUnlearner, the evaluation suite of Lynch et al.) are not in Table 2. The caption does not say that the table is a selection. |
| G-6 | Table 2 | The UnLOK-VQA year is wrong (D). |
| G-7 | Table 3 | Forget-accuracy interpretation (E-3); probe metrics are mixed (E-4). The model for the CIFAR-100 row of Fan et al. is not stated in the source and is correctly left unlabelled. |
| G-8 | Supp. Table 1 | Cheng [39] has no reference number. The year basis is inconsistent with Fig. 2a (F-2). |
| G-9 | Supp. Fig. 1 | The categories are inconsistent with the definition (F-3), and the keyword labels are unreliable (F-7). |

---

## H. Internal consistency and editorial audit

| ID | Location | Finding |
|---|---|---|
| H-1 | `\title` | `paper.tex` still has the old title. The intended title (agreed in chat: "Trust but verify machine unlearning with explainable artificial intelligence") is not yet in the file. The brief quotes a third variant ("…Forgetting in Machine Unlearning…"). |
| H-2 | Back matter | `\todo` placeholders remain for Author contributions and the Supplementary link. Two co-authors are not yet listed (the user plans to add them). |
| H-3 | Supp. Table 1 | Missing reference number for [39] (A-3). |
| H-4 | Abbreviations | Used but never defined: **RMU** (text and Table 4), **NPO** (performance text; defined only in the Fig. 3 caption), **MMLU**, **GA** (Table 4). |
| H-5 | Counts | 95 vs 98 (F-2). |
| H-6 | Terminology | Fig. 1 "Mechanistic" vs "Representation and mechanistic" (G-2); hub labels (G-3). |
| H-7 | Cross-references | The compile reports no undefined references or citations. Equation numbers (1) and (2) are cited correctly. |

---

## I. Prioritized error register

| ID | Priority | Location | Evidence | Confidence | Status |
|---|---|---|---|---|---|
| R-01 | MAJOR | Refs [98], [110], [144] | Each entry's own DOI resolves to the published venue (Crossref) | High | Confirmed |
| R-02 | MAJOR | Refs [13], [93], [102], [138], [143] | Published versions confirmed (DOIs; OpenReview) | High | Confirmed |
| R-03 | MAJOR | Refs [78], [97], [138] | Author names differ from the arXiv records | High | Confirmed |
| R-04 | MAJOR | Intro / Fig. 2a vs Supp. Table 1 | 95 vs 98 core studies in 2025–2026 | High | Confirmed |
| R-05 | MAJOR | Integrated-XAI sentence, [126] | The cited paper is about music, not images | High | Confirmed |
| R-06 | MAJOR | Supp. Note 1 (arXiv queries) | `collect_arxiv.py` query list | High | Confirmed |
| R-07 | MODERATE | Table 2, UnLOK-VQA year | OpenReview pdate 2024-12-21 | High | Confirmed |
| R-08 | MODERATE | Ref [40] pages | Crossref | High | Confirmed |
| R-09 | MODERATE | Supp. Table 1, [39] Ref. blank | Generator output | High | Confirmed |
| R-10 | MODERATE | Fig. 2b LDA settings + instability | Rerun on 15 Oct | High (instability observed) | Confirmed |
| R-11 | MODERATE | C-2 cassano; C-3 maini/shi; C-4 "minority"; C-9 I2P | Full texts | Medium–High | Partially supported |
| R-12 | MODERATE | Fig. 3 expert attribution on a dense model (E-2) | Method definition | High | Confirmed |
| R-13 | MODERATE | Table 3 forget-accuracy interpretation (E-3) | Fan Table A6 (retrain UA 5.24) | High | Clarity issue |
| R-14 | MODERATE | Role taxonomy inconsistency (F-3); keyword model labels (F-7) | Supp. Fig. 1 vs definition | High | Confirmed |
| R-15 | MODERATE | Uncited generalizations C-5, C-6, C-7, C-8, C-10 | n/a | Medium | Additional citation may be needed |
| R-16 | MODERATE | Ten venues known only from arXiv comments; nine "arXiv preprint" entries with S2 venues | arXiv comments / S2 | Medium | Needs confirmation |
| R-17 | MINOR | Incomplete metadata in [26], [69], [146], [147] | Crossref / arXiv | High | Confirmed |
| R-18 | MINOR | Undefined abbreviations (H-4) | `paper.tex` | High | Confirmed |
| R-19 | MINOR | Terminology and label mismatches (G-2, G-3, G-4, G-5) | Figures / text | High | Confirmed |
| R-20 | MINOR | "bounds the divergence" wording (E-1) | [9] | Medium | Imprecise |
| R-21 | MINOR | Placeholders and title (H-1, H-2) | `paper.tex` | High | Pending author input |

No CRITICAL issue was found. No fabricated reference, no false numerical value in Tables 3–4 and no claim contradicted by its source was detected.

---

## J. Unresolved verification items

1. **Paywalled full texts:** [21] sehgal, [48] meng2022active, [99] murugan, [100] balan, [146] kim. Only abstracts were available.
2. **Venues based on arXiv comments only:** [16] AISTATS 2026, [17] / [91] ICML 2026, [122] ICLR 2026, [137] CVPR 2026, [131] CVPRW 2026 (the journal_ref gives pages). Proceedings records were not found.
3. **S2-reported venues for "arXiv preprint" entries:** [28], [32], [33], [42], [47], [79], [81], [101], [133]. These need confirmation on the publisher or ACL Anthology / OpenReview pages.
4. **DBLP was unavailable** (HTTP 429) throughout the session. Semantic Scholar returned 122 of 144 records; the other 22 were covered by arXiv or Crossref only.
5. **Novelty (C-12):** no search was made for existing XAI-specific unlearning surveys.
6. **Year counts in Fig. 2a** depend on OpenAlex record years and were not de-duplicated (F-6).
7. **Screening decisions** (598 → 208) cannot be re-derived from the paper. The decisions are encoded in `work/scripts/selection.py` and the spreadsheet.

## K. Audit coverage statement

- **References:** 157 of 157 classified.
  - 83 checked against arXiv records and 62 against Crossref records.
  - 6 against PMLR pages, 2 against OpenReview, and 4 against arXiv comments, Crossref or OpenAlex.
  - The Krizhevsky technical report against its PDF.
  - Author lists were compared name by name, including given names.
- **Citation instances:** 324 of 324 were reviewed against source passages (full text for 150 of 157 keys; abstract only for 7 instances). About 45 were re-examined in depth during this audit. Only items with problems are listed in C.
- **Numbers:** all values in Tables 2, 3 and 4 (about 75) and about 25 numbers in the text, including every derived quantity.
- **Tables:** 4 main and 1 supplementary. **Figures:** 5 main and 1 supplementary. Each was rendered and inspected.
- **Not checked:**
  - The wording of every uncited background sentence; only claims with citations and selected generalizations were checked.
  - Whether a better or more recent citation exists for each claim.
  - Typesetting details beyond rendering.
