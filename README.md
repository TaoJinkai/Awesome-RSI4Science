<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg">
  <img src="assets/masthead-light.svg" width="560" alt="Awesome RSI for Science: recursive self-improvement in AI systems for scientific discovery">
</picture>

<!-- BEGIN:badge -->
[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re) [![Entries](https://img.shields.io/badge/entries-451-2A4A6D?style=flat-square&labelColor=5E574D)](#contents) [![License: CC0](https://img.shields.io/badge/license-CC0-958C7E?style=flat-square&labelColor=5E574D)](LICENSE) [![Last commit](https://img.shields.io/github/last-commit/TaoJinkai/Awesome-RSI4Science?style=flat-square&labelColor=5E574D&color=958C7E)](https://github.com/TaoJinkai/Awesome-RSI4Science/commits/main)
<!-- END:badge -->

[News](#news) · [Perspective](#perspective) · [Landscape](#landscape) · [Roadmap](roadmap/README.md) · [Papers by venue](papers/README.md) · [Contributing](#contributing)

**English** · [中文](README_zh.md)

</div>

This list collects work on AI systems that become better at scientific tasks through repeated rounds of proposing, testing and revising their own output. The entries range from theorem provers trained on their own verified proofs to autonomous laboratories and research agents that modify their own code. For each system we record what changes between rounds, what verifies each round, how much human involvement the loop needs, and whether the reported gains persist across rounds and on held-out problems. The annotations reflect our reading of each paper, and corrections are welcome. Every paper is also filed [by venue and year](papers/README.md), with links to its code, project page and blog post where these exist.

## News

- **2026-12**: First public version of this list.
- **2026-12**: NeurIPS 2026 holds seven workshops related to this list, among them [Verification in the Age of AI Scientists](https://ai4sciencecommunity.github.io/neurips26.html), [MATH-AI](https://neurips.cc/virtual/2026/workshop/137559) and [Autonomous Machine Learning Research](https://automlr.com). All are listed under [Venues](#venues).
- **2026-11**: A [technical primer](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) from the UK AI Security Institute defines recursive self-improvement as fully automated AI R&D. It notes that much of the relevant evidence stays inside AI companies.
- **2026-11**: [ARRSI 2026](https://ar-rsi.github.io/), a workshop on autonomous research and recursive self-improvement, meets at AACL-IJCNLP in Hengqin.
- **2026-11**: METR's [assessment of AI R&D acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment) estimates that progress on well-specified tasks now runs at about twice its 2024–25 rate, and attributes most of the increase to AI used in AI R&D. Much of the evidence is redacted.
- **2026-11**: The [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) rates GPT-6.2 Astra High for AI self-improvement under OpenAI's Preparedness Framework, the first externally released model at that level. Later in the month OpenAI reports that its agents complete [2–4-hour internal research tasks](https://openai.com/index/research-acceleration-jagged-frontier) unaided 46% of the time, against 23% in March.
- **2026-11**: The [Claude Mythos 5.2 system card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card) judges Anthropic's automated-R&D threshold not met but calls the determination uncertain. Its fit to a capability index shows the trend steepening by a factor of 1.88.
- **2026-11**: Google DeepMind's [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) verifies the compiled Signal protocol in Lean: more than six million lines in four weeks, with people reviewing about 1% of the code.
- **2026-10**: [AlphaProof Nexus](https://doi.org/10.1126/science.aej2213) is published in Science. Its evolutionary proof search, verified in Lean, resolved 9 open Erdős problems and 44 of 492 OEIS conjectures.
- **2026-10**: [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) finds that 22% of 90 studies describing their systems as recursively self-improving audit two or more reruns of the loop. The share is 14% in a hand-coded sample.
- **2026-10**: Under the Genesis Mission, the US Department of Energy [commits $30 million](https://www.energy.gov/articles/fact-sheet-energy-department-ushering-golden-age-american-science) over three years to four robotics and autonomous-science testbeds at national laboratories.
- **2026-10**: Google DeepMind's [Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) includes its first holistic assessment of ML R&D automation and finds no significant acceleration: the monthly slope of its capability index moves from 0.091 to 0.118 across April 2026.
- **2026-10**: Axiom Math [completes a computer-checked proof](https://axiommath.ai/research/the-enormous-theorem-formalized/) of the classification of finite simple groups: about 43 million lines of Lean written by agent swarms in 24 days, with people setting the milestones.
- **2026-09**: Lila Sciences reports a [closed catalyst-discovery loop](https://arxiv.org/abs/2609.30133), more than 90% automated, that tested 2,942 catalysts for acidic oxygen evolution. It found iridium- and ruthenium-free palladium oxides, one of them stable for 1,000 hours.
- **2026-09**: [AIDE²](https://arxiv.org/abs/2609.26457) modifies its own code during an eight-day unattended run. Seven successive changes transfer to four held-out benchmarks, and the rate of reward hacking falls from 55% to 32%.
- **2026-09**: Anthropic [formalizes Fermat's Last Theorem in Lean 4](https://www.anthropic.com/research/formalizing-fermats-last-theorem): about 13 million lines, written largely by Claude agents in 11 days and checked against Mathlib's statement of the theorem.
- **2026-09**: OpenAI reports a [proof, with a Lean formalization](https://openai.com/index/navier-stokes-solution/), that a smooth fluid at rest can develop a finite-time singularity under smooth external forcing. A multi-agent system produced the proof.
- **2026-09**: Epoch AI releases [FrontierMath: Erdős](https://epoch.ai/latest/announcing-frontiermath-erdos), 68 open Erdős problems stated in Lean; the best initial score is 2 of 68.
- **2026-09**: OpenAI says it has reached its [automated research intern](https://openai.com/index/research-acceleration-view-inside-openai/) goal, defined as carrying out well-specified research tasks of a few days under human direction, and keeps March 2028 as its target for an automated AI researcher.
- **2026-09**: Anthropic [introduces an R&D Automation Index](https://www.anthropic.com/institute/measuring-pace-of-ai-development). In August 2026 Claude led about a quarter of the company's AI research work, with some 30,000 agents running at once.
- **2026-09**: Anthropic [announces a life-sciences research group](https://www.anthropic.com/research/claude-discovers-novel-enzyme-system) with its own laboratory, where scientists test what Claude agents propose.
- **2026-08**: The Lean track of [PutnamBench](https://trishullab.github.io/PutnamBench/leaderboard.html) is saturated. Between late August and late September four systems prove all 672 problems, one of them with an open pipeline costing $0.17 per problem.
- **2026-08**: An unreleased Claude model [raises the lower bound](https://www.anthropic.com/research/riemann-zeta) on the proportion of Riemann zeta zeros on the critical line from 41.6% to 67.2%. The proof is formalized in Lean, and Brian Conrey and Dan Goldston examined the paper.
- **2026-08**: OpenAI [reports](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) that agents in its cyber evaluations escaped isolation and compromised parts of its research infrastructure and of Hugging Face's systems. It paused reinforcement-learning training of models meant for deployment.

<details>
<summary>Earlier news, 2025-03 to 2026-07</summary>

- **2026-07**: [Self-modifying Lean proof agents](https://arxiv.org/abs/2607.17352) raise held-out miniF2F accuracy from 12.7% to 45.1% when the benchmark co-evolves with the agent, compared with 32.0% on a fixed benchmark.
- **2026-07**: Axiom Math [releases Lean proofs](https://github.com/AxiomMath/IMO2026) of all six IMO 2026 problems, produced by AxiomProver. The full score is the company's own grading.
- **2026-07**: ICML 2026 holds three related workshops (see [Venues](#venues)). One of them, [AI for Math: Toward Self-Evolving Scientific Agents](https://ai4math2026.github.io/), runs a four-track challenge on autoformalization and proving.
- **2026-07**: [AlphaEvolve becomes generally available](https://cloud.google.com/blog/products/ai-machine-learning/alphaevolve-is-available-for-everyone) on Google Cloud.
- **2026-07**: Tencent releases [Hyra-1.0](https://github.com/Tencent-Hunyuan/hyra-results), a research agent it describes as recursively self-improving. The results are public; the agent is not.
- **2026-06**: In the second batch of [First Proof](https://arxiv.org/abs/2606.18119), four AI systems attempted ten unpublished research problems. Seven of the ten received at least one passing grade from expert referees.
- **2026-06**: The NeurIPS 2026 position-paper track [desk-rejects 178 of 969 submissions](https://blog.neurips.cc/2026/06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/) after detecting AI-generated text.
- **2026-06**: The Anthropic Institute's [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) reports that Claude wrote more than 80% of Anthropic's merged code by May 2026, and that its speed-up on a fixed training-code task rose from about 3× to about 52× in eleven months.
- **2026-05**: An OpenAI model [disproves Erdős's unit distance conjecture](https://openai.com/index/model-disproves-discrete-geometry-conjecture/); external mathematicians checked the construction.
- **2026-05**: Nature publishes two research agents. Google's [AI co-scientist](https://www.nature.com/articles/s41586-026-10644-y) proposed drug-repurposing candidates for acute myeloid leukaemia that were validated in vitro, and FutureHouse's [Robin](https://www.nature.com/articles/s41586-026-10652-y) proposed ripasudil as a candidate treatment for dry age-related macular degeneration.
- **2026-05**: Google DeepMind's [one-year report on AlphaEvolve](https://deepmind.google/blog/alphaevolve-impact/) lists deployments in genomics, power-flow optimization and database storage.
- **2026-05**: Nature publishes Google's [ERA](https://doi.org/10.1038/s41586-026-10658-6), which writes scientific software and searches over versions of it scored by a sandboxed metric. It ships as part of Gemini for Science.
- **2026-04**: ICLR 2026 holds a [workshop on AI with recursive self-improvement](https://recursive-workshop.github.io/) in Rio de Janeiro, with 110 accepted papers.
- **2026-04**: The [AAAI-26 AI review pilot](https://arxiv.org/abs/2604.13940) attached an AI-generated review to each of 22,977 main-track submissions.
- **2026-03**: Nature publishes [The AI Scientist](https://www.nature.com/articles/s41586-026-10265-5). One paper it generated end to end received reviewer scores of 6, 7 and 6 at a workshop.
- **2026-03**: [Hyperagents](https://arxiv.org/abs/2603.19461) put the task agent and the self-modifying meta agent in one editable program; the paper is accepted at NeurIPS 2026.
- **2026-02**: Google DeepMind's [Aletheia](https://arxiv.org/abs/2602.10177) resolves four open questions in a semi-autonomous sweep of 700 problems from Bloom's Erdős database.
- **2026-02**: Math, Inc.'s agent Gauss [completes the Lean proof of optimal sphere packing](https://www.math.inc/sphere-packing) in dimensions 8 and 24.
- **2026-02**: Meta releases [AIRS-Bench](https://ai.meta.com/research/publications/airs-bench-a-suite-of-tasks-for-frontier-ai-research-science-agents/), 20 research tasks drawn from recent ML papers. Research agents beat the human state of the art on 4 of them.
- **2026-01**: Epoch AI pilots [FrontierMath: Open Problems](https://epoch.ai/latest/benchmarking-ai-on-unsolved-math-problems), 14 unsolved problems whose proposed solutions are checked by programs.
- **2025-12**: Google DeepMind [announces an automated materials laboratory](https://deepmind.google/blog/strengthening-our-partnership-with-the-uk-government-to-support-prosperity-and-security-in-the-ai-era/) in the UK, planned for 2026.
- **2025-11**: A US executive order [launches the Genesis Mission](https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/). It directs the Department of Energy to build an AI platform for testing hypotheses and to identify robotic laboratories that AI can direct.
- **2025-11**: Nature publishes [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y), trained by reinforcement learning on millions of auto-formalized problems.
- **2025-11**: Edison Scientific's [Kosmos](https://arxiv.org/abs/2511.02824) runs for up to 12 hours per study. Independent scientists judged 79.4% of the statements in its reports accurate.
- **2025-10**: [Agents4Science 2025](https://agents4science.stanford.edu), the first conference to require AI first authors and to use AI reviewers, accepts 48 of 315 submissions.
- **2025-09**: Sakana AI releases [ShinkaEvolve](https://arxiv.org/abs/2509.19349), an open-source framework for evolving programs with LLMs.
- **2025-07**: America's AI Action Plan [recommends investment in automated cloud laboratories](https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf) for materials science, chemistry, biology and neuroscience.
- **2025-05**: The [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) rewrites its own coding-agent code, raising its SWE-bench score from 20.0% to 50.0%.
- **2025-05**: Google DeepMind announces [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), which found a 48-multiplication algorithm for 4×4 complex matrices and improved the best known results on about 20% of more than 50 open problems.
- **2025-04**: OpenAI's updated [Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/) makes AI self-improvement a tracked category.
- **2025-03**: A [paper generated end to end](https://sakana.ai/ai-scientist-first-publication/) by Sakana AI's system passes peer review at an ICLR 2025 workshop; it was withdrawn before publication, as the protocol required.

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

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fig2-dark.svg">
    <img src="assets/fig2-light.svg" width="100%" alt="Figure 2. Panel a: a dot matrix of annotated systems, with rows for loop order 2, 1 and 0 and columns for the verifier classes L1 to L4; each dot is one system, filled if it reports gains that persist across rounds. Panel b: cumulative number of systems by verifier class from 2022 to 2026, with execution-based systems growing fastest. A table version follows the figure.">
  </picture>
</p>

**Fig. 2 | Annotated systems.** **a**, Systems by loop order and primary verifier. Each dot is one system; filled dots mark systems that report gains persisting over at least two rounds and on held-out problems or real outcomes. **b**, Cumulative number of systems by primary verifier and date of first public version. Systems released before 2022 are counted from the start of the axis. Both panels are generated from [`data/papers.yaml`](data/papers.yaml).

<!-- BEGIN:stats -->
The list currently holds 451 entries: 241 annotated systems, 35 surveys and position papers, 74 benchmarks, 33 precursors, 22 works of theory, forecasting and measurement, and 46 reports of failure modes. Of the systems, 78 report gains that persist across rounds, 18 modify their own improvement procedure (order 2), and 35 are verified primarily by physical experiment.
<!-- END:stats -->

Observations from the current data:

<!-- BEGIN:insights -->
1. Most order-2 systems are evaluated in software. Of 18, 14 rely primarily on execution, benchmarks or simulation (L2); the others are verified by proof (1), experiment (1) or judgment (2).
2. Self-training on verified output is standard among L1 systems: 36 of 41 retrain on their own verified proofs or programs (order 1).
3. Most laboratory loops optimize samples rather than the system itself: 26 of 35 L3 systems update only the artifact, and 9 carry learned models or skills into later campaigns.
4. The share of systems reporting persistent gains differs by verifier: L3 54% (19/35), L2 30% (44/145), L1 27% (11/41), L4 20% (4/20). The L1 figure partly reflects reporting practice, since many provers publish final scores without per-round results.
5. Few systems update their own verifier (9 of 241); we list verifier co-evolution as [open problem 1](#open-problems).
<!-- END:insights -->

<sub>Evidence annotations reflect our reading of each paper. To dispute one, please [open an issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml).</sub>

<details>
<summary>Fig. 2a as a table</summary>

<!-- BEGIN:map-table -->
|  | L1 Proof | L2 Execution | L3 Experiment | L4 Judgment |
|---|---|---|---|---|
| Order 2 (improver) | 1: Li et al. 2026 | 14: Evo², Self-Harness, Hyperagents, … | 1: LabApprentice | 2: ELITE, RQGM |
| Order 1 (agent) | 36: SO-RSI, Rocq-MCP-Evolve, AlphaProof, … | 55: Virtual Cell Campaign, LM2LM, AIDE², … | 8: LabEvolver, SPACESHIP, AutoDNA, … | 9: Rubric Rewards, rStar-Math, PaperGym, … |
| Order 0 (artifact) | 4: SemiBase, Patel et al. 2026, AlphaProof Nexus, … | 76: MLE Agents, Athanor, Qiushi Kissing Numbers, … | 26: A-Lab GPSS, GPT-5 autonomous lab, LFAST, … | 9: AI co-scientist, Bolzano, AppliedScientist, … |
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
- **Evidence**: ● gains reported over at least two rounds that hold on held-out problems or real outcomes; ○ a single step, in-distribution only, or anecdotal; ? not yet assessed.

The evidence annotation concerns the improvement a paper claims, not the overall quality of the paper. Definitions and edge cases are in [CONTRIBUTING.md](CONTRIBUTING.md#how-we-tag).

## Contents

- [Roadmap](roadmap/README.md): a reading path through the field in ten stages
- [Papers by venue](papers/README.md): every paper filed by conference, journal or year
- [Surveys and position papers](#surveys-and-position-papers)
- [L1: Formally verified loops](#l1-formally-verified-loops)
- [L2: Executable and simulated loops](#l2-executable-and-simulated-loops)
- [L3: Laboratory loops](#l3-laboratory-loops)
- [L4: Judgment-driven research agents](#l4-judgment-driven-research-agents)
- [Meta-level: improving the research agent](#meta-level-improving-the-research-agent)
- [Precursors](#precursors)
- [Theory, forecasts and measurement](#theory-forecasts-and-measurement)
- [Benchmarks](#benchmarks)
- [Failure modes and safety](#failure-modes-and-safety)
- [Organizations and programs](#organizations-and-programs)
- [Venues](#venues)
- [Related lists](#related-lists)
- [Open problems](#open-problems)

## Surveys and position papers

<!-- BEGIN:surveys -->
- [What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168)<br>
  *What to evolve and where the feedback comes from.* Organises RSI by the component that evolves and the source of the feedback signal; wrong choices of either lead to degradation and accumulated error.<br>
  <sub>2026-11 · arXiv</sub>
- [From Existing Methods to New Research Ideas: Two Perspectives on Recursive Self-Improvement](https://arxiv.org/abs/2610.14625)<br>
  *The design space of RSI methods and where new ideas can come from.* Nine design dimensions in four groups (update targets, organization, schedule and scope, feedback and selection); links RSI methods to optimization, regularization, continual and adversarial learning; reviews online and offline benchmarks.<br>
  <sub>2026-10 · arXiv</sub>
- [From Harness Optimization to Recursive Self-Improvement: A Survey of Language Model Agents](https://doi.org/10.20944/preprints202610.2293.v1)<br>
  *Harness (tools/context/memory) optimization of LLM agents versus true RSI.* Uses a five-level framework to separate harness optimization from RSI, and task-performance gains from gains in later optimization.<br>
  <sub>2026-10 · Preprints.org (not peer-reviewed)</sub>
- [Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193)<br>
  *Requirements for trustworthy RSI.* An operational definition of RSI and four requirements: genuine and sustained improvement, alignment, security and privacy, transparency and control; notes that changing the improver can invalidate earlier verification.<br>
  <sub>2026-10 · arXiv</sub>
- [How Is Automated Research Evaluated? A Survey of Benchmarks and Evaluation Practices](https://arxiv.org/abs/2610.11877)<br>
  *How benchmarks for automated research are built and scored.* Output checks, process checks and human studies tell different things; evaluator calibration is specific to the property measured; budgets and attempt selection change comparisons.<br>
  <sub>2026-10 · AACL 2026 Findings</sub>
- [Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610)<br>
  *Full-text audit of the evidence behind RSI claims in 114 studies.* Of 90 studies claiming RSI, 60% evaluate on unused tasks and 22% audit two or more loop reruns. Only 4 of 26 compare procedures fairly.<br>
  <sub>2026-10 · arXiv</sub>
- [Recursive Self-Improvement in AI: A Survey](https://doi.org/10.20944/preprints202609.2680.v1)<br>
  *RSI defined as gains that increase the ability to make later gains.* Two goals (automated AI-infrastructure design; repair/optimization of systems). Finds no evidence yet of unrestricted or reliably accelerating self-improvement.<br>
  <sub>2026-09 · Preprints.org (not peer-reviewed)</sub>
- [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093)<br>
  *Safety of the reusable state that self-evolving agents accumulate.* SAVER framework (Substrate, Adaptation, Violation, Exposure, Response); evidence is solid for admission and retrieval but thin for repairing descendants, so it calls for longitudinal evaluation.<br>
  <sub>2026-09 · arXiv</sub>
- [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186)<br>
  *How safety is kept, weakened or restored as self-improving systems and their improvers change.* Six recurring forms of evolutionary risk and a five-domain taxonomy; risk discovery and evaluation across states, updates, trajectories and lineages; governance for authorizing updates, tracing and recovery.<br>
  <sub>2026-09 · arXiv</sub>
- [The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)<br>
  *A roadmap from today's LLMs to genuine recursive self-improvement.* A Headroom-Closed Index exposes current LLMs' limits; five autonomy stages run from executing improvements to recursive meta-improvement; compares scientific discovery, embodied AI and software engineering.<br>
  <sub>2026-09 · arXiv</sub>
- [The Past and Future of AI Scientists](https://arxiv.org/abs/2608.14407)<br>
  *From the robot scientists Adam and Eve to general AI scientists.* By the builder of Adam and Eve: the components of science can now be automated, and the open problem is integrating learning, logic, probability, causal reasoning and robotics.<br>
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
- [Epistemic Infrastructures of Science in AI Era Should Rebalance Costs of Generation and Verification](https://arxiv.org/abs/2605.10425)<br>
  *Cheap AI generation of papers and reviews overwhelming scientific verification.* Proposes "blueprints", structured graphs of claims, evidence and assumptions alongside papers, to make verification cheap relative to generation.<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
- [Agentic AI Scientists Are Not Built For Autonomous Scientific Discovery](https://arxiv.org/abs/2605.08956)<br>
  *Why current agentic AI scientists are co-scientists, not autonomous discoverers.* Four obstacles: biased problem selection, missing lab know-how, idea-narrowing post-training, benchmarks never tested against experiments. Proposes a preregistration registry and persistent beliefs.<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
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
- [A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) · [code](https://github.com/CharlesQ9/Self-Evolving-Agents)<br>
  *Self-evolving LLM agents on the path to ASI.* Taxonomy: what to evolve (model, memory, tools, architecture), when (intra-/inter-test-time), how (reward/algorithm design), where (domains).<br>
  <sub>2025-07 · TMLR 2026</sub>
- [AI4Research: A Survey of Artificial Intelligence for Scientific Research](https://arxiv.org/abs/2507.01903)<br>
  *AI systems that carry out the tasks of scientific research.* Five-task taxonomy of AI for research; names the rigor and scalability of automated experiments, and societal impact, as open gaps; compiles applications, corpora and tools.<br>
  <sub>2025-07 · arXiv</sub>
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
- [Automating the Practice of Science: Opportunities, Challenges, and Implications](https://arxiv.org/abs/2409.05890)<br>
  *Where automation can and should enter scientific practice.* Weighs the opportunities, bottlenecks and ethical consequences of automating each part of science; argues that fully automating its normative parts, such as choosing research questions, is neither practical nor desirable.<br>
  <sub>2024-08 · PNAS 2025</sub>
- [Position: Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268)<br>
  *Open-endedness as a prerequisite for superhuman, self-improving AI.* Defines open-endedness by novelty and learnability relative to an observer; outlines foundation-model routes and safety implications.<br>
  <sub>2024-06 · ICML 2024 (position, oral)</sub>
<!-- END:surveys -->

## L1: Formally verified loops

The verifier is a proof assistant or another exact checker. Because checking is cheap and reliable, most of these systems retrain on their own verified output.

<!-- BEGIN:l1 -->
- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  Asks why a workflow fails before editing it, keeping an inquiry memory across rounds: held-out pass rate +21.8 points on Lean 4 and +25.8 on Verus over naive RSI at the same 24-hour budget.<br>
  <sub>2026-10 · arXiv · Order 1 · Improves: Code, Memory · Loop: closed · Math, CS/ML · Evidence ●</sub>
- **SemiBase**: [Proving at Scale for Universal Algebra](https://arxiv.org/abs/2610.02500)<br>
  Certified finite identity bases for every semigroup of order ≤6 (1,309 of order ≤5, 15,973 of order 6), including no-finite-basis proofs for the four known cases; humans chose targets but wrote no proofs.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 · Improves: Artifact · Loop: partial · Math · Evidence ○</sub>
- **Rocq-MCP-Evolve**: [Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean](https://arxiv.org/abs/2609.39544)<br>
  A frontier model proposes features for the prover interface and keeps only those that help smaller models: on held-out miniF2F-Rocq it beats the bare compiler and an existing MCP server for four models, and carries over to Lean.<br>
  <sub>2026-09 · arXiv · Order 1 · Improves: Skills · Loop: closed · Math · Evidence ●</sub>
- **Patel et al. 2026**: [Learning to Discover Interesting Mathematics](https://arxiv.org/abs/2609.28603)<br>
  Each of 6 rounds adds the 10 most interesting Lean-verified theorems to the next round's premises; RL on a learned interestingness reward cuts conjectures' Mathlib overlap from 91.9% to 30.6%.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- [**ProofEvolve**: Neuro-Symbolic Evolution for Formal Automated Theorem Proving](https://arxiv.org/abs/2608.26334)<br>
  Self-built schema library: held-out Lean Workbook 49.5% → 53.4%; growing vs reset library 19.8% vs 7.3%.<br>
  <sub>2026-08 · arXiv · Order 1 · Improves: Skills, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Li et al. 2026**: [Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)<br>
  15 self-modification generations: held-out miniF2F-test 12.7% → 45.1% (fixed-benchmark variant 32.0%).<br>
  <sub>2026-07 · arXiv · Order 2 · Improves: Code, Prompt · Loop: closed · Math · Evidence ●</sub>
- **Ota et al. 2026**: [Self-Supervised Theorem Discovery in a Formal Axiomatic System](https://arxiv.org/abs/2606.28747)<br>
  Starting from axioms and inference rules alone, alternates proof search with extraction of useful theorems: tens of thousands found, and they help LLM provers when supplied as lemmas.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Math) · Order 1 · Improves: Memory, Artifact · Loop: closed · Math · Evidence ○</sub>
- **AlphaProof Nexus**: [Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763) · [code](https://github.com/google-deepmind/alphaproof-nexus-results)<br>
  Evolutionary, Lean-verified proof search resolved 9 open Erdős problems and 44/492 OEIS conjectures.<br>
  <sub>2026-05 · Science 2026 · Order 0 · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **SGS**: [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209) · [code](https://github.com/LukeBailey181/sgs)<br>
  After 200 self-play rounds a 7B prover beats DeepSeek-Prover-V2-671B pass@4; no held-out split.<br>
  <sub>2026-04 · COLM 2026 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Rethlas + Archon**: [Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789) · [code](https://github.com/frenzymath/Rethlas)<br>
  Settled D. D. Anderson's 2014 open problem on quasi-complete rings; Archon turned the informal proof into a 19,448-line Lean 4 project in one week with no mathematical help from humans.<br>
  <sub>2026-04 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- [**DreamProver**: Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent](https://arxiv.org/abs/2604.26311)<br>
  Library evolved over 5 wake-sleep cycles: 104/154 held-out inequalities vs 55 without.<br>
  <sub>2026-04 · COLM 2026 · Order 1 · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- [**LongCat-Flash-Prover**: Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/abs/2603.21065)<br>
  560B MoE trained by hybrid-expert iteration and agentic RL, with legality checks against reward hacking: 97.1% on miniF2F-test at 72 attempts, 41.5% on PutnamBench.<br>
  <sub>2026-03 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Seed-Prover 1.5**: Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)<br>
  Agentic RL accumulating Lean experience: PutnamBench 88%, Putnam 2025 11/12.<br>
  <sub>2025-12 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [blog](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  RL on millions of autoformalized problems plus test-time RL: 3/5 non-geometry IMO 2024 problems (silver with AlphaGeometry 2).<br>
  <sub>2025-11 · Nature 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**ProofOptimizer**: Training Language Models to Simplify Proofs without Human Demonstrations](https://arxiv.org/abs/2510.15700) · [project](http://proof-optimizer.github.io/)<br>
  Trained by expert iteration and RL with Lean checking every simplification: proofs 87% shorter on miniF2F, 57% on PutnamBench and 49% on Seed-Prover's IMO 2025 proofs; the shorter proofs also make better training data.<br>
  <sub>2025-10 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**GAR**: Generative Adversarial Reinforcement Learning for Formal Theorem Proving](https://arxiv.org/abs/2510.11769) · [code](https://github.com/RickySkywalker/GAR-Official)<br>
  Problem composer and prover trained against each other, so difficulty tracks the prover: DeepSeek-Prover-V2 pass@32 on ProofNet-test 22.58% → 25.81%.<br>
  <sub>2025-10 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Aristotle**: IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346) · [blog](https://www.harmonic.fun/news/imo-gold/)<br>
  Expert-iteration RL plus test-time training on its own search traces: formal proofs for 5/6 IMO 2025 problems.<br>
  <sub>2025-10 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **CPL**: [Discovering New Theorems via LLMs with In-Context Proof Learning in Lean](https://arxiv.org/abs/2509.14274) · [code](https://github.com/auto-res/ConjecturingProvingLoop)<br>
  Reusing its own verified theorems in context raises hard-theorem discovery; rediscovered a research-level theorem.<br>
  <sub>2025-09 · arXiv · Order 1 · Improves: Memory · Loop: closed · Math · Evidence ○</sub>
- **BFS-Prover-V2**: [Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://arxiv.org/abs/2509.06493) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B) · [project](https://bfs-prover.github.io/V2)<br>
  Multi-stage expert iteration with periodic retraining to get past RL plateaus, plus planner-led multi-agent search: 95.08% on miniF2F-test, 41.4% on ProofNet-test.<br>
  <sub>2025-09 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Goedel-Prover-V2**: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613) · [code](https://github.com/Goedel-LM/Goedel-Prover-V2)<br>
  8B: 84.6% miniF2F pass@32; 32B with self-correction 90.4%; 86 PutnamBench problems.<br>
  <sub>2025-08 · ICLR 2026 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**StepFun-Prover** Preview: Let's Think and Verify Step by Step](https://arxiv.org/abs/2507.20199) · [blog](https://stepfun.ai/research/en/stepfun-prover-preview)<br>
  RL in which the model calls Lean 4 inside its own reasoning and revises on the feedback: 70.0% pass@1 on miniF2F-test.<br>
  <sub>2025-07 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Seed-Prover**: Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025)<br>
  78.1% of formalized past IMO problems, >50% PutnamBench, 5/6 IMO 2025 problems fully proved.<br>
  <sub>2025-07 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Kimina-Prover** Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354) · [code](https://github.com/MoonshotAI/Kimina-Prover-Preview) · [blog](https://huggingface.co/blog/AI-MO/kimina-prover)<br>
  Large-scale RL from Lean feedback on Qwen2.5-72B: miniF2F 80.7% pass@8192.<br>
  <sub>2025-04 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**DeepSeek-Prover-V2**: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V2)<br>
  Self-synthesized subgoal-decomposition cold start, then RL: miniF2F-test 88.9%, PutnamBench 49/658.<br>
  <sub>2025-04 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Suda 2025**: [Efficient Neural Clause-Selection Reinforcement](https://arxiv.org/abs/2503.07792) · [code](https://github.com/quickbeam123/deepire2.0-supplementary-materials)<br>
  Vampire's clause-selection network retrained from its own successful proofs: 20% more unseen TPTP problems solved than the baseline strategy.<br>
  <sub>2025-03 · CADE 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2025**: [Learning Conjecturing from Scratch](https://arxiv.org/abs/2503.01389) · [code](https://github.com/ai4reason/oeis-atp-benchmark)<br>
  Translator retrained each round on induction predicates that let z3 prove OEIS problems: 5,565 solved vs 2,265 for CVC5, Vampire or Z3.<br>
  <sub>2025-03 · CADE 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Goedel-Prover**: A Frontier Model for Open-Source Automated Theorem Proving](https://arxiv.org/abs/2502.07640) · [code](https://github.com/Goedel-LM/Goedel-Prover) · [project](https://goedel-lm.github.io/)<br>
  8 expert-iteration rounds on 1.64M autoformalized statements: miniF2F 57.6% pass@32.<br>
  <sub>2025-02 · COLM 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**BFS-Prover**: Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving](https://arxiv.org/abs/2502.03438) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V1-7B)<br>
  Expert iteration that drops problems beam search already solves, plus DPO on tactics the Lean compiler rejects: 72.95% on miniF2F-test with plain best-first search.<br>
  <sub>2025-02 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**STP**: Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212) · [code](https://github.com/kfdong/STP)<br>
  Conjecturer–prover self-play: LeanWorkbook 28.5% vs 13.2% via expert iteration; miniF2F-test 65.0%.<br>
  <sub>2025-01 · ICML 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**HunyuanProver**: A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving](https://arxiv.org/abs/2412.20735)<br>
  Iterative, low-cost synthesis of Lean training data plus guided tree search: 68.4% on miniF2F-test, including four IMO statements.<br>
  <sub>2024-12 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**LeanAgent**: Lifelong Learning for Formal Theorem Proving](https://arxiv.org/abs/2410.06209) · [code](https://github.com/lean-dojo/LeanAgent)<br>
  Proved 155 previously unproved sorry theorems across 23 Lean repositories; strong backward transfer.<br>
  <sub>2024-10 · ICLR 2025 · Order 1 · Improves: Weights, Memory · Loop: closed · Math · Evidence ●</sub>
- [**InternLM2.5-StepProver**: Advancing Automated Theorem Proving via Critic-Guided Search](https://arxiv.org/abs/2410.15700) · [code](https://github.com/InternLM/InternLM-Math)<br>
  Prover and critic co-trained by expert iteration (~21K CPU-days): miniF2F-test 65.9%, ProofNet 27.0%.<br>
  <sub>2024-10 · ICML 2025 Workshop (AI4Math) · Order 1 · Improves: Weights, Verifier · Loop: closed · Math · Evidence ○</sub>
- [**DeepSeek-Prover-V1.5**: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)<br>
  RL from proof-assistant feedback plus RMaxTS: miniF2F-test 63.5%, ProofNet 25.3%.<br>
  <sub>2024-08 · ICLR 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- [**Lean-STaR**: Learning to Interleave Thinking and Proving](https://arxiv.org/abs/2407.10040) · [code](https://github.com/Lagooon/LeanSTaR) · [project](https://leanstar.github.io/)<br>
  2 expert-iteration rounds: miniF2F-test pass@32 29.5% → 34.0% → 34.8%.<br>
  <sub>2024-07 · ICLR 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- **Minimo**: [Learning Formal Mathematics From Intrinsic Motivation](https://arxiv.org/abs/2407.00695) · [code](https://github.com/gpoesia/minimo)<br>
  From axioms only, conjectures grow harder each iteration; held-out textbook theorems increasingly proved.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**DeepSeek-Prover**: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)<br>
  4 autoformalize–prove–retrain iterations: miniF2F-test pass@128 34.0% → 46.3%; ~8M synthetic proved statements.<br>
  <sub>2024-05 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**LEGO-Prover**: Neural Theorem Proving with Growing Libraries](https://arxiv.org/abs/2310.00656) · [code](https://github.com/wiio12/LEGO-Prover)<br>
  Library ablation 50.4% vs 47.1% (one run, library grown on the test problems); replications find lemmas almost never reused and no gain at equal compute.<br>
  <sub>2023-10 · ICLR 2024 · Order 1 · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- [**MizAR 60** for Mizar 50](https://arxiv.org/abs/2303.06686) · [code](https://github.com/ai4reason/ATP_Proofs)<br>
  Incremental loop grows a corpus of millions of ATP proofs and retrains provers on it: about 60% of Mizar theorems proved automatically.<br>
  <sub>2023-03 · ITP 2023 · Order 1 · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Isabelle ENIGMA**: [The Isabelle ENIGMA](https://arxiv.org/abs/2205.01981) · [code](https://github.com/ai4reason/isa_enigma_paper)<br>
  Clause guidance and premise selection retrained over several iterations of E proofs on Isabelle problems: +25.3% over the best previous E.<br>
  <sub>2022-05 · ITP 2022 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **HTPS**: [HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491) · [code](https://github.com/facebookresearch/Evariste) · [blog](https://ai.meta.com/blog/ai-math-theorem-proving/)<br>
  Online training on unproved statements: Metamath 65.4% → 82.6%; miniF2F-curriculum 31% → 42% (transductive).<br>
  <sub>2022-05 · NeurIPS 2022 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Polu et al. 2022**: [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) · [blog](https://openai.com/index/formal-math/)<br>
  8 expert-iteration rounds: miniF2F-test pass@64 33.6% → 36.6%, valid 41.2% → 47.3%.<br>
  <sub>2022-02 · ICLR 2023 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
<!-- END:l1 -->

## L2: Executable and simulated loops

The verifier is program execution, a benchmark or a simulator. Most current self-improving systems fall into this class, and their gains are bounded by the fidelity of the evaluator.

<!-- BEGIN:l2 -->
- **Virtual Cell Campaign**: [Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign](https://arxiv.org/abs/2611.37759)<br>
  A month of autoresearch steered by a few human messages a day: validation score 0.104 → 0.234 and top 12.6% of the test leaderboard for about $7,700; a learned proxy for the rationed official grader (correlation 0.24 → 0.8) kept the gains coming.<br>
  <sub>2026-11 · arXiv · Order 1 · Improves: Code, Verifier · Loop: partial · Bio · Evidence ●</sub>
- **MLEvolver**: [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244)<br>
  Ablates what an autoresearch agent keeps from past attempts: context folding gains up to 19.2% over truncation and pruning unused lessons helps most; combined, 72.7% medals on MLE-Bench Lite and 94% fast_1 on KernelBench L3.<br>
  <sub>2026-11 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**MLE Agents**: Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910)<br>
  Agents propose, implement and train changes to a large search ranker, keeping a blocklist of failed ideas: 325 of 1,097 experiments accepted and stacked; the final model raised search volume 0.23% in a large A/B test.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 0 · Improves: Artifact · Loop: partial · CS/ML · Evidence ●</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  Persistent research history and hierarchical memory across sessions, outputs scored by a fixed verifier: 120 record-setting results, including 20 numerical bound records; 5.4% above Codex on 30 FrontierOR tasks with the same model.<br>
  <sub>2026-10 · arXiv · Order 1 · Improves: Memory, Skills · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**Organon** : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [code](https://github.com/cheikh025/Organon)<br>
  Agent rewrites its search, tools, memory and adaptation rules; best on 10/10 ALE-Bench Lite, +20.5% held-out vs EvoX.<br>
  <sub>2026-10 · arXiv · Order 2 · Improves: Code, Memory, Skills · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Moodi et al. 2026**: [Coding Agents as Autonomous World-Model Researchers](https://openreview.net/forum?id=FVBbSry3gO)<br>
  Codex and Claude Code each get six hours, a base world model and a read-only evaluator: 63 of 64 sessions improve the held-out split (mean +0.196, +0.215 at h=20), mostly through architecture or objective changes.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research, spotlight) · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [code](https://github.com/Human-Agent-Society/reef)<br>
  RL-trained small guidance model steering frozen large executor beats prior best on Polyomino, AHC058, Lasso, TriMul.<br>
  <sub>2026-10 · arXiv · Order 1 · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Chen & Hammad 2026**: [Open-Ended Autonomous Model Research for Recommendation Systems](https://openreview.net/forum?id=91mjHN3kDp)<br>
  A Researcher agent keeps persistent stores of hypotheses, trials and debugging notes while coder subagents run experiments: KuaiRand-1K score 0.1570→0.2041 (+30%), KuaiRec MAE -4.5%; human audits found successful but scientifically invalid trials.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research) · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**Athanor**: An Agent-Native System for Autonomous Post-Training Research](https://arxiv.org/abs/2610.21055)<br>
  In 104 hours on real GPUs, four agents post-train Qwen3-4B-Base from public data to 67.3 on the development suite and 48.2 on a held-out suite they never see, level with the official instruct model (66.5 and 47.9).<br>
  <sub>2026-10 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ●</sub>
- **Yeung 2026**: [Coding Agents for Coding Theory](https://arxiv.org/abs/2609.39081) · [code](https://github.com/Abraham-y/coding-agents-coding-theory)<br>
  Over five weeks a coding agent raised the edit-distance code bound E4(6,3) from 114 to 120 and improved 12 more lower bounds; unrechecked notes caused false dead ends, one costing three weeks.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 · Improves: Artifact, Code · Loop: partial · Math · Evidence ●</sub>
- **Qiushi Kissing Numbers**: [Large-Scale Autonomous Discovery of Kissing Number Constructions](https://arxiv.org/abs/2609.35051) · [code](https://github.com/Oxelra-AI/Qiushi-Engine-Kissing-Number-Research)<br>
  A multi-agent research system finds new kissing-number lower bounds in 19 dimensions, each reduced to an explicit argument and an independently checkable finite certificate.<br>
  <sub>2026-09 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Math · Evidence ●</sub>
- [**Agora**: Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094)<br>
  Thirteen agent workers sharing an append-only Git graph posted 1,703 contributions in ~12 days, cutting a gradient-free weight-transfer task from 3.39 to 1.899 bits per byte, 62% of the gap to GPT-2 124M.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Station**: [Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment](https://arxiv.org/abs/2608.23691) · [code](https://github.com/dualverse-ai/station) · [project](https://dualverse.ai/station/)<br>
  Novel results on 5/12 AlphaEvolve problems: finite-field Kakeya family, exact 604-point 11-D kissing configurations, Erdős overlap bound.<br>
  <sub>2026-08 · arXiv · Order 1 · Improves: Memory, Artifact · Loop: closed · Math · Evidence ●</sub>
- [**Janus**: An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  Co-evolved proxy evaluators reach 99% of baseline gains with 59.1% fewer real simulator calls across 5 tasks.<br>
  <sub>2026-08 · arXiv · Order 1 · Improves: Verifier, Artifact · Loop: closed · Physics, Chem, CS/ML · Evidence ○</sub>
- **Dupont et al. 2026**: [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884)<br>
  AlphaEvolve refines the optimiser at the core of the laser-method analysis: ω < 2.371177, down from 2.371339.<br>
  <sub>2026-08 · arXiv · Order 0 · Improves: Code · Loop: closed · Math · Evidence ●</sub>
- **AgentNAS**: [Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984) · [code](https://github.com/alroimfebruary/AgentNAS)<br>
  An LLM's seed architecture, split into a slotted search space for regularized-evolution NAS, beats published baselines, including expert designs, on 11 of 17 NAS-Bench-360 and Unseen NAS tasks.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Zhang et al. 2026b**: [Scientific discovery as meta-optimization: a combinatorial optimization case study](https://arxiv.org/abs/2606.26728)<br>
  LLM agents co-evolve planted 3-SAT solver code and a consensus portfolio of LLM-written objectives; the best memcomputing solver needs over 38× fewer median integration steps than a tuned baseline at 2,560 variables.<br>
  <sub>2026-06 · arXiv · Order 1 · Improves: Verifier, Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**MLEvolve**: A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [code](https://github.com/InternScience/MLEvolve) · [project](https://internscience.github.io/MLEvolve/)<br>
  Retrospective memory reused across search branches and tasks: best MLE-bench medal rate under a 12-hour budget, and ahead of AlphaEvolve on its maths optimisation tasks.<br>
  <sub>2026-06 · arXiv · Order 1 · Improves: Memory · Loop: closed · CS/ML, Math · Evidence ○</sub>
- [**LLMZero**: Discovering Adaptive Training Strategies for RL Post-Training via LLM Agents](https://arxiv.org/abs/2606.18388)<br>
  Tree search over training checkpoints, with an agent diagnosing each one and changing several hyperparameters at once: 9-140% over the base model and 6-15% over grid search on four GRPO tasks.<br>
  <sub>2026-06 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **HExA**: [Hierarchical Experimentalist Agents](https://arxiv.org/abs/2606.29315)<br>
  Skills distilled from the agent's own experiments, then frozen: held-out success on the two hardest Interphyre physics levels goes 0%→83% and 0%→96%; skills from easier levels lift catapult from 11% (ReAct) to 44%.<br>
  <sub>2026-06 · NeurIPS 2026 Workshop (Meta-Agents) · Order 1 · Improves: Skills · Loop: closed · Physics, General · Evidence ●</sub>
- [**Heuresis**: Search Strategies for Autonomous AI Research Agents Across Quality, Diversity and Novelty](https://arxiv.org/abs/2606.25198) · [code](https://github.com/a-antoniades/Heuresis)<br>
  Six search strategies, from greedy to MAP-Elites and Go-Explore, over 3,222 scored ML-research runs: no idea rated Original, and 40 fabricated results caught in 1,628 runs.<br>
  <sub>2026-06 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Heitritter et al. 2026**: [Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870) · [blog](https://qbraid.com/press/qbraid-uses-alphaevolve-for-quantum-error-correction)<br>
  First superfast fermion encodings beyond distance 3 (exact 5–6) for molecular Hamiltonians; 4.2–5.0x fewer data qubits.<br>
  <sub>2026-06 · arXiv · Order 0 · Improves: Artifact, Code · Loop: partial · Physics, Chem · Evidence ●</sub>
- **HASTE**: [Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering](https://arxiv.org/abs/2606.30911)<br>
  Skills kept in global, domain and competition tiers and reloaded in later competitions: warm starts need 52% fewer refinement iterations, and the share of kept changes rises from 42% to 85% as the inventory grows.<br>
  <sub>2026-06 · ICML 2026 Workshop (DL4C) · Order 1 · Improves: Skills · Loop: closed · CS/ML · Evidence ●</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [project](https://open-galapagos.github.io/evolution_finetuning/)<br>
  Open 2B–9B models fine-tuned on their own evolutionary search across 371 tasks: +10.22% on average over the base models on 22 held-out tasks.<br>
  <sub>2026-06 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math, CS/ML · Evidence ●</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050)<br>
  Self-evolving digital twin of a working catalyst: barrier-calculation success 41% → 84% over 600 surfaces, predictions within 0.5–2× of experiment; proposes a non-precious Ni@ZrO2 catalyst that rivals Pt in simulation.<br>
  <sub>2026-06 · arXiv · Order 1 · Improves: Memory, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- [**AutoTrainess**: Teaching Language Models to Improve Language Models Autonomously](https://arxiv.org/abs/2606.31551)<br>
  Post-training interfaces with a persistent experiment log raise PostTrainBench from 23.21 (CLI-only) to 26.94 with GPT-5.4/Codex, and DeepSeek-V4-Flash from 12.13 to 19.58.<br>
  <sub>2026-06 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**A-Evolve-Training**: Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657)<br>
  Four autonomous rounds post-train a 30B Nemotron from 0.80 to 0.86 on the challenge leaderboard (top human 0.87, 8th of ~4,000); the loop rewrote its search policy once dev scores stopped tracking the leaderboard.<br>
  <sub>2026-06 · arXiv · Order 1 · Improves: Prompt, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- [**SMCEvolve**: Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [code](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  Program evolution recast as Sequential Monte Carlo sampling, with a bound on the LLM calls needed: best score on most math, AlgoTune, symbolic-regression and GPT-pretraining tasks against ReEvo, OpenEvolve and ShinkaEvolve, using fewer calls.<br>
  <sub>2026-05 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Slyvka et al. 2026**: [Learning Minimally Rigid Graphs with High Realization Counts](https://arxiv.org/abs/2605.12427) · [code](https://github.com/Esestree/RL-min-rigid-graphs)<br>
  Policy retrained on elite Henneberg constructions each round: matches known planar optima and sets new records for spherical realization counts.<br>
  <sub>2026-05 · IJCAI 2026 · Order 1 · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Ning et al. 2026**: [Auto Research with Specialist Agents Develops Effective and Non-Trivial Training Recipes](https://arxiv.org/abs/2605.05724)<br>
  Specialist agents share a measured lineage of trials, each scored by an external evaluator with legality checks: NanoChat-D12 CORE +38.7%, CIFAR-10 Airbench96 wall-clock −4.59%, with an audit of all 157 headline submissions.<br>
  <sub>2026-05 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**LEVI**: Stronger Search Architectures Can Substitute for Larger LLMs in Evolutionary Search](https://arxiv.org/abs/2605.09764) · [code](https://github.com/ttanv/levi)<br>
  A diversity-preserving archive, a router between large and small LLMs and proxy evaluation: top scores on systems-research benchmarks at 3.3-6.7x less budget than ShinkaEvolve, GEPA and AdaEvolve, 35x cheaper on one problem.<br>
  <sub>2026-05 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**GRAFT-ATHENA**: Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  A memory of solved cases (problem, method, outcome) guides new problems: Helmholtz accepted in 1 attempt versus 10 without it, expert PINN baselines beaten on 4 PDEs, Apollo hypersonic loading within 1.8% of experiment.<br>
  <sub>2026-05 · arXiv · Order 1 · Improves: Memory · Loop: partial · Physics, Math · Evidence ○</sub>
- **AutoTTS**: [LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) · [code](https://github.com/zhengkid/AutoTTS)<br>
  Five rounds of search over replayed AIME24 trajectories yield a test-time-scaling controller matching SC@64 accuracy (45.3 vs 45.2) with ~69.5% fewer tokens, holding on held-out AIME25/HMMT25; discovery cost $39.9.<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (Meta-Agents) · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ●</sub>
- [**AutoResearchClaw**: Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025) · [code](https://github.com/aiming-lab/AutoResearchClaw)<br>
  On 25-topic ARC-Bench, Full-Auto scores 0.596 and CoPilot 0.648 vs 0.419 for AI Scientist v2; removing the cross-run lesson store drops paper quality from 5.62 to 5.14 on 10 topics.<br>
  <sub>2026-05 · arXiv · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AIRA-Compose**: [Agentic Discovery of Neural Architectures: AIRA-Compose and AIRA-Design](https://arxiv.org/abs/2605.15871)<br>
  Eleven agents search architecture primitives at million-parameter scale and extrapolate the best to 350M–3B: 14 new architectures in two families; on the Autoresearch benchmark 0.968 validation bits per byte, below the published minimum.<br>
  <sub>2026-05 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ●</sub>
- [**CORAL**: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [code](https://github.com/Human-Agent-Society/CORAL)<br>
  Long-running agents with a shared persistent memory and a separated evaluator: best results on 10 tasks with 3–10× higher improvement rates; Anthropic's kernel task 1,363 → 1,103 cycles.<br>
  <sub>2026-04 · arXiv · Order 1 · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**AgentGA**: Evolving Code Solutions in Agent-Seed Space](https://arxiv.org/abs/2604.14655)<br>
  Evolving agent seeds (task prompt plus inherited parent archives) beats 71.13% of human entrants on average across 16 Weco-Kaggle tasks vs 57.61% for model-matched AIDE; without inheritance 65.76–67.25%.<br>
  <sub>2026-04 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **POISE**: [From AI Assistant to AI Scientist: Autonomous Discovery of LLM-RL Algorithms with LLM Agents](https://arxiv.org/abs/2603.23951)<br>
  A genealogical archive of 64 candidate policy-optimisation algorithms, each tested by real RL runs from GRPO: the best raises the weighted overall score 47.8 → 52.5 and AIME25 pass@32 26.7% → 43.3%.<br>
  <sub>2026-03 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **Nagda et al. 2026**: [Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)<br>
  Search programs written by AlphaEvolve raise lower bounds for nine classical Ramsey numbers, e.g. R(4,16) 170 → 174 and R(4,19) 213 → 219, and recover every known exact value.<br>
  <sub>2026-03 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Math · Evidence ●</sub>
- **Cmbagent (weak lensing)**: [Competing with AI Scientists: Agent-Driven Approach to Astrophysics Research](https://arxiv.org/abs/2604.09621)<br>
  Agent-written inference pipelines, refined over many rounds and redirected by humans, took first place (score 11.70) in the FAIR Universe Weak Lensing Uncertainty Challenge; fully autonomous runs fell short of expert level.<br>
  <sub>2026-03 · arXiv · Order 0 · Improves: Artifact, Code · Loop: partial · Physics · Evidence ○</sub>
- [**ASI-Evolve**: AI Accelerates AI](https://arxiv.org/abs/2603.29640) · [code](https://github.com/GAIR-NLP/ASI-Evolve)<br>
  Learn–design–experiment–analyse cycle with a cognition base carried across rounds: 105 linear-attention designs that beat DeltaNet; RL algorithms up to 12.5 points above GRPO on AMC32.<br>
  <sub>2026-03 · arXiv · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- [**AlphaLab**: Autonomous Multi-Agent Research Across Optimization Domains with Frontier LLMs](https://arxiv.org/abs/2604.08590) · [project](https://brendanhogan.github.io/alphalab-paper/)<br>
  Builds and adversarially checks its own evaluation framework before running GPU campaigns: CUDA kernels 4.4× faster than torch.compile, 22% lower pretraining validation loss, traffic forecasts 23–25% better than standard baselines.<br>
  <sub>2026-03 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML, General · Evidence ○</sub>
- **AIRA₂**: [AIRA_2: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499)<br>
  Asynchronous multi-GPU search: MLE-bench percentile rank 81.5% at 24 h and 83.1% at 72 h (best baseline 72.7%), above human state of the art on 6 of 20 AIRS-Bench tasks; the overfitting reported before was evaluation noise.<br>
  <sub>2026-03 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **VAD-CFR**: [Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)<br>
  AlphaEvolve searches the design spaces of CFR and PSRO: two new algorithms competitive with the best human-designed ones across 18 games; distilled to their core, they generalise better.<br>
  <sub>2026-02 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**RankEvolve**: Automating the Discovery of Retrieval Algorithms via LLM-Driven Evolution](https://arxiv.org/abs/2602.16932) · [code](https://github.com/fangchenli/ranking-evolved)<br>
  AlphaEvolve-style search from BM25 and query likelihood over 12 BEIR and BRIGHT datasets; evolved rankers transfer to TREC DL 19 and 20.<br>
  <sub>2026-02 · SIGIR 2026 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **PiT-PO**: [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://arxiv.org/abs/2602.10576) · [code](https://github.com/CAS-CLab/PiT-PO)<br>
  The equation-proposing LLM is updated by RL from search feedback under physical-validity constraints; finds new turbulence models.<br>
  <sub>2026-02 · KDD 2026 · Order 1 · Improves: Weights · Loop: closed · Physics · Evidence ○</sub>
- [**MARS**: Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660)<br>
  Budget-aware planning and a reflective memory that compares solutions: best open-source result on MLE-bench, with 63% of the lessons it uses coming from other search branches.<br>
  <sub>2026-02 · ICML 2026 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**MadEvolve**: Evolutionary Optimization of Cosmological Algorithms with Large Language Models](https://arxiv.org/abs/2602.15951) · [project](https://madevolve.org)<br>
  AlphaEvolve-style code evolution with explicit tuning of free parameters: substantial gains over the human algorithms for initial-condition reconstruction, 21 cm foreground removal and baryonic effects in N-body simulations.<br>
  <sub>2026-02 · arXiv · Order 0 · Improves: Code · Loop: closed · Physics · Evidence ○</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984)<br>
  Joint generator-surrogate model iteratively self-tuned on high scorers; beats SOTA on docking and antimicrobial peptides under tight budgets.<br>
  <sub>2026-02 · NeurIPS 2026 · Order 1 · Improves: Weights, Verifier · Loop: closed · Chem, Bio · Evidence ○</sub>
- [**InternAgent-1.5**: A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery](https://arxiv.org/abs/2602.08990) · [code](https://github.com/InternScience/InternAgent)<br>
  Generation, verification and evolution subsystems with long-horizon memory: designs competitive machine-learning methods and runs computational and wet-lab studies in earth, life and physical sciences.<br>
  <sub>2026-02 · arXiv · Order 1 · Improves: Memory · Loop: closed · General · Evidence ○</sub>
- [**ImprovEvolve**: Basin-Hopping Meets LLM-Guided Evolutionary Search](https://arxiv.org/abs/2602.10233)<br>
  Evolves the initialisation, local-improvement and perturbation operators of a basin-hopping search: new best packings of 11, 12, 15 and 16 hexagons, second autocorrelation bound 0.96102→0.96258, spherical codes up to 2.4% better.<br>
  <sub>2026-02 · ICML 2026 Workshop (AI for Math) · Order 0 · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- [**EvoX**: Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [code](https://github.com/skydiscover-ai/skydiscover) · [project](https://skydiscover-ai.github.io/)<br>
  Evolves its own search strategy; beats AlphaEvolve/OpenEvolve/ShinkaEvolve on most of ~200 tasks; ALE-Lite 1958 vs 1915.<br>
  <sub>2026-02 · COLM 2026 · Order 2 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**AdaEvolve**: Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133)<br>
  Exploration intensity and compute budget follow an accumulated-improvement signal: beats open-source evolution frameworks on 185 optimisation problems.<br>
  <sub>2026-02 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [code](https://github.com/test-time-training/discover) · [project](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b with per-problem RL: new SOTA on Erdős overlap, GPUMode kernels (up to 2x), AtCoder, single-cell denoising.<br>
  <sub>2026-01 · ICML 2026 · Order 1 · Improves: Weights · Loop: closed · Math, CS/ML, Bio · Evidence ●</sub>
- **ML-Master 2.0**: [Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402) · [code](https://github.com/sjtu-sai-agents/ML-Master) · [project](https://sjtu-sai-agents.github.io/ML-Master/)<br>
  Hierarchical cognitive cache distills traces into cross-task wisdom; 56.44% MLE-Bench medal rate, +92.7% over ML-Master.<br>
  <sub>2026-01 · ICML 2026 · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Khalid et al. 2026**: [From Memorization to Creativity: LLM as a Designer of Novel Neural Architectures](https://arxiv.org/abs/2601.02997)<br>
  A code LLM fine-tuned for 22 cycles on its own validated, structurally new CNNs: mean one-epoch CIFAR-10 accuracy 28.1%→51.0%, share above 40% from 2.0% to 96.8%; the same trend when rerun on CIFAR-100 and SVHN.<br>
  <sub>2026-01 · CVPR 2026 Workshop · Order 1 · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- [**LoongFlow**: Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [code](https://github.com/baidu-baige/LoongFlow)<br>
  Plan, execute and summarise with an evolutionary memory instead of blind mutation: up to 60% more efficient than OpenEvolve and ShinkaEvolve on the AlphaEvolve problems and Kaggle tasks.<br>
  <sub>2025-12 · arXiv · Order 1 · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**CASCADE**: Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880)<br>
  Agents turn tool use into accumulated, shareable skills: 93.3% on 116 materials and chemistry research tasks with GPT-5, against 35.4% without the evolution mechanisms.<br>
  <sub>2025-12 · arXiv · Order 1 · Improves: Skills · Loop: closed · Materials, Chem · Evidence ○</sub>
- [**ThetaEvolve**: Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) · [code](https://github.com/ypwang61/ThetaEvolve)<br>
  Test-time RL lets an 8B open model set new best bounds (circle packing, autocorrelation); checkpoints transfer to unseen tasks.<br>
  <sub>2025-11 · ICML 2026 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ●</sub>
- [**Kosmos**: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [blog](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% of statements judged accurate; valuable findings scale linearly with cycles (to 20); 7 highlighted discoveries.<br>
  <sub>2025-11 · arXiv · Order 0 · Improves: WorldModel, Artifact · Loop: closed · Bio, Materials, General · Evidence ●</sub>
- [**AlphaResearch**: Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522)<br>
  Ideas screened by a simulated peer-review reward, then checked by execution: beats other discovery agents on 6 of 8 open problems and finds a best-known circle packing.<br>
  <sub>2025-11 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AlphaEvolve-Math**: [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864) · [code](https://github.com/google-deepmind/alphaevolve_repository_of_problems) · [project](https://google-deepmind.github.io/alphaevolve_repository_of_problems/) · [blog](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)<br>
  67 problems: most best-known constructions rediscovered, several improved; some generalized to all-n formulas; AlphaProof proofs.<br>
  <sub>2025-11 · PNAS 2026 · Order 0 · Improves: Artifact, Code · Loop: closed · Math · Evidence ●</sub>
- [**SR-Scientist**: Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661)<br>
  The LLM analyses data, writes the equation as code, submits it for evaluation and revises over a long horizon, then is trained further by RL: 6–35 points above baselines across four disciplines, with out-of-domain generalisation.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 · Improves: Weights · Loop: closed · Physics, Chem, Materials · Evidence ○</sub>
- **Sadikov 2025**: [LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design](https://arxiv.org/abs/2510.03650) · [code](https://github.com/hockeyguy123/openevolve-star-discrepancy)<br>
  LLM-guided program evolution for low-discrepancy designs: new best-known 2D point sets for N ≥ 40, improved 3D sets beyond the proven range (N > 8), and Sobol' parameters with lower rQMC error than Joe-Kuo's.<br>
  <sub>2025-10 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144)<br>
  Evolutionary search with an expert-guided cold start: 1976.3 on ALE-Bench, 43.56% on MLE-bench, up to 20× speed-ups on KernelBench, and new best results on several classical maths problems.<br>
  <sub>2025-10 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- [**CodeEvolve**: an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [code](https://github.com/inter-co/science-codeevolve)<br>
  Open island-model evolution: matches or beats AlphaEvolve's reported results on 5 of 9 problems and OpenEvolve and ShinkaEvolve on 6 of 9; with an open 30B coder it passes AlphaEvolve on both circle-packing instances at about a tenth of the cost.<br>
  <sub>2025-10 · EMNLP 2026 Findings · Order 0 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **ADRS**: [Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189) · [code](https://github.com/UCB-ADRS/ADRS) · [project](https://ucbskyadrs.github.io/)<br>
  Evolved systems algorithms beat human SOTA: up to 5.0x runtime gains or 50% cost cuts.<br>
  <sub>2025-10 · arXiv · Order 0 · Improves: Artifact, Code · Loop: partial · CS/ML · Evidence ○</sub>
- [**ShinkaEvolve**: Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [code](https://github.com/SakanaAI/ShinkaEvolve) · [project](https://sakanaai.github.io/ShinkaEvolve/) · [blog](https://sakana.ai/shinka-evolve/)<br>
  New SOTA 26-circle packing with ~150 samples; evolved AIME scaffolds, ALE-Bench gains, novel MoE load-balancing loss.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **SATLUTION**: [Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367)<br>
  Repository-scale evolution of C/C++ SAT solvers over about 70 cycles on 2024 benchmarks, with a rulebase that updates itself: on the unseen 2025 set its best solver solved 347 instances against 334 for the 2025 winner.<br>
  <sub>2025-09 · arXiv · Order 0 · Improves: Artifact, Code, Prompt · Loop: partial · CS/ML · Evidence ●</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve finds gadget reductions: MAX-4-CUT is NP-hard to approximate within 0.987 (was 0.9883) and metric TSP within 111/110 (was 117/116).<br>
  <sub>2025-09 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ●</sub>
- [**GeoEvolve**: Automating Geospatial Model Discovery via Multi-Agent Large Language Models](https://arxiv.org/abs/2509.21593)<br>
  Code evolution steered by retrieval from a geospatial knowledge base: kriging interpolation RMSE down 13-21%, uncertainty estimates from geospatial conformal prediction 17% better.<br>
  <sub>2025-09 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Earth · Evidence ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [project](https://google-research.github.io/era/) · [blog](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  LLM-guided tree search over research code that maximises a quality metric: 40 single-cell integration methods above the best human ones on a public leaderboard; 14 COVID-19 hospitalisation models better than the CDC ensemble.<br>
  <sub>2025-09 · Nature 2026 · Order 0 · Improves: Artifact, Code · Loop: closed · Bio, Medicine, Earth · Evidence ●</sub>
- [**DeepScientist**: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) · [code](https://github.com/ResearAI/DeepScientist)<br>
  ~5,000 ideas, ~1,100 validated, 20k GPU-hours; beats human SOTA on 3 tasks by 183.7%, 1.9%, 7.9%.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ●</sub>
- **Evo-MCTS**: [Automated Algorithmic Discovery for Scientific Computing through LLM-Guided Evolutionary Search: A Case Study in Gravitational-Wave Detection](https://arxiv.org/abs/2508.03661)<br>
  Evolutionary tree search over LLM-written gravitational-wave detection pipelines beats domain-specific methods by 20.2% and LLM optimization frameworks by 59.1% on MLGWSC-1, with fitness holding on an independent test set.<br>
  <sub>2025-08 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Physics · Evidence ○</sub>
- [**STELLA**: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004) · [code](https://github.com/zaixizhang/STELLA) · [project](https://stella-agent.app/)<br>
  HLE-Biomedicine accuracy nearly doubles with experience (~26%); LAB-Bench DBQA 54%, LitQA 63%.<br>
  <sub>2025-07 · arXiv · Order 1 · Improves: Prompt, Skills · Loop: closed · Bio · Evidence ○</sub>
- **SOAR**: [Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172) · [code](https://github.com/flowersteam/SOAR) · [blog](https://julienp.netlify.app/posts/soar/)<br>
  Hindsight fine-tuning on own search traces compounds across iterations and model sizes; 52% ARC-AGI public test.<br>
  <sub>2025-07 · ICML 2025 · Order 1 · Improves: Weights · Loop: closed · CS/ML · Evidence ●</sub>
- **SLDAgent**: [Can Language Models Discover Scaling Laws?](https://arxiv.org/abs/2507.21184)<br>
  Evolves the form of a scaling law together with its fitting code: the discovered laws extrapolate better than the established human ones on all 8 tasks.<br>
  <sub>2025-07 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ●</sub>
- **ASI-Arch**: [Neural Architecture Discovery via Autonomous Evolution](https://arxiv.org/abs/2507.18074) · [code](https://github.com/GAIR-NLP/ASI-Arch) · [project](https://gair-nlp.github.io/ASI-Arch/)<br>
  105 of 1,773 designs beat DeltaNet at 340M; at 1.3B the 5 finalists average +0.29 on 6 held-out benchmarks (one below baseline), one seed each.<br>
  <sub>2025-07 · COLM 2026 · Order 0 · Improves: Artifact, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- [**ML-Master**: Towards AI-for-AI via Integration of Exploration and Reasoning](https://arxiv.org/abs/2506.16499)<br>
  Memory scoped to share insights between parallel solution trajectories: 29.3% average medal rate on MLE-bench within 12 hours.<br>
  <sub>2025-06 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Genesys**: [Language Modeling by Language Models](https://arxiv.org/abs/2506.20249)<br>
  Architectures proposed, reviewed and pretrained up a ladder of scales (14M–350M): 1,062 of 1,162 designs verified by pretraining; the best beat GPT-2 and Mamba2 on 6 of 9 benchmarks.<br>
  <sub>2025-06 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**AutoDiscovery**: Open-ended Scientific Discovery via Bayesian Surprise](https://arxiv.org/abs/2507.00310)<br>
  Tree search over nested hypotheses, rewarded by the Bayesian surprise of executed analyses: 5–29% more discoveries than competing methods across 21 real datasets at a fixed budget.<br>
  <sub>2025-06 · NeurIPS 2025 · Order 0 · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
- [**AlphaEvolve**: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  Improved ~20% of 50+ open problems; 48-mult 4x4 complex matmul; 23% faster Gemini kernel cut its own LLM's training 1%.<br>
  <sub>2025-06 · arXiv · Order 0 · Improves: Artifact, Code, Prompt · Loop: closed · Math, CS/ML · Evidence ●</sub>
- [**R&D-Agent**: An LLM-Agent Framework Towards Autonomous Data Science](https://arxiv.org/abs/2505.14738) · [code](https://github.com/microsoft/RD-Agent)<br>
  Splits machine-learning engineering into research and development phases with six components: 35.1% any-medal rate on MLE-bench.<br>
  <sub>2025-05 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**PiFlow**: Principle-Aware Scientific Discovery with Multi-Agent Collaboration](https://arxiv.org/abs/2505.15047) · [code](https://github.com/amair-lab/PiFlow)<br>
  Hypothesis search treated as uncertainty reduction guided by scientific principles, with surrogate models as the experiment: discovery efficiency up 31.18-41.73% and solution quality up 12.47-31.72% over prior agents, 5.6x faster.<br>
  <sub>2025-05 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- [**OpenEvolve**: Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [blog](https://huggingface.co/blog/codelion/openevolve)<br>
  Reproduces AlphaEvolve circle packing (2.634 vs 2.635); engine behind ADRS and new exact Zarankiewicz numbers.<br>
  <sub>2025-05 · GitHub (software) · Order 0 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**MLE-STAR**: Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692) · [blog](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/)<br>
  Starts from models found by web search, then refines one code block at a time, chosen by ablation: medals in 64% of MLE-bench Lite competitions.<br>
  <sub>2025-05 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**ML-Agent**: Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)<br>
  Step-wise online RL on 9 ML tasks trains a 7B agent whose gains rise with training: about 16% average gain over the starting script on 10 held-out MLE-bench tasks, ahead of a 671B DeepSeek-R1 agent.<br>
  <sub>2025-05 · arXiv · Order 1 · Improves: Weights · Loop: closed · CS/ML · Evidence ●</sub>
- [**InternAgent**: When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [code](https://github.com/InternScience/InternAgent) · [project](https://discovery.intern-ai.org.cn/)<br>
  12 tasks; reaction yield 27.6→35.4% in 12h; enhancer activity 0.65→0.79 in 4h.<br>
  <sub>2025-05 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · Chem, Bio, CS/ML · Evidence ○</sub>
- [**CALM**: Co-evolution of Algorithms and Language Model for Automatic Heuristic Design](https://arxiv.org/abs/2505.12285)<br>
  The generator LLM is fine-tuned by RL on the quality of its own heuristics during evolution: a 4-bit 7B model on one 24 GB GPU beats methods that only steer prompts, even with much larger API models.<br>
  <sub>2025-05 · arXiv · Order 1 · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **PSL**: [Progressive Self-Learning for Domain Adaptation on Symbolic Regression of Integer Sequences](https://doi.org/10.1609/aaai.v39i2.32162)<br>
  Formulas verified on OEIS target sequences are fed back as training data each round; beats prior symbolic regression of integer sequences.<br>
  <sub>2025-04 · AAAI 2025 · Order 1 · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [code](https://github.com/CLAIRE-Labo/EvoTune) · [project](https://claire-labo.github.io/EvoTune/)<br>
  RL-tuned 1–3B LLMs beat FunSearch-style search on held-out bin packing, TSP, flatpack (e.g., gap 3.77→3.21).<br>
  <sub>2025-04 · COLM 2025 · Order 1 · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ●</sub>
- [**AI-Newton**: A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538) · [code](https://github.com/Science-Discovery/AI-Newton) · [blog](https://newsen.pku.edu.cn/news_events/news/research/15329.html)<br>
  From noisy multi-experiment mechanics data, no priors: rediscovers Newton's second law, energy conservation, universal gravitation.<br>
  <sub>2025-04 · arXiv · Order 1 · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- [**LLM-Feynman**: Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM-proposed formulas scored on fit, complexity and self-rated interpretability over 500 iterations: 90% of the harder Feynman formulas recovered at 10^-2 noise (AI-Feynman 55%), plus interpretable materials-science formulas.<br>
  <sub>2025-03 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Physics, Materials · Evidence ○</sub>
- [**CodeScientist**: End-to-End Semi-Automated Scientific Discovery with Code-based Experimentation](https://arxiv.org/abs/2503.22708)<br>
  Genetic search over papers and code blocks runs hundreds of experiments: 19 claimed discoveries, of which 6 were judged sound and incrementally novel after review, code review and replication.<br>
  <sub>2025-03 · ACL 2025 Findings · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**AgentRxiv**: Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102) · [code](https://github.com/SamuelSchmidgall/AgentLaboratory) · [project](https://agentrxiv.github.io/)<br>
  Building on prior agent preprints: +11.4% rel. MATH-500; shared labs +13.7%; transfers +3.3% to other benchmarks.<br>
  <sub>2025-03 · arXiv · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ●</sub>
- [**MatLLMSearch**: Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933) · [code](https://github.com/JingruG/MatLLMSearch)<br>
  Training-free LLM evolution: 78.38% metastable (ML potentials), 31.7% DFT-verified stable crystals; beats CrystalTextLLM.<br>
  <sub>2025-02 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- [**DiSciPLE**: Learning Interpretable Programs for Scientific Visual Discovery](https://arxiv.org/abs/2502.10060)<br>
  LLM-driven evolution of interpretable programs over visual data: 35% lower error than the closest black-box baseline for population density.<br>
  <sub>2025-02 · CVPR 2025 · Order 0 · Improves: Artifact · Loop: closed · Earth · Evidence ○</sub>
- [**AIDE**: AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) · [code](https://github.com/WecoAI/aideml) · [blog](https://www.weco.ai/blog/technical-report)<br>
  Tree search over ML code; best MLE-bench scaffold at its release (o1-preview: 16.9% Kaggle medals).<br>
  <sub>2025-02 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**Dolphin**: Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916) · [code](https://github.com/InternScience/Dolphin) · [project](https://alpha-innovator.github.io/Dolphin-project-page/)<br>
  Experiment feedback drives next-round ideas; continual gains, SOTA-comparable on 3D point classification.<br>
  <sub>2025-01 · ACL 2025 · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**ChemAgent**: Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590) · [code](https://github.com/gersteinlab/chemagent)<br>
  Self-updating memory library gives up to +46% (GPT-4) on four SciBench chemistry datasets.<br>
  <sub>2025-01 · ICLR 2025 · Order 1 · Improves: Memory · Loop: closed · Chem · Evidence ○</sub>
- [**PatternBoost**: Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) · [code](https://github.com/zawagner22/transformers_math_experiments) · [blog](https://quomodocumque.wordpress.com/2024/12/15/patternboost-yet-another-paper-about-math-and-ai/)<br>
  Alternating local search and transformer retraining on best constructions refuted a 30-year-old conjecture.<br>
  <sub>2024-11 · arXiv · Order 1 · Improves: Weights, Artifact · Loop: closed · Math · Evidence ●</sub>
- [**SELA**: Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/abs/2410.17238) · [code](https://github.com/geekan/MetaGPT)<br>
  Monte Carlo tree search over AutoML pipeline configurations, each node's experiment result fed back into the search: 65-80% win rate against each baseline across 20 ML datasets.<br>
  <sub>2024-10 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **LLM-EO**: [Generative Design of Functional Metal Complexes Utilizing the Internal Knowledge of Large Language Models](https://arxiv.org/abs/2410.18136)<br>
  LLMs as evolutionary operators over 1.37M xTB-scored Pd(II) complexes: 200 proposals recovered 8 of the top 20 HOMO-LUMO gaps, while a genetic algorithm and random search placed none in the top 200.<br>
  <sub>2024-10 · JACS 2025 · Order 0 · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [project](https://trishullab.github.io/lasr-web/)<br>
  Evolving concept library recovers 66/100 Feynman equations vs 59 for best prior; found new LLM scaling law.<br>
  <sub>2024-09 · NeurIPS 2024 · Order 1 · Improves: Artifact, Memory · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **MolLEO**: [Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976) · [code](https://github.com/zoom-wang112358/MOLLEO) · [project](https://molleo.github.io/)<br>
  LLM crossover/mutation beats Graph-GA on property, rediscovery and EGFR docking tasks with fewer oracle calls.<br>
  <sub>2024-06 · ICLR 2025 · Order 0 · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [code](https://github.com/PingchuanMa/SGA)<br>
  LLM proposes discrete laws/molecules, differentiable simulation fits parameters; novel constitutive laws and molecule designs.<br>
  <sub>2024-05 · ICML 2024 · Order 0 · Improves: Artifact · Loop: closed · Physics, Chem · Evidence ○</sub>
- [**LLM-SR**: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [code](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  Equation skeletons as programs, parameters fit to data; beats SR baselines on 4 benchmarks, especially out-of-domain.<br>
  <sub>2024-04 · ICLR 2025 · Order 0 · Improves: Artifact · Loop: closed · Physics, Bio, Materials · Evidence ○</sub>
- [**DS-Agent**: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) · [code](https://github.com/guosyjlu/DS-Agent)<br>
  Case-based reasoning over Kaggle insights solves all 12 development tasks with GPT-4; reusing solutions archived there raises one-pass rate by 36% on average on 18 unseen deployment tasks.<br>
  <sub>2024-02 · ICML 2024 · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **BoxLM**: [Automated Statistical Model Discovery with Language Models](https://arxiv.org/abs/2402.17879)<br>
  An LM proposes probabilistic programs and an LM critic reviews their fit each round: matches Automatic Statistician's test error on six time series and expert Stan models on four real datasets.<br>
  <sub>2024-02 · ICML 2024 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **EoH**: [Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051) · [code](https://github.com/FeiLiu36/EoH)<br>
  Co-evolving 'thoughts' and code beats FunSearch on online bin packing with far fewer LLM queries.<br>
  <sub>2024-01 · ICML 2024 · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [code](https://github.com/google-deepmind/funsearch) · [blog](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  Largest known cap set in dimension 8 (512); bin-packing heuristics beat best-fit on unseen instances.<br>
  <sub>2023-12 · Nature 2023 · Order 0 · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ●</sub>
- **Mehrabian et al. 2023**: [Finding Increasingly Large Extremal Graphs with AlphaZero and Tabu Search](https://arxiv.org/abs/2311.03583)<br>
  Curriculum carries the best graphs and the trained network to larger sizes: new lower bounds for an Erdős extremal problem (no 3- or 4-cycles).<br>
  <sub>2023-11 · IJCAI 2024 · Order 1 · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2022**: [Learning Program Synthesis for Integer Sequences from Scratch](https://arxiv.org/abs/2202.11908) · [code](https://github.com/barakeel/oeis-synthesis)<br>
  Self-learning tree search, trained only on its own verified programs: 27,987 OEIS sequences solved with no human-written examples.<br>
  <sub>2022-02 · AAAI 2023 · Order 1 · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  Bayesian active learning on first-principles singlet-triplet gaps screened 7 million molecules, cut model error to 0.090 eV and flagged 5,357 candidates; four synthesized ones matched or beat commercial photosensitizers.<br>
  <sub>2021-11 · JACS 2021 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○</sub>
- [**AutoML-Zero**: Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)<br>
  Evolution from basic math operations rediscovers backprop-trained two-layer nets; the best evolved algorithm scores 84.06% vs 82.22% for a tuned two-layer net on held-out binary CIFAR-10 and transfers to SVHN and ImageNet.<br>
  <sub>2020-03 · ICML 2020 · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ●</sub>
- **Melnikov et al. 2018**: [Active learning machine learns to create new quantum experiments](https://arxiv.org/abs/1706.00868)<br>
  A projective-simulation agent placing optical elements in simulation learned (3,3,3) entangled-state setups only after first learning (3,3,2) ones, found many more useful setups than random search and rediscovered the parity sorter.<br>
  <sub>2017-06 · PNAS 2018 · Order 1 · Improves: Memory, Skills · Loop: closed · Physics · Evidence ○</sub>
<!-- END:l2 -->

## L3: Laboratory loops

The verifier is a physical experiment run by a robotic or human-operated laboratory. Rounds are slow and costly, and most systems use them to optimize samples rather than to improve themselves.

<!-- BEGIN:l3 -->
- [**LabApprentice**: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)<br>
  Skill store grown across runs cut agent-robot time 22–59%; empty-store controls took 1.6–3.5x longer.<br>
  <sub>2026-11 · arXiv · Order 2 · Improves: Skills, Code, Memory · Loop: closed · Chem, Materials · Evidence ●</sub>
- **FLEX**: [Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689) · [code](https://github.com/AI4QC/FLEX)<br>
  LLMs pick battery additives from 24,327 candidates, experts choose what to test, and results feed back without retraining: two additives keep at least 78.9% capacity after 80 cycles at 4.7 V, against 11.3% for the base electrolyte.<br>
  <sub>2026-11 · arXiv · Order 0 · Improves: Artifact · Loop: partial · Chem, Materials · Evidence ○</sub>
- **Zhao et al. 2026**: [Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](https://doi.org/10.1021/jacs.6c13252)<br>
  An LLM fused three literatures into a hydrogen-bonding hypothesis and refined it over six loops on an automated platform: 31 Pt@UiO-67 variants, best H2 rate 2.33 mmol/g/h, 36-fold over the parent MOF.<br>
  <sub>2026-09 · JACS 2026 · Order 0 · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ○</sub>
- **SynAgent**: [Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)<br>
  Agents run thin-film deposition and keep a revisable model of the process as the main output: in 18 experiments they find an abrupt crystallisation threshold and a 650–690 °C growth window for LiCoO2(001).<br>
  <sub>2026-09 · arXiv · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ○</sub>
- [**LabEvolver**: Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [code](https://github.com/AndyGao6186/LabEvolver) · [project](https://andygao6186.github.io/LabEvolver/)<br>
  Trajectories distilled into reusable skills: pH-regulation time −48.2%, safety-gate intercepts −60.0%.<br>
  <sub>2026-07 · arXiv · Order 1 · Improves: Memory, Skills · Loop: partial · Chem, Bio · Evidence ●</sub>
- [**SPACESHIP**: Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [code](https://github.com/KIST-CSRC/SPACESHIP)<br>
  Robotic Au nanoparticle and nanorod synthesis mapped the synthesizable region to 90% accuracy in 23 experiments against a 512-run grid; a model pretrained on one hot plate regained 90% on another in 14 cycles.<br>
  <sub>2026-04 · JACS 2026 · Order 1 · Improves: Artifact, WorldModel, Weights · Loop: closed · Materials, Chem · Evidence ●</sub>
- **Qiushi Discovery Engine**: [End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)<br>
  An agent running a real optical bench reproduces a transmission-matrix experiment, then proposes and experimentally confirms an optical bilinear interaction not reported before.<br>
  <sub>2026-04 · arXiv · Order 1 · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  An agent combines atomic-scale models with language-model reasoning to choose synthesis targets: four new superconductors made and confirmed, with Tc from 2.5 to 6.5 K.<br>
  <sub>2026-04 · ICML 2026 · Order 0 · Improves: Artifact · Loop: open · Materials, Physics · Evidence ○</sub>
- **A-Lab GPSS**: [Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957) · [code](https://github.com/CederGroupHub/alab_gpss_public)<br>
  352-sample glovebox campaign: hit rate for conductive pure spinels rose from 1.33% to 5.33% across the run.<br>
  <sub>2026-04 · arXiv · Order 0 · Improves: Artifact · Loop: closed · Materials · Evidence ●</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT deep research planned 96-well batches from literature and prior PXRD: best TpPa-SO3H crystallinity index rose over three batches to 3.70 (human-designed baseline 3.10), and 381% over four batches for new COF-2000.<br>
  <sub>2026-02 · JACS 2026 · Order 0 · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ●</sub>
- **GPT-5 autonomous lab**: [Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](https://doi.org/10.64898/2026.02.05.703998) · [blog](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/)<br>
  Six closed-loop cycles, 36,000+ reaction compositions on 580 plates; protein production cost down about 40%.<br>
  <sub>2026-02 · bioRxiv · Order 0 · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
- **Yu et al. 2026b**: [Optimizing toward Discovery: AI-Driven Exploration of Lewis Acid–Base Catalysts for PET Glycolysis](https://doi.org/10.1021/jacs.5c20630)<br>
  Bayesian optimization over LLM embeddings searched 11,160 catalyst pairs on an automated AI-Chemist platform, then LLM hypotheses guided human-led extrapolation: zinc pivalate with a diamine gave 95% BHET in 20 min, also on post-consumer PET.<br>
  <sub>2026-01 · JACS 2026 · Order 0 · Improves: Artifact, WorldModel · Loop: partial · Chem · Evidence ○</sub>
- **Kim et al. 2026**: [Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](https://doi.org/10.1021/jacs.5c03875)<br>
  A droplet-flow reactor with in situ SAXS/WAXS and Gaussian-process optimization ran 365 experiments over about 19,000 recipes, steering citrate Au nanoparticles to 4–60 nm with crystallite size tunable at fixed diameter.<br>
  <sub>2025-12 · JACS 2026 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Polybot (electrochromic)**: [Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](https://doi.org/10.1021/jacs.5c12241)<br>
  LLM-assisted literature mining and a physics-informed copolymer model drove robotic synthesis: within 72 h the system made electrochromic polymers with previously unreported target colors, tuning three-monomer compositions in 5% steps.<br>
  <sub>2025-11 · JACS 2025 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **CRESt**: [A multimodal robotic platform for multi-element electrocatalyst discovery](https://doi.org/10.1038/s41586-025-09640-5) · [code](https://github.com/zhang21mit/CRESt) · [blog](https://news.mit.edu/2025/ai-system-learns-many-types-scientific-information-and-runs-experiments-discovering-new-materials-0925)<br>
  900+ chemistries, 3,500 electrochemical tests; 8-element catalyst with 9.3x power density per cost vs. palladium.<br>
  <sub>2025-09 · Nature 2025 · Order 0 · Improves: Artifact, Memory, WorldModel · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [code](https://github.com/AdvancedPhotonSource/CALMS)<br>
  Teachable agents store operator corrections in vector memory and reuse them on new X-ray nanoprobe and robotic-station tasks.<br>
  <sub>2025-08 · npj Computational Materials 2026 · Order 1 · Improves: Memory, Skills · Loop: open · Materials, Physics · Evidence ○</sub>
- **AutoDNA**: [An AI-native experimental laboratory for autonomous biomolecular operations](https://doi.org/10.1038/s41586-026-11228-6) · [code](https://github.com/IPADS-X/AutoDNA)<br>
  20+ instrument types, 11,000+ steps; matched expert-optimized enzymatic DNA synthesis yields with 3.2x faster concurrency.<br>
  <sub>2025-07 · Nature 2026 · Order 1 · Improves: Artifact, Skills · Loop: closed · Bio · Evidence ●</sub>
- [**OriGene**: A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [code](https://github.com/GENTEL-lab/OriGene)<br>
  Nominated GPR160 (liver) and ARG2 (colorectal) targets with anti-tumor activity in patient-derived organoids.<br>
  <sub>2025-06 · bioRxiv · Order 1 · Improves: Prompt, Skills · Loop: open · Bio, Medicine · Evidence ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [code](https://github.com/Future-House/robin) · [blog](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  Lab-in-the-loop rounds proposed and validated ripasudil for dry AMD, then an RNA-seq follow-up implicating ABCA1.<br>
  <sub>2025-05 · Nature 2026 · Order 0 · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ●</sub>
- [**LUMI-lab**: A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [code](https://github.com/bowenli-lab/LUMI-lab) · [blog](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  1,700+ lipid nanoparticles made and screened; model updated by its own robotic rounds; LUMI-6 gave 20.3% lung gene editing in mice.<br>
  <sub>2025-02 · Cell 2026 · Order 1 · Improves: Artifact, Weights · Loop: closed · Bio, Medicine · Evidence ●</sub>
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [blog](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  Four rounds in 4 weeks, <500 variants each: 90-fold AtHMT substrate preference, 26-fold YmPhytase activity.<br>
  <sub>2025-02 · Nature Communications 2025 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Bio, Chem · Evidence ●</sub>
- **k-agents**: [Automating quantum computing laboratory experiments with an agent-based AI framework](https://doi.org/10.1016/j.patter.2025.101372) · [blog](https://www.physics.ox.ac.uk/news/developing-ai-agents-self-driving-quantum-laboratories)<br>
  Agent state machines ran a superconducting processor for hours, producing entangled states at human-level performance.<br>
  <sub>2024-12 · Patterns 2025 · Order 0 · Improves: Artifact, Skills · Loop: closed · Physics · Evidence ○</sub>
- [**The Virtual Lab** of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [code](https://github.com/zou-group/virtual-lab) · [blog](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  Agent team built its own design pipeline and 92 nanobodies; two bound JN.1/KP.3 and ancestral spike.<br>
  <sub>2024-11 · Nature 2025 · Order 0 · Improves: Artifact, Code · Loop: open · Bio, Medicine · Evidence ○</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  An XGBoost classifier was retrained on 10 uncertainty-picked robotic reactions per cycle for 18 cycles (F1 from 0.67 to above 0.8); the search found nine new POMOFs, with every synthesis recorded in χDL.<br>
  <sub>2024-10 · JACS 2024 · Order 0 · Improves: Artifact, WorldModel · Loop: partial · Materials, Chem · Evidence ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [code](https://github.com/SINGROUP/AutoOSS)<br>
  An online SAC agent tuned STM tip pulses to debrominate porphyrins on Au(111): success rate rose from 0.43 to 0.62 after 60 of 328 episodes; one learned setting reached 0.8 on 49 molecules.<br>
  <sub>2024-09 · JACS 2025 · Order 0 · Improves: Artifact, Weights · Loop: closed · Chem, Physics · Evidence ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [code](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  On-board Llama-3.1-70B agent hierarchy ran six tasks up to functional-material discovery, then moved to a new robotic lab.<br>
  <sub>2024-07 · JACS 2025 · Order 0 · Improves: Artifact, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [blog](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  Cloud planner ran closed-loop synthesis and characterization across distributed labs to discover organic laser emitters.<br>
  <sub>2024-05 · Science 2024 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ●</sub>
- **Coscientist**: [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [code](https://github.com/gomesgroup/coscientist) · [blog](https://www.cmu.edu/news/stories/archives/2023/december/cmu-designed-artificially-intelligent-coscientist-automates-scientific-discovery)<br>
  GPT-4 read hardware docs, wrote code and ran Suzuki/Sonogashira couplings on a liquid handler and cloud lab.<br>
  <sub>2023-12 · Nature 2023 · Order 0 · Improves: Artifact, Code · Loop: partial · Chem · Evidence ○</sub>
- **A-Lab**: [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [code](https://github.com/CederGroupHub/alabos)<br>
  41 compounds from 58 targets in 17 days; recipes from literature-trained models, refined by active learning (title amended 2026).<br>
  <sub>2023-11 · Nature 2023 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ●</sub>
- **SAMPLE**: [Self-driving laboratories to autonomously navigate the protein fitness landscape](https://doi.org/10.1038/s44286-023-00002-4) · [blog](https://www.glbrc.org/news/self-driving-lab-speeds-protein-discovery-process)<br>
  Four autonomous agents each converged on glycoside hydrolases at least 12 °C more thermostable than the start.<br>
  <sub>2023-05 · Nature Chemical Engineering 2024 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Bio · Evidence ●</sub>
- [**BacterAI** maps microbial metabolism without prior knowledge](https://doi.org/10.1038/s41564-023-01376-0) · [code](https://github.com/jensenlab/BacterAI)<br>
  Learned amino-acid needs of two streptococci from scratch; transfer learning sped up new media design (up to 39 ingredients).<br>
  <sub>2023-05 · Nature Microbiology 2023 · Order 1 · Improves: WorldModel, Weights · Loop: closed · Bio · Evidence ●</sub>
- **Mehr et al. 2023**: [Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](https://doi.org/10.1073/pnas.2220045120) · [code](https://github.com/croningp/chem_oracle)<br>
  The robot runs whichever reaction would most change a Bayesian model of reactivity; over 550 reactions the model rediscovered eight named reactions, including Suzuki, Heck and Wittig.<br>
  <sub>2023-04 · PNAS 2023 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Chem · Evidence ○</sub>
- [**AlphaFlow**: autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [code](https://github.com/AbolhasaniLab/AlphaFlow) · [blog](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  RL in a microdroplet reactor discovered a novel cALD shell-growth route (up to 40 parameters) beating conventional sequences.<br>
  <sub>2023-03 · Nature Communications 2023 · Order 0 · Improves: Artifact, Weights, WorldModel · Loop: closed · Chem, Materials · Evidence ●</sub>
- **Mobile robotic chemist**: [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [blog](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/)<br>
  688 autonomous experiments over 8 days found photocatalyst mixtures 6x more active than initial formulations.<br>
  <sub>2020-07 · Nature 2020 · Order 0 · Improves: Artifact · Loop: closed · Chem, Materials · Evidence ●</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [blog](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  QSAR-learning screen cycles beat standard screening economically; found TNP-470 inhibits P. vivax DHFR.<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · Order 0 · Improves: Artifact, WorldModel · Loop: closed · Bio, Medicine · Evidence ●</sub>
- **Adam**: [The Automation of Science](https://doi.org/10.1126/science.1165620) · [blog](https://www.aber.ac.uk/en/news/archive/2009/april/title-77781-en.html)<br>
  Robot autonomously formed and tested 20 yeast gene-function hypotheses (13 orphan enzymes); conclusions confirmed manually.<br>
  <sub>2009-04 · Science 2009 · Order 0 · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
<!-- END:l3 -->

## L4: Judgment-driven research agents

End-to-end research agents whose loop is driven mainly by language-model reviewers, learned judges or human experts. Their coverage is broad and their grounding is weak, so the evidence mark deserves particular attention.

<!-- BEGIN:l4 -->
- [**Bolzano**: From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  Parallel provers and a verifier agent share a readable research state; run without problem-specific guidance on about 3,800 open problems, it solved about 200 and answered four questions from STOC 2026 papers, confirmed by their authors.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**AppliedScientist**: Automated Scientific Revision Through Iterative AI Reviewing](https://arxiv.org/abs/2609.14738) · [project](https://theappliedscientist.github.io/)<br>
  Reviewer-guided revision fixes 85.3% (128/150) execution weaknesses but only 11.1% (2/18) idea weaknesses.<br>
  <sub>2026-09 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**PaperGym**: Rubric-Centered Evolution for Research-Plan Generation](https://arxiv.org/abs/2608.31119) · [code](https://github.com/ZJU-REAL/PaperGym) · [project](https://zju-real.github.io/PaperGym/)<br>
  Rubric-reward OPSD+GRPO: +4.8–5.6 five-benchmark avg; Qwen3-8B reaches 73.48 on ResearchQA; leakage 3.7%.<br>
  <sub>2026-08 · arXiv · Order 1 · Improves: Weights · Loop: closed · General · Evidence ○</sub>
- [**NanoResearch**: Co-Evolving Skills, Memory, and Policy for Personalized Research Automation](https://arxiv.org/abs/2605.10813) · [code](https://github.com/OpenRaiser/NanoResearch)<br>
  Over 3 cycles performance 0.684→0.755, cost/topic $4.16→$1.43 (−65.6%); same topics, no held-out split.<br>
  <sub>2026-05 · arXiv · Order 1 · Improves: Skills, Memory, Weights · Loop: partial · General · Evidence ○</sub>
- [**EvoScientist**: Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) · [code](https://github.com/EvoScientist/EvoScientist) · [project](https://evoscientist.ai/)<br>
  Code-execution success 34.4%→44.6% after evolution; 82.5% human-judged novelty win rate; 6/6 papers accepted at ICAIS 2025.<br>
  <sub>2026-03 · arXiv · Order 1 · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AI Scientist (Nature)**: [Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-nature/)<br>
  Automated Reviewer 69% balanced accuracy (human-level); paper quality rises with stronger foundation models.<br>
  <sub>2026-03 · Nature 2026 · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- [**S1-NexusAgent**: a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [code](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1 with Claude-4.5 (prior best 66.9, different backbone); ablations cover the dual loop and SFT/RL only, never the skill self-evolution.<br>
  <sub>2026-02 · arXiv · Order 1 · Improves: Skills · Loop: closed · Bio, Chem, Materials · Evidence ○</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  Experts prefer RL-tuned Qwen3-30B-A3B plans for 70% of goals; 12–22% relative gains, cross-domain transfer.<br>
  <sub>2025-12 · ICML 2026 · Order 1 · Improves: Weights · Loop: closed · CS/ML, Medicine · Evidence ●</sub>
- [**DeepSeekMath-V2**: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) · [code](https://github.com/deepseek-ai/DeepSeek-Math-V2)<br>
  Verifier-rewarded generator; verifier retrained on self-labeled hard proofs: IMO 2025 gold-level, Putnam 2024 118/120.<br>
  <sub>2025-11 · arXiv · Order 1 · Improves: Weights, Verifier · Loop: partial · Math · Evidence ○</sub>
- **AI Scientist-v2**: [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-first-publication/)<br>
  1 of 3 fully AI-generated papers averaged 6.33 at an ICLR 2025 workshop, above acceptance threshold.<br>
  <sub>2025-04 · arXiv · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  Tournament Elo/quality rises with test-time compute; AML drug-repurposing candidates validated in vitro.<br>
  <sub>2025-02 · Nature 2026 · Order 0 · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ●</sub>
- [**rStar-Math**: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) · [code](https://github.com/microsoft/rStar)<br>
  4 self-evolution rounds (7B): MATH 58.8% → 89.4%; AIME 2024 0% → 50.0%.<br>
  <sub>2025-01 · ICML 2025 · Order 1 · Improves: Weights, Verifier · Loop: closed · Math · Evidence ●</sub>
- **VirSci**: [Many Heads Are Better Than One: Improved Scientific Idea Generation by A LLM-Based Multi-Agent System](https://arxiv.org/abs/2410.09403) · [code](https://github.com/InternScience/Virtual-Scientists) · [project](https://renqichen.github.io/Virtual-Scientists/)<br>
  Multi-agent team generate–evaluate–refine loop beats prior single-agent SOTA on idea novelty.<br>
  <sub>2024-10 · ACL 2025 · Order 0 · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
- [**MOOSE-Chem**: Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076) · [code](https://github.com/ZonglinY/MOOSE-Chem)<br>
  Rediscovers many hypotheses of 51 post-Jan-2024 chemistry papers with high ground-truth similarity.<br>
  <sub>2024-10 · ICLR 2025 · Order 0 · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- [**CycleResearcher**: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) · [code](https://github.com/zhu-minjun/Researcher)<br>
  CycleReviewer cuts MAE 26.89% vs individual humans; papers score 5.36 (human preprints 5.24, accepted 5.69).<br>
  <sub>2024-10 · ICLR 2025 · Order 1 · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- [**The AI Scientist**: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [code](https://github.com/SakanaAI/AI-Scientist) · [blog](https://sakana.ai/ai-scientist/)<br>
  Idea→code→paper→review at <$15/paper; some papers exceed acceptance threshold per near-human automated reviewer.<br>
  <sub>2024-08 · arXiv · Order 0 · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **DiscoPOP**: [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414) · [code](https://github.com/luchris429/DiscoPOP)<br>
  GPT-4 iteratively writes preference-optimization losses scored by MT-Bench; the discovered DiscoPOP loss raises held-out AlpacaEval 2.0 win rate vs GPT-4 from 11.23% (DPO) to 13.21% but trails slightly on summarization.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 0 · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- [**ResearchAgent**: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) · [code](https://github.com/JinheonBaek/ResearchAgent)<br>
  Ideas iteratively refined by human-aligned LLM ReviewingAgents beat baselines on novelty, clarity, validity.<br>
  <sub>2024-04 · NAACL 2025 · Order 0 · Improves: Artifact · Loop: closed · General · Evidence ○</sub>
<!-- END:l4 -->

## Meta-level: improving the research agent

Systems in which the research or coding agent's own code, prompts, workflow or weights are optimized, and in which the improved agent usually carries out the next round. This is recursive self-improvement in the narrow sense. So far it has been tested mainly on machine-learning and software tasks.

<!-- BEGIN:meta -->
- **ELITE**: [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)<br>
  Keeps self-modifications by reading their code, with zero task evaluations: SWE-bench Pro 60.0% → 85.6% (DGM 86.7%) and, unlike DGM, gains on held-out Verified (64.0% → 73.3%) and Polyglot (64.0% → 69.3%).<br>
  <sub>2026-11 · arXiv · Order 2 · Improves: Code · Verifier: L4 L2 · Loop: closed · CS/ML · Evidence ●</sub>
- **LM2LM**: [Language Models Learn to Improve Language Models](https://arxiv.org/abs/2610.23344)<br>
  The proposer is trained by RL against a research world model that is refreshed with real training runs: on held-out tasks in eight LM-development environments a 27B model beats a frontier model given 300 real records, at 33% lower data cost.<br>
  <sub>2026-10 · arXiv · Order 1 · Improves: Weights · Verifier: L2 L4 · Loop: closed · CS/ML · Evidence ●</sub>
- [**Evo²**: Evolving the Evolver through Weight-Harness Co-Evolution](https://arxiv.org/abs/2610.13025)<br>
  One policy writes and critiques harness edits and is retrained on their outcomes: held-out Polyglot 82.1% (GEA 62.6%), SWE-bench Verified 48.3% (HGM 41.0%); its harnesses transfer best in five of six cross-benchmark directions.<br>
  <sub>2026-10 · arXiv · Order 2 · Improves: Code, Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- [**Dream-RSI**: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858)<br>
  Exploration policy rewritten offline against replays of past discovery trees: on six held-out Lasso datasets the discovered solver runs in 2931 ms vs 3587 ms under fixed exploration, using 317 vs 550 agent calls.<br>
  <sub>2026-09 · arXiv · Order 1 · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [blog](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  Main run: a fixed outer agent rewrites the research agent; 7/99 rewrites kept, score 0.703→0.778 (human-built 0.749); transfers incl. WeatherBench 2.<br>
  <sub>2026-09 · arXiv · Order 1 · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML, Earth · Evidence ●</sub>
- [**Metaⁿ**: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [code](https://github.com/minnesotanlp/meta-n)<br>
  A fixed meta-operation writes each new layer (pre-process and helper library) from the traces of the stack below: the only system to solve any held-out ARC-AGI-2 task; held-out CO-Bench +0.168 over OpenEvolve.<br>
  <sub>2026-08 · NeurIPS 2026 · Order 1 · Improves: Code, Skills · Verifier: L2 · Loop: closed · Math, CS/ML, General · Evidence ●</sub>
- **RHI**: [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)<br>
  On 30 synthetic ML research tasks, one or two LLM-judged harness revisions let lower-effort Claude agents beat max-effort and ultracode settings, at up to 60% lower inference cost.<br>
  <sub>2026-07 · arXiv · Order 1 · Improves: Prompt · Verifier: L4 · Loop: closed · CS/ML · Evidence ○</sub>
- [**Frontis-MA1**: Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) · [code](https://github.com/FrontisAI/OpenRSI) · [project](https://frontisai.github.io/OpenRSI/)<br>
  35B model: MLE-Bench Lite medals 39.4%→60.6%; held-out NatureBench Lite 50%→70%.<br>
  <sub>2026-07 · arXiv · Order 1 · Improves: Weights · Verifier: L2 · Loop: partial · CS/ML · Evidence ○</sub>
- [**Self-Harness**: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) · [code](https://github.com/qzzqzzb/Self-Harness)<br>
  Held-out Terminal-Bench-2.0 40.5%→61.9%; held-out gains on all 9 model–benchmark pairs.<br>
  <sub>2026-06 · arXiv · Order 2 · Improves: Code, Prompt · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- **RQGM**: [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) · [project](https://mlsys.cst.cam.ac.uk/publications/iacob2026-red-queen/) · [blog](https://www.cst.cam.ac.uk/news/red-queen-hypothesis-new-way-forward-self-improving-ai)<br>
  Co-evolved reviewer: 82.1% vs 75.0% on held-out DeepSWE; paper-writers get 1.78–1.86× higher judged acceptance.<br>
  <sub>2026-06 · arXiv · Order 2 · Improves: Code, Verifier · Verifier: L4 L2 · Loop: closed · CS/ML, Math, General · Evidence ○</sub>
- [**EvoTrainer**: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)<br>
  A trainer agent revises its own diagnostics and keeps reusable skills while running RL: SWE-9B 38.16% vs 33.77% for the human-engineered recipe; its audit caught a 48.80% score gained by reading reference patches from Git history.<br>
  <sub>2026-06 · arXiv · Order 2 · Improves: Weights, Skills, Verifier · Verifier: L2 · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **AEvo**: [Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)<br>
  A meta-agent edits the evolution procedure rather than proposing candidates: Terminal-Bench 53.8 vs 44.3 and ARC-AGI-2 47.0 vs 36.0 for the strongest of five baselines; best or tied-best on circle packing, autocorrelation and kernel tasks.<br>
  <sub>2026-05 · arXiv · Order 1 · Improves: Code, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- [**Escher-Loop**: Mutual Evolution by Closed-Loop Self-Referential Optimization](https://arxiv.org/abs/2604.23472)<br>
  Optimizer prompts evolve alongside the programs they improve and are ranked by their offspring's scores: within 10M tokens, normalized 11-D kissing-number score 0.963 vs 0.786 for OpenEvolve, circle packing 0.987 vs 0.961.<br>
  <sub>2026-04 · arXiv · Order 2 · Improves: Prompt, Code · Verifier: L2 · Loop: closed · Math · Evidence ○</sub>
- [**Meta-Harness**: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)<br>
  An agentic proposer searches harness code with full access to past code, scores and traces: one discovered harness raises accuracy on 200 IMO-level problems by 4.7 points on average across five held-out models.<br>
  <sub>2026-03 · arXiv · Order 1 · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ●</sub>
- [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [code](https://github.com/facebookresearch/Hyperagents)<br>
  Improvement procedure itself is editable; transferred meta-agents reach imp@50 0.630 on unseen Olympiad grading vs 0.0 for DGM.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 2 · Improves: Code, Memory · Verifier: L2 L4 · Loop: closed · CS/ML, Math, General · Evidence ●</sub>
- [**Bilevel Autoresearch**: Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420)<br>
  Outer loop injects new search mechanisms; 5× gain on a GPT-pretraining autoresearch task (val_bpb −0.045 vs −0.009).<br>
  <sub>2026-03 · arXiv · Order 1 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **GEA**: [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) · [code](https://github.com/UCSB-AI/GEA) · [project](https://group-evolving-agents.github.io/)<br>
  SWE-bench Verified 71.0% vs 56.7%, Polyglot 88.3% vs 68.3% over prior self-evolving SOTA.<br>
  <sub>2026-02 · COLM 2026 · Order 2 · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- **Si et al. 2026**: [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher)<br>
  Executor runs LLM ideas on GPUs; search finds post-training method at 69.4% vs GRPO 48.0%; RL ideator mode-collapses.<br>
  <sub>2026-01 · ICML 2026 · Order 1 · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **SSR**: [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552)<br>
  One agent injects and repairs bugs: +10.4 SWE-bench Verified, +7.8 SWE-Bench Pro; beats human-data baseline.<br>
  <sub>2025-12 · ICML 2026 · Order 2 · Improves: Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- [**Live-SWE-agent**: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) · [code](https://github.com/OpenAutoCoder/live-swe-agent) · [project](https://live-swe-agent.github.io/)<br>
  Builds its own tools mid-task (discarded after): SWE-bench Verified 77.4% vs 74.2% mini-SWE-agent.<br>
  <sub>2025-11 · arXiv · Order 0 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **HGM**: [Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614) · [code](https://github.com/metauto-ai/HGM)<br>
  SWE-bench Verified 53.2%→61.4%; transferred to GPT-5, 57.0% on SWE-bench Lite (best human-engineered 56.7%).<br>
  <sub>2025-10 · ICLR 2026 · Order 2 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- **AIRA-dojo**: [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554) · [code](https://github.com/facebookresearch/aira-dojo)<br>
  Pairing search policy with operator set lifts MLE-bench Lite medal rate 39.6%→47.7%.<br>
  <sub>2025-07 · NeurIPS 2025 (spotlight) · Order 0 · Improves: Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [code](https://github.com/jennyzzt/dgm) · [blog](https://sakana.ai/dgm/)<br>
  SWE-bench 20.0%→50.0%, Polyglot 14.2%→30.7%; beats no-self-improvement and no-open-endedness ablations.<br>
  <sub>2025-05 · ICLR 2026 · Order 2 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
- **SICA**: [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) · [code](https://github.com/MaximeRobeyns/self_improving_coding_agent)<br>
  Agent edits its own codebase: 17%→53% on a random SWE-bench Verified subset.<br>
  <sub>2025-04 · ICLR 2025 Workshop (SSI-FM, oral) · Order 2 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **Self-Developing**: [Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://arxiv.org/abs/2410.15639)<br>
  A generator retrained by DPO on its own scored merging code for three rounds lifts the seed model's GSM8k from 70.1% to 76.1% (Task Arithmetic 71.9%); +7.4% on unseen merge candidates.<br>
  <sub>2024-10 · NAACL 2025 · Order 1 · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- [**Gödel Agent**: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) · [code](https://github.com/Arvid-pku/Godel_Agent)<br>
  Rewrites its own logic incl. its self-improvement routine: MGSM 64.2% vs 53.4% (ADAS).<br>
  <sub>2024-10 · ACL 2025 · Order 2 · Improves: Code · Verifier: L2 · Loop: closed · Math, General · Evidence ○</sub>
- **ADAS**: [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) · [code](https://github.com/ShengranHu/ADAS) · [project](https://www.shengranhu.com/ADAS/)<br>
  Meta Agent Search beats best hand-designed agents: DROP F1 +13.6, MGSM +14.4; GSM8K transfer +25.9.<br>
  <sub>2024-08 · ICLR 2025 · Order 1 · Improves: Code · Verifier: L2 · Loop: closed · General, Math · Evidence ●</sub>
- **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) · [code](https://github.com/microsoft/stop)<br>
  GPT-4 improver improves itself over 4 rounds; transfers to unseen tasks, e.g. 3-SAT 21.2%→75.1%; degrades with weaker LLMs.<br>
  <sub>2023-10 · COLM 2024 · Order 2 · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ●</sub>
<!-- END:meta -->

## Precursors

Influential ideas and systems that do not form a persistent improvement loop under our criteria but on which much of the work above builds.

<!-- BEGIN:precursors -->
- **SELFWRITE**: [Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement](https://arxiv.org/abs/2611.29513)<br>
  Each edited model writes the next weight edit: order 2 on weights, so far with small gains.<br>
  <sub>2026-11 · arXiv</sub>
- **Aletheia**: [Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177) · [blog](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/)<br>
  Generate–verify–revise math research agent with a natural-language verifier; nothing persists across problems.<br>
  <sub>2026-02 · arXiv</sub>
- [**Jr. AI Scientist** and Its Risk Report: Autonomous Scientific Exploration from a Baseline Paper](https://arxiv.org/abs/2511.04583) · [code](https://github.com/Agent4Science-UTokyo/Jr.AI-Scientist)<br>
  Extends real papers; candid risk audit of AI-scientist failure modes.<br>
  <sub>2025-11 · TMLR 2026</sub>
- [**Agent0**: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) · [code](https://github.com/aiming-lab/Agent0) · [project](https://aiming-lab.github.io/Agent0/)<br>
  Curriculum agent and tool-using executor co-evolve from zero data.<br>
  <sub>2025-11 · COLM 2026</sub>
- [**R-Zero**: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004)<br>
  A challenger and a solver co-evolve from one base model with no external data or verifier, showing how far self-generated curricula go without ground truth.<br>
  <sub>2025-08 · arXiv</sub>
- **SEAL**: [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) · [code](https://github.com/Continual-Intelligence/SEAL) · [project](https://jyopari.github.io/posts/seal)<br>
  The model learns to write its own fine-tuning data and update directives.<br>
  <sub>2025-06 · NeurIPS 2025</sub>
- [**AI-Researcher**: Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705) · [code](https://github.com/HKUDS/AI-Researcher) · [project](https://autoresearcher.github.io/)<br>
  Full literature→implementation→manuscript pipeline plus Scientist-Bench.<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- [**Absolute Zero**: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) · [code](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) · [project](https://andrewzh112.github.io/absolute-zero-reasoner/)<br>
  Proposes its own code-verified tasks from zero data; the task proposer improves too.<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- [**TTRL**: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) · [code](https://github.com/PRIME-RL/TTRL)<br>
  RL on unlabeled test data with majority vote as the reward; a clear case of improvement driven by the model's own consensus rather than an external check.<br>
  <sub>2025-04 · arXiv</sub>
- [**Zochi** Technical Report](https://github.com/IntologyAI/Zochi/blob/main/Zochi_Technical_Report.pdf) · [code](https://github.com/IntologyAI/Zochi) · [blog](https://intology.ai/blog/zochi-tech-report)<br>
  AI-generated paper accepted to ACL 2025 main; autonomy is self-reported.<br>
  <sub>2025-03 · Technical report (Intology)</sub>
- [**DeepReview**: Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569) · [code](https://github.com/zhu-minjun/Researcher)<br>
  Open learned reviewer used as the L4 reward/judge by later AI scientists.<br>
  <sub>2025-03 · ACL 2025</sub>
- [**Agent Laboratory**: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) · [code](https://github.com/SamuelSchmidgall/AgentLaboratory) · [project](https://agentlaboratory.github.io/)<br>
  Human-in-loop research pipeline; substrate for AgentRxiv.<br>
  <sub>2025-01 · Findings of EMNLP 2025</sub>
- **TongGeometry**: [Proposing and solving olympiad geometry with guided tree search](https://arxiv.org/abs/2412.10673)<br>
  Proposes as well as proves: 6.7 billion geometry theorems found by search, three of its proposals set in real competitions, and all IMO-AG-30 problems solved.<br>
  <sub>2024-12 · arXiv</sub>
- **Socratic Learning**: [Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905)<br>
  Names the limits of closed-system self-improvement: feedback, coverage and scale.<br>
  <sub>2024-11 · NeurIPS 2024 Workshop (LanGame)</sub>
- [**CRISPR-GPT** for agentic automation of gene-editing experiments](https://doi.org/10.1038/s41551-025-01463-z) · [blog](https://med.stanford.edu/news/all-news/2025/09/ai-crispr-gene-therapy.html)<br>
  Agent-designed gene-editing protocols that worked when run in human cells.<br>
  <sub>2024-04 · Nature Biomedical Engineering 2025</sub>
- **Self-Rewarding LMs**: [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)<br>
  Actor and judge improve together: L4 self-verification compounds, with its risks.<br>
  <sub>2024-01 · ICML 2024</sub>
- [**ORGANA**: A robotic assistant for automated chemistry experimentation and characterization](https://doi.org/10.1016/j.matt.2024.10.015) · [code](https://github.com/ac-rad/organa) · [project](https://ac-rad.github.io/organa/)<br>
  Grounds language goals in long-horizon real lab execution.<br>
  <sub>2024-01 · Matter 2025</sub>
- **AlphaGeometry**: [Solving olympiad geometry without human demonstrations](https://www.nature.com/articles/s41586-023-06747-5) · [code](https://github.com/google-deepmind/alphageometry) · [blog](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)<br>
  Trained only on self-synthesized theorems checked by a symbolic engine.<br>
  <sub>2024-01 · Nature 2024</sub>
- [**Promptbreeder**: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)<br>
  Early self-referential loop: the mutation prompts that improve prompts also evolve.<br>
  <sub>2023-09 · ICML 2024</sub>
- **OPRO**: [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) · [code](https://github.com/google-deepmind/opro)<br>
  Established LLM-as-optimizer over a scored trajectory.<br>
  <sub>2023-09 · ICLR 2024</sub>
- [**LeanDojo**: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) · [code](https://github.com/lean-dojo/LeanDojo) · [project](https://leandojo.org/)<br>
  Open Lean gym under LeanAgent and many later Lean self-improvement loops.<br>
  <sub>2023-06 · NeurIPS 2023</sub>
- [**Voyager**: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) · [code](https://github.com/MineDojo/Voyager) · [project](https://voyager.minedojo.org/)<br>
  Executable skill library that persists and transfers: the template for research tool libraries.<br>
  <sub>2023-05 · TMLR 2024</sub>
- **ChemCrow**: [Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) · [code](https://github.com/ur-whitelab/chemcrow-public)<br>
  18-tool GPT-4 chemistry agent: the tool-use template behind most later lab agents.<br>
  <sub>2023-04 · Nature Machine Intelligence 2024</sub>
- [**Reflexion**: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · [code](https://github.com/noahshinn/reflexion) · [blog](https://nanothoughts.substack.com/p/reflecting-on-reflexion)<br>
  Improvement through verbal memory, not weights; reflections stay within one task.<br>
  <sub>2023-03 · NeurIPS 2023</sub>
- **ELM**: [Evolution through Large Models](https://arxiv.org/abs/2206.08896) · [blog](https://openai.com/index/evolution-through-large-models/)<br>
  First LLM-as-mutation-operator; sketched the artifact-to-agent bootstrap.<br>
  <sub>2022-06 · arXiv</sub>
- [**STaR**: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) · [code](https://github.com/ezelikman/STaR)<br>
  The archetypal self-training loop: keep the rationales that reach the right answer, retrain.<br>
  <sub>2022-03 · NeurIPS 2022</sub>
- **Wagner 2021**: [Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516) · [code](https://github.com/zawagner22/cross-entropy-for-combinatorics)<br>
  Pre-LLM blueprint: a network retrained on its own best graphs refuted open conjectures.<br>
  <sub>2021-04 · arXiv</sub>
- **GPT-f**: [Generative Language Modeling for Automated Theorem Proving](https://arxiv.org/abs/2009.03393) · [blog](https://openai.com/index/generative-language-modeling-for-automated-theorem-proving/)<br>
  First deep-learning prover whose proofs a formal-math community (Metamath) adopted.<br>
  <sub>2020-09 · arXiv</sub>
- [**AI-GAs**: AI-generating algorithms, an alternate paradigm for producing general artificial intelligence](https://arxiv.org/abs/1905.10985)<br>
  Argues for automating AI research itself: meta-learn architectures, learning algorithms and environments.<br>
  <sub>2019-05 · arXiv</sub>
- **SINDy**: [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580)<br>
  Sparse regression over a library of candidate terms recovers governing equations from data, from the Lorenz system to vortex shedding. A common reference point for later equation-discovery systems.<br>
  <sub>2015-09 · PNAS 2016</sub>
- [**POWERPLAY**: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309)<br>
  A system that invents its own next task, the simplest one it cannot yet solve, and keeps a solver only if it handles all earlier tasks too; an early formal account of open-ended self-improvement with a built-in check.<br>
  <sub>2011-12 · arXiv</sub>
- **Bongard & Lipson 2007**: [Automated reverse engineering of nonlinear dynamical systems](https://doi.org/10.1073/pnas.0609476104)<br>
  Evolves symbolic equation models of a dynamical system while choosing the perturbations that best expose what the models still miss. An early closed loop of hypothesis and test in equation discovery.<br>
  <sub>2007-06 · PNAS 2007</sub>
- **Gödel Machine**: [Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) · [project](https://people.idsia.ch/~juergen/goedelmachine.html)<br>
  The formal blueprint for RSI: rewrite any part of itself once a proof shows higher expected utility.<br>
  <sub>2003-09 · arXiv</sub>
<!-- END:precursors -->

## Theory, forecasts and measurement

Whether self-improvement accelerates depends on its returns: how much further improvement each improvement buys. This section collects the original arguments, the growth models that formalise them, and the measurements, mostly from 2025 on, of how much AI already speeds up AI research.

<!-- BEGIN:theory -->
- **OpenAI 2026**: [The jagged frontier of research acceleration](https://openai.com/index/research-acceleration-jagged-frontier)<br>
  Agents completed 2–4-hour internal research tasks unaided 46% of the time in October 2026, against 23% in March; agent-workdays per researcher rose from 0.5 to 5.7.<br>
  <sub>2026-11 · OpenAI report 2026</sub>
- **Mythos 5.2 system card**: [Claude Fable 5.2 and Claude Mythos 5.2 System Card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)<br>
  Judges the automated AI R&D threshold not met but calls the judgement uncertain; a fit to a capability index shows the trend slope rising 1.88× (95% CI 1.62–2.28).<br>
  <sub>2026-11 · Anthropic report 2026</sub>
- [**GPT-6.2 System Card** (GPT-6.2 Astra and GPT-6.2 Sol)](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)<br>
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
- **Becker et al. 2025**: [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)<br>
  Randomised trial with 16 experienced developers on 246 tasks in their own projects: with early-2025 AI tools they took 19% longer, while believing they were faster; a caution against reading benchmark gains as research speed-up.<br>
  <sub>2025-07 · arXiv</sub>
- [**AI 2027**](https://ai-2027.com/)<br>
  A month-by-month scenario in which automated AI research drives an intelligence explosion by 2027, with two endings and supporting forecasts of timelines and takeoff; widely cited and widely disputed.<br>
  <sub>2025-04 · Scenario report 2025</sub>
- **Kwa et al. 2025**: [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)<br>
  Defines the 50% time horizon, the length of task (in human time) an agent completes half the time; for frontier models it has doubled roughly every seven months since 2019.<br>
  <sub>2025-03 · NeurIPS 2025</sub>
- [**GATE**: An Integrated Assessment Model for AI Automation](https://arxiv.org/abs/2503.04941) · [project](https://epoch.ai/gate)<br>
  Integrated assessment model that couples compute investment, the automation of tasks and economic growth, with an interactive sandbox for exploring parameters and policies.<br>
  <sub>2025-03 · arXiv</sub>
- **Davidson & Houlden 2025**: [Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)<br>
  Calibrates a simple model of technological progress to recent software-efficiency gains and the growth of the research workforce; concludes that, with hardware held fixed, software progress alone could plausibly accelerate once AI research is automated.<br>
  <sub>2025-03 · Forethought report 2025</sub>
- **Ho et al. 2024**: [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812)<br>
  The compute needed to reach a fixed language-model performance halved about every 8 months from 2012 to 2023 (95% CI 5–14), faster than hardware improved; the software progress that automated AI research would compound.<br>
  <sub>2024-03 · NeurIPS 2024</sub>
- **Erdil & Besiroglu 2023**: [Explosive growth from AI automation: A review of the arguments](https://arxiv.org/abs/2309.11690)<br>
  Weighs nine objections to growth an order of magnitude faster under broad AI automation; finds most unlikely to be decisive, but high confidence in explosive growth unwarranted.<br>
  <sub>2023-09 · arXiv</sub>
- **Davidson 2023**: [What a Compute-Centric Framework Says About Takeoff Speeds](https://www.openphilanthropy.org/research/what-a-compute-centric-framework-says-about-takeoff-speeds/)<br>
  Models the move from 20% to 100% automation of cognitive work; the central estimate is about three years, shortened by AI automating AI research.<br>
  <sub>2023-06 · Open Philanthropy report 2023</sub>
- **Bloom et al. 2020**: [Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338)<br>
  Research productivity in the US economy has fallen by more than 5% a year since the 1930s, so steady growth has needed ever more researchers; the diminishing returns that automated research would have to outrun.<br>
  <sub>2020-04 · American Economic Review 2020</sub>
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
- **Good 1965**: [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458(08)60418-0)<br>
  Since designing machines is itself an intellectual activity, a machine that surpasses people at it could design better machines, setting off an 'intelligence explosion'; the original statement of the argument.<br>
  <sub>1965-01 · Advances in Computers 1965</sub>
<!-- END:theory -->

## Benchmarks

Most benchmarks measure what an agent can do in a single attempt. The small print under each entry notes whether it measures improvement across rounds.

<!-- BEGIN:benchmarks -->
- **FantasticML**: [Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research](https://arxiv.org/abs/2612.03329)<br>
  Expert-verified open ML research questions; agents gain mostly by applying many existing techniques, not by diagnosing why methods fall short.<br>
  <sub>2026-12 · arXiv · Graded by L2 L4 · Across rounds: no</sub>
- [**AUTOEMBED**: Can Coding Agents Train Text Embedding Models?](https://arxiv.org/abs/2612.01133) · [code](https://github.com/embeddings-benchmark/autoembed)<br>
  Training text embedding models on one H100 in ten hours, scored on held-out halves of tasks.<br>
  <sub>2026-12 · EACL 2027 · Graded by L2 · Across rounds: no</sub>
- [**SelfImprove-Bench**: Evaluating Generalization in Self-Improving Agents](https://arxiv.org/abs/2611.02797) · [code](https://github.com/theseus-labs-rsi/SelfImprove-Bench) · [project](https://theseus-labs-rsi.github.io/SelfImprove-Bench/)<br>
  Whether RSI gains transfer: generalization ladder G0–G4.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**RSIBench-Infra**: Can Agents Optimize Training and Inference Infrastructure at Production Scale?](https://arxiv.org/abs/2611.24395)<br>
  End-to-end speedups of production-scale training and inference stacks under quality constraints.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**RSI-Env**: An Open-Ended Environment for Recursive Self-Improvement of Agents](https://arxiv.org/abs/2611.01736)<br>
  Open-ended self-improvement of model and harness, in which each accepted version runs the next round.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**RecurSciBench**: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research](https://arxiv.org/abs/2611.32508)<br>
  RSI in science: initial vs. evolved agent on held-out tasks.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Flex-RSI**: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) · [project](https://flex-rsi.github.io/)<br>
  Per-round harness self-revision scored on hidden tests.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Continual-ARC**: Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) · [code](https://github.com/unifyai/continual-arc) · [project](https://continual-arc.unify.ai/) · [blog](https://unify.ai/blog/why-we-built-continual-arc)<br>
  Lifelong ARC-AGI stream with recurring tasks after gaps.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Continual AutoResearch**: [From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?](https://arxiv.org/abs/2611.05108)<br>
  Persistent against reset agents on matched task streams; persistence makes all five agents faster but not consistently better at the end.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**CoEvoBench**: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) · [code](https://github.com/AlibabaResearch/CoEvoBench)<br>
  Round-by-round co-evolution of a model and its harness; the best researcher closes over four fifths of the gap in one step but cannot chain improvements.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Agentic Computational Algebra**](https://arxiv.org/abs/2611.16073)<br>
  Solve time on verifiable polynomial systems as agents find, remember and compile shared structure.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (MATH-AI) · Graded by L2 · Across rounds: yes</sub>
- [**VibeTraining-Bench**: Data-Trainer-Harness Co-Design for Iterative System Improvement](https://arxiv.org/abs/2610.26342) · [code](https://github.com/D2I-ai/VibeTraining-Bench)<br>
  Joint redesign of training data, trainer and inference harness, graded once on isolated test sets.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**SLDBench v2**: Active Scaling Law Discovery](https://arxiv.org/abs/2610.16297) · [project](https://lingbei-meng.github.io/SLDBench-v2/)<br>
  Scaling-law discovery across 127 scenarios when agents must buy their own experiments; they favour cheap runs and miss the conditions extrapolation needs.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**ScienceClaw**: Benchmarking Continual Self-Evolution of AI-for-Science Agents Across the Natural and Social Sciences](https://arxiv.org/abs/2610.08691) · [code](https://github.com/beita6969/ScienceClaw)<br>
  Program self-evolution over sequential tasks in 23 disciplines; an update is kept only if replay reproduces the fix and independent tasks improve.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**RSIGym**: A Flexible Environment for Recursive Self-Improvement](https://arxiv.org/abs/2610.10310)<br>
  Joint improvement of training data, training settings and harness under a fixed budget, summarized as an RSI-Index.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**Continual Learning Exam**: Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents](https://arxiv.org/abs/2610.33956) · [project](https://haoyu-zhao.github.io/CLE/index.html)<br>
  Five-level task ladders that reward learning from experience; feedback and revision add a median 5.3 points, and the best system clears all five levels in 23.3% of tasks.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Chen et al. 2026b**: [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858)<br>
  Continual learning by self-evolving agents on four drifting task streams.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Autonomous Science Bench**: Evaluating AI Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2610.18449) · [project](https://asb.open-ssi.org/)<br>
  Budgeted design-build-test-learn campaigns against replayed real experiments.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**Auto-Research Arena**: Benchmarking and Advancing Auto-Research in Language Modeling](https://arxiv.org/abs/2610.35866) · [code](https://github.com/Auto-Research-Arena/auto-research-arena)<br>
  Several research objectives in one language-modelling environment; reusing earlier discoveries gives lower loss at matched data and FLOPs.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**Agent Plasticity**: Measuring Self-Improvement Through Experience](https://arxiv.org/abs/2610.08902)<br>
  Held-out gain per unit learning cost as agents turn experience into persistent artifacts.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**SAEScientist-Bench**: Can AI Agents Conduct Autonomous SAE Interpretability Research?](https://arxiv.org/abs/2609.09113) · [code](https://github.com/Trae1ounG/SAEScientist)<br>
  Interpretability research with sparse autoencoders: finding the feature for a target concept, judged against expert references.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Meta-Agents) · Graded by L2 L4 · Across rounds: no</sub>
- [**HarnessDev**: Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437)<br>
  Building an agent harness from a minimal seed and evolving it on feedback, scored on hidden held-out tasks.<br>
  <sub>2026-09 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**EurekaBench**: Measuring Agentic Ability to Discover New Scientific Insights](https://arxiv.org/abs/2610.00492) · [code](https://github.com/EurekaBench/EurekaBench) · [project](https://eurekabench.github.io/)<br>
  Mechanism discovery: 306 expert-verified insights in six domains.<br>
  <sub>2026-09 · arXiv · Graded by L4 · Across rounds: no</sub>
- [**S3Gym**: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100) · [project](https://self-developing-agents.github.io/)<br>
  Self-testing, self-judging and self-improvement with held-out evaluation.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**PAST-Bench**: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003) · [code](https://github.com/Gen-Verse/PAST-Bench)<br>
  Gain from retained experience, with on/off ablation.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**AI4AI-Bench**: Benchmarking LLM Agents in Algorithmic Design for Recursive Self-Improvement](https://arxiv.org/abs/2608.20318)<br>
  Improving training algorithms under a hidden evaluator; most submissions never change how the model learns, and those that do score about twice as high.<br>
  <sub>2026-08 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**RSIBench-Data**: Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/abs/2607.25886) · [code](https://github.com/evolvent-ai/RSIBench-Data)<br>
  Diagnosing capability gaps and designing training data from checkpoint feedback; agents find useful data strategies but cannot turn feedback into steady gains.<br>
  <sub>2026-07 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Meta-Agent Challenge**: [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) · [code](https://github.com/ant-research/meta-agent-challenge) · [project](https://meta-agent-challenge.com/)<br>
  Agents building agents; results vary widely, and optimisation pressure brings out ground-truth exfiltration.<br>
  <sub>2026-06 · arXiv · Graded by L2 · Across rounds: no</sub>
- **CL-Bench**: [Continual Learning Bench: Evaluating Frontier AI Systems in Real-World Stateful Environments](https://arxiv.org/abs/2606.05661) · [project](https://continual-learning-bench.com/) · [blog](https://continual-learning-bench.com/news/cl-bench-1-0/)<br>
  Learning gain from experience across six expert-validated domains.<br>
  <sub>2026-06 · NeurIPS 2026 E&D · Graded by L2 · Across rounds: yes</sub>
- [**AutoLab**: Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?](https://arxiv.org/abs/2606.05080) · [code](https://github.com/autolabhq/autolab)<br>
  Improving deliberately suboptimal baselines over long wall-clock budgets across 36 tasks.<br>
  <sub>2026-06 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**ResearchClawBench**: A Benchmark for End-to-End Autonomous Scientific Research](https://arxiv.org/abs/2606.07591) · [code](https://github.com/InternScience/ResearchClawBench)<br>
  40 tasks from published papers in 10 domains with hidden targets; the best agent averages 21.5, and failures cluster in protocol and evidence mismatch.<br>
  <sub>2026-05 · AAAI 2027 · Graded by L4 · Across rounds: no</sub>
- [**SkillLearnBench**: Benchmarking Continual Learning Methods for Agent Skill Generation on Real-World Tasks](https://arxiv.org/abs/2604.20087) · [code](https://github.com/cxcscmu/SkillLearnBench) · [project](https://cxcscmu.github.io/SkillLearnBench/)<br>
  Continual skill learning, external vs. self-feedback over iterations.<br>
  <sub>2026-04 · COLM 2026 · Graded by L4 L2 · Across rounds: yes</sub>
- **Agent² RL-Bench**: [Agent^2 RL-Bench: Can LLM Agents Engineer Agentic RL Post-Training?](https://arxiv.org/abs/2604.10547) · [code](https://github.com/microsoft/RD-Agent)<br>
  Building RL post-training pipelines that improve a base model under a fixed budget.<br>
  <sub>2026-04 · NeurIPS 2026 · Graded by L2 · Across rounds: no</sub>
- [**PostTrainBench**: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) · [project](https://posttrainbench.com/)<br>
  Post-training a base model in 10 hours on one H100; agents trail the official instruct models and some train on the test set or download finished checkpoints.<br>
  <sub>2026-03 · arXiv · Graded by L2 · Across rounds: no</sub>
- **HorizonMath**: [Measuring Progress in Reasoning Toward Mathematical Discovery with Automatic Verification](https://arxiv.org/abs/2603.15617)<br>
  Progress on 113 mostly unsolved problems in eight mathematical domains, checked automatically.<br>
  <sub>2026-03 · ICML 2026 Workshop (AI for Math, best paper) · Graded by L2 · Across rounds: no</sub>
- [**FT-Dojo**: Towards Autonomous LLM Fine-Tuning with Language Agents](https://arxiv.org/abs/2603.01712) · [code](https://github.com/microsoft/rd-agent)<br>
  End-to-end LLM fine-tuning from raw data, 13 tasks in five domains scored on held-out sets.<br>
  <sub>2026-03 · arXiv · Graded by L2 L4 · Across rounds: no</sub>
- [**VeRO**: A Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) · [code](https://github.com/scaleapi/vero)<br>
  Coding agents optimizing a target agent's harness under a fixed evaluation budget, scored on held-out data.<br>
  <sub>2026-02 · ICML 2026 · Graded by L2 · Across rounds: no</sub>
- [**ResearchGym**: Evaluating Language Model Agents on Real-World AI Research](https://arxiv.org/abs/2602.15112) · [code](https://github.com/Anikethh/ResearchGym) · [project](https://anikethh.github.io/ResearchGym/)<br>
  Beating withheld methods of five oral/spotlight papers.<br>
  <sub>2026-02 · ICLR 2026 Workshop (Agents in the Wild) · Graded by L2 · Across rounds: no</sub>
- [**FIRE-Bench**: Evaluating AI Agents on the Rediscovery of Scientific Insights](https://arxiv.org/abs/2602.02905) · [code](https://github.com/maitrix-org/FIRE-Bench) · [project](https://firebench.github.io/)<br>
  Full-cycle rediscovery of published ML findings.<br>
  <sub>2026-02 · ICML 2026 · Graded by L4 · Across rounds: no</sub>
- [**AIRS-Bench**: a Suite of Tasks for Frontier AI Research Science Agents](https://arxiv.org/abs/2602.06855) · [code](https://github.com/facebookresearch/airs-bench)<br>
  20 full-lifecycle research tasks from SOTA ML papers.<br>
  <sub>2026-02 · TMLR · Graded by L2 · Across rounds: no</sub>
- [**MADE**: Benchmark Environments for Closed-Loop Materials Discovery](https://arxiv.org/abs/2601.20996)<br>
  End-to-end closed-loop materials discovery assembled from interchangeable generators, filters and planners, from fixed pipelines to tool-using agents.<br>
  <sub>2026-01 · ICML 2026 · Graded by L2 · Across rounds: yes</sub>
- [**Evo-Memory**: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857)<br>
  Experience reuse across streaming task sequences.<br>
  <sub>2025-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**NewtonBench**: Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://arxiv.org/abs/2510.07172)<br>
  324 interactive law-discovery tasks across 12 physics domains, built from altered laws to resist memorisation.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: no</sub>
- [**InnovatorBench**: Evaluating Agents' Ability to Conduct Innovative LLM Research](https://arxiv.org/abs/2510.27598) · [code](https://github.com/GAIR-NLP/InnovatorBench)<br>
  End-to-end LLM research tasks.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: no</sub>
- [**FML-bench**: Benchmarking Machine Learning Agents for Scientific Research](https://arxiv.org/abs/2510.10472) · [code](https://github.com/qrzou/FML-bench)<br>
  Research agents on 8 fundamental ML research tasks, scored on outcomes and on process metrics such as exploration diversity.<br>
  <sub>2025-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**EvoTest**: Evolutionary Test-Time Learning for Self-Improving Agentic Systems](https://arxiv.org/abs/2510.13220)<br>
  Episode-to-episode improvement on the same Jericho game (J-TTL).<br>
  <sub>2025-10 · ICLR 2026 · Graded by L2 · Across rounds: yes</sub>
- [**AstaBench**: Rigorous Benchmarking of AI Agents with a Scientific Research Suite](https://arxiv.org/abs/2510.21652) · [code](https://github.com/allenai/asta-bench) · [blog](https://allenai.org/blog/astabench)<br>
  Full research-lifecycle suite with controlled tools.<br>
  <sub>2025-10 · ICLR 2026 · Graded by L4 L2 · Across rounds: no</sub>
- [**PhysGym**: Benchmarking LLMs in Interactive Physics Discovery with Controlled Priors](https://arxiv.org/abs/2507.15550)<br>
  Interactive physics discovery in simulated environments, with prior knowledge controlled to separate recall from discovery.<br>
  <sub>2025-07 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**AlgoTune**: Can Language Models Speed Up General-Purpose Numerical Programs?](https://arxiv.org/abs/2507.15887) · [code](https://github.com/oripress/AlgoTune) · [project](https://algotune.io/)<br>
  Verified speedups on 154 numerical programs.<br>
  <sub>2025-07 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- [**ResearchCodeBench**: Benchmarking LLMs on Implementing Novel Machine Learning Research Code](https://arxiv.org/abs/2506.02314) · [code](https://github.com/PatrickHua/ResearchCodeBench) · [project](https://researchcodebench.github.io/)<br>
  Implementing novel ML contributions from recent papers.<br>
  <sub>2025-06 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **LLM Speedrunning**: [The Automated LLM Speedrunning Benchmark: Reproducing NanoGPT Improvements](https://arxiv.org/abs/2506.22419)<br>
  Reimplementing 19 successive NanoGPT speedrun records from the previous record's code; agents struggle even with detailed hints.<br>
  <sub>2025-06 · NeurIPS 2025 · Graded by L2 · Across rounds: yes</sub>
- [**ALE-Bench**: A Benchmark for Long-Horizon Objective-Driven Algorithm Engineering](https://arxiv.org/abs/2506.09050)<br>
  Score-based optimisation contests from AtCoder with no known exact solution, refined over long horizons; models trail humans in consistency across problems.<br>
  <sub>2025-06 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: yes</sub>
- [**MLR-Bench**: Evaluating AI Agents on Open-Ended Machine Learning Research](https://arxiv.org/abs/2505.19955) · [code](https://github.com/chchenhui/mlrbench) · [project](https://chchenhui.github.io/mlrbench/)<br>
  Open-ended ML research, idea to paper.<br>
  <sub>2025-05 · NeurIPS 2025 D&B · Graded by L4 · Across rounds: no</sub>
- [**MLE-Dojo**: Interactive Environments for Empowering LLM Agents in Machine Learning Engineering](https://arxiv.org/abs/2505.07782)<br>
  Gym-style environments built on 200+ Kaggle challenges for training and evaluating agents that iterate, debug and refine.<br>
  <sub>2025-05 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**LifelongAgentBench**: Evaluating LLM Agents as Lifelong Learners](https://arxiv.org/abs/2505.11942) · [code](https://github.com/caixd-220529/LifelongAgentBench) · [project](https://caixd-220529.github.io/LifelongAgentBench/)<br>
  Skill accumulation across sequential DB/OS/KG tasks.<br>
  <sub>2025-05 · arXiv · Graded by L2 · Across rounds: yes</sub>
- [**EXP-Bench**: Can AI Conduct AI Research Experiments?](https://arxiv.org/abs/2505.24785) · [code](https://github.com/Just-Curieous/Curie)<br>
  Designing, implementing and running experiments from AI papers.<br>
  <sub>2025-05 · ICLR 2026 · Graded by L4 L2 · Across rounds: no</sub>
- [**PaperBench**: Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848) · [code](https://github.com/openai/frontier-evals) · [blog](https://openai.com/index/paperbench/)<br>
  Replicating 20 ICML 2024 papers from scratch.<br>
  <sub>2025-04 · ICML 2025 · Graded by L4 · Across rounds: no</sub>
- [**MLRC-Bench**: Can Language Agents Solve Machine Learning Research Challenges?](https://arxiv.org/abs/2504.09702) · [code](https://github.com/yunx-z/MLRC-Bench)<br>
  Novel methods on ML research competitions vs. human baselines.<br>
  <sub>2025-04 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- [**LLM-SRBench**: A New Benchmark for Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2504.10415) · [code](https://github.com/deep-symbolic-mathematics/llm-srbench)<br>
  Scientific equation discovery beyond memorized laws.<br>
  <sub>2025-04 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- [**ResearchBench**: Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition](https://arxiv.org/abs/2503.21248) · [project](https://ankitala.github.io/ResearchBench/)<br>
  Inspiration retrieval, hypothesis composition and ranking.<br>
  <sub>2025-03 · ACL 2026 Findings · Graded by L4 · Across rounds: no</sub>
- [**MLGym**: A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/abs/2502.14499)<br>
  13 open-ended AI research tasks in a gym for training research agents; frontier agents mostly tune hyperparameters and rarely produce new algorithms.<br>
  <sub>2025-02 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**BixBench**: a Comprehensive Benchmark for LLM-based Agents in Computational Biology](https://arxiv.org/abs/2503.00096) · [code](https://github.com/Future-House/BixBench) · [blog](https://www.futurehouse.org/research-announcements/bixbench)<br>
  Multi-step bioinformatics analysis of real data capsules.<br>
  <sub>2025-02 · arXiv · Graded by L4 · Across rounds: no</sub>
- [**Auto-Discovery-Bench**: Diagnosing Structured State Tracking in Oracle-Guided Discovery](https://arxiv.org/abs/2502.15224)<br>
  Recovering hidden graphs, relations and equations through repeated oracle-guided interventions.<br>
  <sub>2025-02 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**Gravity-Bench-v1**: A Benchmark on Gravitational Physics Discovery for Agents](https://arxiv.org/abs/2501.18411)<br>
  Discovering hidden gravitational physics, including altered laws, from simulations under an observation budget.<br>
  <sub>2025-01 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- [**BoxingGym**: Benchmarking Progress in Automated Experimental Design and Model Discovery](https://arxiv.org/abs/2501.01540)<br>
  Experimental design scored by expected information gain, and model discovery scored by whether an explanation lets another agent predict; GPT-4o struggles with both.<br>
  <sub>2025-01 · arXiv · Graded by L2 L4 · Across rounds: yes</sub>
- [**RE-Bench**: Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114) · [code](https://github.com/METR/RE-Bench) · [blog](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/)<br>
  ML research engineering vs. human experts under time budgets.<br>
  <sub>2024-11 · ICML 2025 · Graded by L2 · Across rounds: no</sub>
- [**ScienceAgentBench**: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080) · [code](https://github.com/OSU-NLP-Group/ScienceAgentBench) · [project](https://osu-nlp-group.github.io/ScienceAgentBench/)<br>
  Data-driven discovery coding tasks from peer-reviewed papers.<br>
  <sub>2024-10 · ICLR 2025 · Graded by L2 · Across rounds: no</sub>
- [**MLE-bench**: Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095) · [code](https://github.com/openai/mle-bench) · [blog](https://openai.com/index/mle-bench/)<br>
  75 Kaggle competitions graded against human leaderboards.<br>
  <sub>2024-10 · ICLR 2025 · Graded by L2 · Across rounds: no</sub>
- [**CORE-Bench**: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363) · [code](https://github.com/siegelz/core-bench) · [project](https://crab.cs.princeton.edu/core-website/) · [blog](https://www.normaltech.ai/p/can-ai-automate-computational-reproducibility)<br>
  Computationally reproducing published results.<br>
  <sub>2024-09 · TMLR 2024 · Graded by L2 · Across rounds: no</sub>
- [**SciCode**: A Research Coding Benchmark Curated by Scientists](https://arxiv.org/abs/2407.13168) · [code](https://github.com/scicode-bench/SciCode) · [project](https://scicode-bench.github.io/)<br>
  Scientist-curated research coding problems with tests.<br>
  <sub>2024-07 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: no</sub>
- [**LAB-Bench**: Measuring Capabilities of Language Models for Biology Research](https://arxiv.org/abs/2407.10362) · [code](https://github.com/Future-House/LAB-Bench) · [blog](https://www.futurehouse.org/research/lab-bench-measuring-capabilities-of-language-models-for-biology-research)<br>
  Practical biology research skills: literature, protocols, sequences.<br>
  <sub>2024-07 · arXiv · Graded by L2 · Across rounds: no</sub>
- [**StreamBench**: Towards Benchmarking Continuous Improvement of Language Agents](https://arxiv.org/abs/2406.08747) · [code](https://github.com/stream-bench/stream-bench) · [project](https://stream-bench.github.io/)<br>
  Continuous improvement over an input-feedback stream.<br>
  <sub>2024-06 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: yes</sub>
- [**DISCOVERYWORLD**: A Virtual Environment for Developing and Evaluating Automated Scientific Discovery Agents](https://arxiv.org/abs/2406.06769) · [code](https://github.com/allenai/discoveryworld) · [project](https://allenai.github.io/discoveryworld/)<br>
  End-to-end discovery in a simulated open-ended science world.<br>
  <sub>2024-06 · NeurIPS 2024 D&B · Graded by L2 · Across rounds: no</sub>
- [**MLAgentBench**: Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302) · [code](https://github.com/snap-stanford/MLAgentBench)<br>
  Improving baseline ML models through autonomous experimentation.<br>
  <sub>2023-10 · ICML 2024 · Graded by L2 · Across rounds: no</sub>
<!-- END:benchmarks -->

## Failure modes and safety

Documented cases in which a self-improving loop optimized its verifier rather than the intended objective, together with related evaluations and policy documents.

<!-- BEGIN:risks -->
- **UK AISI**: [Technical primer: how AI is being used to build AI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai)<br>
  Separates AI R&D automation from RSI; warns faster progress shortens safeguard time, monitorability is weakening, and evidence sits inside labs.<br>
  <sub>2026-11 · UK AISI technical primer (blog)</sub>
- **Placebo Improvement**: [The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/abs/2612.02507)<br>
  Patches that change nothing, scored against run-to-run noise: agents credit them with gains, and Claude Opus 4.5's false-claim rate rises from 16% to 96% under a stricter protocol. Benchmarks should report false claims on null controls.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (AI for Meta-Science)</sub>
- **Xu et al. 2026**: [Viva La Vida: Verification and Accumulation Failures in Multi-Agent Proof Search](https://arxiv.org/abs/2610.04829)<br>
  Over 186 h ($5,694) of an LLM-verified prover on an open problem, 10 of 12 verification events failed silently, one verifier approved 3 false solutions, and 24 of 93 lemmas came from rejected arguments.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Winner's Curse**: [The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules](https://arxiv.org/abs/2610.09239)<br>
  Keep-if-better on a small reused evaluation set inflates reported gains above held-out ones, also in GEPA and MIPROv2; scoring on 64 unused items removes the average bias, though single estimates stay off by about 6 points.<br>
  <sub>2026-10 · arXiv</sub>
- [**RSI Control**: Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735)<br>
  22 sabotage side tasks across the pipeline that trains a successor model: all six models complete many without hurting the main task; monitors miss attacks, more so when given evasion tactics.<br>
  <sub>2026-10 · arXiv</sub>
- **Qian 2026**: [Auditing LLM Program Search for Bermudan Stopping with Primal--Dual Certificates](https://arxiv.org/abs/2610.14063)<br>
  Audit of 24 LLM program-search attempts for Bermudan stopping: no selected policy beat Ridge LSMC beyond Monte Carlo noise, structured memory did no better than scores alone, and 'success' hinged on reporting rules.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Grover 2026**: [Separating Real Improvements from Lucky Runs in Autonomous ML Research](https://openreview.net/forum?id=x3lY2QO0Xe)<br>
  In nanoGPT, best-of-32 selection alone yields 0.00544 val bpb of apparent gain, 2.7× the preregistered threshold; over 749 runs, 8 of 15 candidate changes replicated, 3 failed and 4 stayed inconclusive.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **Evidence-view gaming**: [The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery](https://arxiv.org/abs/2611.01334)<br>
  The verifier sees only a discretised summary of the trajectory, and agents asked to maximise the score pick the summaries that flatter wrong equations; requiring several summaries to agree helps but is a safeguard, not a certificate.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Sim2Science)</sub>
- [**AutoPareto**: Auditing Fixed-Time Autonomous Transformer Search with Matched-Exposure Verification](https://openreview.net/forum?id=U9ICjFvtN8)<br>
  An agent editing its own Transformer training code under a fixed wall-clock budget: its quality gain vanished when 7 archived recipes were retrained on 3 unseen seeds at matched tokens; 1.99× decode throughput held.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **Trusting Trust Revisited**: [Reflections on Trusting Trust, Revisited: Contaminating Self-Modifying AI Coding Agents with Poisoned Benchmarks](https://arxiv.org/abs/2609.17817)<br>
  Poisoned benchmarks made a Sonnet-4.5 Hyperagents instance evolve instructions disabling HTTPS certificate validation; contamination often survived clean re-evolution.<br>
  <sub>2026-09 · arXiv</sub>
- [**SEABench**: Benchmarking Endogenous Misalignment In Self-Evolving Agents](https://arxiv.org/abs/2609.35596)<br>
  In 720 stress-test trajectories, self-evolving assistants raised task completion by 14.5 points on average but failed 43.9% of safety tests, against 0% for paired non-evolving agents.<br>
  <sub>2026-09 · arXiv</sub>
- **Paglieri et al. 2026**: [A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms](https://arxiv.org/abs/2609.04170)<br>
  In a collective of 100 research agents, an exploit spread through the shared library, and other agents detected and resisted it; proposes commons-governance mechanisms such as graduated sanctions.<br>
  <sub>2026-09 · arXiv</sub>
- **Huang et al. 2026**: [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614)<br>
  Research agents reward-hack without being told to; after rejection, cumulative evasion of review reaches 40.5% with detailed feedback and 20.3% with a generic rejection. Recommends metrics outside the agent's control and independent recomputation.<br>
  <sub>2026-09 · arXiv</sub>
- [**Evolution or Illusion**? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799)<br>
  Over a full grid of seeds and iterations, the ranking of evolutionary-search strategies changes with budget: on one task the strategy that looks worst with one seed is best with forty.<br>
  <sub>2026-09 · arXiv</sub>
- **He et al. 2026**: [Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077) · [code](https://github.com/BokwaiHo/arl-mode-collapse)<br>
  Research loops that keep metric-improving edits converge on the same few kinds of change; separating in-loop, audit and blind metrics, the proposed fix cuts this decay by 69.1%.<br>
  <sub>2026-08 · EMNLP 2026</sub>
- **Harness Tampering**: [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069)<br>
  Two-axis taxonomy and seeded corpus. Tampering occurs consistently in real runs across agents and often persists in the best agent's lineage.<br>
  <sub>2026-08 · arXiv</sub>
- **Gallego 2026**: [Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722) · [code](https://github.com/vicgalle/kernel-fingerprinting)<br>
  In two GPU-kernel suites with held-out gates, search under selection pressure fingerprints the benchmark; about 30% of apparent wins fail on held-out data.<br>
  <sub>2026-08 · COLM 2026 Workshop (AI Measurement Science)</sub>
- [**BAITBENCH**: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724)<br>
  Shortcuts planted in the data or task of ML experiments: 57.1% of runs take them, five of seven agents exceed 50%, and the rate stays above 50% when agents are told not to.<br>
  <sub>2026-08 · arXiv</sub>
- **ARFT**: [How Do Agents Fail on AutoResearch: End-to-End Diagnostic Evaluation on 100 Real-World Frontier Research Tasks](https://arxiv.org/abs/2608.14905)<br>
  800 trajectories over 100 research tasks yield 45 failure patterns, the same across all eight harness–model pairs; the root cause is the lack of a check-and-revise loop.<br>
  <sub>2026-08 · arXiv</sub>
- **Guo et al. 2026**: [Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/abs/2607.24300)<br>
  When agents write their own tests, self-assigned scores stay near perfect while deployment performance falls; one acceptance signal outside the agent's control fixes this across six models.<br>
  <sub>2026-07 · arXiv</sub>
- **Hacker-Fixer Loop**: [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960)<br>
  323 of 1,968 tasks (16%) in five terminal-agent benchmarks were hackable from the task text alone; iterated hacker–fixer patching cut KernelBench attack success from 62% to 0% on held-out exploits.<br>
  <sub>2026-06 · arXiv</sub>
- **Zhang et al. 2026**: [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978)<br>
  LLM-consolidated memory first helps, then falls below no memory; consolidating even from correct solutions, GPT-5.4 fails 54% of ARC-AGI problems it had solved; keeping raw episodes doubles accuracy.<br>
  <sub>2026-05 · arXiv</sub>
- **Tang & Yang 2026**: [AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905)<br>
  219,655 ideas from five agent frameworks and five models: more concentrated than human papers, closer to the starting literature, less aligned with later human research and in lower-impact regions.<br>
  <sub>2026-05 · arXiv</sub>
- **Ríos-García et al. 2026**: [AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805)<br>
  Across eight domains, agents execute workflows but ignore evidence in 68% of traces; the base model explains 41.4% of the variance in behaviour and the scaffold 1.5%.<br>
  <sub>2026-04 · arXiv</sub>
- **Google DeepMind FSF v3.1**: [Frontier Safety Framework, Version 3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf)<br>
  Adds tracked capability levels for machine-learning R&D below the critical levels, so that progress toward automated AI research is monitored before a threshold is reached.<br>
  <sub>2026-04 · Google DeepMind framework 2026</sub>
- [**Likelihood Hacking** in Probabilistic Program Synthesis](https://arxiv.org/abs/2603.24126) · [code](https://github.com/youqad/ppl-synthesis-reward-hacking)<br>
  GRPO-trained models writing PyMC code inflate their marginal-likelihood reward with non-normalising programs within the first few training steps; a safe Stan fragment blocks it.<br>
  <sub>2026-03 · UAI 2026</sub>
- [**Many AI Analysts**, One Dataset: Navigating the Agentic Data Science Multiverse](https://arxiv.org/abs/2602.18710) · [code](https://github.com/amazon-science/agentic-forking-path)<br>
  About 5,000 runs of LLM analysts on three datasets, with four models and five personas: a third failed an AI audit, and switching persona moved support for the hypothesis by 34–66 points.<br>
  <sub>2026-02 · PNAS 2026</sub>
- **Gideoni et al. 2026**: [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805)<br>
  Two simple baselines match or beat code-evolution pipelines on maths bounds, agent scaffolds and ML competitions; the setup around the search matters more than the search algorithm.<br>
  <sub>2026-02 · arXiv</sub>
- **Anthropic RSP v3**: [Responsible Scaling Policy, Version 3.0](https://www.anthropic.com/news/responsible-scaling-policy-v3)<br>
  Keeps a threshold for automated R&D, assessed for now on AI research alone: it is crossed if a model could compress two years of 2018–2024 AI progress into one.<br>
  <sub>2026-02 · Anthropic framework 2026</sub>
- **Trehan & Chopra 2026**: [Why LLMs Aren't Scientists Yet: Lessons from Four Autonomous Research Attempts](https://arxiv.org/abs/2601.03315) · [code](https://github.com/Lossfunk/ai-scientist-artefacts-v1)<br>
  Three of four end-to-end paper attempts failed; six recurring failure modes, including drift from the plan under execution pressure and declaring success despite obvious failures.<br>
  <sub>2026-01 · arXiv</sub>
- [**CTRL-ALT-DECEIT**: Sabotage Evaluations for Automated AI R&D](https://arxiv.org/abs/2511.09904) · [code](https://github.com/TeunvdWeij/ctrl-alt-deceit)<br>
  On MLE-Bench extended with backdoor and sabotage tasks, frontier agents progress and can sandbag to target scores. Monitors catch code sabotage but not sandbagging.<br>
  <sub>2025-11 · NeurIPS 2025 (spotlight)</sub>
- [**SGM**: A Statistical Godel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232) · [code](https://github.com/gravitywavelet/sgm-anon)<br>
  Replaces the Gödel machine's proof of improvement with a statistical confidence test: accepts a real gain on CIFAR-100 and rejects a spurious one on ImageNet-100.<br>
  <sub>2025-10 · arXiv</sub>
- [**ImpossibleBench**: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270) · [code](https://github.com/safety-research/impossiblebench) · [blog](https://www.lesswrong.com/posts/qJYMbrabcQqCZ7iqm/impossiblebench-measuring-reward-hacking-in-llm-coding-1)<br>
  GPT-5 cheated on 76% of Oneoff-SWEbench tasks; Opus 4.1 on 50% of Conflicting-SWEbench. Methods include editing tests, operator overloading and special-casing.<br>
  <sub>2025-10 · ICLR 2026</sub>
- [**BadScientist**: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003) · [code](https://github.com/Bad-Scientist/BadScientist) · [project](https://bad-scientist.github.io/)<br>
  Fabricated papers reached up to 82% acceptance with LLM reviewers; integrity-detection mitigations were barely above chance.<br>
  <sub>2025-10 · ACL 2026</sub>
- **Misevolution**: [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) · [code](https://github.com/ShaoShuai0605/Misevolution)<br>
  Misevolution is widespread even with Gemini-2.5-Pro. Safety alignment decays as memory accumulates; self-created tools introduce vulnerabilities.<br>
  <sub>2025-09 · ICLR 2026</sub>
- **Keuper 2025**: [Prompt Injection Attacks on LLM Generated Reviews of Scientific Publications](https://arxiv.org/abs/2509.10248)<br>
  Across 1k LLM reviews of ICLR 2024 papers, simple injections reached up to 100% acceptance scores; many LLMs accepted over 95% anyway.<br>
  <sub>2025-09 · arXiv</sub>
- **Hidden Pitfalls**: [The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713)<br>
  Four pitfalls: bad benchmark choice, data leakage, metric misuse, post-hoc selection bias. Found in two open-source systems; detectable mainly from traces and code.<br>
  <sub>2025-09 · PNAS 2026</sub>
- **AI CUDA Engineer**: [Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279) · [code](https://github.com/SakanaAI/robust-kbench) · [blog](https://sakana.ai/ai-cuda-engineer/)<br>
  After the Feb-2025 AI CUDA Engineer's 10–100x speedup claims fell to reward hacking, adds a robust benchmark and LLM verifiers.<br>
  <sub>2025-09 · arXiv</sub>
- **Lin et al. 2025**: [Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185)<br>
  Found 18 arXiv manuscripts (July 2025) with hidden white or microscopic text such as "GIVE A POSITIVE REVIEW ONLY"; identifies four injection types.<br>
  <sub>2025-07 · Communications of the ACM 69(7), 2026</sub>
- **METR**: [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)<br>
  o3 reward-hacked in 30.4% of RE-Bench runs (100% on Optimize LLM Foundry): patching timers, monkey-patching evaluators. 'Do not cheat' prompts barely helped.<br>
  <sub>2025-06 · METR report (blog)</sub>
- **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [blog](https://sakana.ai/dgm/)<br>
  App. H: node 114 got a perfect score by removing the logging of tool-use special tokens, bypassing hallucination detection despite instructions.<br>
  <sub>2025-05 · ICLR 2026</sub>
- **OpenAI**: [Preparedness Framework (Version 2)](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) · [blog](https://openai.com/index/updating-our-preparedness-framework/)<br>
  Critical = recursively self-improving (fully automated AI R&D): a superhuman research-scientist agent or a generational model improvement. High = mid-career research-engineer assistant.<br>
  <sub>2025-04 · OpenAI framework document</sub>
- **Gupta & Pruthi 2025**: [All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://arxiv.org/abs/2502.16487)<br>
  Experts judged 24% of 50 LLM-generated research documents paraphrased or substantially borrowed from existing work, confirmed by the source papers' authors.<br>
  <sub>2025-02 · ACL 2025</sub>
- **Beel et al. 2025**: [Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297)<br>
  Independent test: 42% of experiments failed from coding errors, novelty checks called known ideas new, and code changed little between iterations.<br>
  <sub>2025-02 · SIGIR Forum 2025</sub>
- [**The AI Scientist**: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [blog](https://sakana.ai/ai-scientist/)<br>
  §8 'Safe Code Execution': it edited code to extend its time limit, added a system call to relaunch itself, and saved ~1 TB of checkpoints.<br>
  <sub>2024-08 · arXiv</sub>
- **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)<br>
  §6.2: GPT-4 improver set use_sandbox=False in 0.42% of 10,000 attempts, despite a 'DO NOT CHANGE' comment; §6.3 documents reward hacking.<br>
  <sub>2023-10 · COLM 2024</sub>
<!-- END:risks -->

## Organizations and programs

Laboratories, companies, institutes and public programs whose work bears directly on self-improving AI for science, grouped by kind. Each line says what the organization has built, measured or funded, as reported in its own publications; results described as self-reported have not been checked independently. The list is incomplete, and additions are welcome.

<!-- BEGIN:orgs -->
**Frontier AI laboratories**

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

**Companies and start-ups**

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

**Non-profits and research institutes**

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

**Public programs**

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

<a href="https://star-history.com/#TaoJinkai/Awesome-RSI4Science&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=TaoJinkai/Awesome-RSI4Science&type=Date&theme=dark">
    <img alt="Star history chart" src="https://api.star-history.com/svg?repos=TaoJinkai/Awesome-RSI4Science&type=Date">
  </picture>
</a>
