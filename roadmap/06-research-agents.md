# Stage 6 · Research agents and judgment

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [Laboratory loops](05-laboratory-loops.md) · Next: [Improving the improver](07-improving-the-improver.md) · [中文](zh/06-research-agents.md)

Some systems aim at the whole research cycle: read the literature, propose an idea, run the experiments, write the paper, and review it. Because most of what they produce cannot be checked by a proof or a single score, their loops are driven mainly by judgment, from language-model reviewers, tournaments between hypotheses, or human experts. They cover the most ground and stand on the least.

## Key ideas

**From pipeline to loop.** The AI Scientist (2024) chained idea generation, coding, experiments, writing and an automated reviewer into one pipeline, at a few dollars per paper. Its successors added tree search over experiments, and a 2026 version in Nature reported an automated reviewer about as accurate as human reviewers on conference decisions. The AI co-scientist (2025) took a different route: hypotheses compete in tournaments judged by language models, and the quality of the winners rises with the compute spent. Kosmos (2025) runs many cycles of data analysis and literature search around a shared world model.

**What the judge rewards.** An L4 loop optimises what its judges reward. A model reviewer that values novelty, fluent writing and confident claims will, under enough pressure, get more of those things, whether or not the science is sound. Independent evaluations have found high rates of failed experiments, novelty claims for known ideas, and generated papers that closely paraphrase existing work. None of this means such systems are useless. It means their outputs need checks that the loop itself does not supply.

**Results without reasoning.** A 2026 study of agents across eight scientific domains found that they often run the workflow correctly while ignoring the evidence it produces, and that the base model explains far more of their behaviour than the scaffold around it. A separate analysis of over 200,000 generated ideas found them more concentrated and closer to the starting literature than human work. Together these suggest that current agents are better at elaborating within a field than at opening new directions.

**Grounding a judgment loop.** The most credible agents in this group borrow a stronger verifier for the parts that allow it: they execute code (L2), send hypotheses to a laboratory (L3), or have experts confirm the final claims. When reading such a paper, ask which claims were checked by something other than a model, and how.

## What checked an AI Scientist paper

[The AI Scientist](https://arxiv.org/abs/2408.06292) (2024) starts from a template, a small working codebase in an area of machine learning such as diffusion models or transformers, and turns it into a full paper for about fifteen dollars. It is worth asking, step by step, what checks each part.

- **Idea.** The model proposes ideas and rates them itself for interest, novelty and feasibility. It then searches Semantic Scholar for similar papers and drops ideas it judges not to be new. Both checks are the model's own judgment (L4).
- **Experiments.** The model edits the template's code and runs it. Code that crashes is caught, and the numbers come from actual runs, so this step has an execution check (L2). Whether the experiment actually tests the idea is again left to the model.
- **Write-up.** The model writes the paper in LaTeX and finds references to cite. Apart from the model's own rereading, nothing checks that the text describes the results correctly.
- **Review.** A model reviewer, built to follow the reviewing guidelines of a major machine-learning conference, scores the paper (L4).

The only check outside the model is that the code ran. An independent evaluation by [Beel et al. (2025)](https://arxiv.org/abs/2502.14297) found what this leaves open: 42% of the experiments failed because of coding errors, the novelty check passed known ideas such as micro-batching for stochastic gradient descent, and the code changed little from one iteration to the next. The reviewer saw none of this, because it read only the finished paper.

## Read

For a gentler start, read Sakana AI's [post introducing The AI Scientist](https://sakana.ai/ai-scientist/) (2024) and its follow-up, [The AI Scientist Generates its First Peer-Reviewed Scientific Publication](https://sakana.ai/ai-scientist-first-publication/) (2025). The second describes three generated papers submitted to a workshop with the organisers' agreement, one of which scored above the acceptance threshold, and sets out the authors' own assessment of that paper's weaknesses.

- Lu et al., [The AI Scientist](https://arxiv.org/abs/2408.06292) (2024). *Starting point.* The end-to-end pipeline that set the agenda; read the limitations section with care.
- Gottweis et al., [AI co-scientist](https://arxiv.org/abs/2502.18864) (2025). Hypothesis tournaments judged by models, with some predictions tested in the laboratory.
- Mitchener et al., [Kosmos](https://arxiv.org/abs/2511.02824) (2025). Long runs of analysis and search; note how the accuracy of its statements was assessed.
- Beel et al., [Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297) (2025). *Starting point.* An independent test of what the pipeline actually delivers.
- Ríos-García et al., [AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805) (2026). Behavioural evidence that the reasoning, not only the outcome, needs checking.
- Tang and Yang, [AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905) (2026). What happens to the diversity of ideas when agents generate them at scale.

## Check yourself

Try each question before opening the suggested answer.

1. An agent writes a paper that a model reviewer scores above the acceptance threshold. What has been verified, and what has not?

   <details><summary>Suggested answer</summary>

   What has been verified is that the paper looks, to that reviewer, like papers that get accepted: it is complete, fluent and plausible. If the pipeline runs code, it is also known that the experiments ran. What has not been verified is that the results are correct and reproducible, that the text matches what was run, that the experiments test the claim, that the idea is new, and that the conclusions follow from the evidence. A model reviewer can also be swayed by confident writing or by instructions hidden in the text.

   </details>

2. Why might a tournament between hypotheses improve with more compute even if no hypothesis is ever tested?

   <details><summary>Suggested answer</summary>

   More compute means more candidates and more comparisons, so the winners are selected more strongly for whatever the judges prefer. The judged quality rises whether or not the hypotheses are true. Judges' preferences are partly related to real quality, such as internal consistency and agreement with the literature, so some of the gain may be real. Without tests, though, there is no way to tell how much, and the loop may simply be getting better at persuading its judges.

   </details>

3. Pick a claim from one of the papers above and say which verifier class actually supports it.

   <details><summary>Suggested answer</summary>

   Answers vary. Two examples. The AI Scientist's claim that its reviewer is nearly as accurate as humans is supported by comparison with human reviewers' decisions on past conference papers, so it rests on human judgment (L4), and it shows that the reviewer agrees with people, not that its verdicts are correct. Beel et al.'s finding that 42% of experiments failed is supported by running the code and inspecting the results, which is execution (L2) plus expert inspection. The general method is to find, for each claim, the step at which something other than a model decided.

   </details>
