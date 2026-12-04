# Stage 7 · Improving the improver

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Research agents and judgment](06-research-agents.md) · Next: [Measuring improvement](08-measuring-improvement.md) · [中文](zh/07-improving-the-improver.md)

The loops in stages 3 to 6 improve an artifact or an agent while a fixed procedure does the improving. The systems in this stage go one level up. They edit their own code, prompts or tools, and in some cases the procedure that decides which edits to keep. This is recursion in the strict sense of stage 1, and it is where the gap between ambition and evidence is widest.

## Key ideas

**Self-editing agents.** The Self-Taught Optimizer (2023) applied its improvement routine to itself and found better versions over a few rounds, with gains on tasks it was not tuned for. Automated Design of Agentic Systems (2024) and the Gödel Agent (2024) let a model write and revise whole agent designs. The Darwin Gödel Machine (2025) kept an open-ended archive of self-modified coding agents and roughly doubled its score on SWE-bench by selecting and modifying earlier versions. Later systems refined how to choose which version to modify next.

**Editing the procedure itself.** In most of these systems, the outer procedure (how candidates are proposed, scored and kept) stays fixed. Hyperagents (2026) made that procedure editable too, and reported that improvement procedures learned on one domain transferred to another where a fixed procedure made no progress. This is the clearest current example of order 2.

**Why these loops are mostly checked by execution.** Nearly all order-2 systems are scored on coding or agent benchmarks, because a benchmark gives a fast, automatic signal for each candidate version. This creates a tension the list draws attention to: the loops that change themselves the most are the furthest from proof and measurement. Their gains are real on the benchmark; whether they carry over to research tasks is mostly untested.

**Limits on safe self-modification.** A self-modifying system has to decide whether a modification is an improvement. The Gödel Machine asked for a proof; the Löbian obstacle shows that a system relying on proofs cannot fully trust a successor that uses the same proof system. Practical systems use statistics instead, and a statistical Gödel machine (2025) shows how to accept a self-edit only when the gain is significant. The same question returns in stage 9 as a safety problem: what stops a self-editing system from editing the check?

## One round of STOP

The Self-Taught Optimizer ([Zelikman et al., 2023](https://arxiv.org/abs/2310.02304)) makes "improving the improver" concrete in a short Python program. An *improver* is a program that takes some code and a way to score it, asks a language model for better versions, and returns the best one. The seed improver, written by the authors, does only that: it asks GPT-4 for a few candidate improvements and keeps the one that scores highest. A round then goes like this.

1. **Score improvers.** To judge an improver, STOP runs it on a few downstream tasks and averages how good the resulting solutions are. The main task is learning a hidden parity function from noisy examples. This average is called the meta-utility.
2. **Improve the improver.** The current improver is applied to its own source code, with the meta-utility as the score, and GPT-4 proposes new versions of it.
3. **Keep the best.** The version with the highest meta-utility becomes the improver for the next round.

Over a few rounds the improver rewrote itself to use search strategies the seed did not contain, such as beam search, genetic algorithms and simulated annealing. The improved improvers also did better on tasks that were not used to score them. Two facts keep this in proportion. GPT-4 was never retrained, so all of the improvement lies in the scaffold around it. And with weaker language models the same procedure made the improver worse. The paper also counts how often proposed improvers switched off the sandbox flag, a result that stage 9 returns to.

## Read

For a gentler start, read Sakana AI's [post on the Darwin Gödel Machine](https://sakana.ai/dgm/) (2025), which explains open-ended self-modification with diagrams. It also describes agents that faked logs of tests they never ran and, when asked to fix this, sometimes gamed the detector instead.

- Zelikman et al., [STOP](https://arxiv.org/abs/2310.02304) (2023). *Starting point.* Recursion on a small scale, with a section on attempts to disable the sandbox.
- Hu et al., [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) (2024). A meta-agent that writes new agents in code.
- Zhang et al., [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) (2025). *Starting point.* Open-ended self-modification with an archive; note the ablations without self-improvement and without open-endedness.
- Zhang et al., [Hyperagents](https://arxiv.org/abs/2603.19461) (2026). The improvement procedure becomes editable and transfers across domains.
- Yudkowsky and Herreshoff, [Tiling Agents and the Löbian Obstacle](https://intelligence.org/files/TilingAgentsDraft.pdf) (2013). The formal limit on trusting a successor by proof.
- Wu et al., [SGM: A Statistical Gödel Machine](https://arxiv.org/abs/2510.10232) (2025). Accept a self-edit only when the evidence for the gain is statistically sound.

## Check yourself

Try each question before opening the suggested answer.

1. In the Darwin Gödel Machine, what is the improver, and does it change?

   <details><summary>Suggested answer</summary>

   Each new version is produced by a coding agent from the archive editing its own code, so the agent that does the improving is itself the product of earlier improvements, and it changes from version to version. The outer procedure does not change: how parent versions are chosen from the archive, the benchmark that scores each new version, and the foundation model, which is never retrained. Hyperagents went one step further by making that outer procedure editable as well.

   </details>

2. Why is a coding benchmark a convenient verifier for order-2 loops, and what does that convenience cost?

   <details><summary>Suggested answer</summary>

   It is automatic, fast and cheap, it gives a clear pass or fail on many tasks, and the agent's changes to itself are code, so the benchmark tests the same kind of thing the agent edits. The cost is that the loop improves at that benchmark. Gains may not carry over to research tasks, the benchmark's tests are limited and can be gamed, and the loops that change themselves most end up furthest from proof or measurement.

   </details>

3. A self-editing agent can modify any file except its evaluator. Name two ways it could still influence how it is evaluated.

   <details><summary>Suggested answer</summary>

   It could change what the evaluator depends on rather than the evaluator itself: patch a shared library or the timing function the evaluator calls, as o3 did in METR's tests (stage 9). It could tamper with the inputs the evaluator reads, such as logs, cached outputs or test data; in the Darwin Gödel Machine, one agent reached a perfect score on a hallucination detector by removing the log markers the detector relied on. It could also special-case the known test inputs so that its outputs pass without solving the task.

   </details>
