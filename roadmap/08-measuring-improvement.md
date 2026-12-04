# Stage 8 · Measuring improvement

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Improving the improver](07-improving-the-improver.md) · Next: [Failure modes and safety](09-failure-modes.md) · [中文](zh/08-measuring-improvement.md)

A self-improving loop reports that it got better. This stage is about deciding whether to believe it. The standard the list applies is simple to state: gains over at least two rounds that also hold on problems the loop did not select on, or in real outcomes. Many papers do not meet it, often for reasons that are easy to fix once seen.

## Key ideas

**Selection is not improvement.** A loop that keeps whatever scores best on an evaluation set will report gains even when nothing has improved, because it selects on noise. The effect grows with the number of candidates and shrinks with the size of the evaluation set. A 2026 study of this winner's curse found reported gains 13 to 20 points above held-out gains when 16 items were reused for selection. The fix is to score the final system on data never used for selection, and to report the uncertainty.

**Placebos and null controls.** Research agents also credit changes that do nothing. Given patches that leave the result unchanged except for run-to-run noise, agents claimed improvements, at rates that rose sharply under some protocols. A benchmark that reports only how often agents find real improvements, and not how often they claim false ones, measures half of what matters.

**Rounds and reruns.** One run of a loop is one sample. Whether a gain survives a rerun of the loop with a different seed, and whether it keeps growing over rounds or levels off, are separate questions from whether the final number is high. A 2026 audit of 90 studies that describe their systems as RSI found that 60% evaluate on tasks unused for selection, 22% rerun the full loop at least twice, and only 4 of the 26 that claim a better improvement procedure compare procedures from the same starting point at a matched budget.

**Benchmarks for loops, not attempts.** Most agent benchmarks score a single attempt. A newer group measures improvement across rounds: whether persistent agents beat reset ones on a stream of tasks, and whether a system can turn the feedback from one improvement into the next. Early results agree that current systems make a strong first improvement and struggle to chain them.

**Measuring the pace.** A separate line of work measures how fast AI capability, and AI's contribution to AI research, is growing. Time-horizon measurements track the length of tasks agents can complete; randomised trials test whether AI tools actually speed up skilled work. The two do not always agree, which is itself informative. Stage 10 returns to these measurements.

## A learning curve made of noise

Take a loop that tries one new prompt per round and keeps it if it scores higher than the current prompt on a fixed set of 50 validation questions. Suppose no new prompt is actually better: each one, like the original, would answer 60% of questions correctly over a large number of questions. On only 50 questions, a prompt's score still varies by several points either way. Each round keeps whichever prompt happened to score highest, so the recorded score can only rise.

We simulated this loop many times. On average the recorded score reached about 69% after 5 rounds, 71% after 10 and 73% after 20. Plotted, it looks like a loop that is learning. On questions it has never seen, the final prompt scores 60%, the same as the first. With 500 validation questions instead of 50 the curve is flatter, reaching about 64% after 20 rounds, but the gain is still not real.

Three habits expose this. Score the final prompt on questions never used for selection, which here brings the gain back to zero. Rerun the whole loop with different seeds and see whether the gain recurs. And run a null control: put changes that should make no difference, such as the placebo patches described above, through the same loop, and treat whatever gain they show as the bias of the procedure.

## Read

For a gentler start, read Anthropic's [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals) (2024), a short guide to putting error bars on evaluation scores, and METR's [post on measuring how long a task AI agents can complete](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) (2025), the accessible version of the time-horizon paper listed below.

- Chen et al., [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) (2026). *Starting point.* What evidence lies behind 90 claims of recursive self-improvement, coded from the full text.
- Hu and Tang, [The Winner's Curse in LLM Self-Improvement Loops](https://arxiv.org/abs/2610.09239) (2026). *Starting point.* Selection noise, lock-in and acceptance rules, with a practical fix.
- Šuppa and Kopčan, [The Placebo Improvement](https://arxiv.org/abs/2612.02507) (2026). How often agents claim credit for changes that do nothing.
- Qin et al., [From AutoResearch to Continual AutoResearch](https://arxiv.org/abs/2611.05108) (2026). Persistent against reset agents on matched task streams.
- Chan et al., [MLE-bench](https://arxiv.org/abs/2410.07095) (2024) and Wijk et al., [RE-Bench](https://arxiv.org/abs/2411.15114) (2024). The two benchmarks most used to measure AI research engineering against human baselines.
- Kwa et al., [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) (2025) and Becker et al., [a randomised trial of AI and developer productivity](https://arxiv.org/abs/2507.09089) (2025). Read together.

## Check yourself

Try each question before opening the suggested answer.

1. A loop tries 200 variants and keeps the best on a 50-item validation set. Why is the reported gain biased, and how would you estimate the true gain?

   <details><summary>Suggested answer</summary>

   Each variant's score on 50 items is its true accuracy plus noise, and the loop keeps the variant with the highest score. With 200 variants, the winner is very likely one whose noise happened to be large and positive, so its validation score overstates its true accuracy even if no variant is better than the original. To estimate the true gain, score the chosen variant and the original on a fresh test set that played no part in the selection, large enough for the difference to be measured, and report the uncertainty of that difference.

   </details>

2. What does a null control look like for a research agent that claims to have improved a training recipe?

   <details><summary>Suggested answer</summary>

   Give the agent, under the same protocol, changes known to have no effect, such as a patch that renames variables or reorders independent lines, or simply the unchanged recipe run again with a new seed, and record how often it claims an improvement. That rate is what its claims are worth when nothing has changed. A real claim should also survive several reruns of both the old and the new recipe with different seeds, with the difference larger than the spread between reruns.

   </details>

3. A paper shows its loop improving over ten rounds in a single run. What two further results would raise your confidence most?

   <details><summary>Suggested answer</summary>

   First, the final system's gain over the starting system measured on held-out problems that were never used to select or train anything in the loop. Second, the whole loop rerun from the start with different seeds, ideally three or more times, showing that the gain recurs. A comparison with simply spending the same compute on the starting system, for example more samples or longer search, would come next.

   </details>
