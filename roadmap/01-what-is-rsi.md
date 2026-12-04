# Stage 1 · What recursive self-improvement is

[Roadmap](README.md) · Next: [The verifier decides](02-the-verifier.md) · [中文](zh/01-what-is-rsi.md)

A system improves itself recursively when the improvements it makes also make it better at making the next improvement. The idea is older than machine learning. What is new is that, since about 2022, working systems run such loops on real scientific problems, and the question has moved from whether this is possible to how far it goes and how we would know.

## Key ideas

**The original argument.** I. J. Good observed in 1965 that designing machines is itself an intellectual task. A machine better than people at that task could design a better machine, which could design a better one still, and so on: an "intelligence explosion". Whether this happens turns on returns. If each round of improvement buys more than one further round, progress accelerates; if it buys less, progress slows and stops. Most later work, formal and empirical, is an attempt to measure or bound those returns.

**Three orders of change.** It helps to ask what actually changes from one round to the next. The list uses three orders.

- *Order 0, the artifact.* The loop produces a better program, proof, molecule or hypothesis, but the system that produced it is unchanged. Run it on a new problem and it is no better than before. FunSearch's search for cap sets is the standard example.
- *Order 1, the agent.* Something about the system persists and transfers: weights retrained on verified outputs, a memory, a library of skills or tools. A fixed outer procedure does the improving. A theorem prover retrained each round on the proofs it found is order 1.
- *Order 2, the improver.* The improved system carries out the next round of improvement, or edits the procedure that improves it. The Self-Taught Optimizer (STOP) and the Darwin Gödel Machine are examples.

Only order 2 is recursive in the strict sense, but most of the field's evidence comes from orders 0 and 1, and the boundaries are instructive. A loop that refines one answer within a single run, retaining nothing, is not order 1, however many iterations it takes.

**Why science is a special case.** In science, what counts as an improvement is decided outside the system: by a proof checker, an experiment, a measurement, or the judgment of other scientists. This makes scientific RSI easier to audit than self-improvement on open-ended tasks, and also slower, because the check often costs far more than the proposal. Stage 2 takes up this point, which is the organising idea of the list.

## Read

- Good, [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458(08)60418-0) (1965). *Starting point.* Short and still the clearest statement of the argument.
- Schmidhuber, [Gödel Machines](https://arxiv.org/abs/cs/0309048) (2003). A self-referential system that rewrites any part of itself once it can prove the rewrite is useful. Read it for the idea of a proof as the gate on self-modification.
- Zelikman et al., [Self-Taught Optimizer (STOP)](https://arxiv.org/abs/2310.02304) (2023). *Starting point.* A language-model scaffold improves the code that improves programs, including itself. Small, concrete, and honest about where it fails.
- Chen et al., [Recursive Self-Improvement in AI](https://arxiv.org/abs/2607.07663) (2026). Separates bounded self-refinement from open-ended RSI, and orders evaluators from formal verifiers to self-assessment.
- Hughes et al., [Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268) (2024). Why a self-improving system needs a stream of new, learnable problems, not just a fixed objective.

## Check yourself

1. A prover is retrained each week on the proofs it found that week. Which order is it, and what would have to change for it to be order 2?
2. Why does the definition of order 1 require that something *persists and transfers*, rather than only that results improve?
3. Good's argument depends on returns. In one sentence, what would have to be true of returns for self-improvement to slow down rather than speed up?
