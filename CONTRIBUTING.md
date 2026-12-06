# Contributing

Contributions of three kinds are welcome.

1. **Suggest a paper.** Open an [add-a-paper issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=add-paper.yml) and fill in what you can; we will complete the annotation.
2. **Dispute an annotation.** Open a [challenge issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml) if, for example, a system is marked as reporting persistent gains when its results are in-distribution, or is described as self-improving when nothing persists between rounds. Please cite the section, table or figure that supports your reading.
3. **Open a pull request.** Edit [`data/papers.yaml`](data/papers.yaml) and run the build described below.

## Editing the list

All paper lists, counts and figures are generated from one file: [`data/papers.yaml`](data/papers.yaml). This includes the lists in both READMEs, the pages under [`papers/`](papers/README.md), which file every paper by conference, journal or year, the pages under [`topics/`](topics/README.md), which regroup the list by domain, and the exports [`papers/papers.bib`](papers/papers.bib) and [`papers/papers.json`](papers/papers.json). Author lists for the exports live in [`data/authors.yaml`](data/authors.yaml); `python scripts/refresh_meta.py authors` fills in new papers from arXiv and Crossref, and `python scripts/refresh_meta.py venues` reports preprints that have since appeared at a venue, for a maintainer to check and update by hand.

Finance and economics lie outside the main list's scope, the natural sciences and mathematics, and are listed only on their topic pages, [finance](topics/finance.md) and [economics](topics/economics.md). Give every such entry `domain: [Finance]` or `domain: [Economics]`, whatever its section; the build then keeps it out of the main list, its counts and its figures. Backtests on historical market data count as L2. The section on organizations and programs is generated in the same way from [`data/orgs.yaml`](data/orgs.yaml), where each entry needs a summary in English and Chinese drawn from the organization's own publications. Please don't edit generated text by hand; the build overwrites it.

```bash
pip install -r requirements.txt   # PyYAML; HarfBuzz and fontTools set the type in the figures
# 1. add your entry to data/papers.yaml (any position; lists sort by date)
python scripts/build.py            # 2. regenerates README.md, README_zh.md, papers/ and assets/*.svg
python scripts/verify_links.py --arxiv   # 3. optional: checks arXiv IDs, titles and dates
```

CI runs `python scripts/build.py --check` on every PR, so a stale README fails the check.

The figures are drawn from the fonts in [`scripts/fonts`](scripts/fonts) (Bodoni Moda, Jost and Noto Serif SC, all under the SIL Open Font License). The Chinese font is subset to the characters the figures use; if you add Chinese text to a figure, rerun [`scripts/subset_fonts.py`](scripts/subset_fonts.py) as described in its header.

### Entry template

```yaml
- name: DGM                          # short name; else first-author surname + year
  title: "Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents"   # exact title
  date: 2025-05                      # YYYY-MM of the first public version (arXiv v1)
  venue: ICLR 2026                   # or "arXiv"; decides where the paper is filed under papers/
  paper: https://arxiv.org/abs/2505.22954
  code: https://github.com/jennyzzt/dgm   # or null
  project: null                      # optional: official project page
  blog: https://sakana.ai/dgm/       # optional: blog post or announcement by the authors or their institution
  section: meta                      # l1 | l2 | l3 | l4 | meta | surveys | precursors | theory | benchmarks | risks
  order: 2                           # 0 | 1 | 2   (see below)
  improves: [Code]                   # Artifact | Weights | Memory | Skills | Code | Prompt | Verifier | WorldModel
  verifier: [L2]                     # L1 | L2 | L3 | L4, primary first
  loop: closed                       # open | partial | closed
  domain: [CS/ML]                    # Math | CS/ML | Physics | Chem | Bio | Materials | Medicine | Earth | Finance | Economics | General
  evidence: green                    # green | yellow | audit
  evidence_at: "Table 2"             # for green: where the paper shows it (Fig. 3b, Sec. 4.2, Extended Data Fig. 4; join two with "; ")
  key_result: "SWE-bench 20.0% → 50.0% over 80 rounds of self-modification"
  key_result_zh: "80 轮自我修改后 SWE-bench 从 20.0% 升到 50.0%"   # optional
```

