# 第 10 站 · 回报、预测与开放问题

[路线图](README.md) · 上一站：[失效模式与安全](09-failure-modes.md) · [English](../10-open-problems.md)

第 1 站结尾留下一个关于回报的问题：每一轮改进换来的，是多于还是少于一轮后续改进？这一站介绍经济学家和预测者如何尝试回答这个问题，2025 和 2026 年的测量补充了什么，以及还有哪些问题留给愿意投入其中的人。

## 要点

**想法越来越难找。** 就整体经济而言，研究生产率几十年来持续下降，维持增长需要越来越多的研究人员。把研究自动化，相当于以低成本、快速地增加研究人员，于是问题变成：这种增加能否跑赢生产率的下降。让 AI 自动化想法生产的增长模型，原则上可以产生爆炸式增长，但难以自动化的任务可能成为瓶颈，使增长保持有界。

**软件是快的那个循环。** 与 AI 自身关系最密切的论证涉及软件。训练语言模型的算法进步很快：2012 到 2023 年间，达到同样性能所需的算力大约每八个月减半。如果 AI 系统能完成带来这些进步的研究，即使硬件不变，进展也可能加速。对软件研究回报的估计很不确定，严肃的分析者对它是否超过失控加速的阈值意见不一。

**目前的测量说明了什么。** 2026 年，前沿实验室开始发布直接的测量。Anthropic 报告，其合并代码的大部分由 Claude 编写，在固定研究任务上测得的加速倍数一年之内大幅上升。OpenAI 报告，其智能体能独立完成的数小时级内部研究任务所占比例在上升。Google DeepMind 的首次整体评估则发现尚无显著加速。这些测量出自开发者自身，定义各不相同，并不能解决这个问题，但它们把问题从论证推进到了数据。

**开放问题。** [主列表](../../README_zh.md#开放问题)维护着一份编号清单。简要地说，核心问题有这几个：

- *验证器的协同演化。* 循环能否改进自己的验证器，而不学会骗过它？
- *廉价的接地。* 如何让缓慢但接地的检查（实验，对正确命题的证明）便宜到足以驱动循环，或者与快速的替代模型结合而不失去其权威？
- *可迁移的持续性。* 一个科学系统应当把什么从一次研究带到下一次？如何区分知识与过拟合？
- *证据标准。* 每篇 RSI 论文应当报告什么（重跑、空白对照、留出结果、预算），才能让不同的主张相互比较？
- *回报。* 如何去测量、而不是假定自动化研究是否在加速？

## 阅读

- Bloom et al.，[Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338)（2020）。*入门首选。* 任何关于研究加速的论证都绕不开的经验基线。
- Aghion, Jones and Jones，[Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928)（2017）。把 AI 放进想法生产函数的增长模型，以及瓶颈的作用。
- Ho et al.，[Algorithmic progress in language models](https://arxiv.org/abs/2403.05812)（2024）。软件方面的进步有多快。
- Davidson and Houlden，[Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)（2025）。*入门首选。* 对软件反馈循环的细致建模，连同其中的不确定性。
- Anthropic Institute，[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)（2026）和 Google DeepMind，[Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)（2026）。两家实验室各自的测量，结论不同。
- Erdil and Besiroglu，[Explosive growth from AI automation](https://arxiv.org/abs/2309.11690)（2023）。逐条权衡支持与反对的论证。

## 自测

1. 用两句话解释：为什么研究生产率下降，并不排除研究自动化之后进展加速。
2. 为什么 AI 开发者发布的测量有参考价值，但不具决定性？你希望看到什么样的独立测量？
3. 从上面的开放问题中选一个，描述能在这个问题上取得进展的最小实验。

路线到此结束。[主列表](../../README_zh.md)按验证器收录了这个领域的其余工作，[按会议与期刊浏览论文](../../papers/README.md)则按发表处整理了全部论文。
