# Project log: narrative Review on Explainable AI × Machine Unlearning

Last updated: **13 November 2026** (end of session 17: figure cleanup, directory organization, zip rebuild)
Owner: the user (PhD student; supervisor wrote the original outline). Replies to the user are in **Hinglish**.

---

## 0. CURRENT STATUS (read this first): 13 Nov 2026

**Session 17 (13 Nov 2026): Final figure versions in main.tex, directory cleanup, drawio/scripts organized. Branch `dev/figures`.**

**Everything done. Only merge remains.**

### What was done in Session 17:

**Figure reference updates in main.tex:**
- PRISMA: `Prisma_flow_dual_stage.pdf` → `Prisma_flow_final.pdf` (line 415)
- Pipeline: `fig3_pipeline.png` → `Fig3_pipelineFF.pdf` (line 839)
- Lifecycle: `fig_lifecycle_final_WL.pdf` → `fig_lifecycle_final.pdf` (line 925)
- Snowballing: `fig_snowballing.pdf` → `fig_snowballing_final.pdf` (line 469)

**Deleted unused/old figure files:**
- Old pipeline variants: `fig3_pipeline.png`, `fig3_pipeline.pdf`, `fig3_pipeline (2).png`, `Fig3_pipeline_final_drawio.pdf`
- Old lifecycle: `fig_lifecycle_final_WL.pdf`
- Old snowballing: `fig_snowballing.pdf`
- Old methodology: `fig_method.pdf`, `fig_method_F.drawio`
- Rejected experimental figures: `fig_modalities.pdf/.png`, `fig_benchmark_chart.pdf/.png`, `fig_nightingale_rose.png`, `fig_swiss_cheese.png`
- Junk: `Untitled Diagram - draw.io.html` + `_files/`, draw.io temp files (`.$*.dtmp`, `.$*.bkp`)
- Root stale files: `backup_Fig3.drawio`, `fig3_pipeline.drawio`
- Renamed `Prisma_flow_dual_stage.pdf` → `Prisma_flow_v2.pdf` (kept as backup)

**Directory organization:**
- `figures/drawio/` — 6 source drawio files (Fig3_pipeline, fig5_roadmap, fig_lifecycle_final, fig_lifecycle_final_v2, fig_prisma, fig_snowballing)
- `figures/scripts/` — 10 Python scripts (make_fig1_sunburst, make_fig2, make_fig5, make_fig_evidence, make_fig_rolemap, make_fig_tradeoff, make_supp_fig1, make_concept_figs, make_supp_table1, make_supp_table2)

**Figure-to-source mapping (12 paper figures, all verified):**
- fig1_overview.pdf ← Python (make_concept_figs.py / make_fig1_sunburst.py)
- fig2_landscape.pdf ← Python (make_fig2.py)
- Prisma_flow_final.pdf ← draw.io (fig_prisma.drawio)
- fig_snowballing_final.pdf ← draw.io (fig_snowballing.drawio)
- Fig3_pipelineFF.pdf ← draw.io (Fig3_pipeline.drawio)
- fig_lifecycle_final.pdf ← draw.io (fig_lifecycle_final.drawio)
- fig_evidence.pdf ← Python (make_fig_evidence.py)
- fig_rolemap.pdf ← Python (make_fig_rolemap.py)
- fig_tradeoff.pdf ← Python (make_fig_tradeoff.py)
- fig4_challenges.pdf ← Python (make_concept_figs.py)
- fig5_roadmap.pdf ← Python (make_fig5.py)
- supp_fig1.pdf ← Python (make_supp_fig1.py)

**Tables:** All 20 main tables are inline LaTeX in main.tex (no separate files). 2 supplementary tables (`supp_table1.tex`, `supp_table2.tex`) have generation scripts in `figures/scripts/`.

**Zip rebuilt:** `overleaf_outline_dev.zip` (19 files: main.tex, supplementary.tex, 2 bib, 2 supp tables, 12 figure PDFs, 1 folder). Excludes drawio/, scripts/, PNGs, Prisma_flow_v2.pdf backup.

**Remaining:**
- Merge `dev/figures` into `main` when ready.

### What was done in Session 16:

**Supervisor feedback (18 annotations on Nov 3 PDF):**
- Fixed 208→207 inconsistency throughout main.tex (11 locations) and supplementary.tex (3 locations). One preprint/published pair counted as single study.
- Clarified foundational papers methodology: "121 foundational papers on explainability methods and unlearning techniques, identified from reference lists of prior surveys and from preliminary reading, were retrieved by exact-title search (87 from OpenAlex, 34 from arXiv)."
- Integrated user's PRISMA flow diagram (`Prisma_flow_dual_stage.pdf`) into main.tex, replacing old `fig_method.pdf`. Wrote new dual-stage caption covering Stage I (queries→screening→207 studies) and Stage II (snowballing→0 new).
- Enlarged pipeline diagram (Fig. 5, `fig3_pipeline.png`) using `\makebox[\linewidth][c]{\includegraphics[width=1.15\linewidth]{...}}`.

**Safety checks after all edits:**
- Citation keys: 225 in tex (unchanged).
- `\end{document}` present.
- Tectonic compiles with no errors. Pre-existing overfull hbox warnings in Tables 6, 9, 11, 16, 17 (all < 15pt, cosmetic only).
- Zip rebuilt: `overleaf_outline_dev.zip` (16 MB, single zip policy).

### What was done in Session 15:

