# Stage 5 · Laboratory loops

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Discovery by program search](04-program-search.md) · Next: [Research agents and judgment](06-research-agents.md) · [中文](zh/05-laboratory-loops.md)

In a laboratory loop the physical world does the checking. A robot or automated instrument runs an experiment, a measurement comes back, and the system decides what to try next. These loops are the most grounded kind, because no evaluator can be gamed by a clever program. They are also the slowest and most expensive, and that cost shapes everything about how they are built.

## Key ideas

**Robot scientists.** The idea predates language models by more than a decade. Adam (2009) formed and tested hypotheses about gene function in yeast; Eve (2015) screened compounds with the same closed-loop logic. Later systems in chemistry and materials, such as the mobile robotic chemist (2020) and the A-Lab (2023), combined robotic synthesis with active learning or literature-trained models to choose the next experiment. Since 2023, language-model agents such as Coscientist have taken over planning and instrument control.

**What usually improves is the sample.** Most laboratory loops in the list are order 0: they find a better material, catalyst or reaction condition, and the system that found it is no wiser for the next campaign. Fewer carry learned models, skills or rules into later campaigns, and those that do are the ones closest to self-improvement in the sense of stage 1. Keeping what was learned is harder than it sounds, because instruments, materials and objectives change between campaigns.

**Partial loops are normal.** People still carry out key steps in most real laboratory loops, such as preparing samples, choosing which candidates to test, or deciding when a result is good enough. The list records this as a partial loop. It is not a weakness to hide; it is information about where the bottleneck lies.

**Surrogates and their checks.** Because experiments are expensive, many systems learn a fast model of the experiment and search against it, checking against the real system now and then. This moves a loop from L3 towards L2. The question to ask is how often the surrogate is checked against reality, and what happens when it is wrong.

**New ground in 2026.** Recent systems have started to report understanding as well as optimised samples: an agent on an optical bench that proposed and confirmed a physical mechanism, and a thin-film synthesis agent whose main output is a revisable model of the process. These are early and small, but they point at what an order-1 laboratory loop could look like.

## Eight days with a robotic chemist

[Burger et al. (2020)](https://doi.org/10.1038/s41586-020-2442-2) set a mobile robot to improve a photocatalyst, a mixture that uses light to produce hydrogen from water. The recipe had ten components whose amounts could vary, which gave more than 98 million possible experiments. Each round went as follows.

1. **Choose.** A Bayesian optimisation model, fitted to all measurements so far, picks a batch of mixtures: some because the model expects them to be better, others because it is unsure about them.
2. **Make.** The robot moves between ordinary laboratory stations, weighing solids, dispensing liquids and removing air from the sample vials.
3. **Measure.** The vials are exposed to light, and an instrument measures how much hydrogen each one produced.
4. **Update.** The new measurements are added to the model, which chooses the next batch.

Over eight days the robot ran 688 experiments, working 172 of the 192 hours, and found mixtures about six times as active as the initial formulations. The measurement is the verifier, so the loop is L3, and no person stepped in between rounds, so it is closed. What improved was the mixture. The model of the ten-component space did learn during the campaign, but it describes only this recipe, and a campaign on a different catalyst would start from nothing. That makes the loop order 0, like most laboratory loops, and it shows where the difficulty of order 1 lies: what one campaign learns has to be kept in a form that helps the next.

## Read

For a gentler start, read the University of Liverpool's [news story on the mobile robot](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/) (2020), which has a video of it at work, and Nature's news report [Robot chemist sparks row with claim it created new materials](https://www.nature.com/articles/d41586-023-03956-w) (2023), on the dispute over the A-Lab's results.

- King et al., [The Automation of Science](https://doi.org/10.1126/science.1165620) (2009). *Starting point.* The first robot scientist, and still a good statement of the closed-loop idea.
- Burger et al., [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) (2020). Eight days of autonomous experiments guided by Bayesian optimisation.
- Szymanski et al., [the A-Lab](https://doi.org/10.1038/s41586-023-06734-w) (2023). Robotic synthesis of inorganic materials; read it with the later discussion of what counts as a new compound.
- Boiko et al., [Coscientist](https://doi.org/10.1038/s41586-023-06792-0) (2023). A language-model agent that reads documentation, writes code and runs reactions.
- Yang et al., [Qiushi Discovery Engine](https://arxiv.org/abs/2604.27092) (2026). *Starting point.* An agent on a real optical platform that proposes and experimentally confirms a mechanism not reported before.
- Takahara et al., [SynAgent](https://arxiv.org/abs/2609.18598) (2026). The process model, not the sample, is the main output of the campaign.

## Check yourself

Try each question before opening the suggested answer.

1. Why are most laboratory loops order 0, and what would it take to make one order 1?

   <details><summary>Suggested answer</summary>

   Each campaign targets one material or reaction, with its own instruments and objective, and what the system learns is a model of that one design space. Campaigns are few and expensive, so there is little data from which to learn anything more general, and most systems are not built to carry knowledge forward. To be order 1, something would have to persist and help on a new campaign: a model trained across many campaigns, learned rules for synthesis, or robot skills that transfer. The evidence would be that a new campaign reaches a good result in fewer experiments than the same system starting from scratch.

   </details>

2. A loop searches against a learned surrogate and runs one real experiment per hundred proposals. Which verifier class is it, and what could go wrong?

   <details><summary>Suggested answer</summary>

   It is mainly L2, because the surrogate decides almost every step, with occasional L3 checks. The search will drift towards candidates the surrogate overrates, since those are the ones it scores highest. The few real experiments are spent on the surrogate's favourites, which are exactly where its errors are largest, so one check in a hundred may come too late or too seldom to correct it. Whether the loop works depends on how its real measurements are used to retrain the surrogate.

   </details>

3. In a partial loop, which human step would you automate first, and how would you check that automating it did not change the results?

   <details><summary>Suggested answer</summary>

   Answers vary. A sensible choice is the step that limits how many experiments can be run each day, or the one that adds the most variation between runs, often sample preparation or characterisation. To check the change, run the manual and the automated step side by side on the same set of samples, with repeats, and compare both the measured values and their spread. Keep measuring a reference sample with a known result at regular intervals, so that any drift after the change shows up.

   </details>