Surveys use `focus` instead of the tags; precursors use `why`; benchmarks use `measures`, `verifier` and `rounds: true|false`; theory entries (arguments, growth models, forecasts and measurements of AI-driven research speed) use `key_result` for the claim or the measured quantity; risks use `key_result` for the documented incident. The `_zh` variant of any text field is optional.

The three longest sections are divided by topic, so their entries also need a `theme`: `math`, `programs`, `ml` or `science` in `l2`; `rounds`, `science` or `ml` in `benchmarks`; `hacking`, `claims`, `drift` or `control` in `risks`. `landmark: true` marks a paper that opened or redirected a line of work. Landmarks are listed first in their section and shown with ★; we keep them to a few per section.

## How we tag

We try to apply the annotations consistently across the list. When in doubt, choose the more conservative value and explain the choice in the pull request.

### Section: primary verifier

A system is listed under the signal that actually drives its loop, not the domain it claims.

| Class | The loop is driven by | Checks against |
|---|---|---|
| L1 Proof | proof assistants (Lean, Isabelle, Coq) and other exact checkers | a formal specification |
| L2 Execution | code execution, unit tests, benchmark scores, numerical evaluators, simulators, surrogate models | a program, benchmark or simulator |
| L3 Experiment | robotic or self-driving laboratories, wet-laboratory experiments, physical measurement | the physical world |
| L4 Judgment | LLM judges, learned reward, verifier or reviewer models, human experts, peer review | the judgment of people or models |

Research agents whose optimization target is the agent itself are listed under the meta level, with their verifier in the `verifier` field. Influential work without a persistent loop is listed under Precursors.

Two conventions: a learned proof verifier counts as L4, not L1; and wet-laboratory validation of the final output alone, if it does not feed back into the loop, does not make a system L3 (record L3 as a secondary verifier instead).

### Order: what gets better

| Order | What improves | Test |
|---|---|---|
| 0 | the artifact: a program, proof, molecule or hypothesis | Run the system on a new problem. If it is no better than it was the first time, the loop is order 0. |
| 1 | the agent: its weights, memory, skills, tools or prompts, retained across tasks or rounds | Something persists and transfers, but a fixed outer procedure does the improving. |
| 2 | the improver itself | The improved system carries out the next improvement, or edits its own improvement procedure. |

Refinement within a single run with nothing retained (one Self-Refine trace, one tree search) is not order 1.

### Loop: how much human involvement

- **closed**: several rounds run end to end without human intervention.
- **partial**: the inner loop is automated, but humans carry out key steps in each round (wet-laboratory work, selection, curation).
- **open**: a human acts in every round.

### Evidence: does the improvement hold up?

- **● persistent**: the paper reports gains over at least two rounds or generations that also hold on held-out tasks or real-world outcomes.
- **○ limited**: the improvement is shown once, only in-distribution, or anecdotally.
- **? unassessed**: not yet assessed, or unclear.

The evidence annotation concerns the improvement a paper claims, not the overall quality of the paper; a strong paper can be marked ○. Where independent replications exist, we take them into account. A ● entry should name, in `evidence_at`, the table or figure of the linked version that shows the gains across rounds on held-out or real outcomes, so that a reader can check the rating; if you disagree with one, say so in a [challenge](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml).

## Style

- Use exact titles, as on arXiv or the publisher's page, and the month of the first public version as the date.
- Write `key_result` as one complete sentence of at most about 35 words: what the system did, then the main result with its numbers. Gloss or avoid benchmark names that readers outside the subfield would not know.
- Link only the official code repository, and only project pages and blog posts by the authors or their institution.
- One entry per work. For a journal version of an arXiv paper, keep the arXiv link and give the journal in `venue`. Write venues as `ICML 2026`, `NeurIPS 2025 D&B`, `ICLR 2025 Workshop (name)` or `Nature 2026`, so the paper is filed under the right venue and year. A paper listed in two sections must have the same venue in both.

By contributing you agree to release your contribution under [CC0 1.0](LICENSE).
