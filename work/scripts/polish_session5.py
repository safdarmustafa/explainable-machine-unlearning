"""Session 5 (15 Oct 2026): abstract rewritten fresh; tone and consistency fixes; table captions;
core-study definition; Reporting summary removed. Exact-string replacements only."""
import re, sys
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/paper.tex"
s = open(P).read(); orig = s
E = []  # (old, new)

# ---------------- abstract (written fresh; template structure kept)
a = s.index("\\begin{abstract}\n\\noindent\n") + len("\\begin{abstract}\n\\noindent\n")
b = s.index("\\end{abstract}")
E.append((s[a:b], """Machine unlearning removes the influence of selected training data,
concepts or knowledge from a trained model without retraining it from
scratch. Privacy regulation, copyright disputes and the safety of large
models have made this capability a practical requirement, but whether a
model has actually forgotten is difficult to establish from its outputs
alone. Explainable and interpretable artificial intelligence (AI) offers a
way to examine this question, because it exposes the features, training
examples, concepts, parameters and circuits that shape model behaviour.
This Review examines how explainability is used across the unlearning
lifecycle, namely to localize the target, to guide the intervention and to
verify and stress-test the result. Feature attribution and saliency,
influence functions, concept-based methods and mechanistic
interpretability, including sparse autoencoders, expert attribution and
circuit analysis, are discussed together with the benchmarks on which they
are evaluated. The reviewed evidence shows that models that pass
output-level tests can retain the target in their internal representations
or recover it after brief fine-tuning, and that a changed explanation does
not by itself establish removal. Open problems in explanation faithfulness,
causal localization, privacy-preserving auditing and evaluation at the
scale of foundation models are outlined, and explanations are positioned as
one component of a broader and auditable body of evidence of forgetting.
"""))

# ---------------- introduction
E.append(("""Advances in XAI have substantially improved the ability to interrogate
trained models. Local surrogate""", """Explainable AI provides several tools for interrogating trained models.
Local surrogate"""))
E.append(("""Figure~\\ref{fig:landscape} provides a statistical overview of research on
machine unlearning and its intersection with explainability, compiled
from the literature collected for this Review. Machine-unlearning
publications in this collection increased from 30 in 2020 to 414 in 2025,
with a further 519 published in 2026 up to mid-October. Studies that use
explainability as a substantive component of unlearning are concentrated
in the most recent period: of the 117 such studies identified, 95 appeared
in 2025 or 2026.""", """Figure~\\ref{fig:landscape} gives a statistical overview of the literature
collected for this Review from OpenAlex and arXiv on 13 October 2026
(Supplementary Note~1). Machine-unlearning publications in this collection
increased from 30 in 2020 to 414 in 2025, with a further 519 in 2026 up to
the collection date. Studies in which an explanation method is used to
localize, guide, monitor, diagnose, verify or stress-test unlearning, or in
which unlearning is used to explain a model, are referred to here as core
studies. Of the 117 core studies identified (Supplementary Table~1), 95
appeared in 2025 or 2026."""))

# ---------------- XAI-for-MU section
E.append(("""lifecycle. Specific methods, models, datasets and other relevant details
are summarized in Table~\\ref{tab:studies}.""", """lifecycle. Representative studies, with their methods, targets, datasets,
models and evaluation strategies, are summarized in Table~\\ref{tab:studies},
and all 117 core studies are listed in Supplementary Table~1."""))
E.append(("""and~\\ref{tab:perfllm}. The distribution of the 117 core studies by
lifecycle role and model type is additionally summarized in
Supplementary Fig.~1.""", """and~\\ref{tab:perfllm}. The distribution of the core studies by lifecycle
role and model type is shown in Supplementary Fig.~1."""))
E.append(("""interventions.\\cite{ashuach2026crisp} Despite these promising results, the
causal value of localization remains contested.""", """interventions.\\cite{ashuach2026crisp} The causal value of localization
nevertheless remains contested."""))
E.append(("""The integrated use of explainability across several lifecycle stages has
been gaining momentum, but it faces challenges similar to those of
verification alone,""", """Studies that use explainability at several lifecycle stages face
challenges similar to those of verification alone,"""))
E.append(("""In recent years, mechanistic interpretability has been used to connect
these stages.""", """Mechanistic interpretability has been used to connect these stages."""))

# ---------------- benchmarks
E.append(("""To enhance research accessibility, publicly available benchmarks for
machine unlearning were collected and summarized from diverse literature
sources. The curation documents the key characteristics of each
benchmark, including the type of unlearning target (for example, classes,
fictitious authors, hazardous knowledge or artistic styles), the modality
(image, text or image--text), the scale of the forget and retain sets and
the evaluation protocol that each benchmark prescribes.""", """Publicly available benchmarks for machine unlearning are summarized in
this section. For each benchmark, Table~\\ref{tab:datasets} records the
type of unlearning target (for example, classes, fictitious authors,
hazardous knowledge or artistic styles), the year of release, the size of
the dataset, the modality (image, text or image--text) and the evaluation
metrics that the benchmark prescribes."""))
E.append(("""Table~\\ref{tab:datasets} provides a structured summary of these
benchmarks, categorized by model family and modality. This compilation
enables rapid comparison of technical approaches across different
unlearning targets and settings, while preserving the original sources for
reproducibility. Few benchmarks""", """The benchmarks are grouped by model family, and each entry links to the
official release where one could be verified. Few benchmarks"""))
E.append(("""This subsection presents a comparative analysis of explainability-based
unlearning methods on classification and language-model benchmarks. On
classification and vision benchmarks""", """Tables~\\ref{tab:perfvision} and~\\ref{tab:perfllm} collect results reported
for explainability-based unlearning methods. Because the studies differ in
model, forget split and metric, the values are reproduced as published and
illustrate patterns rather than rank methods. On classification and vision
benchmarks"""))

