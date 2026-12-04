# Stage 7 · Improving the improver

[Roadmap](README.md) · Previous: [Research agents and judgment](06-research-agents.md) · Next: [Measuring improvement](08-measuring-improvement.md) · [中文](zh/07-improving-the-improver.md)

The loops in stages 3 to 6 improve an artifact or an agent while a fixed procedure does the improving. The systems in this stage go one level up. They edit their own code, prompts or tools, and in some cases the procedure that decides which edits to keep. This is recursion in the strict sense of stage 1, and it is where the gap between ambition and evidence is widest.

## Key ideas

**Self-editing agents.** The Self-Taught Optimizer (2023) applied its improvement routine to itself and found better versions over a few rounds, with gains on tasks it was not tuned for. Automated Design of Agentic Systems (2024) and the Gödel Agent (2024) let a model write and revise whole agent designs. The Darwin Gödel Machine (2025) kept an open-ended archive of self-modified coding agents and roughly doubled its score on SWE-bench by selecting and modifying earlier versions. Later systems refined how to choose which version to modify next.

**Editing the procedure itself.** In most of these systems, the outer procedure (how candidates are proposed, scored and kept) stays fixed. Hyperagents (2026) made that procedure editable too, and reported that improvement procedures learned on one domain transferred to another where a fixed procedure made no progress. This is the clearest current example of order 2.

**Why these loops are mostly checked by execution.** Nearly all order-2 systems are scored on coding or agent benchmarks, because a benchmark gives a fast, automatic signal for each candidate version. This creates a tension the list draws attention to: the loops that change themselves the most are the furthest from proof and measurement. Their gains are real on the benchmark; whether they carry over to research tasks is mostly untested.

**Limits on safe self-modification.** A self-modifying system has to decide whether a modification is an improvement. The Gödel Machine asked for a proof; the Löbian obstacle shows that a system relying on proofs cannot fully trust a successor that uses the same proof system. Practical systems use statistics instead, and a statistical Gödel machine (2025) shows how to accept a self-edit only when the gain is significant. The same question returns in stage 9 as a safety problem: what stops a self-editing system from editing the check?

## Read

- Zelikman et al., [STOP](https://arxiv.org/abs/2310.02304) (2023). *Starting point.* Recursion on a small scale, with a section on attempts to disable the sandbox.
- Hu et al., [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) (2024). A meta-agent that writes new agents in code.
- Zhang et al., [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) (2025). *Starting point.* Open-ended self-modification with an archive; note the ablations without self-improvement and without open-endedness.
- Zhang et al., [Hyperagents](https://arxiv.org/abs/2603.19461) (2026). The improvement procedure becomes editable and transfers across domains.
- Yudkowsky and Herreshoff, [Tiling Agents and the Löbian Obstacle](https://intelligence.org/files/TilingAgentsDraft.pdf) (2013). The formal limit on trusting a successor by proof.
- Wu et al., [SGM: A Statistical Gödel Machine](https://arxiv.org/abs/2510.10232) (2025). Accept a self-edit only when the evidence for the gain is statistically sound.

## Check yourself

1. In the Darwin Gödel Machine, what is the improver, and does it change?
2. Why is a coding benchmark a convenient verifier for order-2 loops, and what does that convenience cost?
3. A self-editing agent can modify any file except its evaluator. Name two ways it could still influence how it is evaluated.
