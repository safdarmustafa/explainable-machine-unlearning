"""Supplement candidates.json with arXiv searches (core XAI x MU) and failed title lookups."""
import json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

OUT = os.path.dirname(os.path.abspath(__file__))
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

def query(q, n=100):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "max_results": n, "sortBy": "relevance"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                root = ET.fromstring(r.read())
            break
        except Exception as e:
            print("  retry", attempt, e, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    else:
        return []
    out = []
    for e in root.findall("a:entry", NS):
        aid = e.find("a:id", NS).text.strip()
        title = re.sub(r"\s+", " ", e.find("a:title", NS).text).strip()
        summ = re.sub(r"\s+", " ", e.find("a:summary", NS).text).strip()
        year = int(e.find("a:published", NS).text[:4])
        authors = [a.find("a:name", NS).text for a in e.findall("a:author", NS)]
        jref = e.find("arxiv:journal_ref", NS)
        doi = e.find("arxiv:doi", NS)
        comment = e.find("arxiv:comment", NS)
        out.append({
            "openalex": "", "title": title, "year": year,
            "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""),
            "venue": (jref.text.strip() if jref is not None else ""),
            "comment": (re.sub(r"\s+", " ", comment.text).strip() if comment is not None else ""),
            "type": "preprint", "doi": ("https://doi.org/" + doi.text.strip()) if doi is not None else "",
            "arxiv": re.sub(r"v\d+$", "", aid).replace("http://", "https://"),
            "landing": aid, "cited_by": None, "abstract": summ,
        })
    return out

CORE = [
    ("Core: XAI/attribution", 'abs:unlearning AND abs:explainable'),
    ("Core: XAI/attribution", 'abs:unlearning AND abs:explainability'),
    ("Core: XAI/attribution", 'abs:unlearning AND abs:interpretability'),
    ("Core: XAI/attribution", 'abs:unlearning AND abs:interpretable'),
    ("Core: XAI/attribution", 'abs:unlearning AND abs:attribution'),
    ("Core: XAI/attribution", 'abs:unlearning AND abs:saliency'),
    ("Core: influence", 'abs:unlearning AND abs:"influence function"'),
    ("Core: influence", 'abs:unlearning AND abs:"influence functions"'),
    ("Core: localization", 'abs:unlearning AND abs:localization'),
    ("Core: localization", 'abs:unlearning AND abs:"knowledge neurons"'),
    ("Core: SAE/mechanistic", 'abs:unlearning AND abs:"sparse autoencoder"'),
    ("Core: SAE/mechanistic", 'abs:unlearning AND abs:"sparse autoencoders"'),
    ("Core: SAE/mechanistic", 'abs:unlearning AND abs:mechanistic'),
    ("Core: SAE/mechanistic", 'abs:unlearning AND abs:circuit'),
    ("Core: SAE/mechanistic", 'abs:unlearning AND abs:circuits'),
    ("Core: representation/probing", 'abs:unlearning AND abs:probing'),
    ("Core: representation/probing", 'abs:unlearning AND abs:"residual knowledge"'),
    ("Core: representation/probing", 'abs:unlearning AND abs:"representation engineering"'),
    ("Core: MoE/experts", 'abs:unlearning AND abs:"mixture-of-experts"'),
    ("Core: concept-level", 'abs:unlearning AND abs:"concept bottleneck"'),
    ("Core: verification/audit", 'abs:unlearning AND abs:verification'),
    ("Core: verification/audit", 'abs:unlearning AND abs:auditing'),
    ("Core: recovery/robustness", 'abs:unlearning AND abs:relearning'),
    ("Core: recovery/robustness", 'abs:unlearning AND abs:"recovery"'),
    ("Core: counterfactual", 'abs:unlearning AND abs:counterfactual'),
    ("Privacy: explanations", 'abs:explanations AND abs:"membership inference"'),
]

TITLES = [
    ("Foundations: MU", "Can Bad Teaching Induce Forgetting? Unlearning in Deep Networks using an Incompetent Teacher"),
    ("Models: LLM", "Who's Harry Potter? Approximate Unlearning in LLMs"),
    ("Foundations: XAI", "Why Should I Trust You? Explaining the Predictions of Any Classifier"),
    ("Foundations: XAI", "Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models"),
    ("Foundations: XAI", "Representation Engineering: A Top-Down Approach to AI Transparency"),
    ("Foundations: XAI", "Towards Faithfully Interpretable NLP Systems: How should we define and evaluate faithfulness?"),
    ("Benchmarks", "Eight Methods to Evaluate Robust Unlearning in LLMs"),
    ("Privacy: MIA", "Membership Inference Attacks against Machine Learning Models"),
    ("Privacy: MIA", "Membership Inference Attacks From First Principles"),
    ("Privacy: MIA", "When Machine Unlearning Jeopardizes Privacy"),
    ("Privacy: explanations", "Privacy Risks of Explaining Machine Learning Models"),
    ("Privacy: explanations", "On the Privacy Risks of Model Explanations"),
    ("Core: recovery/robustness", "An Adversarial Perspective on Machine Unlearning for AI Safety"),
    ("Core: recovery/robustness", "Do Unlearning Methods Remove Information from Language Model Weights?"),
    ("Core: recovery/robustness", "Jogging the Memory of Unlearned LLMs Through Targeted Relearning Attacks"),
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
    ("Surveys", "Machine Unlearning: A Survey"),
    ("Surveys", "Machine Unlearning: Solutions and Challenges"),
    ("Surveys", "Exploring the Landscape of Machine Unlearning: A Comprehensive Survey and Taxonomy"),
    ("Governance", "Machine Unlearning Doesn't Do What You Think: Lessons for Generative AI Policy, Research, and Practice"),
    ("Foundations: MU", "Machine Unlearning of Features and Labels"),
    ("Core: XAI/attribution", "Explainable machine unlearning"),
    ("Foundations: XAI", "Towards Monosemanticity: Decomposing Language Models With Dictionary Learning"),
]

def words(s):
    return set(re.findall(r"[a-z0-9]+", (s or "").lower())) - {"a", "an", "the", "of", "for", "in", "on", "and", "to", "via", "with", "is"}

def main():
    data = json.load(open(os.path.join(OUT, "candidates.json")))
    def key(t):
        return "".join(c for c in t.lower() if c.isalnum())
    by = {key(d["title"]): d for d in data}

    def merge(rec, tag, how):
        k = key(rec["title"])
        if k in by:
            d = by[k]
            d["tags"] = sorted(set(d.get("tags", [])) | {tag})
            d["how"] = sorted(set(d.get("how", [])) | {how})
            if not d.get("arxiv"):
                d["arxiv"] = rec["arxiv"]
            if not d.get("abstract"):
                d["abstract"] = rec["abstract"]
            if rec.get("comment"):
                d["comment"] = rec["comment"]
        else:
            rec["tags"], rec["how"] = [tag], [how]
            by[k] = rec

    for tag, q in CORE:
        res = query(q, 100)
        print(f"{tag:30s} {q:55s} -> {len(res)}", file=sys.stderr)
        for r in res:
            merge(r, tag, "arxiv-search")
        time.sleep(3.5)

    for tag, t in TITLES:
        tw = words(t)
        q = " AND ".join(f"ti:{w}" for w in sorted(tw, key=len, reverse=True)[:6])
        res = query(q, 10)
        best = None
        for r in res:
            ww = words(r["title"])
            if ww and len(tw & ww) / len(tw | ww) >= 0.75:
                best = r
                break
        if best:
            merge(best, tag, "title-lookup")
            print("found:", best["title"][:90], file=sys.stderr)
        else:
            print("NOT ON ARXIV:", t, file=sys.stderr)
        time.sleep(3.5)

    json.dump(list(by.values()), open(os.path.join(OUT, "candidates.json"), "w"), indent=1)
    print("TOTAL unique:", len(by), file=sys.stderr)

if __name__ == "__main__":
    main()
