# Stage 1 · What recursive self-improvement is

[Roadmap](README.md) · [Glossary](glossary.md) · Next: [The verifier decides](02-the-verifier.md) · [中文](zh/01-what-is-rsi.md)

A system improves itself recursively when the improvements it makes also make it better at making the next improvement. The idea is older than machine learning. What is new is that, since about 2022, working systems run such loops on real scientific problems, and the question has moved from whether this is possible to how far it goes and how we would know.

## Key ideas

**The original argument.** I. J. Good observed in 1965 that designing machines is itself an intellectual task. A machine better than people at that task could design a better machine, which could design a better one still, and so on: an "intelligence explosion". Whether this happens turns on returns. If each round of improvement buys more than one further round, progress accelerates; if it buys less, progress slows and stops. Most later work, formal and empirical, is an attempt to measure or bound those returns.

**Three orders of change.** It helps to ask what actually changes from one round to the next. The list uses three orders.

- *Order 0, the artifact.* The loop produces a better program, proof, molecule or hypothesis, but the system that produced it is unchanged. Run it on a new problem and it is no better than before. FunSearch's search for cap sets is the standard example.
- *Order 1, the agent.* Something about the system persists and transfers: weights retrained on verified outputs, a memory, a library of skills or tools. A fixed outer procedure does the improving. A theorem prover retrained each round on the proofs it found is order 1.
- *Order 2, the improver.* The improved system carries out the next round of improvement, or edits the procedure that improves it. The Self-Taught Optimizer (STOP) and the Darwin Gödel Machine are examples.

Only order 2 is recursive in the strict sense, but most of the field's evidence comes from orders 0 and 1, and the boundaries are instructive. A loop that refines one answer within a single run, retaining nothing, is not order 1, however many iterations it takes.

**Why science is a special case.** In science, what counts as an improvement is decided outside the system: by a proof checker, an experiment, a measurement, or the judgment of other scientists. This makes scientific RSI easier to audit than self-improvement on open-ended tasks, and also slower, because the check often costs far more than the proposal. Stage 2 takes up this point, which is the organising idea of the list.

## One round, step by step

[Polu et al. (2022)](https://arxiv.org/abs/2202.01344) trained a theorem prover for Lean in rounds. One round went like this.

1. **Propose.** The current prover attempts every statement in a large pool of theorems it has not yet proved, sampling many candidate proofs for each.
2. **Verify.** Lean checks each candidate. A proof either checks or it does not, and no person reviews the results.
3. **Keep.** The proofs that check are added to the training data.
4. **Update.** The prover is fine-tuned on the enlarged data. The next round starts from the new prover, on the statements still unproved.

What carries over between rounds is the prover's weights, so the loop is order 1. Had the proofs been stored but the prover never retrained, each round would have been no better at proving than the one before, and the loop would be order 0. It would become order 2 only if the prover also changed the procedure, for example by choosing which statements to attempt next or how to sample proofs, and those changes were kept because later rounds went better. Over eight rounds the prover's success on held-out competition problems rose by a few percentage points: a real gain, and a modest one, which is typical of the field.

## Read

For a gentler start, read OpenAI's post [Solving (some) formal math olympiad problems](https://openai.com/index/formal-math/) (2022), which describes the loop above, and Google DeepMind's [post on FunSearch](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/) (2023), the standard order-0 example. Both are short and assume no background.

- Good, [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458(08)60418-0) (1965). *Starting point.* Short and still the clearest statement of the argument.
- Schmidhuber, [Gödel Machines](https://arxiv.org/abs/cs/0309048) (2003). A self-referential system that rewrites any part of itself once it can prove the rewrite is useful. Read it for the idea of a proof as the gate on self-modification.
- Zelikman et al., [Self-Taught Optimizer (STOP)](https://arxiv.org/abs/2310.02304) (2023). *Starting point.* A language-model scaffold improves the code that improves programs, including itself. Small, concrete, and honest about where it fails.
- Chen et al., [Recursive Self-Improvement in AI](https://arxiv.org/abs/2607.07663) (2026). Separates bounded self-refinement from open-ended RSI, and orders evaluators from formal verifiers to self-assessment.
- Hughes et al., [Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268) (2024). Why a self-improving system needs a stream of new, learnable problems, not just a fixed objective.

## Check yourself

Try each question before opening the suggested answer.

1. A prover is retrained each week on the proofs it found that week. Which order is it, and what would have to change for it to be order 2?

   <details><summary>Suggested answer</summary>

   Order 1. The weights persist from week to week and help on statements the prover has not yet seen, and the improving is done by a fixed procedure (sample, check, retrain) that the prover does not touch. For order 2 the improved prover would have to take part in its own improvement, for example by choosing which statements to train on or how to search, with those choices kept because the following weeks went better.

   </details>

2. Why does the definition of order 1 require that something *persists and transfers*, rather than only that results improve?

   <details><summary>Suggested answer</summary>

   Because results can improve without the system improving. Searching longer within one run finds better answers but leaves nothing behind (order 0). A system that stores its past answers retains something, but it is no better on new problems. Requiring that something persist and transfer separates a better agent from a longer search or a larger lookup table.

   </details>

3. Good's argument depends on returns. In one sentence, what would have to be true of returns for self-improvement to slow down rather than speed up?

   <details><summary>Suggested answer</summary>

   Each improvement would have to make the next one harder to find by more than it makes the system better at finding it, so that every round yields less than the round before and progress levels off.

   </details>
