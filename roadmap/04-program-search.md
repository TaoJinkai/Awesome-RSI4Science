# Stage 4 · Discovery by program search

[Roadmap](README.md) · Previous: [Loops under proof](03-proof-loops.md) · Next: [Laboratory loops](05-laboratory-loops.md) · [中文](zh/04-program-search.md)

Many scientific questions can be posed as "find an object that scores well", where the score can be computed: a large cap set, a fast kernel, a tight bound, an accurate fit. For such questions a language model can propose programs that construct candidates, an evaluator can score them, and an evolutionary search can keep the best. This is the most active part of the field, and the part where results most often reach the scientific literature.

## Key ideas

**The evaluator is the referee.** In FunSearch (2023) and AlphaEvolve (2025), a language model edits programs drawn from a database of earlier attempts, and an evaluator runs each new program and scores its output. The model is never trained; what improves is the population of programs. These loops are order 0, but they have produced new results in combinatorics, analysis and algorithm design, including new lower bounds for Ramsey numbers and a lower matrix-multiplication exponent.

**Open versions and the question of what matters.** OpenEvolve, ShinkaEvolve and many successors reproduce the method with open models. They have also made it possible to test it. Careful comparisons show that simple baselines are often competitive and that rankings between search strategies change with the random seed and the budget. The search space, meaning how the problem is posed and what the evaluator rewards, tends to matter more than the search algorithm.

**From order 0 to order 1.** A natural next step is to let the search improve the model that proposes programs. EvoTune, ThetaEvolve and TTT-Discover fine-tune the language model on the outcomes of its own search, either across problems or on a single target problem at test time. This turns a search procedure into a learning system, with gains that carry over to new problems.

**Where it stops.** Program search needs a score that a computer can compute, and it optimises exactly that score. Where the evaluator is a faithful proxy for the scientific question, as in extremal combinatorics, the results are reliable. Where it is a benchmark or a simulator, the loop can exploit the gap between the proxy and the question, and the result needs a separate check.

## Read

- Romera-Paredes et al., [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) (2023). *Starting point.* The method in its simplest form, with a result that mathematicians cared about.
- Novikov et al., [AlphaEvolve](https://arxiv.org/abs/2506.13131) (2025). *Starting point.* Whole-file code evolution across mathematics and Google's own infrastructure; note the claim that one evolved kernel sped up training of the model that runs the loop.
- Georgiev et al., [AlphaEvolve for mathematics](https://arxiv.org/abs/2511.02864) (2025). 67 problems, with a frank account of which constructions were only rediscovered.
- Nagda et al., [Ramsey numbers](https://arxiv.org/abs/2603.09172) (2026). Nine improved lower bounds from search programs that the system wrote.
- Gideoni et al., [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805) (2026). Read this before trusting any comparison between search methods.
- Yuksekgonul et al., [TTT-Discover](https://arxiv.org/abs/2601.16175) (2026). Reinforcement learning on a single problem at test time, which moves program search from order 0 towards order 1.

## Check yourself

1. In FunSearch, what improves from round to round, and what stays fixed?
2. Why can a program-search result in combinatorics be trusted more readily than one on a machine-learning benchmark?
3. A paper reports that its search method beats AlphaEvolve on one run per problem. What would you ask for before believing the ranking?
