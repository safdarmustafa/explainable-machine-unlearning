"""Collect candidate papers for the XAI x Machine Unlearning narrative review from OpenAlex."""
import json, time, urllib.parse, urllib.request, sys, os

OUT = os.path.dirname(os.path.abspath(__file__))
API = "https://api.openalex.org/works"
SEL = "id,title,publication_year,primary_location,locations,doi,cited_by_count,type,abstract_inverted_index,authorships,referenced_works,ids"

def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            print("  retry", attempt, e, file=sys.stderr)
            time.sleep(3 + attempt * 3)
    return {"results": []}

UNL = '("machine unlearning" OR "unlearning" OR "selective forgetting" OR "concept erasure" OR "knowledge unlearning" OR "certified removal" OR "data deletion")'

# (section tag, boolean query on title+abstract, pages of 50, sort)
QUERIES = [
    # ---- Core XAI x MU intersection ----
    ("Core: XAI/attribution", UNL + ' AND (explainab* OR "explainable AI" OR XAI OR interpretab*)', 4, "relevance_score:desc"),
    ("Core: XAI/attribution", UNL + ' AND (attribution OR saliency OR "feature importance" OR SHAP OR "Grad-CAM" OR "integrated gradients")', 2, "relevance_score:desc"),
    ("Core: influence", UNL + ' AND ("influence function" OR "influence functions" OR "data attribution" OR "training data attribution")', 2, "relevance_score:desc"),
    ("Core: localization", UNL + ' AND (localization OR localize OR "knowledge neurons" OR "parameter attribution" OR "weight saliency" OR "salient parameters")', 2, "relevance_score:desc"),
    ("Core: SAE/mechanistic", UNL + ' AND ("sparse autoencoder" OR "sparse autoencoders" OR "mechanistic interpretability" OR circuit OR circuits OR "neuron-level")', 2, "relevance_score:desc"),
    ("Core: representation/probing", UNL + ' AND (probing OR probe OR "representation engineering" OR "residual knowledge" OR "linear probe" OR "representation misdirection")', 2, "relevance_score:desc"),
    ("Core: concept-level", UNL + ' AND (concept OR concepts) AND (interpretab* OR "concept bottleneck" OR "concept activation" OR TCAV)', 1, "relevance_score:desc"),
    ("Core: MoE/experts", UNL + ' AND ("mixture of experts" OR "mixture-of-experts" OR expert attribution)', 1, "relevance_score:desc"),
    ("Core: verification/audit", UNL + ' AND (verification OR verify OR verifying OR audit OR auditing OR "proof of unlearning")', 3, "relevance_score:desc"),
    ("Core: recovery/robustness", UNL + ' AND (relearning OR "recovery attack" OR "knowledge recovery" OR jailbreak OR "adversarial" OR "robust unlearning")', 2, "relevance_score:desc"),
    ("Core: counterfactual", UNL + ' AND (counterfactual OR "recourse")', 1, "relevance_score:desc"),
    ("Core: evaluation", UNL + ' AND (evaluation OR evaluating OR metric OR metrics) AND (forgetting OR "forget set")', 2, "relevance_score:desc"),
    # ---- Foundations / surveys ----
    ("Foundations: MU", '"machine unlearning"', 2, "cited_by_count:desc"),
    ("Surveys", UNL + ' AND (survey OR review OR "systematization of knowledge" OR SoK)', 2, "relevance_score:desc"),
    ("Surveys: XAI", '("explainable artificial intelligence" OR "explainable AI" OR interpretability) AND (survey OR review)', 1, "cited_by_count:desc"),
    # ---- Benchmarks ----
    ("Benchmarks", UNL + ' AND (benchmark OR benchmarks)', 2, "relevance_score:desc"),
    ("Privacy: MIA", UNL + ' AND ("membership inference")', 2, "relevance_score:desc"),
    # ---- Models / modalities ----
    ("Models: LLM", UNL + ' AND ("large language model" OR "large language models" OR LLM OR LLMs)', 3, "cited_by_count:desc"),
    ("Models: diffusion/generative", UNL + ' AND (diffusion OR "text-to-image" OR generative)', 2, "cited_by_count:desc"),
    ("Models: graph", UNL + ' AND (graph OR GNN)', 1, "cited_by_count:desc"),
    ("Models: federated", UNL + ' AND (federated)', 1, "cited_by_count:desc"),
    ("Models: recommender", UNL + ' AND (recommender OR recommendation)', 1, "cited_by_count:desc"),
    ("Models: vision/CNN", UNL + ' AND ("image classification" OR CNN OR "computer vision" OR "vision transformer")', 1, "cited_by_count:desc"),
    ("Models: multimodal", UNL + ' AND (multimodal OR "vision-language" OR MLLM)', 1, "cited_by_count:desc"),
    ("Models: tabular/classical", UNL + ' AND ("decision tree" OR "random forest" OR "linear model" OR "logistic regression" OR "support vector" OR tabular)', 1, "cited_by_count:desc"),
    ("Models: RAG/agents", UNL + ' AND ("retrieval-augmented" OR "retrieval augmented" OR agent OR agents OR "in-context")', 1, "relevance_score:desc"),
    # ---- Security / governance ----
    ("Governance", UNL + ' AND ("right to be forgotten" OR GDPR OR regulation OR legal OR compliance)', 2, "relevance_score:desc"),
    ("Privacy: explanations", '("model explanations" OR explanations OR "explainable") AND ("membership inference" OR "privacy risk" OR "privacy leakage" OR "model inversion")', 1, "cited_by_count:desc"),
    ("Security: threats", UNL + ' AND (attack OR attacks OR poisoning OR backdoor OR "malicious")', 1, "cited_by_count:desc"),
    ("Continual/sequential", UNL + ' AND (continual OR sequential OR "repeated deletion")', 1, "relevance_score:desc"),
]

