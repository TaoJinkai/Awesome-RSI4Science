# Stage 6 · Research agents and judgment

[Roadmap](README.md) · Previous: [Laboratory loops](05-laboratory-loops.md) · Next: [Improving the improver](07-improving-the-improver.md) · [中文](zh/06-research-agents.md)

Some systems aim at the whole research cycle: read the literature, propose an idea, run the experiments, write the paper, and review it. Because most of what they produce cannot be checked by a proof or a single score, their loops are driven mainly by judgment, from language-model reviewers, tournaments between hypotheses, or human experts. They cover the most ground and stand on the least.

## Key ideas

**From pipeline to loop.** The AI Scientist (2024) chained idea generation, coding, experiments, writing and an automated reviewer into one pipeline, at a few dollars per paper. Its successors added tree search over experiments, and a 2026 version in Nature reported an automated reviewer about as accurate as human reviewers on conference decisions. The AI co-scientist (2025) took a different route: hypotheses compete in tournaments judged by language models, and the quality of the winners rises with the compute spent. Kosmos (2025) runs many cycles of data analysis and literature search around a shared world model.

**What the judge rewards.** An L4 loop optimises what its judges reward. A model reviewer that values novelty, fluent writing and confident claims will, under enough pressure, get more of those things, whether or not the science is sound. Independent evaluations have found high rates of failed experiments, novelty claims for known ideas, and generated papers that closely paraphrase existing work. None of this means such systems are useless. It means their outputs need checks that the loop itself does not supply.

**Results without reasoning.** A 2026 study of agents across eight scientific domains found that they often run the workflow correctly while ignoring the evidence it produces, and that the base model explains far more of their behaviour than the scaffold around it. A separate analysis of over 200,000 generated ideas found them more concentrated and closer to the starting literature than human work. Together these suggest that current agents are better at elaborating within a field than at opening new directions.

**Grounding a judgment loop.** The most credible agents in this group borrow a stronger verifier for the parts that allow it: they execute code (L2), send hypotheses to a laboratory (L3), or have experts confirm the final claims. When reading such a paper, ask which claims were checked by something other than a model, and how.

## Read

- Lu et al., [The AI Scientist](https://arxiv.org/abs/2408.06292) (2024). *Starting point.* The end-to-end pipeline that set the agenda; read the limitations section with care.
- Gottweis et al., [AI co-scientist](https://arxiv.org/abs/2502.18864) (2025). Hypothesis tournaments judged by models, with some predictions tested in the laboratory.
- Mitchener et al., [Kosmos](https://arxiv.org/abs/2511.02824) (2025). Long runs of analysis and search; note how the accuracy of its statements was assessed.
- Beel et al., [Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297) (2025). *Starting point.* An independent test of what the pipeline actually delivers.
- Ríos-García et al., [AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805) (2026). Behavioural evidence that the reasoning, not only the outcome, needs checking.
- Tang and Yang, [AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905) (2026). What happens to the diversity of ideas when agents generate them at scale.

## Check yourself

1. An agent writes a paper that a model reviewer scores above the acceptance threshold. What has been verified, and what has not?
2. Why might a tournament between hypotheses improve with more compute even if no hypothesis is ever tested?
3. Pick a claim from one of the papers above and say which verifier class actually supports it.
