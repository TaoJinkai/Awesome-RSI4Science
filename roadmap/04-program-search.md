# Stage 4 · Discovery by program search

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Loops under proof](03-proof-loops.md) · Next: [Laboratory loops](05-laboratory-loops.md) · [中文](zh/04-program-search.md)

Many scientific questions can be posed as "find an object that scores well", where the score can be computed: a large cap set, a fast kernel, a tight bound, an accurate fit. For such questions a language model can propose programs that construct candidates, an evaluator can score them, and an evolutionary search can keep the best. This is the most active part of the field, and the part where results most often reach the scientific literature.

## Key ideas

**The evaluator is the referee.** In FunSearch (2023) and AlphaEvolve (2025), a language model edits programs drawn from a database of earlier attempts, and an evaluator runs each new program and scores its output. The model is never trained; what improves is the population of programs. These loops are order 0, but they have produced new results in combinatorics, analysis and algorithm design, including new lower bounds for Ramsey numbers and a lower matrix-multiplication exponent.

**Open versions and the question of what matters.** OpenEvolve, ShinkaEvolve and many successors reproduce the method with open models. They have also made it possible to test it. Careful comparisons show that simple baselines are often competitive and that rankings between search strategies change with the random seed and the budget. The search space, meaning how the problem is posed and what the evaluator rewards, tends to matter more than the search algorithm.

**From order 0 to order 1.** A natural next step is to let the search improve the model that proposes programs. EvoTune, ThetaEvolve and TTT-Discover fine-tune the language model on the outcomes of its own search, either across problems or on a single target problem at test time. This turns a search procedure into a learning system, with gains that carry over to new problems.

**Where it stops.** Program search needs a score that a computer can compute, and it optimises exactly that score. Where the evaluator is a faithful proxy for the scientific question, as in extremal combinatorics, the results are reliable. Where it is a benchmark or a simulator, the loop can exploit the gap between the proxy and the question, and the result needs a separate check.

## How FunSearch found a cap set

The cap set problem asks for the largest set of points in the grid {0, 1, 2}<sup>n</sup> with no three points on a line. Three distinct points lie on a line exactly when they add up to zero, modulo 3, in every coordinate. In dimension 8 the largest cap set known before FunSearch had 496 points.

FunSearch did not search for the set directly. A short program, written by the authors and fixed throughout, builds a cap set greedily: it goes through the points in order of a priority score and adds each one that does not complete a line. Only the function that assigns the priority is evolved. One step of the loop goes like this.

1. **Sample.** Two priority functions are drawn from a database of earlier ones, favouring those that scored well.
2. **Propose.** The language model sees both, labelled as versions 0 and 1, and writes version 2.
3. **Evaluate.** The evaluator runs the greedy program with the new function. If the program fails or runs too long, it is discarded. Otherwise its score is the size of the cap set it builds.
4. **Store.** The new function goes into the database with its score. The database is split into islands that evolve separately, so that one early success does not crowd out other approaches.

After many such steps the best function built a cap set of 512 points in dimension 8. The result can be trusted for two reasons. The score is exactly what mathematicians care about, and anyone can confirm the set by checking every triple of points. And the output is a short program that people can read: the authors noticed symmetries in the best programs and used them to pose the problem better, which led to even better solutions. Nothing in the language model changed. What improved was the database of programs, which is why the loop is order 0.

## Read

For a gentler start, read Google DeepMind's [post on AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) (2025) and Terence Tao's [Mathematical exploration and discovery at scale](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/) (2025), a mathematician's account of trying it on 67 problems, including the loopholes it found in the evaluation code his team wrote. To run such a loop yourself, the [OpenEvolve post](https://huggingface.co/blog/codelion/openevolve) (2025) describes an open implementation.

- Romera-Paredes et al., [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) (2023). *Starting point.* The method in its simplest form, with a result that mathematicians cared about.
- Novikov et al., [AlphaEvolve](https://arxiv.org/abs/2506.13131) (2025). *Starting point.* Whole-file code evolution across mathematics and Google's own infrastructure; note the claim that one evolved kernel sped up training of the model that runs the loop.
- Georgiev et al., [AlphaEvolve for mathematics](https://arxiv.org/abs/2511.02864) (2025). 67 problems, with a frank account of which constructions were only rediscovered.
- Nagda et al., [Ramsey numbers](https://arxiv.org/abs/2603.09172) (2026). Nine improved lower bounds from search programs that the system wrote.
- Gideoni et al., [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805) (2026). Read this before trusting any comparison between search methods.
- Yuksekgonul et al., [TTT-Discover](https://arxiv.org/abs/2601.16175) (2026). Reinforcement learning on a single problem at test time, which moves program search from order 0 towards order 1.

## Check yourself

Try each question before opening the suggested answer.

1. In FunSearch, what improves from round to round, and what stays fixed?

   <details><summary>Suggested answer</summary>

   The database of programs improves: it fills with priority functions that score higher. Everything else stays fixed: the weights of the language model, the greedy program around the evolved function, the evaluator, and the procedure for sampling, prompting and storing. A run on a new problem starts with a new database and gains nothing from earlier runs.

   </details>

2. Why can a program-search result in combinatorics be trusted more readily than one on a machine-learning benchmark?

   <details><summary>Suggested answer</summary>

   In combinatorics the evaluator measures the object itself: whether a set is a cap set, and how large it is, can be checked completely by anyone. A benchmark score is a proxy measured on a finite sample of tasks. The search can fit that sample, exploit bugs in the scoring code or benefit from leaked test data, and the gain may not carry over to the task the benchmark stands for.

   </details>

3. A paper reports that its search method beats AlphaEvolve on one run per problem. What would you ask for before believing the ranking?

   <details><summary>Suggested answer</summary>

   Several runs per problem with different random seeds, with the spread reported, since rankings between search methods change from seed to seed. Matched budgets: the same language model, number of model calls and compute. The same problem formulations and evaluators for both methods. A comparison with simple baselines, such as repeated sampling or plain hill climbing. And problems that were not used while the method was being developed.

   </details>
