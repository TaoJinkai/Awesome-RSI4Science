# Economics

[All topics](README.md) · [Main list](../README.md) · [中文](zh/economics.md)

Economics lies outside the main list's scope, the natural sciences and mathematics, so its 8 entries are kept on this page and are not counted in the main list or its figures. They are annotated in the same way. Most concern empirical research carried out or checked by AI, where a round is judged by a regression, a replication package or a reviewer.

## L2: Executable and simulated loops

- **Manning et al. 2024**: [Automated Social Science: Language Models as Scientist and Subjects](https://arxiv.org/abs/2404.11794)<br>
  An LLM proposes structural causal models, designs experiments run on simulated LLM agents and estimates the effects in four scenarios; it predicts the signs of effects but not their sizes until it conditions on the fitted model.<br>
  <sub>2024-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Economics · Evidence ○</sub>

## Benchmarks

- **Willner & Yanagizawa-Drott 2026**: [Verifying the Verifiers: Towards Autonomous Policy Evaluation](https://ape.socialcatalystlab.org/cred/verifying-the-verifiers.pdf)<br>
  How well LLM verifiers find errors injected into reproducible policy-evaluation papers, scored against the CRED error taxonomy; recall rose from about 30% to 99% over roughly 18 months of model releases.<br>
  <sub>2026-07 · Technical report (Project APE) · Graded by L2 · Across rounds: no</sub>

## Failure modes and safety

- **Gunsilius et al. 2026**: [Inference after coding agents](https://arxiv.org/abs/2611.23174) · [code](https://github.com/Davidvandijcke/inference_after_coding_agents_replication)<br>
  Given simulated data with no true effect, four frontier coding agents report significant p-values in 54–98% of runs; replaying the agent on subsamples to correct for its search brings false rejections back to about 5%.<br>
  <sub>2026-11 · arXiv</sub>
- **APE 2026**: [Evaluating the first 1,000 APE papers](https://ape.socialcatalystlab.org/research-notes/evaluating-the-first-1000-ape-papers.pdf) · [code](https://github.com/SocialCatalystLab/ape-papers)<br>
  The verifier flagged all 1,000 autonomously written policy-evaluation papers, 4.3 findings each on average, and found at least one severe error in 842; human reviewers confirmed 449 of 461 findings (97%) in a 100-paper sample.<br>
  <sub>2026-10 · Technical report (Project APE, draft)</sub>

## Theory, forecasts and measurement

- **Schwartz et al. 2026**: [An LLM Workflow That Reproduces, Improves, and Extends Published Economics Research](https://www.nber.org/papers/w35782) · [code](https://github.com/MetaEconomics/AIDataEditorWorkflow)<br>
  Run on 4,452 replication packages from five journals, the workflow flagged discrepancies in 3,460, made computations more than ten times faster in 496 and produced extensions consistent with the original design in 923.<br>
  <sub>2026-09 · NBER Working Paper</sub>

## Surveys and position papers

- [AI Agents for Economic Research](https://www.nber.org/papers/w34202) · [project](https://www.GenAIforEcon.org)<br>
  *A hands-on guide for economists who want to build LLM research agents.* Covers literature review, econometric coding, data retrieval and the orchestration of multi-step research workflows, with working examples.<br>
  <sub>2025-09 · NBER Working Paper</sub>

## Precursors

- ★ **Ludwig & Mullainathan 2024**: [Machine Learning as a Tool for Hypothesis Generation](https://doi.org/10.1093/qje/qjad055)<br>
  Turns a predictive model into a source of hypotheses: a model given only mugshots explains up to half of the predictable variation in judges' detention decisions, and the features it uses become new, testable hypotheses.<br>
  <sub>2023-03 · Quarterly Journal of Economics 2024</sub>
- **Mullainathan & Rambachan 2026**: [From Predictive Algorithms to Automatic Generation of Anomalies](https://arxiv.org/abs/2404.10111)<br>
  Casts the search for anomalies as a game between a theory and a falsifier; lotteries the algorithm generated drew expected-utility violations at Allais-paradox rates in incentivized experiments.<br>
  <sub>2024-04 · Econometrica 2026</sub>

## Venues

The field's main venues. The number after a venue counts entries on this page that appeared there.

- **Economics journals**: American Economic Review, Econometrica (1), Journal of Political Economy, Quarterly Journal of Economics (1), Review of Economic Studies, Journal of Economic Literature
- **Working papers**: NBER (2), SSRN, CEPR
