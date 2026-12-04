# Stage 10 · Returns, forecasts and open problems

[Roadmap](README.md) · Previous: [Failure modes and safety](09-failure-modes.md) · [中文](zh/10-open-problems.md)

Stage 1 ended on a question about returns: does each round of improvement buy more or less than one further round? This stage looks at how economists and forecasters have tried to answer it, what measurements from 2025 and 2026 add, and which problems remain open for anyone who wants to work on them.

## Key ideas

**Ideas get harder to find.** In the economy at large, research productivity has fallen steadily for decades; sustaining growth has needed ever more researchers. Automating research would add researchers cheaply and quickly, so the question becomes whether that addition outpaces the falling productivity. Growth models that let AI automate the production of ideas can produce explosive growth in principle, but tasks that resist automation can act as bottlenecks and keep growth bounded.

**Software as the fast loop.** The argument most relevant to AI itself concerns software. Algorithms for training language models have improved quickly, roughly halving the compute needed for a given performance every eight months between 2012 and 2023. If AI systems could do the research behind such gains, progress might accelerate even with hardware held fixed. Estimates of the returns to software research are uncertain, and serious analysts disagree about whether they exceed the threshold for runaway acceleration.

**What the measurements show so far.** In 2026 the frontier laboratories began publishing direct measurements. Anthropic reported that most of its merged code was written by Claude and that measured speed-ups on fixed research tasks had grown sharply within a year. OpenAI reported its agents completing a rising share of multi-hour internal research tasks. Google DeepMind's first holistic assessment found no significant acceleration yet. These measurements come from the developers themselves, use different definitions, and do not settle the question, but they move it from argument to data.

**Open problems.** The [main list](../README.md#open-problems) keeps a numbered list. In brief, the central questions are these:

- *Verifier co-evolution.* Can a loop improve its own verifier without learning to fool it?
- *Cheap grounding.* How can slow, grounded checks (experiments, proofs of the right statement) be made cheap enough to drive a loop, or be combined with fast surrogates without losing their authority?
- *Persistence that transfers.* What should a scientific system carry from one campaign to the next, and how do we tell knowledge from overfitting?
- *Evidence standards.* What should every RSI paper report: reruns, null controls, held-out results, budgets, so that claims can be compared?
- *Returns.* How can we measure, rather than assume, whether automated research accelerates?

## Read

- Bloom et al., [Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338) (2020). *Starting point.* The empirical baseline for any argument about accelerating research.
- Aghion, Jones and Jones, [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928) (2017). Growth models with AI in the idea production function, and the role of bottlenecks.
- Ho et al., [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812) (2024). How fast the software side has improved.
- Davidson and Houlden, [Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion) (2025). *Starting point.* A careful model of the software feedback loop with its uncertainties.
- Anthropic Institute, [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) (2026) and Google DeepMind, [Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) (2026). Two laboratories' own measurements, with different conclusions.
- Erdil and Besiroglu, [Explosive growth from AI automation](https://arxiv.org/abs/2309.11690) (2023). The arguments for and against, weighed one by one.

## Check yourself

1. Explain in two sentences why falling research productivity does not rule out accelerating progress once research is automated.
2. Why are measurements published by AI developers informative but not decisive, and what independent measurement would you want?
3. Choose one open problem above and describe the smallest experiment that would make progress on it.

You have reached the end of the path. The [main list](../README.md) has the rest of the field, organised by verifier, and the [papers by venue](../papers/README.md) index files every paper by where it appeared.