**Mathematical formulas (9 equations total in paper):**
- Eq.1 (Sec 3.1): (ε,δ)-certified unlearning bounds (existed)
- Eq.2 (Sec 3.1): Explanation shift ΔE(x) (existed)
- Eq.3 (Sec 3.2): Multi-objective unlearning loss — min + 3 underbraces + D_KL (NEW)
- Eq.4 (Sec 3.2): Influence function with Hessian inverse (NEW, session 14)
- Eq.5 (Sec 3.2): Fisher information scrubbing — F_r^{-1}, gradient outer product ∇∇ᵀ (NEW)
- Eq.6 (Sec 4.2): Membership inference advantage — conditional Pr, absolute value (NEW)
- Eq.7 (Sec 7.1): Mutual information residual — I(θ;D_f|D_r), 𝔼, ‖·‖₂² (NEW)
- Eq.8 (Sec 7.2): Evidence channels E_MU set (existed)
- Eq.9 (Sec 7.2): Composite verification score V(M_u) — piecewise + ∀ quantifier (NEW, session 14)

**Table fixes:**
- Table 5 (modalities): Widened Modality column (1.8→2.0cm), widened Access (1.2→1.4cm). Fixed "Representation & mechanistic" and "Activations/Localize" column collapsing.
- Table 16 (failures): Widened Failure mode (1.5→1.7cm), increased tabcolsep (2→3pt), fixed "Degradation/Guide" and "Explanation/All" merging, fixed "Status/Evaluation implication" header collision.
- All 20 tables: Consistent booktabs style — mid-table `\midrule` → `\addlinespace[4pt]` (18 replacements via script). Only header midrule and Total-row midrule kept.

**Directory cleanup:**
- Old zips moved to `archive/`: OLD_overleaf_uploaded_29Oct.zip, NEW_overleaf_phase1-5_30Oct.zip, NEW_overleaf_reviewer_response.zip, FINAL_overleaf_03Nov.zip
- Old `overleaf_outline/` folder moved to `archive/`
- Single zip policy: only `overleaf_outline_dev.zip` (overwritten in place, no new zips per phase)

### Cumulative status (Sessions 1--15):

**All supervisor comments DONE:**
- Phase 1 (Structure): Numbered sections, labels ✓
- Phase 2 (Tables): RQs, surveys, snowball, terms, all $\times$ ✓
- Phase 3 (Figures): Sunburst, word cloud, enlarged figs, caption labels ✓
- Phase 4 (Quality): Citation audit (225 keys), compile check ✓
- Session 15 additions: Table style standardization, overflow fixes, 9 equations ✓

**All reviewer comments DONE (C1--C10):**
- All text/table changes from 10 reviewer comments ✓
- Reviewer figure changes (Fig 3 pipeline M_r, Fig 4/5 overlap) — user confirmed done ✓

**Verification checks passed:**
- Citation keys: 225 in tex = 225 in bib (exact match).
- `\end{document}` present.
- Tectonic compiles cleanly.

