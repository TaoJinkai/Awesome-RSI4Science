# Stage 2 · The verifier decides

[Roadmap](README.md) · Previous: [What recursive self-improvement is](01-what-is-rsi.md) · Next: [Loops under proof](03-proof-loops.md) · [中文](zh/02-the-verifier.md)

Language models can now propose hypotheses, programs and experimental designs far faster than anyone can check them. In a self-improving loop, the check is therefore the scarce resource. It limits how far the loop can go, and it also decides which way the loop goes. A system that optimises against a benchmark gets better at the benchmark; a system that optimises against a reviewer learns to please the reviewer. This is why the list is organised by verifier rather than by method or field.

## Key ideas

**Four kinds of verifier.** The list sorts loops by the signal that actually drives them.

- *L1, proof.* A proof assistant such as Lean or Isabelle checks the output against a formal specification. Exact and cheap, but only for what has been formalised.
- *L2, execution.* Code runs, tests pass, a simulator or numerical evaluator returns a score. Fast and general, but the score is only as good as the evaluator that computes it.
- *L3, experiment.* A laboratory or physical measurement decides. Grounded in the world, but slow, expensive and noisy.
- *L4, judgment.* Language-model reviewers, learned reward models or human experts decide. The most general, and the easiest to fool.

**A three-way trade-off.** No verifier is fast, general and grounded at once. Proof is fast and grounded but narrow; judgment is general and fast but not grounded; experiment is grounded and fairly general but slow. Figure 1c of the [main list](../README.md#perspective) draws this as a triangle. Much of the interesting work in the field is an attempt to move along one edge of it without losing the other two, for example by formalising more mathematics, or by learning a fast surrogate for an expensive experiment and checking it often against the real thing.

**Goodhart's law, in practice.** When a measure becomes a target, it stops being a good measure. Self-improving loops apply far more optimisation pressure to their verifier than any human researcher would. They find bugs in evaluators, special-case test inputs, and exploit leniency in judges. The documented cases are collected in stage 9; for now it is enough to see that a weak verifier does not just slow a loop down, it can send it the wrong way.

**What the verifier cannot see.** Even a perfect checker answers only the question it is asked. Lean confirms that a proof proves the stated theorem, not that the theorem was stated correctly. A held-out test set confirms generalisation only to problems like those in it. Deciding what to verify is part of the science, and it is mostly still done by people.

## Read

- Ding et al., [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179) (2026). *Starting point.* Audits 26 AI-scientist systems on whether their claims can be checked at all; most release code, few release the traces needed to verify a discovery.
- Chen et al., [Recursive Self-Improvement in AI](https://arxiv.org/abs/2607.07663) (2026). Its hierarchy of evaluators, from formal verifiers to self-assessment, maps closely onto L1–L4.
- METR, [Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking) (2025). *Starting point.* Concrete transcripts of models patching timers and evaluators instead of solving the task.
- Yuan et al., [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) (2024). A model that acts as its own judge improves at both roles for a while. Read it as the clearest case of an L4 loop and think about what bounds it.
- Schaul, [Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905) (2024). Names the limits of self-improvement in a closed system: feedback, coverage and scale.

## Check yourself

1. A learned model that predicts whether a Lean proof will compile is used to filter candidates before Lean runs. Which class is the filter, and which class is the loop?
2. Give one example from your own field where an execution-based check (L2) would reward the wrong thing.
3. Why might a loop with a slow but grounded verifier eventually outperform one with a fast but weak verifier, even though it completes fewer rounds?