# ---------------- future challenges
E.append(("""This Review summarizes the current state of explainable and
interpretable machine unlearning and highlights advances in localization,
explanation-guided intervention and representation-level verification.
Despite this progress, several critical challenges continue to limit the
use of explainability as trustworthy evidence of forgetting. To bridge
this gap, the key obstacles are identified below and future research
directions are proposed. Figure~\\ref{fig:challenges} provides an overview
of these challenges, which are discussed in detail in the following
subsections.""", """Explainability has improved the localization of unlearning targets, the
design of targeted interventions and the verification of forgetting at the
level of internal representations. Several obstacles still prevent
explanations from serving as dependable evidence of forgetting. These
obstacles are summarized in Fig.~\\ref{fig:challenges} and discussed below,
together with the research directions that follow from them
(Fig.~\\ref{fig:roadmap})."""))
E.append(("""Looking ahead, there is a clear need to evaluate whether explainability
improves human judgements about unlearning.""", """It also remains to be established whether explainability improves human
judgements about unlearning."""))
E.append(("""Finally, governance will remain a cornerstone of trustworthy unlearning.""",
          """Finally, governance determines how technical evidence of forgetting can be
used."""))
E.append(("""Figure~\\ref{fig:roadmap} places these channels at the centre of the open
directions identified in this section.""", """Figure~\\ref{fig:roadmap} places these channels at the centre of the
research directions that follow from the challenges in
Fig.~\\ref{fig:challenges}."""))

# ---------------- conclusion
E.append(("""contributes to this shift by localizing target knowledge, guiding
selective interventions, monitoring and diagnosing unlearned models, and
verifying and stress-testing forgetting claims. Although advances such as
weight saliency, sparse-autoencoder features, expert attribution and
circuit-level analysis show promise, their causal validity and their
value as verification evidence remain relatively under-explored.""", """contributes to this shift by localizing target knowledge, guiding
selective interventions, monitoring and diagnosing unlearned models, and
verifying and stress-testing forgetting claims. Weight saliency,
sparse-autoencoder features, expert attribution and circuit-level analysis
have improved targeted unlearning, but their causal validity and their
value as verification evidence are not yet established."""))
E.append(("""explainable unlearning, recovery-aware and continual evaluation,
privacy-preserving audit explanations and human-centred auditing will be
essential for building trustworthy systems. Ultimately, explainability
should be treated""", """explainable unlearning, recovery-aware and continual evaluation,
privacy-preserving audit explanations and human-centred auditing are the
main directions for further work. Explainability should therefore be
treated"""))

# ---------------- back matter
E.append(("""% =====================================================================
\\section*{Reporting summary}
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.

""", """% =====================================================================
"""))

# ---------------- tables
E.append(("""\\caption{\\textbf{Explainable AI for machine unlearning in this Review.}
""", """\\caption{\\textbf{Representative studies of explainable AI for machine unlearning.}
The table shows 20 of the 117 core studies, chosen to illustrate each group discussed in the text; all core studies are listed in Supplementary Table~1.
"""))
E.append(("""\\caption{\\textbf{Database development for machine unlearning.}""",
          """\\caption{\\textbf{Benchmark datasets for machine unlearning.}"""))
E.append(("""\\hd{Number of samples} & \\hd{Modals} &""", """\\hd{Number of samples} & \\hd{Modality} &"""))
E.append(("""\\caption{\\textbf{Performance comparisons between explainability-based unlearning methods on classification and vision benchmarks.}
Each cell gives the unlearned model / the retrained reference model, in \\%.""",
"""\\caption{\\textbf{Reported performance of explainability-based unlearning methods on classification and vision benchmarks.}
Values are reproduced from each source; rows differ in setting and are not intended as a ranking. Each cell gives the unlearned model / the retrained reference model, in \\%."""))
E.append(("""\\caption{\\textbf{Performance comparisons between explainability-based unlearning methods on language-model benchmarks.}
a, TOFU; b, WMDP.""", """\\caption{\\textbf{Reported performance of explainability-based unlearning methods on language-model benchmarks.}
a, TOFU; b, WMDP. Values are reproduced from each source; rows differ in model, forget split or WMDP subset and are not directly comparable."""))
E.append(("""SAE token importance; 1\\% forget & 0.99 & 0.61""", """SAE token importance; --; 1\\% forget & 0.99 & 0.61"""))
E.append(("""GA + SEUF; Qwen1.5-MoE-A2.7B-Chat & 29.87""", """GA + SEUF; Qwen1.5-MoE-A2.7B-Chat; Cyber & 29.87"""))

for old, new in E:
    if s.count(old) != 1:
        sys.exit(f"NOT UNIQUE ({s.count(old)}): {old[:70]!r}")
    s = s.replace(old, new)
keys = lambda t: sorted(k.strip() for c in re.findall(r"\\cite[a-z]*\{([^}]*)\}", t) for k in c.split(","))
assert keys(s) == keys(orig), "citation keys changed"
assert s.rstrip().endswith("\\end{document}")
assert "---" not in re.sub(r"%.*", "", s), "em-dash"
open(P, "w").write(s)
print("applied", len(E), "edits; lines", len(orig.splitlines()), "->", len(s.splitlines()))
