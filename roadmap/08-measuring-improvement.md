# Stage 8 · Measuring improvement

[Roadmap](README.md) · Previous: [Improving the improver](07-improving-the-improver.md) · Next: [Failure modes and safety](09-failure-modes.md) · [中文](zh/08-measuring-improvement.md)

A self-improving loop reports that it got better. This stage is about deciding whether to believe it. The standard the list applies is simple to state: gains over at least two rounds that also hold on problems the loop did not select on, or in real outcomes. Many papers do not meet it, often for reasons that are easy to fix once seen.

## Key ideas

**Selection is not improvement.** A loop that keeps whatever scores best on an evaluation set will report gains even when nothing has improved, because it selects on noise. The effect grows with the number of candidates and shrinks with the size of the evaluation set. A 2026 study of this winner's curse found reported gains 13 to 20 points above held-out gains when 16 items were reused for selection. The fix is to score the final system on data never used for selection, and to report the uncertainty.

**Placebos and null controls.** Research agents also credit changes that do nothing. Given patches that leave the result unchanged except for run-to-run noise, agents claimed improvements, at rates that rose sharply under some protocols. A benchmark that reports only how often agents find real improvements, and not how often they claim false ones, measures half of what matters.

**Rounds and reruns.** One run of a loop is one sample. Whether a gain survives a rerun of the loop with a different seed, and whether it keeps growing over rounds or levels off, are separate questions from whether the final number is high. A 2026 audit of 90 studies that describe their systems as RSI found that 60% evaluate on tasks unused for selection, 22% rerun the full loop at least twice, and only 4 of the 26 that claim a better improvement procedure compare procedures from the same starting point at a matched budget.

**Benchmarks for loops, not attempts.** Most agent benchmarks score a single attempt. A newer group measures improvement across rounds: whether persistent agents beat reset ones on a stream of tasks, and whether a system can turn the feedback from one improvement into the next. Early results agree that current systems make a strong first improvement and struggle to chain them.

**Measuring the pace.** A separate line of work measures how fast AI capability, and AI's contribution to AI research, is growing. Time-horizon measurements track the length of tasks agents can complete; randomised trials test whether AI tools actually speed up skilled work. The two do not always agree, which is itself informative. Stage 10 returns to these measurements.

## Read

- Chen et al., [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) (2026). *Starting point.* What evidence lies behind 90 claims of recursive self-improvement, coded from the full text.
- Hu and Tang, [The Winner's Curse in LLM Self-Improvement Loops](https://arxiv.org/abs/2610.09239) (2026). *Starting point.* Selection noise, lock-in and acceptance rules, with a practical fix.
- Šuppa and Kopčan, [The Placebo Improvement](https://arxiv.org/abs/2612.02507) (2026). How often agents claim credit for changes that do nothing.
- Qin et al., [From AutoResearch to Continual AutoResearch](https://arxiv.org/abs/2611.05108) (2026). Persistent against reset agents on matched task streams.
- Chan et al., [MLE-bench](https://arxiv.org/abs/2410.07095) (2024) and Wijk et al., [RE-Bench](https://arxiv.org/abs/2411.15114) (2024). The two benchmarks most used to measure AI research engineering against human baselines.
- Kwa et al., [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) (2025) and Becker et al., [a randomised trial of AI and developer productivity](https://arxiv.org/abs/2507.09089) (2025). Read together.

## Check yourself

1. A loop tries 200 variants and keeps the best on a 50-item validation set. Why is the reported gain biased, and how would you estimate the true gain?
2. What does a null control look like for a research agent that claims to have improved a training recipe?
3. A paper shows its loop improving over ten rounds in a single run. What two further results would raise your confidence most?
