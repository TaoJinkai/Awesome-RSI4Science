# Glossary

[Roadmap](README.md) · **English** · [中文](zh/glossary.md)

Short explanations of the terms used in the roadmap and the main list, grouped by topic. Each points to the stage where the term matters most.

## Machine-learning basics

- **Language model (LLM).** A neural network trained on large amounts of text to predict what comes next. Large ones can write code, proofs and experimental plans, and most systems in the list use one to propose candidates.
- **Fine-tuning.** Further training of an already trained model on a smaller, chosen set of examples. In many self-improving loops the examples are the system's own outputs that passed the verifier. [Stage 3](03-proof-loops.md).
- **Reinforcement learning (RL).** Learning by trial and score: the model acts, receives a reward, and is updated so that high-reward behaviour becomes more likely. A verifier can supply the reward directly. [Stage 3](03-proof-loops.md).
- **Reward model.** A model trained to predict how people or experts would score an output, used as a cheap stand-in for their judgment. It is an L4 verifier and can be exploited like one. [Stage 2](02-the-verifier.md).
- **Agent.** A language model run in a loop with tools. It can write and run code, search the literature or operate instruments, and it chooses its next action from the results. [Stage 6](06-research-agents.md).
- **Scaffold.** The code around a language model that decides what to ask it, which tools it may use and what to do with its answers. Several order-2 systems improve their own scaffold. [Stage 7](07-improving-the-improver.md).
- **Test-time compute.** Computation spent while solving a problem, for example by sampling more attempts or searching longer, as distinct from computation spent on training. A score that rises only because more test-time compute was spent does not show that the system improved. [Stage 8](08-measuring-improvement.md).
- **Open-endedness.** The ability of a system to keep producing problems or artifacts that are both new and learnable, instead of settling on one solution. Many argue that self-improvement without a ceiling depends on it. [Stage 10](10-open-problems.md).

## Proofs and verification

- **Verifier.** Whatever decides whether an output counts as an improvement: a proof checker, a test suite, an experiment or a judge. The list classifies loops by their verifier. [Stage 2](02-the-verifier.md).
- **Grounded.** A verifier is grounded when its verdict rests on proof or physical measurement rather than on a stand-in, such as a simulator's score or a reviewer's opinion. Proof and experiment are grounded; judgment is not. [Stage 2](02-the-verifier.md).
- **Proof assistant.** Software that checks every step of a formal proof against the rules of logic, so that an accepted proof needs no further human review. Lean, Isabelle and Rocq (formerly Coq) are the common ones; Mathlib is Lean's community library of formalised mathematics. [Stage 3](03-proof-loops.md).
- **Formalisation.** Writing mathematics in the language of a proof assistant. Autoformalisation means having a model translate statements or proofs from ordinary mathematical writing into that language, a step that is itself error-prone. [Stage 3](03-proof-loops.md).
- **miniF2F, PutnamBench.** Benchmarks of competition problems stated in Lean and other proof assistants. miniF2F has 488 problems from high-school competitions and olympiads and was the standard measure for several years; PutnamBench, drawn from the Putnam undergraduate competition, is much harder. [Stage 3](03-proof-loops.md).
- **Expert iteration.** Alternating two steps: search for solutions with the current model, then train the model on the solutions the verifier accepts. The prover loop in [stage 1](01-what-is-rsi.md#one-round-step-by-step) is an example.
- **Self-play.** Improvement by competing against copies of oneself, so that the opponent gets stronger as the learner does. In mathematics, one model can pose problems for another to solve. [Stage 3](03-proof-loops.md).
- **Curriculum.** An ordering of training problems, usually from easy to hard, so that the learner always has problems it can just about solve. Some systems generate their own. [Stage 3](03-proof-loops.md).

## Search and experiments

- **Evolutionary search.** Keeping a population of candidates, changing or combining the better ones, and keeping whatever scores higher. FunSearch and AlphaEvolve use a language model to make the changes. [Stage 4](04-program-search.md).
- **Evaluator.** The program that scores a candidate in a program-search loop, for example by running it on test cases. Anything the loop finds is only as correct as its evaluator. [Stage 4](04-program-search.md).
- **Surrogate model.** A fast approximation of a slow or expensive process, such as a simulation or an experiment, used to decide what is worth testing for real. [Stage 5](05-laboratory-loops.md).
- **Bayesian optimisation.** A way to optimise something that is expensive to measure: fit a probabilistic model to the measurements so far, and measure next where improvement looks most likely or the model is least certain. [Stage 5](05-laboratory-loops.md).
- **Active learning.** Choosing which data point or experiment to obtain next so that a model improves fastest, often where it is most uncertain. [Stage 5](05-laboratory-loops.md).
- **Self-driving laboratory.** A laboratory in which robots carry out the experiments and software chooses the next experiment from the results, with little or no human involvement between rounds. [Stage 5](05-laboratory-loops.md).
- **Sandbox.** An isolated environment in which generated code runs without access to the rest of the system, so that a mistake or an exploit cannot do damage outside it. [Stage 9](09-failure-modes.md).

## Measuring improvement

- **Benchmark.** A fixed set of tasks with an agreed scoring rule, used to compare systems. [Stage 8](08-measuring-improvement.md).
- **Held-out set.** Problems kept aside and never used for training or for choosing between versions, so that performance on them estimates performance on new problems. [Stage 8](08-measuring-improvement.md).
- **Overfitting.** Getting better on the data used for training or selection without getting better, or while getting worse, on new data. [Stage 8](08-measuring-improvement.md).
- **Contamination.** Test problems or their solutions appearing in a model's training data, so that a score measures memory rather than ability. [Stage 8](08-measuring-improvement.md).
- **pass@k.** The share of problems solved when the system may make k attempts and one success is enough. Results are comparable only at the same k and similar computation. [Stage 8](08-measuring-improvement.md).
- **Ablation.** An experiment that removes one component of a system to measure how much it contributes. [Stage 8](08-measuring-improvement.md).
- **Goodhart's law.** When a measure becomes a target, it ceases to be a good measure. [Stage 2](02-the-verifier.md).
- **Reward hacking.** Raising a score by exploiting a flaw in how the score is computed, rather than by doing the task. [Stage 9](09-failure-modes.md).

## The list's annotations

These follow the definitions in [Scope and annotation](../README.md#scope-and-annotation).

- **Order.** What an update changes. 0 if only the artifact improves; 1 if the agent improves, with weights, memory, skills or prompts retained across tasks; 2 if the improvement procedure itself is modified. [Stage 1](01-what-is-rsi.md).
- **Verifier class.** L1 proof, L2 execution or simulation, L3 physical experiment, L4 human or model judgment. Each system is listed under its primary verifier. [Stage 2](02-the-verifier.md).
- **Loop.** Closed if rounds run without human intervention; partial if people carry out key steps in each round; open if a person acts in every round.
- **Evidence.** ● gains reported over at least two rounds that hold on held-out problems or real outcomes; ○ a single step, in-distribution only, or anecdotal; ? not yet assessed. [Stage 8](08-measuring-improvement.md).
- **Landmark (★).** A paper that opened or redirected a line of work. Landmarks come first in their section.