# Seminal works looked up by exact title (foundation / background references)
TITLES = [
    ("Foundations: MU", "Towards Making Systems Forget with Machine Unlearning"),
    ("Foundations: MU", "Machine Unlearning"),  # Bourtoule SISA
    ("Foundations: MU", "Making AI Forget You: Data Deletion in Machine Learning"),
    ("Foundations: MU", "Certified Data Removal from Machine Learning Models"),
    ("Foundations: MU", "Eternal Sunshine of the Spotless Net: Selective Forgetting in Deep Networks"),
    ("Foundations: MU", "Amnesiac Machine Learning"),
    ("Foundations: MU", "Towards Unbounded Machine Unlearning"),
    ("Foundations: MU", "Model Sparsity Can Simplify Machine Unlearning"),
    ("Foundations: MU", "SalUn: Empowering Machine Unlearning via Gradient-based Weight Saliency in Both Image Classification and Generation"),
    ("Foundations: MU", "Remember What You Want to Forget: Algorithms for Machine Unlearning"),
    ("Foundations: MU", "Descent-to-Delete: Gradient-Based Methods for Machine Unlearning"),
    ("Foundations: MU", "Unrolling SGD: Understanding Factors Influencing Machine Unlearning"),
    ("Foundations: MU", "On the Necessity of Auditable Algorithmic Definitions for Machine Unlearning"),
    ("Foundations: MU", "Fast Yet Effective Machine Unlearning"),
    ("Foundations: MU", "Can Bad Teaching Induce Forgetting? Unlearning in Deep Networks Using an Incompetent Teacher"),
    ("Foundations: MU", "Zero-Shot Machine Unlearning"),
    ("Foundations: MU", "Approximate Data Deletion from Machine Learning Models"),
    ("Models: LLM", "Who's Harry Potter? Approximate Unlearning in LLMs"),
    ("Models: LLM", "Knowledge Unlearning for Mitigating Privacy Risks in Language Models"),
    ("Models: LLM", "Large Language Model Unlearning"),
    ("Models: LLM", "Negative Preference Optimization: From Catastrophic Collapse to Effective Unlearning"),
    ("Models: LLM", "Rethinking Machine Unlearning for Large Language Models"),
    ("Models: diffusion/generative", "Erasing Concepts from Diffusion Models"),
    ("Models: diffusion/generative", "Ablating Concepts in Text-to-Image Diffusion Models"),
    ("Models: diffusion/generative", "Forget-Me-Not: Learning to Forget in Text-to-Image Diffusion Models"),
    ("Models: diffusion/generative", "Unified Concept Editing in Diffusion Models"),
    ("Models: graph", "Graph Unlearning"),
    ("Models: graph", "GNNDelete: A General Strategy for Unlearning in Graph Neural Networks"),
    ("Models: federated", "FedEraser: Enabling Efficient Client-Level Data Removal from Federated Learning Models"),
    ("Models: recommender", "Recommendation Unlearning"),
    ("Foundations: XAI", "\"Why Should I Trust You?\": Explaining the Predictions of Any Classifier"),
    ("Foundations: XAI", "A Unified Approach to Interpreting Model Predictions"),
    ("Foundations: XAI", "Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization"),
    ("Foundations: XAI", "Axiomatic Attribution for Deep Networks"),
    ("Foundations: XAI", "Understanding Black-box Predictions via Influence Functions"),
    ("Foundations: XAI", "Interpretability Beyond Feature Attribution: Quantitative Testing with Concept Activation Vectors (TCAV)"),
    ("Foundations: XAI", "Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead"),
    ("Foundations: XAI", "Deep Inside Convolutional Networks: Visualising Image Classification Models and Saliency Maps"),
    ("Foundations: XAI", "Sanity Checks for Saliency Maps"),
    ("Foundations: XAI", "Towards A Rigorous Science of Interpretable Machine Learning"),
    ("Foundations: XAI", "Counterfactual Explanations Without Opening the Black Box: Automated Decisions and the GDPR"),
    ("Foundations: XAI", "Estimating Training Data Influence by Tracing Gradient Descent"),
    ("Foundations: XAI", "TRAK: Attributing Model Behavior at Scale"),
    ("Foundations: XAI", "Concept Bottleneck Models"),
    ("Foundations: XAI", "Locating and Editing Factual Associations in GPT"),
    ("Foundations: XAI", "Knowledge Neurons in Pretrained Transformers"),
    ("Foundations: XAI", "Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models"),
    ("Foundations: XAI", "Sparse Autoencoders Find Highly Interpretable Features in Language Models"),
    ("Foundations: XAI", "Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small"),
    ("Foundations: XAI", "Probing Classifiers: Promises, Shortcomings, and Advances"),
    ("Foundations: XAI", "Representation Engineering: A Top-Down Approach to AI Transparency"),
    ("Foundations: XAI", "Explainable Artificial Intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI"),
    ("Foundations: XAI", "Towards Faithfully Interpretable NLP Systems: How Should We Define and Evaluate Faithfulness?"),
    ("Foundations: XAI", "LEACE: Perfect linear concept erasure in closed form"),
    ("Foundations: XAI", "Null It Out: Guarding Protected Attributes by Iterative Nullspace Projection"),
    ("Benchmarks", "TOFU: A Task of Fictitious Unlearning for LLMs"),
    ("Benchmarks", "MUSE: Machine Unlearning Six-Way Evaluation for Language Models"),
    ("Benchmarks", "The WMDP Benchmark: Measuring and Reducing Malicious Use With Unlearning"),
    ("Benchmarks", "UnlearnCanvas: Stylized Image Dataset for Enhanced Machine Unlearning Evaluation in Diffusion Models"),
    ("Benchmarks", "Eight Methods to Evaluate Robust Unlearning in LLMs"),
    ("Privacy: MIA", "Membership Inference Attacks Against Machine Learning Models"),
    ("Privacy: MIA", "Membership Inference Attacks From First Principles"),
    ("Privacy: MIA", "When Machine Unlearning Jeopardizes Privacy"),
    ("Privacy: explanations", "Privacy Risks of Explaining Machine Learning Models"),
    ("Privacy: explanations", "On the Privacy Risks of Model Explanations"),
    ("Core: recovery/robustness", "An Adversarial Perspective on Machine Unlearning for AI Safety"),
    ("Core: recovery/robustness", "Do Unlearning Methods Remove Information from Language Model Weights?"),
    ("Core: recovery/robustness", "Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning"),
    ("Core: representation/probing", "Intrinsic Evaluation of Unlearning Using Parametric Knowledge Traces"),
    ("Core: verification/audit", "Towards Probabilistic Verification of Machine Unlearning"),
    ("Core: verification/audit", "Verifying Machine Unlearning with Explainable AI"),
    ("Core: verification/audit", "Towards Reliable Forgetting: A Survey on Machine Unlearning Verification"),
    ("Core: SAE/mechanistic", "SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders"),
    ("Core: SAE/mechanistic", "Applying sparse autoencoders to unlearn knowledge in language models"),
    ("Core: SAE/mechanistic", "Mechanistic Unlearning: Robust Knowledge Unlearning and Editing via Mechanistic Localization"),
    ("Core: SAE/mechanistic", "A Mechanistic Perspective and Circuit-Guided Difficulty Metric for Unlearning"),
    ("Core: MoE/experts", "SEUF: Is Unlearning One Expert Enough for Mixture-of-Experts LLMs?"),
    ("Core: localization", "Does Localization Inform Unlearning? A Rigorous Examination of Local Parameter Attribution for Knowledge Unlearning in Language Models"),
    ("Core: localization", "Dissecting Fine-Tuning Unlearning in Large Language Models"),
    ("Surveys", "A Survey of Machine Unlearning"),
    ("Surveys", "From Forgetting to Future: A Survey of Machine Unlearning Approaches"),
    ("Surveys", "Machine Unlearning: A Survey"),
    ("Surveys", "Machine Unlearning: Solutions and Challenges"),
    ("Surveys", "Exploring the Landscape of Machine Unlearning: A Comprehensive Survey and Taxonomy"),
    ("Governance", "Algorithms that remember: model inversion attacks and data protection law"),
    ("Governance", "Machine Unlearning Doesn't Do What You Think: Lessons for Generative AI Policy, Research, and Practice"),
    ("Foundations: XAI", "PRISMA extension for scoping reviews (PRISMA-ScR): checklist and explanation"),
]

