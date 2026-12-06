# 经济学

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../economics.md)

经济学不在主列表的收录范围（自然科学与数学）之内，因此这 8 条单独放在本页，不计入主列表的条目数和图。标注方式与主列表相同。这里多数条目讨论由 AI 执行或检查的实证研究，每一轮的裁定依据是回归结果、复现材料或评审意见。

## L2：可执行与仿真循环

- **Manning et al. 2024**: [Automated Social Science: Language Models as Scientist and Subjects](https://arxiv.org/abs/2404.11794)<br>
  由 LLM 提出结构因果模型，设计在模拟 LLM agent 上进行的实验，并在四个场景中估计效应；它能预测效应的方向，但要以拟合出的模型为条件才能预测效应大小。<br>
  <sub>2024-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 经济学 · 证据 ○</sub>

## 基准

- **Willner & Yanagizawa-Drott 2026**: [Verifying the Verifiers: Towards Autonomous Policy Evaluation](https://ape.socialcatalystlab.org/cred/verifying-the-verifiers.pdf)<br>
  LLM 验证器能否找出植入可复现政策评估论文中的错误，按 CRED 错误分类计分；在约 18 个月的模型迭代中，召回率从约 30% 升到 99%。<br>
  <sub>2026-07 · Technical report (Project APE) · 评判：L2 · 跨轮次：否</sub>

## 失效模式与安全

- **Gunsilius et al. 2026**: [Inference after coding agents](https://arxiv.org/abs/2611.23174) · [代码](https://github.com/Davidvandijcke/inference_after_coding_agents_replication)<br>
  在真实效应为零的模拟数据上，四个前沿编码 agent 在 54–98% 的运行中报告了显著的 p 值；在子样本上重放 agent 以校正其搜索过程后，错误拒绝率回到约 5%。<br>
  <sub>2026-11 · arXiv</sub>
- **APE 2026**: [Evaluating the first 1,000 APE papers](https://ape.socialcatalystlab.org/research-notes/evaluating-the-first-1000-ape-papers.pdf) · [代码](https://github.com/SocialCatalystLab/ape-papers)<br>
  验证器在全部 1,000 篇自主生成的政策评估论文中都发现了问题，平均每篇 4.3 处，其中 842 篇至少有一处严重错误；在 100 篇的抽样中，人工评审确认了 461 处中的 449 处（97%）。<br>
  <sub>2026-10 · Technical report (Project APE, draft)</sub>

## 理论、预测与测量

- **Schwartz et al. 2026**: [An LLM Workflow That Reproduces, Improves, and Extends Published Economics Research](https://www.nber.org/papers/w35782) · [代码](https://github.com/MetaEconomics/AIDataEditorWorkflow)<br>
  在五家期刊的 4,452 份复现材料上运行，标出了 3,460 份中的不一致之处，使 496 份的计算提速十倍以上，并为 923 份生成了与原设计一致的扩展分析。<br>
  <sub>2026-09 · NBER Working Paper</sub>

## 综述与立场论文

- [AI Agents for Economic Research](https://www.nber.org/papers/w34202) · [主页](https://www.GenAIforEcon.org)<br>
  主题：面向经济学者的 LLM 研究 agent 搭建实用指南。涵盖文献综述、计量代码编写、数据获取和多步研究流程的编排，并附可运行的示例。<br>
  <sub>2025-09 · NBER Working Paper</sub>

## 前身工作

- ★ **Ludwig & Mullainathan 2024**: [Machine Learning as a Tool for Hypothesis Generation](https://doi.org/10.1093/qje/qjad055)<br>
  把预测模型变成假设的来源：仅凭嫌疑人照片的模型能解释法官羁押决定中多达一半的可预测差异，模型依赖的特征由此成为可检验的新假设。<br>
  <sub>2023-03 · Quarterly Journal of Economics 2024</sub>
- **Mullainathan & Rambachan 2026**: [From Predictive Algorithms to Automatic Generation of Anomalies](https://arxiv.org/abs/2404.10111)<br>
  把寻找反常现象表述为理论与证伪者之间的博弈；算法生成的彩票在有激励的实验中引发了与阿莱悖论相当比例的期望效用违背。<br>
  <sub>2024-04 · Econometrica 2026</sub>

## 发表渠道

该领域主要的发表渠道。名称后的数字是本页条目中发表于该处的篇数。

- **经济学期刊**: American Economic Review, Econometrica (1), Journal of Political Economy, Quarterly Journal of Economics (1), Review of Economic Studies, Journal of Economic Literature
- **工作论文**: NBER (2), SSRN, CEPR
