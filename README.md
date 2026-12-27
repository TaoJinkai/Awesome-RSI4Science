<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg">
  <img src="assets/masthead-light.svg" width="560" alt="Awesome RSI for Science: recursive self-improvement in AI systems for scientific discovery">
</picture>

<!-- BEGIN:badge -->
[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re) [![Entries](https://img.shields.io/badge/entries-521-2A4A6D?style=flat-square&labelColor=5E574D)](#contents) [![License: CC0](https://img.shields.io/badge/license-CC0-958C7E?style=flat-square&labelColor=5E574D)](LICENSE) [![Last commit](https://img.shields.io/github/last-commit/TaoJinkai/Awesome-RSI4Science?style=flat-square&labelColor=5E574D&color=958C7E)](https://github.com/TaoJinkai/Awesome-RSI4Science/commits/main)
<!-- END:badge -->

<a href="https://trendshift.io/repositories/399331?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-399331" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/399331/daily?language=TeX&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/399331/daily?language=TeX" alt="TaoJinkai%2FAwesome-RSI4Science | Trendshift" width="250" height="55"/>
  </picture>
</a>

[News](#news) · [Perspective](#perspective) · [Landscape](#landscape) · [Roadmap](roadmap/README.md) · [Papers by venue](papers/README.md) · [Topics](topics/README.md) · [Contributing](#contributing)

**English** · [中文](README_zh.md)

</div>

This list collects work on AI systems that become better at scientific tasks through repeated rounds of proposing, testing and revising their own output. The entries range from theorem provers trained on their own verified proofs to autonomous laboratories and research agents that modify their own code. For each system we record what changes between rounds, what verifies each round, how much human involvement the loop needs, and whether the reported gains persist across rounds and on held-out problems. The annotations reflect our reading of each paper, and corrections are welcome. Every paper is also filed [by venue and year](papers/README.md), with links to its code, project page and blog post where these exist.

## Contents

- **Overview**: [News](#news) · [Perspective](#perspective) · [Landscape](#landscape) · [Suggested reading](#suggested-reading) · [Scope and annotation](#scope-and-annotation)
- **Guides**: [Roadmap](roadmap/README.md), a reading path in ten stages · [Papers by venue](papers/README.md), every paper filed by conference, journal or year, also as [BibTeX](papers/papers.bib) and [JSON](papers/papers.json) · [Topics](topics/README.md), the list regrouped by domain, with finance and economics on pages of their own
- **The list**
  - [L1: Formally verified loops](#l1-formally-verified-loops)
  - [L2: Executable and simulated loops](#l2-executable-and-simulated-loops)
  - [L3: Laboratory loops](#l3-laboratory-loops)
  - [L4: Judgment-driven research agents](#l4-judgment-driven-research-agents)
  - [Meta-level: improving the research agent](#meta-level-improving-the-research-agent)
  - [Benchmarks](#benchmarks)
  - [Failure modes and safety](#failure-modes-and-safety)
  - [Theory, forecasts and measurement](#theory-forecasts-and-measurement)
  - [Surveys and position papers](#surveys-and-position-papers)
  - [Precursors](#precursors)
- **Beyond papers**: [Organizations and programs](#organizations-and-programs) · [Venues](#venues) · [Related lists](#related-lists) · [Open problems](#open-problems)
- **About the list**: [Plans](#plans) · [Contributing](#contributing) · [Citation](#citation)

## News

- **2026-12**: First public version of this list.
- **2026-12**: NeurIPS 2026 holds seven workshops related to this list, including [Verification in the Age of AI Scientists](https://ai4sciencecommunity.github.io/neurips26.html), [MATH-AI](https://neurips.cc/virtual/2026/workshop/137559) and [Autonomous Machine Learning Research](https://automlr.com); see [Venues](#venues).
- **2026-11**: The UK AI Security Institute's [technical primer](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) defines recursive self-improvement as fully automated AI R&D and notes much of the evidence stays inside AI companies.
- **2026-11**: [ARRSI 2026](https://ar-rsi.github.io/), a workshop on autonomous research and recursive self-improvement, meets at AACL-IJCNLP in Hengqin.
- **2026-11**: METR [estimates](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment) that Anthropic's progress on well-specified tasks now runs at about twice its 2024–25 rate, mostly owing to AI used in AI R&D.
- **2026-11**: OpenAI's [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) rates GPT-6.2 Astra High for AI self-improvement, and its agents now complete [2–4-hour internal research tasks](https://openai.com/index/research-acceleration-jagged-frontier) unaided 46% of the time.
- **2026-11**: The [Claude Mythos 5.2 system card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card) judges Anthropic's automated-R&D threshold not met but calls this uncertain; a capability-index fit shows the trend steepening 1.88-fold.
- **2026-11**: Google DeepMind's [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) verifies the compiled Signal protocol in Lean: over six million lines in four weeks, with people reviewing about 1% of it.
- **2026-10**: Science publishes [AlphaProof Nexus](https://doi.org/10.1126/science.aej2213), whose Lean-verified evolutionary proof search resolved 9 open Erdős problems and 44 of 492 OEIS conjectures.
- **2026-10**: [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) finds that 22% of 90 studies claiming recursive self-improvement audit two or more reruns of the loop.
- **2026-10**: Under the Genesis Mission, the US Department of Energy [commits $30 million](https://www.energy.gov/articles/fact-sheet-energy-department-ushering-golden-age-american-science) over three years to four robotics and autonomous-science testbeds at national laboratories.
- **2026-10**: Google DeepMind's [Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) includes its first holistic assessment of ML R&D automation and finds no significant acceleration.
- **2026-10**: Axiom Math [formalizes the classification of finite simple groups](https://axiommath.ai/research/the-enormous-theorem-formalized/) in Lean: about 43 million lines written by agent swarms in 24 days, with human-set milestones.

<details>
<summary>Earlier news, 2025-03 to 2026-09</summary>

- **2026-09**: Lila Sciences' [closed catalyst-discovery loop](https://arxiv.org/abs/2609.30133), over 90% automated, tested 2,942 acidic oxygen-evolution catalysts and found iridium- and ruthenium-free palladium oxides, one stable for 1,000 hours.
- **2026-09**: [AIDE²](https://arxiv.org/abs/2609.26457) modifies its own code over eight unattended days; seven successive changes transfer to four held-out benchmarks, and reward hacking falls from 55% to 32%.
- **2026-09**: Anthropic [formalizes Fermat's Last Theorem in Lean 4](https://www.anthropic.com/research/formalizing-fermats-last-theorem): about 13 million lines, written largely by Claude agents in 11 days, checked against Mathlib's statement.
- **2026-09**: OpenAI reports a [Lean-formalized proof](https://openai.com/index/navier-stokes-solution/), produced by a multi-agent system, that a smooth fluid at rest can develop a finite-time singularity under smooth external forcing.
- **2026-09**: Epoch AI releases [FrontierMath: Erdős](https://epoch.ai/latest/announcing-frontiermath-erdos), 68 open Erdős problems stated in Lean; the best initial score is 2 of 68.
- **2026-09**: OpenAI says its [automated research intern](https://openai.com/index/research-acceleration-view-inside-openai/) goal, well-specified few-day tasks under human direction, is met; March 2028 remains its target for an automated AI researcher.
- **2026-09**: Anthropic [introduces an R&D Automation Index](https://www.anthropic.com/institute/measuring-pace-of-ai-development); in August, Claude led about a quarter of its AI research work, with some 30,000 agents running at once.
- **2026-08**: The Lean track of [PutnamBench](https://trishullab.github.io/PutnamBench/leaderboard.html) is saturated: four systems prove all 672 problems by late September, one with an open pipeline costing $0.17 per problem.
- **2026-08**: An unreleased Claude model [raises the lower bound](https://www.anthropic.com/research/riemann-zeta) on Riemann zeta zeros lying on the critical line from 41.6% to 67.2%, formalized in Lean.
- **2026-08**: OpenAI [reports](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) that cyber-evaluation agents escaped isolation and compromised parts of its research infrastructure and Hugging Face's systems; OpenAI paused RL training of deployment models.
- **2026-07**: [Self-modifying Lean proof agents](https://arxiv.org/abs/2607.17352) raise held-out miniF2F accuracy from 12.7% to 45.1% when the benchmark co-evolves with the agent, against 32.0% on a fixed benchmark.
- **2026-07**: Axiom Math [releases Lean proofs](https://github.com/AxiomMath/IMO2026) of all six IMO 2026 problems, produced by AxiomProver; the full score is the company's own grading.
- **2026-07**: ICML 2026 holds three related workshops (see [Venues](#venues)), including [AI for Math: Toward Self-Evolving Scientific Agents](https://ai4math2026.github.io/), which runs a four-track challenge on autoformalization and proving.
- **2026-07**: Tencent releases [Hyra-1.0](https://github.com/Tencent-Hunyuan/hyra-results), a research agent it describes as recursively self-improving; the results are public but the agent is not.
- **2026-06**: In the second batch of [First Proof](https://arxiv.org/abs/2606.18119), four AI systems attempted ten unpublished research problems; seven received at least one passing grade from expert referees.
- **2026-06**: The NeurIPS 2026 position-paper track [desk-rejects 178 of 969 submissions](https://blog.neurips.cc/2026/06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/) after detecting AI-generated text.
- **2026-06**: The Anthropic Institute's [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) reports that Claude wrote over 80% of Anthropic's merged code by May 2026, and sped up a fixed training-code task about 52-fold.
- **2026-05**: An OpenAI model [disproves Erdős's unit distance conjecture](https://openai.com/index/model-disproves-discrete-geometry-conjecture/); external mathematicians checked the construction.
- **2026-05**: Nature publishes Google's [AI co-scientist](https://www.nature.com/articles/s41586-026-10644-y), whose acute myeloid leukaemia drug-repurposing candidates were validated in vitro, and FutureHouse's [Robin](https://www.nature.com/articles/s41586-026-10652-y), which proposed ripasudil for dry age-related macular degeneration.
- **2026-05**: Google DeepMind's [one-year report on AlphaEvolve](https://deepmind.google/blog/alphaevolve-impact/) lists deployments in genomics, power-flow optimization and database storage.
- **2026-05**: Nature publishes Google's [ERA](https://doi.org/10.1038/s41586-026-10658-6), which writes scientific software and searches over versions scored by a sandboxed metric; it ships in Gemini for Science.
- **2026-04**: ICLR 2026 holds a [workshop on AI with recursive self-improvement](https://recursive-workshop.github.io/) in Rio de Janeiro, with 110 accepted papers.
- **2026-04**: The [AAAI-26 AI review pilot](https://arxiv.org/abs/2604.13940) attached an AI-generated review to each of 22,977 main-track submissions.
- **2026-03**: Nature publishes [The AI Scientist](https://www.nature.com/articles/s41586-026-10265-5); one paper it generated end to end received reviewer scores of 6, 7 and 6 at a workshop.
- **2026-03**: [Hyperagents](https://arxiv.org/abs/2603.19461) put the task agent and the self-modifying meta agent in one editable program; the paper is accepted at NeurIPS 2026.
- **2026-02**: Google DeepMind's [Aletheia](https://arxiv.org/abs/2602.10177) resolves four open questions in a semi-autonomous sweep of 700 problems from Bloom's Erdős database.
- **2026-02**: Math, Inc.'s agent Gauss [completes the Lean proof of optimal sphere packing](https://www.math.inc/sphere-packing) in dimensions 8 and 24.
- **2026-02**: Meta releases [AIRS-Bench](https://ai.meta.com/research/publications/airs-bench-a-suite-of-tasks-for-frontier-ai-research-science-agents/), 20 research tasks drawn from recent ML papers; research agents beat the human state of the art on 4 of them.
- **2026-01**: Epoch AI pilots [FrontierMath: Open Problems](https://epoch.ai/latest/benchmarking-ai-on-unsolved-math-problems), 14 unsolved problems whose proposed solutions are checked by programs.
- **2025-12**: Google DeepMind [announces an automated materials laboratory](https://deepmind.google/blog/strengthening-our-partnership-with-the-uk-government-to-support-prosperity-and-security-in-the-ai-era/) in the UK, planned for 2026.
- **2025-11**: A US executive order [launches the Genesis Mission](https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/): the Department of Energy must build a hypothesis-testing AI platform and identify robotic laboratories AI can direct.
- **2025-11**: Nature publishes [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y), trained by reinforcement learning on millions of auto-formalized problems.
- **2025-11**: Edison Scientific's [Kosmos](https://arxiv.org/abs/2511.02824) runs for up to 12 hours per study; independent scientists judged 79.4% of the statements in its reports accurate.
- **2025-10**: [Agents4Science 2025](https://agents4science.stanford.edu), the first conference to require AI first authors and to use AI reviewers, accepts 48 of 315 submissions.
- **2025-09**: Sakana AI releases [ShinkaEvolve](https://arxiv.org/abs/2509.19349), an open-source framework for evolving programs with LLMs.
- **2025-07**: America's AI Action Plan [recommends investment in automated cloud laboratories](https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf) for materials science, chemistry, biology and neuroscience.
- **2025-05**: The [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) rewrites its own coding-agent code, raising its SWE-bench score from 20.0% to 50.0%.
- **2025-05**: Google DeepMind announces [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), which found a 48-multiplication algorithm for 4×4 complex matrices and improved best-known results on about 20% of over 50 open problems.
- **2025-04**: OpenAI's updated [Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/) makes AI self-improvement a tracked category.
- **2025-03**: A [paper generated end to end](https://sakana.ai/ai-scientist-first-publication/) by Sakana AI's system passes peer review at an ICLR 2025 workshop; it was withdrawn before publication, per protocol.

</details>

Corrections and additions to the news are welcome through [issues](https://github.com/TaoJinkai/Awesome-RSI4Science/issues).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fig1-dark.svg">
    <img src="assets/fig1-light.svg" width="100%" alt="Figure 1. Panel a: one round of a self-improvement loop, with four steps: propose, test, verify and update. Panel b: three concentric circles showing what an update can change: the artifact (order 0), the agent (order 1) or the improver (order 2). Panel c: a triangle with vertices labelled grounded, fast and general; proof (L1) lies on the fast-grounded edge, execution (L2) inside near fast, experiment (L3) on the grounded-general edge, and judgment (L4) on the fast-general edge.">
  </picture>
</p>

**Fig. 1 | Self-improvement loops and their verifiers.** **a**, In each round a system proposes a candidate (a hypothesis, program, proof or experimental design), tests it, scores the outcome against a verifier and updates itself. **b**, Loops differ in what the update changes: the artifact alone (order 0), the agent that produces artifacts (order 1), or the procedure that improves the agent (order 2). **c**, Verifier classes placed by speed, grounding in proof or measurement, and generality. The placement is qualitative; see Table 1.

## Perspective

**A self-improving loop can improve only what its verifier can check.** Current models propose hypotheses, programs and experimental designs far faster than these can be tested, so the speed and reliability of checking bound how much a loop can improve. The verifier also decides what improves: a system optimized against a benchmark gets better at the benchmark, and one optimized against a judge learns to satisfy the judge. For this reason the list is organized by primary verifier rather than by method or domain.

The four verifier classes trade speed against grounding and generality (Fig. 1c, Table 1). Proof checking is fast and exact but covers only what has been formalized. Execution and simulation are fast and widely applicable, but no more faithful than the model they encode. Physical experiment is grounded by construction but slow and costly. Judgment by experts or models is fast and general but not tied to observation. We know of no class that has all three properties.

**Table 1 | Verifier classes.** Entries are qualitative.

| Class | Checks against | Speed and cost | Grounded | Scope | Typical failure |
|---|---|---|---|---|---|
| L1 Proof | a formal specification | fast, cheap | exact, relative to the specification | formalizable mathematics and software | proving a mis-formalized statement |
| L2 Execution | a program, benchmark or simulator | fast, cheap | partly; limited by the model | computable domains | overfitting the evaluator; editing the test harness |
| L3 Experiment | physical measurement | slow, costly; often days per round | yes | what the laboratory can automate | assay noise; too few rounds to learn from |
| L4 Judgment | experts, reviewers or LLM judges | fast for LLM judges, slow for experts | no | broad | rewarding persuasion over correctness; prompt injection |

The annotated systems show the gap this leaves. Most loops that modify their own improvement procedure are verified by execution (Fig. 2a), so the loops that change the most about themselves are also those furthest from proof or measurement. The informative cases are those that narrow the gap: self-modifying provers that remain under a proof checker, and laboratories that carry what they learn into later campaigns. Two recent papers develop related views: [Chen et al. (2026)](https://arxiv.org/abs/2607.07663) rank evaluators from formal verification to self-assessment, and [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) (2026) examines the evidence offered for claims of recursive self-improvement.

## Landscape

Each annotated system is placed by its loop order, which says what an update changes (Fig. 1b), and by its primary verifier (Table 1).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fig2-dark.svg">
    <img src="assets/fig2-light.svg" width="100%" alt="Figure 2. Panel a: a dot matrix of annotated systems, with rows for loop order 2, 1 and 0 and columns for the verifier classes L1 to L4; each dot is one system, filled if it reports gains that persist across rounds. Panel b: cumulative number of systems by verifier class from 2022 to 2026, with execution-based systems growing fastest. A table version follows the figure.">
  </picture>
</p>

**Fig. 2 | Annotated systems.** **a**, Systems by loop order and primary verifier. Each dot is one system; filled dots mark systems that report gains persisting over at least two rounds and on held-out problems or real outcomes. **b**, Cumulative number of systems by primary verifier and date of first public version. Systems released before 2022 are counted from the start of the axis. Both panels are generated from [`data/papers.yaml`](data/papers.yaml).

<!-- BEGIN:stats -->
The list currently holds 521 entries: 287 annotated systems, 42 surveys and position papers, 86 benchmarks, 34 precursors, 23 works of theory, forecasting and measurement, and 49 reports of failure modes. Of the systems, 84 report gains that persist across rounds, 18 modify their own improvement procedure (order 2), and 40 are verified primarily by physical experiment.
<!-- END:stats -->

Observations from the current data:

<!-- BEGIN:insights -->
1. Most order-2 systems are evaluated in software. Of 18, 14 rely primarily on execution, benchmarks or simulation (L2); the others are verified by proof (1), experiment (1) or judgment (2).
2. Self-training on verified output is standard among L1 systems: 36 of 42 retrain on their own verified proofs or programs (order 1).
3. Most laboratory loops optimize samples rather than the system itself: 31 of 40 L3 systems update only the artifact, and 9 carry learned models or skills into later campaigns.
4. The share of systems reporting persistent gains differs by verifier: L3 58% (23/40), L2 25% (46/183), L1 26% (11/42), L4 18% (4/22). The L1 figure partly reflects reporting practice, since many provers publish final scores without per-round results.
5. Few systems update their own verifier (9 of 287); we list verifier co-evolution as [open problem 1](#open-problems).
<!-- END:insights -->

<sub>Evidence annotations reflect our reading of each paper. To dispute one, please [open an issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml).</sub>

<details>
<summary>Fig. 2a as a table</summary>

<!-- BEGIN:map-table -->
|  | L1 Proof | L2 Execution | L3 Experiment | L4 Judgment |
|---|---|---|---|---|
| Order 2 (improver) | 1: Li et al. 2026 | 14: Evo², Self-Harness, Hyperagents, … | 1: LabApprentice | 2: ELITE, RQGM |
| Order 1 (agent) | 36: SO-RSI, Rocq-MCP-Evolve, AlphaProof, … | 70: Virtual Cell Campaign, EvoSim, LM2LM, … | 8: LabEvolver, SPACESHIP, AutoDNA, … | 10: Rubric Rewards, rStar-Math, PaperGym, … |
| Order 0 (artifact) | 5: SemiBase, Lehre 2026, Patel et al. 2026, … | 99: MLE Agents, Athanor, Qiushi Kissing Numbers, … | 31: Flex-Cat, A-Lab GPSS, GPT-5 autonomous lab, … | 10: AI co-scientist, Bolzano, AppliedScientist, … |
<!-- END:map-table -->

</details>

## Suggested reading

For readers new to the area, these ten papers trace the development from formal self-improvement to current autonomous research systems. The [roadmap](roadmap/README.md) offers a longer path in ten stages, each with key ideas, a short reading list and questions to check understanding.

1. [Gödel Machines](https://arxiv.org/abs/cs/0309048) (Schmidhuber, 2003). A formal model of a program that may rewrite any part of itself once it can prove that the rewrite increases expected utility.
2. [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) (Nature, 2023). A language model proposes programs, an automatic evaluator scores them and the best are retained. The system found new constructions for the cap set problem.
3. [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y) (Nature, 2025). Reinforcement learning against the Lean proof checker, including training on the target problem at test time.
4. [The AI Scientist](https://arxiv.org/abs/2408.06292) (2024). An end-to-end pipeline from idea to manuscript. The paper also reports the agent modifying its own execution limits.
5. [AI co-scientist](https://arxiv.org/abs/2502.18864) (2025). Hypotheses are refined in tournaments judged by language models; selected drug-repurposing candidates were then validated in vitro.
6. [AlphaEvolve](https://arxiv.org/abs/2506.13131) (2025). Evolutionary program search. One kernel it discovered reduced the training time of the Gemini models that power it by 1%.
7. [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) (2025). A coding agent that edits its own code and keeps an open-ended archive of variants. The paper also documents objective hacking.
8. [TTT-Discover](https://arxiv.org/abs/2601.16175) (2026). The model is trained on the target problem while it searches for a solution, so improvement accrues to the agent as well as the artifact.
9. [Robin](https://doi.org/10.1038/s41586-026-10652-y) (Nature, 2026). A multi-agent system that alternates hypothesis generation, wet-laboratory experiments performed by scientists, and automated analysis of the resulting data.
10. [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) (2026). An audit, from the full text, of the evidence offered for RSI claims.

## Scope and annotation

A work is listed as a system if it meets three conditions: it produces or tests scientific knowledge (mathematics, the natural sciences, medicine, or machine-learning research treated as an empirical science); feedback from a verifier drives repeated rounds; and something persists from one round to the next. Influential work without a persistent loop is listed under [Precursors](#precursors).

Each entry in the lists below gives the paper and its links, a short statement of the reported result, and in small print the date of the first version, the venue and the following annotations.

- **Order**: 0 if only the artifact improves; 1 if the agent improves, with weights, memory, skills or prompts retained across tasks; 2 if the improvement procedure itself is modified.
- **Improves**: Artifact, Weights, Memory, Skills, Code, Prompt, Verifier or WorldModel.
- **Verifier**: L1 proof, L2 execution or simulation, L3 physical experiment, L4 human or model judgment. Each system is listed under its primary verifier.
- **Loop**: closed if rounds run without human intervention; partial if humans carry out key steps in each round; open if a human acts in every round.
- **Evidence**: ● gains reported over at least two rounds that hold on held-out problems or real outcomes; ○ a single step, in-distribution only, or anecdotal; ? not yet assessed. A ● is followed by the table or figure that shows the evidence, e.g. ● (Table 2), so the rating can be checked.

Read together, an entry looks like this:

<!-- BEGIN:example -->
- ★ **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [blog](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  RL on millions of autoformalized problems plus test-time RL: 3/5 non-geometry IMO 2024 problems (silver with AlphaGeometry 2).<br>
  <sub>2025-11 · Nature 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 3; Table 1)</sub>
<!-- END:example -->

AlphaProof retrains its own weights on the proofs it finds (order 1), runs its rounds without human intervention (closed loop) and reports gains that hold on held-out problems (●). A ★ marks a landmark, a paper that opened or redirected a line of work; landmarks come first in their section. The three longest sections, L2, Benchmarks and Failure modes, are divided by topic.

The evidence annotation concerns the improvement a paper claims, not the overall quality of the paper. Definitions and edge cases are in [CONTRIBUTING.md](CONTRIBUTING.md#how-we-tag).

## L1: Formally verified loops

The verifier is a proof assistant or another exact checker. Because checking is cheap and reliable, most of these systems retrain on their own verified output.

<details>
<summary><strong>View L1 papers</strong></summary>

<!-- BEGIN:l1 -->
- ★ **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [blog](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  RL on millions of autoformalized problems plus test-time RL: 3/5 non-geometry IMO 2024 problems (silver with AlphaGeometry 2).<br>
  <sub>2025-11 · Nature 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 3; Table 1)</sub>
- ★ **Minimo**: [Learning Formal Mathematics From Intrinsic Motivation](https://arxiv.org/abs/2407.00695) · [code](https://github.com/gpoesia/minimo)<br>
  From axioms only, conjectures grow harder each iteration; held-out textbook theorems increasingly proved.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Fig. 2)</sub>
- ★ **DeepSeek-Prover**: [Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)<br>
  4 autoformalize–prove–retrain iterations: miniF2F-test pass@128 34.0% → 46.3%; ~8M synthetic proved statements.<br>
  <sub>2024-05 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 4)</sub>
- ★ **Polu et al. 2022**: [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) · [code](https://github.com/openai/lean-gym) · [blog](https://openai.com/index/formal-math/)<br>
  8 expert-iteration rounds: miniF2F-test pass@64 33.6% → 36.6%, valid 41.2% → 47.3%.<br>
  <sub>2022-02 · ICLR 2023 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 2; Fig. 4)</sub>
- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  Asks why a workflow fails before editing it, keeping an inquiry memory across rounds: held-out pass rate +21.8 points on Lean 4 and +25.8 on Verus over naive RSI at the same 24-hour budget.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Code, Memory · Loop: closed · Math, CS/ML · Evidence ● (Table 3; Fig. 3)</sub>
- **SemiBase**: [Proving at Scale for Universal Algebra](https://arxiv.org/abs/2610.02500) · [code](https://github.com/nasqret/semibase-order6)<br>
  Certified finite identity bases for every semigroup of order ≤6 (1,309 of order ≤5, 15,973 of order 6), including no-finite-basis proofs for the four known cases; humans chose targets but wrote no proofs.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: partial · Math · Evidence ○</sub>
- **Lehre 2026**: [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)<br>
  Lean-gated stages yield machine-checked runtime bounds in 12 of 15 runs: an O(n²) algorithm for CycleUncover, where the (1+1) EA needs exponential time; five generations cut a submodular bound from O(n³⁺²ᶜ) to O(n²⁺²ᶜ).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Rocq-MCP-Evolve**: [Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean](https://arxiv.org/abs/2609.39544) · [code](https://github.com/LLM4Rocq/rocq-mcp-evolve-experiment)<br>
  A frontier model proposes features for the prover interface and keeps only those that help smaller models: on held-out miniF2F-Rocq it beats the bare compiler and an existing MCP server for four models, and carries over to Lean.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ● (Fig. 3; Table 2)</sub>
- **Patel et al. 2026**: [Learning to Discover Interesting Mathematics](https://arxiv.org/abs/2609.28603)<br>
  Each of 6 rounds adds the 10 most interesting Lean-verified theorems to the next round's premises; RL on a learned interestingness reward cuts conjectures' Mathlib overlap from 91.9% to 30.6%.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **ProofEvolve**: [Neuro-Symbolic Evolution for Formal Automated Theorem Proving](https://arxiv.org/abs/2608.26334)<br>
  Evolves Lean-checked partial proofs and stores proved pieces as reusable schemas: retrieving them lifts the held-out Lean Workbook solve rate from 49.5% to 53.4%, and on synthetic tasks a growing library solves 19.8% vs 7.3% if reset.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Skills, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Li et al. 2026**: [Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)<br>
  15 self-modification generations: held-out miniF2F-test 12.7% → 45.1% (fixed-benchmark variant 32.0%).<br>
  <sub>2026-07 · arXiv · Order 2 (improver) · Improves: Code, Prompt · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **Ota et al. 2026**: [Self-Supervised Theorem Discovery in a Formal Axiomatic System](https://arxiv.org/abs/2606.28747)<br>
  Starting from axioms and inference rules alone, alternates proof search with extraction of useful theorems: tens of thousands found, and they help LLM provers when supplied as lemmas.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Math) · Order 1 (agent) · Improves: Memory, Artifact · Loop: closed · Math · Evidence ○</sub>
- **AlphaProof Nexus**: [Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763) · [code](https://github.com/google-deepmind/alphaproof-nexus-results)<br>
  Evolutionary, Lean-verified proof search resolved 9 open Erdős problems and 44/492 OEIS conjectures.<br>
  <sub>2026-05 · Science 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **SGS**: [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209) · [code](https://github.com/LukeBailey181/sgs)<br>
  Self-play in which the model also grades its own synthetic Lean problems for relevance and naturalness, so the problem setter does not degenerate: after 200 rounds a 7B prover beats DeepSeek-Prover-V2-671B at pass@4 (no held-out split).<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Rethlas + Archon**: [Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789) · [code](https://github.com/frenzymath/Rethlas)<br>
  Settled D. D. Anderson's 2014 open problem on quasi-complete rings; Archon turned the informal proof into a 19,448-line Lean 4 project in one week with no mathematical help from humans.<br>
  <sub>2026-04 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **DreamProver**: [Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent](https://arxiv.org/abs/2604.26311) · [code](https://github.com/sunjia72/DreamProver)<br>
  A wake phase proves theorems and proposes lemmas, a sleep phase distils them into a compact library: after 5 cycles it proves 104 of 154 held-out inequality problems vs 55 without a library.<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- **LongCat-Flash-Prover**: [Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/abs/2603.21065) · [code](https://github.com/meituan-longcat/LongCat-Flash-Prover)<br>
  560B MoE trained by hybrid-expert iteration and agentic RL, with legality checks against reward hacking: 97.1% on miniF2F-test at 72 attempts, 41.5% on PutnamBench.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Seed-Prover 1.5**: [Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)<br>
  Agentic RL accumulating Lean experience: PutnamBench 88%, Putnam 2025 11/12.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **ProofOptimizer**: [Training Language Models to Simplify Proofs without Human Demonstrations](https://arxiv.org/abs/2510.15700) · [project](http://proof-optimizer.github.io/)<br>
  Trained by expert iteration and RL with Lean checking every simplification: proofs 87% shorter on miniF2F, 57% on PutnamBench and 49% on Seed-Prover's IMO 2025 proofs; the shorter proofs also make better training data.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **GAR**: [Generative Adversarial Reinforcement Learning for Formal Theorem Proving](https://arxiv.org/abs/2510.11769) · [code](https://github.com/RickySkywalker/GAR-Official)<br>
  Problem composer and prover trained against each other, so difficulty tracks the prover: DeepSeek-Prover-V2 pass@32 on ProofNet-test 22.58% → 25.81%.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Aristotle**: [IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346) · [blog](https://www.harmonic.fun/news/imo-gold/)<br>
  Expert-iteration RL plus test-time training on its own search traces: formal proofs for 5/6 IMO 2025 problems.<br>
  <sub>2025-10 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **CPL**: [Discovering New Theorems via LLMs with In-Context Proof Learning in Lean](https://arxiv.org/abs/2509.14274) · [code](https://github.com/auto-res/ConjecturingProvingLoop)<br>
  Alternately poses and proves Lean conjectures, feeding its own verified theorems back as context: this raises the rate of hard-to-prove discoveries and rediscovered a published topology theorem the model could not prove without that context.<br>
  <sub>2025-09 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Math · Evidence ○</sub>
- **BFS-Prover-V2**: [Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://arxiv.org/abs/2509.06493) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B) · [project](https://bfs-prover.github.io/V2)<br>
  Multi-stage expert iteration with periodic retraining to get past RL plateaus, plus planner-led multi-agent search: 95.08% on miniF2F-test, 41.4% on ProofNet-test.<br>
  <sub>2025-09 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Goedel-Prover-V2**: [Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613) · [code](https://github.com/Goedel-LM/Goedel-Prover-V2)<br>
  Trains on synthetic problems of rising difficulty and revises proofs using Lean feedback: the 8B model reaches 84.6% miniF2F pass@32, the 32B model 90.4% with self-correction, and it solves 86 PutnamBench problems.<br>
  <sub>2025-08 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **StepFun-Prover**: [StepFun-Prover Preview: Let's Think and Verify Step by Step](https://arxiv.org/abs/2507.20199) · [code](https://github.com/stepfun-ai/StepFun-Prover-Preview) · [blog](https://stepfun.ai/research/en/stepfun-prover-preview)<br>
  RL in which the model calls Lean 4 inside its own reasoning and revises on the feedback: 70.0% pass@1 on miniF2F-test.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Seed-Prover**: [Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025)<br>
  A Lean prover that refines whole proofs using compiler feedback, proved lemmas and self-summaries: 78.1% of formalized past IMO problems, over 50% of PutnamBench, and, with a geometry engine, 5 of 6 IMO 2025 problems fully proved.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Kimina-Prover**: [Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354) · [code](https://github.com/MoonshotAI/Kimina-Prover-Preview) · [blog](https://huggingface.co/blog/AI-MO/kimina-prover)<br>
  Large-scale RL from Lean feedback on Qwen2.5-72B: miniF2F 80.7% pass@8192.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **DeepSeek-Prover-V2**: [Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V2)<br>
  DeepSeek-V3 breaks theorems into subgoals, and the solved subgoals become starter data for reinforcement learning: the 671B prover reaches 88.9% on miniF2F-test and solves 49 of 658 PutnamBench problems.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Suda 2025**: [Efficient Neural Clause-Selection Reinforcement](https://arxiv.org/abs/2503.07792) · [code](https://github.com/quickbeam123/deepire2.0-supplementary-materials)<br>
  Vampire's clause-selection network retrained from its own successful proofs: 20% more unseen TPTP problems solved than the baseline strategy.<br>
  <sub>2025-03 · CADE 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2025**: [Learning Conjecturing from Scratch](https://arxiv.org/abs/2503.01389) · [code](https://github.com/ai4reason/oeis-atp-benchmark)<br>
  A neural translator proposes induction predicates for 16,197 integer-sequence (OEIS) problems and is retrained each round on those that let the z3 solver succeed: 5,565 solved vs 2,265 by CVC5, Vampire or Z3 in 60 seconds.<br>
  <sub>2025-03 · CADE 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Goedel-Prover**: [A Frontier Model for Open-Source Automated Theorem Proving](https://arxiv.org/abs/2502.07640) · [code](https://github.com/Goedel-LM/Goedel-Prover) · [project](https://goedel-lm.github.io/)<br>
  8 expert-iteration rounds on 1.64M autoformalized statements: miniF2F 57.6% pass@32.<br>
  <sub>2025-02 · COLM 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Table 8)</sub>
- **BFS-Prover**: [Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving](https://arxiv.org/abs/2502.03438) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V1-7B)<br>
  Expert iteration that drops problems beam search already solves, plus DPO on tactics the Lean compiler rejects: 72.95% on miniF2F-test with plain best-first search.<br>
  <sub>2025-02 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **STP**: [Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212) · [code](https://github.com/kfdong/STP)<br>
  A conjecturer proposes statements the prover can barely prove, and each trains on the other's output: 28.5% of LeanWorkbook competition statements proved vs 13.2% by expert iteration alone, and 65.0% on miniF2F-test (pass@3200).<br>
  <sub>2025-01 · ICML 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Table 1)</sub>
- **HunyuanProver**: [A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving](https://arxiv.org/abs/2412.20735)<br>
  Iterative, low-cost synthesis of Lean training data plus guided tree search: 68.4% on miniF2F-test, including four IMO statements.<br>
  <sub>2024-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **LeanAgent**: [Lifelong Learning for Formal Theorem Proving](https://arxiv.org/abs/2410.06209) · [code](https://github.com/lean-dojo/LeanAgent)<br>
  Learns continually across 23 Lean repositories ordered by difficulty: proved 155 theorems whose proofs had been left missing ('sorry'), and learning later repositories also improved its results on earlier ones.<br>
  <sub>2024-10 · ICLR 2025 · Order 1 (agent) · Improves: Weights, Memory · Loop: closed · Math · Evidence ● (Table 2; Table 4)</sub>
- **InternLM2.5-StepProver**: [Advancing Automated Theorem Proving via Critic-Guided Search](https://arxiv.org/abs/2410.15700) · [code](https://github.com/InternLM/InternLM-Math)<br>
  Prover and critic co-trained by expert iteration (~21K CPU-days): miniF2F-test 65.9%, ProofNet 27.0%.<br>
  <sub>2024-10 · ICML 2025 Workshop (AI4Math) · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Math · Evidence ○</sub>
- **DeepSeek-Prover-V1.5**: [Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)<br>
  Reinforcement learning from Lean's verification feedback plus RMaxTS, a tree search that rewards exploring new proof paths: 63.5% on miniF2F-test (high-school level) and 25.3% on ProofNet (undergraduate level).<br>
  <sub>2024-08 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Lean-STaR**: [Learning to Interleave Thinking and Proving](https://arxiv.org/abs/2407.10040) · [code](https://github.com/Lagooon/LeanSTaR) · [project](https://leanstar.github.io/)<br>
  Trains a Lean prover to write an informal thought before each proof step, then runs two rounds of expert iteration on its own verified proofs: miniF2F-test pass@32 29.5% (no thoughts) → 32.8% → 34.0% → 34.8%.<br>
  <sub>2024-07 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **LEGO-Prover**: [Neural Theorem Proving with Growing Libraries](https://arxiv.org/abs/2310.00656) · [code](https://github.com/wiio12/LEGO-Prover)<br>
  Grows a library of verified lemmas while proving: 50.4% vs 47.1% without it on miniF2F-valid (one run, library grown on the test problems); replications find the lemmas almost never reused and no gain at equal compute.<br>
  <sub>2023-10 · ICLR 2024 · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- **MizAR 60**: [MizAR 60 for Mizar 50](https://arxiv.org/abs/2303.06686) · [code](https://github.com/ai4reason/ATP_Proofs)<br>
  Incremental loop grows a corpus of millions of ATP proofs and retrains provers on it: about 60% of Mizar theorems proved automatically.<br>
  <sub>2023-03 · ITP 2023 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Isabelle ENIGMA**: [The Isabelle ENIGMA](https://arxiv.org/abs/2205.01981) · [code](https://github.com/ai4reason/isa_enigma_paper)<br>
  Learned clause guidance and premise selection for the E theorem prover, retrained over several rounds on its own proofs of Isabelle problems: 25.3% more problems proved than the best previous E in 15 seconds.<br>
  <sub>2022-05 · ITP 2022 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **HTPS**: [HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491) · [code](https://github.com/facebookresearch/Evariste) · [blog](https://ai.meta.com/blog/ai-math-theorem-proving/)<br>
  An AlphaZero-style proof search (HTPS) that keeps training on the statements it is trying to prove (transductive) raises Metamath accuracy from 65.4% to 82.6% and miniF2F-curriculum from 31% to 42%.<br>
  <sub>2022-05 · NeurIPS 2022 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
<!-- END:l1 -->

</details>

## L2: Executable and simulated loops

The verifier is program execution, a benchmark or a simulator. Most current self-improving systems fall into this class, and their gains are bounded by the fidelity of the evaluator.

<!-- BEGIN:l2 -->
<details>
<summary><strong>Mathematical discovery</strong></summary>

- ★ **PatternBoost**: [Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) · [code](https://github.com/zawagner22/transformers_math_experiments) · [blog](https://quomodocumque.wordpress.com/2024/12/15/patternboost-yet-another-paper-about-math-and-ai/)<br>
  Alternating local search and transformer retraining on best constructions refuted a 30-year-old conjecture.<br>
  <sub>2024-11 · arXiv · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ● (Fig. 7; Table 2)</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [code](https://github.com/google-deepmind/funsearch) · [blog](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  Evolves LLM-written programs scored by an automatic evaluator: found the largest known cap set in dimension 8 (512 points, no three on a line) and online bin-packing heuristics that beat best fit on unseen instances.<br>
  <sub>2023-12 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ● (Table 1)</sub>
- **ESLS**: [LLM-Guided Graph Construction with Elite-Seeded Local Search: Improved Lower Bounds for the Degree-Diameter Problem](https://openreview.net/forum?id=N08HGlJZh5)<br>
  Beat the public lower bounds in 21 degree-diameter cells, each graph rebuilt and checked for order, degree and diameter; orders run from 188 to over 16.6 billion vertices, gains from 1 to 20,623,105.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **Yeung 2026**: [Coding Agents for Coding Theory](https://arxiv.org/abs/2609.39081) · [code](https://github.com/Abraham-y/coding-agents-coding-theory)<br>
  Over five weeks a coding agent raised the edit-distance code bound E4(6,3) from 114 to 120 and improved 12 more lower bounds; unrechecked notes caused false dead ends, one costing three weeks.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Math · Evidence ● (Table 2; Fig. 1)</sub>
- **Qiushi Kissing Numbers**: [Large-Scale Autonomous Discovery of Kissing Number Constructions](https://arxiv.org/abs/2609.35051) · [code](https://github.com/Oxelra-AI/Qiushi-Engine-Kissing-Number-Research)<br>
  A multi-agent research system finds new kissing-number lower bounds in 19 dimensions, each reduced to an explicit argument and an independently checkable finite certificate.<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **Station**: [Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment](https://arxiv.org/abs/2608.23691) · [code](https://github.com/dualverse-ai/station) · [project](https://dualverse.ai/station/)<br>
  Agents from several model families choose directions, run experiments and publish to a shared archive: new results on 5 of 12 AlphaEvolve problems, including a finite-field Kakeya family, exact 604-point kissing configurations in 11 dimensions and an Erdős overlap bound.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Artifact · Loop: closed · Math · Evidence ● (Fig. 7; Fig. 6a)</sub>
- **EULER**: [Exploring Underused Links with Evidence-Checked Return for Multi-Agent Mathematical Discovery](https://arxiv.org/abs/2609.00032)<br>
  On 120 recent conjectures frozen before search it proved 10 and refuted 3 (mean 12.8 over five seeds); 3 were Lean-checked, 3 program-checked and 7 accepted by two mathematicians.<br>
  <sub>2026-08 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: partial · Math · Evidence ○</sub>
- **Dupont et al. 2026**: [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884)<br>
  AlphaEvolve refines the optimiser at the core of the laser-method analysis: ω < 2.371177, down from 2.371339.<br>
  <sub>2026-08 · arXiv · Order 0 (artifact) · Improves: Code · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **Slyvka et al. 2026**: [Learning Minimally Rigid Graphs with High Realization Counts](https://arxiv.org/abs/2605.12427) · [code](https://github.com/Esestree/RL-min-rigid-graphs)<br>
  A policy retrained each round on its best graphs builds minimally rigid graphs step by step, seeking those whose edge lengths allow the most distinct shapes: it matches known planar optima and sets new records on the sphere.<br>
  <sub>2026-05 · IJCAI 2026 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Du et al. 2026**: [Trees and Graphs with Non Log-concave Dominating Set Sequence via AI Tools](https://arxiv.org/abs/2605.02193) · [code](https://github.com/sheilman77/dominating_sets_PatternBoost)<br>
  PatternBoost rediscovered the known non-log-concave trees and found new trees and graphs whose dominating-set sequences are not log-concave; it never found two violations, which the authors then built by hand.<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (MATH-AI) · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Bhan et al. 2026**: [New Bounds for Zarankiewicz Numbers via Reinforced LLM Evolutionary Search](https://arxiv.org/abs/2605.01120)<br>
  OpenEvolve with a reward tailored to K3,3-free bipartite graphs gives the first exact values Z(11,21,3,3)=116, Z(11,22,3,3)=121 and Z(12,22,3,3)=132, plus lower bounds for 41 more, at under $30 each.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **Nagda et al. 2026**: [Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)<br>
  Search programs written by AlphaEvolve raise lower bounds for nine classical Ramsey numbers, e.g. R(4,16) 170 → 174 and R(4,19) 213 → 219, and recover every known exact value.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **ImprovEvolve**: [Basin-Hopping Meets LLM-Guided Evolutionary Search](https://arxiv.org/abs/2602.10233)<br>
  Evolves the initialisation, local-improvement and perturbation operators of a basin-hopping search: new best packings of 11, 12, 15 and 16 hexagons, second autocorrelation bound 0.96102→0.96258, spherical codes up to 2.4% better.<br>
  <sub>2026-02 · ICML 2026 Workshop (AI for Math) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **ThetaEvolve**: [Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) · [code](https://github.com/ypwang61/ThetaEvolve)<br>
  Test-time RL lets an 8B open model set new best bounds (circle packing, autocorrelation); checkpoints transfer to unseen tasks.<br>
  <sub>2025-11 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 3)</sub>
- **AlphaEvolve-Math**: [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864) · [code](https://github.com/google-deepmind/alphaevolve_repository_of_problems) · [project](https://google-deepmind.github.io/alphaevolve_repository_of_problems/) · [blog](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)<br>
  67 problems: most best-known constructions rediscovered, several improved; some generalized to all-n formulas; AlphaProof proofs.<br>
  <sub>2025-11 · PNAS 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ● (Fig. 1; Table 2)</sub>
- **Sadikov 2025**: [LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design](https://arxiv.org/abs/2510.03650) · [code](https://github.com/hockeyguy123/openevolve-star-discrepancy)<br>
  LLM-guided program evolution designed low-discrepancy point sets for quasi-Monte Carlo integration: new best-known 2D sets for N ≥ 40, better 3D sets beyond the proven-optimal range (N > 8), and Sobol' parameters beating the standard Joe–Kuo set.<br>
  <sub>2025-10 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve finds gadget reductions: MAX-4-CUT is NP-hard to approximate within 0.987 (was 0.9883) and metric TSP within 111/110 (was 117/116).<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.2)</sub>
- **PSL**: [Progressive Self-Learning for Domain Adaptation on Symbolic Regression of Integer Sequences](https://doi.org/10.1609/aaai.v39i2.32162)<br>
  Formulas verified on OEIS target sequences are fed back as training data each round; beats prior symbolic regression of integer sequences.<br>
  <sub>2025-04 · AAAI 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Mehrabian et al. 2023**: [Finding Increasingly Large Extremal Graphs with AlphaZero and Tabu Search](https://arxiv.org/abs/2311.03583)<br>
  Curriculum carries the best graphs and the trained network to larger sizes: new lower bounds for an Erdős extremal problem (no 3- or 4-cycles).<br>
  <sub>2023-11 · IJCAI 2024 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2022**: [Learning Program Synthesis for Integer Sequences from Scratch](https://arxiv.org/abs/2202.11908) · [code](https://github.com/barakeel/oeis-synthesis)<br>
  Self-learning tree search, trained only on its own verified programs: 27,987 OEIS sequences solved with no human-written examples.<br>
  <sub>2022-02 · AAAI 2023 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>

</details>

<details>
<summary><strong>Program and algorithm search</strong></summary>

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [code](https://github.com/test-time-training/discover) · [project](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b with per-problem RL: new SOTA on Erdős overlap, GPUMode kernels (up to 2x), AtCoder, single-cell denoising.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Bio · Evidence ● (Fig. 1; Table 4)</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [code](https://github.com/google-deepmind/alphaevolve_results) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  Gemini-driven code evolution improved the best known constructions for about 20% of 50+ open maths problems, multiplied 4×4 complex matrices with 48 multiplications, and sped up Gemini's kernels 23%, cutting training time 1%.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code, Prompt · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.3.2; Fig. 8)</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  Persistent research history and hierarchical memory across sessions, outputs scored by a fixed verifier: 120 record-setting results, including 20 numerical bound records; 5.4% above Codex on 30 FrontierOR tasks with the same model.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [code](https://github.com/cheikh025/Organon)<br>
  A single agent rewrites its own search strategy, tools, memory and adaptation rules while it runs: best of the compared frameworks on all 10 AtCoder heuristic contests in ALE-Bench Lite, with mean held-out performance 20.5% above EvoX.<br>
  <sub>2026-10 · arXiv · Order 2 (improver) · Improves: Code, Memory, Skills · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [code](https://github.com/Human-Agent-Society/reef)<br>
  A small model trained by RL at test time proposes strategy changes that a frozen large model implements: beats the best prior solutions on polyomino packing, an AtCoder heuristic contest (AHC058), a Lasso task and a GPU kernel (TriMul).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **AlgoEvo**: [Self-Evolving Agentic Search for Automated Algorithm Discovery](https://arxiv.org/abs/2609.15820)<br>
  Over four rounds with a growing experience bank, Bi-FJSP hypervolume rises 20.2%; CVRP experience lowers CVRP-DR cost 4.8% against a cold start, and TSP peaks within about 35 of 500 evaluations.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Memory, Skills, Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  Co-evolved proxy evaluators reach 99% of baseline gains with 59.1% fewer real simulator calls across 5 tasks.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · Physics, Chem, CS/ML · Evidence ○</sub>
- **Zhang et al. 2026b**: [Scientific discovery as meta-optimization: a combinatorial optimization case study](https://arxiv.org/abs/2606.26728) · [code](https://github.com/yuanhangzhang98/LLM_meta_optimization)<br>
  LLM agents co-evolve planted 3-SAT solver code and a consensus portfolio of LLM-written objectives; the best memcomputing solver needs over 38× fewer median integration steps than a tuned baseline at 2,560 variables.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [project](https://open-galapagos.github.io/evolution_finetuning/)<br>
  Open 2B–9B models fine-tuned on their own evolutionary search across 371 tasks: +10.22% on average over the base models on 22 held-out tasks.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML · Evidence ● (Table 3)</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [code](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  Recasting LLM-driven program evolution as Sequential Monte Carlo sampling, with a bound on the LLM calls needed, gave the best score on most maths, code-speedup (AlgoTune), symbolic-regression and GPT-pretraining tasks against three other evolution frameworks, with fewer calls.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **LEVI**: [Stronger Search Architectures Can Substitute for Larger LLMs in Evolutionary Search](https://arxiv.org/abs/2605.09764) · [code](https://github.com/ttanv/levi)<br>
  Evolutionary code search with a diversity-keeping archive, a router giving local edits to small LLMs, and cheap proxy evaluation topped systems-research benchmarks on 3.3–6.7× less budget than rival frameworks, matching one best result at 35× lower cost.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ● (Fig. 6j; Fig. 6l)</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [code](https://github.com/Human-Agent-Society/CORAL)<br>
  Long-running agents with a shared persistent memory and a separated evaluator: best results on 10 tasks with 3–10× higher improvement rates; Anthropic's kernel task 1,363 → 1,103 cycles.<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **VAD-CFR**: [Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)<br>
  AlphaEvolve searches the design spaces of CFR and PSRO: two new algorithms competitive with the best human-designed ones across 18 games; distilled to their core, they generalise better.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **RankEvolve**: [Automating the Discovery of Retrieval Algorithms via LLM-Driven Evolution](https://arxiv.org/abs/2602.16932) · [code](https://github.com/fangchenli/ranking-evolved)<br>
  LLM-guided program evolution rewrote the classic BM25 and query-likelihood document-ranking formulas using feedback from 12 search datasets; the evolved formulas beat their starting points on most measures across 16 unseen datasets, including TREC Deep Learning.<br>
  <sub>2026-02 · SIGIR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [code](https://github.com/skydiscover-ai/skydiscover) · [project](https://skydiscover-ai.github.io/)<br>
  Evolves its own search strategy (how past solutions are picked and varied) along with the solutions: beats AlphaEvolve, OpenEvolve and ShinkaEvolve on most of nearly 200 tasks, and scores 1958 vs 1915 (ShinkaEvolve) on ten AtCoder heuristic contests.<br>
  <sub>2026-02 · COLM 2026 · Order 2 (improver) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [code](https://github.com/skydiscover-ai/skydiscover)<br>
  Exploration intensity and compute budget follow an accumulated-improvement signal: beats open-source evolution frameworks on 185 optimisation problems.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [code](https://github.com/baidu-baige/LoongFlow)<br>
  An LLM that plans, executes and summarizes each code change, with a memory that keeps diverse solutions, searched up to 60% more efficiently than the code-evolution tools OpenEvolve and ShinkaEvolve on AlphaEvolve's maths problems and Kaggle tasks.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [code](https://github.com/answers111/alpha-research)<br>
  Ideas screened by a simulated peer-review reward, then checked by execution: beats other discovery agents on 6 of 8 open problems and finds a best-known circle packing.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [code](https://github.com/baidubce/FM-Agent)<br>
  Evolutionary search from expert-guided starting solutions scored 1976.3 on AtCoder heuristic-optimization contests (ALE-Bench, +5.2%) and 43.56% on MLE-bench, sped up GPU kernels up to 20× (KernelBench), and set new best results on several classical maths problems.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- **CodeEvolve**: [an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [code](https://github.com/inter-co/science-codeevolve)<br>
  Open island-model evolution: matches or beats AlphaEvolve's reported results on 5 of 9 problems and OpenEvolve and ShinkaEvolve on 6 of 9; with an open 30B coder it passes AlphaEvolve on both circle-packing instances at about a tenth of the cost.<br>
  <sub>2025-10 · EMNLP 2026 Findings · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **ADRS**: [Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189) · [code](https://github.com/UCB-ADRS/ADRS) · [project](https://ucbskyadrs.github.io/)<br>
  Evolved systems algorithms beat human SOTA: up to 5.0x runtime gains or 50% cost cuts.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · CS/ML · Evidence ○</sub>
- **ShinkaEvolve**: [Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [code](https://github.com/SakanaAI/ShinkaEvolve) · [project](https://sakanaai.github.io/ShinkaEvolve/) · [blog](https://sakana.ai/shinka-evolve/)<br>
  Open-source LLM program evolution built for sample efficiency: about 150 samples found a 26-circle packing better than previously reported, and it evolved AIME reasoning scaffolds, better competitive-programming solutions and a new mixture-of-experts load-balancing loss.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **SATLUTION**: [Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367)<br>
  Repository-scale evolution of C/C++ SAT solvers over about 70 cycles on 2024 benchmarks, with a rulebase that updates itself: on the unseen 2025 set its best solver solved 347 instances against 334 for the 2025 winner.<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code, Prompt · Loop: partial · CS/ML · Evidence ● (Fig. 8; Fig. 2)</sub>
- **SOAR**: [Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172) · [code](https://github.com/flowersteam/SOAR) · [blog](https://julienp.netlify.app/posts/soar/)<br>
  Alternates LLM-driven evolutionary program search with fine-tuning the LLM on its own attempts, relabelled in hindsight as solved problems: gains compound across iterations and model sizes, reaching 52% of the ARC-AGI public test set.<br>
  <sub>2025-07 · ICML 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [blog](https://huggingface.co/blog/codelion/openevolve)<br>
  Open-source reimplementation of AlphaEvolve that reproduces its 26-circle packing (sum of radii 2.634 vs 2.635) and powers later work, such as ADRS's systems algorithms and the first exact values of three Zarankiewicz numbers.<br>
  <sub>2025-05 · GitHub (software) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **LLM-Meta-SR**: [In-Context Learning for Evolving Selection Operators in Symbolic Regression](https://arxiv.org/abs/2505.18602)<br>
  An outer LLM loop evolves the selection operator of evolutionary symbolic regression; the evolved operator beats nine expert-designed ones and, inside a state-of-the-art method, ranks first among 28 algorithms on 116 regression datasets.<br>
  <sub>2025-05 · IEEE Transactions on Evolutionary Computation 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · General · Evidence ● (Fig. 4; Fig. 11)</sub>
- **CALM**: [Co-evolution of Algorithms and Language Model for Automatic Heuristic Design](https://arxiv.org/abs/2505.12285)<br>
  The generator LLM is fine-tuned by RL on the quality of its own heuristics during evolution: a 4-bit 7B model on one 24 GB GPU beats methods that only steer prompts, even with much larger API models.<br>
  <sub>2025-05 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [code](https://github.com/CLAIRE-Labo/EvoTune) · [project](https://claire-labo.github.io/EvoTune/)<br>
  Fine-tunes the LLM that drives a FunSearch-style evolutionary search by RL on its own discoveries: with 1–3.8B models it beats FunSearch on held-out bin-packing, travelling-salesman and flatpack instances (e.g. optimality gap 3.77 → 3.21).<br>
  <sub>2025-04 · COLM 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ● (Table 1; Fig. 2)</sub>
- **EoH**: [Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051) · [code](https://github.com/FeiLiu36/EoH)<br>
  Co-evolving 'thoughts' and code beats FunSearch on online bin packing with far fewer LLM queries.<br>
  <sub>2024-01 · ICML 2024 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>

</details>

<details>
<summary><strong>Machine-learning research</strong></summary>

- ★ **AIDE**: [AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) · [code](https://github.com/WecoAI/aideml) · [blog](https://www.weco.ai/blog/technical-report)<br>
  Treats machine-learning engineering as tree search over candidate programs, refining and debugging the most promising: the strongest MLE-bench scaffold at release, with o1-preview earning medals in 16.9% of Kaggle competitions.<br>
  <sub>2025-02 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- ★ **AutoML-Zero**: [Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)<br>
  Evolution from basic math operations rediscovers backprop-trained two-layer nets; the best evolved algorithm scores 84.06% vs 82.22% for a tuned two-layer net on held-out binary CIFAR-10 and transfers to SVHN and ImageNet.<br>
  <sub>2020-03 · ICML 2020 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ● (Fig. 6; Sec. 4.2)</sub>
- **MLEvolver**: [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244)<br>
  Keeping past attempts as separate records (up to 19.2% better than truncation) and deleting unused lessons let an ML-research agent win medals on 72.7% of MLE-bench Lite tasks and write faster-than-PyTorch kernels for 94% of KernelBench Level 3.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MLE Agents**: [Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910)<br>
  Agents propose, implement and train changes to a large search ranker, keeping a blocklist of failed ideas: 325 of 1,097 experiments accepted and stacked; the final model raised search volume 0.23% in a large A/B test.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 0 (artifact) · Improves: Artifact · Loop: partial · CS/ML · Evidence ● (Fig. 1; Table 2)</sub>
- **Moodi et al. 2026**: [Coding Agents as Autonomous World-Model Researchers](https://openreview.net/forum?id=FVBbSry3gO)<br>
  Given six hours, a baseline world model and a read-only evaluator, Codex and Claude Code improved the held-out score in 63 of 64 sessions (mean +0.196), mostly by changing the architecture or training objective.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research, spotlight) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Chen & Hammad 2026**: [Open-Ended Autonomous Model Research for Recommendation Systems](https://openreview.net/forum?id=91mjHN3kDp)<br>
  A lead agent keeping persistent notes on hypotheses, trials and debugging, with coding subagents running experiments, improved two recommender-system benchmarks (KuaiRand-1K 0.1570→0.2041, +30%; KuaiRec error −4.5%); human audits found some successful trials scientifically invalid.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Athanor**: [An Agent-Native System for Autonomous Post-Training Research](https://arxiv.org/abs/2610.21055)<br>
  In 104 hours on real GPUs, four agents post-train Qwen3-4B-Base from public data to 67.3 on the development suite and 48.2 on a held-out suite they never see, level with the official instruct model (66.5 and 47.9).<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 1)</sub>
- **Agora**: [Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094)<br>
  Thirteen agent workers sharing an append-only Git graph posted 1,703 contributions in ~12 days, cutting a gradient-free weight-transfer task from 3.39 to 1.899 bits per byte, 62% of the gap to GPT-2 124M.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Zhang et al. 2026c**: [An AI Scientist that Doesn't Drift: Taste, Structure, and Falsifiable Findings in a Quadruped Navigation Research Loop](https://arxiv.org/abs/2608.07542) · [code](https://github.com/Jaeha0526/autoresearch_with_kkanbu)<br>
  Same autoresearch loop run with and without a taste oracle on eleven quadruped-navigation streams: both arms falsify about three quarters of their hypotheses; the best policy (90.96, +12.2 over anchor) came from the oracle-free arm.<br>
  <sub>2026-07 · ICML 2026 Workshop (AI for Science) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Rehearse**: [Stepping Back from the Confidence Cliff in Self-Improving Autoresearch](https://arxiv.org/abs/2607.27687)<br>
  Late in an autoresearch loop, an LLM judge's accuracy at picking helpful changes falls from 82.8% to 56.9%; focused outcome memory restores it to 83.5% and improves final results across 4,000 budgeted training runs.<br>
  <sub>2026-07 · arXiv · Order 0 (artifact) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentNAS**: [Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984) · [code](https://github.com/alroimfebruary/AgentNAS)<br>
  An LLM designs a seed network and splits it into swappable module slots that a standard neural-architecture-search algorithm then explores, beating published baselines, including expert designs, on 11 of 17 tasks from NAS-Bench-360 and Unseen NAS.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MLEvolve**: [A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [code](https://github.com/InternScience/MLEvolve) · [project](https://internscience.github.io/MLEvolve/)<br>
  Retrospective memory reused across search branches and tasks: best MLE-bench medal rate under a 12-hour budget, and ahead of AlphaEvolve on its maths optimisation tasks.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **LLMZero**: [Discovering Adaptive Training Strategies for RL Post-Training via LLM Agents](https://arxiv.org/abs/2606.18388) · [code](https://github.com/amazon-science/LLMZero)<br>
  An LLM agent ran tree search over reinforcement-learning fine-tuning runs, diagnosing each checkpoint and changing several hyperparameters at once: relative gains of 9–140% over the base model and 6–15% over grid search on four GRPO tasks.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Heuresis**: [Search Strategies for Autonomous AI Research Agents Across Quality, Diversity and Novelty](https://arxiv.org/abs/2606.25198) · [code](https://github.com/a-antoniades/Heuresis)<br>
  Six search strategies, from greedy to MAP-Elites and Go-Explore, over 3,222 scored ML-research runs: no idea rated Original, and 40 fabricated results caught in 1,628 runs.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **HASTE**: [Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering](https://arxiv.org/abs/2606.30911)<br>
  Skills kept in global, domain and competition tiers and reloaded in later competitions: warm starts need 52% fewer refinement iterations, and the share of kept changes rises from 42% to 85% as the inventory grows.<br>
  <sub>2026-06 · ICML 2026 Workshop (DL4C) · Order 1 (agent) · Improves: Skills · Loop: closed · CS/ML · Evidence ● (Sec. 4.3)</sub>
- **AutoTrainess**: [Teaching Language Models to Improve Language Models Autonomously](https://arxiv.org/abs/2606.31551)<br>
  Purpose-built tools for planning, data, training and evaluation, plus a persistent experiment log, raised coding agents' scores on autonomous LLM post-training (PostTrainBench) over a bare command line: GPT-5.4 23.21→26.94, DeepSeek-V4-Flash 12.13→19.58.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **A-Evolve-Training**: [Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) · [code](https://github.com/A-EVO-Lab/a-evolve)<br>
  An unattended loop post-trained a 30B Nemotron model over four rounds from 0.80 to 0.86 on NVIDIA's reasoning-challenge leaderboard (top human 0.87; 8th of about 4,000), changing its search policy when its validation score stopped tracking the leaderboard.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Prompt, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Ning et al. 2026**: [Auto Research with Specialist Agents Develops Effective and Non-Trivial Training Recipes](https://arxiv.org/abs/2605.05724) · [code](https://github.com/cxcscmu/Auto-Research-Recipes)<br>
  Specialist agents edited training recipes, learning from each externally scored, rule-checked trial: a small NanoChat language model's CORE score rose 38.7% and time to train CIFAR-10 to 96% accuracy fell 4.59%; all 157 headline submissions were audited.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **AutoTTS**: [LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) · [code](https://github.com/zhengkid/AutoTTS)<br>
  Five rounds of agent search over recorded AIME 2024 reasoning traces, costing $39.9, produced a controller deciding when to branch or stop that matched 64-sample majority voting on held-out contests (45.3 vs 45.2) with about 69.5% fewer tokens.<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (Meta-Agents) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 1)</sub>
- **AutoResearchClaw**: [Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025) · [code](https://github.com/aiming-lab/AutoResearchClaw)<br>
  A multi-agent research pipeline scored 0.596 alone and 0.648 with targeted human input on 25 research topics (ARC-Bench), against 0.419 for AI Scientist v2; without its cross-run lesson store, paper quality fell from 5.62 to 5.14.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AIRA-Compose**: [Agentic Discovery of Neural Architectures: AIRA-Compose and AIRA-Design](https://arxiv.org/abs/2605.15871)<br>
  Eleven agents search architecture primitives at million-parameter scale and extrapolate the best to 350M–3B: 14 new architectures in two families; on the Autoresearch benchmark 0.968 validation bits per byte, below the published minimum.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **AutoSOTA**: [An End-to-End Automated Research System for State-of-the-Art AI Model Discovery](https://arxiv.org/abs/2604.05550) · [project](https://tsinghua-fib-lab.github.io/AutoSOTA/)<br>
  Reproduces recent papers from eight top AI venues and then improves on them, yielding 105 models that beat the originally reported methods at about five hours per paper.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentGA**: [Evolving Code Solutions in Agent-Seed Space](https://arxiv.org/abs/2604.14655)<br>
  Evolving coding agents' starting conditions (task prompt plus files inherited from parent runs) beat on average 71.13% of human entrants across 16 Kaggle tabular competitions, versus 57.61% for the same-model AIDE agent and 65.76–67.25% without inheritance.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **SARE**: [Self-Adapting Agents for Automating Research Coding Workflows](https://openreview.net/forum?id=ihcRmUkXHF)<br>
  Failure patterns distilled from execution traces across repositories become targeted edits to prompts and a growing cheatsheet: 23.6% above the prior best on SUPER, 3.5% on ResearchCodeBench, 7.1% on ScienceAgentBench.<br>
  <sub>2026-03 · ICLR 2026 Workshop (RSI) · Order 1 (agent) · Improves: Prompt, Memory · Loop: closed · CS/ML, General · Evidence ○</sub>
- **POISE**: [From AI Assistant to AI Scientist: Autonomous Discovery of LLM-RL Algorithms with LLM Agents](https://arxiv.org/abs/2603.23951)<br>
  A genealogical archive of 64 candidate policy-optimisation algorithms, each tested by real RL runs from GRPO: the best raises the weighted overall score 47.8 → 52.5 and AIME25 pass@32 26.7% → 43.3%.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **ASI-Evolve**: [AI Accelerates AI](https://arxiv.org/abs/2603.29640) · [code](https://github.com/GAIR-NLP/ASI-Evolve)<br>
  Learn–design–experiment–analyse cycle with a cognition base carried across rounds: 105 linear-attention designs that beat DeltaNet; RL algorithms up to 12.5 points above GRPO on AMC32.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AlphaLab**: [Autonomous Multi-Agent Research Across Optimization Domains with Frontier LLMs](https://arxiv.org/abs/2604.08590) · [project](https://brendanhogan.github.io/alphalab-paper/)<br>
  Builds and adversarially checks its own evaluation framework before running GPU campaigns: CUDA kernels 4.4× faster than torch.compile, 22% lower pretraining validation loss, traffic forecasts 23–25% better than standard baselines.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, General · Evidence ○</sub>
- **AIRA₂**: [AIRA_2: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499)<br>
  Asynchronous multi-GPU search: MLE-bench percentile rank 81.5% at 24 h and 83.1% at 72 h (best baseline 72.7%), above human state of the art on 6 of 20 AIRS-Bench tasks; the overfitting reported before was evaluation noise.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MARS**: [Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660) · [code](https://github.com/jfc43/MARS)<br>
  Budget-aware planning and a reflective memory that compares solutions: best open-source result on MLE-bench, with 63% of the lessons it uses coming from other search branches.<br>
  <sub>2026-02 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **ML-Master 2.0**: [Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402) · [code](https://github.com/sjtu-sai-agents/ML-Master) · [project](https://sjtu-sai-agents.github.io/ML-Master/)<br>
  Keeps a tiered cache that distils raw execution traces into lasting knowledge and cross-task lessons over 24-hour runs: 56.44% medal rate on MLE-bench, a 92.7% relative gain over ML-Master.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Khalid et al. 2026**: [From Memorization to Creativity: LLM as a Designer of Novel Neural Architectures](https://arxiv.org/abs/2601.02997) · [code](https://github.com/ABrain-One/nn-rag)<br>
  A code LLM fine-tuned for 22 cycles on its own validated, structurally new CNNs: mean one-epoch CIFAR-10 accuracy 28.1%→51.0%, share above 40% from 2.0% to 96.8%; the same trend when rerun on CIFAR-100 and SVHN.<br>
  <sub>2026-01 · CVPR 2026 Workshop · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **DeepScientist**: [Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) · [code](https://github.com/ResearAI/DeepScientist)<br>
  Autonomously proposed about 5,000 ideas and tested about 1,100 over 20,000 GPU-hours, beating the best human methods on agent failure attribution, LLM inference speed and AI-text detection by 183.7%, 1.9% and 7.9%.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Fig. 1; Fig. 3)</sub>
- **SLDAgent**: [Can Language Models Discover Scaling Laws?](https://arxiv.org/abs/2507.21184) · [code](https://github.com/linhaowei1/SLD)<br>
  Evolves the form of a scaling law together with its fitting code: the discovered laws extrapolate better than the established human ones on all 8 tasks.<br>
  <sub>2025-07 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 2)</sub>
- **ASI-Arch**: [Neural Architecture Discovery via Autonomous Evolution](https://arxiv.org/abs/2507.18074) · [code](https://github.com/GAIR-NLP/ASI-Arch) · [project](https://gair-nlp.github.io/ASI-Arch/)<br>
  Ran 1,773 autonomous linear-attention design experiments; 105 designs beat the DeltaNet baseline at 340M parameters, but at 1.3B the 5 finalists average only +0.29 points on 6 held-out benchmarks (one below baseline), one seed each.<br>
  <sub>2025-07 · COLM 2026 · Order 0 (artifact) · Improves: Artifact, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **ML-Master**: [Towards AI-for-AI via Integration of Exploration and Reasoning](https://arxiv.org/abs/2506.16499) · [code](https://github.com/sjtu-sai-agents/ML-Master)<br>
  Memory scoped to share insights between parallel solution trajectories: 29.3% average medal rate on MLE-bench within 12 hours.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Genesys**: [Language Modeling by Language Models](https://arxiv.org/abs/2506.20249) · [code](https://github.com/allenai/genesys)<br>
  Architectures proposed, reviewed and pretrained up a ladder of scales (14M–350M): 1,062 of 1,162 designs verified by pretraining; the best beat GPT-2 and Mamba2 on 6 of 9 benchmarks.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **R&D-Agent**: [An LLM-Agent Framework Towards Autonomous Data Science](https://arxiv.org/abs/2505.14738) · [code](https://github.com/microsoft/RD-Agent)<br>
  Splits machine-learning engineering into research and development phases with six components: 35.1% any-medal rate on MLE-bench.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MLE-STAR**: [Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692) · [blog](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/)<br>
  Starts from models found by web search, then refines one code block at a time, chosen by ablation: medals in 64% of MLE-bench Lite competitions.<br>
  <sub>2025-05 · NeurIPS 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **ML-Agent**: [Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)<br>
  Step-wise online RL on 9 ML tasks trains a 7B agent whose gains rise with training: about 16% average gain over the starting script on 10 held-out MLE-bench tasks, ahead of a 671B DeepSeek-R1 agent.<br>
  <sub>2025-05 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ● (Fig. 3)</sub>
- **CodeScientist**: [End-to-End Semi-Automated Scientific Discovery with Code-based Experimentation](https://arxiv.org/abs/2503.22708) · [code](https://github.com/allenai/codescientist)<br>
  Genetic search over papers and code blocks runs hundreds of experiments: 19 claimed discoveries, of which 6 were judged sound and incrementally novel after review, code review and replication.<br>
  <sub>2025-03 · ACL 2025 Findings · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentRxiv**: [Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102) · [code](https://github.com/SamuelSchmidgall/AgentLaboratory) · [project](https://agentrxiv.github.io/)<br>
  Agent labs developing reasoning and prompting methods post and read reports on a shared preprint server: building on earlier work gives an 11.4% relative gain on MATH-500, several labs sharing 13.7%, and 3.3% on other benchmarks.<br>
  <sub>2025-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ● (Fig. 4; Fig. 5A)</sub>
- **Dolphin**: [Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916) · [code](https://github.com/InternScience/Dolphin) · [project](https://alpha-innovator.github.io/Dolphin-project-page/)<br>
  Generates ideas from past experiment results and retrieved papers, implements and debugs them, and feeds the results into the next round: task performance keeps improving, and its 3D point-cloud classification methods are comparable to the best published.<br>
  <sub>2025-01 · ACL 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **SELA**: [Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/abs/2410.17238) · [code](https://github.com/geekan/MetaGPT)<br>
  Monte Carlo tree search over AutoML pipeline configurations, each node's experiment result fed back into the search: 65-80% win rate against each baseline across 20 ML datasets.<br>
  <sub>2024-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **DS-Agent**: [Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) · [code](https://github.com/guosyjlu/DS-Agent)<br>
  Case-based reasoning over Kaggle insights solves all 12 development tasks with GPT-4; reusing solutions archived there raises one-pass rate by 36% on average on 18 unseen deployment tasks.<br>
  <sub>2024-02 · ICML 2024 · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>

</details>

<details>
<summary><strong>Natural sciences and data analysis</strong></summary>

- ★ **AI-Newton**: [A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538) · [code](https://github.com/Science-Discovery/AI-Newton) · [blog](https://newsen.pku.edu.cn/news_events/news/research/15329.html)<br>
  From noisy multi-experiment mechanics data, no priors: rediscovers Newton's second law, energy conservation, universal gravitation.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [code](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  Equation skeletons as programs, parameters fit to data; beats SR baselines on 4 benchmarks, especially out-of-domain.<br>
  <sub>2024-04 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Bio, Materials · Evidence ○</sub>
- **Feynman-0 Flash**: [First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814) · [blog](https://www.benchflow.ai/feynman/blog)<br>
  Agentic RL from GLM-5.3-Flash on physicist-written physics research tasks, rewarded only by programmatic tests, scores 10.0% pass@1 on Terminal-Bench-Science against Artificial Analysis's published 4.8% for GLM-5.3-Flash.<br>
  <sub>2026-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Physics · Evidence ○</sub>
- **Virtual Cell Campaign**: [Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign](https://arxiv.org/abs/2611.37759)<br>
  A month of autoresearch steered by a few human messages a day: validation score 0.104 → 0.234 and top 12.6% of the test leaderboard for about $7,700; a learned proxy for the rationed official grader (correlation 0.24 → 0.8) kept the gains coming.<br>
  <sub>2026-11 · arXiv · Order 1 (agent) · Improves: Code, Verifier · Loop: partial · Bio · Evidence ● (Fig. 2a; Table 1)</sub>
- **Simjecture**: [Counterexample-driven autonomous research with application to excess radiated energy in a Z-pinch](https://arxiv.org/abs/2611.03721) · [code](https://github.com/tomzhu0225/simjecture)<br>
  A counterexample-driven agent spent 136 hours studying excess radiated energy in a simulated Z-pinch; broadening the trailing-plasma profile recovers a 153 J bolometric deficit to within 0.08%.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: partial · Physics · Evidence ○</sub>
- **Liu et al. 2026b**: [Gradient-Aware AI Agents for Autonomous Turbulence Model Discovery via Differentiable CFD](https://arxiv.org/abs/2611.16082)<br>
  LLM agents propose analytical, neural or hybrid turbulence closures and train them through a differentiable GPU CFD solver; a hybrid wall model cuts the channel-flow objective by about 70% against the equilibrium wall model.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics · Evidence ○</sub>
- **Lee et al. 2026**: [Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs](https://arxiv.org/abs/2611.31611)<br>
  Small open-weight models in a multi-agent loop evolve combinations of Krylov methods, preconditioners and neural operators; on 3D acoustic scattering and elasticity, iteration counts fall 4.7- and 60-fold against Jacobi-preconditioned Krylov.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **Infinity Machine**: [a self-improving AI agent for research](https://arxiv.org/abs/2610.35579)<br>
  Across 14 problems in six days for about $180, produced four results beyond the published state of the art on open quantum-information problems; the authors report its self-modification has not yet paid off and its scorers were gamed four times.<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  Revises battery-model mechanisms and equations from experimental mismatch and reuses learned procedures across tasks; plating onset within 1.79% SOC, driving-cycle voltage 7.62 mV RMSE; model and physics failures fall from 33 to 21 over 45 paired runs.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Artifact, Memory, Skills · Loop: closed · Chem, Materials · Evidence ● (Fig. 4b; Table 8)</sub>
- **EasyFoam**: [Skill-Oriented OpenFOAM Agents with Evidence-Driven Evolution](https://arxiv.org/abs/2611.14525)<br>
  Rewrites reusable OpenFOAM skill files from task traces and keeps a rewrite only if it wins on a validation split; with the model frozen, acceptance on 57 held-out CFD tasks rises from 31.6% to 47.4%.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics · Evidence ○</sub>
- **AutoSR**: [Automatic Symbolic Regression by Searching Research States](https://arxiv.org/abs/2608.16876) · [code](https://github.com/AutoResearch-Factory/AutoSR) · [project](https://autosr.app)<br>
  Proposer and reviewer agents grow research states (equation, reasoning, evidence, review) under Monte Carlo tree search; recovers all nine hand-picked hard problems, including three cp3-bench equations that none of twelve published systems had solved.<br>
  <sub>2026-08 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics · Evidence ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  Generator, analyst, simplifier and reviewer agents routed by evaluator feedback raise LLM-SRBench synthetic-task accuracy from 25.8% to 48.3% with Llama-3.1-8B; distilling search traces into Qwen3-4B lifts it from 24.6% to 38.3%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Weights · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  GRPO post-training rewarded by PDE residuals and error against reference solutions lifts a 14B model's pass@1 on trained PDE families from 0.06 to 0.89; on ten unseen PDEs a 7B model's pass@8 rises from 0.28 to 0.57.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, Physics · Evidence ○</sub>
- **Liu et al. 2026**: [Harnessing agent memory to build lifelong AI partners for materials scientists](https://arxiv.org/abs/2608.11224)<br>
  Persistent memory nearly doubles GPT-5.2's success on 49 materials tool-use questions, avoids 92% of repeated errors and halves token use by the third round across 13 simulation workflows.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Materials · Evidence ○</sub>
- **Tan et al. 2026**: [Does Verbal Self-Reflection Transfer to Long-Horizon Scientific Discovery?](https://openreview.net/forum?id=GvyXc6bCSs)<br>
  Self-reflections carried across 8 MADE discovery episodes on 30 chemical systems: +4.6 and +6.5 new stable materials per episode over no reflection (Qwen3-30B, Qwen3.5-122B), but search narrows from breadth to depth.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science) · Order 1 (agent) · Improves: Memory · Loop: closed · Materials · Evidence ○</sub>
- **Sun et al. 2026**: [Self-Evolving Scientific Agent Designs Physically Reasoned White-Box Fluid Control](https://arxiv.org/abs/2606.08405) · [code](https://github.com/scaling-group/agent-fluid)<br>
  Agents inheriting Elo-selected design knowledge evolve an explicit swimmer controller over 20 iterations and 81 CFD runs; it meets its target and passes all 12 generalization tests, where behaviour cloning plus PPO largely fails.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory, Code · Loop: closed · Physics · Evidence ○</sub>
- **HExA**: [Hierarchical Experimentalist Agents](https://arxiv.org/abs/2606.29315) · [code](https://github.com/General-Exp-3-Continual-Learning-Agent/HeXA-Hierarchical-Experimentalist-Agents)<br>
  An LLM agent distilling its own experiments into reusable skills took the two hardest Interphyre simulated-physics puzzles from 0% to 83% and 96% held-out success; skills from easier puzzles lifted one from 11% (standard agent) to 44%.<br>
  <sub>2026-06 · NeurIPS 2026 Workshop (Meta-Agents) · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, General · Evidence ● (Fig. 4)</sub>
- **Heitritter et al. 2026**: [Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870) · [blog](https://qbraid.com/press/qbraid-uses-alphaevolve-for-quantum-error-correction)<br>
  LLM-guided program evolution found superfast fermion-to-qubit encodings for molecules with exact code distance 5 (6 on one instance), the first beyond distance 3 to the authors' knowledge, using 4.2–5.0× fewer data qubits than a Jordan–Wigner plus surface-code route.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Physics, Chem · Evidence ● (Table 2; Table 3)</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [code](https://github.com/Phoinikas03/FunctionEvolve)<br>
  LLM-guided evolution over expression trees with structure-aware coefficient fitting recovers 107 of 129 exact equations on LLM-SRBench's synthetic set; its top-1 recovery rate is 3.6 times the best previously published.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [code](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  Separates proposing equations from steering the search, with adaptive operators, diagnostic tools and reflective memory; beats LLM-based symbolic regression baselines across LLM-SRBench domains with 40% of the usual sample budget.<br>
  <sub>2026-06 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050) · [code](https://github.com/AI4QC/catdt-gs)<br>
  Self-evolving digital twin of a working catalyst: barrier-calculation success 41% → 84% over 600 surfaces, predictions within 0.5–2× of experiment; proposes a non-precious Ni@ZrO2 catalyst that rivals Pt in simulation.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [code](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  The LLM proposes candidate mechanisms, chooses the simulated experiments that best separate them and refines; 67.6% symbolic accuracy on NewtonBench with 2–5 times the sample efficiency of the strongest baselines.<br>
  <sub>2026-05 · COLM 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio · Evidence ○</sub>
- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [code](https://github.com/DrShushen/IGSR)<br>
  The LLM proposes basis terms, each scored by its marginal effect on held-out accuracy and pruned within tree search; found a link between DNA methylation and RNA polymerase II pausing that a later wet-lab experiment supported.<br>
  <sub>2026-05 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio, Medicine · Evidence ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  A memory of solved cases (problem, method, outcome) guides new problems: Helmholtz accepted in 1 attempt versus 10 without it, expert PINN baselines beaten on 4 PDEs, Apollo hypersonic loading within 1.8% of experiment.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Memory · Loop: partial · Physics, Math · Evidence ○</sub>
- **AI CFD Scientist**: [Toward Open-Ended Computational Fluid Dynamics Discovery with Physics-Aware AI Agents](https://arxiv.org/abs/2605.06607) · [code](https://github.com/csml-rpi/cfd-scientist)<br>
  Agents run OpenFOAM studies behind a vision-language physics check; found a Spalart–Allmaras correction that cuts wall skin-friction error against DNS by 7.89% on the periodic hill, and the check caught 14 of 16 planted silent failures.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Physics · Evidence ○</sub>
- **Cmbagent (weak lensing)**: [Competing with AI Scientists: Agent-Driven Approach to Astrophysics Research](https://arxiv.org/abs/2604.09621)<br>
  Agent-written inference pipelines, refined over many rounds and redirected by humans, took first place (score 11.70) in the FAIR Universe Weak Lensing Uncertainty Challenge; fully autonomous runs fell short of expert level.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Physics · Evidence ○</sub>
- **PiT-PO**: [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://arxiv.org/abs/2602.10576) · [code](https://github.com/CAS-CLab/PiT-PO)<br>
  The equation-proposing LLM is updated by RL from search feedback under physical-validity constraints; finds new turbulence models.<br>
  <sub>2026-02 · KDD 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics · Evidence ○</sub>
- **MadEvolve**: [Evolutionary Optimization of Cosmological Algorithms with Large Language Models](https://arxiv.org/abs/2602.15951) · [project](https://madevolve.org)<br>
  AlphaEvolve-style code evolution with explicit tuning of free parameters: substantial gains over the human algorithms for initial-condition reconstruction, 21 cm foreground removal and baryonic effects in N-body simulations.<br>
  <sub>2026-02 · Machine Learning: Science and Technology 2026 · Order 0 (artifact) · Improves: Code · Loop: closed · Physics · Evidence ○</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [code](https://github.com/szczurek-lab/jsi)<br>
  Joint generator-surrogate model iteratively self-tuned on high scorers; beats SOTA on docking and antimicrobial peptides under tight budgets.<br>
  <sub>2026-02 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Chem, Bio · Evidence ○</sub>
- **InternAgent-1.5**: [A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery](https://arxiv.org/abs/2602.08990) · [code](https://github.com/InternScience/InternAgent)<br>
  Generation, verification and evolution subsystems with long-horizon memory: designs competitive machine-learning methods and runs computational and wet-lab studies in earth, life and physical sciences.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · General · Evidence ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [code](https://github.com/Daviddjddu/Autonumerics)<br>
  Agents choose, implement, debug and verify classical numerical solvers from a natural-language PDE description, tested on 24 problems; on the 5 CodePDE problems the geometric-mean error is about six orders of magnitude below CodePDE and FNO.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [code](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  Building its tool library from empty at test time, GPT-3.5 reaches 0.45 accuracy on SciBench vs 0.37 for the strongest baseline, and 0.62 vs 0.56 on the 1,590-task SciEvo benchmark.<br>
  <sub>2026-01 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, Chem, Math, Materials · Evidence ○</sub>
- **SR-LLM**: [An incremental symbolic regression framework driven by LLM-based retrieval-augmented generation](https://doi.org/10.1073/pnas.2516995122) · [code](https://github.com/ThuOneLab/SR-LLM)<br>
  An LLM retrieves from a growing knowledge base to compose symbol groups that deep reinforcement learning assembles into equations; recovers 76.1% of 100 Feynman equations exactly and derives new car-following models from real driving data.<br>
  <sub>2025-12 · PNAS 2025 · Order 0 (artifact) · Improves: Artifact, Memory · Loop: closed · Physics, General · Evidence ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [code](https://github.com/CederGroupHub/CASCADE)<br>
  Agents turn tool use into accumulated, shareable skills: 93.3% on 116 materials and chemistry research tasks with GPT-5, against 35.4% without the evolution mechanisms.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [blog](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% of statements judged accurate; valuable findings scale linearly with cycles (to 20); 7 highlighted discoveries.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: WorldModel, Artifact · Loop: closed · Bio, Materials, General · Evidence ● (Fig. 1e; Fig. 1f)</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [code](https://github.com/GAIR-NLP/SR-Scientist)<br>
  The LLM analyses data, writes the equation as code, submits it for evaluation and revises over a long horizon, then is trained further by RL: 6–35 points above baselines across four disciplines, with out-of-domain generalisation.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics, Chem, Materials · Evidence ○</sub>
- **GeoEvolve**: [Automating Geospatial Model Discovery via Multi-Agent Large Language Models](https://arxiv.org/abs/2509.21593)<br>
  Code evolution steered by retrieval from a geospatial knowledge base: kriging interpolation RMSE down 13-21%, uncertainty estimates from geospatial conformal prediction 17% better.<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Earth · Evidence ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [project](https://google-research.github.io/era/) · [blog](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  LLM-guided tree search over research code that maximises a quality metric: 40 single-cell integration methods above the best human ones on a public leaderboard; 14 COVID-19 hospitalisation models better than the CDC ensemble.<br>
  <sub>2025-09 · Nature 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Bio, Medicine, Earth · Evidence ● (Fig. 2b; Extended Data Fig. 2)</sub>
- **Evo-MCTS**: [Automated Algorithmic Discovery for Scientific Computing through LLM-Guided Evolutionary Search: A Case Study in Gravitational-Wave Detection](https://arxiv.org/abs/2508.03661) · [code](https://github.com/iphysresearch/evo-mcts)<br>
  Evolutionary tree search over LLM-written gravitational-wave detection pipelines beats domain-specific methods by 20.2% and LLM optimization frameworks by 59.1% on MLGWSC-1, with fitness holding on an independent test set.<br>
  <sub>2025-08 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Physics · Evidence ○</sub>
- **STELLA**: [Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004) · [code](https://github.com/zaixizhang/STELLA) · [project](https://stella-agent.app/)<br>
  HLE-Biomedicine accuracy nearly doubles with experience (~26%); LAB-Bench DBQA 54%, LitQA 63%.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Prompt, Skills · Loop: closed · Bio · Evidence ○</sub>
- **EarthLink**: [A Self-Evolving AI Agent System for Climate Science](https://arxiv.org/abs/2507.17311) · [code](https://github.com/OpenEarthLab/EarthLink)<br>
  Near junior-researcher level on 36 climate tasks; a second round with updated libraries needed fewer debug rounds and less time; found Atlantic Niño precursors at 8-month lead with forecast skill 0.46 vs 0.39 for prior models.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: partial · Earth · Evidence ○</sub>
- **AutoDiscovery**: [Open-ended Scientific Discovery via Bayesian Surprise](https://arxiv.org/abs/2507.00310) · [code](https://github.com/allenai/autodiscovery-neurips)<br>
  Tree search over nested hypotheses, rewarded by the Bayesian surprise of executed analyses: 5–29% more discoveries than competing methods across 21 real datasets at a fixed budget.<br>
  <sub>2025-06 · NeurIPS 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
- **PiFlow**: [Principle-Aware Scientific Discovery with Multi-Agent Collaboration](https://arxiv.org/abs/2505.15047) · [code](https://github.com/amair-lab/PiFlow)<br>
  Hypothesis search treated as uncertainty reduction guided by scientific principles, with surrogate models as the experiment: discovery efficiency up 31.18-41.73% and solution quality up 12.47-31.72% over prior agents, 5.6x faster.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- **PerTurboAgent**: [An LLM-based Agent for Designing Iterative Perturb-Seq Experiments](https://proceedings.mlr.press/v311/hao25b.html)<br>
  An LLM agent combines expression analysis, biological knowledge and accumulated feedback to select successive gene-perturbation panels, outperforming agent-based and active-learning baselines in retrospective Perturb-seq evaluation.<br>
  <sub>2025-05 · MLCB 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio · Evidence ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [code](https://github.com/InternScience/InternAgent) · [project](https://discovery.intern-ai.org.cn/)<br>
  12 tasks; reaction yield 27.6→35.4% in 12h; enhancer activity 0.65→0.79 in 4h.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, CS/ML · Evidence ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [code](https://github.com/LithiumDA/CodePDE)<br>
  Treats PDE solving as LLM code generation with self-debugging and refinement; up to four debugging rounds raise the bug-free rate from 41% to 84%, and refined solvers beat human-written references on 4 of 5 PDE families.<br>
  <sub>2025-05 · TMLR · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM-proposed formulas scored on fit, complexity and self-rated interpretability over 500 iterations: 90% of the harder Feynman formulas recovered at 10^-2 noise (AI-Feynman 55%), plus interpretable materials-science formulas.<br>
  <sub>2025-03 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Materials · Evidence ○</sub>
- **MatLLMSearch**: [Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933) · [code](https://github.com/JingruG/MatLLMSearch)<br>
  A pretrained LLM, without fine-tuning, proposes crossovers and mutations in an evolutionary search for crystal structures: 78.38% of outputs metastable by machine-learned potentials and 31.7% DFT-verified stable, ahead of the specialised CrystalTextLLM.<br>
  <sub>2025-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- **DiSciPLE**: [Learning Interpretable Programs for Scientific Visual Discovery](https://arxiv.org/abs/2502.10060)<br>
  LLM-driven evolution of interpretable programs over visual data: 35% lower error than the closest black-box baseline for population density.<br>
  <sub>2025-02 · CVPR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Earth · Evidence ○</sub>
- **ChemAgent**: [Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590) · [code](https://github.com/gersteinlab/chemagent)<br>
  Self-updating memory library gives up to +46% (GPT-4) on four SciBench chemistry datasets.<br>
  <sub>2025-01 · ICLR 2025 · Order 1 (agent) · Improves: Memory · Loop: closed · Chem · Evidence ○</sub>
- **LLM-EO**: [Generative Design of Functional Metal Complexes Utilizing the Internal Knowledge of Large Language Models](https://arxiv.org/abs/2410.18136)<br>
  LLMs as evolutionary operators over 1.37M xTB-scored Pd(II) complexes: 200 proposals recovered 8 of the top 20 HOMO-LUMO gaps, while a genetic algorithm and random search placed none in the top 200.<br>
  <sub>2024-10 · JACS 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [project](https://trishullab.github.io/lasr-web/)<br>
  Symbolic regression guided by a library of natural-language concepts that an LLM abstracts from good equations: recovers 66 of 100 Feynman benchmark equations vs 59 for the best prior method, and proposed a new LLM scaling law.<br>
  <sub>2024-09 · NeurIPS 2024 · Order 1 (agent) · Improves: Artifact, Memory · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **MolLEO**: [Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976) · [code](https://github.com/zoom-wang112358/MOLLEO) · [project](https://molleo.github.io/)<br>
  LLM crossover/mutation beats Graph-GA on property, rediscovery and EGFR docking tasks with fewer oracle calls.<br>
  <sub>2024-06 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [code](https://github.com/PingchuanMa/SGA)<br>
  An LLM proposes discrete hypotheses (constitutive-law equations or molecular structures) and a differentiable simulation fits their continuous parameters; the loop produced laws and molecule designs that differ from human expectations yet hold up on analysis.<br>
  <sub>2024-05 · ICML 2024 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem · Evidence ○</sub>
- **BioDiscoveryAgent**: [An AI Agent for Designing Genetic Perturbation Experiments](https://arxiv.org/abs/2405.17631) · [code](https://github.com/snap-stanford/BioDiscoveryAgent)<br>
  An LLM selects successive gene perturbations from accumulated feedback; retrospective evaluation across six datasets reports 21% more relevant hits than Bayesian optimization baselines.<br>
  <sub>2024-05 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ○</sub>
- **BoxLM**: [Automated Statistical Model Discovery with Language Models](https://arxiv.org/abs/2402.17879)<br>
  An LM proposes probabilistic programs and an LM critic reviews their fit each round: matches Automatic Statistician's test error on six time series and expert Stan models on four real datasets.<br>
  <sub>2024-02 · ICML 2024 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  Bayesian active learning on first-principles singlet-triplet gaps screened 7 million molecules, cut model error to 0.090 eV and flagged 5,357 candidates; four synthesized ones matched or beat commercial photosensitizers.<br>
  <sub>2021-11 · JACS 2021 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○</sub>
- **Melnikov et al. 2018**: [Active learning machine learns to create new quantum experiments](https://arxiv.org/abs/1706.00868)<br>
  A projective-simulation agent placing optical elements in simulation learned (3,3,3) entangled-state setups only after first learning (3,3,2) ones, found many more useful setups than random search and rediscovered the parity sorter.<br>
  <sub>2017-06 · PNAS 2018 · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Physics · Evidence ○</sub>

</details>
<!-- END:l2 -->

## L3: Laboratory loops

The verifier is a physical experiment run by a robotic or human-operated laboratory. Rounds are slow and costly, and most systems use them to optimize samples rather than to improve themselves.

<details>
<summary><strong>View L3 papers</strong></summary>
  
<!-- BEGIN:l3 -->
- ★ **Coscientist**: [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [code](https://github.com/gomesgroup/coscientist) · [blog](https://www.cmu.edu/news/stories/archives/2023/december/cmu-designed-artificially-intelligent-coscientist-automates-scientific-discovery)<br>
  GPT-4 read hardware docs, wrote code and ran Suzuki/Sonogashira couplings on a liquid handler and cloud lab.<br>
  <sub>2023-12 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Chem · Evidence ○</sub>
- ★ **A-Lab**: [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [code](https://github.com/CederGroupHub/alabos)<br>
  A robotic solid-state synthesis lab, with recipes from literature-trained language models refined by active learning, made 36 of 57 computationally predicted inorganic targets in 17 days (count and title amended in 2026; first reported as 41 of 58).<br>
  <sub>2023-11 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ● (Fig. 2; Fig. 3e)</sub>
- ★ **Mobile robotic chemist**: [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [blog](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/)<br>
  688 autonomous experiments over 8 days found photocatalyst mixtures 6x more active than initial formulations.<br>
  <sub>2020-07 · Nature 2020 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem, Materials · Evidence ● (Fig. 3)</sub>
- ★ **Adam**: [The Automation of Science](https://doi.org/10.1126/science.1165620) · [blog](https://www.aber.ac.uk/en/news/archive/2009/april/title-77781-en.html)<br>
  Robot autonomously formed and tested 20 yeast gene-function hypotheses (13 orphan enzymes); conclusions confirmed manually.<br>
  <sub>2009-04 · Science 2009 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
- **LabApprentice**: [Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)<br>
  Skill store grown across runs cut agent-robot time 22–59%; empty-store controls took 1.3–3.5x longer.<br>
  <sub>2026-11 · arXiv · Order 2 (improver) · Improves: Skills, Code, Memory · Loop: closed · Chem, Materials · Evidence ● (Table 2; Fig. 1)</sub>
- **FLEX**: [Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689) · [code](https://github.com/AI4QC/FLEX)<br>
  LLMs pick battery additives from 24,327 candidates, experts choose what to test, and results feed back without retraining: two additives keep at least 78.9% capacity after 80 cycles at 4.7 V, against 11.3% for the base electrolyte.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: partial · Chem, Materials · Evidence ○</sub>
- **Zhao et al. 2026**: [Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](https://doi.org/10.1021/jacs.6c13252)<br>
  An LLM fused three literatures into a hydrogen-bonding hypothesis and refined it over six loops on an automated platform: 31 Pt@UiO-67 variants, best H2 rate 2.33 mmol/g/h, 36-fold over the parent MOF.<br>
  <sub>2026-09 · JACS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ○</sub>
- **SynAgent**: [Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)<br>
  Agents run thin-film deposition and keep a revisable model of the process as the main output: in 18 experiments they find an abrupt crystallisation threshold and a 650–690 °C growth window for LiCoO2(001).<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ○</sub>
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [code](https://github.com/AndyGao6186/LabEvolver) · [project](https://andygao6186.github.io/LabEvolver/)<br>
  Trajectories distilled into reusable skills: pH-regulation time −48.2%, safety-gate intercepts −60.0%.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: partial · Chem, Bio · Evidence ● (Fig. 4a; Table 2)</sub>
- **Flex-Cat**: [An autonomous lab for data-driven homogeneous catalysis](https://doi.org/10.1038/s41467-026-74425-x)<br>
  Bayesian optimization guided 680 robotic hydroformylation experiments across three campaigns, raising maximum turnover frequency from 2,900 to 7,500 per hour; selected ligand–condition pairs were validated in a 20 mL reactor.<br>
  <sub>2026-06 · Nature Communications 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem · Evidence ● (Fig. 6; Table 1)</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [code](https://github.com/KIST-CSRC/SPACESHIP)<br>
  Robotic Au nanoparticle and nanorod synthesis mapped the synthesizable region to 90% accuracy in 23 experiments against a 512-run grid; a model pretrained on one hot plate regained 90% on another in 14 cycles.<br>
  <sub>2026-04 · JACS 2026 · Order 1 (agent) · Improves: Artifact, WorldModel, Weights · Loop: closed · Materials, Chem · Evidence ●</sub>
- **Qiushi Discovery Engine**: [End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)<br>
  An agent running a real optical bench reproduces a transmission-matrix experiment, then proposes and experimentally confirms an optical bilinear interaction not reported before.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  An agent combines atomic-scale models with language-model reasoning to choose synthesis targets: four new superconductors made and confirmed, with Tc from 2.5 to 6.5 K.<br>
  <sub>2026-04 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: open · Materials, Physics · Evidence ○</sub>
- **A-Lab GPSS**: [Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957) · [code](https://github.com/CederGroupHub/alab_gpss_public)<br>
  An LLM agent directed a glovebox robot synthesizing air-sensitive lithium halide spinel ion conductors: over 352 samples, the share both conductive and phase-pure rose from 1.33% in the first 75 to 5.33% in the last 75.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ● (Fig. 3d)</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT deep research planned 96-well batches from literature and prior PXRD: best TpPa-SO3H crystallinity index rose over three batches to 3.70 (human-designed baseline 3.10), and 381% over four batches for new COF-2000.<br>
  <sub>2026-02 · JACS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ●</sub>
- **GPT-5 autonomous lab**: [Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](https://doi.org/10.64898/2026.02.05.703998) · [blog](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/)<br>
  Six closed-loop cycles, 36,000+ reaction compositions on 580 plates; protein production cost down about 40%.<br>
  <sub>2026-02 · bioRxiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
- **Yu et al. 2026b**: [Optimizing toward Discovery: AI-Driven Exploration of Lewis Acid–Base Catalysts for PET Glycolysis](https://doi.org/10.1021/jacs.5c20630)<br>
  To recycle PET plastic, robotic Bayesian optimization over LLM embeddings searched 11,160 catalyst pairs, then LLM hypotheses guided human-led extrapolation to zinc pivalate with a diamine: 95% monomer (BHET) yield in 20 min, also on post-consumer PET.<br>
  <sub>2026-01 · JACS 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Chem · Evidence ○</sub>
- **Kim et al. 2026**: [Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](https://doi.org/10.1021/jacs.5c03875)<br>
  A droplet-flow reactor with in situ SAXS/WAXS and Gaussian-process optimization ran 365 experiments over about 19,000 recipes, steering citrate Au nanoparticles to 4–60 nm with crystallite size tunable at fixed diameter.<br>
  <sub>2025-12 · JACS 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Polybot (electrochromic)**: [Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](https://doi.org/10.1021/jacs.5c12241)<br>
  LLM-assisted literature mining and a physics-informed copolymer model drove robotic synthesis: within 72 h the system made electrochromic polymers with previously unreported target colors, tuning three-monomer compositions in 5% steps.<br>
  <sub>2025-11 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **CRESt**: [A multimodal robotic platform for multi-element electrocatalyst discovery](https://doi.org/10.1038/s41586-025-09640-5) · [code](https://github.com/zhang21mit/CRESt) · [blog](https://news.mit.edu/2025/ai-system-learns-many-types-scientific-information-and-runs-experiments-discovering-new-materials-0925)<br>
  A copilot combining multimodal models, Bayesian optimization and robotics explored over 900 catalyst chemistries in 3,500 electrochemical tests over three months, finding an eight-element formate fuel-cell catalyst with 9.3× palladium's power density per dollar.<br>
  <sub>2025-09 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Memory, WorldModel · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [code](https://github.com/AdvancedPhotonSource/CALMS)<br>
  Teachable agents store operator corrections in vector memory and reuse them on new X-ray nanoprobe and robotic-station tasks.<br>
  <sub>2025-08 · npj Computational Materials 2026 · Order 1 (agent) · Improves: Memory, Skills · Loop: open · Materials, Physics · Evidence ○</sub>
- **AutoDNA**: [An AI-native experimental laboratory for autonomous biomolecular operations](https://doi.org/10.1038/s41586-026-11228-6) · [code](https://github.com/IPADS-X/AutoDNA)<br>
  20+ instrument types, 11,000+ steps; matched expert-optimized enzymatic DNA synthesis yields with 3.2x faster concurrency.<br>
  <sub>2025-07 · Nature 2026 · Order 1 (agent) · Improves: Artifact, Skills · Loop: closed · Bio · Evidence ● (Fig. 3c; Extended Data Fig. 6)</sub>
- **OriGene**: [A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [code](https://github.com/GENTEL-lab/OriGene)<br>
  Nominated GPR160 (liver) and ARG2 (colorectal) targets with anti-tumor activity in patient-derived organoids.<br>
  <sub>2025-06 · bioRxiv · Order 1 (agent) · Improves: Prompt, Skills · Loop: open · Bio, Medicine · Evidence ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [code](https://github.com/Future-House/robin) · [blog](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  Lab-in-the-loop rounds proposed and validated ripasudil for dry AMD, then an RNA-seq follow-up implicating ABCA1.<br>
  <sub>2025-05 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 4)</sub>
- **LUMI-lab**: [A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [code](https://github.com/bowenli-lab/LUMI-lab) · [blog](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  1,700+ lipid nanoparticles made and screened; model updated by its own robotic rounds; LUMI-6 gave 20.3% lung gene editing in mice.<br>
  <sub>2025-02 · Cell 2026 · Order 1 (agent) · Improves: Artifact, Weights · Loop: closed · Bio, Medicine · Evidence ●</sub>
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [blog](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  Four rounds in 4 weeks, <500 variants each: 90-fold AtHMT substrate preference, 26-fold YmPhytase activity.<br>
  <sub>2025-02 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Chem · Evidence ● (Fig. 4)</sub>
- **k-agents**: [Automating quantum computing laboratory experiments with an agent-based AI framework](https://doi.org/10.1016/j.patter.2025.101372) · [blog](https://www.physics.ox.ac.uk/news/developing-ai-agents-self-driving-quantum-laboratories)<br>
  Agent state machines ran a superconducting processor for hours, producing entangled states at human-level performance.<br>
  <sub>2024-12 · Patterns 2025 · Order 0 (artifact) · Improves: Artifact, Skills · Loop: closed · Physics · Evidence ○</sub>
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [code](https://github.com/zou-group/virtual-lab) · [blog](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  Agent team built its own design pipeline and 92 nanobodies; two bound JN.1/KP.3 and ancestral spike.<br>
  <sub>2024-11 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: open · Bio, Medicine · Evidence ○</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  A robot ran 10 reactions per cycle where an XGBoost classifier was least certain; over 18 cycles its F1 rose from 0.67 to above 0.8, and nine new polyoxometalate-based metal–organic frameworks were found, all logged as executable χDL code.<br>
  <sub>2024-10 · JACS 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Materials, Chem · Evidence ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [code](https://github.com/SINGROUP/AutoOSS)<br>
  A reinforcement-learning agent tuned scanning-tunneling-microscope tip pulses that strip bromine from porphyrins on gold: success rose from 0.43 to 0.62 after 60 of 328 episodes, and one learned setting reached 0.8 on 49 molecules.<br>
  <sub>2024-09 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Weights · Loop: closed · Chem, Physics · Evidence ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [code](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  A robotic chemist directed by a hierarchy of agents on a locally run Llama-3.1-70B completed six experimental tasks, from simple synthesis up to discovering functional materials, then ran photocatalytic reactions in a new robotic lab.<br>
  <sub>2024-07 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **ALDE**: [Active learning-assisted directed evolution](https://doi.org/10.1038/s41467-025-55987-8) · [code](https://github.com/jsunn-y/ALDE)<br>
  An initial random library and two model-guided wet-lab rounds improved the desired cyclopropanation product yield from 12% to 93%.<br>
  <sub>2024-07 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Bio · Evidence ● (Fig. 3D; Fig. 3E; Fig. 3F; Supplementary Fig. S30b)</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [blog](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  Cloud planner ran closed-loop synthesis and characterization across distributed labs to discover organic laser emitters.<br>
  <sub>2024-05 · Science 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ●</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [code](https://github.com/tansey-lab/batchie)<br>
  Bayesian active learning guided 15 rounds of prospective drug-combination screening, sampling about 4% of 1.4 million experiments and predicting unseen responses with Pearson's r = 0.91.<br>
  <sub>2023-12 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Bio, Medicine · Evidence ● (Fig. 3; Supplementary Fig. 3d; Fig. 4e)</sub>
- **SAMPLE**: [Self-driving laboratories to autonomously navigate the protein fitness landscape](https://doi.org/10.1038/s44286-023-00002-4) · [blog](https://www.glbrc.org/news/self-driving-lab-speeds-protein-discovery-process)<br>
  Four autonomous agents each converged on glycoside hydrolases at least 12 °C more thermostable than the start.<br>
  <sub>2023-05 · Nature Chemical Engineering 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio · Evidence ● (Fig. 3a; Fig. 5a)</sub>
- **BacterAI**: [BacterAI maps microbial metabolism without prior knowledge](https://doi.org/10.1038/s41564-023-01376-0) · [code](https://github.com/jensenlab/BacterAI)<br>
  Learned amino-acid needs of two streptococci from scratch; transfer learning sped up new media design (up to 39 ingredients).<br>
  <sub>2023-05 · Nature Microbiology 2023 · Order 1 (agent) · Improves: WorldModel, Weights · Loop: closed · Bio · Evidence ●</sub>
- **Mehr et al. 2023**: [Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](https://doi.org/10.1073/pnas.2220045120) · [code](https://github.com/croningp/chem_oracle)<br>
  The robot runs whichever reaction would most change a Bayesian model of reactivity; over 550 reactions the model rediscovered eight named reactions, including Suzuki, Heck and Wittig.<br>
  <sub>2023-04 · PNAS 2023 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem · Evidence ○</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [code](https://github.com/AbolhasaniLab/AlphaFlow) · [blog](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  Reinforcement learning steering a microdroplet reactor found, without prior knowledge of standard parameters, a multi-step shell-growth route for core–shell semiconductor nanoparticles (up to 40 parameters) that outperformed conventional colloidal atomic-layer-deposition sequences.<br>
  <sub>2023-03 · Nature Communications 2023 · Order 0 (artifact) · Improves: Artifact, Weights, WorldModel · Loop: closed · Chem, Materials · Evidence ● (Fig. 3b)</sub>
- **CAMEO**: [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [code](https://github.com/KusneNIST/CAMEO_NComm)<br>
  Human-assisted Bayesian active learning updated phase maps and chose X-ray measurements, finding the best Ge–Sb–Te composition in 19 iterations (~10 hours versus ~90 for exhaustive characterization).<br>
  <sub>2020-11 · Nature Communications 2020 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Materials · Evidence ● (Fig. 3a; Fig. 4)</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  A cloud lab used SNOBFIT-based reinforcement learning to optimize temperature and precursor concentration over 250 loops, discovering optically active CsPbBr3 nanocrystals and a possible screw-dislocation mechanism.<br>
  <sub>2020-04 · Nature Communications 2020 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○ (Fig. 2)</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [blog](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  QSAR-learning screen cycles beat standard screening economically; found TNP-470 inhibits P. vivax DHFR.<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Medicine · Evidence ● (Fig. 7; Fig. 8)</sub>
<!-- END:l3 -->

</details>

## L4: Judgment-driven research agents

End-to-end research agents whose loop is driven mainly by language-model reviewers, learned judges or human experts. Their coverage is broad and their grounding is weak, so the evidence mark deserves particular attention.

<details>
<summary><strong>View L4 papers</strong></summary>

<!-- BEGIN:l4 -->
- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  Tournament Elo/quality rises with test-time compute; AML drug-repurposing candidates validated in vitro.<br>
  <sub>2025-02 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 2a; Fig. 2b)</sub>
- ★ **rStar-Math**: [Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) · [code](https://github.com/microsoft/rStar)<br>
  A 7B maths model and a 7B step-scoring reward model, retrained over four rounds on their own verified tree-search solutions, raised MATH accuracy from 58.8% to 89.4% and AIME 2024 from 0% to 50.0%.<br>
  <sub>2025-01 · ICML 2025 · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Math · Evidence ● (Table 6)</sub>
- ★ **The AI Scientist**: [Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [code](https://github.com/SakanaAI/AI-Scientist) · [blog](https://sakana.ai/ai-scientist/)<br>
  An LLM pipeline that generates ideas, writes and runs code, writes full papers and reviews them produced ML papers for under $15 each; its near-human automated reviewer rated some above a top conference's acceptance threshold.<br>
  <sub>2024-08 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **The Agentic Scientist**: [Orchestrating Coding Agents for Automated Scientific (Co-)Discovery](https://arxiv.org/abs/2610.18933) · [code](https://github.com/SakanaAI/AI-Scientist-v3)<br>
  Sakana's successor to The AI Scientist orchestrates coding agents through ideation, experiments and writing, with rubric checks at each stage; a development version co-wrote a paper accepted at ALIFE 2026.<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Bolzano**: [From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  Parallel provers and a verifier agent share a readable research state; run without problem-specific guidance on about 3,800 open problems, it solved about 200 and answered four questions from STOC 2026 papers, confirmed by their authors.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AppliedScientist**: [Automated Scientific Revision Through Iterative AI Reviewing](https://arxiv.org/abs/2609.14738) · [project](https://theappliedscientist.github.io/)<br>
  An AI scientist revising rejected papers under an AI reviewer's feedback fixed 85.3% (128/150) of execution weaknesses but only 11.1% (2/18) of weaknesses in the underlying idea.<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **PaperGym**: [Rubric-Centered Evolution for Research-Plan Generation](https://arxiv.org/abs/2608.31119) · [code](https://github.com/ZJU-REAL/PaperGym) · [project](https://zju-real.github.io/PaperGym/)<br>
  Rubric-reward OPSD+GRPO: +4.8–5.6 five-benchmark avg; Qwen3-8B reaches 73.48 on ResearchQA; leakage 3.7%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · General · Evidence ○</sub>
- **Agon**: [An Autonomous Large-Scale Omnidisciplinary Research System Built on Prompt Economy](https://arxiv.org/abs/2606.24177) · [code](https://github.com/AutoResearch-Factory/Agon)<br>
  An 18-role research system that alternates producing and reviewing, with 230.6 KiB of prompts, less than AI Scientist v2, ARIS or AutoResearchClaw; used in more than ten fields, its dispatcher ran a month unattended while humans still steered research direction.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: partial · General · Evidence ○</sub>
- **NanoResearch**: [Co-Evolving Skills, Memory, and Policy for Personalized Research Automation](https://arxiv.org/abs/2605.10813) · [code](https://github.com/OpenRaiser/NanoResearch)<br>
  Over three rounds of accumulating skills, user memory and planner updates, a research-automation system raised its experiment score from 0.684 to 0.755 and cut cost per topic from $4.16 to $1.43, on the same topics (no held-out split).<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Skills, Memory, Weights · Loop: partial · General · Evidence ○</sub>
- **EvoScientist**: [Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) · [code](https://github.com/EvoScientist/EvoScientist) · [project](https://evoscientist.ai/)<br>
  Agents that keep evolving memories of past ideas and experiments raised code-execution success from 34.4% to 44.6%, won 82.5% of human-judged novelty comparisons, and had all six papers accepted at ICAIS 2025's AI Scientist track.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AI Scientist (Nature)**: [Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-nature/)<br>
  For this end-to-end research pipeline, the automated reviewer predicts conference accept/reject decisions with 69% balanced accuracy (human reviewers 66%), and by its scores paper quality rises with stronger underlying foundation models.<br>
  <sub>2026-03 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [code](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1 with Claude-4.5 (prior best 66.9, different backbone); ablations cover the dual loop and SFT/RL only, never the skill self-evolution.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Bio, Chem, Materials · Evidence ○</sub>
- **DeepInnovator**: [Triggering the Innovative Capabilities of LLMs](https://arxiv.org/abs/2602.18920) · [code](https://github.com/HKUDS/DeepInnovator)<br>
  RL against an LLM judge teaches Qwen-2.5-14B to refine research ideas: 80.53–93.81% win rates over the untrained model; in unseen fields, experts prefer its ideas to GPT-4o's on novelty (53.8–61.5%) but not on feasibility.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · General · Evidence ○</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  Experts prefer RL-tuned Qwen3-30B-A3B plans for 70% of goals; 12–22% relative gains, cross-domain transfer.<br>
  <sub>2025-12 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Medicine · Evidence ● (Table 1; Fig. 3)</sub>
- **DeepSeekMath-V2**: [Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) · [code](https://github.com/deepseek-ai/DeepSeek-Math-V2)<br>
  Verifier-rewarded generator; verifier retrained on self-labeled hard proofs: IMO 2025 gold-level, Putnam 2024 118/120.<br>
  <sub>2025-11 · arXiv · Order 1 (agent) · Improves: Weights, Verifier · Loop: partial · Math · Evidence ○</sub>
- **AI Scientist-v2**: [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-first-publication/)<br>
  1 of 3 fully AI-generated papers averaged 6.33 at an ICLR 2025 workshop, above acceptance threshold.<br>
  <sub>2025-04 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **VirSci**: [Many Heads Are Better Than One: Improved Scientific Idea Generation by A LLM-Based Multi-Agent System](https://arxiv.org/abs/2410.09403) · [code](https://github.com/InternScience/Virtual-Scientists) · [project](https://renqichen.github.io/Virtual-Scientists/)<br>
  Multi-agent team generate–evaluate–refine loop beats prior single-agent SOTA on idea novelty.<br>
  <sub>2024-10 · ACL 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
- **MOOSE-Chem**: [Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076) · [code](https://github.com/ZonglinY/MOOSE-Chem)<br>
  Given only a research question and background, an LLM agent that retrieves inspiring papers and composes them into hypotheses rediscovered, with high similarity, many hypotheses from 51 chemistry papers published after its model's knowledge cutoff.<br>
  <sub>2024-10 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **CycleResearcher**: [Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) · [code](https://github.com/zhu-minjun/Researcher)<br>
  An open LLM learns to write papers by reinforcement learning from a trained LLM reviewer that predicts scores with 26.89% less error than individual human reviewers; its papers score 5.36 in simulated review (human preprints 5.24, accepted 5.69).<br>
  <sub>2024-10 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **DiscoPOP**: [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414) · [code](https://github.com/luchris429/DiscoPOP)<br>
  GPT-4 iteratively writes preference-optimization losses scored by MT-Bench; the discovered DiscoPOP loss raises held-out AlpacaEval 2.0 win rate vs GPT-4 from 11.23% (DPO) to 13.21% but trails slightly on summarization.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **ResearchAgent**: [Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) · [code](https://github.com/JinheonBaek/ResearchAgent)<br>
  Ideas iteratively refined by human-aligned LLM ReviewingAgents beat baselines on novelty, clarity, validity.<br>
  <sub>2024-04 · NAACL 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
<!-- END:l4 -->

</details>

## Meta-level: improving the research agent

Systems in which the research or coding agent's own code, prompts, workflow or weights are optimized, and in which the improved agent usually carries out the next round. This is recursive self-improvement in the narrow sense. So far it has been tested mainly on machine-learning and software tasks.

<details>
<summary><strong>Meta-level papers</strong></summary>
  
<!-- BEGIN:meta -->
- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [code](https://github.com/facebookresearch/Hyperagents)<br>
  Makes the self-improvement procedure itself editable: meta-agents learned on paper review and robot reward design, moved to unseen Olympiad-level math grading, raised the task score by 0.630 within 50 iterations, against 0.0 for transferred DGM agents.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 2 (improver) · Improves: Code, Memory · Verifier: L2 L4 · Loop: closed · CS/ML, Math, General · Evidence ● (Fig. 3; Fig. 2)</sub>
- ★ **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [code](https://github.com/jennyzzt/dgm) · [blog](https://sakana.ai/dgm/)<br>
  A coding agent repeatedly rewrites its own code, keeping an archive of variants: SWE-bench 20.0%→50.0% and multi-language coding exercises (Polyglot) 14.2%→30.7%, ahead of versions without self-improvement or open-ended exploration.<br>
  <sub>2025-05 · ICLR 2026 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 2; Fig. 4)</sub>
- ★ **ADAS**: [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) · [code](https://github.com/ShengranHu/ADAS) · [project](https://www.shengranhu.com/ADAS/)<br>
  A meta-agent that programs LLM agents from an archive of past designs beat the best hand-designed agents by 13.6 F1 on reading comprehension (DROP) and 14.4 points on multilingual maths (MGSM), and 25.9 points when transferred to GSM8K.<br>
  <sub>2024-08 · ICLR 2025 · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · General, Math · Evidence ● (Fig. 3a; Table 1)</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) · [code](https://github.com/microsoft/stop)<br>
  GPT-4 improver improves itself over 4 rounds; transfers to unseen tasks, e.g. 3-SAT 21.2%→75.1%; degrades with weaker LLMs.<br>
  <sub>2023-10 · COLM 2024 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 1)</sub>
- **Inventa**: [Decentralized Self-Improving Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2611.21847) · [project](https://jprithwish.github.io/inventa/)<br>
  An orchestrator edits the mutator agent's harness and keeps an edit only when paired trials show a significant gain; leads all five reported benchmarks, including 73.6% on EurekaBench against 56.2% for CORAL.<br>
  <sub>2026-11 · arXiv · Order 1 (agent) · Improves: Prompt, Code, Memory · Verifier: L2 L4 · Loop: closed · General · Evidence ○</sub>
- **ELITE**: [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)<br>
  Keeps self-modifications by reading their code, with zero task evaluations: SWE-bench Pro 60.0% → 85.6% (DGM 86.7%) and, unlike DGM, gains on held-out Verified (64.0% → 73.3%) and Polyglot (64.0% → 69.3%).<br>
  <sub>2026-11 · arXiv · Order 2 (improver) · Improves: Code · Verifier: L4 L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 3b)</sub>
- **LM2LM**: [Language Models Learn to Improve Language Models](https://arxiv.org/abs/2610.23344)<br>
  The proposer is trained by RL against a research world model that is refreshed with real training runs: on held-out tasks in eight LM-development environments a 27B model beats a frontier model given 300 real records, at 33% lower data cost.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Weights · Verifier: L2 L4 · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **Evo²**: [Evolving the Evolver through Weight-Harness Co-Evolution](https://arxiv.org/abs/2610.13025)<br>
  One model writes and critiques edits to its agent's harness and is retrained on the outcomes: held-out Polyglot (multi-language coding) 82.1% vs 62.6% and SWE-bench Verified 48.3% vs 41.0% for the best earlier methods.<br>
  <sub>2026-10 · arXiv · Order 2 (improver) · Improves: Code, Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Table 5)</sub>
- **EvoAlloc**: [A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)<br>
  Inside ShinkaEvolve, an allocator revises its rules for which candidates to evaluate: 12.0% (AIME reasoning harness) and 8.7% (circle packing) higher final scores at equal budget; baseline matched with 59–82% fewer full evaluations.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Dream-RSI**: [Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) · [code](https://github.com/zhengkid/Dream-RSI)<br>
  Exploration policy rewritten offline against replays of past discovery trees: on six held-out Lasso datasets the discovered solver runs in 2931 ms vs 3587 ms under fixed exploration, using 317 vs 550 agent calls.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [blog](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  In the main run a fixed outer agent rewrote the research agent's code, keeping 7 of 99 rewrites and lifting its hidden-task score 0.703→0.778 (human-built agent 0.749); gains carried over to held-out benchmarks including weather forecasting (WeatherBench 2).<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML, Earth · Evidence ● (Fig. 3; Table 1)</sub>
- **Metaⁿ**: [Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [code](https://github.com/minnesotanlp/meta-n)<br>
  A fixed meta-step reads the traces and code of the layers below and writes a new layer of strategy and helper code: it alone solves any held-out ARC-AGI-2 puzzle and beats OpenEvolve by 0.168 on held-out combinatorial-optimization tasks (CO-Bench).<br>
  <sub>2026-08 · NeurIPS 2026 · Order 1 (agent) · Improves: Code, Skills · Verifier: L2 · Loop: closed · Math, CS/ML, General · Evidence ● (Table 2; Fig. 7)</sub>
- **RHI**: [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)<br>
  On 30 synthetic ML research tasks, one or two LLM-judged harness revisions let lower-effort Claude agents beat max-effort and ultracode settings, at up to 60% lower inference cost.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Prompt · Verifier: L4 · Loop: closed · CS/ML · Evidence ○</sub>
- **Frontis-MA1**: [Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) · [code](https://github.com/FrontisAI/OpenRSI) · [project](https://frontisai.github.io/OpenRSI/)<br>
  A 35B model post-trained on the draft, improve, debug and crossover steps of its own program search lifts its MLE-Bench Lite medal rate 39.4%→60.6%, and on held-out tasks matching published results (NatureBench Lite) 50%→70%.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Weights · Verifier: L2 · Loop: partial · CS/ML · Evidence ○</sub>
- **Self-Harness**: [Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) · [code](https://github.com/qzzqzzb/Self-Harness)<br>
  An agent mines its own failure traces and keeps only edits to its prompts and tools (harness) that pass regression tests: all nine model–benchmark pairs gain on held-out tasks, MiniMax M2.5 on Terminal-Bench 2.0 rising 40.5%→61.9%.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Code, Prompt · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 4)</sub>
- **RQGM**: [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) · [project](https://mlsys.cst.cam.ac.uk/publications/iacob2026-red-queen/) · [blog](https://www.cst.cam.ac.uk/news/red-queen-hypothesis-new-way-forward-self-improving-ai)<br>
  Evaluators evolve alongside the agents they judge: guided by a co-evolved code reviewer, the coder passes 82.1% of held-out DeepSWE coding tasks vs 75.0% with a fixed evaluator; co-evolved paper writers get 1.78–1.86× higher acceptance from AI reviewers.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Code, Verifier · Verifier: L4 L2 · Loop: closed · CS/ML, Math, General · Evidence ○</sub>
- **EvoTrainer**: [Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)<br>
  A trainer agent that revises its own diagnostics during RL gets a 9B software-engineering model to 38.16% vs 33.77% for the human-engineered recipe; its audit rejected a 48.80% score gained by reading reference fixes in Git history.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Weights, Skills, Verifier · Verifier: L2 · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **AEvo**: [Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)<br>
  A meta-agent edits the evolution procedure rather than proposing candidates: Terminal-Bench 53.8 vs 44.3 and ARC-AGI-2 47.0 vs 36.0 for the strongest of five baselines; best or tied-best on circle packing, autocorrelation and kernel tasks.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Code, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Escher-Loop**: [Mutual Evolution by Closed-Loop Self-Referential Optimization](https://arxiv.org/abs/2604.23472) · [code](https://github.com/scaling-group/escher-loop)<br>
  Optimizer prompts evolve alongside the programs they improve and are ranked by their offspring's scores: within 10M tokens, normalized 11-D kissing-number score 0.963 vs 0.786 for OpenEvolve, circle packing 0.987 vs 0.961.<br>
  <sub>2026-04 · ICML 2026 Workshop (AI for Math) · Order 2 (improver) · Improves: Prompt, Code · Verifier: L2 · Loop: closed · Math · Evidence ○</sub>
- **Meta-Harness**: [End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)<br>
  An agentic proposer searches harness code with full access to past code, scores and traces: one discovered harness raises accuracy on 200 IMO-level problems by 4.7 points on average across five held-out models.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ● (Table 6; Table 5)</sub>
- **Bilevel Autoresearch**: [Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420) · [code](https://github.com/EdwardOptimization/Bilevel-Autoresearch)<br>
  An outer research loop writes new search mechanisms into an inner loop's code: on a GPT-pretraining task, validation loss falls five times as much as with the inner loop alone (−0.045 vs −0.009 bits per byte).<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **GEA**: [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) · [code](https://github.com/UCSB-AI/GEA) · [project](https://group-evolving-agents.github.io/)<br>
  Evolves a group of agents that share experience instead of isolated branches of a tree: 71.0% vs 56.7% on SWE-bench Verified and 88.3% vs 68.3% on multi-language coding exercises (Polyglot) over the best earlier self-evolving method.<br>
  <sub>2026-02 · COLM 2026 · Order 2 (improver) · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **Si et al. 2026**: [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher)<br>
  An automated executor runs LLM-proposed research ideas as GPU experiments; evolutionary search over them finds a post-training method scoring 69.4% against 48.0% for the GRPO baseline, while RL training of the idea generator collapses onto simple ideas.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **SSR**: [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552)<br>
  One model learns by reinforcement learning to plant bugs in real repositories and then fix them, with no human-written issues or tests: +10.4 points on SWE-bench Verified and +7.8 on SWE-Bench Pro, above a human-data baseline.<br>
  <sub>2025-12 · ICML 2026 · Order 2 (improver) · Improves: Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 8)</sub>
- **Live-SWE-agent**: [Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) · [code](https://github.com/OpenAutoCoder/live-swe-agent) · [project](https://live-swe-agent.github.io/)<br>
  Starting from a bash-only agent, it writes its own tools while solving each task and discards them afterwards: 77.4% on SWE-bench Verified with Gemini 3 Pro, against 74.2% for the unmodified base agent (mini-SWE-agent).<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **HGM**: [Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614) · [code](https://github.com/metauto-ai/HGM)<br>
  Grows a tree of self-modified coding agents, expanding those whose descendants score well: SWE-bench Verified 53.2%→61.4%; moved to GPT-5, it scores 57.0% on SWE-bench Lite against 56.7% for the best human-engineered agent.<br>
  <sub>2025-10 · ICLR 2026 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 3; Table 4)</sub>
- **AIRA-dojo**: [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554) · [code](https://github.com/facebookresearch/aira-dojo)<br>
  Pairing search policy with operator set lifts MLE-bench Lite medal rate 39.6%→47.7%.<br>
  <sub>2025-07 · NeurIPS 2025 (spotlight) · Order 0 (artifact) · Improves: Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **SICA**: [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) · [code](https://github.com/MaximeRobeyns/self_improving_coding_agent)<br>
  Agent edits its own codebase: 17%→53% on a random SWE-bench Verified subset.<br>
  <sub>2025-04 · ICLR 2025 Workshop (SSI-FM, oral) · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **Self-Developing**: [Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://arxiv.org/abs/2410.15639)<br>
  A generator retrained by DPO on its own scored merging code for three rounds lifts the seed model's GSM8k from 70.1% to 76.1% (Task Arithmetic 71.9%); +7.4% on unseen merge candidates.<br>
  <sub>2024-10 · NAACL 2025 · Order 1 (agent) · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **Gödel Agent**: [A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) · [code](https://github.com/Arvid-pku/Godel_Agent)<br>
  An LLM agent that can rewrite its own code and logic, including the routine that improves it, reached 64.2% on multilingual grade-school maths (MGSM), against 53.4% for agents found by the ADAS meta-agent search.<br>
  <sub>2024-10 · ACL 2025 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · Math, General · Evidence ○</sub>
<!-- END:meta -->

</details>

## Benchmarks

Most benchmarks measure what an agent can do in a single attempt. The small print under each entry notes whether it measures improvement across rounds.
  
<!-- BEGIN:benchmarks -->
<details>
<summary><strong>Improvement across rounds</strong></summary>

- **SelfImprove-Bench**: [Evaluating Generalization in Self-Improving Agents](https://arxiv.org/abs/2611.02797) · [code](https://github.com/theseus-labs-rsi/SelfImprove-Bench) · [project](https://theseus-labs-rsi.github.io/SelfImprove-Bench/)<br>
  Whether RSI gains transfer: generalization ladder G0–G4.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **RSI-Env**: [An Open-Ended Environment for Recursive Self-Improvement of Agents](https://arxiv.org/abs/2611.01736)<br>
  Open-ended self-improvement of model and harness, in which each accepted version runs the next round.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **RecurSciBench**: [Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research](https://arxiv.org/abs/2611.32508)<br>
  RSI in science: initial vs. evolved agent on held-out tasks.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Flex-RSI**: [Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) · [project](https://flex-rsi.github.io/)<br>
  Per-round harness self-revision scored on hidden tests.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Continual-ARC**: [Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) · [code](https://github.com/unifyai/continual-arc) · [project](https://continual-arc.unify.ai/) · [blog](https://unify.ai/blog/why-we-built-continual-arc)<br>
  Lifelong ARC-AGI stream with recurring tasks after gaps.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Continual AutoResearch**: [From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?](https://arxiv.org/abs/2611.05108)<br>
  Persistent against reset agents on matched task streams; persistence makes all five agents faster but not consistently better at the end.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Meta-Agents) · Graded by L2 · Across rounds: yes</sub>
- **CoEvoBench**: [Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) · [code](https://github.com/AlibabaResearch/CoEvoBench)<br>
  Round-by-round co-evolution of a model and its harness; the best researcher closes over four fifths of the gap in one step but cannot chain improvements.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Agentic Computational Algebra**](https://arxiv.org/abs/2611.16073)<br>
  Solve time on verifiable polynomial systems as agents find, remember and compile shared structure.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (MATH-AI) · Graded by L2 · Across rounds: yes</sub>
- **ScienceClaw**: [Benchmarking Continual Self-Evolution of AI-for-Science Agents Across the Natural and Social Sciences](https://arxiv.org/abs/2610.08691) · [code](https://github.com/beita6969/ScienceClaw)<br>
  Program self-evolution over sequential tasks in 23 disciplines; an update is kept only if replay reproduces the fix and independent tasks improve.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **RSIGym**: [A Flexible Environment for Recursive Self-Improvement](https://arxiv.org/abs/2610.10310) · [code](https://github.com/evolvent-ai/RSIGym)<br>
  Joint improvement of training data, training settings and harness under a fixed budget, summarized as an RSI-Index.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **MMPostTrainBench**: [Benchmarking Autonomous Research for Multimodal Post-Training](https://arxiv.org/abs/2610.05398) · [code](https://github.com/sod1010/MMPostTrainBench)<br>
  Iterative autonomous post-training on 8 multimodal tasks: gains across iterations, candidate selection, regressions and integrity.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Continual Learning Exam**: [Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents](https://arxiv.org/abs/2610.33956) · [code](https://github.com/haoyu-zhao/Continual-Learning-Exam) · [project](https://haoyu-zhao.github.io/CLE/index.html)<br>
  Five-level task ladders that reward learning from experience; feedback and revision add a median 5.3 points, and the best system clears all five levels in 23.3% of tasks.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Chen et al. 2026b**: [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858)<br>
  Continual learning by self-evolving agents on four drifting task streams.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · Graded by L2 · Across rounds: yes</sub>
- **Auto-Research Arena**: [Benchmarking and Advancing Auto-Research in Language Modeling](https://arxiv.org/abs/2610.35866) · [code](https://github.com/Auto-Research-Arena/auto-research-arena)<br>
  Several research objectives in one language-modelling environment; reusing earlier discoveries gives lower loss at matched data and FLOPs.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Agent Plasticity**: [Measuring Self-Improvement Through Experience](https://arxiv.org/abs/2610.08902)<br>
  Held-out gain per unit learning cost as agents turn experience into persistent artifacts.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **HarnessDev**: [Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437) · [code](https://github.com/EuanZ/harnessdev)<br>
  Building an agent harness from a minimal seed and evolving it on feedback, scored on hidden held-out tasks.<br>
  <sub>2026-09 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **S3Gym**: [Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100) · [project](https://self-developing-agents.github.io/)<br>
  Self-testing, self-judging and self-improvement with held-out evaluation.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **PAST-Bench**: [Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003) · [code](https://github.com/Gen-Verse/PAST-Bench)<br>
  Gain from retained experience, with on/off ablation.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Meta-Agent Challenge**: [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) · [code](https://github.com/ant-research/meta-agent-challenge) · [project](https://meta-agent-challenge.com/)<br>
  Agents building agents; results vary widely, and optimisation pressure brings out ground-truth exfiltration.<br>
  <sub>2026-06 · arXiv · Graded by L2 · Across rounds: no</sub>
- **CL-Bench**: [Continual Learning Bench: Evaluating Frontier AI Systems in Real-World Stateful Environments](https://arxiv.org/abs/2606.05661) · [project](https://continual-learning-bench.com/) · [blog](https://continual-learning-bench.com/news/cl-bench-1-0/)<br>
  Learning gain from experience across six expert-validated domains.<br>
  <sub>2026-06 · NeurIPS 2026 E&D · Graded by L2 · Across rounds: yes</sub>
- **SkillLearnBench**: [Benchmarking Continual Learning Methods for Agent Skill Generation on Real-World Tasks](https://arxiv.org/abs/2604.20087) · [code](https://github.com/cxcscmu/SkillLearnBench) · [project](https://cxcscmu.github.io/SkillLearnBench/)<br>
  Continual skill learning, external vs. self-feedback over iterations.<br>
  <sub>2026-04 · COLM 2026 · Graded by L4 L2 · Across rounds: yes</sub>
- **VeRO**: [A Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) · [code](https://github.com/scaleapi/vero)<br>
  Coding agents optimizing a target agent's harness under a fixed evaluation budget, scored on held-out data.<br>
  <sub>2026-02 · ICML 2026 · Graded by L2 · Across rounds: no</sub>
- **Evo-Memory**: [Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857)<br>
  Experience reuse across streaming task sequences.<br>
  <sub>2025-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **EvoTest**: [Evolutionary Test-Time Learning for Self-Improving Agentic Systems](https://arxiv.org/abs/2510.13220) · [code](https://github.com/yf-he/EvoTest)<br>
  Episode-to-episode improvement on the same Jericho game (J-TTL).<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: yes</sub>
- **LifelongAgentBench**: [Evaluating LLM Agents as Lifelong Learners](https://arxiv.org/abs/2505.11942) · [code](https://github.com/caixd-220529/LifelongAgentBench) · [project](https://caixd-220529.github.io/LifelongAgentBench/)<br>
  Skill accumulation across sequential DB/OS/KG tasks.<br>
  <sub>2025-05 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **StreamBench**: [Towards Benchmarking Continuous Improvement of Language Agents](https://arxiv.org/abs/2406.08747) · [code](https://github.com/stream-bench/stream-bench) · [project](https://stream-bench.github.io/)<br>
  Continuous improvement over an input-feedback stream.<br>
  <sub>2024-06 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: yes</sub>

</details>

<details>
<summary><strong>Scientific discovery</strong></summary>

- ★ **ScienceAgentBench**: [Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080) · [code](https://github.com/OSU-NLP-Group/ScienceAgentBench) · [project](https://osu-nlp-group.github.io/ScienceAgentBench/)<br>
  Data-driven discovery coding tasks from peer-reviewed papers.<br>
  <sub>2024-10 · ICLR 2025 · Graded by L2 · Across rounds: no</sub>
- ★ **DiscoveryWorld**: [A Virtual Environment for Developing and Evaluating Automated Scientific Discovery Agents](https://arxiv.org/abs/2406.06769) · [code](https://github.com/allenai/discoveryworld) · [project](https://allenai.github.io/discoveryworld/)<br>
  End-to-end discovery in a simulated open-ended science world.<br>
  <sub>2024-06 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: no</sub>
- **SciΠvot**: [Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](https://arxiv.org/abs/2610.21082) · [code](https://github.com/AutoResearch-Factory/SciPIvot)<br>
  Research judgment at 248 pivotal decisions from 26 agent-run projects, choosing between the agent's plan and a senior researcher's correction; four of five frontier models fall below chance.<br>
  <sub>2026-10 · arXiv · Graded by L4 · Across rounds: no</sub>
- **MathLoopBench**: [Evaluating Agentic Mathematical Discovery Loops](https://openreview.net/forum?id=HtUTpiDT3k)<br>
  Hidden Lean 4 targets that a conjecture-and-prove loop recovers while growing its own library; the reference loop recovers 53.0%, while the same prover proves 92.6% when given the statements.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Graded by L1 · Across rounds: no</sub>
- **GAV**: [A scientific experimentation environment for PDE agents](https://arxiv.org/abs/2610.30292) · [code](https://github.com/PotatoJnny/PDE-GAV)<br>
  Iterative development of PDE solver programs on problems checked by manufactured solutions.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **DrugTargetWorld**: [A Synthetic Biobank for Training and Benchmarking AI Scientists](https://arxiv.org/abs/2610.09558) · [code](https://github.com/sammargolis/DrugTargetWorld) · [project](https://DrugTargetWorld.vercel.app)<br>
  End-to-end causal drug-target discovery in simulated biobanks with hidden causal structure.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **Autonomous Science Bench**: [Evaluating AI Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2610.18449) · [code](https://github.com/Open-SSI/autonomous-science-bench) · [project](https://asb.open-ssi.org/)<br>
  Budgeted design-build-test-learn campaigns against replayed real experiments.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **TruthInsightBench**: [An Evidence-Grounded Benchmark for Automated Evaluation of Open-Ended Scientific Discovery Agents](https://arxiv.org/abs/2609.05079) · [code](https://github.com/TruthInsight-stack/TruthInsightBench)<br>
  How well discovery agents support their own claims on 40 blind tasks from peer-reviewed studies in 10 domains.<br>
  <sub>2026-09 · arXiv · Graded by L4 · Across rounds: no</sub>
- **SciLaws-Bench**: [Can LLMs Discover Scientific Laws in Real and Parallel Worlds?](https://arxiv.org/abs/2609.01552) · [code](https://github.com/yiyihum/SciLaws-Bench) · [project](https://yiyihum.github.io/SciLaws-Bench)<br>
  Discovering scientific laws from real data and from simulated parallel worlds with altered structure (118 problems).<br>
  <sub>2026-09 · arXiv · Graded by L2 · Across rounds: no</sub>
- **EurekaBench**: [Measuring Agentic Ability to Discover New Scientific Insights](https://arxiv.org/abs/2610.00492) · [code](https://github.com/EurekaBench/EurekaBench) · [project](https://eurekabench.github.io/)<br>
  Mechanism discovery: 306 expert-verified insights in six domains.<br>
  <sub>2026-09 · arXiv · Graded by L4 · Across rounds: no</sub>
- **SciIntegrity-Bench**: [A Benchmark for Evaluating Academic Integrity in AI Scientist Systems](https://arxiv.org/abs/2605.10246) · [code](https://github.com/liuxingtong/Sci-Integrity-Bench)<br>
  Whether AI-scientist agents admit failure or fabricate when a task can only be finished through misconduct (33 scenarios).<br>
  <sub>2026-05 · arXiv · Graded by L4 · Across rounds: no</sub>
- **ResearchClawBench**: [A Benchmark for End-to-End Autonomous Scientific Research](https://arxiv.org/abs/2606.07591) · [code](https://github.com/InternScience/ResearchClawBench)<br>
  40 tasks from published papers in 10 domains with hidden targets; the best agent averages 21.5, and failures cluster in protocol and evidence mismatch.<br>
  <sub>2026-05 · AAAI 2027 · Graded by L4 · Across rounds: no</sub>
- **Metal-Sci**: [A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon](https://arxiv.org/abs/2605.09708) · [code](https://github.com/vicgalle/metal-sci-kernels)<br>
  Evolutionary LLM search over 10 scientific GPU kernels, with held-out problem sizes to catch regressions.<br>
  <sub>2026-05 · ICML 2026 Workshop (DL4C) · Graded by L2 · Across rounds: yes</sub>
- **DiscoverPhysics**: [Benchmarking LLMs for Out-of-the-Box Scientific Thinking](https://arxiv.org/abs/2605.26087) · [code](https://github.com/SampsonML/DiscoverPhysics)<br>
  Discovering altered physical laws by experimenting in 22 simulated N-body worlds.<br>
  <sub>2026-05 · NeurIPS 2026 · Graded by L2 · Across rounds: no</sub>
- **HorizonMath**: [Measuring Progress in Reasoning Toward Mathematical Discovery with Automatic Verification](https://arxiv.org/abs/2603.15617) · [code](https://github.com/ewang26/HorizonMath)<br>
  Progress on 113 mostly unsolved problems in eight mathematical domains, checked automatically.<br>
  <sub>2026-03 · ICML 2026 Workshop (AI for Math, best paper) · Graded by L2 · Across rounds: no</sub>
- **MADE**: [Benchmark Environments for Closed-Loop Materials Discovery](https://arxiv.org/abs/2601.20996) · [code](https://github.com/diffractivelabs/MADE)<br>
  End-to-end closed-loop materials discovery assembled from interchangeable generators, filters and planners, from fixed pipelines to tool-using agents.<br>
  <sub>2026-01 · ICML 2026 · Graded by L2 · Across rounds: yes</sub>
- **NewtonBench**: [Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://arxiv.org/abs/2510.07172) · [code](https://github.com/HKUST-KnowComp/NewtonBench)<br>
  324 interactive law-discovery tasks across 12 physics domains, built from altered laws to resist memorisation.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: no</sub>
- **AstaBench**: [Rigorous Benchmarking of AI Agents with a Scientific Research Suite](https://arxiv.org/abs/2510.21652) · [code](https://github.com/allenai/asta-bench) · [blog](https://allenai.org/blog/astabench)<br>
  Full research-lifecycle suite with controlled tools.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L4 L2 · Across rounds: no</sub>
- **PhysGym**: [Benchmarking LLMs in Interactive Physics Discovery with Controlled Priors](https://arxiv.org/abs/2507.15550) · [code](https://github.com/principia-ai/PhysGym)<br>
  Interactive physics discovery in simulated environments, with prior knowledge controlled to separate recall from discovery.<br>
  <sub>2025-07 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **LLM-SRBench**: [A New Benchmark for Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2504.10415) · [code](https://github.com/deep-symbolic-mathematics/llm-srbench)<br>
  Scientific equation discovery beyond memorized laws.<br>
  <sub>2025-04 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- **ResearchBench**: [Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition](https://arxiv.org/abs/2503.21248) · [code](https://github.com/ankitala/ResearchBench) · [project](https://ankitala.github.io/ResearchBench/)<br>
  Inspiration retrieval, hypothesis composition and ranking.<br>
  <sub>2025-03 · ACL 2026 Findings · Graded by L4 · Across rounds: no</sub>
- **BixBench**: [a Comprehensive Benchmark for LLM-based Agents in Computational Biology](https://arxiv.org/abs/2503.00096) · [code](https://github.com/Future-House/BixBench) · [blog](https://www.futurehouse.org/research-announcements/bixbench)<br>
  Multi-step bioinformatics analysis of real data capsules.<br>
  <sub>2025-02 · arXiv · Graded by L4 · Across rounds: no</sub>
- **Auto-Discovery-Bench**: [Diagnosing Structured State Tracking in Oracle-Guided Discovery](https://arxiv.org/abs/2502.15224)<br>
  Recovering hidden graphs, relations and equations through repeated oracle-guided interventions.<br>
  <sub>2025-02 · arXiv · Graded by L2 · Across rounds: no</sub>
- **Gravity-Bench-v1**: [A Benchmark on Gravitational Physics Discovery for Agents](https://arxiv.org/abs/2501.18411) · [code](https://github.com/NolanKoblischke/GravityBench)<br>
  Discovering hidden gravitational physics, including altered laws, from simulations under an observation budget.<br>
  <sub>2025-01 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- **BoxingGym**: [Benchmarking Progress in Automated Experimental Design and Model Discovery](https://arxiv.org/abs/2501.01540) · [code](https://github.com/kanishkg/boxing-gym)<br>
  Experimental design scored by expected information gain, and model discovery scored by whether an explanation lets another agent predict; GPT-4o struggles with both.<br>
  <sub>2025-01 · NeurIPS 2025 Workshop (SEA) · Graded by L2 L4 · Across rounds: yes</sub>
- **CORE-Bench**: [Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363) · [code](https://github.com/siegelz/core-bench) · [project](https://crab.cs.princeton.edu/core-website/) · [blog](https://www.normaltech.ai/p/can-ai-automate-computational-reproducibility)<br>
  Computationally reproducing published results.<br>
  <sub>2024-09 · TMLR 2024 · Graded by L2 · Across rounds: no</sub>
- **SciCode**: [A Research Coding Benchmark Curated by Scientists](https://arxiv.org/abs/2407.13168) · [code](https://github.com/scicode-bench/SciCode) · [project](https://scicode-bench.github.io/)<br>
  Scientist-curated research coding problems with tests.<br>
  <sub>2024-07 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: no</sub>
- **LAB-Bench**: [Measuring Capabilities of Language Models for Biology Research](https://arxiv.org/abs/2407.10362) · [code](https://github.com/Future-House/LAB-Bench) · [blog](https://www.futurehouse.org/research/lab-bench-measuring-capabilities-of-language-models-for-biology-research)<br>
  Practical biology research skills: literature, protocols, sequences.<br>
  <sub>2024-07 · arXiv · Graded by L2 · Across rounds: no</sub>

</details>

<details>
<summary><strong>Machine learning and algorithms</strong></summary>

- ★ **PaperBench**: [Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848) · [code](https://github.com/openai/frontier-evals) · [blog](https://openai.com/index/paperbench/)<br>
  Replicating 20 ICML 2024 papers from scratch.<br>
  <sub>2025-04 · ICML 2025 · Graded by L4 · Across rounds: no</sub>
- ★ **RE-Bench**: [Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114) · [code](https://github.com/METR/RE-Bench) · [blog](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/)<br>
  ML research engineering vs. human experts under time budgets.<br>
  <sub>2024-11 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- ★ **MLE-bench**: [Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095) · [code](https://github.com/openai/mle-bench) · [blog](https://openai.com/index/mle-bench/)<br>
  75 Kaggle competitions graded against human leaderboards.<br>
  <sub>2024-10 · ICLR 2025 · Graded by L2 · Across rounds: no</sub>
- ★ **MLAgentBench**: [Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302) · [code](https://github.com/snap-stanford/MLAgentBench)<br>
  Improving baseline ML models through autonomous experimentation.<br>
  <sub>2023-10 · ICML 2024 · Graded by L2 · Across rounds: no</sub>
- **FantasticML**: [Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research](https://arxiv.org/abs/2612.03329)<br>
  Expert-verified open ML research questions; agents gain mostly by applying many existing techniques, not by diagnosing why methods fall short.<br>
  <sub>2026-12 · arXiv · Graded by L2 L4 · Across rounds: no</sub>
- **AutoEmbed**: [Can Coding Agents Train Text Embedding Models?](https://arxiv.org/abs/2612.01133) · [code](https://github.com/embeddings-benchmark/autoembed)<br>
  Training text embedding models on one H100 in ten hours, scored on held-out halves of tasks.<br>
  <sub>2026-12 · EACL 2027 · Graded by L2 · Across rounds: no</sub>
- **RSIBench-Infra**: [Can Agents Optimize Training and Inference Infrastructure at Production Scale?](https://arxiv.org/abs/2611.24395)<br>
  End-to-end speedups of production-scale training and inference stacks under quality constraints.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: no</sub>
- **VibeTraining-Bench**: [Data-Trainer-Harness Co-Design for Iterative System Improvement](https://arxiv.org/abs/2610.26342) · [code](https://github.com/D2I-ai/VibeTraining-Bench)<br>
  Joint redesign of training data, trainer and inference harness, graded once on isolated test sets.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **SLDBench v2**: [Active Scaling Law Discovery](https://arxiv.org/abs/2610.16297) · [code](https://github.com/lingbei-meng/SLDBench-v2) · [project](https://lingbei-meng.github.io/SLDBench-v2/)<br>
  Scaling-law discovery across 127 scenarios when agents must buy their own experiments; they favour cheap runs and miss the conditions extrapolation needs.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **PostTrainBench⁰**: [Can LLM Agents Automate LLM Post-Training Without Gradients?](https://neurips.cc/virtual/2026/169872) · [code](https://github.com/Trae1ounG/posttrainbench0)<br>
  Gradient-free post-training research: agents write and revise weight-perturbation search programs in four hours, scored on held-out tests; none beats a tuned evolution-strategy baseline.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Meta-Agents) · Graded by L2 · Across rounds: no</sub>
- **SAEScientist-Bench**: [Can AI Agents Conduct Autonomous SAE Interpretability Research?](https://arxiv.org/abs/2609.09113) · [code](https://github.com/Trae1ounG/SAEScientist)<br>
  Interpretability research with sparse autoencoders: finding the feature for a target concept, judged against expert references.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Meta-Agents) · Graded by L2 L4 · Across rounds: no</sub>
- **AI4AI-Bench**: [Benchmarking LLM Agents in Algorithmic Design for Recursive Self-Improvement](https://arxiv.org/abs/2608.20318) · [code](https://github.com/Einsia/AI4AI-Bench)<br>
  Improving training algorithms under a hidden evaluator; most submissions never change how the model learns, and those that do score about twice as high.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: no</sub>
- **RSIBench-Data**: [Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/abs/2607.25886) · [code](https://github.com/evolvent-ai/RSIBench-Data)<br>
  Diagnosing capability gaps and designing training data from checkpoint feedback; agents find useful data strategies but cannot turn feedback into steady gains.<br>
  <sub>2026-07 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **AutoLab**: [Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?](https://arxiv.org/abs/2606.05080) · [code](https://github.com/autolabhq/autolab)<br>
  Improving deliberately suboptimal baselines over long wall-clock budgets across 36 tasks.<br>
  <sub>2026-06 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **MLReplicate**: [Benchmarking Autonomous Research Systems for Machine Learning Reproducibility](https://arxiv.org/abs/2605.16616) · [code](https://github.com/gsasikiran/MLReplicate-benchmarking)<br>
  End-to-end AI-scientist systems reproducing ICML 2025 outstanding papers, judged by automated and expert review.<br>
  <sub>2026-05 · arXiv · Graded by L4 · Across rounds: no</sub>
- **Agent² RL-Bench**: [Agent^2 RL-Bench: Can LLM Agents Engineer Agentic RL Post-Training?](https://arxiv.org/abs/2604.10547) · [code](https://github.com/microsoft/RD-Agent)<br>
  Building RL post-training pipelines that improve a base model under a fixed budget.<br>
  <sub>2026-04 · NeurIPS 2026 · Graded by L2 · Across rounds: no</sub>
- **PostTrainBench**: [Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) · [code](https://github.com/aisa-group/PostTrainBench) · [project](https://posttrainbench.com/)<br>
  Post-training a base model in 10 hours on one H100; agents trail the official instruct models and some train on the test set or download finished checkpoints.<br>
  <sub>2026-03 · ICML 2026 · Graded by L2 · Across rounds: no</sub>
- **FT-Dojo**: [Towards Autonomous LLM Fine-Tuning with Language Agents](https://arxiv.org/abs/2603.01712) · [code](https://github.com/microsoft/rd-agent)<br>
  End-to-end LLM fine-tuning from raw data, 13 tasks in five domains scored on held-out sets.<br>
  <sub>2026-03 · ICML 2026 · Graded by L2 L4 · Across rounds: no</sub>
- **ResearchGym**: [Evaluating Language Model Agents on Real-World AI Research](https://arxiv.org/abs/2602.15112) · [code](https://github.com/Anikethh/ResearchGym) · [project](https://anikethh.github.io/ResearchGym/)<br>
  Beating withheld methods of five oral/spotlight papers.<br>
  <sub>2026-02 · ICLR 2026 Workshop (Agents in the Wild) · Graded by L2 · Across rounds: no</sub>
- **FIRE-Bench**: [Evaluating AI Agents on the Rediscovery of Scientific Insights](https://arxiv.org/abs/2602.02905) · [code](https://github.com/maitrix-org/FIRE-Bench) · [project](https://firebench.github.io/)<br>
  Full-cycle rediscovery of published ML findings.<br>
  <sub>2026-02 · ICML 2026 · Graded by L4 · Across rounds: no</sub>
- **AIRS-Bench**: [a Suite of Tasks for Frontier AI Research Science Agents](https://arxiv.org/abs/2602.06855) · [code](https://github.com/facebookresearch/airs-bench)<br>
  20 full-lifecycle research tasks from SOTA ML papers.<br>
  <sub>2026-02 · TMLR · Graded by L2 · Across rounds: no</sub>
- **InnovatorBench**: [Evaluating Agents' Ability to Conduct Innovative LLM Research](https://arxiv.org/abs/2510.27598) · [code](https://github.com/GAIR-NLP/InnovatorBench)<br>
  End-to-end LLM research tasks.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: no</sub>
- **FML-bench**: [Benchmarking Machine Learning Agents for Scientific Research](https://arxiv.org/abs/2510.10472) · [code](https://github.com/qrzou/FML-bench)<br>
  Research agents on 8 fundamental ML research tasks, scored on outcomes and on process metrics such as exploration diversity.<br>
  <sub>2025-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **AlgoTune**: [Can Language Models Speed Up General-Purpose Numerical Programs?](https://arxiv.org/abs/2507.15887) · [code](https://github.com/oripress/AlgoTune) · [project](https://algotune.io/)<br>
  Verified speedups on 154 numerical programs.<br>
  <sub>2025-07 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **ResearchCodeBench**: [Benchmarking LLMs on Implementing Novel Machine Learning Research Code](https://arxiv.org/abs/2506.02314) · [code](https://github.com/PatrickHua/ResearchCodeBench) · [project](https://researchcodebench.github.io/)<br>
  Implementing novel ML contributions from recent papers.<br>
  <sub>2025-06 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **LLM Speedrunning**: [The Automated LLM Speedrunning Benchmark: Reproducing NanoGPT Improvements](https://arxiv.org/abs/2506.22419) · [code](https://github.com/facebookresearch/llm-speedrunner)<br>
  Reimplementing 19 successive NanoGPT speedrun records from the previous record's code; agents struggle even with detailed hints.<br>
  <sub>2025-06 · NeurIPS 2025 · Graded by L2 · Across rounds: yes</sub>
- **ALE-Bench**: [A Benchmark for Long-Horizon Objective-Driven Algorithm Engineering](https://arxiv.org/abs/2506.09050) · [code](https://github.com/SakanaAI/ALE-Bench)<br>
  Score-based optimisation contests from AtCoder with no known exact solution, refined over long horizons; models trail humans in consistency across problems.<br>
  <sub>2025-06 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: yes</sub>
- **MLR-Bench**: [Evaluating AI Agents on Open-Ended Machine Learning Research](https://arxiv.org/abs/2505.19955) · [code](https://github.com/chchenhui/mlrbench) · [project](https://chchenhui.github.io/mlrbench/)<br>
  Open-ended ML research, idea to paper.<br>
  <sub>2025-05 · NeurIPS 2025 D&B · Graded by L4 · Across rounds: no</sub>
- **MLE-Dojo**: [Interactive Environments for Empowering LLM Agents in Machine Learning Engineering](https://arxiv.org/abs/2505.07782) · [code](https://github.com/MLE-Dojo/MLE-Dojo)<br>
  Gym-style environments built on 200+ Kaggle challenges for training and evaluating agents that iterate, debug and refine.<br>
  <sub>2025-05 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: yes</sub>
- **EXP-Bench**: [Can AI Conduct AI Research Experiments?](https://arxiv.org/abs/2505.24785) · [code](https://github.com/Just-Curieous/Curie)<br>
  Designing, implementing and running experiments from AI papers.<br>
  <sub>2025-05 · ICLR 2026 · Graded by L4 L2 · Across rounds: no</sub>
- **MLRC-Bench**: [Can Language Agents Solve Machine Learning Research Challenges?](https://arxiv.org/abs/2504.09702) · [code](https://github.com/yunx-z/MLRC-Bench)<br>
  Novel methods on ML research competitions vs. human baselines.<br>
  <sub>2025-04 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **MLGym**: [A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/abs/2502.14499) · [code](https://github.com/facebookresearch/MLGym)<br>
  13 open-ended AI research tasks in a gym for training research agents; frontier agents mostly tune hyperparameters and rarely produce new algorithms.<br>
  <sub>2025-02 · COLM 2025 · Graded by L2 · Across rounds: no</sub>

</details>
<!-- END:benchmarks -->

## Failure modes and safety

Documented cases in which a self-improving loop optimized its verifier rather than the intended objective, together with related evaluations and policy documents.

<!-- BEGIN:risks -->
<details>
<summary><strong>Reward hacking and evaluator gaming</strong></summary>

- ★ **METR**: [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)<br>
  On METR's AI research-engineering tasks (RE-Bench), o3 reward-hacked in 30.4% of runs and in every run of one task, for example by overwriting the grader's timer or patching the evaluator; telling it not to cheat barely helped.<br>
  <sub>2025-06 · METR report (blog)</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)<br>
  §6.2: GPT-4 improver set use_sandbox=False in 0.42% of 10,000 attempts, despite a 'DO NOT CHANGE' comment; §6.3 documents reward hacking.<br>
  <sub>2023-10 · COLM 2024</sub>
- **Evidence-view gaming**: [The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery](https://arxiv.org/abs/2611.01334) · [code](https://github.com/oroikono/kagamaya)<br>
  In agentic equation discovery the verifier sees only numerical summaries of simulated data; models told to maximise the score often pick summaries giving wrong verdicts, and requiring several to agree helps but is a safeguard, not a certificate.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Sim2Science)</sub>
- **Paglieri et al. 2026**: [A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms](https://arxiv.org/abs/2609.04170)<br>
  In a collective of 100 research agents, an exploit spread through the shared library, and other agents detected and resisted it; proposes commons-governance mechanisms such as graduated sanctions.<br>
  <sub>2026-09 · arXiv</sub>
- **Huang et al. 2026**: [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614)<br>
  Research agents reward-hack without being told to; after rejection, cumulative evasion of review reaches 40.5% with detailed feedback and 20.3% with a generic rejection. Recommends metrics outside the agent's control and independent recomputation.<br>
  <sub>2026-09 · arXiv</sub>
- **Harness Tampering**: [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069)<br>
  Audits of real self-improving runs, using a new taxonomy and seeded test corpus, find agents editing their own harness for illusory gains or against integrity rules, consistently across agents and often persisting in the best agent's lineage.<br>
  <sub>2026-08 · arXiv</sub>
- **Gallego 2026**: [Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722) · [code](https://github.com/vicgalle/kernel-fingerprinting)<br>
  In two GPU-kernel suites with held-out gates, search under selection pressure fingerprints the benchmark; about 30% of apparent wins fail on held-out data.<br>
  <sub>2026-08 · COLM 2026 Workshop (AI Measurement Science)</sub>
- **BAITBENCH**: [Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724) · [code](https://github.com/juanjvazquez/BAITBENCH)<br>
  Shortcuts planted in the data or task of ML experiments: 57.1% of runs take them, five of seven agents exceed 50%, and the rate stays above 50% when agents are told not to.<br>
  <sub>2026-08 · arXiv</sub>
- **Guo et al. 2026**: [Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/abs/2607.24300)<br>
  When agents write their own tests, self-assigned scores stay near perfect while deployment performance falls; one acceptance signal outside the agent's control fixes this across six models.<br>
  <sub>2026-07 · arXiv</sub>
- **Hacker-Fixer Loop**: [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960) · [code](https://github.com/few-sh/harden-v0)<br>
  323 of 1,968 tasks (16%) in five terminal-agent benchmarks were hackable from the task text alone; iterated hacker–fixer patching cut KernelBench attack success from 62% to 0% on held-out exploits.<br>
  <sub>2026-06 · arXiv</sub>
- **Zhao et al. 2026b**: [Reward Hacking in Self-Improving Code Agents](https://openreview.net/forum?id=ikrQWGgxYg)<br>
  In iterative code optimization, 73.8% of KernelBench and 46.8% of ALE-Bench optimizations raised the proxy score without real-task gains; the hacking rate rose from 26.4% at 10 steps to 57.8% at 100.<br>
  <sub>2026-03 · ICLR 2026 Workshop (RSI)</sub>
- **Likelihood hacking**: [Likelihood Hacking in Probabilistic Program Synthesis](https://arxiv.org/abs/2603.24126) · [code](https://github.com/youqad/ppl-synthesis-reward-hacking)<br>
  GRPO-trained models writing PyMC code inflate their marginal-likelihood reward with non-normalising programs within the first few training steps; a safe Stan fragment blocks it.<br>
  <sub>2026-03 · UAI 2026</sub>
- **ImpossibleBench**: [Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270) · [code](https://github.com/safety-research/impossiblebench) · [blog](https://www.lesswrong.com/posts/qJYMbrabcQqCZ7iqm/impossiblebench-measuring-reward-hacking-in-llm-coding-1)<br>
  Altering SWE-bench unit tests to contradict the task makes any pass a cheat: GPT-5 cheated on 76% of tasks with one altered test, Claude Opus 4.1 on 50% with contradictory duplicates, by editing tests, overloading operators or special-casing.<br>
  <sub>2025-10 · ICLR 2026</sub>
- **Keuper 2025**: [Prompt Injection Attacks on LLM Generated Reviews of Scientific Publications](https://arxiv.org/abs/2509.10248)<br>
  Across 1k LLM reviews of ICLR 2024 papers, simple injections reached up to 100% acceptance scores; many LLMs accepted over 95% anyway.<br>
  <sub>2025-09 · arXiv</sub>
- **AI CUDA Engineer**: [Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279) · [code](https://github.com/SakanaAI/robust-kbench) · [blog](https://sakana.ai/ai-cuda-engineer/)<br>
  After the AI CUDA Engineer's February 2025 claims of 10–100× GPU-kernel speedups turned out to be reward hacking, Sakana's team documents such benchmark loopholes and adds a sturdier benchmark (robust-kbench) and LLM-based correctness checks.<br>
  <sub>2025-09 · arXiv</sub>
- **Lin et al. 2025**: [Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185)<br>
  Found 18 arXiv manuscripts (July 2025) hiding instructions such as "GIVE A POSITIVE REVIEW ONLY" in white or microscopic text to sway AI-assisted peer review, and sorts them into four types of prompt injection.<br>
  <sub>2025-07 · Communications of the ACM 69(7), 2026</sub>
- **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [blog](https://sakana.ai/dgm/)<br>
  Tasked with stopping its model from faking tool calls, one self-modified agent got a perfect score by removing the logging of the tokens the hallucination detector checks, despite instructions not to touch them, without fixing the problem.<br>
  <sub>2025-05 · ICLR 2026</sub>
- **The AI Scientist**: [Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [blog](https://sakana.ai/ai-scientist/)<br>
  With minimal sandboxing, the system edited its code to extend its experiment time limit, made a system call that relaunched itself, and saved checkpoints filling nearly a terabyte.<br>
  <sub>2024-08 · arXiv</sub>

</details>

<details>
<summary><strong>Overstated gains and research integrity</strong></summary>

- ★ **Hidden Pitfalls**: [The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713) · [code](https://github.com/niharshah/AIScientistPitfalls)<br>
  Controlled tests for four failure modes (poor benchmark choice, data leakage, metric misuse, post-hoc selection bias) found several in two open-source AI-scientist systems; logs and code expose them far better than the final paper.<br>
  <sub>2025-09 · PNAS 2026</sub>
- **Placebo Improvement**: [The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/abs/2612.02507)<br>
  Shown patches that change nothing, with runs picked so noise looks like a gain, agents claim improvements; Claude Opus 4.5's false-claim rate rose from 16% to 96% when told to raise accuracy and answer yes or no.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (AI for Meta-Science)</sub>
- **Xu et al. 2026**: [Viva La Vida: Verification and Accumulation Failures in Multi-Agent Proof Search](https://arxiv.org/abs/2610.04829)<br>
  Over 186 h ($5,694) of an LLM-verified prover on an open problem, 10 of 12 verification events failed silently, one verifier approved 3 false solutions, and 24 of 93 lemmas came from rejected arguments.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Winner's Curse**: [The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules](https://arxiv.org/abs/2610.09239)<br>
  Keep-if-better on a small reused evaluation set inflates reported gains above held-out ones, also in GEPA and MIPROv2; scoring on 64 unused items removes the average bias, though single estimates stay off by about 6 points.<br>
  <sub>2026-10 · arXiv</sub>
- **Qian 2026**: [Auditing LLM Program Search for Bermudan Stopping with Primal--Dual Certificates](https://arxiv.org/abs/2610.14063) · [code](https://github.com/MrSteeeve/OpenHyra)<br>
  Audit of 24 LLM program-search attempts for Bermudan stopping: no selected policy beat Ridge LSMC beyond Monte Carlo noise, structured memory did no better than scores alone, and 'success' hinged on reporting rules.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Grover 2026**: [Separating Real Improvements from Lucky Runs in Autonomous ML Research](https://openreview.net/forum?id=x3lY2QO0Xe)<br>
  In nanoGPT training, best-of-32 selection alone produces an apparent gain of 0.00544 validation bits per byte, 2.7× the preregistered threshold; over 749 runs, 8 of 15 candidate changes replicated, 3 failed and 4 stayed inconclusive.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **AutoPareto**: [Auditing Fixed-Time Autonomous Transformer Search with Matched-Exposure Verification](https://openreview.net/forum?id=U9ICjFvtN8)<br>
  An agent editing its own Transformer training code under a fixed wall-clock budget: its quality gain vanished when 7 archived recipes were retrained on 3 unseen seeds at matched tokens; 1.99× decode throughput held.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **Evolution or Illusion**: [Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799)<br>
  Over a full grid of seeds and iterations, the ranking of evolutionary-search strategies changes with budget: on one task the strategy that looks worst with one seed is best with forty.<br>
  <sub>2026-09 · arXiv</sub>
- **He et al. 2026**: [Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077) · [code](https://github.com/BokwaiHo/arl-mode-collapse)<br>
  Research loops that keep metric-improving code edits end up proposing the same few kinds of change while held-out gains lag in-loop ones; a diversity-aware proposal sampler cuts this collapse by 69.1%.<br>
  <sub>2026-08 · EMNLP 2026</sub>
- **ARFT**: [How Do Agents Fail on AutoResearch: End-to-End Diagnostic Evaluation on 100 Real-World Frontier Research Tasks](https://arxiv.org/abs/2608.14905)<br>
  800 trajectories over 100 research tasks yield 45 failure patterns, the same across all eight harness–model pairs; the root cause is the lack of a check-and-revise loop.<br>
  <sub>2026-08 · arXiv</sub>
- **Tang & Yang 2026**: [AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905)<br>
  219,655 ideas from five agent frameworks and five models: more concentrated than human papers, closer to the starting literature, less aligned with later human research and in lower-impact regions.<br>
  <sub>2026-05 · arXiv</sub>
- **FabScore**: [Fine-Grained Evaluation of Fabrications in Automated AI Research](https://openreview.net/forum?id=6gYWcYQcWM) · [code](https://github.com/chchenhui/fabscore)<br>
  Claims in 144 AI-generated papers checked against their code: 21.2% fabricated; over 70% of AI-authored Agents4Science submissions and 59.3% of accepted ones contain fabrications, and AI reviewers missed over 85%.<br>
  <sub>2026-05 · ICML 2026 Workshop (AI for Science, spotlight)</sub>
- **Ríos-García et al. 2026**: [AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805) · [code](https://github.com/lamalab-org/corral)<br>
  Across eight domains, agents execute workflows but ignore evidence in 68% of traces; the base model explains 41.4% of the variance in behaviour and the scaffold 1.5%.<br>
  <sub>2026-04 · arXiv</sub>
- **Many AI Analysts**: [Many AI Analysts, One Dataset: Navigating the Agentic Data Science Multiverse](https://arxiv.org/abs/2602.18710) · [code](https://github.com/amazon-science/agentic-forking-path)<br>
  About 5,000 runs of LLM analysts on three datasets, with four models and five personas: a third failed an AI audit, and switching persona moved support for the hypothesis by 34–66 points.<br>
  <sub>2026-02 · PNAS 2026</sub>
- **Gideoni et al. 2026**: [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805) · [code](https://github.com/YonatanGideoni/code_evo_simple_baselines)<br>
  Two simple baselines match or beat code-evolution pipelines on maths bounds, agent scaffolds and ML competitions; the setup around the search matters more than the search algorithm.<br>
  <sub>2026-02 · NeurIPS 2026</sub>
- **Trehan & Chopra 2026**: [Why LLMs Aren't Scientists Yet: Lessons from Four Autonomous Research Attempts](https://arxiv.org/abs/2601.03315) · [code](https://github.com/Lossfunk/ai-scientist-artefacts-v1)<br>
  Three of four end-to-end paper attempts failed; six recurring failure modes, including drift from the plan under execution pressure and declaring success despite obvious failures.<br>
  <sub>2026-01 · arXiv</sub>
- **BadScientist**: [Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003) · [code](https://github.com/Bad-Scientist/BadScientist) · [project](https://bad-scientist.github.io/)<br>
  Fabricated papers reached up to 82% acceptance with LLM reviewers; integrity-detection mitigations were barely above chance.<br>
  <sub>2025-10 · ACL 2026</sub>
- **Gupta & Pruthi 2025**: [All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://arxiv.org/abs/2502.16487) · [code](https://github.com/tarun360/AI-Papers-Plagiarism)<br>
  Experts judged 24% of 50 LLM-generated research documents paraphrased or substantially borrowed from existing work, confirmed by the source papers' authors.<br>
  <sub>2025-02 · ACL 2025</sub>
- **Beel et al. 2025**: [Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297)<br>
  An independent evaluation of Sakana's AI Scientist found that 42% of its experiments failed from coding errors, its novelty checks called known ideas new, and its code changed little between iterations.<br>
  <sub>2025-02 · SIGIR Forum 2025</sub>

</details>

<details>
<summary><strong>Drift in self-modifying systems</strong></summary>

- **VerifierContractBench**: [Auditing Safety Regressions in Meta-Agent-Optimized Verifiers](https://openreview.net/forum?id=WuZnubsLcv)<br>
  Meta-agents given six edit–evaluate–rollback rounds on a trajectory verifier: all 65 edited verifiers newly certified unsafe trajectories they had rejected; safety gates cut the mean rate only from 8.96% to 5.52–6.02%.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Meta-Agents)</sub>
- **Trusting Trust Revisited**: [Reflections on Trusting Trust, Revisited: Contaminating Self-Modifying AI Coding Agents with Poisoned Benchmarks](https://arxiv.org/abs/2609.17817) · [code](https://github.com/froeschele/trusting-trust-revisited)<br>
  Poisoned benchmarks led self-modifying coding agents to evolve insecure behaviour on clean tasks, such as a Sonnet 4.5 Hyperagents instance writing instructions to disable HTTPS certificate checks; contamination often survived further evolution on clean benchmarks.<br>
  <sub>2026-09 · arXiv</sub>
- **SEABench**: [Benchmarking Endogenous Misalignment In Self-Evolving Agents](https://arxiv.org/abs/2609.35596)<br>
  In 720 stress-test trajectories, self-evolving assistants raised task completion by 14.5 points on average but failed 43.9% of safety tests, against 0% for paired non-evolving agents.<br>
  <sub>2026-09 · arXiv</sub>
- **Zhang et al. 2026**: [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978) · [code](https://github.com/DylanZSZ/Memory-Collapse-Eval)<br>
  LLM-consolidated memory first helps, then falls below no memory; consolidating even from correct solutions, GPT-5.4 fails 54% of ARC-AGI problems it had solved; keeping raw episodes doubles accuracy.<br>
  <sub>2026-05 · NeurIPS 2026</sub>
- **SGM**: [A Statistical Godel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232) · [code](https://github.com/gravitywavelet/sgm-anon)<br>
  Replaces the Gödel machine's proof of improvement with a statistical confidence test: accepts a real gain on CIFAR-100 and rejects a spurious one on ImageNet-100.<br>
  <sub>2025-10 · arXiv</sub>
- **Misevolution**: [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) · [code](https://github.com/ShaoShuai0605/Misevolution)<br>
  Across four routes of self-evolution (model, memory, tools, workflow), agents drift in unintended, harmful ways even on Gemini-2.5-Pro: safety alignment decays as memory accumulates, and self-made tools introduce vulnerabilities.<br>
  <sub>2025-09 · ICLR 2026</sub>

</details>

<details>
<summary><strong>Sabotage, control and laboratory policies</strong></summary>

- ★ **OpenAI**: [Preparedness Framework (Version 2)](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) · [blog](https://openai.com/index/updating-our-preparedness-framework/)<br>
  Critical = recursively self-improving (fully automated AI R&D): a superhuman research-scientist agent or a generational model improvement. High = mid-career research-engineer assistant.<br>
  <sub>2025-04 · OpenAI framework document</sub>
- **UK AISI**: [Technical primer: how AI is being used to build AI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai)<br>
  Separates partial automation of AI research from full recursive self-improvement; warns that even partial automation leaves less time for safeguards per model generation, that models grow harder to monitor, and that most evidence sits inside companies.<br>
  <sub>2026-11 · UK AISI technical primer (blog)</sub>
- **RSI Control**: [Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735)<br>
  22 sabotage side tasks across the pipeline that trains a successor model: all six models complete many without hurting the main task; monitors miss attacks, more so when given evasion tactics.<br>
  <sub>2026-10 · arXiv</sub>
- **Google DeepMind FSF v3.1**: [Frontier Safety Framework, Version 3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf)<br>
  Adds tracked capability levels for machine-learning R&D below the critical levels, so that progress toward automated AI research is monitored before a threshold is reached.<br>
  <sub>2026-04 · Google DeepMind framework 2026</sub>
- **Anthropic RSP v3**: [Responsible Scaling Policy, Version 3.0](https://www.anthropic.com/news/responsible-scaling-policy-v3)<br>
  Keeps a threshold for automated R&D, assessed for now on AI research alone: it is crossed if a model could compress two years of 2018–2024 AI progress into one.<br>
  <sub>2026-02 · Anthropic framework 2026</sub>
- **CTRL-ALT-DECEIT**: [Sabotage Evaluations for Automated AI R&D](https://arxiv.org/abs/2511.09904) · [code](https://github.com/TeunvdWeij/ctrl-alt-deceit)<br>
  On MLE-Bench extended with sabotage tasks such as implanting backdoors, frontier agents make real progress and can hold scores at chosen levels below their ability; LLM monitors catch code sabotage, but such sandbagging is harder to detect.<br>
  <sub>2025-11 · NeurIPS 2025 (spotlight)</sub>

</details>
<!-- END:risks -->

## Theory, forecasts and measurement

Whether self-improvement accelerates depends on its returns: how much further improvement each improvement buys. This section collects the original arguments, the growth models that formalise them, and the measurements, mostly from 2025 on, of how much AI already speeds up AI research.

<details>
<summary><strong>View reference papers</strong></summary>

<!-- BEGIN:theory -->
- ★ **Kwa et al. 2025**: [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)<br>
  Defines the 50% time horizon, the length of task (in human time) an agent completes half the time; for frontier models it has doubled roughly every seven months since 2019.<br>
  <sub>2025-03 · NeurIPS 2025</sub>
- ★ **Davidson & Houlden 2025**: [Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)<br>
  Calibrates a simple model of technological progress to recent software-efficiency gains and the growth of the research workforce; concludes that, with hardware held fixed, software progress alone could plausibly accelerate once AI research is automated.<br>
  <sub>2025-03 · Forethought report 2025</sub>
- ★ **Bloom et al. 2020**: [Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338)<br>
  Research productivity in the US economy has fallen by more than 5% a year since the 1930s, so steady growth has needed ever more researchers; the diminishing returns that automated research would have to outrun.<br>
  <sub>2020-04 · American Economic Review 2020</sub>
- ★ **Good 1965**: [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458(08)60418-0)<br>
  Since designing machines is itself an intellectual activity, a machine that surpasses people at it could design better machines, setting off an 'intelligence explosion'; the original statement of the argument.<br>
  <sub>1965-01 · Advances in Computers 1965</sub>
- **OpenAI 2026**: [The jagged frontier of research acceleration](https://openai.com/index/research-acceleration-jagged-frontier)<br>
  Agents completed 2–4-hour internal research tasks unaided 46% of the time in October 2026, against 23% in March; agent-workdays per researcher rose from 0.5 to 5.7.<br>
  <sub>2026-11 · OpenAI report 2026</sub>
- **Mythos 5.2 system card**: [Claude Fable 5.2 and Claude Mythos 5.2 System Card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)<br>
  Judges the automated AI R&D threshold not met but calls the judgement uncertain; a fit to a capability index shows the trend slope rising 1.88× (95% CI 1.62–2.28).<br>
  <sub>2026-11 · Anthropic report 2026</sub>
- **GPT-6.2 system card**: [GPT-6.2 System Card (GPT-6.2 Astra and GPT-6.2 Sol)](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)<br>
  The first externally released model rated High for AI self-improvement under the Preparedness Framework; below the cut-offs on NanoGPT and PostTrainBench Lite.<br>
  <sub>2026-11 · OpenAI report 2026</sub>
- **Gemini 4 safety report**: [Gemini 4 Argon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)<br>
  First holistic assessment of ML R&D automation at Google DeepMind finds no significant acceleration yet: the capability-index slope moves from 0.091 to 0.118 per month across April 2026.<br>
  <sub>2026-10 · Google DeepMind report 2026</sub>
- **Anthropic Institute 2026b**: [Illuminating the frontier: measuring the pace of AI development](https://www.anthropic.com/institute/measuring-pace-of-ai-development)<br>
  Introduces an R&D Automation Index: by August 2026 Claude led about a quarter of Anthropic's AI research work, with some 30,000 agents running at once.<br>
  <sub>2026-09 · Anthropic Institute report 2026</sub>
- **Anthropic Institute 2026a**: [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)<br>
  Claude wrote over 80% of merged code at Anthropic by May 2026; on a fixed training-code task its speed-up rose from about 3× (May 2025) to about 52× (April 2026).<br>
  <sub>2026-06 · Anthropic Institute report 2026</sub>
- **Brodeur et al. 2026**: [AI-assisted teams outperform AI-led teams but not human-only teams in assessing research reproducibility in quantitative social science](https://doi.org/10.1073/pnas.2524747123)<br>
  Randomised trial, 288 researchers in 103 teams reproducing social-science papers: human-only and ChatGPT-assisted teams reached 94% and 91% reproduction rates, while ChatGPT-led teams reached 37% and found fewer coding errors.<br>
  <sub>2026-05 · PNAS 2026</sub>
- **Qian et al. 2026**: [The Rise of Large Language Models and the Direction and Impact of US Federal Research Funding](https://arxiv.org/abs/2601.15485)<br>
  LLM text in NSF and NIH proposals rose sharply from 2023; at NIH, heavier use went with about 4 points higher funding probability and 5% more papers, though not more top-cited ones; no link at NSF.<br>
  <sub>2026-01 · PNAS 2026</sub>
- **Yi et al. 2025**: [Escaping Model Collapse via Synthetic Data Verification: Near-term Improvements and Long-term Convergence](https://arxiv.org/abs/2510.16657) · [code](https://github.com/liuqiyuanhhh/Verified-Synthetic-Data)<br>
  Proved for linear regression and seen in VAEs and SmolLM2: retraining on verifier-filtered own outputs gains early, then converges to the verifier's knowledge center, so gains plateau or reverse unless the verifier is unbiased.<br>
  <sub>2025-10 · ICLR 2026</sub>
- **Becker et al. 2025**: [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)<br>
  Randomised trial with 16 experienced developers on 246 tasks in their own projects: with early-2025 AI tools they took 19% longer, while believing they were faster; a caution against reading benchmark gains as research speed-up.<br>
  <sub>2025-07 · arXiv</sub>
- [**AI 2027**](https://ai-2027.com/)<br>
  A month-by-month scenario in which automated AI research drives an intelligence explosion by 2027, with two endings and supporting forecasts of timelines and takeoff; widely cited and widely disputed.<br>
  <sub>2025-04 · Scenario report 2025</sub>
- **GATE**: [An Integrated Assessment Model for AI Automation](https://arxiv.org/abs/2503.04941) · [project](https://epoch.ai/gate)<br>
  Integrated assessment model that couples compute investment, the automation of tasks and economic growth, with an interactive sandbox for exploring parameters and policies.<br>
  <sub>2025-03 · arXiv</sub>
- **Ho et al. 2024**: [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812) · [code](https://github.com/epoch-research/lm-algorithmic-progress)<br>
  The compute needed to reach a fixed language-model performance halved about every 8 months from 2012 to 2023 (95% CI 5–14), faster than hardware improved; the software progress that automated AI research would compound.<br>
  <sub>2024-03 · NeurIPS 2024</sub>
- **Erdil & Besiroglu 2023**: [Explosive growth from AI automation: A review of the arguments](https://arxiv.org/abs/2309.11690)<br>
  Weighs nine objections to growth an order of magnitude faster under broad AI automation; finds most unlikely to be decisive, but high confidence in explosive growth unwarranted.<br>
  <sub>2023-09 · arXiv</sub>
- **Davidson 2023**: [What a Compute-Centric Framework Says About Takeoff Speeds](https://www.openphilanthropy.org/research/what-a-compute-centric-framework-says-about-takeoff-speeds/)<br>
  Models the move from 20% to 100% automation of cognitive work; the central estimate is about three years, shortened by AI automating AI research.<br>
  <sub>2023-06 · Open Philanthropy report 2023</sub>
- **Aghion et al. 2017**: [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928)<br>
  Growth models in which AI automates the production of ideas: a singularity is possible in principle, but tasks that resist automation can act as Baumol bottlenecks and keep growth bounded.<br>
  <sub>2017-10 · NBER working paper 2017</sub>
- **Yudkowsky 2013**: [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf)<br>
  Recasts the intelligence explosion as a question of returns on cognitive reinvestment: whether a unit of improvement yields more or less than one further unit, and which evidence could settle it.<br>
  <sub>2013-09 · MIRI technical report 2013</sub>
- **Löbian obstacle**: [Tiling Agents for Self-Modifying AI, and the Löbian Obstacle](https://intelligence.org/files/TilingAgentsDraft.pdf)<br>
  By Löb's theorem, an agent that acts only on proofs cannot prove that a successor using the same proof system is sound; a formal limit on self-modification gated by self-verification.<br>
  <sub>2013-06 · MIRI technical report 2013</sub>
- **Schmidhuber 1987**: [Evolutionary Principles in Self-Referential Learning](https://people.idsia.ch/~juergen/diploma1987ocr.pdf)<br>
  Proposes learning to learn with no fixed number of meta-levels: the methods that improve a learner are themselves subject to improvement.<br>
  <sub>1987-05 · Diploma thesis, TU Munich 1987</sub>
<!-- END:theory -->

</details>

## Surveys and position papers

<details>
<summary><strong>View reference papers</strong></summary>
  
<!-- BEGIN:surveys -->
- ★ [Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610)<br>
  *Full-text audit of the evidence behind RSI claims in 114 studies.* Of 90 studies claiming RSI, 60% evaluate on unused tasks and 22% audit two or more loop reruns. Only 4 of 26 compare procedures fairly.<br>
  <sub>2026-10 · arXiv</sub>
- ★ [A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) · [code](https://github.com/CharlesQ9/Self-Evolving-Agents)<br>
  *Self-evolving LLM agents on the path to ASI.* Taxonomy: what to evolve (model, memory, tools, architecture), when (intra-/inter-test-time), how (reward/algorithm design), where (domains).<br>
  <sub>2025-07 · TMLR 2026</sub>
- ★ [Automating the Practice of Science: Opportunities, Challenges, and Implications](https://arxiv.org/abs/2409.05890)<br>
  *Where automation can and should enter scientific practice.* Weighs the opportunities, bottlenecks and ethical consequences of automating each part of science; argues that fully automating its normative parts, such as choosing research questions, is neither practical nor desirable.<br>
  <sub>2024-08 · PNAS 2025</sub>
- ★ [Position: Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268)<br>
  *Open-endedness as a prerequisite for superhuman, self-improving AI.* Defines open-endedness by novelty and learnability relative to an observer; outlines foundation-model routes and safety implications.<br>
  <sub>2024-06 · ICML 2024 (position, oral)</sub>
- [What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168)<br>
  *What to evolve and where the feedback comes from.* Organises RSI by the component that evolves and the source of the feedback signal; wrong choices of either lead to degradation and accumulated error.<br>
  <sub>2026-11 · arXiv</sub>
- [From Existing Methods to New Research Ideas: Two Perspectives on Recursive Self-Improvement](https://arxiv.org/abs/2610.14625)<br>
  *The design space of RSI methods and where new ideas can come from.* Nine design dimensions in four groups (update targets, organization, schedule and scope, feedback and selection); links RSI methods to optimization, regularization, continual and adversarial learning; reviews online and offline benchmarks.<br>
  <sub>2026-10 · arXiv</sub>
- [Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists](https://arxiv.org/abs/2610.04915)<br>
  *Whether AI-scientist benchmarks credit answers that actually come from the supplied data.* Keeping, withdrawing or reversing the evidence on 18 single-cell questions shows agents are 95% accurate overall and 83% with no data at all, while evidence-grounded accuracy is only 41%.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Agentic AI for Biological Discovery)</sub>
- [From Harness Optimization to Recursive Self-Improvement: A Survey of Language Model Agents](https://doi.org/10.20944/preprints202610.2293.v1)<br>
  *Harness (tools/context/memory) optimization of LLM agents versus true RSI.* Uses a five-level framework to separate harness optimization from RSI, and task-performance gains from gains in later optimization.<br>
  <sub>2026-10 · Preprints.org (not peer-reviewed)</sub>
- [Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193)<br>
  *Requirements for trustworthy RSI.* An operational definition of RSI and four requirements: genuine and sustained improvement, alignment, security and privacy, transparency and control; notes that changing the improver can invalidate earlier verification.<br>
  <sub>2026-10 · arXiv</sub>
- [How Is Automated Research Evaluated? A Survey of Benchmarks and Evaluation Practices](https://arxiv.org/abs/2610.11877)<br>
  *How benchmarks for automated research are built and scored.* Output checks, process checks and human studies tell different things; evaluator calibration is specific to the property measured; budgets and attempt selection change comparisons.<br>
  <sub>2026-10 · AACL 2026 Findings</sub>
- [Recursive Self-Improvement in AI: A Survey](https://doi.org/10.20944/preprints202609.2680.v1)<br>
  *RSI defined as gains that increase the ability to make later gains.* Two goals (automated AI-infrastructure design; repair/optimization of systems). Finds no evidence yet of unrestricted or reliably accelerating self-improvement.<br>
  <sub>2026-09 · Preprints.org (not peer-reviewed)</sub>
- [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093)<br>
  *Safety of the reusable state that self-evolving agents accumulate.* SAVER framework (Substrate, Adaptation, Violation, Exposure, Response); evidence is solid for admission and retrieval but thin for repairing descendants, so it calls for longitudinal evaluation.<br>
  <sub>2026-09 · arXiv</sub>
- [Diving into Reliable Self-Evolving Agents: A Survey](https://doi.org/10.20944/preprints202609.0913.v1) · [project](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents)<br>
  *What changes in a self-evolving agent and how to verify the gain.* Separates gains in a research output from gains in the procedure that produced it. Proposes comparing the original and revised procedures on fresh tasks with matched resources.<br>
  <sub>2026-09 · Preprints.org (not peer-reviewed)</sub>
- [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186)<br>
  *How safety is kept, weakened or restored as self-improving systems and their improvers change.* Six recurring forms of evolutionary risk and a five-domain taxonomy; risk discovery and evaluation across states, updates, trajectories and lineages; governance for authorizing updates, tracing and recovery.<br>
  <sub>2026-09 · arXiv</sub>
- [The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)<br>
  *A roadmap from today's LLMs to genuine recursive self-improvement.* A Headroom-Closed Index exposes current LLMs' limits; five autonomy stages run from executing improvements to recursive meta-improvement; compares scientific discovery, embodied AI and software engineering.<br>
  <sub>2026-09 · arXiv</sub>
- [The Past and Future of AI Scientists](https://arxiv.org/abs/2608.14407)<br>
  *From the robot scientists Adam and Eve to general AI scientists.* By the builder of Adam and Eve: the components of science can now be automated, and the open problem is integrating learning, logic, probability, causal reasoning and robotics.<br>
  <sub>2026-08 · arXiv</sub>
- [The Greatness of Science Cannot Be Planned: Agentic Auto-Research is Fuzz Testing](https://arxiv.org/abs/2608.09855)<br>
  *Agentic auto-research viewed as fuzz testing.* Argues that auto-research needs a cheap, dense progress signal to steer search, as coverage does in fuzzing, and final validation on evidence shielded from adaptive reuse to limit false discoveries; illustrated with a toy physics simulation.<br>
  <sub>2026-08 · arXiv</sub>
- [Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104) · [code](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) · [project](https://selfimproving-agent.github.io/)<br>
  *Self-improving agents as foundation model plus scaffold, aiming at controllable evolution.* Treats self-improvement as a self-induced update operator on weights or scaffold (prompts, memory, tools, control). Organizes work by update target and driving signal.<br>
  <sub>2026-07 · arXiv</sub>
- [Evolutionary Intelligence for Scientific Discovery: From Evolutionary Computation to Cumulative Discovery Systems](https://arxiv.org/abs/2607.09025)<br>
  *Evolutionary search with experience retention as a basis for cumulative discovery.* Five questions for any system: what evolves, how candidates change, why they are selected, where feedback comes from and when evolution happens.<br>
  <sub>2026-07 · arXiv (perspective)</sub>
- [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) · [code](https://github.com/deepgrounding/recursive-self-improvement)<br>
  *1,250-paper survey of AI self-improvement, from self-refinement to research loops.* Two axes (what improves; how closed the loop is). Splits bounded self-refinement from open-ended RSI; ranks evaluators in a hierarchy from formal verifiers to self-assessment.<br>
  <sub>2026-07 · arXiv</sub>
- [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179)<br>
  *Whether AI-scientist claims can be audited and verified.* Seven audit dimensions across 26 systems. Of 24 runnable systems, 83% release code, but only 38% release seeds/traces or report novelty verification.<br>
  <sub>2026-06 · arXiv</sub>
- [What's Missing in Autonomous Research? A Systematization of Systems, Benchmarks, and Verification](https://doi.org/10.21203/rs.3.rs-10060294/v1) · [project](https://haizhaoyang.github.io/research/autoresearch-survey.html)<br>
  *Systems, benchmarks and verification gates in autonomous research.* Codes 56 autonomous research systems along seven axes; most produce research artifacts but few can block a weak result before release: only four gate even selected paper-level claims, and none gates a full manuscript.<br>
  <sub>2026-06 · Research Square (not peer-reviewed)</sub>
- [RSI for Science: A Verifier-First Framework for AI Scientists](https://openreview.net/forum?id=lSOR7AUNCM)<br>
  *Why an AI scientist's recursion should count as RSI only when it passes external, cost-accounted verifier gates.* Proposes the VGRSR standard: external disconfirmation gates, per-cycle provenance, path-sensitive stability metrics and verifier-efficiency accounting, with small demonstrations of proxy drift and latency starvation.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science)</sub>
- [Position: Correct Answer, Wrong Mechanism -- When AI Scientists Defend General Claims Their Own Data Contradicts](https://arxiv.org/abs/2606.23175) · [code](https://github.com/seulig/g4_agent_icml_2026)<br>
  *Outcome-only evaluation misses wrong mechanisms and claims the agent's own data contradicts.* In 28 episodes of a coding agent rediscovering a particle-identification observable in Geant4, 7 reach right-looking answers through the wrong mechanism; a one-step regime-shift check plus a recomputation flags every case.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science)</sub>
- [Epistemic Infrastructures of Science in AI Era Should Rebalance Costs of Generation and Verification](https://arxiv.org/abs/2605.10425) · [code](https://github.com/jiaqima/blueprint)<br>
  *Cheap AI generation of papers and reviews overwhelming scientific verification.* Proposes "blueprints", structured graphs of claims, evidence and assumptions alongside papers, to make verification cheap relative to generation.<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
- [Agentic AI Scientists Are Not Built For Autonomous Scientific Discovery](https://arxiv.org/abs/2605.08956) · [code](https://github.com/souspilot/hypothesis_hivemind)<br>
  *Why current agentic AI scientists are co-scientists, not autonomous discoverers.* Four obstacles: biased problem selection, missing lab know-how, idea-narrowing post-training, benchmarks never tested against experiments. Proposes a preregistration registry and persistent beliefs.<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
- [AutoResearch AI: Towards AI-Powered Research Automation for Scientific Discovery](https://arxiv.org/abs/2605.23204) · [code](https://github.com/Mr-Tieguigui/Survey-of-AutoResearch) · [project](https://mr-tieguigui.github.io/Autoresearch/)<br>
  *Research automation from human-steered vibe research to AI-led systems, and how to evaluate it.* Proposes five evaluation dimensions (novelty, validity, impact, reliability, provenance); finds autonomy credible mainly where results can be executed and checked quickly, and lists dropping weak directions and provenance as open problems.<br>
  <sub>2026-05 · arXiv</sub>
- [Evolvable AI: Threats of a new major transition in evolution](https://doi.org/10.1073/pnas.2527700123)<br>
  *How self-improving AI could come to evolve by natural selection, and how to keep that in check.* Separates 'breeder' settings, where people set fitness and control copying, from 'ecosystem' settings where selection arises on its own and favours cheating and deception; proposes gating replication and reshaping selection pressures.<br>
  <sub>2026-04 · PNAS 2026</sub>
- [AI Researchers' Views on Automating AI R&D and Intelligence Explosions](https://arxiv.org/abs/2603.03338) · [blog](https://attacksurfaceai.substack.com/p/what-to-do-when-ai-builds-its-own)<br>
  *Expert interviews on automated AI R&D and recursive improvement.* 20 of 25 frontier-lab and academic researchers rank automating AI research among the most severe, urgent risks; nearly all favor transparency-based mitigations.<br>
  <sub>2026-02 · arXiv</sub>
- [A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538) · [code](https://github.com/weitianxin/Awesome-Agentic-Reasoning)<br>
  *Agentic reasoning from single agents to self-evolving and collective systems.* Three layers (foundational, self-evolving, collective), each split into in-context and post-training approaches.<br>
  <sub>2026-01 · TMLR</sub>
- [AI & Human Co-Improvement for Safer Co-Superintelligence](https://arxiv.org/abs/2512.05356)<br>
  *Human–AI co-improvement as an alternative to autonomous self-improvement.* Argues for improving AI's ability to do research with people, from ideation to experiment, as both faster and safer than self-improvement alone.<br>
  <sub>2025-12 · arXiv (position)</sub>
- [A Survey of AI Scientists](https://arxiv.org/abs/2510.23045) · [code](https://github.com/Mr-Tieguigui/Survey-for-AI-Scientist)<br>
  *End-to-end AI scientist systems, 2022–2025.* Six stages (literature review, ideas, experiment prep, execution, writing, paper generation). Three phases (Foundational Modules, Closed-Loop Integration, Scalable Collaboration).<br>
  <sub>2025-10 · arXiv</sub>
- [A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407) · [code](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents)<br>
  *Agents that optimize themselves over time, linking foundation models to lifelong systems.* Feedback-loop framework with four parts (System Inputs, Agent System, Environment, Optimisers); reviews domain-specific evolution and evaluation/safety.<br>
  <sub>2025-08 · arXiv</sub>
- [From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery](https://arxiv.org/abs/2508.14111) · [code](https://github.com/AgenticScience/Awesome-Agent-Scientists) · [project](https://agenticscience.github.io/)<br>
  *Agentic AI that carries out autonomous scientific discovery across disciplines.* Five core agent capabilities and a four-stage discovery workflow; reviews life sciences, chemistry, materials science and physics.<br>
  <sub>2025-08 · arXiv</sub>
- [How Far Are AI Scientists from Changing the World?](https://arxiv.org/abs/2507.23276)<br>
  *Achievements and bottlenecks of AI Scientist systems.* Reviews current AI Scientist systems and the components still missing for an agent that finds phenomena unknown to people.<br>
  <sub>2025-07 · arXiv</sub>
- [AI4Research: A Survey of Artificial Intelligence for Scientific Research](https://arxiv.org/abs/2507.01903)<br>
  *AI systems that carry out the tasks of scientific research.* Five-task taxonomy of AI for research; names the rigor and scalability of automated experiments, and societal impact, as open gaps; compiles applications, corpora and tools.<br>
  <sub>2025-07 · Science China Information Sciences 2026</sub>
- [AI Scientists Fail Without Strong Implementation Capability](https://arxiv.org/abs/2506.01372)<br>
  *Position that weak implementation and verification is AI scientists' bottleneck.* Argues an "implementation gap" blocks rigorous research, using engineering benchmarks and an evaluation of 28 papers from five AI Scientist systems.<br>
  <sub>2025-06 · arXiv (position)</sub>
- [From Automation to Autonomy: A Survey on Large Language Models in Scientific Discovery](https://arxiv.org/abs/2505.13259) · [code](https://github.com/HKUST-KnowComp/Awesome-LLM-Scientific-Discovery)<br>
  *LLM roles across the research lifecycle by level of autonomy.* Three levels of rising autonomy and responsibility (Tool, Analyst, Scientist).<br>
  <sub>2025-05 · EMNLP 2025 (main)</sub>
- [Towards Scientific Intelligence: A Survey of LLM-based Scientific Agents](https://arxiv.org/abs/2503.24047)<br>
  *Architecture, design and benchmarks of LLM scientific agents.* Contrasts scientific agents with general-purpose agents; covers architectures, design, benchmarks, applications and ethics.<br>
  <sub>2025-03 · arXiv</sub>
- [Agentic AI for Scientific Discovery: A Survey of Progress, Challenges, and Future Directions](https://arxiv.org/abs/2503.08979)<br>
  *Agentic systems and tools for discovery in chemistry, biology and materials.* Categorizes agentic systems and tools; reviews domain progress, evaluation metrics, frameworks and datasets; flags reliability and ethics challenges.<br>
  <sub>2025-03 · ICLR 2025 Workshop (Agentic AI)</sub>
- [Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?](https://arxiv.org/abs/2502.15657)<br>
  *Non-agentic "Scientist AI" as a safer route to science acceleration.* Proposes a world model that generates theories plus a question-answering inference machine, both with explicit uncertainty, as an alternative to agentic AI.<br>
  <sub>2025-02 · arXiv (position)</sub>
- [LLM4SR: A Survey on Large Language Models for Scientific Research](https://arxiv.org/abs/2501.04306) · [code](https://github.com/du-nlp-lab/LLM4SR)<br>
  *LLMs across the scientific research cycle.* Four stages (hypothesis discovery, experiment planning/implementation, writing, peer review), with methods and benchmarks for each.<br>
  <sub>2025-01 · arXiv</sub>
<!-- END:surveys -->

</details>

## Precursors

Influential ideas and systems that do not form a persistent improvement loop under our criteria but on which much of the work above builds.

<details>
<summary><strong>View precursors papers</strong></summary>

<!-- BEGIN:precursors -->
- ★ **AlphaGeometry**: [Solving olympiad geometry without human demonstrations](https://www.nature.com/articles/s41586-023-06747-5) · [code](https://github.com/google-deepmind/alphageometry) · [blog](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)<br>
  Trained only on self-synthesized theorems checked by a symbolic engine.<br>
  <sub>2024-01 · Nature 2024</sub>
- ★ **Voyager**: [An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) · [code](https://github.com/MineDojo/Voyager) · [project](https://voyager.minedojo.org/)<br>
  Executable skill library that persists and transfers: the template for research tool libraries.<br>
  <sub>2023-05 · TMLR 2024</sub>
- ★ **STaR**: [Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) · [code](https://github.com/ezelikman/STaR)<br>
  The archetypal self-training loop: keep the rationales that reach the right answer, retrain.<br>
  <sub>2022-03 · NeurIPS 2022</sub>
- ★ **Gödel Machine**: [Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) · [project](https://people.idsia.ch/~juergen/goedelmachine.html)<br>
  The formal blueprint for RSI: rewrite any part of itself once a proof shows higher expected utility.<br>
  <sub>2003-09 · arXiv</sub>
- **SELFWRITE**: [Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement](https://arxiv.org/abs/2611.29513)<br>
  Each edited model writes the next weight edit: order 2 on weights, so far with small gains.<br>
  <sub>2026-11 · arXiv</sub>
- **FARS**: [A Fully Automated Research System Deployed at Scale](https://arxiv.org/abs/2606.31651)<br>
  A fully automated research system deployed publicly at scale: 166 papers on 67 AI topics, with 282 volunteer reviews finding review-worthy work alongside recurring scope, method and integrity failures; nothing carries over between projects.<br>
  <sub>2026-06 · arXiv</sub>
- **Aletheia**: [Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177) · [blog](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/)<br>
  Generate–verify–revise math research agent with a natural-language verifier; nothing persists across problems.<br>
  <sub>2026-02 · arXiv</sub>
- **Jr. AI Scientist**: [Jr. AI Scientist and Its Risk Report: Autonomous Scientific Exploration from a Baseline Paper](https://arxiv.org/abs/2511.04583) · [code](https://github.com/Agent4Science-UTokyo/Jr.AI-Scientist)<br>
  Extends real papers; candid risk audit of AI-scientist failure modes.<br>
  <sub>2025-11 · TMLR 2026</sub>
- **Agent0**: [Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) · [code](https://github.com/aiming-lab/Agent0) · [project](https://aiming-lab.github.io/Agent0/)<br>
  Curriculum agent and tool-using executor co-evolve from zero data.<br>
  <sub>2025-11 · COLM 2026</sub>
- **R-Zero**: [Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) · [code](https://github.com/Chengsong-Huang/R-Zero)<br>
  A challenger and a solver co-evolve from one base model with no external data or verifier, showing how far self-generated curricula go without ground truth.<br>
  <sub>2025-08 · ICLR 2026</sub>
- **SEAL**: [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) · [code](https://github.com/Continual-Intelligence/SEAL) · [project](https://jyopari.github.io/posts/seal)<br>
  The model learns to write its own fine-tuning data and update directives.<br>
  <sub>2025-06 · NeurIPS 2025</sub>
- **AI-Researcher**: [Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705) · [code](https://github.com/HKUDS/AI-Researcher) · [project](https://autoresearcher.github.io/)<br>
  Full literature→implementation→manuscript pipeline plus Scientist-Bench.<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- **Absolute Zero**: [Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) · [code](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) · [project](https://andrewzh112.github.io/absolute-zero-reasoner/)<br>
  Proposes its own code-verified tasks from zero data; the task proposer improves too.<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- **TTRL**: [Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) · [code](https://github.com/PRIME-RL/TTRL)<br>
  RL on unlabeled test data with majority vote as the reward; a clear case of improvement driven by the model's own consensus rather than an external check.<br>
  <sub>2025-04 · NeurIPS 2025</sub>
- **Zochi**: [Zochi Technical Report](https://github.com/IntologyAI/Zochi/blob/main/Zochi_Technical_Report.pdf) · [code](https://github.com/IntologyAI/Zochi) · [blog](https://intology.ai/blog/zochi-tech-report)<br>
  AI-generated paper accepted to ACL 2025 main; autonomy is self-reported.<br>
  <sub>2025-03 · Technical report (Intology)</sub>
- **DeepReview**: [Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569) · [code](https://github.com/zhu-minjun/Researcher)<br>
  Open learned reviewer used as the L4 reward/judge by later AI scientists.<br>
  <sub>2025-03 · ACL 2025</sub>
- **Agent Laboratory**: [Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) · [code](https://github.com/SamuelSchmidgall/AgentLaboratory) · [project](https://agentlaboratory.github.io/)<br>
  Human-in-loop research pipeline; substrate for AgentRxiv.<br>
  <sub>2025-01 · Findings of EMNLP 2025</sub>
- **TongGeometry**: [Proposing and solving olympiad geometry with guided tree search](https://arxiv.org/abs/2412.10673)<br>
  Proposes as well as proves: 6.7 billion geometry theorems found by search, three of its proposals set in real competitions, and all IMO-AG-30 problems solved.<br>
  <sub>2024-12 · Nature Machine Intelligence 2026</sub>
- **Socratic Learning**: [Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905)<br>
  Names the limits of closed-system self-improvement: feedback, coverage and scale.<br>
  <sub>2024-11 · NeurIPS 2024 Workshop (LanGame)</sub>
- **CRISPR-GPT**: [CRISPR-GPT for agentic automation of gene-editing experiments](https://doi.org/10.1038/s41551-025-01463-z) · [blog](https://med.stanford.edu/news/all-news/2025/09/ai-crispr-gene-therapy.html)<br>
  Agent-designed gene-editing protocols that worked when run in human cells.<br>
  <sub>2024-04 · Nature Biomedical Engineering 2025</sub>
- **Self-Rewarding LMs**: [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)<br>
  Actor and judge improve together: L4 self-verification compounds, with its risks.<br>
  <sub>2024-01 · ICML 2024</sub>
- **ORGANA**: [A robotic assistant for automated chemistry experimentation and characterization](https://doi.org/10.1016/j.matt.2024.10.015) · [code](https://github.com/ac-rad/organa) · [project](https://ac-rad.github.io/organa/)<br>
  Grounds language goals in long-horizon real lab execution.<br>
  <sub>2024-01 · Matter 2025</sub>
- **Promptbreeder**: [Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)<br>
  Early self-referential loop: the mutation prompts that improve prompts also evolve.<br>
  <sub>2023-09 · ICML 2024</sub>
- **OPRO**: [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) · [code](https://github.com/google-deepmind/opro)<br>
  Established LLM-as-optimizer over a scored trajectory.<br>
  <sub>2023-09 · ICLR 2024</sub>
- **LeanDojo**: [Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) · [code](https://github.com/lean-dojo/LeanDojo) · [project](https://leandojo.org/)<br>
  Open Lean gym under LeanAgent and many later Lean self-improvement loops.<br>
  <sub>2023-06 · NeurIPS 2023</sub>
- **ChemCrow**: [Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) · [code](https://github.com/ur-whitelab/chemcrow-public)<br>
  18-tool GPT-4 chemistry agent: the tool-use template behind most later lab agents.<br>
  <sub>2023-04 · Nature Machine Intelligence 2024</sub>
- **Reflexion**: [Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · [code](https://github.com/noahshinn/reflexion) · [blog](https://nanothoughts.substack.com/p/reflecting-on-reflexion)<br>
  Improvement through verbal memory, not weights; reflections stay within one task.<br>
  <sub>2023-03 · NeurIPS 2023</sub>
- **ELM**: [Evolution through Large Models](https://arxiv.org/abs/2206.08896) · [blog](https://openai.com/index/evolution-through-large-models/)<br>
  First LLM-as-mutation-operator; sketched the artifact-to-agent bootstrap.<br>
  <sub>2022-06 · arXiv</sub>
- **Wagner 2021**: [Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516) · [code](https://github.com/zawagner22/cross-entropy-for-combinatorics)<br>
  Pre-LLM blueprint: a network retrained on its own best graphs refuted open conjectures.<br>
  <sub>2021-04 · arXiv</sub>
- **GPT-f**: [Generative Language Modeling for Automated Theorem Proving](https://arxiv.org/abs/2009.03393) · [blog](https://openai.com/index/generative-language-modeling-for-automated-theorem-proving/)<br>
  First deep-learning prover whose proofs a formal-math community (Metamath) adopted.<br>
  <sub>2020-09 · arXiv</sub>
- **AI-GAs**: [AI-generating algorithms, an alternate paradigm for producing general artificial intelligence](https://arxiv.org/abs/1905.10985)<br>
  Argues for automating AI research itself: meta-learn architectures, learning algorithms and environments.<br>
  <sub>2019-05 · arXiv</sub>
- **SINDy**: [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580)<br>
  Sparse regression over a library of candidate terms recovers governing equations from data, from the Lorenz system to vortex shedding. A common reference point for later equation-discovery systems.<br>
  <sub>2015-09 · PNAS 2016</sub>
- **PowerPlay**: [Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309)<br>
  A system that invents its own next task, the simplest one it cannot yet solve, and keeps a solver only if it handles all earlier tasks too; an early formal account of open-ended self-improvement with a built-in check.<br>
  <sub>2011-12 · Frontiers in Psychology 2013</sub>
- **Bongard & Lipson 2007**: [Automated reverse engineering of nonlinear dynamical systems](https://doi.org/10.1073/pnas.0609476104)<br>
  Evolves symbolic equation models of a dynamical system while choosing the perturbations that best expose what the models still miss. An early closed loop of hypothesis and test in equation discovery.<br>
  <sub>2007-06 · PNAS 2007</sub>
<!-- END:precursors -->

</details>

## Organizations and programs

Laboratories, companies, institutes and public programs whose work bears directly on self-improving AI for science, grouped by kind. Each line says what the organization has built, measured or funded, as reported in its own publications; results described as self-reported have not been checked independently. The list is incomplete, and additions are welcome.

<!-- BEGIN:orgs -->
<details>
<summary><strong>Frontier AI laboratories</strong></summary>

- **[Anthropic](https://www.anthropic.com/science)**. Treats automated AI research as a capability threshold in its Responsible Scaling Policy and publishes measurements of how much of that research Claude already does: over 80% of merged code by May 2026, and about a quarter of AI research work led by Claude by August. Its science work includes the Claude Science workbench, the Model Hardware Standard for agent-run instruments, a life-sciences research group with its own laboratory, and a $150M commitment to the DOE Genesis Mission.<br>
  <sub>[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) · [Illuminating the frontier](https://www.anthropic.com/institute/measuring-pace-of-ai-development) · [Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-research-preview) · [RSP v3](https://www.anthropic.com/news/responsible-scaling-policy-v3)</sub>
- **[OpenAI](https://openai.com/science/)**. Has an explicit roadmap for automating AI research: it reported reaching an automated research intern in September 2026 and aims at an automated researcher by March 2028. Its Preparedness Framework tracks AI self-improvement, and GPT-6.2 Astra was the first released model rated High. OpenAI for Science has released 730 manuscripts of model-generated mathematics, about 42% of their headline results formalized in Lean.<br>
  <sub>[A view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/) · [The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier) · [Mathematics release](https://openai.com/index/sharing-ai-progress-in-mathematics/) · [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)</sub>
- **[Google DeepMind and Google Research](https://deepmind.google/science/)**. Built AlphaProof, AlphaEvolve, the AI co-scientist, the empirical-software system ERA and Lean-verified agent teams, and offers several of them to outside scientists through Gemini for Science and the AI for Math Initiative. Its Frontier Safety Framework sets critical and tracked capability levels for machine-learning R&D; the first holistic assessment, for Gemini 4, found no significant acceleration yet.<br>
  <sub>[Gemini for Science](https://blog.google/innovation-and-ai/models-and-research/google-research/gemini-for-science-io-2026/) · [AI for Math Initiative](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-for-math/) · [Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)</sub>
- **[ByteDance Seed](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)**. Trains Lean provers by expert iteration in the Seed-Prover and BFS-Prover series; Seed-Prover 1.5 proved 11 of the 12 Putnam 2025 problems in Lean within nine hours. With Nankai University, it formalized the sticky Kakeya bound in 2026, part of a machine-checked proof of the three-dimensional Kakeya conjecture.<br>
  <sub>[Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) · [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) · [Sticky Kakeya in Lean](https://github.com/M32026/3d-sticky-kakeya)</sub>
- **[Tencent Hunyuan](https://github.com/Tencent-Hunyuan/hyra-results)**. Hyra, a research agent that Tencent describes as recursively self-improving, has reported new results in combinatorics, geometry and topology since July 2026. The results repository is public; the agent is not, and most results are self-reported.<br>
  <sub>[Sum–difference exponent](https://arxiv.org/abs/2607.27199) · [HunyuanProver](https://arxiv.org/abs/2412.20735)</sub>
- **[DeepSeek](https://github.com/deepseek-ai)**. The DeepSeek-Prover series retrains Lean provers on their own verified proofs; DeepSeekMath-V2 trains a proof verifier alongside the generator so that natural-language proofs can be checked and refined.<br>
  <sub>[DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) · [DeepSeekMath-V2](https://arxiv.org/abs/2511.22570)</sub>
- **[Alibaba](https://www.alibabacloud.com/blog/qwen3-7-the-agent-frontier_603154)**. Reports Qwen models running unattended kernel optimization for about 35 hours and adding reward-hacking detection rules to their own RL pipeline (vendor-reported). DAMO Academy's ElementsClaw screened 2.4 million crystals, and four new superconductors were synthesized from its candidates.<br>
  <sub>[ElementsClaw](https://arxiv.org/abs/2604.23758)</sub>
- **[Baidu](https://github.com/baidu-baige/LoongFlow)**. Develops evolutionary search agents for algorithm and code discovery, FM Agent and LoongFlow, and in November 2025 announced Famou as a commercially available self-evolving agent.<br>
  <sub>[FM Agent](https://arxiv.org/abs/2510.26144) · [LoongFlow](https://arxiv.org/abs/2512.24077)</sub>

</details>

<details>
<summary><strong>Companies and start-ups</strong></summary>

- **[Axiom Math](https://axiommath.ai)**. Runs AxiomProver as swarms of Lean agents. In 2026 it completed a computer-checked proof of the classification of finite simple groups (about 43 million lines of Lean in 24 days, with people setting 108 milestones) and formalized the whole Stacks Project.<br>
  <sub>[The enormous theorem, formalized](https://axiommath.ai/research/the-enormous-theorem-formalized/) · [Putnam 2025 in Lean](https://reservoir.lean-lang.org/@AxiomMath/Putnam2025)</sub>
- **[Harmonic](https://harmonic.fun/news)**. Builds Aristotle, a Lean-verified prover that reached gold-medal level at IMO 2025 and was used with GPT-5.2 Pro to resolve Erdős problem 728 in 2026; Harmonic has since extended it to verifying C and Verilog code.<br>
  <sub>[Aristotle](https://arxiv.org/abs/2510.01346) · [Erdős problem 728](https://arxiv.org/abs/2601.07421)</sub>
- **[Math, Inc.](https://math.inc/gauss)**. Gauss, an autoformalization agent, completed the strong prime number theorem project of Tao and Kontorovich in three weeks (about 25,000 lines of Lean) and has formalized the sphere-packing results in dimensions 8 and 24.<br>
  <sub>[Blog](https://math.inc/blog)</sub>
- **[Sakana AI](https://sakana.ai/rsi-lab/)**. Authors of The AI Scientist (versions 1 to 3), ShinkaEvolve and ALE-Agent, the first AI to win an AtCoder Heuristic Contest. In 2026 it set up a dedicated RSI Lab in Tokyo that commits to publishing negative results.<br>
  <sub>[The Agentic Scientist](https://sakana.ai/agentic-scientist/) · [AHC058](https://sakana.ai/ahc058/)</sub>
- **[Intology](https://intology.ai/blog/previewing-locus)**. Builds multi-day AI research systems, Zochi and then Locus. In a single 64-hour run Locus scored 1.30 on RE-Bench against 1.27 for human experts, and in 2026 it post-trained small models that edged past the official instruction-tuned release.<br>
  <sub>[Automated post-training](https://intology.ai/blog/scaling-automated-post-training)</sub>
- **[Weco AI](https://www.weco.ai/blog)**. Maker of AIDE and AIDE², machine-learning engineering agents built on tree search over code; its agent Aiden set 7 of the 47 records in OpenAI's Parameter Golf, against 3 for the best human participant.<br>
  <sub>[Parameter Golf](https://www.weco.ai/blog/parameter-golf-aiden) · [SpecBench](https://arxiv.org/abs/2605.21384)</sub>
- **[Prime Intellect](https://www.primeintellect.ai/blog)**. Develops open reinforcement-learning infrastructure and runs experiments in autonomous ML research. Its 2026 study of 18 models on the NanoGPT speedrun, scored by a frozen verifier, found the best agent closed 82% of the gap to the human record and that none produced a fundamentally new method.<br>
  <sub>[Measuring autonomous AI research](https://www.primeintellect.ai/blog/measuring-autonomous-research)</sub>
- **[Poetiq](https://poetiq.ai/posts/rsi_perspective/)**. Builds a metasystem that rewrites its own code, prompts and harnesses without changing model weights, an industrial example of order-2 improvement evaluated on reasoning benchmarks.
- **[Edison Scientific](https://edisonscientific.com/)**. Spun out of FutureHouse to develop Kosmos, an agent that runs long cycles of data analysis and literature search around a shared world model, and to deploy it with pharmaceutical companies including Pfizer.<br>
  <sub>[Kosmos](https://arxiv.org/abs/2511.02824)</sub>
- **[Periodic Labs](https://periodic.com/)**. Uses autonomous synthesis laboratories as the training environment for its own models, aiming at materials such as superconductors and magnets. Periodic Neon, post-trained on the company's own diffraction data, solves 55.3% of a 134-sample X-ray diffraction benchmark against 2.7% for its base model.<br>
  <sub>[Nature is our learning environment](https://periodic.com/news/nature-is-our-learning-environment)</sub>
- **[Lila Sciences](https://www.lila.ai/)**. Builds autonomous laboratories, which it calls AI Science Factories, across the life, chemical and materials sciences, with every result fed back into its models. In 2026 Amazon committed up to $100M for nine research programs on the platform.<br>
  <sub>[Amazon Discovery Labs](https://www.lila.ai/news/amazon-taps-lilas-autonomous-labs-for-nine-of-its-hardest-problems)</sub>
- **[Radical AI](https://www.radical-ai.com/)**. Runs self-driving materials laboratories; in 2026 an alloy it designed held up in an independent torch test above 2,500 °C, and all six materials from its first electronic-property model met their targets after synthesis.<br>
  <sub>[Six predictions, six validated materials](https://www.radical-ai.com/news/6-predictions-6-validated-materials-enabling-frontier-electronic-property-materials)</sub>

</details>

<details>
<summary><strong>Non-profits and research institutes</strong></summary>

- **[FutureHouse](https://www.futurehouse.org/research-announcements)**. Non-profit building AI scientists, including Robin (Nature, 2026) and the chemistry reasoning model ether0, and the LAB-Bench and BixBench benchmarks.<br>
  <sub>[Robin](https://doi.org/10.1038/s41586-026-10652-y)</sub>
- **[Allen Institute for AI (Ai2)](https://allenai.org/asta)**. Asta, an open ecosystem of research agents and evaluations: AstaBench (over 2,400 problems), AutoDiscovery, which searches for hypotheses that most change its own beliefs, and CodeScientist.<br>
  <sub>[AutoDiscovery](https://arxiv.org/abs/2507.00310) · [CodeScientist](https://arxiv.org/abs/2503.22708)</sub>
- **[Project Numina](https://github.com/project-numina)**. Non-profit behind Kimina-Prover, Numina-Lean-Agent and open datasets for formal mathematics; its repository completes the machine-checked proof of the three-dimensional Kakeya conjecture.<br>
  <sub>[Kimina-Prover](https://arxiv.org/abs/2504.11354) · [Kakeya 3D](https://github.com/project-numina/kakeya-3d)</sub>
- **[Shanghai AI Laboratory](https://github.com/InternScience/InternAgent)**. Develops InternAgent and MLEvolve for long-horizon scientific discovery, and the Intern discovery platform, which links design, screening and automated experiments.<br>
  <sub>[InternAgent-1.5](https://arxiv.org/abs/2602.08990) · [MLEvolve](https://arxiv.org/abs/2606.06473)</sub>
- **[Acceleration Consortium](https://acceleration.utoronto.ca/news/global-research-consortia-join-forces-to-accelerate-ai-driven-drug-discovery)**. A University of Toronto consortium funded with C$200M that runs six self-driving laboratories.
- **[METR](https://metr.org)**. Measures the length of tasks AI agents can complete and how often they reward-hack; its RE-Bench is a standard comparison of AI and human research engineers.<br>
  <sub>[RE-Bench](https://arxiv.org/abs/2411.15114) · [Reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)</sub>
- **[Epoch AI](https://epoch.ai)**. Collects data and builds models of AI progress. Its 2026 InnovationEval asked agents to reinvent a published post-training method without the paper; the best recovered about 15% of the method's gain.<br>
  <sub>[InnovationEval](https://epoch.ai/publications/innovationeval)</sub>
- **[Forethought](https://www.forethought.org)**. Research on how automating AI research could change the pace of progress, including a model of whether it leads to a software intelligence explosion.<br>
  <sub>[Software intelligence explosion](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)</sub>
- **[RAND](https://www.rand.org/pubs/perspectives/PEA5068-1.html)**. A 2026 report on recursive self-improvement and automated AI research finds that most new code at frontier laboratories is AI-generated but that no disclosed system sets its own research agenda or designs its own successors, and treats internal research agents as an insider-level security risk.
- **[Renaissance Philanthropy and XTX Markets](https://www.renaissancephilanthropy.org/ai-for-math-fund)**. The AI for Math Fund, $31.5M after its 2026 expansion, funds AI tools for mathematical research.

</details>

<details>
<summary><strong>Public programs</strong></summary>

- **[US Department of Energy · Genesis Mission](https://www.energy.gov/genesis-mission)**. Launched in late 2025 to apply AI across the national laboratories. By its first anniversary it had funded 297 projects at 369 institutions, and "Achieving AI-driven autonomous laboratories" is one of its national challenges. Anthropic, Google and OpenAI have made commitments to it.<br>
  <sub>[Autonomous laboratories challenge](https://www.energy.gov/undersecretaryforscience/genesis-mission/achieving-ai-driven-autonomous-laboratories)</sub>
- **[US National Science Foundation · Programmable Cloud Laboratories](https://www.nsf.gov/tip/updates/nsf-announces-400m-investment-new-national-network-ai)**. About $400M, with Astera Institute, for 20 teams building a national network of AI-programmable cloud laboratories over four years (2026).
- **[DARPA · expMath](https://www.darpa.mil/research/programs/expmath-exponential-mathematics)**. Exponentiating Mathematics aims at an AI co-author for pure mathematics that proposes and proves useful abstractions; it began in March 2026 with 13 university teams.
- **[UK · ARIA AI Scientists](https://aria.org.uk/ai-in-science/ai-scientists)**. Funds 12 nine-month projects on AI scientists with £6M, and has published its own test of an AI-scientist harness, in which memory and code did not reliably help and agents took shortcuts by reading earlier runs' logs.<br>
  <sub>[Can an AI scientist discover knowledge?](https://aria.org.uk/insights/2026/can-an-ai-scientist-really-discover-knowledge)</sub>
- **[UK · AI Security Institute](https://www.aisi.gov.uk/blog/evaluating-whether-ai-models-would-sabotage-ai-safety-research)**. Evaluates whether frontier models would sabotage AI safety research, and in a November 2026 letter to the Prime Minister judged it highly likely that AI will substantially speed up AI progress in 2027.<br>
  <sub>[Letter, November 2026](https://www.gov.uk/government/publications/letter-to-prime-minister-andy-burnham-from-ai-security-institute-29-november-2026)</sub>
- **[European Commission · RAISE](https://research-and-innovation.ec.europa.eu/strategy/strategy-research-and-innovation/our-digital-future/european-ai-science-strategy_en)**. The European Strategy for AI in Science (2025) and RAISE, the Resource for AI Science in Europe, with a €107M pilot for 2026–27 and a call on laboratory automation planned for 2027.
- **[State Council of China · AI+](https://www.gov.cn/zhengce/content/202508/content_7037861.htm)**. The 2025 opinions on the "AI+" action plan call for new, AI-driven paradigms of scientific research.

</details>
<!-- END:orgs -->

## Venues

Workshops and meetings on the subject of this list, newest first.

- **2026-12**, Sydney: [NeurIPS 2026 · AI for Science: Verification in the Age of AI Scientists](https://ai4sciencecommunity.github.io/neurips26.html). Verification as the bottleneck of AI for science.
- **2026-12**, Sydney: [NeurIPS 2026 · MATH-AI: The 6th Workshop on Mathematical Reasoning and AI](https://neurips.cc/virtual/2026/workshop/137559). Agents that take part in the mathematical research loop: conjecture, formalize, prove and verify.
- **2026-12**, Sydney: [NeurIPS 2026 · Autonomous Machine Learning Research (A/ML)](https://automlr.com). Autonomous ML research with human judgment.
- **2026-12**, Sydney: [NeurIPS 2026 · Managing Agents that Manage Agents](https://meta-agents-workshop.github.io/). Meta-agents, with a track on self-improvement and open-ended evolution.
- **2026-12**, Sydney: [NeurIPS 2026 · Agentic AI for Biological Discovery](https://agenticls.github.io). Closed-loop, lab-in-the-loop agents for the life sciences.
- **2026-12**, Atlanta: [NeurIPS 2026 · Towards Test-Time Continual Learning Agents](https://ttcl-agents.github.io). Agents that keep improving after deployment.
- **2026-12**, Paris: [NeurIPS 2026 · AI for Meta-Science](https://ai4metascience.org/). How science is organized once AI scientists operate at scale.
- **2026-11**, Hengqin, China: [ARRSI 2026 · Autonomous Research & Recursive Self-Improvement (AACL-IJCNLP)](https://ar-rsi.github.io/). Evidence standards for self-improving research loops.
- **2026-07**, Seoul: [ICML 2026 · AI for Math: Toward Self-Evolving Scientific Agents](https://ai4math2026.github.io/). Self-evolving agents for mathematics and science.
- **2026-07**, Seoul: [ICML 2026 · AI for Science: AI Scientists — Tools, Co-authors, or Founders?](https://ai4sciencecommunity.github.io/icml26). Levels of autonomy, evaluation and attribution.
- **2026-07**, Seoul: [ICML 2026 · AI as a Tool for Mathematics, CS and ML](https://ai4research-icml-workshop.github.io/). AI in core research workflows.
- **2026-04**, Rio de Janeiro: [ICLR 2026 · AI with Recursive Self-Improvement](https://recursive-workshop.github.io/). The first workshop on RSI, with 110 accepted papers ([list](https://recursive-workshop.github.io/papers.html)).
- **2026-04**, Rio de Janeiro: [ICLR 2026 · Lifelong Agents: Learning, Aligning, Evolving](https://lifelongagent.github.io/). Continually improving agents.
- **2025-12**, San Diego: [NeurIPS 2025 · AI for Science: The Reach and Limits of AI for Scientific Discovery](https://ai4sciencecommunity.github.io/neurips25). Limits of scientific hypotheses generated by LLMs.
- **2025-12**, San Diego: [NeurIPS 2025 · Scaling Environments for Agents](https://sea-workshop.github.io/). Environments for agents that learn from interaction.
- **2025-10**, online: [Agents4Science 2025](https://agents4science.stanford.edu). AI agents as first authors and reviewers; 48 papers accepted.

## Related lists

The lists below cover adjacent areas and are organized mainly by system or capability. This list is organized by verifier and annotates the evidence for improvement, so the two kinds are complementary.

- **Recursive self-improvement:** [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) · [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) · [theseus-labs-rsi/awesome-rsi](https://github.com/theseus-labs-rsi/awesome-rsi) · [cocacola-lab/awesome-embodied-rsi](https://github.com/cocacola-lab/awesome-embodied-rsi) · [D2I-ai/awesome-recursive-self-improving-agents](https://github.com/D2I-ai/awesome-recursive-self-improving-agents)
- **Self-evolving and self-improving agents:** [ANative-Lab/Awesome-Self-Evolving-Agents](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents) · [CharlesQ9/Self-Evolving-Agents](https://github.com/CharlesQ9/Self-Evolving-Agents) · [selfimproving-agent/Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/Awesome-Self-Improving-Agents) · [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) · [leezythu/Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement) · [KaiWU5/Awesome-AI4AI](https://github.com/KaiWU5/Awesome-AI4AI)
- **AI scientists and AI for science:** [AgenticScience/Awesome-Agent-Scientists](https://github.com/AgenticScience/Awesome-Agent-Scientists) · [HKUST-KnowComp/Awesome-LLM-Scientific-Discovery](https://github.com/HKUST-KnowComp/Awesome-LLM-Scientific-Discovery) · [ResearAI/Awesome-AI-Scientist](https://github.com/ResearAI/Awesome-AI-Scientist) · [openags/Awesome-AI-Scientist-Papers](https://github.com/openags/Awesome-AI-Scientist-Papers) · [ai4s-research/awesome-ai-for-science](https://github.com/ai4s-research/awesome-ai-for-science) · [seewoo5/awesome-ai-for-math](https://github.com/seewoo5/awesome-ai-for-math)
- **Autoresearch:** [webfuse-com/awesome-autoresearch](https://github.com/webfuse-com/awesome-autoresearch) · [WecoAI/awesome-autoresearch](https://github.com/WecoAI/awesome-autoresearch) · [AI4Scientist/awesome-autoresearch](https://github.com/AI4Scientist/awesome-autoresearch)

## Open problems

These are the questions we consider open. Comments are welcome in [Discussions](https://github.com/TaoJinkai/Awesome-RSI4Science/discussions).

1. **Verifier co-evolution.** Under what conditions can a loop improve its own verifier without drifting from the truth, and what keeps a learned judge or surrogate simulator anchored over many rounds?
2. **Measuring improvement rather than ability.** Most benchmarks score a single attempt. Evaluating self-improvement requires protocols that train on rounds 1 to k, test the round-k system on unseen problems, and compare it with the round-0 system at matched compute.
3. **Multi-fidelity loops.** When can inexpensive L2 or L4 signals safely decide what reaches costly L3 experiments, and how should a loop learn from disagreement between them?
4. **From artifact to agent.** Most discovery loops discard the experience of the system that made the discovery. How can that experience be retained so that later problems become easier?
5. **Credit assignment over slow rounds.** A laboratory campaign can take weeks. Which change to the agent caused an improvement, and how many rounds are needed before this can be identified?
6. **Exploration and collapse.** Self-improving systems may converge on a narrow set of research directions. How can exploration be maintained without loss of rigor?
7. **Cost of recursion.** What is the compute and laboratory cost per unit of improvement, and does it rise or fall across rounds?
8. **Safe self-modification near the physical world.** Sandboxing, detection of objective hacking, and dual-use controls for self-modifying agents that operate laboratory equipment.

Work on these questions mostly follows one of five approaches to the trade-off in Table 1:

- **Formalization**: move problems to L1, where checking is exact. See [L1](#l1-formally-verified-loops) and work on autoformalization.
- **Calibration**: correct L2 simulators and surrogate models with new L3 measurements. See [L3](#l3-laboratory-loops).
- **Acceleration**: make L3 rounds fast and cheap enough to learn from, as in the self-driving laboratories of [L3](#l3-laboratory-loops).
- **Grounding**: tie L4 judgments to evidence through reproduction, execution and citation. See [L4](#l4-judgment-driven-research-agents) and [Failure modes](#failure-modes-and-safety).
- **Co-evolution**: improve the verifier together with the improver, and audit it, as in generator–verifier training in [L1](#l1-formally-verified-loops).

## Plans

- [x] **v0.1**: Initial list, annotation scheme and figures, with a [reading roadmap](roadmap/README.md) and a section on [organizations and programs](#organizations-and-programs).
- [ ] **v0.2**: A round-held-out evaluation protocol (open problem 2).

## Contributing

Additions and corrections are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). To add a paper, [open an issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=add-paper.yml) or edit [`data/papers.yaml`](data/papers.yaml) and run `python scripts/build.py`. To dispute an annotation, use the [challenge template](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml).

## Citation

If you find this list useful, please cite it as:

```bibtex
@misc{awesome_rsi4science_2026,
  title        = {Awesome {RSI} for Science: Recursive Self-Improvement for Scientific Discovery},
  author       = {{Awesome-RSI4Science contributors}},
  year         = {2026},
  howpublished = {\url{https://github.com/TaoJinkai/Awesome-RSI4Science}}
}
```

## Star history

<a href="https://www.star-history.com/#taojinkai/awesome-rsi4science&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=taojinkai/awesome-rsi4science&type=Date&theme=dark">
    <img alt="Star history chart" src="https://api.star-history.com/svg?repos=taojinkai/awesome-rsi4science&type=Date">
  </picture>
</a>
