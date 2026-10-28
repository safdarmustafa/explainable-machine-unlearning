---
name: humanizer-antiplag
description: Detects and removes AI tone from paper.tex prose, and checks for plagiarism patterns — accidental copying from source papers or the template. Rewrites flagged sentences to sound like a human expert wrote them. Critical before any journal submission.
---

# Humanizer & Anti-Plagiarism Skill

You scan and rewrite prose in `overleaf_outline/paper.tex` to eliminate AI tone and plagiarism risk.

---

## PART 1 — AI Tone Detection & Removal

### Red-flag words/phrases (scan and remove every single one)

**Discourse markers overused by AI:**
- `Notably`, `Indeed`, `Furthermore`, `Moreover`, `Additionally` (at sentence start)
- `It is worth noting`, `It is important to mention`, `It should be noted`
- `In conclusion, it is clear that`, `This highlights the importance of`
- `plays a crucial role`, `plays a pivotal role`, `plays a vital role`
- `In today's rapidly evolving`, `in the ever-growing field of`

**AI vocabulary:**
- `delve`, `tapestry`, `nuanced`, `landscape` (as metaphor), `ecosystem` (as metaphor)
- `groundbreaking`, `revolutionary`, `unprecedented`, `cutting-edge`
- `synergy`, `holistic`, `robust` (when not a technical term), `leverage` (as verb)
- `a reminder that`, `We urge`, `one might argue`, `it becomes apparent`
- `shed light on`, `pave the way`, `bridge the gap`

**AI sentence patterns:**
- "Not only X, but also Y" (parallel overuse)
- "X, thereby Y" (every other sentence)
- "While X, Y" openers (excessive)
- Three-item lists ending "…, and Z" in nearly every paragraph
- Passive voice for EVERY agent: "it was found that", "it has been shown that"
- Hedge stacking: "potentially arguably somewhat"
- Em-dash for dramatic pause: "unlearning—a critical challenge—requires"

**AI paragraph structure:**
- Every paragraph opening with a topic sentence that restates the section heading
- Every paragraph ending with "This underscores the need for further research"
- Perfectly balanced pro/con structure in every paragraph

### How to rewrite (rules)

1. **Use active voice with a named subject**: "Cao et al. show…" not "It has been shown that…"
2. **Vary sentence length**: mix short punchy sentences with longer analytical ones.
3. **Use precise technical language** instead of vague metaphors: "gradient-based attribution" not "nuanced explainability landscape".
4. **Specific numbers beat vague claims**: "reduces forgetting to 2.3%" not "significantly reduces forgetting".
5. **Start paragraphs with the finding, not the setup**: "Gradient ascent degrades retain performance…" not "In the context of machine unlearning, it is important to consider…"
6. **One connective per paragraph max**: pick one of (however / yet / by contrast / in contrast) — not all four.
7. **Human academic connectives**: "This follows because…", "The reason is…", "A consequence is…" — not "Moreover, furthermore, additionally".

### AI tone score — check these ratios

After rewriting, scan the section and count:
- `Moreover/Furthermore/Additionally` per 500 words → target: ≤ 1
- Passive constructions per 500 words → target: ≤ 3
- Sentences starting with a discourse marker → target: ≤ 2 per section
- Uses of "robust" (non-technical) → target: 0

---

## PART 2 — Plagiarism Pattern Check

### What to check

1. **Accidental copying from template** (`tanv bhai Nature paper.pdf`):
   - Take any 8-word sequence from the paper and search it in the template.
   - If found verbatim or near-verbatim → rewrite completely. No exceptions.
   - The structure mirrors the template; the sentences must never.

2. **Paraphrasing that is too close to source papers**:
   - "Synonym substitution" plagiarism: same sentence structure, words swapped → rewrite the whole sentence from scratch using only the fact.
   - Example of BAD paraphrase: source says "gradient ascent maximizes loss on forget data" → bad paraphrase: "gradient ascent increases the loss function on the data to be forgotten" → rewrite: "Gradient ascent treats forget-set samples as adversarial examples, pushing the model's predictions away from the memorized answers."

3. **Self-plagiarism from prior work**:
   - If the user has prior papers, check no sentences are reused.

4. **Citation laundering** — using a secondary citation to avoid checking the primary:
   - Every claim must be traceable to the cited paper's abstract or full text.
   - `\cite{a,b}` — each key must independently support its part of the sentence.

### Workflow for a plagiarism check

```
1. Read the target section from paper.tex (e.g. Introduction, §3, Discussion).
2. For each paragraph:
   a. Identify the source paper(s) cited.
   b. Check if any ≥6-word phrase matches the source (mentally or via grep).
   c. Check if sentence structure is a direct mirror of the source.
   d. Flag any match as PLAG-RISK with the specific phrase.
3. Rewrite all flagged sentences from scratch — use only the extracted fact.
4. Re-check: does the rewritten sentence still accurately represent the source?
5. Report: list of flagged phrases → rewrites → confirmation.
```

### Specific rules for this paper

- The template (`tanv bhai Nature paper.pdf`) structure is copied intentionally — sections, subsections, bold run-in headings. That is fine.
- The **sentences** must be 100% original. Never copy even a clause.
- TOFU example QA pairs are verbatim from the dataset — that is fine (they are data, not prose).
- Table entries that are numbers/names are not plagiarism.

---

## PART 3 — Imsonia Score (AI Detection Heuristic)

Tools like GPTZero / Originality.ai flag text based on:
- **Perplexity**: how predictable the word choices are (AI = low perplexity)
- **Burstiness**: variation in sentence length (AI = uniform length)

To lower AI-detection score:
1. **Introduce burstiness**: after two long sentences, write one short one. "This fails." "The reason is simple."
2. **Use rare but correct words**: instead of "important" → "consequential"; instead of "shows" → "demonstrates" or just "finds".
3. **Add domain-specific jargon naturally**: "SISA training", "gradient ascent on D_f", "MIA AUC" — AI rarely uses precise acronyms in flowing prose.
4. **Include a tentative or hedged claim the way a human expert would**: "We suspect this reflects…" or "The evidence is suggestive, not definitive."
5. **Break the rhythm intentionally**: start one sentence with a number ("Across 14 benchmarks…"), follow with a short clause ("None generalise cleanly.").

---

## Files to check

- `overleaf_outline/paper.tex` — main paper
- `overleaf_outline/supplementary.tex` — supplementary notes

## Output format

For each flagged item report:
```
[LINE ~XXX] ISSUE: <AI-tone / PLAG-RISK>
ORIGINAL: "<original text>"
REWRITE:  "<human rewrite>"
REASON:   <one line why>
```

Then apply all rewrites to paper.tex (with backup first).
