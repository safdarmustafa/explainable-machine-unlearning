import re, sys
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/paper.tex"
s = open(P).read(); orig = s
E = [
# R-11 / C-3
("""In parallel,
large language models (LLMs) have been shown to memorize and reproduce
sensitive and copyrighted text\\cite{maini2024tofu,shi2025muse} and to
retain knowledge relevant to biological, chemical and cyber
weapons.\\cite{li2024wmdp}""",
"""In parallel,
the capacity of large language models (LLMs) to memorize and reproduce
sensitive and copyrighted text has motivated dedicated unlearning
benchmarks,\\cite{maini2024tofu,shi2025muse} and such models have been shown
to retain knowledge relevant to biological, chemical and cyber
weapons.\\cite{li2024wmdp}"""),
# R-15 / C-7
("""unlearned.\\cite{wang2024data} The main limitations of this modality are
its computational cost and the fragility of influence approximations in
deep, non-convex networks.""",
"""unlearned.\\cite{wang2024data} The main limitations of this modality are
its computational cost and its reliance on differentiability and
convexity assumptions that deep networks do not
satisfy.\\cite{koh2017understanding}"""),
# R-20
("""certified
unlearning bounds the divergence between $M_u$ and $M_r$ under stated
assumptions,\\cite{guo2020certified}""",
"""certified
unlearning bounds, in the sense of differential privacy, how
distinguishable $M_u$ is from $M_r$ under stated
assumptions,\\cite{guo2020certified}"""),
# R-15 / C-5
("""for a suitable distance $d$, is the quantity that most explanation-based
verification methods measure, either implicitly or explicitly.""",
"""for a suitable distance $d$, is the quantity that explanation-based
verification methods measure, either implicitly or explicitly, for example
as changes in heatmap coverage, attention shift or the attention assigned
to trigger regions.\\cite{vidal2025verifying,hoang2025illuminating}"""),
# R-18 (GA, NPO)
("""such as
  gradient ascent on the forget set or preference-based objectives, are""",
"""such as
  gradient ascent (GA) on the forget set or negative preference
  optimization (NPO), are"""),
# R-15 / C-8
("""on control tasks.\\cite{ilharco2023editing} The approach is inexpensive
  and composable, but it acts on an entire fine-tuned behaviour rather
  than on individual samples. Because the task vector is a direction in
  weight space, it can also be inspected to identify the components that
  carry the removed behaviour.""",
"""on control tasks.\\cite{ilharco2023editing} The approach is inexpensive
  and composable, but it acts on an entire fine-tuned behaviour rather
  than on individual samples."""),
# R-18 (RMU)
("""or larger than, those of representation misdirection,\\cite{farrell2024applying}""",
"""or larger than, those of representation misdirection for unlearning
(RMU),\\cite{farrell2024applying}"""),
# R-15 / C-6
("""faithfulness. Most studies use explainability at a single stage, and only
a few connect localization, intervention and verification within one
framework.""",
"""faithfulness. Of the 116 core studies collected for this Review, 10 were
classified as integrating explainability across several lifecycle stages
(Supplementary Table~1)."""),
# R-05
("""and unlearning a generated image
reveals the training images that influenced
it.\\cite{wang2024data,choi2025large,murata2026guda}""",
"""and unlearning a generated sample
reveals the training data that influenced it, for both images and
music.\\cite{wang2024data,choi2025large,murata2026guda}"""),
# R-11 / C-9
("""I2P,
a set of 4,703 real-world prompts paired with inappropriateness scores, is
widely used to test whether unsafe concepts such as nudity and violence
have been erased from text-to-image models.\\cite{schramowski2023safe}""",
"""I2P,
a set of 4,703 real-world prompts paired with inappropriateness
scores,\\cite{schramowski2023safe} has been used to test whether unsafe
concepts such as nudity have been erased from text-to-image
models.\\cite{fan2023salun}"""),
# R-11 / C-4
("""accuracy, test accuracy and membership-inference success. Only a minority
of studies also report representation-level metrics, which frequently
reveal residual class structure that output metrics do
not.\\cite{gao2026illusion,cosma2026ruler}""",
"""accuracy, test accuracy and membership-inference success. Only four of
the 20 studies in Table~\\ref{tab:studies} report representation-level
evaluation, and where such metrics are reported they frequently reveal
residual information that output metrics do
not.\\cite{gao2026illusion,cosma2026ruler}"""),
# R-18 (MMLU)
("""accuracy on WMDP, with MMLU as a measure of retained ability.""",
"""accuracy on WMDP, with accuracy on the Massive Multitask Language
Understanding (MMLU) benchmark as a measure of retained ability."""),
# R-15 / C-10 and R-11 / C-2
("""evaluations consider a single request. Sequential settings may compound
utility loss, and whether explanations remain stable across repeated
requests is an open question. SAE-based methods have shown advantages
over gradient-based unlearning,\\cite{muhamed2025saes} including when
concepts are removed successively.\\cite{cassano2025saemnesia}""",
"""evaluations consider a single request. Existing algorithms often fail to
accommodate successive unlearning requests without degrading
utility,\\cite{shi2025muse} and whether explanations remain stable across
repeated requests is an open question. SAE-based methods have shown
advantages over gradient-based unlearning,\\cite{muhamed2025saes} and a
supervised SAE method has outperformed an unsupervised SAE baseline when
concepts were removed successively.\\cite{cassano2025saemnesia}"""),
# R-13
("""Values are reproduced from each source; rows differ in setting and are not intended as a ranking. Each cell gives the unlearned model / the retrained reference model, in \\%.""",
"""Values are reproduced from each source; rows differ in setting and are not intended as a ranking. Each cell gives the unlearned model / the retrained reference model, in \\%. Under random-data forgetting the retrained model itself retains high accuracy on the forgotten samples, so forget accuracy close to that of the reference indicates successful forgetting; under class forgetting the reference value is 0\\%."""),
]
for a, b in E:
    if s.count(a) != 1: sys.exit(f"NOT UNIQUE ({s.count(a)}): {a[:70]!r}")
    s = s.replace(a, b)
keys = lambda t: set(k.strip() for c in re.findall(r"\\cite[a-z]*\{([^}]*)\}", t) for k in c.split(","))
assert keys(s) == keys(orig), keys(s) ^ keys(orig)
assert s.rstrip().endswith("\\end{document}")
assert "---" not in re.sub(r"%.*", "", s)
open(P, "w").write(s); print("applied", len(E))
