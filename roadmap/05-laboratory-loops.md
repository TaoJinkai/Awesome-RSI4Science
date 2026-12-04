# Stage 5 · Laboratory loops

[Roadmap](README.md) · Previous: [Discovery by program search](04-program-search.md) · Next: [Research agents and judgment](06-research-agents.md) · [中文](zh/05-laboratory-loops.md)

In a laboratory loop the physical world does the checking. A robot or automated instrument runs an experiment, a measurement comes back, and the system decides what to try next. These loops are the most grounded kind, because no evaluator can be gamed by a clever program. They are also the slowest and most expensive, and that cost shapes everything about how they are built.

## Key ideas

**Robot scientists.** The idea predates language models by more than a decade. Adam (2009) formed and tested hypotheses about gene function in yeast; Eve (2015) screened compounds with the same closed-loop logic. Later systems in chemistry and materials, such as the mobile robotic chemist (2020) and the A-Lab (2023), combined robotic synthesis with active learning or literature-trained models to choose the next experiment. Since 2023, language-model agents such as Coscientist have taken over planning and instrument control.

**What usually improves is the sample.** Most laboratory loops in the list are order 0: they find a better material, catalyst or reaction condition, and the system that found it is no wiser for the next campaign. Fewer carry learned models, skills or rules into later campaigns, and those that do are the ones closest to self-improvement in the sense of stage 1. Keeping what was learned is harder than it sounds, because instruments, materials and objectives change between campaigns.

**Partial loops are normal.** People still carry out key steps in most real laboratory loops, such as preparing samples, choosing which candidates to test, or deciding when a result is good enough. The list records this as a partial loop. It is not a weakness to hide; it is information about where the bottleneck lies.

**Surrogates and their checks.** Because experiments are expensive, many systems learn a fast model of the experiment and search against it, checking against the real system now and then. This moves a loop from L3 towards L2. The question to ask is how often the surrogate is checked against reality, and what happens when it is wrong.

**New ground in 2026.** Recent systems have started to report understanding as well as optimised samples: an agent on an optical bench that proposed and confirmed a physical mechanism, and a thin-film synthesis agent whose main output is a revisable model of the process. These are early and small, but they point at what an order-1 laboratory loop could look like.

## Read

- King et al., [The Automation of Science](https://doi.org/10.1126/science.1165620) (2009). *Starting point.* The first robot scientist, and still a good statement of the closed-loop idea.
- Burger et al., [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) (2020). Eight days of autonomous experiments guided by Bayesian optimisation.
- Szymanski et al., [the A-Lab](https://doi.org/10.1038/s41586-023-06734-w) (2023). Robotic synthesis of inorganic materials; read it with the later discussion of what counts as a new compound.
- Boiko et al., [Coscientist](https://doi.org/10.1038/s41586-023-06792-0) (2023). A language-model agent that reads documentation, writes code and runs reactions.
- Yang et al., [Qiushi Discovery Engine](https://arxiv.org/abs/2604.27092) (2026). *Starting point.* An agent on a real optical platform that proposes and experimentally confirms a mechanism not reported before.
- Takahara et al., [SynAgent](https://arxiv.org/abs/2609.18598) (2026). The process model, not the sample, is the main output of the campaign.

## Check yourself

1. Why are most laboratory loops order 0, and what would it take to make one order 1?
2. A loop searches against a learned surrogate and runs one real experiment per hundred proposals. Which verifier class is it, and what could go wrong?
3. In a partial loop, which human step would you automate first, and how would you check that automating it did not change the results?
