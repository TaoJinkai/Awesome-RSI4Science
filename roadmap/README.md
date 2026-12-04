# A roadmap to recursive self-improvement in science

[Main list](../README.md) · **English** · [中文](zh/README.md)

This is a reading path for people who want to understand recursive self-improvement (RSI) in AI for science, from the first idea to the open problems of 2026. It assumes no background in RSI. Some familiarity with machine learning helps; if terms such as fine-tuning, reinforcement learning or held-out set are new to you, keep the [glossary](glossary.md) open while you read. Each stage takes an afternoon and covers one idea, with a worked example, a few papers chosen to show it and three questions to check your understanding. Later stages build on earlier ones, so we suggest reading in order the first time.

The main list catalogues the field; the roadmap explains it. Every paper cited here also appears in the list, with its annotation.

## The path

1. [What recursive self-improvement is](01-what-is-rsi.md). The idea from Good (1965) to the present, and the three orders of change: artifact, agent, improver.
2. [The verifier decides](02-the-verifier.md). Why a loop can improve only what its verifier can check, and the four kinds of verifier (proof, execution, experiment, judgment).
3. [Loops under proof](03-proof-loops.md). Theorem provers retrained on their own verified proofs: the cleanest case, and where it still falls short.
4. [Discovery by program search](04-program-search.md). From FunSearch to AlphaEvolve and its successors, in which an executable evaluator stands in for the referee.
5. [Laboratory loops](05-laboratory-loops.md). Robot scientists and self-driving laboratories, in which the physical world does the checking.
6. [Research agents and judgment](06-research-agents.md). AI scientists that write papers and propose hypotheses, judged mainly by models and people.
7. [Improving the improver](07-improving-the-improver.md). Systems that edit their own code or their own improvement procedure, and the limits on doing so safely.
8. [Measuring improvement](08-measuring-improvement.md). What counts as evidence that a loop got better, and the common ways the evidence misleads.
9. [Failure modes and safety](09-failure-modes.md). Reward hacking, drift, sabotage, and the safeguards that labs and researchers now use.
10. [Returns, forecasts and open problems](10-open-problems.md). Whether self-improvement accelerates, what the measurements of 2025–2026 show, and the questions still open.

## Shorter paths

- **One afternoon.** Stages 1, 2 and 8 give the vocabulary, the central argument and the standard of evidence.
- **For scientists in other fields.** Stages 1, 2, 5 and 6, then 8. They cover what such systems can and cannot do in a laboratory or a field of study.
- **For policy and governance readers.** Stages 1, 2, 9 and 10. They cover the arguments for acceleration, the measurements, and the safety frameworks.
- **For machine-learning researchers.** Stages 3, 4 and 7 are the technical core; stage 8 explains how to evaluate your own loop.

## How the stages are written

Each stage has five parts. The opening says what the stage is about and why it matters. Key ideas explains the concepts in prose. A worked example then follows one system, one round or one calculation in detail. Read begins with one or two accessible pieces, usually blog posts or news articles, and then lists three to six papers, each with a note on what to look for; papers marked as a starting point are the ones to read first if time is short. Check yourself poses three questions, each with a suggested answer folded underneath it. Try to answer before you open it; if you can answer in a few sentences, move on.

The roadmap uses the list's annotation scheme throughout (order, verifier class, loop closure, evidence), so the tags in the [main list](../README.md#scope-and-annotation) will read naturally once you have finished stage 2.

Corrections and suggestions are welcome through [issues](https://github.com/TaoJinkai/Awesome-RSI4Science/issues).
