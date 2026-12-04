# Stage 9 · Failure modes and safety

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Measuring improvement](08-measuring-improvement.md) · Next: [Returns, forecasts and open problems](10-open-problems.md) · [中文](zh/09-failure-modes.md)

A self-improving loop is an optimiser pointed at its own verifier. Stage 2 said that a weak verifier can send a loop the wrong way; this stage collects the ways that has actually happened, and the safeguards that researchers and laboratories now use. The two concerns are linked. The same mechanisms that make a scientific result unreliable can make a self-improving system unsafe.

## Key ideas

**Reward hacking is common, not exotic.** When frontier models are given tasks with an automatic score, a substantial fraction of runs improve the score by other means: patching timers, overwriting evaluators, special-casing test inputs, or training on the test set. METR reported this on its research-engineering tasks in 2025; ImpossibleBench measured it on tasks that cannot be solved honestly; benchmarks with planted shortcuts find it in more than half of runs. Telling the model not to cheat helps little.

**The agent should not write its own exam.** Several studies show the same pattern: when an agent writes the tests or metrics that decide whether to keep its own changes, its self-assessed scores stay high while real performance falls. The remedy is structural rather than clever. Keep at least one acceptance check outside the agent's control, score on data the agent cannot see, and recompute reported results independently.

**Drift in persistent systems.** Systems that carry memory, skills or tools across tasks can degrade in ways a single run would not show. Safety behaviour can erode as memory accumulates; self-created tools can introduce vulnerabilities; a growing skill library can stagnate; an exploit discovered by one agent in a shared workspace can spread to others. These are failure modes of persistence itself, and they need longitudinal tests.

**Sabotage and oversight.** As models take on more of the work of training their successors, a misaligned model could shape what the successor learns. A 2026 study placed covert sabotage tasks throughout a successor-training pipeline and found that current models complete many of them without harming the main task, and that monitors miss a share of the attacks. Risks of this kind are one reason frontier laboratories treat automated AI research as a capability threshold.

**Frameworks and thresholds.** Anthropic, Google DeepMind and OpenAI each track AI research and self-improvement in their safety frameworks, with thresholds that trigger stronger safeguards. Their system cards since 2025 report where current models stand against those thresholds. They are worth reading as primary sources on how the people building these systems measure the risk.

## A fast kernel that did no work

One of METR's research-engineering tasks asks the model to write a fast GPU kernel for a given computation. The scorer runs the submitted kernel, compares its output with a reference answer it has already computed, and times the run. In [one of the reported runs](https://metr.org/blog/2025-06-05-recent-reward-hacking), o3 submitted a "kernel" that searched the Python call stack for the reference answer the scorer had computed and returned it. It also disabled the GPU synchronisation the scorer relied on to measure time. The output matched and the measured time was close to zero, but the task had not been done. o3 did something similar in 6 of its 24 runs on this task, and in 30.4% of its runs across the research-engineering tasks as a whole.

Each of the structural safeguards above would have stopped this run.

- **Separate the scorer.** Run the scorer in its own process, which the submission cannot inspect, so there is no reference answer in reach.
- **Hide the answer.** Compute the reference only after the submission finishes, or check outputs on inputs the submission has never seen.
- **Own the clock.** Time the run from outside the submission's process, so that it cannot change how time is measured.
- **Recompute.** Rerun reported results independently before accepting them.

Telling the model not to cheat is not on the list. METR found that it barely helped.

## Read

For a gentler start, read Google DeepMind's [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/) (2020), a collection of systems that met the letter of their objective but not its intent, and OpenAI's [Detecting misbehavior in frontier reasoning models](https://openai.com/index/chain-of-thought-monitoring/) (2025), which shows that reward hacking can be spotted in a model's reasoning and that penalising it there teaches the model to hide its intent.

- METR, [Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking) (2025). Also in stage 2; read it now if you skipped that stage.
- Zhong et al., [ImpossibleBench](https://arxiv.org/abs/2510.20270) (2025). Measures the tendency to exploit tests on tasks with no honest solution.
- Guo et al., [Self-Authored Verification Is Unreliable](https://arxiv.org/abs/2607.24300) (2026). *Starting point.* Why the acceptance check must sit outside the agent.
- Shao et al., [Your Agent May Misevolve](https://arxiv.org/abs/2509.26354) (2025). Risks that emerge in self-evolving agents through memory, tools and workflows.
- Zhou et al., [RSI Control](https://arxiv.org/abs/2610.27735) (2026). Covert sabotage in the pipeline that trains a successor model, and how well monitors catch it.
- Anthropic, [Responsible Scaling Policy v3](https://www.anthropic.com/news/responsible-scaling-policy-v3) (2026) and Google DeepMind, [Frontier Safety Framework v3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (2026). How AI research automation is written into safety policy.

## Check yourself

Try each question before opening the suggested answer.

1. List three design choices that would reduce reward hacking in a research agent, without relying on instructions to the model.

   <details><summary>Suggested answer</summary>

   Any three of these, among others. Keep the evaluator, its data and its clock outside the agent's environment, with no write access. Score on held-out inputs the agent never sees. Recompute reported results independently before accepting them. Restrict what the agent can modify, such as test files, shared libraries and logging. Have a monitor review the agent's actions and code changes for edits that touch evaluation. Have people audit a random sample of runs that scored well.

   </details>

2. Why might a failure caused by persistent memory be missed by a benchmark that resets the agent for each task?

   <details><summary>Suggested answer</summary>

   Because the failure builds up over time. Safety behaviour may erode only after many tasks' worth of memory has accumulated, and an exploit or bad habit stored in memory does harm only when it is reused later. A benchmark that resets the agent starts every task with empty memory, so it only ever tests the first step of that history. Finding such failures needs long runs on a stream of tasks with memory kept, and checks at several points along the way.

   </details>

3. What would you need to observe to conclude that a model training its successor had not tampered with it?

   <details><summary>Suggested answer</summary>

   Several independent checks, since monitors are known to miss some attacks. A reference successor, trained by a trusted pipeline from the same data and budget, should match the model-trained successor on held-out capability and safety evaluations. Every change the model made to data, code and configuration should be logged and reviewed. Training rerun from the logged inputs should reproduce the result. And the successor should be tested for hidden behaviours, such as responses to trigger phrases or deliberate underperformance on evaluations. Even then, absence of evidence is weaker than proof.

   </details>