SEEDS = [  # core seed titles from the outline, for snowballing
    "Verifying Machine Unlearning with Explainable AI",
    "SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders",
    "SEUF: Is Unlearning One Expert Enough for Mixture-of-Experts LLMs?",
    "Does Localization Inform Unlearning? A Rigorous Examination of Local Parameter Attribution for Knowledge Unlearning in Language Models",
    "A Mechanistic Perspective and Circuit-Guided Difficulty Metric for Unlearning",
    "Mechanistic Unlearning: Robust Knowledge Unlearning and Editing via Mechanistic Localization",
    "Towards Reliable Forgetting: A Survey on Machine Unlearning Verification",
]

def abstract(inv):
    if not inv:
        return ""
    pos = {}
    for w, idxs in inv.items():
        for i in idxs:
            pos[i] = w
    return " ".join(pos[i] for i in sorted(pos))

store = {}

def add(w, tag, how):
    if not w or not w.get("title"):
        return
    k = w["id"]
    if k not in store:
        store[k] = {"w": w, "tags": set(), "how": set()}
    store[k]["tags"].add(tag)
    store[k]["how"].add(how)

def norm(s):
    return "".join(c for c in (s or "").lower() if c.isalnum())

if __name__ == "__main__":
    for tag, q, pages, sort in QUERIES:
        for p in range(1, pages + 1):
            d = get({"filter": f"title_and_abstract.search:{q}", "per-page": 50, "page": p, "sort": sort, "select": SEL})
            res = d.get("results", [])
            print(f"{tag:32s} p{p} -> {len(res)} (total {d.get('meta',{}).get('count')})", file=sys.stderr)
            for w in res:
                add(w, tag, "search")
            if len(res) < 50:
                break
            time.sleep(0.3)

    title_hits = {}
    for tag, t in TITLES:
        d = get({"search": t.replace(":", " ").replace('"', ""), "per-page": 10, "select": SEL})
        best = None
        for w in d.get("results", []):
            if norm(w.get("title")) == norm(t):
                if best is None or (w.get("cited_by_count") or 0) > (best.get("cited_by_count") or 0):
                    best = w
        if best:
            add(best, tag, "title-lookup")
            title_hits[t] = best["id"]
        else:
            print("  NOT FOUND:", t, file=sys.stderr)
        time.sleep(0.2)

    # Snowball from seeds
    for t in SEEDS:
        wid = title_hits.get(t)
        if not wid:
            print("  seed missing:", t, file=sys.stderr)
            continue
        short = wid.rsplit("/", 1)[-1]
        # forward: works citing the seed
        d = get({"filter": f"cites:{short}", "per-page": 100, "select": SEL})
        for w in d.get("results", []):
            add(w, "Snowball (cites core seed)", "forward:" + t[:40])
        # backward: works the seed references
        refs = store[wid]["w"].get("referenced_works") or []
        for i in range(0, len(refs), 50):
            chunk = "|".join(r.rsplit("/", 1)[-1] for r in refs[i:i + 50])
            d = get({"filter": f"openalex:{chunk}", "per-page": 50, "select": SEL})
            for w in d.get("results", []):
                add(w, "Snowball (cited by core seed)", "backward:" + t[:40])
        time.sleep(0.3)

    out = []
    for k, v in store.items():
        w = v["w"]
        loc = w.get("primary_location") or {}
        src = (loc.get("source") or {}).get("display_name") or ""
        # Prefer a non-arXiv venue if any location has one
        venue = src
        for l in w.get("locations") or []:
            s = (l.get("source") or {}).get("display_name") or ""
            if s and "arxiv" not in s.lower() and "ssrn" not in s.lower() and "zenodo" not in s.lower():
                venue = s
                break
        arxiv = ""
        for l in w.get("locations") or []:
            u = l.get("landing_page_url") or ""
            if "arxiv.org" in u:
                arxiv = u
                break
        authors = [a.get("author", {}).get("display_name", "") for a in (w.get("authorships") or [])]
        out.append({
            "openalex": k, "title": w["title"], "year": w.get("publication_year"),
            "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""),
            "venue": venue, "type": w.get("type"), "doi": w.get("doi") or "", "arxiv": arxiv,
            "landing": loc.get("landing_page_url") or "",
            "cited_by": w.get("cited_by_count") or 0,
            "tags": sorted(v["tags"]), "how": sorted(v["how"]),
            "abstract": abstract(w.get("abstract_inverted_index")),
        })
    json.dump(out, open(os.path.join(OUT, "candidates.json"), "w"), indent=1)
    print("TOTAL unique:", len(out), file=sys.stderr)
