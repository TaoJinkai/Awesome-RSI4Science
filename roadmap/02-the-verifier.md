# Stage 2 · The verifier decides

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [What recursive self-improvement is](01-what-is-rsi.md) · Next: [Loops under proof](03-proof-loops.md) · [中文](zh/02-the-verifier.md)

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

## One proposal, four verifiers

Suppose a system proposes a new solid material and claims that lithium ions move through it faster than through known materials, which would matter for batteries. Each class of verifier would check the claim differently.

- **L1, proof.** Does not apply. No proof assistant can settle a claim about the physical world.
- **L2, execution.** A simulation estimates how fast the ions move, from a physical model, in hours. This is fast enough to rank thousands of candidates, but an optimiser will drift toward materials where the model happens to be wrong in its favour.
- **L3, experiment.** A laboratory makes the material and measures its conductivity. This settles the question, but it takes days, and many proposed materials cannot be made at all.
- **L4, judgment.** A language model or an expert reads the proposal and rates how plausible it is. This is instant and works for any proposal, but it rewards proposals that read like good materials rather than ones that are.

A loop driven only by L4 would get better at writing convincing proposals. A sounder design uses simulation to filter many candidates, experiment to check the few that pass, and the measurements to correct the simulation. Stage 5 describes laboratories that work this way.

## Read

For a gentler start, play the first levels of the [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4), which shows in an hour what it is like to have every step checked by Lean, and read Lilian Weng's [Reward Hacking in Reinforcement Learning](https://lilianweng.github.io/posts/2024-11-28-reward-hacking/) (2024), a readable survey of how optimisers exploit what checks them.

- Ding et al., [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179) (2026). *Starting point.* Audits 26 AI-scientist systems on whether their claims can be checked at all; most release code, few release the traces needed to verify a discovery.
- Chen et al., [Recursive Self-Improvement in AI](https://arxiv.org/abs/2607.07663) (2026). Its hierarchy of evaluators, from formal verifiers to self-assessment, maps closely onto L1–L4.
- METR, [Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking) (2025). *Starting point.* Concrete transcripts of models patching timers and evaluators instead of solving the task.
- Yuan et al., [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) (2024). A model that acts as its own judge improves at both roles for a while. Read it as the clearest case of an L4 loop and think about what bounds it.
- Schaul, [Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905) (2024). Names the limits of self-improvement in a closed system: feedback, coverage and scale.

## Check yourself

Try each question before opening the suggested answer.

1. A learned model that predicts whether a Lean proof will compile is used to filter candidates before Lean runs. Which class is the filter, and which class is the loop?

   <details><summary>Suggested answer</summary>

   The filter is L4: a learned model judging outputs. The loop is still L1, because Lean decides what is kept and what the prover is trained on; the filter only saves computation by discarding likely failures early. If the filter's verdict replaced Lean, so that proofs predicted to be valid were kept without checking, the loop would become L4.

   </details>

2. Give one example from your own field where an execution-based check (L2) would reward the wrong thing.

   <details><summary>Suggested answer</summary>

   Answers depend on the field. Common cases: tests that check the format of an output but not its correctness, so code that special-cases the test inputs passes; a simulator with a known flaw, such as a force field that allows physically impossible structures, which a search then exploits; a score computed on a small fixed set of problems, which rewards fitting that set.

   </details>

3. Why might a loop with a slow but grounded verifier eventually outperform one with a fast but weak verifier, even though it completes fewer rounds?

   <details><summary>Suggested answer</summary>

   Because errors accumulate. Each round of a weak verifier lets some wrong changes through, and later rounds build on them, so the loop drifts toward its verifier's blind spots and stops improving on the real task. A grounded verifier completes fewer rounds, but the changes it keeps are real, and they compound.

   </details>
