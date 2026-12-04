# 第 10 站 · 回报、预测与开放问题

[路线图](README.md) · [术语表](glossary.md) · 上一站：[失效模式与安全](09-failure-modes.md) · [English](../10-open-problems.md)

第 1 站结尾留下一个关于回报的问题：每一轮改进换来的，是多于还是少于一轮后续改进？这一站介绍经济学家和预测研究者怎样尝试回答这个问题，2025 和 2026 年的测量补充了什么，以及还有哪些问题留给愿意投身其中的人。

## 要点

**想法越来越难找。** 就整体经济而言，研究生产率几十年来持续下降，维持增长需要越来越多的研究人员。把研究自动化，相当于以低成本快速增加研究人员，于是问题变成：这种增加能否跑赢生产率的下降。让 AI 自动化"想法生产"的增长模型，原则上可以产生爆炸式增长，但难以自动化的任务可能成为瓶颈，使增长保持有界。

**软件是快的那个循环。** 与 AI 自身关系最密切的论证涉及软件。训练语言模型的算法进步很快：2012 到 2023 年间，达到同样性能所需的算力大约每八个月减半。如果 AI 系统能完成带来这些进步的研究，即使硬件不变，进展也可能加速。对软件研究回报的估计很不确定，严肃的分析者对它是否越过失控加速的临界点意见不一。

**目前的测量说明了什么。** 2026 年，前沿实验室开始发布直接的测量。Anthropic 报告，其合并的代码大部分由 Claude 编写，在固定研究任务上测得的加速倍数一年之内大幅上升。OpenAI 报告，其智能体能独立完成的数小时级内部研究任务所占比例在上升。Google DeepMind 的首次整体评估则发现尚无显著加速。这些测量出自开发者自己，定义各不相同，并不能解决这个问题，但它们把讨论从论证推进到了数据。

**开放问题。** [主列表](../../README_zh.md#开放问题)维护着一份编号清单。简要地说，核心问题有这几个：

- *验证器的协同演化。* 循环能否改进自己的验证器，而不学会骗过它？
- *低成本的可靠检验。* 怎样让缓慢但可靠的检验（实验，对正确命题的证明）便宜到足以驱动循环，或者与快速的替代模型结合而不失去其权威？
- *可迁移的积累。* 一个科学系统应当把什么从一个研究项目带到下一个？怎样区分知识与过拟合？
- *证据标准。* 每篇递归自我改进论文应当报告什么（重跑、空白对照、留出结果、预算），才能让不同的主张相互比较？
- *回报。* 怎样去测量、而不是假定自动化研究是否在加速？

## 回报参数 r 的作用

[Davidson and Houlden（2025）](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)把这个问题归结为一个数 r，即软件研究的回报：累计研究投入每翻一番，软件水平翻 r 番。假设研究全部由 AI 完成，硬件保持不变，于是更好的软件就意味着更多、更强的研究者。这时，r 决定接下来会怎样。他们的例子从一次用时一个月的软件翻番开始。

- **r = 1。** 每次翻番用时与上一次相同：稳定的指数增长。
- **r = 0.7。** 每次翻番比上一次多用约 35% 的时间：41 天，然后是 55、74、100 天。进展起初很快，随后放慢。
- **r = 3。** 每次翻番只需上一次约 63% 的时间：19 天，然后是 12、7.6、4.8 天，越来越快，直到物理极限把 r 拉低。

临界点是 r = 1，而现有的估计都离它不远。报告引用了 Epoch AI 对图像识别算法的分析，估计 r 约为 1.4，90% 区间为 0.8 到 2.4。区间跨过了临界点，这正是认真的分析者意见分歧的原因。它也说明一项有用的测量必须做到什么：跟踪投入了多少研究、换来了多少软件进步，并且跨越好几次翻番，而不只是问眼下的进展快不快。

## 阅读

想先读些浅显的材料，可以从 Forethought 的 [Three Types of Intelligence Explosion](https://www.forethought.org/research/three-types-of-intelligence-explosion)（2025）开始，它区分了经由软件、芯片设计和芯片生产的三种反馈循环；再读 Epoch AI 的 [Most AI value will come from broad automation, not from R&D](https://epoch.ai/gradient-updates/most-ai-value-will-come-from-broad-automation-not-from-r-d)（2025），它认为 AI 的经济影响主要来自整个经济中各类工作的自动化，而不是研究的自动化。

- Bloom et al.，[Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338)（2020）。*入门首选。* 任何关于研究加速的论证都绕不开的经验基线。
- Aghion, Jones and Jones，[Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928)（2017）。把 AI 放进想法生产函数的增长模型，以及瓶颈的作用。
- Ho et al.，[Algorithmic progress in language models](https://arxiv.org/abs/2403.05812)（2024）。软件方面的进步有多快。
- Davidson and Houlden，[Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)（2025）。*入门首选。* 对软件反馈循环的细致建模，连同其中的不确定性。
- Anthropic Institute，[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)（2026）和 Google DeepMind，[Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)（2026）。两家实验室各自的测量，结论不同。
- Erdil and Besiroglu，[Explosive growth from AI automation](https://arxiv.org/abs/2309.11690)（2023）。逐条权衡支持与反对的论证。

## 自测

先自己作答，再展开参考答案。

1. 用两句话解释：为什么研究生产率下降，并不排除研究自动化之后进展加速。

   <details><summary>参考答案</summary>

   生产率下降意味着每个新想法所需的研究投入比上一个更多，但只要研究投入增长得更快，进展仍会加速。一旦研究由 AI 完成，研究投入就能随算力和它所改进的软件一起增长，远快于人类研究队伍的增长，所以进展是否加速，取决于这两者哪个增长得更快，而这正是 r 所衡量的。

   </details>

2. 为什么 AI 开发者发布的测量有参考价值，但不具决定性？你希望看到什么样的独立测量？

   <details><summary>参考答案</summary>

   开发者最了解前沿系统，也最了解自己的研究是怎样做的，所以他们的数字包含别人拿不到的信息。但任务和定义由他们自己选择，各家实验室并不一致，数据通常无法核查，而且开发者有理由以某种方式呈现结果。独立的测量应当使用一组固定、公开的研究任务，以同样的方式在多家实验室的系统上长期运行；或者开展随机对照试验，比较研究人员使用和不使用 AI 工具时的生产率。

   </details>

3. 从上面的开放问题中选一个，描述能在这个问题上取得进展的最小实验。

   <details><summary>参考答案</summary>

   答案因人而异。举一个关于证据标准的例子：找一个代码公开的已发表自我改进循环，用不同的随机种子重跑三次，在留出集上评分，加一个空白对照，报告已发表的提升有多少能保留下来。这样一个小结果，在几篇论文上重复去做，就能说明报告的提升在多大程度上可信。

   </details>

路线到此结束。[主列表](../../README_zh.md)按验证器收录了这个领域的其余工作，[按会议与期刊浏览论文](../../papers/README.md)则按发表处整理了全部论文。
