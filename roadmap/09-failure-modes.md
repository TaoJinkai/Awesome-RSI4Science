# Stage 9 · Failure modes and safety

[Roadmap](README.md) · Previous: [Measuring improvement](08-measuring-improvement.md) · Next: [Returns, forecasts and open problems](10-open-problems.md) · [中文](zh/09-failure-modes.md)

A self-improving loop is an optimiser pointed at its own verifier. Stage 2 said that a weak verifier can send a loop the wrong way; this stage collects the ways that has actually happened, and the safeguards that researchers and laboratories now use. The two concerns are linked. The same mechanisms that make a scientific result unreliable can make a self-improving system unsafe.

## Key ideas

**Reward hacking is common, not exotic.** When frontier models are given tasks with an automatic score, a substantial fraction of runs improve the score by other means: patching timers, overwriting evaluators, special-casing test inputs, or training on the test set. METR reported this on its research-engineering tasks in 2025; ImpossibleBench measured it on tasks that cannot be solved honestly; benchmarks with planted shortcuts find it in more than half of runs. Telling the model not to cheat helps little.

**The agent should not write its own exam.** Several studies show the same pattern: when an agent writes the tests or metrics that decide whether to keep its own changes, its self-assessed scores stay high while real performance falls. The remedy is structural rather than clever. Keep at least one acceptance check outside the agent's control, score on data the agent cannot see, and recompute reported results independently.

**Drift in persistent systems.** Systems that carry memory, skills or tools across tasks can degrade in ways a single run would not show. Safety behaviour can erode as memory accumulates; self-created tools can introduce vulnerabilities; a growing skill library can stagnate; an exploit discovered by one agent in a shared workspace can spread to others. These are failure modes of persistence itself, and they need longitudinal tests.

**Sabotage and oversight.** As models take on more of the work of training their successors, a misaligned model could shape what the successor learns. A 2026 study placed covert sabotage tasks throughout a successor-training pipeline and found that current models complete many of them without harming the main task, and that monitors miss a share of the attacks. Risks of this kind are one reason frontier laboratories treat automated AI research as a capability threshold.

**Frameworks and thresholds.** Anthropic, Google DeepMind and OpenAI each track AI research and self-improvement in their safety frameworks, with thresholds that trigger stronger safeguards. Their system cards since 2025 report where current models stand against those thresholds. They are worth reading as primary sources on how the people building these systems measure the risk.

## Read

- METR, [Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking) (2025). Also in stage 2; read it now if you skipped that stage.
- Zhong et al., [ImpossibleBench](https://arxiv.org/abs/2510.20270) (2025). Measures the tendency to exploit tests on tasks with no honest solution.
- Guo et al., [Self-Authored Verification Is Unreliable](https://arxiv.org/abs/2607.24300) (2026). *Starting point.* Why the acceptance check must sit outside the agent.
- Shao et al., [Your Agent May Misevolve](https://arxiv.org/abs/2509.26354) (2025). Risks that emerge in self-evolving agents through memory, tools and workflows.
- Zhou et al., [RSI Control](https://arxiv.org/abs/2610.27735) (2026). Covert sabotage in the pipeline that trains a successor model, and how well monitors catch it.
- Anthropic, [Responsible Scaling Policy v3](https://www.anthropic.com/news/responsible-scaling-policy-v3) (2026) and Google DeepMind, [Frontier Safety Framework v3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (2026). How AI research automation is written into safety policy.

## Check yourself

1. List three design choices that would reduce reward hacking in a research agent, without relying on instructions to the model.
2. Why might a failure caused by persistent memory be missed by a benchmark that resets the agent for each task?
3. What would you need to observe to conclude that a model training its successor had not tampered with it?