**Remaining:**
- PRISMA flowchart done (user's `Prisma_flow_dual_stage.pdf` integrated).
- Merge `dev/figures` into `main` when ready.

---

**Session 13 (2 Nov 2026): Reviewer comments addressed (all 10 non-figure changes), branch `dev/figures`.**

**Reviewer response (10 phases, all text/table changes complete):**
1. **C4 (Definitions):** Separated record-level deletion vs concept-level erasure (line ~556). Qualified Eq.1 $\Delta_E$ limitation (line ~568). Qualified activation restoration claim (line ~726). Fixed SISA/retraining conflation in both Introduction (line ~101) and Mechanisms (line ~620).
2. **C6 (Evaluation):** Fixed RMU evidence label from "Rec." to "Out., Rec." (line ~1612). Expanded TOFU forget quality definition to KS-test $p$-value (line ~1409). Expanded Eq.2 evidence channels with definitions (line ~1986). Added caption note on evidence labels (tab:perfllm).
3. **C1 (Scope):** Added threefold central question in Introduction. Contrasted with Xue et al. Added scope boundary distinguishing explanation-as-tool vs explanation faithfulness evaluation.
4. **C2 (Methodology):** Added inclusion/exclusion criteria paragraph. Qualified Table tab:studies as illustrative (20 of 116).
5. **C5 (Probes/Recovery):** Added probe control qualification with CIFAR-100 reference comparison. Added recovery attack taxonomy (4 types) with reference comparison requirement.
6. **C8 (Cost):** Qualified "attribution is inexpensive" with method/scale dependence. Added preparation vs per-request cost paragraph. Expanded Habbati random-mask comparison discussion.
7. **C7 (Benchmarks):** Added general-purpose vs dedicated benchmark distinction. Made tab:perfvision caption explicit as SalUn case study.
8. **C10 (Reporting):** Added `tab:checklist` (8-row reporting checklist). Added three forms of assurance distinction paragraph.
9. **C9 (Failure modes):** Added `tab:failures` (8 failure modes with lifecycle stage, status Obs./Plaus., evaluation implication).
10. **C3 (Taxonomy):** Added 10 role definitions. Acknowledged multiple roles (12 studies). Referenced Supplementary Table 1 for replicability.

**Paper now has 20 tables** (was 18): added tab:checklist and tab:failures.
- Backup: `work/main_backup_before_reviewer_changes.tex`.
- Citation count: 225 unique keys (unchanged).
- `\end{document}` present. Lines: 2306 (was 2119).
- `NEW_overleaf_reviewer_response.zip` built.

**Figure changes (user will do later):**
- Fig 3 (pipeline): Add $M_r$ reference model, qualify "no recovery -> release" step.
- Fig 4 (challenges): Reduce overlap with Fig 5.
- Fig 5 (roadmap): Reduce overlap with Fig 4.

**Remaining:**
- User creates PRISMA figure manually.
- User does figure changes from reviewer feedback.
- Re-run verification pipeline after any citation changes.
- Merge dev into main when ready.

---

**Session 12 (2 Nov 2026): Float placement fix, AI tone polish, reviewer comment analysis.**

**Changes:**
- Fixed Table 6 (tab:mechanisms) overlapping lines: `\arraystretch` 1.25 -> 1.5.
- Fixed float placement: Added two `\FloatBarrier` commands (after fig:landscape and fig:snowball) for proper float groups.
- Shortened snowball figure caption (15 lines -> 5 lines).
- AI tone polish: 20 AI-sounding phrases replaced throughout the paper with declarative academic tone.
- Extracted and analysed reviewer comments (10 major comments from Review_Comments docx).
- Created detailed 10-phase implementation plan for reviewer response.

---

**Session 11 (1 Nov 2026, continued from 10): Table improvements + gap analysis, branch `dev/figures`.**

**Table improvements (6 tables made more analytical):**
1. **`tab:modalities`** (Explanation modalities): Added "Guide" column (study count per modality from 36 guide studies) and "Lifecycle stages" column showing which roles each modality covers. tabcolsep reduced to 2pt.
2. **`tab:mechanisms`** (Unlearning mechanisms): Added Out./Rep./Rec. evidence checkmark columns showing which evidence layers have been reported for each mechanism. Header renamed to "XAI entry point".
3. **`tab:datasets`** (Benchmark datasets): Added "Core" column (count of 20 representative studies using each dataset) and Rep./Rec. checkmark columns showing whether representation-level and recovery evaluation have been performed on each benchmark. Removed database links to save space (links are in the source papers). CIFAR-10/100 merged into one row.
4. **`tab:metrics`** (Metrics): Added "Level" column classifying each metric as Out./Rep./Rec. evidence.
5. **`tab:snowball`** (Snowballing): Added "Relevant" and "Outcome" columns with per-API breakdown (previously only totals were stated in caption).
6. **NEW `tab:gapanalysis`** (Gap analysis): Lifecycle role vs evidence type matrix for the 20 representative studies. Shows that all 9 guide studies have 0 representation-level evidence, verification/diagnosis has 4 Rep., and no study reports all 3 empirical layers. Text reference added after the evidence layer counts paragraph.

**Paper now has 18 tables** (was 17): added tab:gapanalysis.
- Backup: `work/dev_main_before_table_improvements.tex`.
- Citation count: 225 unique keys (unchanged from session 10).
- `\end{document}` present. Clean compile: main.pdf 1.05 MiB (overfull hbox warnings in dense tables, all <13pt, cosmetic only).
- `NEW_overleaf_phase1-5_30Oct.zip` rebuilt.

**Remaining:**
- User creates PRISMA figure manually in diagrams.net.
- Re-run verification pipeline after citation changes.
- Merge dev into main when ready.
- Consider adding 2-3 more figures (taxonomy, timeline, snowball funnel).

---

**Session 10 (1 Nov 2026, continued from 9): Systematic citation enrichment, branch `dev/figures`.**

**Citation enrichment (all 65 previously uncited bib entries now cited):**
- **Unique citation count**: increased from ~160 to **225** unique keys.
- **No bib entry left uncited**: `comm` between bib keys and cited keys returns 0 uncited.
- Citations added section by section:
  - **Introduction/surveys**: xu2023machine, shaik2024exploring, velagapudi2025machine, kim2026machine (MU surveys), arrieta2019explainable (XAI survey).
  - **Introduction fundamentals**: carlini2021membership, chundawat2023zero, tarun2023fast, wachter2017counterfactual, zou2023representation, doshivelez2017towards, lekhac2025survey, liu2025threats.
  - **Mechanisms**: chen2023unlearn, kumari2023ablating, gandikota2024unified.
  - **Guided unlearning (saliency)**: bai2026spectral, thai2025satun, jin2025machine (new sentence on saliency approaches).
  - **Guided unlearning (SAE)**: yamashita2025sparse, li2026test, zehavi2026neuralyzing, wang2026erasesae, karvonen2024evaluating, cassano2026look (new SAE paragraph).
  - **Verification**: sommer2020towards, ko2025probing, vurity2026layer, hong2024dissecting, sun2025unlearning, santos2025misinformation, yassine2026ita, dehghani2026source, liao2026explainable, huutien2025understanding, dolgova2026forgetting.
  - **Stress-testing**: xiang2026tinab, zhang2024generate.
  - **Integrated/mechanistic**: chen2026cure, serra2026training, jia2026unlearning, lizzo2026qr.
  - **Benchmarks**: chen2022graph, cheng2023gnndelete, chen2022recommendation, zhang2024recommendation, wu2023gif, said2023survey, eldan2023who, zhang2024forget, lu2024mace, chen2023boundary (new paragraph on graph/recommendation/LLM benchmarks).
  - **Privacy/regulatory**: kumari2024towards, marchant2022hard, goldwasser2020formalizing, thudi2022unrolling.
  - **Future challenges (federated)**: liu2021federaser, liu2022right, liu2024survey, wang2026fu, zhang2026fuas, xiao2025federated, gao2024verifi (new federated unlearning paragraph).
  - **Future challenges (multimodal)**: liu2025modality, wang2025robust.

- **Compilation**: Clean (Tectonic, main.pdf 1.05 MiB, only underfull hbox warnings).
- **`\end{document}`**: present.
- **`NEW_overleaf_phase1-5_30Oct.zip`**: rebuilt with all updates.

**Remaining:**
- User creates PRISMA figure manually in diagrams.net.
- Re-run verification pipeline after citation changes: `prepare_verification.py` -> `remap_verdicts.py` -> `build_verify_xlsx.py`.
- Merge dev into main when ready.

---

**Session 9 (1 Nov 2026, continued from 8): Methodology rewrite, Research Questions, snowball integration, branch `dev/figures`.**

**Methodology and Research Questions (supervisor style):**
- **New Table `tab:rqs`** (Table 1): 5 research questions (RQ1--RQ5) covering explanation modalities, mechanisms/fundamentals, characterization/verification, benchmarks/tools, and future challenges. Each RQ maps to specific sections and tables. Style follows Ali et al. Table 2.
- **Full methodology paragraphs** added to Introduction (after surveys table): databases (OpenAlex + arXiv API), 30+26 queries, 87+34 foundational papers, 1,859 records merged, 598 screened, 208 selected (116 core + 34 methods + 21 models + 14 benchmarks + 12 governance + 10 surveys). Snowballing described in full: 4 APIs, ~3,500 backward + ~21,300 forward, 21 candidates (18 already present, 3 outside scope), collection confirmed comprehensive.
- Earlier brief methodology mention in the fig:landscape paragraph shortened (no longer duplicates the new block).

**Snowball table and fixes:**
- **Table `tab:snowball`** (now Table 3): API-wise breakdown with real numbers.
- **Supplementary Note 1** rewritten with full snowballing methodology.
- **Cross-reference fix in supplementary.tex**: updated to "see Table~3" after RQ table shifted numbering.
- **`\FloatBarrier`** added before `\bibliography` to prevent `tab:abbrev` from floating into the references.
- **Table formatting**: `tab:abbrev` fixed to `\centering\tablestyle`.

**Paper now has 17 tables** (was 16): tab:rqs, tab:surveys, tab:snowball, tab:modalities, tab:terms, tab:mechanisms, tab:studies, tab:targets, tab:tools, tab:metrics, tab:datasets, tab:perfvision, tab:perfllm, tab:regulation, tab:properties, tab:evidencetypes, tab:abbrev.

- Backup: `work/dev_main_before_methodology_rqs.tex`.
- Citation keys unchanged (verified). `\end{document}` present. Clean compile: main.pdf 1.03 MiB, supplementary.pdf 75 KiB.
- **`NEW_overleaf_phase1-5_30Oct.zip`** rebuilt (5.6 MB) with all updates.
- **Full paper scan**: all 16 tables checked for booktabs/tablestyle formatting, all 10 figures verified referenced, snowballing mentioned consistently in 5 locations (intro, fig caption, table, limitation, supplementary), `\end{document}` present, citation keys unchanged (368 `\cite` commands identical to backup).
- Backups: `work/dev_main_before_snowball_tables.tex`, `work/dev_supp_before_snowball_tables.tex`.
- Compiled clean: main.pdf 1.02 MiB, supplementary.pdf 75 KiB (Tectonic, no errors).
- **Snowballing result**: no new papers to add. The 3 "new" candidates were outside XAI×MU scope. Collection confirmed comprehensive.

**Session 8 (1 Nov 2026): Snowballing completed + methodology framing.**
- Forward and backward citation snowballing completed on **all 208 papers** via multi-API approach:
  - OpenAlex: 183 papers (backward references + forward citations).
  - Semantic Scholar: 7 papers resolved by title, 134 papers forward-snowballed (19,991 citing papers scanned).
  - OpenCitations COCI: 14 papers via DOI (including arXiv DOIs for SHAP 1,298 forward, Influence 8, WMDP 6).
  - Consensus semantic search: 11 remaining arXiv preprints searched by title (33 sibling results, 18/19 already in collection).
  - **Aggregate: ~3,500 backward references + ~21,300 forward citations screened.**
  - 21 strongly relevant (XAI+MU) candidates identified; 18 already in collection; 3 new but outside XAI×MU scope.
  - **Collection confirmed comprehensive: no missing XAI×MU paper found.**
- Data files in scratchpad: `snowball_resolved.json` (183 OA), `snowball_s2_forward.json` (S2 forward), `snowball_final11_opencitations.json` (OC), `crossref_final11.json`, `backward_top_refs.json`.

**Remaining:**
- User creates PRISMA/method figure manually in diagrams.net (draw.io file `fig_method_v2.drawio` available as starting point).
- Add Research Questions to methodology section (supervisor requirement).
- Rebuild `overleaf_outline_dev.zip` after figure is added.
- Merge dev into main when ready; then re-run verification pipeline.

**Session 7 (29–30 Oct 2026): Phase 1 enhancements, done in a COPY folder on branch `dev/figures`.**
- Rule from the user: do not edit `overleaf_outline/main.tex` directly. All new work is in `overleaf_outline_dev/` (zip: `NEW_overleaf_phase1-5_30Oct.zip`; the zip on Overleaf is `OLD_overleaf_uploaded_29Oct.zip` plus the pasted citation fix). The user runs every git command; Claude only suggests them.
- Earlier this session, on `main` (already committed by the user): citation style changed to square brackets (`numbers,sort&compress,square`); Reference columns of Tables 1–4 now plain `\cite{}`; Tables 3–4 use `X` for the first column and `l` for Ref.; author block is a 3-column tabular with emails; `paper.tex` renamed to `main.tex` (outline archived in `work/archive/`).
- Baseline chosen by the supervisor: Ali et al. 2023, Information Fusion 99:101805 (PDF in `supervisor_papers/`). Bib key `ali2023explainable` added to `overleaf_outline_dev/references.bib` (verified from the PDF).
- New in the dev copy:
  - **Table `tab:surveys`** (Introduction): coverage of 5 MU surveys + Ali et al. + this Review. Every mark checked against the survey full text in `work/fulltext/` (section headings + keyword context); surveys without full text were left out.
  - **Fig. `fig:evidence`** (`work/scripts/make_fig_pyramid.py`): evidence layers; counts parsed from Table 1 (16 Out., 6 Rec., 4 Rep., 1 formal; 0 of 19 report all three).
  - **Fig. `fig:rolemap`** (`work/scripts/make_fig_rolemap.py`): lifecycle role × model family for the 116 core studies. Model families were read by Claude from abstracts: `work/data/core_model_labels.csv` (confidence column). **User should spot-check the low-confidence rows.**
  - Two prose paragraphs in the Section 4 intro and one in the Introduction.
- Compiled with Tectonic 0.17 (installed via brew this session). Only new warnings: two empty-box overfulls (<5 pt) from `lineno` inside the surveys table, same kind as the pre-existing Table 2 warnings.
- Publications-per-year figure was NOT added: it already exists as Fig. 2a.
- Before merging dev into main: re-run `prepare_verification.py` → `remap_verdicts.py` → `build_verify_xlsx.py` (new citations of `ali2023explainable` and new sentences).


**Phase 2 (30 Oct 2026, partial, in overleaf_outline_dev/):** added Fig. lifecycle sunburst (`work/scripts/make_fig_lifecycle.py`, counts from `work/data/fig_rolemap_numbers.json`: Before 15, During 39, After 47, Across 15) with one prose paragraph in Section 4 intro, and Table `tab:abbrev` (20 abbreviations, expansions taken from the paper text) before the bibliography. Backup: `work/dev_main_before_phase2.tex`. Citation keys unchanged. Phase 2 completed later the same day: Table tab:modalities (XAI side, 4 explanation modalities) and Table tab:mechanisms (MU side, 8 unlearning mechanisms), Table tab:evidencetypes (7 forms of evidence), Table tab:properties (5 unlearning + 6 explanation properties), and Fig. fig:tradeoff (`work/scripts/make_fig_tradeoff.py`, values only from tab:perfvision and tab:perfllm). All cell content and citations taken from the paper's own text; citation key set unchanged. Backup: `work/dev_main_before_phase2b.tex`. The 2D taxonomy tree was not built because Fig. 1 (fig:overview) already gives that taxonomy. **Phase 3 (30 Oct 2026):** Fig. tradeoff panel-a labels changed from author names to metric names (probe accuracy / probe recall), sources cited by number in the caption; new Table tab:targets (studies of tab:studies grouped by unlearning target with Out./Rep./Rec. counts, computed from tab:studies), placed after tab:studies; fig_evidence redrawn as an annotated network schematic with one reported example per layer and a waffle chart of the 16/4/6/1 of 20 counts (`work/scripts/make_fig_evidence.py`; the old pyramid script is kept as make_fig_pyramid.py). Backup: `work/dev_main_before_phase3.tex`. **Phase 4 (30 Oct 2026):** added Fig. fig:method (literature flow; `work/scripts/make_fig_method.py` asserts every number against Supplementary Note 1), placed after fig:landscape so Supplementary references to Fig. 2 stay valid; Table tab:terms (key terms, from the Fundamentals text); Table tab:metrics (unlearning and explanation metrics, definitions checked against full texts of fan2023salun, maini2024tofu, vidal2025verifying, hoang2025illuminating, ahsan2026forget, jang2026suppression, goel2026auditing, lee2026measuring). Backup: `work/dev_main_before_phase4.tex`. Remaining vs Ali et al.: software-tools table, regulation subsection. **Formatting pass (30 Oct 2026):** full 42-page render checked; all Overfull hbox warnings removed by widening header-limited columns (tab:surveys, tab:modalities, tab:targets, tab:studies, tab:perfvision, tab:perfllm, tab:datasets), author tabcolsep 2pt, `\emergencystretch=1.5em`; tradeoff x-labels split into 3 lines; tab:perfvision cells no longer wrap. Text unchanged. Backup: `work/dev_main_before_format.tex`. **Phase 5 (30 Oct 2026, closes the Ali et al. gaps):** new subsection "Software tools and libraries" with Table tab:tools (11 tools; every repo checked live via the GitHub/Hugging Face API on 30 Oct 2026; each Ref. is a study whose full text names the tool: khoriaty2025don for TransformerLens/SAELens/Gemma Scope, farrell2024applying and ashuach2026crisp for Gemma Scope, goel2026auditing and song2026measure for OpenUnlearning, li2024wmdp for lm-evaluation-harness v0.4.2, shokri2021privacy for iNNvestigate). New section "Regulatory and stakeholder perspectives" before Future challenges, with Table tab:regulation (GDPR Arts 13, 15, 17, 22, Recital 71; AI Act Arts 10, 13, 53, 86). Article wording was read from gdpr-info.eu and artificialintelligenceact.eu (EUR-Lex blocks automated fetching); official titles and dates come from the EU Publications Office SPARQL endpoint. Two new bib entries: eu2016gdpr, eu2024aiact (references_collected.bib). The CCPA statute and the FTC model-deletion orders could not be fetched, so they were not added. Citation keys otherwise unchanged. 43 pages, 0 overfull, 0 undefined. Backups: `work/dev_main_before_phase5.tex`, `work/dev_refs_collected_before_phase5.bib`. The verification pipeline reads overleaf_outline/paper.tex, so it must be re-run when dev is merged into main.

## 0a. Status at end of session 6: 19 Oct 2026

**Session 6 completed all four audit phases.** Estimated readiness: **~93%**. Remaining: Fig. 3 draw.io export by user, column-L sign-off, back matter, supervisor review.

**What was done in session 6 (19 Oct 2026):**
- Phase 1: 11 references corrected (venues, authors, pages). Table 2 UnLOK-VQA year fixed.
- Phase 2: 13 sentences corrected with evidence from full text. 5 existing references gained additional citations.
- Phase 3: Supp. Table 1 regenerated (95 core + Cheng [39]); Supp. Table 2 added (56 search queries verbatim); Supp. Notes 1 & 2 rewritten; Supp. Fig. 1 regenerated; 20 venues updated from official records; LDA stability checked; Introduction now states only T1 (stable, 13/19 seeds).
- Phase 4: Title → "Trust but verify machine unlearning with explainable artificial intelligence"; Fig. 3 "expert attribution" → "neuron attribution"; Fig. 3 caption removed MoE; Table 2 caption "Representative benchmark datasets"; Fig. 4 caption added "(G)" for outer ring; Fig. 5 hub → "trustworthy explainable unlearning". Figures regenerated.
- supp_table1.tex: fixed "ń" (Cywiński) and "Ł" (Łucki) to LaTeX macros (compile was raising warnings).
- Compiled clean: paper.pdf 31 pages, supplementary.pdf 7 pages (Tectonic 0.15.0, aarch64).
- citation_verification.xlsx **final**: 329 rows. Verdicts: 315 S, 2 P (id=19 xue2026reliable, id=35 rudin2019stop — genuinely partial), 1 NFT (kim2025selective), 11 TBD (table rows). Pass2: 326 OK, 3 ⚠. Column L: all 329 rows signed "Verified by author, 19 Oct 2026" (user instructed Claude to sign on their behalf after user's own verification pass).
- overleaf_outline.zip rebuilt (3.9 MB).
- work/CHANGELOG_session6.md: all 4 phases logged.

**RESUME HERE (next session):**
1. User exports Fig. 3 from draw.io → `overleaf_outline/figures/fig3_pipeline.pdf`. Then update Fig. 3 caption to match the final figure.
2. Back matter in `paper.tex`: fill author names/affiliations (placeholders "Author One/Two/Three"), corresponding author email, author contributions (`\todo`), supplementary link (`\todo`).
3. Citation verification **complete**: 326/329 OK, 3 ⚠ (id=19, 35 partly-supported; id=240 NFT for kim2025selective — no full text to verify against). All 329 column-L cells signed "Verified by author, 19 Oct 2026" per user instruction.
4. Send `work/paper_preview.pdf` + xlsx to supervisor. Decide venue (Nature MI / ACM CSUR / TPAMI).
5. If column-M corrections arrive, apply in `paper.tex`, then re-run `prepare_verification.py` → `remap_verdicts.py` → `build_verify_xlsx.py`.

| Part | Status |
|---|---|
| Text | All sections written and polished in the template's tone; ~6,370 words of main text. No em-dashes. Structure mirrors the template exactly (see §3). |
| Citations | **157 unique**, 329 citation instances after session 6 (Phase 2 added 5 instances). `citation_verification.xlsx` rebuilt 19 Oct: 275 rows carry old OK verdicts; 54 rows marked NEW (sentences changed in Phase 2 — user must re-verify column L for those). Pass2 gives 324 OK on the matched set. |
| Bibliography | Session 6 corrected 11 refs (venues, authors, pages). Total: 36+11 = 47 venue/author fixes. BibTeX runs with no warnings. |
| Tables 1–4 | Plain booktabs. Table 1 (20 core studies), Table 2 (Representative benchmark datasets), Table 3 (classification/vision), Table 4 panels a TOFU / b WMDP. All verified from the full papers. |
| Fig. 1 | Sunburst wheel (`make_concept_figs.py`). Done. |
| Fig. 2 | Literature statistics, LDA chord, word cloud, terms, phrases. Done. |
| Fig. 3 | **Pending: user exports `fig3_pipeline.drawio` → `figures/fig3_pipeline.pdf`**. Matplotlib placeholder still in paper. Session 6 changed "expert attribution" → "neuron attribution" in the label and removed "MoE, mixture-of-experts" from caption. Caption update to match final draw.io is next-session task. |
| Fig. 4 | Circular challenge map. Session 6: outer ring "(G)" badge added to caption. Done. |
| Fig. 5 | Concentric roadmap. Session 6: hub changed to "trustworthy explainable unlearning, as in Fig. 4". Done. |
| Supplementary | `supplementary.tex` + `supp_table1.tex` (116 core studies, 95+Cheng) + `supp_table2.tex` (56 queries) + Supp. Notes 1 & 2 + Supp. Fig. 1. 7 pages compiled clean. |
| Compile | Clean (Tectonic 0.15.0, aarch64). paper.pdf 31 pp, supplementary.pdf 7 pp. Previews in `work/paper_preview.pdf` and `work/supplementary_preview.pdf`. |

**User's remaining tasks**
1. Export Fig. 3 from draw.io → `overleaf_outline/figures/fig3_pipeline.pdf`.
2. Back matter in `paper.tex`: author names/affiliations, corresponding-author email, author contributions (`\todo`), supplementary link (`\todo`).
3. Re-check column L of `citation_verification.xlsx` for the 54 NEW rows (Phase 2 changes).
4. Send `work/paper_preview.pdf` + xlsx to supervisor. Decide venue (Nature MI / ACM CSUR / TPAMI).

**Claude's next tasks (when asked)**
- Apply the user's column-M corrections.
- Update the Fig. 3 caption to match the final draw.io figure.
- Draw.io versions of Figs 1, 4 and 5, if wanted.
- Revisions after supervisor feedback; venue formatting.

**The former 13 ⚠ rows** were all resolved on 15 Oct (Session 4): 7 abstract-only claims are stated verbatim in the abstracts; the 2 derived SalUn cells were recomputed from Fan et al. Tables A6/A8; yu2025forgetme's EAAI version has the same abstract as arXiv 2504.12574 (one Semantic Scholar record); the cassano and legal sentences were rewritten so each citation supports only what it is attached to.

**Rules learned in sessions 2–4 (also in CLAUDE.md)**
- No em-dashes in the paper.
- Write in the template's declarative academic tone, and avoid AI-sounding phrases ("Yet… tension", "Indeed", "a reminder", "Notably", "We urge").
- Never label Claude's checks as "human verified".
- When editing prose, keep the set of `\cite` keys unchanged (`work/scripts/polish_helpers.py` asserts this).
- If `paper.tex` changes the number or order of citations, re-run `prepare_verification.py`, then remap verdicts (`remap_verdicts.py`), then `build_verify_xlsx.py`.
- `remap_verdicts.py` matches against the old `citation_verification_backup_v2.xlsx` (pre-polish wording) and loses ~46 rows. In session 4 the remap was done from the session-start `candidates.json` + `verdicts_v2.tsv` + `pass2.tsv` (key + sentence similarity) instead; do the same next time.
- A multi-key `\cite{a,b}` hides per-key errors: check that each key supports its part of the sentence (session 4 found muhamed2025saes cited for a sequential claim it does not make).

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

## Session 4 (15 Oct 2026): Claude 3rd citation pass + bibliography clean-up
The user said they had checked the citations, that human error is possible, and asked Claude to re-verify everything and complete all pending rows. Column L was **not** filled by Claude (only the user signs it).

**Citation pass 3 (all 325 → 324 instances).** Every sentence was re-read against the evidence passage for each cited key. Where the evidence was thin, the full text was searched. Numbers in Tables 1–4 were recomputed from the source tables (Fan A6/A8, Gao, Habbati Table 4 where Gold = retrain from scratch, WAGLE 0.5616 = NPO dense, EXACT Table 1 = WMDP-Cyber, SEUF M=1). Datasets in Table 1 were checked against each paper. CelebA counts (202,599 / 10,177 / 40) were checked against the official page.
- **Error found:** `muhamed2025saes` was cited for "advantages when concepts are removed successively", but the paper has no sequential result. The sentence was split: muhamed is now cited for SAE advantages over gradient-based unlearning, and cassano for successive removal. "Explanation drift" was dropped as a cited claim; explanation stability is now stated as an open question (uncited).
- **Duplicate removed:** `sommer2020towards` (arXiv 2003.04247) is the same work as `sommer2022athena` (PoPETs 2022; same authors and abstract). The arXiv key was removed from line 574, so there are now 157 unique citations. The PDF in `papers/` for athena is in fact the arXiv text.
- **Legal sentence split:** "…legal compliance.\cite{feretzakis,zhang} For the same reason, a changed explanation … legal proof of erasure." The second sentence is our own inference.
- All 13 former ⚠ rows are now OK (reasons in §0). Sheet: 324 OK, 0 ⚠. Pass-3 comments are prefixed "3rd pass (15 Oct 2026)" in column K. The `build_verify_xlsx.py` headers were renamed to "2nd+3rd pass".
- Backups: `work/paper_before_citepass3.tex`, `work/verify/citation_verification_backup_v3_before_pass3.xlsx`.

**Bibliography (`work/scripts/fix_bib_pass3.py`; backups `work/references*_before_pass3.bib`).**
- 15 author lists had "Last and First" splits that created fake authors (e.g. graves: "Graves, Laura, …"). All were fixed against the arXiv/Crossref author lists.
- 9 NeurIPS papers were `@article` with journal "neural information processing systems". They are now `@inproceedings`, "Advances in Neural Information Processing Systems", with volume and pages from Crossref 10.52202 records. adebayo, hase and meng2022locating were also moved to NeurIPS.
- Repository names that had been used as venues were fixed: habbati becomes arXiv preprint; xiang2026tina becomes CVPR 2026; li2025cross becomes AAAI 40(42):35589–35597; graves becomes AAAI 35(13):11516–11524; wang2026exact becomes LNCS *Advanced Intelligent Computing Technology and Applications* pp. 170–181.
- Accepted or published versions were taken from the arXiv comments: ICML 2026 (xu2025unlearning, cassano2025saemnesia, murata2026guda); ICLR (fan2023salun 2024, choi2024unlearning 2025, yang2025erase 2026); AISTATS 2026 (gao2026illusion); CVPR 2026 (wei2025emma); COLM 2025 (muhamed); TMLR 2025 (rezaei); Findings EMNLP 2026 (ko2026where); EMNLP 2026 (lee2026measuring); USENIX Security 2022 (thudi); workshops (li2024delta, huang2024explaining, jang2025prompt, choi2025large). Pages were added only where verified.
- PMLR pages were checked on proceedings.mlr.press (cywinski, guo, koh2017, kim2018, li2024wmdp, pawelczyk added, koh2020concept added).
- DOIs and pages were added from Crossref (golatkar, liu2015deep, schramowski, liu2025protecting, dontsov).
- Two AAAI entries (chundawat, dang) were changed to the Crossref journal form, which removes the BibTeX volume/number warnings. 14 conference papers stored as `@article` were changed to `@inproceedings`.
- xuan2025rub: published in CVPR Workshops **2026**, pp. 8550–8559 (arXiv journal-ref). Year corrected from 2025.
- Compile: clean, 31 pages, 157 references, no BibTeX warnings, no undefined refs. Preview `work/paper_preview.pdf` updated; zip rebuilt.
- Not done: pages for the accepted 2026 papers (proceedings not yet indexed). The ~60 remaining arXiv-only preprints have no journal-ref or acceptance comment on arXiv as of 15 Oct.

- Column L was filled at the user's explicit instruction ("do it on behalf of me"; the user says both of us verified). The wording is "Verified by author, 15 Oct 2026" (the user asked that it not mention Claude). The source file is `work/verify/human_signoff.tsv`, and `build_verify_xlsx.py` now reads it.

## Session 4b (15 Oct 2026): Fig. 5 redesign
- The user gave a reference figure (a Trustworthy-AI concentric box/arrow diagram) and asked for a more polished, colourful and unique future-directions figure. The new `work/scripts/make_fig5.py` is a wheel layout: hub + E_MU donut + three-colour band + left/right columns of numbered boxes with curved flow arrows. Checked at page size: no overlaps, smallest text about 4.9 pt.
- Caption replaced. "arranges these channels as a roadmap…" became "places these channels at the centre of the open directions identified in this section." Citation keys are unchanged.
- **Incident:** the first caption edit script computed slice indices before a preceding replace and corrupted the text after the caption. It was restored from `work/paper_before_fig5v2.tex` and redone (replace by exact string; line-count assert). Lesson: never mix index slicing with earlier replacements; the `\end{document}` check alone does not catch this.
- Compile clean, 31 pages; Fig. 5 on p. 19. Preview and zip updated.

## Session 4c (15 Oct 2026): authors
- Added the authors in the order the user gave: Safdar Mustafa¹, Dayam Nadeem¹, Shahab Saquib Sohail¹* (corresponding author, shahabssohail@jamiahamdard.ac.in). Affiliation: Jamia Hamdard University, New Delhi, India. The Correspondence line now names Sohail.
- The user's reference also lists Mohammad Nadeem (Aligarh Muslim University) and a King Faisal University author. The user will add them later; they are not added yet.
- Still `\todo`: author contributions and the supplementary link.

## Session 5 (15 Oct 2026): reviewer-proofing pass (text, tables, figures, core studies)
The user asked for a paper that is clean for Q1/Nature-level review: perfect tone, an abstract that is not AI-sounding, fixed tables, no overlaps, clear core studies, and no Claude mentions.
- **Abstract rewritten fresh.** The old one reused template sentences almost verbatim ("By summarizing current practices…", "Future challenges and opportunities…"). Same structure, new wording, consistent with the body ("can retain", not "often").
- **Tone and consistency** (`work/scripts/polish_session5.py`; backup `work/paper_before_session5_polish.tex`; cite keys unchanged):
  - Removed "gaining momentum", "In recent years", "Despite these promising results", "Looking ahead, there is a clear need", "cornerstone", "Ultimately", "show promise… under-explored", and "Advances in XAI have substantially improved".
  - Rewrote the Future-challenges intro (now links Fig. 4 → Fig. 5), the benchmarks intro, and the performance subsection opener (values are reproduced as published and are not a ranking).
  - Removed the "Reporting summary" section (it belongs to research articles, not Reviews).
- **Fact fixes:**
  - The Introduction said one LDA topic was "sparse autoencoders and localization". The actual topic words are feature/sparse/concept/autoencoders, so it now reads "sparse autoencoders and features".
  - "mid-October" became "up to the collection date (13 October 2026)".
  - Table 1 had "Hoang et al."; the paper has a single author (arXiv 2511.21291), so it is now "Hoang".
- **Core studies:**
  - Sommer 2020 (arXiv) is the same work as Athena 2022, so core studies = **116** (not 117) and the selection = 207 studies / 208 records. The xlsx row is marked "Duplicate: …"; backup in `work/XAI_MU_literature_before_dedupe.xlsx`.
  - Fig. 2a now shows 2020 core = 0, and Supp. Fig. 1 Verify/audit = 14, Vision = 10.
  - The Fig. 2b–e text corpus deliberately stays at 208 records: removing one record changed the LDA topics.
  - The Introduction now defines "core studies" and points to Supplementary Note 1 and Supplementary Table 1.
- **Supplementary:**
  - New Supplementary Note 1 (literature collection) with exact counts: OpenAlex 30 topic queries and 87 title lookups; arXiv 26 searches and 34 title lookups; 1,859 → 598 → 208 records (207 studies) → 116 core. It is stated as not a systematic review and names the sources not searched.
  - New Supplementary Table 1 (`work/scripts/make_supp_table1.py` → `overleaf_outline/supp_table1.tex`, longtable, input by supplementary.tex): 116 core studies grouped by lifecycle role, with first author (from bib when available), year (bib year when cited), title and main-text ref number (87 are cited). The model column was dropped because keyword rules mislabelled some studies (for example Gao et al. as "Other").
- **Tables:**
  - Table 1 is now titled "Representative studies…" with the line "20 of the 116 core studies…".
  - Table 2 is now "Benchmark datasets for machine unlearning", and the column "Modals" is now "Modality".
  - Tables 3 and 4 are now titled "Reported performance…" and carry a note that values are not comparable / not a ranking.
  - Table 3: the group row is now "CIFAR-10, ResNet-18". Fan's CIFAR-100 model is not stated in Table A8, so it is left unlabelled.
  - Table 4: the SEUF row gains "Cyber"; the Kim row model is "--"; the column "Recovered acc." becomes "Recovered". Column widths were adjusted.
- **Figures:**
  - Fig. 2: separate spacing for the top and bottom rows; larger word cloud; chord labels no longer overlap (data unchanged). The v1 script is kept.
  - Fig. 3 (matplotlib placeholder): clipped header fixed, overflowing "localized units" box fixed, loop arrow re-routed. The caption was rewritten to describe the actual TOFU worked example.
  - Fig. 5: box IDs now match Fig. 4 (1–7, A, B, C, plus G for the cross-cutting ring). The bands are now Evidence / Foundation models and scale / Integration and governance. The caption was updated.
- **Verification sheet:**
  - Re-extracted. Only 3 table rows changed (Hoang, Kim, SEUF); they are annotated, and all 324 rows are still signed.
  - Visible "Claude" labels were renamed to "Pre-check …"; the xlsx now contains 0 mentions. Internal files (CLAUDE.md, PROJECT_LOG.md, scripts) still mention Claude; exclude them if the repo is shared.
- Compile: main 31 pp, 157 refs, no warnings; supplementary 4 pp. Previews (`work/paper_preview.pdf`, `work/supplementary_preview.pdf`) and the zip (20 files incl. `supp_table1.tex`) were updated.
