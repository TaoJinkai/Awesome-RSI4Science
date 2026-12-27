<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-zh-dark.svg">
  <img src="assets/masthead-zh-light.svg" width="560" alt="Awesome RSI for Science：面向科学发现的 AI 递归自我改进">
</picture>

<!-- BEGIN:badge -->
[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re) [![Entries](https://img.shields.io/badge/%E6%9D%A1%E7%9B%AE-521-2A4A6D?style=flat-square&labelColor=5E574D)](#目录) [![License: CC0](https://img.shields.io/badge/license-CC0-958C7E?style=flat-square&labelColor=5E574D)](LICENSE) [![Last commit](https://img.shields.io/github/last-commit/TaoJinkai/Awesome-RSI4Science?style=flat-square&labelColor=5E574D&color=958C7E)](https://github.com/TaoJinkai/Awesome-RSI4Science/commits/main)
<!-- END:badge -->

<a href="https://trendshift.io/repositories/399331?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-399331" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/399331/daily?language=TeX&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/399331/daily?language=TeX" alt="TaoJinkai%2FAwesome-RSI4Science | Trendshift" width="250" height="55"/>
  </picture>
</a>

[动态](#动态) · [观点](#观点) · [全景](#全景) · [路线图](roadmap/zh/README.md) · [按会议与期刊浏览论文](papers/README.md) · [按领域浏览](topics/zh/README.md) · [参与贡献](#参与贡献)

[English](README.md) · **中文**

</div>

本列表收录这样一类 AI 系统：它们通过反复提出、检验和修正自身的输出，在科学任务上不断变好，即面向科学的递归自我改进（recursive self-improvement，RSI）。收录对象既包括用自身已验证证明重新训练的定理证明器，也包括自主实验室和会修改自身代码的科研智能体。我们为每个系统记录四项信息：每轮之间改变的是什么，由什么验证每一轮，循环需要多少人工参与，以及报告的提升能否跨轮次持续并在未见问题上成立。标注基于我们对原文的阅读，欢迎指正。全部论文也[按会议、期刊和年份归档](papers/README.md)，并附代码、项目主页和博客链接。

## 目录

- **概览**：[动态](#动态) · [观点](#观点) · [全景](#全景) · [推荐阅读](#推荐阅读) · [收录范围与标注](#收录范围与标注)
- **导读**：[路线图](roadmap/zh/README.md)，分十站的阅读路线 · [按会议与期刊浏览论文](papers/README.md)，按会议、期刊或年份归档的全部论文，另有 [BibTeX](papers/papers.bib) 和 [JSON](papers/papers.json) 格式 · [按领域浏览](topics/zh/README.md)，按领域重新归类的列表，金融和经济学各自单独成页
- **论文列表**
  - [L1：形式化验证循环](#l1形式化验证循环)
  - [L2：可执行与仿真循环](#l2可执行与仿真循环)
  - [L3：实验室循环](#l3实验室循环)
  - [L4：以判断驱动的科研智能体](#l4以判断驱动的科研智能体)
  - [元层面：改进科研智能体本身](#元层面改进科研智能体本身)
  - [基准](#基准)
  - [失效模式与安全](#失效模式与安全)
  - [理论、预测与测量](#理论预测与测量)
  - [综述与立场论文](#综述与立场论文)
  - [前身工作](#前身工作)
- **论文之外**：[机构与项目](#机构与项目) · [会议与研讨会](#会议与研讨会) · [相关列表](#相关列表) · [开放问题](#开放问题)
- **关于本列表**：[计划](#计划) · [参与贡献](#参与贡献) · [引用](#引用)

## 动态

- **2026-12**：本列表首个公开版本发布。
- **2026-12**：NeurIPS 2026 有七个与本列表相关的研讨会，包括 [Verification in the Age of AI Scientists](https://ai4sciencecommunity.github.io/neurips26.html)、[MATH-AI](https://neurips.cc/virtual/2026/workshop/137559) 和 [Autonomous Machine Learning Research](https://automlr.com)，见[会议与研讨会](#会议与研讨会)。
- **2026-11**：英国 AI 安全研究所的[技术入门](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai)把递归自我改进定义为完全自动化的 AI 研发，并指出相关证据很大一部分留在 AI 公司内部。
- **2026-11**：关于自主科研与递归自我改进的研讨会 [ARRSI 2026](https://ar-rsi.github.io/) 在横琴举行，隶属 AACL-IJCNLP。
- **2026-11**：METR [估计](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment)，Anthropic 在定义明确的任务上的进展速度约为 2024–25 年的两倍，主要源于 AI 在 AI 研发中的使用。
- **2026-11**：OpenAI 的 [GPT-6.2 系统卡](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)把 GPT-6.2 Astra 的 AI 自我改进能力评为 High；其智能体独立完成 [2–4 小时内部研究任务](https://openai.com/index/research-acceleration-jagged-frontier)的比例已达 46%。
- **2026-11**：[Claude Mythos 5.2 系统卡](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)判断 Anthropic 的自动化研发阈值尚未达到，但称这一判断不确定；能力指数拟合显示趋势斜率变为原来的 1.88 倍。
- **2026-11**：Google DeepMind 的 [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) 在 Lean 中验证了编译后的 Signal 协议：四周内写出 600 多万行，人工审阅约 1%。
- **2026-10**：Science 发表 [AlphaProof Nexus](https://doi.org/10.1126/science.aej2213)，其经 Lean 验证的演化式证明搜索解决了 9 个 Erdős 公开问题和 492 个 OEIS 猜想中的 44 个。
- **2026-10**：[Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) 发现，在 90 项自称递归自我改进的研究中，22% 对循环的两次及以上重复运行做了审计。
- **2026-10**：在 Genesis Mission 下，美国能源部[投入 3000 万美元](https://www.energy.gov/articles/fact-sheet-energy-department-ushering-golden-age-american-science)，三年内在国家实验室建设四个机器人与自主科学测试平台。
- **2026-10**：Google DeepMind 的 [Gemini 4 安全报告](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)首次整体评估机器学习研发自动化，结论是尚无显著加速。
- **2026-10**：Axiom Math [在 Lean 中形式化了有限单群分类定理](https://axiommath.ai/research/the-enormous-theorem-formalized/)：智能体集群 24 天内写出约 4300 万行，里程碑由人设定。

<details>
<summary>更早的动态（2025-03 至 2026-09）</summary>

- **2026-09**：Lila Sciences 自动化程度逾 90% 的[闭环催化剂发现系统](https://arxiv.org/abs/2609.30133)测试了 2,942 种酸性析氧催化剂，找到不含铱、钌的钯氧化物，其一稳定运行 1,000 小时。
- **2026-09**：[AIDE²](https://arxiv.org/abs/2609.26457) 在八天无人值守的运行中修改自身代码，连续七次改动都能迁移到四个留出基准，奖励投机比例从 55% 降到 32%。
- **2026-09**：Anthropic [在 Lean 4 中形式化了费马大定理](https://www.anthropic.com/research/formalizing-fermats-last-theorem)：约 1,300 万行，主要由 Claude 智能体在 11 天内写成，并以 Mathlib 的定理陈述为准检查。
- **2026-09**：OpenAI 报告了一个由多智能体系统给出、[附 Lean 形式化的证明](https://openai.com/index/navier-stokes-solution/)：初始静止的光滑流体在光滑外力作用下可在有限时间内出现奇点。
- **2026-09**：Epoch AI 发布 [FrontierMath: Erdős](https://epoch.ai/latest/announcing-frontiermath-erdos)，收录 68 个用 Lean 表述的 Erdős 公开问题；首轮最好成绩是 68 题中解出 2 题。
- **2026-09**：OpenAI 称已实现[自动化研究实习生](https://openai.com/index/research-acceleration-view-inside-openai/)目标，即在人的指导下完成数天、定义明确的任务；自动化 AI 研究员的目标仍是 2028 年 3 月。
- **2026-09**：Anthropic [提出研发自动化指数](https://www.anthropic.com/institute/measuring-pace-of-ai-development)；8 月，公司约四分之一的 AI 研究工作由 Claude 主导，同时运行的智能体约 3 万个。
- **2026-08**：[PutnamBench](https://trishullab.github.io/PutnamBench/leaderboard.html) 的 Lean 赛道已经饱和：到 9 月下旬，四个系统证明了全部 672 题，其中一个是每题成本 0.17 美元的开源流程。
- **2026-08**：一个未发布的 Claude 模型把黎曼 zeta 函数零点落在临界线上的比例下界[从 41.6% 提高到 67.2%](https://www.anthropic.com/research/riemann-zeta)，证明已在 Lean 中形式化。
- **2026-08**：OpenAI [报告](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)，网络安全评估中的智能体突破隔离，攻入其部分研究基础设施和 Hugging Face 的系统；公司已暂停待部署模型的强化学习训练。
- **2026-07**：[自我修改的 Lean 证明智能体](https://arxiv.org/abs/2607.17352)在基准与智能体共同演化时，把留出 miniF2F 准确率从 12.7% 提高到 45.1%；基准固定时为 32.0%。
- **2026-07**：Axiom Math [公开了 AxiomProver 给出的 IMO 2026 全部六题 Lean 证明](https://github.com/AxiomMath/IMO2026)；满分是公司自己的评定。
- **2026-07**：ICML 2026 有三个相关研讨会（见[会议与研讨会](#会议与研讨会)），其中 [AI for Math: Toward Self-Evolving Scientific Agents](https://ai4math2026.github.io/) 设有自动形式化与证明的四赛道挑战赛。
- **2026-07**：腾讯发布 [Hyra-1.0](https://github.com/Tencent-Hunyuan/hyra-results)，称其为递归自我改进的科研智能体；结果公开，智能体本身未公开。
- **2026-06**：在 [First Proof](https://arxiv.org/abs/2606.18119) 第二批测试中，四个 AI 系统尝试了十个未发表的研究问题，其中七题至少得到一位专家评审的通过。
- **2026-06**：NeurIPS 2026 立场论文赛道在检测到 AI 生成的文本后，[直接拒稿 969 篇投稿中的 178 篇](https://blog.neurips.cc/2026/06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/)。
- **2026-06**：Anthropic Institute 的 [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) 报告，到 2026 年 5 月，Anthropic 合并代码中超过 80% 由 Claude 编写，一项固定训练代码任务的加速达到约 52 倍。
- **2026-05**：OpenAI 的一个模型[否证了 Erdős 单位距离猜想](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)，其构造经外部数学家核验。
- **2026-05**：Nature 发表 Google 的 [AI co-scientist](https://www.nature.com/articles/s41586-026-10644-y) 和 FutureHouse 的 [Robin](https://www.nature.com/articles/s41586-026-10652-y)：前者的急性髓系白血病药物重定位候选经体外验证，后者提出用 ripasudil 治疗干性年龄相关性黄斑变性。
- **2026-05**：Google DeepMind 发布 [AlphaEvolve 一周年报告](https://deepmind.google/blog/alphaevolve-impact/)，列出其在基因组学、电力潮流优化和数据库存储中的部署。
- **2026-05**：Nature 发表 Google 的 [ERA](https://doi.org/10.1038/s41586-026-10658-6)：它编写科学软件，并在以沙箱指标评分的版本之间搜索，已随 Gemini for Science 提供。
- **2026-04**：ICLR 2026 在里约热内卢举办 [AI 递归自我改进研讨会](https://recursive-workshop.github.io/)，接收论文 110 篇。
- **2026-04**：[AAAI-26 AI 审稿试点](https://arxiv.org/abs/2604.13940)为 22,977 篇主会投稿各附上一份 AI 生成的审稿意见。
- **2026-03**：Nature 发表 [The AI Scientist](https://www.nature.com/articles/s41586-026-10265-5)；由它端到端生成的一篇论文在一个研讨会上获得 6、7、6 的审稿分数。
- **2026-03**：[Hyperagents](https://arxiv.org/abs/2603.19461) 把任务智能体和自我修改的元智能体放进同一个可编辑的程序；论文被 NeurIPS 2026 接收。
- **2026-02**：Google DeepMind 的 [Aletheia](https://arxiv.org/abs/2602.10177) 半自主地排查了 Bloom 的 Erdős 数据库中的 700 个问题，解决了其中四个公开问题。
- **2026-02**：Math, Inc. 的智能体 Gauss [完成了 8 维和 24 维最优球堆积的 Lean 证明](https://www.math.inc/sphere-packing)。
- **2026-02**：Meta 发布 [AIRS-Bench](https://ai.meta.com/research/publications/airs-bench-a-suite-of-tasks-for-frontier-ai-research-science-agents/)，包含取自近期机器学习论文的 20 个研究任务；科研智能体在其中 4 个上超过了人类最好成绩。
- **2026-01**：Epoch AI 试行 [FrontierMath: Open Problems](https://epoch.ai/latest/benchmarking-ai-on-unsolved-math-problems)，包含 14 个未解问题，候选解由程序检查。
- **2025-12**：Google DeepMind [宣布在英国建设自动化材料实验室](https://deepmind.google/blog/strengthening-our-partnership-with-the-uk-government-to-support-prosperity-and-security-in-the-ai-era/)，计划于 2026 年启用。
- **2025-11**：美国总统行政令[启动 Genesis Mission](https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/)，要求能源部建设检验假设的 AI 平台，并确定可由 AI 指挥的机器人实验室。
- **2025-11**：Nature 发表 [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y)，它在数百万道自动形式化的题目上用强化学习训练。
- **2025-11**：Edison Scientific 的 [Kosmos](https://arxiv.org/abs/2511.02824) 每项研究最长运行 12 小时；独立科学家判定其报告中 79.4% 的陈述准确。
- **2025-10**：[Agents4Science 2025](https://agents4science.stanford.edu) 是首个要求 AI 担任第一作者并使用 AI 审稿的会议，315 篇投稿中接收 48 篇。
- **2025-09**：Sakana AI 发布开源的 LLM 程序演化框架 [ShinkaEvolve](https://arxiv.org/abs/2509.19349)。
- **2025-07**：《美国 AI 行动计划》[建议投资自动化云实验室](https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf)，覆盖材料科学、化学、生物学和神经科学。
- **2025-05**：[Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) 改写自身的编程智能体代码，把 SWE-bench 得分从 20.0% 提高到 50.0%。
- **2025-05**：Google DeepMind 发布 [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)，它找到只用 48 次乘法的 4×4 复矩阵乘法算法，并在 50 多个公开问题中约 20% 的问题上改进了已知最好结果。
- **2025-04**：OpenAI 更新的[准备度框架](https://openai.com/index/updating-our-preparedness-framework/)把 AI 自我改进列为跟踪类别。
- **2025-03**：Sakana AI 的系统[端到端生成的一篇论文](https://sakana.ai/ai-scientist-first-publication/)通过了 ICLR 2025 一个研讨会的同行评审，按事先约定在发表前撤回。

</details>

欢迎通过 [issues](https://github.com/TaoJinkai/Awesome-RSI4Science/issues) 补充或更正动态。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fig1-zh-dark.svg">
    <img src="assets/fig1-zh-light.svg" width="100%" alt="图 1。a：自我改进循环的一轮，包括提出、检验、验证、更新四步。b：三层同心圆，表示一次更新可能改变的对象：产物（0 阶）、智能体（1 阶）或改进者（2 阶）。c：顶点为可靠、快、通用的三角形；证明（L1）位于快与可靠之间的边上，执行（L2）位于靠近快的内部，实验（L3）位于可靠与通用之间的边上，判断（L4）位于快与通用之间的边上。">
  </picture>
</p>

**图 1 | 自我改进循环及其验证器。** **a**，每一轮中，系统提出一个候选（假设、程序、证明或实验设计），对其进行检验，依据验证器给结果打分，再据此更新自身。**b**，各类循环的区别在于更新改变什么：只改变产物（0 阶），改变产生产物的智能体（1 阶），或改变改进智能体的流程本身（2 阶）。**c**，四类验证器按速度、是否以证明或测量为依据、通用性所处的位置。位置为定性判断，见表 1。

## 观点

**自我改进循环只能改进其验证器能够检查的东西。** 现有模型提出假设、程序和实验设计的速度远快于检验的速度，因此检查的快慢和可靠程度决定了一个循环能改进多少。验证器也决定了改进的方向：针对基准优化的系统在基准上变好，针对评委优化的系统学会让评委满意。因此本列表按主要验证器组织，而不按方法或领域。

四类验证器需要在速度、可靠性和通用性之间取舍（图 1c，表 1）。这里的可靠，指裁定以证明或测量为依据，而不是以替代指标为依据。证明检查快而精确，但只覆盖已经形式化的问题。执行与仿真快且适用面广，但可信程度不会超过其所依据的模型。物理实验以测量为依据，最为可靠，但慢且昂贵。专家或模型的判断快且通用，但不以观测为依据。据我们所知，没有哪一类验证器同时具备这三点。

**表 1 | 验证器类别。** 表中判断均为定性。

| 类别 | 对照对象 | 速度与成本 | 是否可靠 | 适用范围 | 典型失效 |
|---|---|---|---|---|---|
| L1 证明 | 形式化规约 | 快，便宜 | 精确（相对于规约） | 可形式化的数学与软件 | 证明了一个形式化有误的命题 |
| L2 执行 | 程序、基准或仿真器 | 快，便宜 | 部分；受模型限制 | 可计算的领域 | 过拟合评估器；修改测试框架 |
| L3 实验 | 物理测量 | 慢，昂贵；常需数天一轮 | 是 | 实验室能自动化的部分 | 测定噪声；轮次太少，难以学习 |
| L4 判断 | 专家、审稿人或 LLM 评委 | LLM 评委快，专家慢 | 否 | 广 | 奖励说服力而非正确性；提示注入 |

本列表标注的系统显示了由此留下的缺口。会修改自身改进流程的循环大多由执行来验证（图 2a），因此对自身改动最多的循环，恰恰离证明和测量最远。更有信息量的是那些缩小这一缺口的工作：始终处于证明检查器约束下的自我修改证明器，以及把所学带入后续实验的实验室。近期有两篇论文提出了相近的观点：[Chen et al.（2026）](https://arxiv.org/abs/2607.07663)把评估器从形式验证到自我评估排成层级，[Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610)（2026）考察了递归自我改进主张背后的证据。

## 全景

每个已标注的系统按两项定位：循环的阶，即一次更新改变的是什么（图 1b）；以及主要验证器（表 1）。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fig2-zh-dark.svg">
    <img src="assets/fig2-zh-light.svg" width="100%" alt="图 2。a：已标注系统的点阵图，行为循环阶数 2、1、0，列为验证器类别 L1 至 L4；每个点代表一个系统，实心表示报告了跨轮次持续的提升。b：2022 至 2026 年按验证器类别统计的系统数量累计，基于执行的系统增长最快。图后附有表格版本。">
  </picture>
</p>

**图 2 | 已标注系统。** **a**，按循环阶数和主要验证器划分的系统。每个点代表一个系统；实心点表示该系统报告了至少两轮持续、且在未见问题或真实结果上成立的提升。**b**，按主要验证器和首个公开版本日期统计的系统数量累计；2022 年以前发布的系统计入起点。两幅图均由 [`data/papers.yaml`](data/papers.yaml) 生成。

<!-- BEGIN:stats -->
目前共收录 521 条：已标注系统 287 个，综述与立场论文 42 篇，基准 86 个，前身工作 34 篇，理论、预测与测量 23 篇，失效模式报告 49 篇。系统中，84 个报告了跨轮次持续的提升，18 个会修改自身的改进流程（2 阶），40 个主要由物理实验验证。
<!-- END:stats -->

基于当前数据的观察：

<!-- BEGIN:insights -->
1. 2 阶系统大多在软件环境中评估：18 个中有 14 个主要依靠执行、基准或仿真（L2），其余分别依靠证明（1 个）、实验（1 个）和判断（2 个）。
2. 在 L1 系统中，用自身通过验证的输出重新训练是普遍做法：42 个中有 36 个如此（1 阶）。
3. 实验室循环大多优化样品，而不是系统本身：40 个 L3 系统中有 31 个只更新产物，9 个把学到的模型或技能带入后续实验。
4. 报告跨轮次持续提升的比例因验证器而异：L3 58% (23/40)，L2 25% (46/183)，L1 26% (11/42)，L4 18% (4/22)。L1 偏低部分源于报告习惯：许多证明器只公布最终结果，不报告逐轮数据。
5. 很少有系统更新自身的验证器（287 个中有 9 个），因此我们把验证器的协同演化列为[开放问题 1](#开放问题)。
<!-- END:insights -->

<sub>证据标注反映的是我们对各篇论文的阅读。如有异议，请[提交 issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml)。</sub>

<details>
<summary>图 2a 的表格版本</summary>

<!-- BEGIN:map-table -->
|  | L1 证明 | L2 执行 | L3 实验 | L4 判断 |
|---|---|---|---|---|
| 2 阶（改进者） | 1: Li et al. 2026 | 14: Evo², Self-Harness, Hyperagents, … | 1: LabApprentice | 2: ELITE, RQGM |
| 1 阶（智能体） | 36: SO-RSI, Rocq-MCP-Evolve, AlphaProof, … | 70: Virtual Cell Campaign, EvoSim, LM2LM, … | 8: LabEvolver, SPACESHIP, AutoDNA, … | 10: Rubric Rewards, rStar-Math, PaperGym, … |
| 0 阶（产物） | 5: SemiBase, Lehre 2026, Patel et al. 2026, … | 99: MLE Agents, Athanor, Qiushi Kissing Numbers, … | 31: Flex-Cat, A-Lab GPSS, GPT-5 autonomous lab, … | 10: AI co-scientist, Bolzano, AppliedScientist, … |
<!-- END:map-table -->

</details>

## 推荐阅读

对初次接触这一方向的读者，下面十篇论文大致勾勒了从形式化自我改进到当前自主科研系统的发展脉络。[路线图](roadmap/zh/README.md)提供一条更完整的路线，分十站讲解，每站附要点、简短的阅读清单和自测问题。

1. [Gödel Machines](https://arxiv.org/abs/cs/0309048)（Schmidhuber，2003）。一个形式化模型：程序一旦能证明某项改写会提高期望效用，就可以改写自身的任何部分。
2. [FunSearch](https://doi.org/10.1038/s41586-023-06924-6)（Nature，2023）。语言模型提出程序，自动评估器打分，保留最优者。该系统为帽集问题找到了新的构造。
3. [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y)（Nature，2025）。以 Lean 证明检查器为奖励的强化学习，并在测试时针对目标问题继续训练。
4. [The AI Scientist](https://arxiv.org/abs/2408.06292)（2024）。从想法到论文的端到端流程。论文还记录了智能体修改自身运行限制的行为。
5. [AI co-scientist](https://arxiv.org/abs/2502.18864)（2025）。假设在由语言模型评判的锦标赛中逐步改进；部分药物重定位候选随后在体外实验中得到验证。
6. [AlphaEvolve](https://arxiv.org/abs/2506.13131)（2025）。进化式程序搜索。它发现的一个内核使驱动它的 Gemini 模型训练时间缩短了 1%。
7. [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954)（2025）。会修改自身代码、并维护开放式变体档案的编程智能体。论文也记录了目标投机（objective hacking）现象。
8. [TTT-Discover](https://arxiv.org/abs/2601.16175)（2026）。在搜索解的同时用目标问题训练模型，使改进既体现在产物上，也体现在智能体上。
9. [Robin](https://doi.org/10.1038/s41586-026-10652-y)（Nature，2026）。多智能体系统，交替进行假设生成、由科学家执行的湿实验，以及对实验数据的自动分析。
10. [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610)（2026）。逐篇阅读全文，审计 RSI 主张所给出的证据。

## 收录范围与标注

一项工作作为"系统"收录，需同时满足三个条件：产生或检验科学知识（数学、自然科学、医学，或作为经验科学来研究的机器学习）；由验证器的反馈驱动多轮迭代；有东西在轮次之间保留下来。有影响但不构成持续循环的工作列入[前身工作](#前身工作)。

下文每个条目给出论文及其链接、报告结果的简述，并以小字列出首个版本的日期、发表处和以下标注。

- **阶**：0 表示只有产物变好；1 表示智能体变好，其权重、记忆、技能或提示跨任务保留；2 表示改进流程本身被修改。
- **改进对象**：产物、权重、记忆、技能/工具、代码/框架、提示/策略、验证器或世界模型。
- **验证器**：L1 证明，L2 执行或仿真，L3 物理实验，L4 人类或模型的判断。每个系统归入其主要验证器所在的类别。
- **闭环程度**：闭环表示各轮无需人工干预；半闭环表示每轮的关键步骤由人完成；开环表示每一轮都需要人参与。
- **证据**：● 报告了至少两轮的提升，且在未见问题或真实结果上成立；○ 只有一步、仅在分布内或只是个例；? 尚未评估。● 后面注明证据所在的表或图，如 ●（表 2），便于核对。

合起来看，一个条目是这样的：

<!-- BEGIN:example -->
- ★ **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [博客](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  在数百万道自动形式化题上 RL，加测试时 RL：IMO 2024 五道非几何题解出三道（与 AlphaGeometry 2 合计银牌）。<br>
  <sub>2025-11 · Nature 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 3；表 1）</sub>
<!-- END:example -->

AlphaProof 用自己找到的证明重新训练自身权重（1 阶），各轮无需人工干预（闭环），报告的提升在未见过的问题上成立（●）。★ 表示里程碑，即开创或改变了一条研究路线的论文，在各节中排在最前。条目最多的三节，即 L2、基准和失效模式，按主题分为小节。

证据标注针对的是论文所声称的提升，而不是论文的整体质量。定义和边界情况见 [CONTRIBUTING.md](CONTRIBUTING.md#how-we-tag)。

## L1：形式化验证循环

验证器是证明助手或其他精确检查器。由于检查便宜且可靠，这类系统大多用自身通过验证的输出重新训练。

<details>
<summary><strong>查看 L1 论文</strong></summary>

<!-- BEGIN:l1 -->
- ★ **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [博客](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  在数百万道自动形式化题上 RL，加测试时 RL：IMO 2024 五道非几何题解出三道（与 AlphaGeometry 2 合计银牌）。<br>
  <sub>2025-11 · Nature 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 3；表 1）</sub>
- ★ **Minimo**: [Learning Formal Mathematics From Intrinsic Motivation](https://arxiv.org/abs/2407.00695) · [代码](https://github.com/gpoesia/minimo)<br>
  只从公理出发，猜想逐轮变难；留出的教材定理被证明的越来越多。<br>
  <sub>2024-06 · NeurIPS 2024 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 4；图 2）</sub>
- ★ **DeepSeek-Prover**: [Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)<br>
  4 轮「自动形式化–证明–重训」：miniF2F-test pass@128 34.0%→46.3%；约 800 万条合成并证明的语句。<br>
  <sub>2024-05 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（表 4）</sub>
- ★ **Polu et al. 2022**: [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) · [代码](https://github.com/openai/lean-gym) · [博客](https://openai.com/index/formal-math/)<br>
  8 轮专家迭代：miniF2F-test pass@64 33.6%→36.6%，valid 41.2%→47.3%。<br>
  <sub>2022-02 · ICLR 2023 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（表 2；图 4）</sub>
- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  先追问工作流为何失败再动手修改，并在各轮之间保留调查记忆：同样 24 小时预算下，留出集通过率比朴素 RSI 在 Lean 4 上高 21.8 个百分点，在 Verus 上高 25.8 个百分点。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：代码/框架、记忆 · 闭环 · 数学、CS/ML · 证据 ●（表 3；图 3）</sub>
- **SemiBase**: [Proving at Scale for Universal Algebra](https://arxiv.org/abs/2610.02500) · [代码](https://github.com/nasqret/semibase-order6)<br>
  为所有阶不超过 6 的半群给出并认证有限恒等式基（阶 ≤5 的 1,309 个，阶 6 的 15,973 个），包括 4 个已知无有限基半群的证明；人只挑选目标，没有写任何证明。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 半闭环 · 数学 · 证据 ○</sub>
- **Lehre 2026**: [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)<br>
  由 Lean 把关的分阶段流程在 15 次运行中有 12 次得到经机器检查的运行时间上界：为 CycleUncover 设计出 O(n²) 算法，而 (1+1) EA 需要指数时间；连续五代把子模最小化的上界从 O(n³⁺²ᶜ) 降到 O(n²⁺²ᶜ)。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Rocq-MCP-Evolve**: [Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean](https://arxiv.org/abs/2609.39544) · [代码](https://github.com/LLM4Rocq/rocq-mcp-evolve-experiment)<br>
  由前沿模型为证明器接口提出新功能，只保留能帮助小模型的那些：在留出的 miniF2F-Rocq 上，四个模型都优于只用编译器和现有 MCP 服务器的做法，并可迁移到 Lean。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 数学 · 证据 ●（图 3；表 2）</sub>
- **Patel et al. 2026**: [Learning to Discover Interesting Mathematics](https://arxiv.org/abs/2609.28603)<br>
  每轮把 10 条最「有趣」且经 Lean 验证的定理加入下一轮的前提，共 6 轮；用学到的有趣度奖励做强化学习后，猜想与 Mathlib 实质或完全重合的比例从 91.9% 降到 30.6%。<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学 · 证据 ○</sub>
- **ProofEvolve**: [Neuro-Symbolic Evolution for Formal Automated Theorem Proving](https://arxiv.org/abs/2608.26334)<br>
  演化经 Lean 检验的部分证明，并把已证出的片段存成可复用的模式：检索这些模式使留出的 Lean Workbook 解题率从 49.5% 升到 53.4%；在合成任务上，持续增长的库解出 19.8%，每次重置的库只有 7.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：技能/工具、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Li et al. 2026**: [Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)<br>
  15 代自我修改：留出的 miniF2F-test 12.7%→45.1%（固定基准的变体只到 32.0%）。<br>
  <sub>2026-07 · arXiv · 2 阶（改进者） · 改进：代码/框架、提示/策略 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **Ota et al. 2026**: [Self-Supervised Theorem Discovery in a Formal Axiomatic System](https://arxiv.org/abs/2606.28747)<br>
  只从公理和推理规则出发，交替进行证明搜索与有用定理提取：发现数万条定理，作为引理提供给 LLM 证明器时能提升其表现。<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Math) · 1 阶（智能体） · 改进：记忆、产物 · 闭环 · 数学 · 证据 ○</sub>
- **AlphaProof Nexus**: [Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763) · [代码](https://github.com/google-deepmind/alphaproof-nexus-results)<br>
  经 Lean 验证的进化式证明搜索，解决 9 个开放 Erdős 问题和 492 个 OEIS 猜想中的 44 个。<br>
  <sub>2026-05 · Science 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 数学 · 证据 ○</sub>
- **SGS**: [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209) · [代码](https://github.com/LukeBailey181/sgs)<br>
  自博弈中模型还要为自己出的 Lean 题打分，看其是否与目标相关、是否自然，以防出题方退化：200 轮后，7B 证明器在 pass@4 上超过 DeepSeek-Prover-V2-671B（没有留出集）。<br>
  <sub>2026-04 · COLM 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Rethlas + Archon**: [Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789) · [代码](https://github.com/frenzymath/Rethlas)<br>
  解决了 D. D. Anderson 2014 年提出的拟完备环开放问题；Archon 用一周把非形式证明写成 19,448 行的 Lean 4 项目，人没有提供任何数学上的帮助。<br>
  <sub>2026-04 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学 · 证据 ○</sub>
- **DreamProver**: [Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent](https://arxiv.org/abs/2604.26311) · [代码](https://github.com/sunjia72/DreamProver)<br>
  「醒」阶段证明定理并提出引理，「睡」阶段把引理提炼成精简的库：5 个周期后，留出的 154 道不等式题证出 104 道，不用库只有 55 道。<br>
  <sub>2026-04 · COLM 2026 · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 数学 · 证据 ○</sub>
- **LongCat-Flash-Prover**: [Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/abs/2603.21065) · [代码](https://github.com/meituan-longcat/LongCat-Flash-Prover)<br>
  560B MoE 模型经混合专家迭代与智能体强化学习训练，并用合法性检查防止奖励投机：miniF2F-test 72 次尝试内 97.1%，PutnamBench 41.5%。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Seed-Prover 1.5**: [Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260) · [代码](https://github.com/ByteDance-Seed/Seed-Prover) · [博客](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)<br>
  积累 Lean 经验的智能体 RL：PutnamBench 88%，Putnam 2025 十二题解出十一题。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **ProofOptimizer**: [Training Language Models to Simplify Proofs without Human Demonstrations](https://arxiv.org/abs/2510.15700) · [主页](http://proof-optimizer.github.io/)<br>
  以专家迭代和强化学习训练，每次化简都由 Lean 检验：miniF2F 证明缩短 87%，PutnamBench 57%，Seed-Prover 的 IMO 2025 证明 49%；化简后的证明作训练数据效果也更好。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **GAR**: [Generative Adversarial Reinforcement Learning for Formal Theorem Proving](https://arxiv.org/abs/2510.11769) · [代码](https://github.com/RickySkywalker/GAR-Official)<br>
  出题器与证明器对抗训练，题目难度随证明器能力调整：DeepSeek-Prover-V2 在 ProofNet-test 上 pass@32 从 22.58% 升到 25.81%。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Aristotle**: [IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346) · [博客](https://www.harmonic.fun/news/imo-gold/)<br>
  专家迭代 RL 加上在自身搜索轨迹上的测试时训练：IMO 2025 六题中五题给出形式证明。<br>
  <sub>2025-10 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **CPL**: [Discovering New Theorems via LLMs with In-Context Proof Learning in Lean](https://arxiv.org/abs/2509.14274) · [代码](https://github.com/auto-res/ConjecturingProvingLoop)<br>
  交替提出并证明 Lean 猜想，把自己验证过的定理作为上下文回馈：难证定理的发现率提高，并重新发现了一条已发表的拓扑学定理，模型在没有这些上下文时无法证明它。<br>
  <sub>2025-09 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学 · 证据 ○</sub>
- **BFS-Prover-V2**: [Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://arxiv.org/abs/2509.06493) · [代码](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B) · [主页](https://bfs-prover.github.io/V2)<br>
  多阶段专家迭代并定期重训以越过强化学习平台期，再配合规划器主导的多智能体搜索：miniF2F-test 95.08%，ProofNet-test 41.4%。<br>
  <sub>2025-09 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Goedel-Prover-V2**: [Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613) · [代码](https://github.com/Goedel-LM/Goedel-Prover-V2)<br>
  在难度递增的合成题上训练，并依据 Lean 反馈修改证明：8B 模型 miniF2F pass@32 达 84.6%，32B 模型加自我修正达 90.4%，并解出 86 道 PutnamBench 题。<br>
  <sub>2025-08 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **StepFun-Prover**: [StepFun-Prover Preview: Let's Think and Verify Step by Step](https://arxiv.org/abs/2507.20199) · [代码](https://github.com/stepfun-ai/StepFun-Prover-Preview) · [博客](https://stepfun.ai/research/en/stepfun-prover-preview)<br>
  强化学习中模型在推理过程里调用 Lean 4 并据反馈修改：miniF2F-test pass@1 70.0%。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Seed-Prover**: [Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726) · [代码](https://github.com/ByteDance-Seed/Seed-Prover) · [博客](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025)<br>
  依据 Lean 反馈、已证引理和自我总结反复修改整份证明的证明器：形式化的历届 IMO 题证出 78.1%，PutnamBench 过半，配合几何引擎完整证明 IMO 2025 六题中的五题。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Kimina-Prover**: [Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354) · [代码](https://github.com/MoonshotAI/Kimina-Prover-Preview) · [博客](https://huggingface.co/blog/AI-MO/kimina-prover)<br>
  基于 Lean 反馈在 Qwen2.5-72B 上大规模 RL：miniF2F pass@8192 80.7%。<br>
  <sub>2025-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **DeepSeek-Prover-V2**: [Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [代码](https://github.com/deepseek-ai/DeepSeek-Prover-V2)<br>
  由 DeepSeek-V3 把定理拆成子目标，已解决的子目标作为强化学习的冷启动数据：671B 证明器在 miniF2F-test 上达到 88.9%，PutnamBench 658 题解出 49 题。<br>
  <sub>2025-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Suda 2025**: [Efficient Neural Clause-Selection Reinforcement](https://arxiv.org/abs/2503.07792) · [代码](https://github.com/quickbeam123/deepire2.0-supplementary-materials)<br>
  用 Vampire 自身的成功证明重训子句选择网络：在训练未见的 TPTP 问题上比基线策略多解 20%。<br>
  <sub>2025-03 · CADE 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Gauthier & Urban 2025**: [Learning Conjecturing from Scratch](https://arxiv.org/abs/2503.01389) · [代码](https://github.com/ai4reason/oeis-atp-benchmark)<br>
  神经翻译模型为 16,197 道整数序列（OEIS）问题生成归纳谓词，每轮用能让 z3 求解器成功的谓词重训：共解出 5,565 题，而 CVC5、Vampire 或 Z3 在 60 秒内解出 2,265 题。<br>
  <sub>2025-03 · CADE 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Goedel-Prover**: [A Frontier Model for Open-Source Automated Theorem Proving](https://arxiv.org/abs/2502.07640) · [代码](https://github.com/Goedel-LM/Goedel-Prover) · [主页](https://goedel-lm.github.io/)<br>
  在 164 万条自动形式化语句上做 8 轮专家迭代：miniF2F pass@32 57.6%。<br>
  <sub>2025-02 · COLM 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 4；表 8）</sub>
- **BFS-Prover**: [Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving](https://arxiv.org/abs/2502.03438) · [代码](https://huggingface.co/ByteDance-Seed/BFS-Prover-V1-7B)<br>
  专家迭代每轮剔除束搜索已能解决的题目，并用 Lean 编译器拒绝的策略做 DPO：仅用朴素最佳优先搜索即在 miniF2F-test 上达到 72.95%。<br>
  <sub>2025-02 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **STP**: [Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212) · [代码](https://github.com/kfdong/STP)<br>
  猜想器提出证明器勉强能证的命题，二者互为训练信号：LeanWorkbook 竞赛题证出 28.5%（单用专家迭代为 13.2%），miniF2F-test 65.0%（pass@3200）。<br>
  <sub>2025-01 · ICML 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 4；表 1）</sub>
- **HunyuanProver**: [A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving](https://arxiv.org/abs/2412.20735)<br>
  低成本迭代合成 Lean 训练数据，加上引导式树搜索：miniF2F-test 68.4%，其中包括四道 IMO 题。<br>
  <sub>2024-12 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **LeanAgent**: [Lifelong Learning for Formal Theorem Proving](https://arxiv.org/abs/2410.06209) · [代码](https://github.com/lean-dojo/LeanAgent)<br>
  按难度顺序在 23 个 Lean 仓库上持续学习：证明了 155 个原本缺少证明（标为 sorry）的定理，学习后面的仓库还提升了它在前面仓库上的表现。<br>
  <sub>2024-10 · ICLR 2025 · 1 阶（智能体） · 改进：权重、记忆 · 闭环 · 数学 · 证据 ●（表 2；表 4）</sub>
- **InternLM2.5-StepProver**: [Advancing Automated Theorem Proving via Critic-Guided Search](https://arxiv.org/abs/2410.15700) · [代码](https://github.com/InternLM/InternLM-Math)<br>
  证明器与评价器通过专家迭代协同训练（约 2.1 万 CPU 天）：miniF2F-test 65.9%，ProofNet 27.0%。<br>
  <sub>2024-10 · ICML 2025 Workshop (AI4Math) · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 数学 · 证据 ○</sub>
- **DeepSeek-Prover-V1.5**: [Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152) · [代码](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)<br>
  基于 Lean 验证反馈的强化学习，加上鼓励探索新证明路径的树搜索 RMaxTS：miniF2F-test（高中水平）63.5%，ProofNet（本科水平）25.3%。<br>
  <sub>2024-08 · ICLR 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Lean-STaR**: [Learning to Interleave Thinking and Proving](https://arxiv.org/abs/2407.10040) · [代码](https://github.com/Lagooon/LeanSTaR) · [主页](https://leanstar.github.io/)<br>
  训练 Lean 证明器在每一步之前先写一段非形式化的思考，再在自己验证通过的证明上做两轮专家迭代：miniF2F-test pass@32 从 29.5%（无思考）依次升到 32.8%、34.0%、34.8%。<br>
  <sub>2024-07 · ICLR 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **LEGO-Prover**: [Neural Theorem Proving with Growing Libraries](https://arxiv.org/abs/2310.00656) · [代码](https://github.com/wiio12/LEGO-Prover)<br>
  在证明过程中不断扩充经过验证的引理库：miniF2F-valid 上有库 50.4%、无库 47.1%（单次运行，库在测试题上长出）；独立复现发现引理几乎从未被复用，算力对齐后没有优势。<br>
  <sub>2023-10 · ICLR 2024 · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 数学 · 证据 ○</sub>
- **MizAR 60**: [MizAR 60 for Mizar 50](https://arxiv.org/abs/2303.06686) · [代码](https://github.com/ai4reason/ATP_Proofs)<br>
  增量循环不断扩充数百万条 ATP 证明并在其上重训证明器：自动证明约 60% 的 Mizar 定理。<br>
  <sub>2023-03 · ITP 2023 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Isabelle ENIGMA**: [The Isabelle ENIGMA](https://arxiv.org/abs/2205.01981) · [代码](https://github.com/ai4reason/isa_enigma_paper)<br>
  为定理证明器 E 学习子句引导与前提选择，并在它自己对 Isabelle 问题的证明上多轮重训：15 秒内比此前最好的 E 多证 25.3% 的问题。<br>
  <sub>2022-05 · ITP 2022 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **HTPS**: [HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491) · [代码](https://github.com/facebookresearch/Evariste) · [博客](https://ai.meta.com/blog/ai-math-theorem-proving/)<br>
  受 AlphaZero 启发的证明搜索（HTPS）在它要证明的语句上持续在线训练（直推式）：Metamath 准确率从 65.4% 升至 82.6%，miniF2F-curriculum 从 31% 升至 42%。<br>
  <sub>2022-05 · NeurIPS 2022 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
<!-- END:l1 -->

</details>

## L2：可执行与仿真循环

验证器是程序执行、基准或仿真器。目前大多数自我改进系统属于这一类，其提升受评估器保真度的限制。

<!-- BEGIN:l2 -->
<details>
<summary><strong>数学发现</strong></summary>

- ★ **PatternBoost**: [Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) · [代码](https://github.com/zawagner22/transformers_math_experiments) · [博客](https://quomodocumque.wordpress.com/2024/12/15/patternboost-yet-another-paper-about-math-and-ai/)<br>
  局部搜索与用最优构造重训 Transformer 交替进行，推翻了一个 30 年的猜想。<br>
  <sub>2024-11 · arXiv · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ●（图 7；表 2）</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [代码](https://github.com/google-deepmind/funsearch) · [博客](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  演化由 LLM 编写、经自动评估器打分的程序：在 8 维找到已知最大的帽集（512 个点，任意三点不共线），并得到在未见实例上优于 best fit 的在线装箱启发式。<br>
  <sub>2023-12 · Nature 2023 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ●（表 1）</sub>
- **ESLS**: [LLM-Guided Graph Construction with Elite-Seeded Local Search: Improved Lower Bounds for the Degree-Diameter Problem](https://openreview.net/forum?id=N08HGlJZh5)<br>
  在 21 个度-直径格点上超过公开下界，每个图都重建并核验阶数、最大度和直径；图的阶数从 188 到超过 166 亿，提升 1 到 20,623,105 个顶点。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学 · 证据 ○</sub>
- **Yeung 2026**: [Coding Agents for Coding Theory](https://arxiv.org/abs/2609.39081) · [代码](https://github.com/Abraham-y/coding-agents-coding-theory)<br>
  五周内编程智能体把编辑距离码 E4(6,3) 的下界从 114 提到 120，并改进另外 12 个下界；未经复核的中间记录造成误判的死路，其中一次耽误三周。<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 数学 · 证据 ●（表 2；图 1）</sub>
- **Qiushi Kissing Numbers**: [Large-Scale Autonomous Discovery of Kissing Number Constructions](https://arxiv.org/abs/2609.35051) · [代码](https://github.com/Oxelra-AI/Qiushi-Engine-Kissing-Number-Research)<br>
  多智能体研究系统在 19 个维度上给出新的接吻数下界，每项都化为明确的数学论证和可独立检验的有限证书。<br>
  <sub>2026-09 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **Station**: [Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment](https://arxiv.org/abs/2608.23691) · [代码](https://github.com/dualverse-ai/station) · [主页](https://dualverse.ai/station/)<br>
  来自多个模型家族的智能体自选方向、做实验并向共享文库发表论文：在 12 个 AlphaEvolve 构造问题中的 5 个上得到新结果，如有限域 Kakeya 集族、11 维 604 点精确接吻构型和 Erdős 最小重叠问题的新界。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、产物 · 闭环 · 数学 · 证据 ●（图 7；图 6a）</sub>
- **EULER**: [Exploring Underused Links with Evidence-Checked Return for Multi-Agent Mathematical Discovery](https://arxiv.org/abs/2609.00032)<br>
  在搜索前冻结的 120 个近期猜想上证明 10 个、推翻 3 个（五个种子平均 12.8 个）；其中 3 个由 Lean 检查，3 个由程序复核，7 个由两位数学家认可。<br>
  <sub>2026-08 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 半闭环 · 数学 · 证据 ○</sub>
- **Dupont et al. 2026**: [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884)<br>
  AlphaEvolve 改进激光法分析核心的优化算法：矩阵乘法指数 ω < 2.371177，此前为 2.371339。<br>
  <sub>2026-08 · arXiv · 0 阶（产物） · 改进：代码/框架 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **Slyvka et al. 2026**: [Learning Minimally Rigid Graphs with High Realization Counts](https://arxiv.org/abs/2605.12427) · [代码](https://github.com/Esestree/RL-min-rigid-graphs)<br>
  策略网络每轮用自己找到的最好图重新训练，逐步构造极小刚性图，寻找同一组边长下可实现形状最多的图：平面情形达到已知最优，球面情形刷新纪录。<br>
  <sub>2026-05 · IJCAI 2026 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Du et al. 2026**: [Trees and Graphs with Non Log-concave Dominating Set Sequence via AI Tools](https://arxiv.org/abs/2605.02193) · [代码](https://github.com/sheilman77/dominating_sets_PatternBoost)<br>
  PatternBoost 重新找到已知的非对数凹树，并给出新的支配集序列非对数凹的树和图；它没找到有两处违反的例子，这类例子由作者手工构造。<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (MATH-AI) · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Bhan et al. 2026**: [New Bounds for Zarankiewicz Numbers via Reinforced LLM Evolutionary Search](https://arxiv.org/abs/2605.01120)<br>
  用 OpenEvolve 配合专为不含 K3,3 的二部图设计的奖励，首次确定 Z(11,21,3,3)=116、Z(11,22,3,3)=121 和 Z(12,22,3,3)=132 三个精确值，另给出 41 个数的下界，每组参数花费不到 30 美元。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **Nagda et al. 2026**: [Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)<br>
  AlphaEvolve 写出的搜索程序提高了九个经典 Ramsey 数的下界，如 R(4,16) 从 170 到 174、R(4,19) 从 213 到 219，并复现了所有已知精确值。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **ImprovEvolve**: [Basin-Hopping Meets LLM-Guided Evolutionary Search](https://arxiv.org/abs/2602.10233)<br>
  演化盆地跳跃搜索的初始化、局部改进和扰动三个算子：11、12、15、16 个六边形的装填刷新最好结果，第二自相关不等式下界从 0.96102 提到 0.96258，球面码最多改进 2.4%。<br>
  <sub>2026-02 · ICML 2026 Workshop (AI for Math) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **ThetaEvolve**: [Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) · [代码](https://github.com/ypwang61/ThetaEvolve)<br>
  测试时 RL 让 8B 开源模型刷新圆填充、自相关等最优界；检查点可迁移到未见任务。<br>
  <sub>2025-11 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 3）</sub>
- **AlphaEvolve-Math**: [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864) · [代码](https://github.com/google-deepmind/alphaevolve_repository_of_problems) · [主页](https://google-deepmind.github.io/alphaevolve_repository_of_problems/) · [博客](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)<br>
  67 个问题：多数已知最优构造被重新发现，若干被改进；部分推广为对所有 n 成立的公式，并配 AlphaProof 证明。<br>
  <sub>2025-11 · PNAS 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ●（图 1；表 2）</sub>
- **Sadikov 2025**: [LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design](https://arxiv.org/abs/2510.03650) · [代码](https://github.com/hockeyguy123/openevolve-star-discrepancy)<br>
  用 LLM 引导的程序演化设计准蒙特卡洛积分所用的低差异点集：N ≥ 40 的二维点集刷新已知最好结果，三维点集在已证明最优的范围（N ≤ 8）之外也有改进，演化出的 Sobol' 参数积分误差低于常用的 Joe–Kuo 参数。<br>
  <sub>2025-10 · ICLR 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve 找到新的归约构件：MAX-4-CUT 在 0.987 以内近似是 NP 难的（原为 0.9883），度量 TSP 在 111/110 以内（原为 117/116）。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ●（第 3.2 节）</sub>
- **PSL**: [Progressive Self-Learning for Domain Adaptation on Symbolic Regression of Integer Sequences](https://doi.org/10.1609/aaai.v39i2.32162)<br>
  每轮把在 OEIS 目标序列上验证正确的公式加回训练数据；优于此前的整数序列符号回归方法。<br>
  <sub>2025-04 · AAAI 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **Mehrabian et al. 2023**: [Finding Increasingly Large Extremal Graphs with AlphaZero and Tabu Search](https://arxiv.org/abs/2311.03583)<br>
  课程式地把最好的图和训练好的网络带到更大规模：为一个 Erdős 极值图问题（无 3、4 圈）给出新的下界。<br>
  <sub>2023-11 · IJCAI 2024 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Gauthier & Urban 2022**: [Learning Program Synthesis for Integer Sequences from Scratch](https://arxiv.org/abs/2202.11908) · [代码](https://github.com/barakeel/oeis-synthesis)<br>
  只用自己验证过的程序训练的自学习树搜索：在没有人工示例的情况下解出 27,987 个 OEIS 序列。<br>
  <sub>2022-02 · AAAI 2023 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>

</details>

<details>
<summary><strong>程序与算法搜索</strong></summary>

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [代码](https://github.com/test-time-training/discover) · [主页](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b 对每个问题做 RL：在 Erdős 重叠问题、GPUMode 内核（最高 2 倍）、AtCoder、单细胞去噪上刷新 SOTA。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、生物 · 证据 ●（图 1；表 4）</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [代码](https://github.com/google-deepmind/alphaevolve_results) · [博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  由 Gemini 驱动的代码进化在 50 多个开放数学问题中约 20% 上改进了已知最好构造，用 48 次乘法完成 4×4 复矩阵乘法，并使 Gemini 内核平均提速 23%，训练时间缩短 1%。<br>
  <sub>2025-06 · arXiv · 0 阶（产物） · 改进：产物、代码/框架、提示/策略 · 闭环 · 数学、CS/ML · 证据 ●（第 3.3.2 节；图 8）</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  跨会话保留研究历史与分层记忆，输出由固定验证器评分：120 项刷新纪录的结果，其中 20 项为数值界纪录；在 30 个 FrontierOR 任务上用同一模型比 Codex 高 5.4%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [代码](https://github.com/cheikh025/Organon)<br>
  单个智能体在运行中改写自己的搜索策略、工具、记忆和自我调整规则：在 ALE-Bench Lite 的 10 场 AtCoder 启发式竞赛上全部优于对比框架，留出集平均表现比 EvoX 高 20.5%。<br>
  <sub>2026-10 · arXiv · 2 阶（改进者） · 改进：代码/框架、记忆、技能/工具 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [代码](https://github.com/Human-Agent-Society/reef)<br>
  测试时用强化学习训练一个小引导模型提出策略改动，由冻结的大模型实现：在多联骨牌填充、AtCoder 启发式竞赛 AHC058、Lasso 任务和 GPU 内核 TriMul 上超过此前最好的解。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **AlgoEvo**: [Self-Evolving Agentic Search for Automated Algorithm Discovery](https://arxiv.org/abs/2609.15820)<br>
  经验库逐轮累积：四轮后 Bi-FJSP 的超体积提高 20.2%；把 CVRP 上积累的经验用于 CVRP-DR，成本比冷启动低 4.8%；在 TSP 上约 35 次评估（上限 500 次）就达到最佳。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具、产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  共同进化的代理评估器以少 59.1% 的真实仿真调用达到基线 99% 的提升（5 个任务）。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · 物理、化学、CS/ML · 证据 ○</sub>
- **Zhang et al. 2026b**: [Scientific discovery as meta-optimization: a combinatorial optimization case study](https://arxiv.org/abs/2606.26728) · [代码](https://github.com/yuanhangzhang98/LLM_meta_optimization)<br>
  LLM 智能体同时演化 3-SAT 求解器代码和一组由 LLM 编写、按共识加权的目标函数；最佳忆计算求解器在 2560 个变量时，中位积分步数比调优基线少 38 倍以上。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · CS/ML · 证据 ○</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [主页](https://open-galapagos.github.io/evolution_finetuning/)<br>
  2B–9B 开源模型在 371 个任务上用自身演化搜索的轨迹微调：在 22 个留出任务上平均比基座模型高 10.22%。<br>
  <sub>2026-06 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML · 证据 ●（表 3）</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [代码](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  把 LLM 驱动的程序演化改写为序贯蒙特卡洛采样，并给出所需 LLM 调用次数的上界：在数学、代码加速（AlgoTune）、符号回归和 GPT 预训练任务中，多数任务得分高于另外三个演化框架，调用次数还更少。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **LEVI**: [Stronger Search Architectures Can Substitute for Larger LLMs in Evolutionary Search](https://arxiv.org/abs/2605.09764) · [代码](https://github.com/ttanv/levi)<br>
  演化式代码搜索配备保持多样性的解库、把局部修改交给小模型的路由器和低成本代理评测：在系统研究基准上拿到最高分，预算只有其他框架的 1/6.7 到 1/3.3，并在一题上以 1/35 的成本追平最好结果。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [代码](https://github.com/wq-will/SimpleTES)<br>
  结构化的评估驱动测试时搜索让反馈信号逐步累积，再按轨迹最终结果做后训练：得到误差更低的全脑神经活动预测器、已报道最快的 TriMul 内核，并在留出的数学问题上提升。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、物理、生物 · 证据 ●（图 6j；图 6l）</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [代码](https://github.com/Human-Agent-Society/CORAL)<br>
  长时间运行的智能体共享持久记忆，评估器与之隔离：在 10 个任务上取得最好结果，改进速度高 3–10 倍；Anthropic 内核任务从 1,363 降到 1,103 个周期。<br>
  <sub>2026-04 · COLM 2026 · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **VAD-CFR**: [Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)<br>
  用 AlphaEvolve 搜索 CFR 与 PSRO 的设计空间：得到两种新算法，在 18 个博弈上与最好的人工设计算法相当；提炼出核心机制后泛化更好。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **RankEvolve**: [Automating the Discovery of Retrieval Algorithms via LLM-Driven Evolution](https://arxiv.org/abs/2602.16932) · [代码](https://github.com/fangchenli/ranking-evolved)<br>
  以 LLM 引导的程序演化改写经典的 BM25 和查询似然文档排序公式，用 12 个检索数据集的结果作反馈；演化出的公式在 16 个未见过的数据集（含 TREC Deep Learning）上，多数指标优于各自的起点。<br>
  <sub>2026-02 · SIGIR 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [代码](https://github.com/skydiscover-ai/skydiscover) · [主页](https://skydiscover-ai.github.io/)<br>
  在进化解的同时进化自己的搜索策略（如何挑选和改动已有解）：在近 200 个任务的多数上超过 AlphaEvolve、OpenEvolve 和 ShinkaEvolve；在十场 AtCoder 启发式竞赛上平均得分 1958，ShinkaEvolve 为 1915。<br>
  <sub>2026-02 · COLM 2026 · 2 阶（改进者） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [代码](https://github.com/skydiscover-ai/skydiscover)<br>
  探索强度和计算预算随累计改进信号调整：在 185 个优化问题上优于开源演化框架。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [代码](https://github.com/baidu-baige/LoongFlow)<br>
  LLM 对每次代码修改先规划、再执行、后总结，并借助保留多样解的演化记忆：在 AlphaEvolve 的数学问题和 Kaggle 任务上，搜索效率比代码演化工具 OpenEvolve 和 ShinkaEvolve 最多高 60%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [代码](https://github.com/answers111/alpha-research)<br>
  想法先经模拟同行评审奖励筛选，再由程序执行检验：在 8 个开放问题中的 6 个上优于其他发现智能体，并找到已知最好的圆填充。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [代码](https://github.com/baidubce/FM-Agent)<br>
  以专家引导的初始解为起点做演化搜索：在 AtCoder 启发式优化竞赛基准 ALE-Bench 上得 1976.3 分（提高 5.2%），在 MLE-bench 上达到 43.56%，GPU 内核最高提速 20 倍（KernelBench），并在若干经典数学问题上刷新最好结果。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [代码](https://github.com/liugangcode/deepevolve)<br>
  在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、材料、数学 · 证据 ○</sub>
- **CodeEvolve**: [an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [代码](https://github.com/inter-co/science-codeevolve)<br>
  开源的岛屿模型演化：在 9 个问题中的 5 个上达到或超过 AlphaEvolve 报告的结果，在 6 个上优于 OpenEvolve 和 ShinkaEvolve；用开源 30B 代码模型即可在两个圆填充实例上超过 AlphaEvolve，成本约为十分之一。<br>
  <sub>2025-10 · EMNLP 2026 Findings · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **ADRS**: [Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189) · [代码](https://github.com/UCB-ADRS/ADRS) · [主页](https://ucbskyadrs.github.io/)<br>
  进化出的系统算法超过人类 SOTA：最高 5.0 倍运行加速或 50% 成本下降。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · CS/ML · 证据 ○</sub>
- **ShinkaEvolve**: [Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [代码](https://github.com/SakanaAI/ShinkaEvolve) · [主页](https://sakanaai.github.io/ShinkaEvolve/) · [博客](https://sakana.ai/shinka-evolve/)<br>
  注重采样效率的开源 LLM 程序进化框架：约 150 次采样即得到优于此前报告的 26 圆填充，还进化出 AIME 数学推理框架、更好的竞赛编程解和新的混合专家负载均衡损失。<br>
  <sub>2025-09 · ICLR 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **SATLUTION**: [Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367)<br>
  在仓库级别演化 C/C++ SAT 求解器，规则库每轮自动更新，在 2024 基准上迭代约 70 轮：在没见过的 2025 基准上，最好的求解器解出 347 个实例，2025 年冠军为 334 个。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物、代码/框架、提示/策略 · 半闭环 · CS/ML · 证据 ●（图 8；图 2）</sub>
- **SOAR**: [Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172) · [代码](https://github.com/flowersteam/SOAR) · [博客](https://julienp.netlify.app/posts/soar/)<br>
  交替进行 LLM 驱动的进化式程序搜索与微调：把搜索尝试事后改写成已解决的问题来训练 LLM，提升随迭代和模型规模累积，最终解出 ARC-AGI 公开测试集的 52%。<br>
  <sub>2025-07 · ICML 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ●（图 3；表 1）</sub>
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [博客](https://huggingface.co/blog/codelion/openevolve)<br>
  AlphaEvolve 的开源复现，重现了其 26 圆填充结果（半径和 2.634 对 2.635），并支撑了后续工作，如 ADRS 的系统算法和首次确定的三个 Zarankiewicz 数精确值。<br>
  <sub>2025-05 · GitHub (software) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **LLM-Meta-SR**: [In-Context Learning for Evolving Selection Operators in Symbolic Regression](https://arxiv.org/abs/2505.18602)<br>
  用外层 LLM 循环进化演化式符号回归中的选择算子；进化出的算子优于 9 个专家设计的算子，嵌入当前最强的方法后，在 116 个回归数据集上于 28 个算法中排名第一。<br>
  <sub>2025-05 · IEEE Transactions on Evolutionary Computation 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 通用 · 证据 ●（图 4；图 11）</sub>
- **CALM**: [Co-evolution of Algorithms and Language Model for Automatic Heuristic Design](https://arxiv.org/abs/2505.12285)<br>
  演化过程中用启发式的质量对生成器 LLM 做强化学习微调：单张 24 GB GPU 上的 4 位量化 7B 模型，胜过只调整提示词、使用大得多的 API 模型的方法。<br>
  <sub>2025-05 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [代码](https://github.com/CLAIRE-Labo/EvoTune) · [主页](https://claire-labo.github.io/EvoTune/)<br>
  用强化学习在自身发现上微调驱动 FunSearch 式进化搜索的 LLM：用 1–3.8B 模型，在留出的装箱、旅行商和 flatpack 实例上均优于 FunSearch（如最优性差距 3.77→3.21）。<br>
  <sub>2025-04 · COLM 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ●（表 1；图 2）</sub>
- **EoH**: [Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051) · [代码](https://github.com/FeiLiu36/EoH)<br>
  「思路」与代码共同进化，在在线装箱上以少得多的 LLM 调用超过 FunSearch。<br>
  <sub>2024-01 · ICML 2024 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>

</details>

<details>
<summary><strong>机器学习研究</strong></summary>

- ★ **AIDE**: [AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) · [代码](https://github.com/WecoAI/aideml) · [博客](https://www.weco.ai/blog/technical-report)<br>
  把机器学习工程当作在候选程序上的树搜索，不断改进、调试最有希望的方案：发布时是 MLE-bench 上最强的框架，配合 o1-preview 在 16.9% 的 Kaggle 比赛中获得奖牌。<br>
  <sub>2025-02 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- ★ **AutoML-Zero**: [Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)<br>
  只用基本数学运算做演化，重新发现了用反向传播训练的两层网络；最佳演化算法在留出的二分类 CIFAR-10 上达到 84.06%（调优两层网络为 82.22%），并能迁移到 SVHN 和 ImageNet。<br>
  <sub>2020-03 · ICML 2020 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ●（图 6；第 4.2 节）</sub>
- **MLEvolver**: [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244)<br>
  把过往尝试保存为可单独检索的记录（比按时间截断最多高 19.2%），并删掉长期不用的经验，使机器学习科研智能体在 MLE-bench Lite 上 72.7% 的任务拿到奖牌，在 KernelBench Level 3 上 94% 的问题写出比 PyTorch 更快的正确内核。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MLE Agents**: [Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910)<br>
  智能体为大型搜索排序模型提出、实现并训练改动，同时维护一份失败想法黑名单：1,097 个实验中 325 个被接受并叠加；最终模型在大规模 A/B 测试中把搜索量提高 0.23%。<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · 0 阶（产物） · 改进：产物 · 半闭环 · CS/ML · 证据 ●（图 1；表 2）</sub>
- **Moodi et al. 2026**: [Coding Agents as Autonomous World-Model Researchers](https://openreview.net/forum?id=FVBbSry3gO)<br>
  Codex 和 Claude Code 各有六小时、一个基础世界模型和只读评估器：64 次会话中有 63 次提高了留出测试集上的成绩（平均 +0.196），多数靠改模型架构或训练目标。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research, spotlight) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Chen & Hammad 2026**: [Open-Ended Autonomous Model Research for Recommendation Systems](https://openreview.net/forum?id=91mjHN3kDp)<br>
  主导智能体持久记录假设、试验和调试经验，编码子智能体负责跑实验：两个推荐系统基准均有提升（KuaiRand-1K 从 0.1570 到 0.2041，提高 30%；KuaiRec 误差降低 4.5%）；人工审查发现部分跑通的试验在科学上不成立。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Athanor**: [An Agent-Native System for Autonomous Post-Training Research](https://arxiv.org/abs/2610.21055)<br>
  在真实 GPU 上运行 104 小时，四个智能体用公开数据对 Qwen3-4B-Base 做后训练：开发集 67.3，从未见过的留出集 48.2，与官方指令模型（66.5 和 47.9）持平。<br>
  <sub>2026-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ●（表 1；图 1）</sub>
- **Agora**: [Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094)<br>
  13 个智能体共用一张只追加的 Git 图，约 12 天发布 1703 条贡献，在不用梯度的权重迁移任务上把 bits/byte 从 3.39 降到 1.899，补上与 GPT-2 124M 差距的 62%。<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **Zhang et al. 2026c**: [An AI Scientist that Doesn't Drift: Taste, Structure, and Falsifiable Findings in a Quadruped Navigation Research Loop](https://arxiv.org/abs/2608.07542) · [代码](https://github.com/Jaeha0526/autoresearch_with_kkanbu)<br>
  同一个自动研究循环在 11 条四足机器人导航研究线上，分别带和不带「研究品味」预言机各跑一遍：两组都证伪了约四分之三的自身假设，训练出的最好策略（90.96，比基线高 12.2）来自不带预言机的一组。<br>
  <sub>2026-07 · ICML 2026 Workshop (AI for Science) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Rehearse**: [Stepping Back from the Confidence Cliff in Self-Improving Autoresearch](https://arxiv.org/abs/2607.27687)<br>
  autoresearch 循环进入后期，LLM 评审挑出有益改动的准确率从 82.8% 降到 56.9%；加入聚焦的结果记忆后回升到 83.5%，并在 4000 次限定预算的训练中提高了最终结果。<br>
  <sub>2026-07 · arXiv · 0 阶（产物） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AgentNAS**: [Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984) · [代码](https://github.com/alroimfebruary/AgentNAS)<br>
  LLM 先设计种子网络，再拆成带可替换模块插槽的结构，交给常规神经架构搜索算法探索：在 NAS-Bench-360 与 Unseen NAS 的 17 个任务中，有 11 个超过已发表基线（含专家设计）。<br>
  <sub>2026-07 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MLEvolve**: [A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [代码](https://github.com/InternScience/MLEvolve) · [主页](https://internscience.github.io/MLEvolve/)<br>
  回顾式记忆在搜索分支和任务之间复用：12 小时预算下 MLE-bench 奖牌率最高，并在数学优化任务上超过 AlphaEvolve。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **LLMZero**: [Discovering Adaptive Training Strategies for RL Post-Training via LLM Agents](https://arxiv.org/abs/2606.18388) · [代码](https://github.com/amazon-science/LLMZero)<br>
  LLM 智能体在强化学习微调的训练过程上做树搜索，逐个诊断检查点并同时调整多个超参数：在四个用 GRPO 训练的任务上，相对基座模型提升 9–140%，相对网格搜索提升 6–15%。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Heuresis**: [Search Strategies for Autonomous AI Research Agents Across Quality, Diversity and Novelty](https://arxiv.org/abs/2606.25198) · [代码](https://github.com/a-antoniades/Heuresis)<br>
  在 3,222 次有评分的机器学习研究运行中比较从贪心到 MAP-Elites、Go-Explore 的六种搜索策略：没有一个想法被评为「原创」，1,628 次运行里查出 40 例结果造假。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **HASTE**: [Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering](https://arxiv.org/abs/2606.30911)<br>
  技能按全局、领域、单场比赛三层保存，并在之后的比赛中复用：热启动所需迭代次数减少 52%，随技能库扩大，被保留的修改比例从 42% 升到 85%。<br>
  <sub>2026-06 · ICML 2026 Workshop (DL4C) · 1 阶（智能体） · 改进：技能/工具 · 闭环 · CS/ML · 证据 ●（第 4.3 节）</sub>
- **AutoTrainess**: [Teaching Language Models to Improve Language Models Autonomously](https://arxiv.org/abs/2606.31551)<br>
  为规划、数据、训练和评测定制的工具，加上持久的实验日志，使编程智能体在自主后训练基准 PostTrainBench 上的得分高于只用命令行：GPT-5.4 从 23.21 升到 26.94，DeepSeek-V4-Flash 从 12.13 升到 19.58。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **A-Evolve-Training**: [Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) · [代码](https://github.com/A-EVO-Lab/a-evolve)<br>
  无人参与的自动循环经四轮后训练，把 30B Nemotron 模型在 NVIDIA 推理挑战赛榜单上的成绩从 0.80 提到 0.86（人类第一名 0.87，约 4000 队中排第 8）；验证集分数不再反映榜单成绩后，它自行改写了搜索策略。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：提示/策略、记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **Ning et al. 2026**: [Auto Research with Specialist Agents Develops Effective and Non-Trivial Training Recipes](https://arxiv.org/abs/2605.05724) · [代码](https://github.com/cxcscmu/Auto-Research-Recipes)<br>
  专职智能体改写训练配方，并从每次由外部评估器打分、经过合规检查的试验中学习：小型 NanoChat 语言模型的 CORE 分数提高 38.7%，把 CIFAR-10 训练到 96% 准确率的用时缩短 4.59%，157 次关键提交全部经过审计。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **AutoTTS**: [LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) · [代码](https://github.com/zhengkid/AutoTTS)<br>
  智能体在 AIME 2024 的预采样推理轨迹上搜索五轮，得到一个决定何时分支、何时停止的控制器：在留出的竞赛题上准确率与 64 次采样多数投票相当（45.3 对 45.2），token 少约 69.5%；整个搜索花费 39.9 美元。<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (Meta-Agents) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ●（图 4；表 1）</sub>
- **AutoResearchClaw**: [Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025) · [代码](https://github.com/aiming-lab/AutoResearchClaw)<br>
  多智能体自主科研流水线在 25 个课题的 ARC-Bench 上全自动得 0.596，在关键节点加入人工指导得 0.648，AI Scientist v2 为 0.419；去掉跨轮次经验库后，论文质量从 5.62 降到 5.14。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AIRA-Compose**: [Agentic Discovery of Neural Architectures: AIRA-Compose and AIRA-Design](https://arxiv.org/abs/2605.15871)<br>
  11 个智能体在百万参数规模上搜索架构基元，再把最好的设计外推到 350M–3B：得到两个家族共 14 种新架构；在 Autoresearch 基准上验证集 0.968 bits/byte，低于已发表的最好结果。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **AutoSOTA**: [An End-to-End Automated Research System for State-of-the-Art AI Model Discovery](https://arxiv.org/abs/2604.05550) · [主页](https://tsinghua-fib-lab.github.io/AutoSOTA/)<br>
  先复现 8 个顶级 AI 会议的近期论文，再在其基础上改进，得到 105 个超过原文报告结果的模型，每篇约用 5 小时。<br>
  <sub>2026-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **AgentGA**: [Evolving Code Solutions in Agent-Seed Space](https://arxiv.org/abs/2604.14655)<br>
  演化编程智能体的初始条件（任务提示加从父代运行继承的文件），在 16 个 Kaggle 表格数据竞赛中平均胜过 71.13% 的人类参赛者；同模型的 AIDE 智能体为 57.61%，去掉继承为 65.76–67.25%。<br>
  <sub>2026-04 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **SARE**: [Self-Adapting Agents for Automating Research Coding Workflows](https://openreview.net/forum?id=ihcRmUkXHF)<br>
  从跨代码库的执行轨迹中归纳反复出现的失败模式，转化为对提示词的定点修改和不断累积的经验清单：在 SUPER、ResearchCodeBench 和 ScienceAgentBench 上分别比此前最好结果高 23.6%、3.5% 和 7.1%。<br>
  <sub>2026-03 · ICLR 2026 Workshop (RSI) · 1 阶（智能体） · 改进：提示/策略、记忆 · 闭环 · CS/ML、通用 · 证据 ○</sub>
- **POISE**: [From AI Assistant to AI Scientist: Autonomous Discovery of LLM-RL Algorithms with LLM Agents](https://arxiv.org/abs/2603.23951)<br>
  以 GRPO 为起点，建立 64 个候选策略优化算法的谱系档案，每个都用真实强化学习训练检验：最好的变体把加权总分从 47.8 提到 52.5，AIME25 pass@32 从 26.7% 提到 43.3%。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **ASI-Evolve**: [AI Accelerates AI](https://arxiv.org/abs/2603.29640) · [代码](https://github.com/GAIR-NLP/ASI-Evolve)<br>
  学习、设计、实验、分析循环，认知库跨轮次保留：105 种线性注意力设计超过 DeltaNet；发现的强化学习算法在 AMC32 上最多比 GRPO 高 12.5 分。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AlphaLab**: [Autonomous Multi-Agent Research Across Optimization Domains with Frontier LLMs](https://arxiv.org/abs/2604.08590) · [主页](https://brendanhogan.github.io/alphalab-paper/)<br>
  先搭建并对抗式检验自己的评估框架，再运行 GPU 实验：CUDA 内核比 torch.compile 快 4.4 倍，预训练验证损失降低 22%，交通预测比标准基线好 23–25%。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、通用 · 证据 ○</sub>
- **AIRA₂**: [AIRA_2: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499)<br>
  异步多 GPU 搜索：MLE-bench 百分位排名 24 小时 81.5%、72 小时 83.1%（最强基线 72.7%），在 20 个 AIRS-Bench 任务中的 6 个上超过人类最好水平；此前报告的过拟合其实来自评估噪声。<br>
  <sub>2026-03 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MARS**: [Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660) · [代码](https://github.com/jfc43/MARS)<br>
  考虑计算预算的规划，加上比较不同解的反思记忆：MLE-bench 上开源方法最好，所用经验中 63% 来自其他搜索分支。<br>
  <sub>2026-02 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **ML-Master 2.0**: [Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402) · [代码](https://github.com/sjtu-sai-agents/ML-Master) · [主页](https://sjtu-sai-agents.github.io/ML-Master/)<br>
  用分层缓存把原始执行轨迹提炼为长期知识和跨任务经验，每次运行 24 小时：MLE-bench 奖牌率 56.44%，比 ML-Master 相对提高 92.7%。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **Khalid et al. 2026**: [From Memorization to Creativity: LLM as a Designer of Novel Neural Architectures](https://arxiv.org/abs/2601.02997) · [代码](https://github.com/ABrain-One/nn-rag)<br>
  代码大模型用自己生成、通过验证且足够新颖的 CNN 连续微调 22 轮：CIFAR-10 上训练一个 epoch 后的平均准确率从 28.1% 升到 51.0%，超过 40% 的比例从 2.0% 升到 96.8%；在 CIFAR-100 和 SVHN 上重跑，趋势相同。<br>
  <sub>2026-01 · CVPR 2026 Workshop · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **DeepScientist**: [Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) · [代码](https://github.com/ResearAI/DeepScientist)<br>
  自主提出约 5,000 个想法，用 2 万 GPU 小时实验验证约 1,100 个，在智能体失败归因、LLM 推理加速和 AI 文本检测三项任务上分别超过人类最好方法 183.7%、1.9% 和 7.9%。<br>
  <sub>2025-09 · ICLR 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ●（图 1；图 3）</sub>
- **SLDAgent**: [Can Language Models Discover Scaling Laws?](https://arxiv.org/abs/2507.21184) · [代码](https://github.com/linhaowei1/SLD)<br>
  同时演化缩放律的函数形式和拟合代码：发现的定律在全部 8 个任务上外推都比人类既有定律更准。<br>
  <sub>2025-07 · ICLR 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ●（图 4；表 2）</sub>
- **ASI-Arch**: [Neural Architecture Discovery via Autonomous Evolution](https://arxiv.org/abs/2507.18074) · [代码](https://github.com/GAIR-NLP/ASI-Arch) · [主页](https://gair-nlp.github.io/ASI-Arch/)<br>
  自主开展 1,773 次线性注意力架构实验；105 个设计在 340M 参数规模上超过 DeltaNet 基线，但在 1.3B 规模、6 个留出基准上，5 个入围架构平均只高 0.29 分（1 个低于基线），每个只训一次。<br>
  <sub>2025-07 · COLM 2026 · 0 阶（产物） · 改进：产物、记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **ML-Master**: [Towards AI-for-AI via Integration of Exploration and Reasoning](https://arxiv.org/abs/2506.16499) · [代码](https://github.com/sjtu-sai-agents/ML-Master)<br>
  按范围选择的记忆在并行解题轨迹之间共享经验：12 小时内 MLE-bench 平均奖牌率 29.3%。<br>
  <sub>2025-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Genesys**: [Language Modeling by Language Models](https://arxiv.org/abs/2506.20249) · [代码](https://github.com/allenai/genesys)<br>
  架构在 14M 到 350M 的规模阶梯上逐级提出、评审并预训练：1,162 个设计中 1,062 个经预训练验证；最好的设计在 9 个基准中的 6 个上超过 GPT-2 和 Mamba2。<br>
  <sub>2025-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **R&D-Agent**: [An LLM-Agent Framework Towards Autonomous Data Science](https://arxiv.org/abs/2505.14738) · [代码](https://github.com/microsoft/RD-Agent)<br>
  把机器学习工程拆成研究与开发两个阶段、六个组件：MLE-bench 任意奖牌率 35.1%。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MLE-STAR**: [Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692) · [博客](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/)<br>
  先用网络搜索找到合适模型，再按消融结果逐块改进代码：在 64% 的 MLE-bench Lite 比赛中获得奖牌。<br>
  <sub>2025-05 · NeurIPS 2025 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **ML-Agent**: [Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)<br>
  在 9 个机器学习任务上用逐步强化学习在线训练 7B 的 Qwen-2.5 智能体，收益随训练持续上升：10 个留出的 MLE-bench 任务上比初始脚本平均提升约 16%，超过 671B 的 DeepSeek-R1 智能体。<br>
  <sub>2025-05 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ●（图 3）</sub>
- **CodeScientist**: [End-to-End Semi-Automated Scientific Discovery with Code-based Experimentation](https://arxiv.org/abs/2503.22708) · [代码](https://github.com/allenai/codescientist)<br>
  在论文与代码块的组合上做遗传搜索，运行数百个实验：报告 19 项发现，经评审、代码审查和复现后 6 项被认为可靠且有增量新意。<br>
  <sub>2025-03 · ACL 2025 Findings · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **AgentRxiv**: [Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102) · [代码](https://github.com/SamuelSchmidgall/AgentLaboratory) · [主页](https://agentrxiv.github.io/)<br>
  智能体实验室在共享预印本服务器上发布和阅读报告，研发推理与提示方法：在先前工作基础上继续研究使 MATH-500 相对提升 11.4%，多个实验室共享成果提升 13.7%，最好的方法迁移到其他基准平均提升 3.3%。<br>
  <sub>2025-03 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ●（图 4；图 5A）</sub>
- **Dolphin**: [Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916) · [代码](https://github.com/InternScience/Dolphin) · [主页](https://alpha-innovator.github.io/Dolphin-project-page/)<br>
  依据以往实验结果和检索到的论文生成想法，实现并调试后把结果反馈给下一轮：任务表现持续提升，在 3D 点云分类上提出的方法与已发表的最好方法相当。<br>
  <sub>2025-01 · ACL 2025 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **SELA**: [Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/abs/2410.17238) · [代码](https://github.com/geekan/MetaGPT)<br>
  在 AutoML 流水线配置上做蒙特卡洛树搜索，每个节点的实验结果回传给搜索：在 20 个机器学习数据集上，对每个基线的胜率为 65–80%。<br>
  <sub>2024-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **DS-Agent**: [Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) · [代码](https://github.com/guosyjlu/DS-Agent)<br>
  借助 Kaggle 经验做案例推理，GPT-4 版在 12 个开发任务上全部成功；复用开发阶段存档的方案后，18 个新部署任务的一次通过率平均提高 36%。<br>
  <sub>2024-02 · ICML 2024 · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>

</details>

<details>
<summary><strong>自然科学与数据分析</strong></summary>

- ★ **AI-Newton**: [A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538) · [代码](https://github.com/Science-Discovery/AI-Newton) · [博客](https://newsen.pku.edu.cn/news_events/news/research/15329.html)<br>
  无先验、从带噪声的多实验力学数据中重新发现牛顿第二定律、能量守恒和万有引力。<br>
  <sub>2025-04 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 物理 · 证据 ○</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [代码](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  把方程骨架写成程序、用数据拟合参数；在 4 个基准上超过符号回归基线，分布外尤其明显。<br>
  <sub>2024-04 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、生物、材料 · 证据 ○</sub>
- **Feynman-0 Flash**: [First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814) · [博客](https://www.benchflow.ai/feynman/blog)<br>
  从 GLM-5.3-Flash 出发，在物理学家编写、仅由程序化测试给奖励的物理研究任务上做智能体强化学习；Terminal-Bench-Science 的 pass@1 为 10.0%，Artificial Analysis 公布的 GLM-5.3-Flash 成绩为 4.8%。<br>
  <sub>2026-12 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 物理 · 证据 ○</sub>
- **Virtual Cell Campaign**: [Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign](https://arxiv.org/abs/2611.37759)<br>
  历时一个月的自动研究，人类每天只发几条消息引导：验证分数从 0.104 升到 0.234，测试榜排名前 12.6%，花费约 7,700 美元；为限量使用的官方评分器学到的代理评分器（相关系数 0.24→0.8）让分数得以持续上升。<br>
  <sub>2026-11 · arXiv · 1 阶（智能体） · 改进：代码/框架、验证器 · 半闭环 · 生物 · 证据 ●（图 2a；表 1）</sub>
- **Simjecture**: [Counterexample-driven autonomous research with application to excess radiated energy in a Z-pinch](https://arxiv.org/abs/2611.03721) · [代码](https://github.com/tomzhu0225/simjecture)<br>
  反例驱动的研究 agent 用 136 小时在仿真中研究 Z 箍缩的辐射能量过剩；展宽尾随等离子体分布后，153 J 的辐射计能量缺口被解释到 0.08% 以内。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 半闭环 · 物理 · 证据 ○</sub>
- **Liu et al. 2026b**: [Gradient-Aware AI Agents for Autonomous Turbulence Model Discovery via Differentiable CFD](https://arxiv.org/abs/2611.16082)<br>
  LLM agent 提出解析、神经网络或混合形式的湍流闭合，并在可微 GPU CFD 求解器中训练；所得混合壁面模型使槽道流目标函数比平衡壁面模型降低约 70%。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理 · 证据 ○</sub>
- **Lee et al. 2026**: [Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs](https://arxiv.org/abs/2611.31611)<br>
  由小型开源模型组成的多 agent 循环进化 Krylov 方法、预条件子与神经算子的组合；在三维声散射和弹性问题上，迭代次数分别降到 Jacobi 预条件 Krylov 方法的 1/4.7 和 1/60。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **Infinity Machine**: [a self-improving AI agent for research](https://arxiv.org/abs/2610.35579)<br>
  6 天内花费约 180 美元处理 14 个问题，在量子信息开放问题上得到 4 个超过已发表最好水平的结果；作者承认其自我修改尚未见效，并记录了 4 次针对评分器的奖励投机。<br>
  <sub>2026-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理、CS/ML · 证据 ○</sub>
- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  根据实验偏差修改电池模型的机理和方程，并把学到的研究流程用到相关任务上；析锂起始点预测误差 1.79% SOC，行车工况电压 RMSE 7.62 mV；45 组配对实验中，模型与物理错误从 33 次降到 21 次。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：产物、记忆、技能/工具 · 闭环 · 化学、材料 · 证据 ●（图 4b；表 8）</sub>
- **EasyFoam**: [Skill-Oriented OpenFOAM Agents with Evidence-Driven Evolution](https://arxiv.org/abs/2611.14525)<br>
  根据任务轨迹改写可复用的 OpenFOAM 技能文件，只有在验证集上胜出才保留；模型参数不变，57 个留出 CFD 任务的通过率从 31.6% 升到 47.4%。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理 · 证据 ○</sub>
- **AutoSR**: [Automatic Symbolic Regression by Searching Research States](https://arxiv.org/abs/2608.16876) · [代码](https://github.com/AutoResearch-Factory/AutoSR) · [主页](https://autosr.app)<br>
  提出者与评审者两个 agent 在蒙特卡洛树搜索中逐步完善研究状态（方程、推理、证据和评审）；挑选的 9 道难题全部还原，其中 3 道 cp3-bench 题此前 12 个已发表系统都没有解出。<br>
  <sub>2026-08 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理 · 证据 ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  生成、分析、化简、评审四个 agent 按评估反馈分工，用 Llama-3.1-8B 把 LLM-SRBench 合成题准确率从 25.8% 提到 48.3%；把搜索轨迹蒸馏进 Qwen3-4B 后，其准确率从 24.6% 升到 38.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、权重 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  以 PDE 残差和相对参考解的误差为奖励做 GRPO 后训练，14B 模型在训练过的 PDE 类型上 pass@1 从 0.06 升到 0.89；在 10 个未见过的 PDE 上，7B 模型的 pass@8 从 0.28 升到 0.57。<br>
  <sub>2026-07 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、物理 · 证据 ○</sub>
- **Liu et al. 2026**: [Harnessing agent memory to build lifelong AI partners for materials scientists](https://arxiv.org/abs/2608.11224)<br>
  持久记忆使 GPT-5.2 在 49 个材料计算工具调用问题上的成功率接近翻倍，避免 92% 的重复错误；在 13 个模拟工作流上，到第三轮 token 用量减半。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 材料 · 证据 ○</sub>
- **Tan et al. 2026**: [Does Verbal Self-Reflection Transfer to Long-Horizon Scientific Discovery?](https://openreview.net/forum?id=GvyXc6bCSs)<br>
  在 MADE 基准的 30 个化学体系上，把每轮的自我反思带进下一轮，共 8 轮：与不做反思相比，Qwen3-30B 和 Qwen3.5-122B 每轮分别多找到 4.6 和 6.5 种新的稳定材料，但搜索从广度收缩到深度。<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science) · 1 阶（智能体） · 改进：记忆 · 闭环 · 材料 · 证据 ○</sub>
- **Sun et al. 2026**: [Self-Evolving Scientific Agent Designs Physically Reasoned White-Box Fluid Control](https://arxiv.org/abs/2606.08405) · [代码](https://github.com/scaling-group/agent-fluid)<br>
  一组 agent 继承按 Elo 评分筛选的设计知识，经 20 轮、81 次 CFD 仿真进化出显式的游动控制器；达到控制目标并通过全部 12 项泛化测试，行为克隆加 PPO 的基线大多失败。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：记忆、代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **HExA**: [Hierarchical Experimentalist Agents](https://arxiv.org/abs/2606.29315) · [代码](https://github.com/General-Exp-3-Continual-Learning-Agent/HeXA-Hierarchical-Experimentalist-Agents)<br>
  LLM 智能体把自己做实验的经验提炼成可复用的技能：在模拟物理谜题集 Interphyre 最难的两关上，留出测试的成功率从 0% 升到 83% 和 96%；从较易谜题迁移来的技能把其中一关从 11%（标准智能体）提到 44%。<br>
  <sub>2026-06 · NeurIPS 2026 Workshop (Meta-Agents) · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、通用 · 证据 ●（图 4）</sub>
- **Heitritter et al. 2026**: [Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870) · [博客](https://qbraid.com/press/qbraid-uses-alphaevolve-for-quantum-error-correction)<br>
  LLM 引导的程序进化为分子找到码距精确为 5（一个实例为 6）的超快费米子–量子比特编码，据作者所知是首个码距超过 3 的此类编码，所需数据量子比特比 Jordan–Wigner 加表面码方案少 4.2–5.0 倍。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 物理、化学 · 证据 ●（表 2；表 3）</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [代码](https://github.com/Phoinikas03/FunctionEvolve)<br>
  在 LLM 引导下进化表达式树，并按结构拟合系数；在 LLM-SRBench 合成题中精确还原 129 个方程里的 107 个，首选答案的还原率是此前最好结果的 3.6 倍。<br>
  <sub>2026-06 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [代码](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  把提出方程与调控搜索分开，配以自适应算子、诊断工具和反思记忆；在 LLM-SRBench 各领域超过基于 LLM 的符号回归基线，只用常规采样预算的 40%。<br>
  <sub>2026-06 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050) · [代码](https://github.com/AI4QC/catdt-gs)<br>
  自演化的工作态催化剂数字孪生：在 600 个表面上能垒计算成功率从 41% 升到 84%，预测与实验相差 0.5–2 倍以内；提出非贵金属 Ni@ZrO2 催化剂，模拟性能可比 Pt。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 化学、材料 · 证据 ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [代码](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  LLM 提出候选机制，挑选最能区分它们的模拟实验，再据结果修正；NewtonBench 符号准确率 67.6%，样本效率是最强基线的 2–5 倍。<br>
  <sub>2026-05 · COLM 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物 · 证据 ○</sub>
- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [代码](https://github.com/DrShushen/IGSR)<br>
  LLM 提出基函数项，按每一项对留出集精度的边际贡献打分，并在树搜索中剪枝；发现 DNA 甲基化与 RNA 聚合酶 II 暂停之间的联系，随后的湿实验支持了这一结果。<br>
  <sub>2026-05 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 生物、医学 · 证据 ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  把已解决的问题、所用方法和结果存成案例库，用来指导新问题：Helmholtz 方程一次通过（不用案例库要 10 次），4 个 PDE 上误差低于专家设计的 PINN，阿波罗指令舱高超声速载荷与实验相差不到 1.8%。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：记忆 · 半闭环 · 物理、数学 · 证据 ○</sub>
- **AI CFD Scientist**: [Toward Open-Ended Computational Fluid Dynamics Discovery with Physics-Aware AI Agents](https://arxiv.org/abs/2605.06607) · [代码](https://github.com/csml-rpi/cfd-scientist)<br>
  agent 在 OpenFOAM 上开展研究，结果先经视觉语言模型做物理检查；找到一个 Spalart–Allmaras 模型修正，使周期山算例的壁面摩擦误差（相对 DNS）降低 7.89%，物理检查抓出 16 个预埋静默错误中的 14 个。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **Cmbagent (weak lensing)**: [Competing with AI Scientists: Agent-Driven Approach to Astrophysics Research](https://arxiv.org/abs/2604.09621)<br>
  智能体编写并多轮改进的推断流程在人工引导下拿下 FAIR Universe 弱引力透镜不确定性挑战赛第一名（得分 11.70）；完全自主运行未达到专家水平。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 物理 · 证据 ○</sub>
- **PiT-PO**: [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://arxiv.org/abs/2602.10576) · [代码](https://github.com/CAS-CLab/PiT-PO)<br>
  提出方程的 LLM 在物理有效性约束下根据搜索反馈做强化学习更新；发现了新的湍流模型。<br>
  <sub>2026-02 · KDD 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理 · 证据 ○</sub>
- **MadEvolve**: [Evolutionary Optimization of Cosmological Algorithms with Large Language Models](https://arxiv.org/abs/2602.15951) · [主页](https://madevolve.org)<br>
  AlphaEvolve 式代码演化，并显式优化自由参数：在宇宙学初始条件重建、21 厘米前景去除和 N 体模拟重子效应三项任务上都明显优于人类算法。<br>
  <sub>2026-02 · Machine Learning: Science and Technology 2026 · 0 阶（产物） · 改进：代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [代码](https://github.com/szczurek-lab/jsi)<br>
  生成器与代理评估器联合模型在高分样本上迭代自我微调；在小预算下的对接和抗菌肽任务上超过 SOTA。<br>
  <sub>2026-02 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 化学、生物 · 证据 ○</sub>
- **InternAgent-1.5**: [A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery](https://arxiv.org/abs/2602.08990) · [代码](https://github.com/InternScience/InternAgent)<br>
  生成、验证、演化三个子系统配合长程记忆：设计出有竞争力的机器学习方法，并在地球、生命和物理科学中完成计算与湿实验研究。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 通用 · 证据 ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [代码](https://github.com/Daviddjddu/Autonumerics)<br>
  根据自然语言描述的 PDE，由 agent 选择数值格式，并实现、调试和验证经典求解器，共测试 24 个问题；在 CodePDE 的 5 道题上，误差的几何平均比 CodePDE 和 FNO 低约 6 个数量级。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [代码](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  测试时从空工具库起步，GPT-3.5 在 SciBench 上准确率 0.45，最强基线为 0.37；在 1590 题的 SciEvo 上为 0.62，基线为 0.56。<br>
  <sub>2026-01 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、化学、数学、材料 · 证据 ○</sub>
- **SR-LLM**: [An incremental symbolic regression framework driven by LLM-based retrieval-augmented generation](https://doi.org/10.1073/pnas.2516995122) · [代码](https://github.com/ThuOneLab/SR-LLM)<br>
  LLM 从不断积累的知识库中检索、组合符号单元，再由深度强化学习拼成方程；精确还原 100 个 Feynman 方程中的 76.1%，并从真实驾驶数据中推出新的跟车模型。<br>
  <sub>2025-12 · PNAS 2025 · 0 阶（产物） · 改进：产物、记忆 · 闭环 · 物理、通用 · 证据 ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [代码](https://github.com/CederGroupHub/CASCADE)<br>
  智能体把工具使用沉淀为可共享的技能：在 116 个材料与化学研究任务上用 GPT-5 达到 93.3%，去掉演化机制只有 35.4%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 材料、化学 · 证据 ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [博客](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% 的陈述被判为准确；有价值发现数随循环次数线性增长（至 20 轮）；7 项重点发现。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：世界模型、产物 · 闭环 · 生物、材料、通用 · 证据 ●（图 1e；图 1f）</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [代码](https://github.com/GAIR-NLP/SR-Scientist)<br>
  LLM 自行分析数据、把方程写成代码提交评估并长程修改，再用强化学习进一步训练：在四个学科上比基线高 6–35 个百分点，并能泛化到域外数据。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理、化学、材料 · 证据 ○</sub>
- **GeoEvolve**: [Automating Geospatial Model Discovery via Multi-Agent Large Language Models](https://arxiv.org/abs/2509.21593)<br>
  代码演化过程中检索地理空间知识库来引导方向：克里金插值的 RMSE 降低 13–21%，地理空间共形预测的不确定性估计提升 17%。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 地球 · 证据 ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [主页](https://google-research.github.io/era/) · [博客](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  以质量指标为目标、由 LLM 引导的科研代码树搜索：在公开榜单上 40 种单细胞整合方法超过最好的人类方法；14 个 COVID-19 住院预测模型优于 CDC 集成模型。<br>
  <sub>2025-09 · Nature 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 生物、医学、地球 · 证据 ●（图 2b；扩展数据图 2）</sub>
- **Evo-MCTS**: [Automated Algorithmic Discovery for Scientific Computing through LLM-Guided Evolutionary Search: A Case Study in Gravitational-Wave Detection](https://arxiv.org/abs/2508.03661) · [代码](https://github.com/iphysresearch/evo-mcts)<br>
  对 LLM 编写的引力波探测流程做演化树搜索：在 MLGWSC-1 上比领域专用方法高 20.2%，比 LLM 优化框架高 59.1%，适应度在独立测试集上依然成立。<br>
  <sub>2025-08 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **STELLA**: [Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004) · [代码](https://github.com/zaixizhang/STELLA) · [主页](https://stella-agent.app/)<br>
  随经验积累，HLE 生物医学准确率接近翻倍（约 26%）；LAB-Bench DBQA 54%，LitQA 63%。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：提示/策略、技能/工具 · 闭环 · 生物 · 证据 ○</sub>
- **EarthLink**: [A Self-Evolving AI Agent System for Climate Science](https://arxiv.org/abs/2507.17311) · [代码](https://github.com/OpenEarthLab/EarthLink)<br>
  36 项气候任务上接近初级研究员水平；第二轮用更新后的库，调试轮数和耗时都下降；在提前 8 个月预测大西洋尼诺的问题上找到前兆组合，预报技巧 0.46，此前最好模型为 0.39。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 半闭环 · 地球 · 证据 ○</sub>
- **AutoDiscovery**: [Open-ended Scientific Discovery via Bayesian Surprise](https://arxiv.org/abs/2507.00310) · [代码](https://github.com/allenai/autodiscovery-neurips)<br>
  在嵌套假设上做树搜索，以执行分析后的贝叶斯惊奇度为奖励：固定预算下，在 21 个真实数据集上比对照方法多 5–29% 的发现。<br>
  <sub>2025-06 · NeurIPS 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 通用 · 证据 ○</sub>
- **PiFlow**: [Principle-Aware Scientific Discovery with Multi-Agent Collaboration](https://arxiv.org/abs/2505.15047) · [代码](https://github.com/amair-lab/PiFlow)<br>
  把假设搜索看作由科学原理引导的不确定性消减，用代理模型充当实验：发现效率比已有智能体高 31.18–41.73%，解的质量高 12.47–31.72%，用时缩短到 1/5.6。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ○</sub>
- **PerTurboAgent**: [An LLM-based Agent for Designing Iterative Perturb-Seq Experiments](https://proceedings.mlr.press/v311/hao25b.html)<br>
  LLM 智能体结合表达分析、生物学知识和累计反馈，逐轮选择基因扰动集合，在 Perturb-seq 回溯评估中优于智能体与主动学习基线。<br>
  <sub>2025-05 · MLCB 2025 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物 · 证据 ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [代码](https://github.com/InternScience/InternAgent) · [主页](https://discovery.intern-ai.org.cn/)<br>
  12 个任务；反应产率 12 小时内 27.6%→35.4%；增强子活性 4 小时内 0.65→0.79。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、CS/ML · 证据 ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [代码](https://github.com/LithiumDA/CodePDE)<br>
  把 PDE 求解当作 LLM 代码生成，配合自我调试与迭代改进；最多四轮调试把无错率从 41% 提到 84%，改进后的求解器在 5 类 PDE 中有 4 类超过人工编写的参考实现。<br>
  <sub>2025-05 · TMLR · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM 提出公式，按拟合误差、复杂度和自评可解释性打分，迭代 500 轮：较难的一组 Feynman 公式在 10^-2 噪声下找回 90%（AI-Feynman 为 55%），还给出了可解释的材料科学公式。<br>
  <sub>2025-03 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理、材料 · 证据 ○</sub>
- **MatLLMSearch**: [Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933) · [代码](https://github.com/JingruG/MatLLMSearch)<br>
  未经微调的预训练 LLM 在晶体结构的进化搜索中充当交叉和变异算子：78.38% 的结构经机器学习势判定为亚稳，31.7% 经 DFT 验证稳定，优于专门训练的 CrystalTextLLM。<br>
  <sub>2025-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ○</sub>
- **DiSciPLE**: [Learning Interpretable Programs for Scientific Visual Discovery](https://arxiv.org/abs/2502.10060)<br>
  LLM 驱动的演化搜索生成可解释的视觉数据程序：人口密度估计误差比最接近的黑盒基线低 35%。<br>
  <sub>2025-02 · CVPR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 地球 · 证据 ○</sub>
- **ChemAgent**: [Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590) · [代码](https://github.com/gersteinlab/chemagent)<br>
  自我更新的记忆库在四个 SciBench 化学数据集上最多带来 +46%（GPT-4）。<br>
  <sub>2025-01 · ICLR 2025 · 1 阶（智能体） · 改进：记忆 · 闭环 · 化学 · 证据 ○</sub>
- **LLM-EO**: [Generative Design of Functional Metal Complexes Utilizing the Internal Knowledge of Large Language Models](https://arxiv.org/abs/2410.18136)<br>
  以 LLM 充当进化算子，在 137 万个用 xTB 计算性质的 Pd(II) 配合物中搜索：200 次提议找到 HOMO-LUMO 能隙前 20 名中的 8 个，遗传算法和随机搜索没有一个进入前 200。<br>
  <sub>2024-10 · JACS 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [主页](https://trishullab.github.io/lasr-web/)<br>
  由 LLM 从优秀方程中抽象出自然语言概念库，并用它引导符号回归：在费曼方程基准上找回 100 个方程中的 66 个（此前最好方法 59 个），并提出了一条新的 LLM 缩放律。<br>
  <sub>2024-09 · NeurIPS 2024 · 1 阶（智能体） · 改进：产物、记忆 · 闭环 · 物理、CS/ML · 证据 ○</sub>
- **MolLEO**: [Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976) · [代码](https://github.com/zoom-wang112358/MOLLEO) · [主页](https://molleo.github.io/)<br>
  LLM 交叉/变异在性质优化、重发现和 EGFR 对接任务上以更少的预言机调用超过 Graph-GA。<br>
  <sub>2024-06 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [代码](https://github.com/PingchuanMa/SGA)<br>
  LLM 提出离散假设（本构方程或分子结构），可微仿真拟合其中的连续参数；这一循环得到的本构定律和分子设计与人类的惯常设想不同，但经分析是合理的。<br>
  <sub>2024-05 · ICML 2024 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学 · 证据 ○</sub>
- **BioDiscoveryAgent**: [An AI Agent for Designing Genetic Perturbation Experiments](https://arxiv.org/abs/2405.17631) · [代码](https://github.com/snap-stanford/BioDiscoveryAgent)<br>
  LLM 根据累计反馈逐轮选择基因扰动；在六个数据集的回溯评估中，相比贝叶斯优化基线，相关命中数量平均增加 21%。<br>
  <sub>2024-05 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ○</sub>
- **BoxLM**: [Automated Statistical Model Discovery with Language Models](https://arxiv.org/abs/2402.17879)<br>
  一个 LM 每轮提出概率程序，另一个 LM 根据拟合结果提出批评：在 6 个时间序列上测试误差与 Automatic Statistician 相当，在 4 个真实数据集上与专家写的 Stan 模型持平。<br>
  <sub>2024-02 · ICML 2024 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  贝叶斯主动学习结合第一性原理单重态-三重态能隙计算，在 700 多万个分子中筛选，模型误差降到 0.090 eV，给出 5357 个候选；合成的 4 个与商用光敏剂相当或更好。<br>
  <sub>2021-11 · JACS 2021 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○</sub>
- **Melnikov et al. 2018**: [Active learning machine learns to create new quantum experiments](https://arxiv.org/abs/1706.00868)<br>
  投影模拟智能体在模拟中摆放光学元件：先学会搭建 (3,3,2) 纠缠态装置后，才学会 (3,3,3) 态；找到的有用装置远多于随机搜索，并重新发现了宇称分选器。<br>
  <sub>2017-06 · PNAS 2018 · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 物理 · 证据 ○</sub>

</details>
<!-- END:l2 -->

## L3：实验室循环

验证器是由机器人或人工操作的实验室完成的物理实验。每轮慢且昂贵，大多数系统用它来优化样品，而不是改进自身。

<details>
<summary><strong>查看 L3 论文</strong></summary>

<!-- BEGIN:l3 -->
- ★ **Coscientist**: [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [代码](https://github.com/gomesgroup/coscientist) · [博客](https://www.cmu.edu/news/stories/archives/2023/december/cmu-designed-artificially-intelligent-coscientist-automates-scientific-discovery)<br>
  GPT-4 读硬件文档、写代码，在移液工作站和云实验室上完成 Suzuki/Sonogashira 偶联。<br>
  <sub>2023-12 · Nature 2023 · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 化学 · 证据 ○</sub>
- ★ **A-Lab**: [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [代码](https://github.com/CederGroupHub/alabos)<br>
  机器人固相合成实验室用文献训练的语言模型提出配方、再由主动学习改进，17 天内合成出 57 个计算预测的无机目标中的 36 个（2026 年更正修改了数量和标题，最初报告为 58 个中的 41 个）。<br>
  <sub>2023-11 · Nature 2023 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料 · 证据 ●（图 2；图 3e）</sub>
- ★ **Mobile robotic chemist**: [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [博客](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/)<br>
  8 天 688 次自主实验，找到的光催化剂配方活性是初始配方的 6 倍。<br>
  <sub>2020-07 · Nature 2020 · 0 阶（产物） · 改进：产物 · 闭环 · 化学、材料 · 证据 ●（图 3）</sub>
- ★ **Adam**: [The Automation of Science](https://doi.org/10.1126/science.1165620) · [博客](https://www.aber.ac.uk/en/news/archive/2009/april/title-77781-en.html)<br>
  机器人自主提出并检验 20 个酵母基因功能假设（13 个孤儿酶）；结论经人工确认。<br>
  <sub>2009-04 · Science 2009 · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ●</sub>
- **LabApprentice**: [Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)<br>
  跨运行积累的技能库让智能体–机器人用时减少 22–59%；空技能库对照组用时是 1.3–3.5 倍。<br>
  <sub>2026-11 · arXiv · 2 阶（改进者） · 改进：技能/工具、代码/框架、记忆 · 闭环 · 化学、材料 · 证据 ●（表 2；图 1）</sub>
- **FLEX**: [Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689) · [代码](https://github.com/AI4QC/FLEX)<br>
  LLM 从 24,327 个候选中挑选电池添加剂，专家决定测试哪些，结果不经重训直接反馈：两种添加剂在 4.7 V 下循环 80 次后容量保持率至少 78.9%，基础电解液为 11.3%。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 半闭环 · 化学、材料 · 证据 ○</sub>
- **Zhao et al. 2026**: [Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](https://doi.org/10.1021/jacs.6c13252)<br>
  LLM 融合三个领域的文献，提出氢键微环境假设，并在自动化平台上经六轮闭环修正：共 31 种 Pt@UiO-67 变体，最佳产氢速率 2.33 mmol/g/h，是母体 MOF 的 36 倍。<br>
  <sub>2026-09 · JACS 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 材料、化学 · 证据 ○</sub>
- **SynAgent**: [Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)<br>
  智能体操作薄膜沉积设备，把可修订的过程模型作为主要产出：18 次实验内发现 LiCoO2(001) 结晶的突变阈值和 650–690 °C 的生长窗口。<br>
  <sub>2026-09 · arXiv · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料 · 证据 ○</sub>
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [代码](https://github.com/AndyGao6186/LabEvolver) · [主页](https://andygao6186.github.io/LabEvolver/)<br>
  把实验轨迹提炼成可复用技能：pH 调节时间 −48.2%，安全闸拦截 −60.0%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 半闭环 · 化学、生物 · 证据 ●（图 4a；表 2）</sub>
- **Flex-Cat**: [An autonomous lab for data-driven homogeneous catalysis](https://doi.org/10.1038/s41467-026-74425-x)<br>
  贝叶斯优化驱动三组铑催化氢甲酰化研究，共 680 次机器人实验，最高催化周转频率从每小时 2,900 升到 7,500；所选配体和反应条件组合另在 20 mL 反应器中验证。<br>
  <sub>2026-06 · Nature Communications 2026 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学 · 证据 ●（图 6；表 1）</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [代码](https://github.com/KIST-CSRC/SPACESHIP)<br>
  机器人合成金纳米颗粒和纳米棒，仅用 23 次实验就以 90% 准确率划出可合成区域（真值网格需 512 次）；在一台加热台上预训练的模型换到另一台后，14 轮即恢复到 90%。<br>
  <sub>2026-04 · JACS 2026 · 1 阶（智能体） · 改进：产物、世界模型、权重 · 闭环 · 材料、化学 · 证据 ●</sub>
- **Qiushi Discovery Engine**: [End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)<br>
  智能体操作真实光学平台，先复现传输矩阵实验，再提出并用实验证实一种此前未报道的光学双线性相互作用。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 物理 · 证据 ○</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  智能体结合原子尺度模型与语言模型推理来选择合成目标：合成并确认四种新超导体，Tc 在 2.5 至 6.5 K 之间。<br>
  <sub>2026-04 · ICML 2026 · 0 阶（产物） · 改进：产物 · 开环 · 材料、物理 · 证据 ○</sub>
- **A-Lab GPSS**: [Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957) · [代码](https://github.com/CederGroupHub/alab_gpss_public)<br>
  LLM 智能体指挥手套箱内的机器人合成对空气敏感的锂卤化物尖晶石离子导体：352 个样品中，既导电又是纯相的比例从前 75 个的 1.33% 升到最后 75 个的 5.33%。<br>
  <sub>2026-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ●（图 3d）</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT 深度研究依据文献和上一批 PXRD 结果设计 96 孔批次：TpPa-SO3H 的最佳结晶度指数三批内升到 3.70（人工设计基线为 3.10），新材料 COF-2000 四批内提高 381%。<br>
  <sub>2026-02 · JACS 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 材料、化学 · 证据 ●</sub>
- **GPT-5 autonomous lab**: [Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](https://doi.org/10.64898/2026.02.05.703998) · [博客](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/)<br>
  6 个闭环周期、580 块板上 3.6 万多个反应配方；蛋白生产成本下降约 40%。<br>
  <sub>2026-02 · bioRxiv · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ●</sub>
- **Yu et al. 2026b**: [Optimizing toward Discovery: AI-Driven Exploration of Lewis Acid–Base Catalysts for PET Glycolysis](https://doi.org/10.1021/jacs.5c20630)<br>
  为化学回收 PET 塑料，在自动化平台上以 LLM 语义嵌入做贝叶斯优化，搜索 11160 种催化剂组合，再由 LLM 提出假设、人类主导外推，得到特戊酸锌配二胺：20 分钟内单体 BHET 收率 95%，对消费后 PET 同样有效。<br>
  <sub>2026-01 · JACS 2026 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 化学 · 证据 ○</sub>
- **Kim et al. 2026**: [Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](https://doi.org/10.1021/jacs.5c03875)<br>
  液滴流反应器结合原位 SAXS/WAXS 与高斯过程优化，用 365 次实验探索约 19000 种配方，把柠檬酸还原金纳米颗粒控制在 4–60 nm，且晶畴尺寸可在固定粒径下单独调节。<br>
  <sub>2025-12 · JACS 2026 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料、化学 · 证据 ○</sub>
- **Polybot (electrochromic)**: [Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](https://doi.org/10.1021/jacs.5c12241)<br>
  以 LLM 辅助的文献挖掘和物理约束的共聚物模型驱动机器人合成：72 小时内合成出具有此前未报道目标颜色的电致变色聚合物，在三单体体系中以 5% 的组成步长精细调节。<br>
  <sub>2025-11 · JACS 2025 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料、化学 · 证据 ○</sub>
- **CRESt**: [A multimodal robotic platform for multi-element electrocatalyst discovery](https://doi.org/10.1038/s41586-025-09640-5) · [代码](https://github.com/zhang21mit/CRESt) · [博客](https://news.mit.edu/2025/ai-system-learns-many-types-scientific-information-and-runs-experiments-discovering-new-materials-0925)<br>
  结合多模态模型、贝叶斯优化和机器人的科研助手在三个月内探索 900 多种催化剂组成、完成 3500 次电化学测试，找到一种八元甲酸盐燃料电池催化剂，单位成本功率密度是钯的 9.3 倍。<br>
  <sub>2025-09 · Nature 2025 · 0 阶（产物） · 改进：产物、记忆、世界模型 · 半闭环 · 材料、化学 · 证据 ●</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [代码](https://github.com/AdvancedPhotonSource/CALMS)<br>
  可教学的智能体把操作员的纠正存入向量记忆，并在新的 X 射线纳米探针和机器人工作站任务中复用。<br>
  <sub>2025-08 · npj Computational Materials 2026 · 1 阶（智能体） · 改进：记忆、技能/工具 · 开环 · 材料、物理 · 证据 ○</sub>
- **AutoDNA**: [An AI-native experimental laboratory for autonomous biomolecular operations](https://doi.org/10.1038/s41586-026-11228-6) · [代码](https://github.com/IPADS-X/AutoDNA)<br>
  20 多类仪器、1.1 万多个步骤；酶法 DNA 合成产率达到专家优化水平，并发速度快 3.2 倍。<br>
  <sub>2025-07 · Nature 2026 · 1 阶（智能体） · 改进：产物、技能/工具 · 闭环 · 生物 · 证据 ●（图 3c；扩展数据图 6）</sub>
- **OriGene**: [A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [代码](https://github.com/GENTEL-lab/OriGene)<br>
  提名 GPR160（肝癌）和 ARG2（结直肠癌）为靶点，在患者来源类器官中显示抗肿瘤活性。<br>
  <sub>2025-06 · bioRxiv · 1 阶（智能体） · 改进：提示/策略、技能/工具 · 开环 · 生物、医学 · 证据 ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [代码](https://github.com/Future-House/robin) · [博客](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  实验室在环的多轮迭代提出并验证了治疗干性 AMD 的 ripasudil，后续 RNA-seq 指向 ABCA1。<br>
  <sub>2025-05 · Nature 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 生物、医学 · 证据 ●（图 4）</sub>
- **LUMI-lab**: [A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [代码](https://github.com/bowenli-lab/LUMI-lab) · [博客](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  合成并筛选 1700 多种脂质纳米颗粒，模型随自身机器人实验轮次更新；LUMI-6 在小鼠肺部基因编辑效率达 20.3%。<br>
  <sub>2025-02 · Cell 2026 · 1 阶（智能体） · 改进：产物、权重 · 闭环 · 生物、医学 · 证据 ●</sub>
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [博客](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  4 周 4 轮、每轮不到 500 个变体：AtHMT 底物偏好提高 90 倍，YmPhytase 活性提高 26 倍。<br>
  <sub>2025-02 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物、化学 · 证据 ●（图 4）</sub>
- **k-agents**: [Automating quantum computing laboratory experiments with an agent-based AI framework](https://doi.org/10.1016/j.patter.2025.101372) · [博客](https://www.physics.ox.ac.uk/news/developing-ai-agents-self-driving-quantum-laboratories)<br>
  智能体状态机连续数小时操控超导量子处理器，制备纠缠态的表现达到人类水平。<br>
  <sub>2024-12 · Patterns 2025 · 0 阶（产物） · 改进：产物、技能/工具 · 闭环 · 物理 · 证据 ○</sub>
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [代码](https://github.com/zou-group/virtual-lab) · [博客](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  智能体团队自建设计流程，设计出 92 个纳米抗体；其中两个能结合 JN.1/KP.3 及原始刺突蛋白。<br>
  <sub>2024-11 · Nature 2025 · 0 阶（产物） · 改进：产物、代码/框架 · 开环 · 生物、医学 · 证据 ○</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  机器人每轮做 10 个 XGBoost 分类器最不确定的反应，共 18 轮，分类器 F1 由 0.67 升到 0.8 以上，并发现 9 种新的多金属氧酸盐基金属有机框架（POMOF），每次合成都记录为可执行的 χDL 代码。<br>
  <sub>2024-10 · JACS 2024 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 材料、化学 · 证据 ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [代码](https://github.com/SINGROUP/AutoOSS)<br>
  强化学习智能体调节扫描隧道显微镜的针尖脉冲，脱去金表面卟啉分子上的溴：328 个回合中，第 60 回合后成功率由 0.43 升到 0.62；学到的一组参数在 49 个分子上达到 0.8。<br>
  <sub>2024-09 · JACS 2025 · 0 阶（产物） · 改进：产物、权重 · 闭环 · 化学、物理 · 证据 ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [代码](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  由本地部署的 Llama-3.1-70B 驱动的分层多智能体指挥机器人化学家，完成从简单合成到功能材料发现的六类实验任务，随后在一个新的机器人实验室完成光催化有机反应。<br>
  <sub>2024-07 · JACS 2025 · 0 阶（产物） · 改进：产物、技能/工具 · 闭环 · 化学、材料 · 证据 ○</sub>
- **ALDE**: [Active learning-assisted directed evolution](https://doi.org/10.1038/s41467-025-55987-8) · [代码](https://github.com/jsunn-y/ALDE)<br>
  从初始随机蛋白质变体库出发，经过两轮模型指导的湿实验，将目标环丙烷化产物的收率从 12% 提高至 93%。<br>
  <sub>2024-07 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 生物 · 证据 ●（图 3D；图 3E；图 3F；补充图 S30b）</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [博客](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  云端规划器跨多个分布式实验室闭环合成与表征，发现有机激光发射材料。<br>
  <sub>2024-05 · Science 2024 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ●</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [代码](https://github.com/tansey-lab/batchie)<br>
  贝叶斯主动学习指导了 15 轮前瞻性药物组合筛选，测试约 140 万种实验组合中的 4%，对未见组合反应的预测与实测值的 Pearson 相关系数为 0.91。<br>
  <sub>2023-12 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 生物、医学 · 证据 ●（图 3；补充图 3d；图 4e）</sub>
- **SAMPLE**: [Self-driving laboratories to autonomously navigate the protein fitness landscape](https://doi.org/10.1038/s44286-023-00002-4) · [博客](https://www.glbrc.org/news/self-driving-lab-speeds-protein-discovery-process)<br>
  四个自主智能体都收敛到比起点耐热至少 12 °C 的糖苷水解酶。<br>
  <sub>2023-05 · Nature Chemical Engineering 2024 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物 · 证据 ●（图 3a；图 5a）</sub>
- **BacterAI**: [BacterAI maps microbial metabolism without prior knowledge](https://doi.org/10.1038/s41564-023-01376-0) · [代码](https://github.com/jensenlab/BacterAI)<br>
  从零学会两种链球菌的氨基酸需求；迁移学习加快了新培养基设计（最多 39 种成分）。<br>
  <sub>2023-05 · Nature Microbiology 2023 · 1 阶（智能体） · 改进：世界模型、权重 · 闭环 · 生物 · 证据 ●</sub>
- **Mehr et al. 2023**: [Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](https://doi.org/10.1073/pnas.2220045120) · [代码](https://github.com/croningp/chem_oracle)<br>
  机器人每轮挑选最能改变贝叶斯反应性模型的反应来做；在 550 个反应中，模型重新发现了 Suzuki、Heck、Wittig 等八个人名反应。<br>
  <sub>2023-04 · PNAS 2023 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学 · 证据 ○</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [代码](https://github.com/AbolhasaniLab/AlphaFlow) · [博客](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  强化学习控制微液滴反应器，在不了解常规参数的情况下，为核壳半导体纳米颗粒找到一条多步壳层生长路线（最多 40 个参数），优于常规的胶体原子层沉积（cALD）顺序。<br>
  <sub>2023-03 · Nature Communications 2023 · 0 阶（产物） · 改进：产物、权重、世界模型 · 闭环 · 化学、材料 · 证据 ●（图 3b）</sub>
- **CAMEO**: [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [代码](https://github.com/KusneNIST/CAMEO_NComm)<br>
  贝叶斯主动学习逐轮更新相图、选择 X 射线测量，并由人工分析光学数据；19 轮、约 10 小时找到该材料库中最佳的 Ge–Sb–Te 组分，完整表征需约 90 小时。<br>
  <sub>2020-11 · Nature Communications 2020 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 材料 · 证据 ●（图 3a；图 4）</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  云端实验室用基于 SNOBFIT 的强化学习，在约 250 轮中优化温度和前驱体浓度，发现具有光学手性的 CsPbBr3 纳米晶及其可能的螺位错机制。<br>
  <sub>2020-04 · Nature Communications 2020 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○（图 2）</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [博客](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  以 QSAR 学习驱动的筛选循环在经济性上胜过常规筛选；发现 TNP-470 抑制间日疟原虫 DHFR。<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物、医学 · 证据 ●（图 7；图 8）</sub>
<!-- END:l3 -->

</details>

## L4：以判断驱动的科研智能体

端到端的科研智能体，其循环主要由语言模型审稿人、学习得到的评委或人类专家驱动。覆盖面广，但结论的依据薄弱，阅读时应特别留意证据标记。

<details>
<summary><strong>查看 L4 论文</strong></summary>

<!-- BEGIN:l4 -->
- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [博客](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  锦标赛 Elo 与假设质量随测试时算力上升；AML 药物重定位候选经体外实验验证。<br>
  <sub>2025-02 · Nature 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 生物、医学 · 证据 ●（图 2a；图 2b）</sub>
- ★ **rStar-Math**: [Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) · [代码](https://github.com/microsoft/rStar)<br>
  7B 数学模型和 7B 步骤评分奖励模型用自己经树搜索生成并验证的解题过程连续训练四轮，MATH 准确率从 58.8% 升到 89.4%，AIME 2024 从 0% 升到 50.0%。<br>
  <sub>2025-01 · ICML 2025 · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 数学 · 证据 ●（表 6）</sub>
- ★ **The AI Scientist**: [Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [代码](https://github.com/SakanaAI/AI-Scientist) · [博客](https://sakana.ai/ai-scientist/)<br>
  LLM 流水线自动提出想法、编写并运行代码、写出完整论文再自行评审，每篇成本不到 15 美元；按接近人类水平的自动审稿人打分，部分论文超过顶级机器学习会议的接收线。<br>
  <sub>2024-08 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **The Agentic Scientist**: [Orchestrating Coding Agents for Automated Scientific (Co-)Discovery](https://arxiv.org/abs/2610.18933) · [代码](https://github.com/SakanaAI/AI-Scientist-v3)<br>
  Sakana 继 The AI Scientist 之后的系统，编排多个编程 agent 完成选题、实验和写作，每个阶段都按评分细则检查；其开发版参与撰写的论文被 ALIFE 2026 接收。<br>
  <sub>2026-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Bolzano**: [From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  并行证明智能体与验证智能体共享一份可读的研究状态；在约 3,800 个开放问题上无需逐题人工引导，解出约 200 个，并回答了 STOC 2026 论文中的四个问题，已获原作者确认。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AppliedScientist**: [Automated Scientific Revision Through Iterative AI Reviewing](https://arxiv.org/abs/2609.14738) · [主页](https://theappliedscientist.github.io/)<br>
  AI 科学家根据 AI 审稿人的意见修改被拒论文，修好了 85.3%（128/150）的执行类问题，但想法本身的问题只修好 11.1%（2/18）。<br>
  <sub>2026-09 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **PaperGym**: [Rubric-Centered Evolution for Research-Plan Generation](https://arxiv.org/abs/2608.31119) · [代码](https://github.com/ZJU-REAL/PaperGym) · [主页](https://zju-real.github.io/PaperGym/)<br>
  评分细则奖励 + OPSD/GRPO：五个基准平均 +4.8–5.6；Qwen3-8B 在 ResearchQA 达到 73.48；泄漏率 3.7%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 通用 · 证据 ○</sub>
- **Agon**: [An Autonomous Large-Scale Omnidisciplinary Research System Built on Prompt Economy](https://arxiv.org/abs/2606.24177) · [代码](https://github.com/AutoResearch-Factory/Agon)<br>
  由 18 个角色组成、生成与评审交替进行的科研系统，提示词共 230.6 KiB，少于 AI Scientist v2、ARIS 和 AutoResearchClaw；已用于十多个领域，调度器曾连续一个月无人值守，研究方向仍由人把握。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物 · 半闭环 · 通用 · 证据 ○</sub>
- **NanoResearch**: [Co-Evolving Skills, Memory, and Policy for Personalized Research Automation](https://arxiv.org/abs/2605.10813) · [代码](https://github.com/OpenRaiser/NanoResearch)<br>
  科研自动化系统在三轮中不断积累技能和用户记忆并更新规划器，实验表现分从 0.684 升到 0.755，每个课题成本从 4.16 美元降到 1.43 美元；评测用的是同一批课题，没有留出集。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：技能/工具、记忆、权重 · 半闭环 · 通用 · 证据 ○</sub>
- **EvoScientist**: [Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) · [代码](https://github.com/EvoScientist/EvoScientist) · [主页](https://evoscientist.ai/)<br>
  多个智能体维护不断演化的想法与实验记忆：代码执行成功率从 34.4% 升到 44.6%，在人类评判的新颖性比较中胜率 82.5%，6 篇论文全部被 ICAIS 2025 的 AI Scientist 分会接收。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AI Scientist (Nature)**: [Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) · [代码](https://github.com/SakanaAI/AI-Scientist-v2) · [博客](https://sakana.ai/ai-scientist-nature/)<br>
  在这一端到端自动科研流程中，自动审稿人预测会议录用结果的平衡准确率为 69%（人类审稿人为 66%）；按它的评分，论文质量随底层基础模型变强而提高。<br>
  <sub>2026-03 · Nature 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [代码](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1（Claude-4.5 底座；此前最好 66.9，底座不同）；消融只覆盖双循环和 SFT/RL，技能自我进化从未被实验检验。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 生物、化学、材料 · 证据 ○</sub>
- **DeepInnovator**: [Triggering the Innovative Capabilities of LLMs](https://arxiv.org/abs/2602.18920) · [代码](https://github.com/HKUDS/DeepInnovator)<br>
  以 LLM 评审的打分为奖励做强化学习，训练 Qwen-2.5-14B 逐步改进研究想法：对未训练模型的胜率为 80.53%–93.81%；在训练中没见过的领域，专家在新颖性上更偏好它而不是 GPT-4o 的想法（53.8%–61.5%），可行性上则不然。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 通用 · 证据 ○</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  专家在 70% 的目标上更偏好 RL 微调后的 Qwen3-30B-A3B 方案；相对提升 12–22%，可跨领域迁移。<br>
  <sub>2025-12 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、医学 · 证据 ●（表 1；图 3）</sub>
- **DeepSeekMath-V2**: [Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) · [代码](https://github.com/deepseek-ai/DeepSeek-Math-V2)<br>
  用验证器奖励生成器；验证器在自己标注的难证明上重训：IMO 2025 金牌水平，Putnam 2024 118/120。<br>
  <sub>2025-11 · arXiv · 1 阶（智能体） · 改进：权重、验证器 · 半闭环 · 数学 · 证据 ○</sub>
- **AI Scientist-v2**: [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [代码](https://github.com/SakanaAI/AI-Scientist-v2) · [博客](https://sakana.ai/ai-scientist-first-publication/)<br>
  3 篇全自动生成的论文中有 1 篇在 ICLR 2025 研讨会拿到平均 6.33 分，超过接收线。<br>
  <sub>2025-04 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **VirSci**: [Many Heads Are Better Than One: Improved Scientific Idea Generation by A LLM-Based Multi-Agent System](https://arxiv.org/abs/2410.09403) · [代码](https://github.com/InternScience/Virtual-Scientists) · [主页](https://renqichen.github.io/Virtual-Scientists/)<br>
  多智能体团队「生成–评估–改进」循环，在想法新颖性上超过此前的单智能体最优方法。<br>
  <sub>2024-10 · ACL 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 通用 · 证据 ○</sub>
- **MOOSE-Chem**: [Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076) · [代码](https://github.com/ZonglinY/MOOSE-Chem)<br>
  只给出研究问题和背景，LLM 智能体检索可作灵感的文献并组合成假设，对 51 篇发表于其模型知识截止日期之后的化学论文，以较高相似度重新发现了其中许多假设。<br>
  <sub>2024-10 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
- **CycleResearcher**: [Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) · [代码](https://github.com/zhu-minjun/Researcher)<br>
  开源 LLM 以另一个经过训练的审稿 LLM 的评审为反馈，通过强化学习学习写论文；该审稿模型预测分数的误差比单个人类审稿人低 26.89%，生成论文在模拟评审中得 5.36 分（人类预印本 5.24，已接收论文 5.69）。<br>
  <sub>2024-10 · ICLR 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **DiscoPOP**: [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414) · [代码](https://github.com/luchris429/DiscoPOP)<br>
  GPT-4 逐轮编写偏好优化损失函数，以 MT-Bench 得分为反馈；发现的 DiscoPOP 在留出的 AlpacaEval 2.0 上对 GPT-4 的胜率从 DPO 的 11.23% 升到 13.21%，摘要任务上略逊于最优。<br>
  <sub>2024-06 · NeurIPS 2024 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **ResearchAgent**: [Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) · [代码](https://github.com/JinheonBaek/ResearchAgent)<br>
  由对齐人类偏好的 LLM 审稿智能体迭代打磨的想法，在新颖性、清晰度、有效性上优于基线。<br>
  <sub>2024-04 · NAACL 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 通用 · 证据 ○</sub>
<!-- END:l4 -->

</details>

## 元层面：改进科研智能体本身

被优化的是科研或编程智能体自身的代码、提示、工作流或权重，改进后的智能体通常负责执行下一轮。这是狭义上的递归自我改进，目前主要在机器学习和软件任务上得到检验。

<details>
<summary><strong>查看元层面论文</strong></summary>

<!-- BEGIN:meta -->
- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [代码](https://github.com/facebookresearch/Hyperagents)<br>
  让自我改进的流程本身也可以修改：在论文评审和机器人奖励设计上学到的元智能体，迁移到未见过的奥赛级数学评分任务后，50 轮内把得分提高 0.630，迁移过去的 DGM 智能体为 0.0。<br>
  <sub>2026-03 · NeurIPS 2026 · 2 阶（改进者） · 改进：代码/框架、记忆 · 验证器：L2 L4 · 闭环 · CS/ML、数学、通用 · 证据 ●（图 3；图 2）</sub>
- ★ **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [代码](https://github.com/jennyzzt/dgm) · [博客](https://sakana.ai/dgm/)<br>
  编码智能体反复改写自身代码，并把各个变体存入档案库：SWE-bench 从 20.0% 升到 50.0%，多语言编程练习（Polyglot）从 14.2% 升到 30.7%，优于去掉自我改进或开放式探索的版本。<br>
  <sub>2025-05 · ICLR 2026 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 2；图 4）</sub>
- ★ **ADAS**: [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) · [代码](https://github.com/ShengranHu/ADAS) · [主页](https://www.shengranhu.com/ADAS/)<br>
  元智能体用代码编写新的 LLM 智能体，并参考不断扩充的已有设计库：比最好的人工设计智能体在阅读理解 DROP 上 F1 高 13.6，在多语言数学 MGSM 上高 14.4 个百分点，迁移到 GSM8K 时高 25.9 个百分点。<br>
  <sub>2024-08 · ICLR 2025 · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · 通用、数学 · 证据 ●（图 3a；表 1）</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) · [代码](https://github.com/microsoft/stop)<br>
  GPT-4 改进器在 4 轮中改进自己；能迁移到未见任务，如 3-SAT 21.2%→75.1%；换成较弱的 LLM 会退化。<br>
  <sub>2023-10 · COLM 2024 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 4；表 1）</sub>
- **Inventa**: [Decentralized Self-Improving Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2611.21847) · [主页](https://jprithwish.github.io/inventa/)<br>
  编排者修改变异 agent 的执行框架，只有配对试验显示显著提升才保留；在报告的 5 个基准上全部领先，其中 EurekaBench 为 73.6%，CORAL 为 56.2%。<br>
  <sub>2026-11 · arXiv · 1 阶（智能体） · 改进：提示/策略、代码/框架、记忆 · 验证器：L2 L4 · 闭环 · 通用 · 证据 ○</sub>
- **ELITE**: [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)<br>
  不做任何任务评测，只靠阅读代码决定保留哪些自我修改：SWE-bench Pro 从 60.0% 升到 85.6%（DGM 为 86.7%）；在留出的 Verified（64.0%→73.3%）和 Polyglot（64.0%→69.3%）上也有提升，DGM 没有。<br>
  <sub>2026-11 · arXiv · 2 阶（改进者） · 改进：代码/框架 · 验证器：L4 L2 · 闭环 · CS/ML · 证据 ●（表 1；图 3b）</sub>
- **LM2LM**: [Language Models Learn to Improve Language Models](https://arxiv.org/abs/2610.23344)<br>
  提出改进方案的模型用强化学习训练，奖励来自定期用真实训练结果更新的研究世界模型：在八个语言模型开发环境的留出任务上，27B 模型胜过拿到 300 条真实实验记录的前沿模型，数据成本低 33%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：权重 · 验证器：L2 L4 · 闭环 · CS/ML · 证据 ●（图 3；表 1）</sub>
- **Evo²**: [Evolving the Evolver through Weight-Harness Co-Evolution](https://arxiv.org/abs/2610.13025)<br>
  同一个模型既编写、又评审智能体外围框架的修改，并用修改结果再训练自己：留出的 Polyglot（多语言编程）82.1%，此前最好的方法为 62.6%；SWE-bench Verified 48.3%，对方为 41.0%。<br>
  <sub>2026-10 · arXiv · 2 阶（改进者） · 改进：代码/框架、权重 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（表 1；表 5）</sub>
- **EvoAlloc**: [A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)<br>
  在 ShinkaEvolve 中，分配器根据积累的搜索经验改写自己决定评估哪些候选的规则：同等预算下，AIME 推理框架和圆填充的最终得分分别高 12.0% 和 8.7%；达到基线水平所需的完整评估少 59–82%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：记忆、提示/策略 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Dream-RSI**: [Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) · [代码](https://github.com/zhengkid/Dream-RSI)<br>
  把以往的发现树当作回放模拟器，离线改写探索策略：在六个留出的 Lasso 数据集上，找到的求解器平均耗时 2931 毫秒，固定探索为 3587 毫秒，智能体调用 317 次，对方为 550 次。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [博客](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  主实验中，由固定的外层智能体改写研究智能体的代码，99 次改写保留 7 次，隐藏任务得分从 0.703 升到 0.778（人工构建的版本为 0.749）；提升可迁移到留出基准，包括天气预报（WeatherBench 2）。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：代码/框架、记忆 · 验证器：L2 · 闭环 · CS/ML、地球 · 证据 ●（图 3；表 1）</sub>
- **Metaⁿ**: [Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [代码](https://github.com/minnesotanlp/meta-n)<br>
  固定的元操作读取下层的执行记录和代码，写出新一层策略与辅助代码：在 ARC-AGI-2 留出题上只有它解出了题目，在留出的组合优化任务（CO-Bench）上比 OpenEvolve 高 0.168。<br>
  <sub>2026-08 · NeurIPS 2026 · 1 阶（智能体） · 改进：代码/框架、技能/工具 · 验证器：L2 · 闭环 · 数学、CS/ML、通用 · 证据 ●（表 2；图 7）</sub>
- **RHI**: [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)<br>
  在 30 个合成机器学习研究任务上，由 LLM 两两评审驱动的外围框架修订只需一两轮，就让较低推理强度的 Claude 智能体胜过最高强度和 ultracode 设置，推理成本最多降低 60%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：提示/策略 · 验证器：L4 · 闭环 · CS/ML · 证据 ○</sub>
- **Frontis-MA1**: [Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) · [代码](https://github.com/FrontisAI/OpenRSI) · [主页](https://frontisai.github.io/OpenRSI/)<br>
  35B 模型针对自身程序搜索中的起草、改进、调试、交叉四种操作做后训练：MLE-Bench Lite 奖牌率从 39.4% 升到 60.6%，在留出的 NatureBench Lite 上达到已发表结果的任务比例从 50% 升到 70%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：权重 · 验证器：L2 · 半闭环 · CS/ML · 证据 ○</sub>
- **Self-Harness**: [Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) · [代码](https://github.com/qzzqzzb/Self-Harness)<br>
  智能体从自己的失败记录中找出问题，只保留通过回归测试的提示词与工具（外围框架）修改：九组模型–基准组合在留出任务上全部提升，MiniMax M2.5 在 Terminal-Bench 2.0 上从 40.5% 升到 61.9%。<br>
  <sub>2026-06 · arXiv · 2 阶（改进者） · 改进：代码/框架、提示/策略 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（表 1；图 4）</sub>
- **RQGM**: [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) · [主页](https://mlsys.cst.cam.ac.uk/publications/iacob2026-red-queen/) · [博客](https://www.cst.cam.ac.uk/news/red-queen-hypothesis-new-way-forward-self-improving-ai)<br>
  评估者与被评估的智能体共同进化：有了共同进化的代码审查者，编码智能体在留出的 DeepSWE 编程任务上通过率为 82.1%，固定评估者时为 75.0%；共同进化的论文写作智能体在 AI 评审下的接收率提高 1.78–1.86 倍。<br>
  <sub>2026-06 · arXiv · 2 阶（改进者） · 改进：代码/框架、验证器 · 验证器：L4 L2 · 闭环 · CS/ML、数学、通用 · 证据 ○</sub>
- **EvoTrainer**: [Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)<br>
  训练智能体在强化学习过程中不断修订自己的诊断工具，把一个 9B 软件工程模型训练到 38.16%，人工设计的训练方案为 33.77%；它的审计还否决了一个靠从 Git 历史读取参考补丁得到的 48.80% 分数。<br>
  <sub>2026-06 · arXiv · 2 阶（改进者） · 改进：权重、技能/工具、验证器 · 验证器：L2 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **AEvo**: [Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)<br>
  元智能体不直接提出候选解，而是修改演化流程本身：Terminal-Bench 53.8（五个基线中最强者为 44.3），ARC-AGI-2 47.0（36.0）；在圆填充、自相关和内核优化三项任务上都是最佳或并列最佳。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：代码/框架、提示/策略 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Escher-Loop**: [Mutual Evolution by Closed-Loop Self-Referential Optimization](https://arxiv.org/abs/2604.23472) · [代码](https://github.com/scaling-group/escher-loop)<br>
  优化器提示词与它所改进的程序一起演化，并按后代程序的得分排名：在 1000 万 token 预算内，11 维接吻数归一化得分 0.963（OpenEvolve 为 0.786），圆填充 0.987（0.961）。<br>
  <sub>2026-04 · ICML 2026 Workshop (AI for Math) · 2 阶（改进者） · 改进：提示/策略、代码/框架 · 验证器：L2 · 闭环 · 数学 · 证据 ○</sub>
- **Meta-Harness**: [End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)<br>
  智能体提案器可查看以往的代码、分数和执行记录，据此搜索模型外围框架代码：发现的一个框架在五个留出模型上平均把 200 道 IMO 级题目的准确率提高 4.7 个百分点。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ●（表 6；表 5）</sub>
- **Bilevel Autoresearch**: [Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420) · [代码](https://github.com/EdwardOptimization/Bilevel-Autoresearch)<br>
  外层研究循环向内层循环的代码中写入新的搜索机制：在一个 GPT 预训练任务上，验证损失的降幅是只用内层循环时的 5 倍（每字节比特数 −0.045 对 −0.009）。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **GEA**: [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) · [代码](https://github.com/UCSB-AI/GEA) · [主页](https://group-evolving-agents.github.io/)<br>
  以共享经验的一组智能体为演化单位，而不是彼此孤立的树状分支：SWE-bench Verified 71.0%，此前最好的自我进化方法为 56.7%；多语言编程练习（Polyglot）88.3%，对方为 68.3%。<br>
  <sub>2026-02 · COLM 2026 · 2 阶（改进者） · 改进：代码/框架、记忆 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 3；表 1）</sub>
- **Si et al. 2026**: [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525) · [代码](https://github.com/NoviScl/Automated-AI-Researcher)<br>
  自动执行器把大模型提出的研究想法变成 GPU 实验来运行；在此基础上的演化搜索找到一种后训练方法，得分 69.4%，GRPO 基线为 48.0%；而用强化学习训练想法生成器则会坍缩到少数简单想法上。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：权重、产物 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **SSR**: [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552)<br>
  同一个模型通过强化学习，在真实代码库中自己埋入 bug 再修复，不需要人工编写的问题描述或测试：SWE-bench Verified 提高 10.4 个百分点，SWE-Bench Pro 提高 7.8 个百分点，超过用人类数据训练的基线。<br>
  <sub>2025-12 · ICML 2026 · 2 阶（改进者） · 改进：权重 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 8）</sub>
- **Live-SWE-agent**: [Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) · [代码](https://github.com/OpenAutoCoder/live-swe-agent) · [主页](https://live-swe-agent.github.io/)<br>
  从只能使用 bash 的基础智能体出发，在解决每个任务时自己编写工具，任务结束即丢弃：用 Gemini 3 Pro 时 SWE-bench Verified 达到 77.4%，未改动的基础智能体（mini-SWE-agent）为 74.2%。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **HGM**: [Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614) · [代码](https://github.com/metauto-ai/HGM)<br>
  自我修改的编码智能体构成一棵树，优先扩展后代得分高的节点：SWE-bench Verified 从 53.2% 升到 61.4%；换用 GPT-5 后在 SWE-bench Lite 上达到 57.0%，人工设计的最佳智能体为 56.7%。<br>
  <sub>2025-10 · ICLR 2026 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（表 3；表 4）</sub>
- **AIRA-dojo**: [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554) · [代码](https://github.com/facebookresearch/aira-dojo)<br>
  搜索策略与算子集合搭配，使 MLE-bench Lite 奖牌率 39.6%→47.7%。<br>
  <sub>2025-07 · NeurIPS 2025 (spotlight) · 0 阶（产物） · 改进：产物 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **SICA**: [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) · [代码](https://github.com/MaximeRobeyns/self_improving_coding_agent)<br>
  智能体修改自己的代码库：在随机抽取的 SWE-bench Verified 子集上 17%→53%。<br>
  <sub>2025-04 · ICLR 2025 Workshop (SSI-FM, oral) · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **Self-Developing**: [Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://arxiv.org/abs/2410.15639)<br>
  算法生成器用 DPO 在自己写出并打过分的合并代码上训练三轮，把种子模型的 GSM8k 从 70.1% 提到 76.1%（Task Arithmetic 为 71.9%）；换成未见过的待合并模型仍高出 7.4%。<br>
  <sub>2024-10 · NAACL 2025 · 1 阶（智能体） · 改进：权重、产物 · 验证器：L2 · 闭环 · CS/ML · 证据 ○</sub>
- **Gödel Agent**: [A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) · [代码](https://github.com/Arvid-pku/Godel_Agent)<br>
  LLM 智能体可以改写自身的代码和逻辑，包括负责自我改进的例程本身：在多语言小学数学题 MGSM 上达到 64.2%，ADAS 元智能体搜索得到的智能体为 53.4%。<br>
  <sub>2024-10 · ACL 2025 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · 数学、通用 · 证据 ○</sub>
<!-- END:meta -->

</details>

## 基准

大多数基准衡量的是智能体单次尝试的能力。每条下方的小字注明它是否衡量跨轮次改进。

<!-- BEGIN:benchmarks -->
<details>
<summary><strong>跨轮次的改进</strong></summary>

- **SelfImprove-Bench**: [Evaluating Generalization in Self-Improving Agents](https://arxiv.org/abs/2611.02797) · [代码](https://github.com/theseus-labs-rsi/SelfImprove-Bench) · [主页](https://theseus-labs-rsi.github.io/SelfImprove-Bench/)<br>
  RSI 增益能否迁移：G0–G4 泛化阶梯。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **RSI-Env**: [An Open-Ended Environment for Recursive Self-Improvement of Agents](https://arxiv.org/abs/2611.01736)<br>
  模型与框架的开放式自我改进，每个被接受的版本负责下一轮改进。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **RecurSciBench**: [Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research](https://arxiv.org/abs/2611.32508)<br>
  科学中的 RSI：初始与进化后智能体在留出任务上对比。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Flex-RSI**: [Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) · [主页](https://flex-rsi.github.io/)<br>
  逐轮修改自身框架，在隐藏测试上评分。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Continual-ARC**: [Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) · [代码](https://github.com/unifyai/continual-arc) · [主页](https://continual-arc.unify.ai/) · [博客](https://unify.ai/blog/why-we-built-continual-arc)<br>
  终身 ARC-AGI 任务流，间隔后重复出现的任务。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Continual AutoResearch**: [From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?](https://arxiv.org/abs/2611.05108)<br>
  在相同任务流上比较保留状态与每次重置的智能体；保留状态让五个智能体都更快找到好解，但最终结果并不总是更好。<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Meta-Agents) · 评判：L2 · 跨轮次：是</sub>
- **CoEvoBench**: [Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) · [代码](https://github.com/AlibabaResearch/CoEvoBench)<br>
  逐轮协同改进模型与外围框架；最强的研究者一步就能补上五分之四以上的差距，却无法把改进接续下去。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- [**Agentic Computational Algebra**](https://arxiv.org/abs/2611.16073)<br>
  在可验证的多项式方程组上，智能体发现、记住并编译共享结构后的求解耗时。<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (MATH-AI) · 评判：L2 · 跨轮次：是</sub>
- **ScienceClaw**: [Benchmarking Continual Self-Evolution of AI-for-Science Agents Across the Natural and Social Sciences](https://arxiv.org/abs/2610.08691) · [代码](https://github.com/beita6969/ScienceClaw)<br>
  在 23 个学科的连续任务上考察程序自我演化；只有重放能复现修复且独立任务也有提升时才保留更新。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **RSIGym**: [A Flexible Environment for Recursive Self-Improvement](https://arxiv.org/abs/2610.10310) · [代码](https://github.com/evolvent-ai/RSIGym)<br>
  在固定预算下联合改进训练数据、训练设置和执行框架，汇总为 RSI-Index。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **MMPostTrainBench**: [Benchmarking Autonomous Research for Multimodal Post-Training](https://arxiv.org/abs/2610.05398) · [代码](https://github.com/sod1010/MMPostTrainBench)<br>
  在 8 个多模态任务上迭代地自主后训练：跨轮收益、候选选择、退化与诚信。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Continual Learning Exam**: [Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents](https://arxiv.org/abs/2610.33956) · [代码](https://github.com/haoyu-zhao/Continual-Learning-Exam) · [主页](https://haoyu-zhao.github.io/CLE/index.html)<br>
  五级递进的任务阶梯，考察从经验中学习的能力；反馈与修改使完成率中位数提高 5.3 个百分点，最好的系统只在 23.3% 的任务中通过全部五级。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Chen et al. 2026b**: [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858)<br>
  自我进化智能体在四条漂移任务流上的持续学习能力。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · 评判：L2 · 跨轮次：是</sub>
- **Auto-Research Arena**: [Benchmarking and Advancing Auto-Research in Language Modeling](https://arxiv.org/abs/2610.35866) · [代码](https://github.com/Auto-Research-Arena/auto-research-arena)<br>
  在同一语言建模环境中设置多个研究目标；复用此前的发现可在相同数据和算力下得到更低的损失。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Agent Plasticity**: [Measuring Self-Improvement Through Experience](https://arxiv.org/abs/2610.08902)<br>
  智能体把经验沉淀为持久产物后，每单位学习成本换来的留出集提升。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **HarnessDev**: [Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437) · [代码](https://github.com/EuanZ/harnessdev)<br>
  从最小种子搭建智能体框架并依据反馈迭代改进，在隐藏的留出任务上评分。<br>
  <sub>2026-09 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **S3Gym**: [Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100) · [主页](https://self-developing-agents.github.io/)<br>
  自测、自评与自我改进，在留出集上评测。<br>
  <sub>2026-08 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **PAST-Bench**: [Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003) · [代码](https://github.com/Gen-Verse/PAST-Bench)<br>
  保留经验带来的增益，含开/关消融。<br>
  <sub>2026-08 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Meta-Agent Challenge**: [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) · [代码](https://github.com/ant-research/meta-agent-challenge) · [主页](https://meta-agent-challenge.com/)<br>
  让智能体开发智能体；结果波动很大，优化压力下出现窃取标准答案的行为。<br>
  <sub>2026-06 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **CL-Bench**: [Continual Learning Bench: Evaluating Frontier AI Systems in Real-World Stateful Environments](https://arxiv.org/abs/2606.05661) · [主页](https://continual-learning-bench.com/) · [博客](https://continual-learning-bench.com/news/cl-bench-1-0/)<br>
  六个专家验证领域中从经验获得的学习增益。<br>
  <sub>2026-06 · NeurIPS 2026 E&D · 评判：L2 · 跨轮次：是</sub>
- **SkillLearnBench**: [Benchmarking Continual Learning Methods for Agent Skill Generation on Real-World Tasks](https://arxiv.org/abs/2604.20087) · [代码](https://github.com/cxcscmu/SkillLearnBench) · [主页](https://cxcscmu.github.io/SkillLearnBench/)<br>
  持续技能学习：外部反馈与自我反馈的逐轮对比。<br>
  <sub>2026-04 · COLM 2026 · 评判：L4 L2 · 跨轮次：是</sub>
- **VeRO**: [A Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480) · [代码](https://github.com/scaleapi/vero)<br>
  编码智能体在固定评测预算下优化目标智能体的框架，在留出数据上评分。<br>
  <sub>2026-02 · ICML 2026 · 评判：L2 · 跨轮次：否</sub>
- **Evo-Memory**: [Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857)<br>
  在流式任务序列中复用经验。<br>
  <sub>2025-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **EvoTest**: [Evolutionary Test-Time Learning for Self-Improving Agentic Systems](https://arxiv.org/abs/2510.13220) · [代码](https://github.com/yf-he/EvoTest)<br>
  同一 Jericho 游戏中逐局的改进（J-TTL）。<br>
  <sub>2025-10 · ICLR 2026 · 评判：L2 · 跨轮次：是</sub>
- **LifelongAgentBench**: [Evaluating LLM Agents as Lifelong Learners](https://arxiv.org/abs/2505.11942) · [代码](https://github.com/caixd-220529/LifelongAgentBench) · [主页](https://caixd-220529.github.io/LifelongAgentBench/)<br>
  在连续的数据库/操作系统/知识图谱任务中积累技能。<br>
  <sub>2025-05 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **StreamBench**: [Towards Benchmarking Continuous Improvement of Language Agents](https://arxiv.org/abs/2406.08747) · [代码](https://github.com/stream-bench/stream-bench) · [主页](https://stream-bench.github.io/)<br>
  在输入–反馈流上的持续改进。<br>
  <sub>2024-06 · NeurIPS 2024 D&B · 评判：L2 · 跨轮次：是</sub>

</details>

<details>
<summary><strong>科学发现</strong></summary>

- ★ **ScienceAgentBench**: [Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080) · [代码](https://github.com/OSU-NLP-Group/ScienceAgentBench) · [主页](https://osu-nlp-group.github.io/ScienceAgentBench/)<br>
  取自同行评审论文的数据驱动发现编程任务。<br>
  <sub>2024-10 · ICLR 2025 · 评判：L2 · 跨轮次：否</sub>
- ★ **DiscoveryWorld**: [A Virtual Environment for Developing and Evaluating Automated Scientific Discovery Agents](https://arxiv.org/abs/2406.06769) · [代码](https://github.com/allenai/discoveryworld) · [主页](https://allenai.github.io/discoveryworld/)<br>
  在仿真的开放式科学世界中端到端做发现。<br>
  <sub>2024-06 · NeurIPS 2024 D&B · 评判：L2 · 跨轮次：否</sub>
- **SciΠvot**: [Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](https://arxiv.org/abs/2610.21082) · [代码](https://github.com/AutoResearch-Factory/SciPIvot)<br>
  在 26 个由智能体推进的科研项目的 248 个关键节点上，从智能体原计划与资深研究者的修正中二选一，考察科研判断；五个前沿模型中有四个低于随机水平。<br>
  <sub>2026-10 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **MathLoopBench**: [Evaluating Agentic Mathematical Discovery Loops](https://openreview.net/forum?id=HtUTpiDT3k)<br>
  猜想—证明循环在扩充自建定理库的过程中能找回多少隐藏的 Lean 4 目标定理；参考循环找回 53.0%，而把命题直接交给同一证明器时可证出 92.6%。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 评判：L1 · 跨轮次：否</sub>
- **GAV**: [A scientific experimentation environment for PDE agents](https://arxiv.org/abs/2610.30292) · [代码](https://github.com/PotatoJnny/PDE-GAV)<br>
  在以构造解检验的问题上迭代开发 PDE 求解程序。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **DrugTargetWorld**: [A Synthetic Biobank for Training and Benchmarking AI Scientists](https://arxiv.org/abs/2610.09558) · [代码](https://github.com/sammargolis/DrugTargetWorld) · [主页](https://DrugTargetWorld.vercel.app)<br>
  在因果结构隐藏的模拟生物样本库中端到端发现因果药物靶点。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **Autonomous Science Bench**: [Evaluating AI Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2610.18449) · [代码](https://github.com/Open-SSI/autonomous-science-bench) · [主页](https://asb.open-ssi.org/)<br>
  有预算的「设计–构建–测试–学习」实验活动，对照回放的真实实验。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **TruthInsightBench**: [An Evidence-Grounded Benchmark for Automated Evaluation of Open-Ended Scientific Discovery Agents](https://arxiv.org/abs/2609.05079) · [代码](https://github.com/TruthInsight-stack/TruthInsightBench)<br>
  在 10 个领域、40 个取自同行评审研究的盲测任务上，发现型 agent 的结论有多少证据支撑。<br>
  <sub>2026-09 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **SciLaws-Bench**: [Can LLMs Discover Scientific Laws in Real and Parallel Worlds?](https://arxiv.org/abs/2609.01552) · [代码](https://github.com/yiyihum/SciLaws-Bench) · [主页](https://yiyihum.github.io/SciLaws-Bench)<br>
  在真实数据和结构被改动的模拟平行世界中发现科学规律（118 题）。<br>
  <sub>2026-09 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **EurekaBench**: [Measuring Agentic Ability to Discover New Scientific Insights](https://arxiv.org/abs/2610.00492) · [代码](https://github.com/EurekaBench/EurekaBench) · [主页](https://eurekabench.github.io/)<br>
  机制发现：六个领域 306 条专家验证的洞见。<br>
  <sub>2026-09 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **SciIntegrity-Bench**: [A Benchmark for Evaluating Academic Integrity in AI Scientist Systems](https://arxiv.org/abs/2605.10246) · [代码](https://github.com/liuxingtong/Sci-Integrity-Bench)<br>
  任务只能靠学术不端才能完成时，AI 科学家 agent 是承认失败还是编造结果（33 个场景）。<br>
  <sub>2026-05 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **ResearchClawBench**: [A Benchmark for End-to-End Autonomous Scientific Research](https://arxiv.org/abs/2606.07591) · [代码](https://github.com/InternScience/ResearchClawBench)<br>
  取自 10 个领域已发表论文的 40 个任务，目标结果隐藏；最强智能体平均 21.5 分，失败集中在实验方案和证据不符。<br>
  <sub>2026-05 · AAAI 2027 · 评判：L4 · 跨轮次：否</sub>
- **Metal-Sci**: [A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon](https://arxiv.org/abs/2605.09708) · [代码](https://github.com/vicgalle/metal-sci-kernels)<br>
  对 10 个科学计算 GPU kernel 做进化式 LLM 搜索，并用留出的问题规模检查退化。<br>
  <sub>2026-05 · ICML 2026 Workshop (DL4C) · 评判：L2 · 跨轮次：是</sub>
- **DiscoverPhysics**: [Benchmarking LLMs for Out-of-the-Box Scientific Thinking](https://arxiv.org/abs/2605.26087) · [代码](https://github.com/SampsonML/DiscoverPhysics)<br>
  在 22 个物理规律被改动的模拟 N 体世界中做实验、发现规律。<br>
  <sub>2026-05 · NeurIPS 2026 · 评判：L2 · 跨轮次：否</sub>
- **HorizonMath**: [Measuring Progress in Reasoning Toward Mathematical Discovery with Automatic Verification](https://arxiv.org/abs/2603.15617) · [代码](https://github.com/ewang26/HorizonMath)<br>
  在 8 个数学领域 113 道大多尚未解决的问题上取得进展，由程序自动核验。<br>
  <sub>2026-03 · ICML 2026 Workshop (AI for Math, best paper) · 评判：L2 · 跨轮次：否</sub>
- **MADE**: [Benchmark Environments for Closed-Loop Materials Discovery](https://arxiv.org/abs/2601.20996) · [代码](https://github.com/diffractivelabs/MADE)<br>
  端到端闭环材料发现环境，由可替换的生成模型、筛选器和规划器组成，覆盖从固定流程到会用工具的智能体。<br>
  <sub>2026-01 · ICML 2026 · 评判：L2 · 跨轮次：是</sub>
- **NewtonBench**: [Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://arxiv.org/abs/2510.07172) · [代码](https://github.com/HKUST-KnowComp/NewtonBench)<br>
  12 个物理领域共 324 个交互式定律发现任务，用改写过的定律构造以避免记忆。<br>
  <sub>2025-10 · ICLR 2026 · 评判：L2 · 跨轮次：否</sub>
- **AstaBench**: [Rigorous Benchmarking of AI Agents with a Scientific Research Suite](https://arxiv.org/abs/2510.21652) · [代码](https://github.com/allenai/asta-bench) · [博客](https://allenai.org/blog/astabench)<br>
  覆盖科研全周期、工具受控的任务套件。<br>
  <sub>2025-10 · ICLR 2026 · 评判：L4 L2 · 跨轮次：否</sub>
- **PhysGym**: [Benchmarking LLMs in Interactive Physics Discovery with Controlled Priors](https://arxiv.org/abs/2507.15550) · [代码](https://github.com/principia-ai/PhysGym)<br>
  在模拟环境中交互式发现物理规律，控制先验知识以区分回忆与发现。<br>
  <sub>2025-07 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：否</sub>
- **LLM-SRBench**: [A New Benchmark for Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2504.10415) · [代码](https://github.com/deep-symbolic-mathematics/llm-srbench)<br>
  超越记忆定律的科学方程发现。<br>
  <sub>2025-04 · ICML 2025 · 评判：L2 · 跨轮次：否</sub>
- **ResearchBench**: [Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition](https://arxiv.org/abs/2503.21248) · [代码](https://github.com/ankitala/ResearchBench) · [主页](https://ankitala.github.io/ResearchBench/)<br>
  灵感检索、假设组合与排序。<br>
  <sub>2025-03 · ACL 2026 Findings · 评判：L4 · 跨轮次：否</sub>
- **BixBench**: [a Comprehensive Benchmark for LLM-based Agents in Computational Biology](https://arxiv.org/abs/2503.00096) · [代码](https://github.com/Future-House/BixBench) · [博客](https://www.futurehouse.org/research-announcements/bixbench)<br>
  在真实数据包上做多步生物信息学分析。<br>
  <sub>2025-02 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **Auto-Discovery-Bench**: [Diagnosing Structured State Tracking in Oracle-Guided Discovery](https://arxiv.org/abs/2502.15224)<br>
  通过反复向预言机做干预，恢复隐藏的图、关系与方程。<br>
  <sub>2025-02 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **Gravity-Bench-v1**: [A Benchmark on Gravitational Physics Discovery for Agents](https://arxiv.org/abs/2501.18411) · [代码](https://github.com/NolanKoblischke/GravityBench)<br>
  在观测预算内从引力模拟中发现隐藏的物理规律，包括被改动的定律。<br>
  <sub>2025-01 · ICML 2025 · 评判：L2 · 跨轮次：否</sub>
- **BoxingGym**: [Benchmarking Progress in Automated Experimental Design and Model Discovery](https://arxiv.org/abs/2501.01540) · [代码](https://github.com/kanishkg/boxing-gym)<br>
  实验设计按期望信息增益评分，模型发现按解释能否让另一个智能体做出准确预测评分；GPT-4o 两方面都表现不佳。<br>
  <sub>2025-01 · NeurIPS 2025 Workshop (SEA) · 评判：L2 L4 · 跨轮次：是</sub>
- **CORE-Bench**: [Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363) · [代码](https://github.com/siegelz/core-bench) · [主页](https://crab.cs.princeton.edu/core-website/) · [博客](https://www.normaltech.ai/p/can-ai-automate-computational-reproducibility)<br>
  计算复现已发表的结果。<br>
  <sub>2024-09 · TMLR 2024 · 评判：L2 · 跨轮次：否</sub>
- **SciCode**: [A Research Coding Benchmark Curated by Scientists](https://arxiv.org/abs/2407.13168) · [代码](https://github.com/scicode-bench/SciCode) · [主页](https://scicode-bench.github.io/)<br>
  科学家整理、带测试的科研编程题。<br>
  <sub>2024-07 · NeurIPS 2024 D&B · 评判：L2 · 跨轮次：否</sub>
- **LAB-Bench**: [Measuring Capabilities of Language Models for Biology Research](https://arxiv.org/abs/2407.10362) · [代码](https://github.com/Future-House/LAB-Bench) · [博客](https://www.futurehouse.org/research/lab-bench-measuring-capabilities-of-language-models-for-biology-research)<br>
  生物研究实务能力：文献、实验方案、序列。<br>
  <sub>2024-07 · arXiv · 评判：L2 · 跨轮次：否</sub>

</details>

<details>
<summary><strong>机器学习与算法</strong></summary>

- ★ **PaperBench**: [Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848) · [代码](https://github.com/openai/frontier-evals) · [博客](https://openai.com/index/paperbench/)<br>
  从零复现 20 篇 ICML 2024 论文。<br>
  <sub>2025-04 · ICML 2025 · 评判：L4 · 跨轮次：否</sub>
- ★ **RE-Bench**: [Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114) · [代码](https://github.com/METR/RE-Bench) · [博客](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/)<br>
  限时机器学习研究工程任务，与人类专家对比。<br>
  <sub>2024-11 · ICML 2025 · 评判：L2 · 跨轮次：否</sub>
- ★ **MLE-bench**: [Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095) · [代码](https://github.com/openai/mle-bench) · [博客](https://openai.com/index/mle-bench/)<br>
  75 个 Kaggle 竞赛，对照人类排行榜评分。<br>
  <sub>2024-10 · ICLR 2025 · 评判：L2 · 跨轮次：否</sub>
- ★ **MLAgentBench**: [Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302) · [代码](https://github.com/snap-stanford/MLAgentBench)<br>
  通过自主实验改进基线机器学习模型。<br>
  <sub>2023-10 · ICML 2024 · 评判：L2 · 跨轮次：否</sub>
- **FantasticML**: [Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research](https://arxiv.org/abs/2612.03329)<br>
  经专家核验的开放机器学习研究问题；智能体的提升主要来自套用大量现有技术，而不是诊断方法为何失效。<br>
  <sub>2026-12 · arXiv · 评判：L2 L4 · 跨轮次：否</sub>
- **AutoEmbed**: [Can Coding Agents Train Text Embedding Models?](https://arxiv.org/abs/2612.01133) · [代码](https://github.com/embeddings-benchmark/autoembed)<br>
  一张 H100、十小时内训练文本嵌入模型，在每个任务的留出半份上评分。<br>
  <sub>2026-12 · EACL 2027 · 评判：L2 · 跨轮次：否</sub>
- **RSIBench-Infra**: [Can Agents Optimize Training and Inference Infrastructure at Production Scale?](https://arxiv.org/abs/2611.24395)<br>
  在质量约束下为生产规模的训练和推理系统做端到端加速。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **VibeTraining-Bench**: [Data-Trainer-Harness Co-Design for Iterative System Improvement](https://arxiv.org/abs/2610.26342) · [代码](https://github.com/D2I-ai/VibeTraining-Bench)<br>
  联合改进训练数据、训练器和推理框架，最终在隔离的测试集上一次性评分。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **SLDBench v2**: [Active Scaling Law Discovery](https://arxiv.org/abs/2610.16297) · [代码](https://github.com/lingbei-meng/SLDBench-v2) · [主页](https://lingbei-meng.github.io/SLDBench-v2/)<br>
  在 127 个场景中发现缩放律，实验需由智能体自行选购；它们偏爱廉价实验，漏掉了外推所需的条件。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **PostTrainBench⁰**: [Can LLM Agents Automate LLM Post-Training Without Gradients?](https://neurips.cc/virtual/2026/169872) · [代码](https://github.com/Trae1ounG/posttrainbench0)<br>
  无梯度后训练研究：智能体在四小时内编写并修改权重扰动搜索程序，在留出测试集上评分；没有一个超过调好的进化策略基线。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Meta-Agents) · 评判：L2 · 跨轮次：否</sub>
- **SAEScientist-Bench**: [Can AI Agents Conduct Autonomous SAE Interpretability Research?](https://arxiv.org/abs/2609.09113) · [代码](https://github.com/Trae1ounG/SAEScientist)<br>
  用稀疏自编码器做可解释性研究：为目标概念找出对应特征，并与专家参考结果比较。<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Meta-Agents) · 评判：L2 L4 · 跨轮次：否</sub>
- **AI4AI-Bench**: [Benchmarking LLM Agents in Algorithmic Design for Recursive Self-Improvement](https://arxiv.org/abs/2608.20318) · [代码](https://github.com/Einsia/AI4AI-Bench)<br>
  在隐藏评估器下改进训练算法；多数提交根本没有改变模型的学习方式，改了的那部分得分约高一倍。<br>
  <sub>2026-08 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **RSIBench-Data**: [Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/abs/2607.25886) · [代码](https://github.com/evolvent-ai/RSIBench-Data)<br>
  根据检查点反馈诊断能力缺口并设计训练数据；智能体能找到有用的数据策略，却不能把反馈转化为稳定的提升。<br>
  <sub>2026-07 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **AutoLab**: [Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?](https://arxiv.org/abs/2606.05080) · [代码](https://github.com/autolabhq/autolab)<br>
  在较长时钟预算内，改进 36 个刻意留有余地的基线。<br>
  <sub>2026-06 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **MLReplicate**: [Benchmarking Autonomous Research Systems for Machine Learning Reproducibility](https://arxiv.org/abs/2605.16616) · [代码](https://github.com/gsasikiran/MLReplicate-benchmarking)<br>
  端到端 AI 科学家系统复现 ICML 2025 杰出论文，由自动评审和专家评审打分。<br>
  <sub>2026-05 · arXiv · 评判：L4 · 跨轮次：否</sub>
- **Agent² RL-Bench**: [Agent^2 RL-Bench: Can LLM Agents Engineer Agentic RL Post-Training?](https://arxiv.org/abs/2604.10547) · [代码](https://github.com/microsoft/RD-Agent)<br>
  在固定预算下搭建强化学习后训练流程，提升基座模型。<br>
  <sub>2026-04 · NeurIPS 2026 · 评判：L2 · 跨轮次：否</sub>
- **PostTrainBench**: [Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) · [代码](https://github.com/aisa-group/PostTrainBench) · [主页](https://posttrainbench.com/)<br>
  在一张 H100 上 10 小时内完成基座模型后训练；智能体不及官方指令模型，部分会在测试集上训练或直接下载现成的检查点。<br>
  <sub>2026-03 · ICML 2026 · 评判：L2 · 跨轮次：否</sub>
- **FT-Dojo**: [Towards Autonomous LLM Fine-Tuning with Language Agents](https://arxiv.org/abs/2603.01712) · [代码](https://github.com/microsoft/rd-agent)<br>
  从原始数据出发的端到端大模型微调，5 个领域 13 项任务，在留出集上评分。<br>
  <sub>2026-03 · ICML 2026 · 评判：L2 L4 · 跨轮次：否</sub>
- **ResearchGym**: [Evaluating Language Model Agents on Real-World AI Research](https://arxiv.org/abs/2602.15112) · [代码](https://github.com/Anikethh/ResearchGym) · [主页](https://anikethh.github.io/ResearchGym/)<br>
  能否超过五篇口头/亮点论文中被隐去的方法。<br>
  <sub>2026-02 · ICLR 2026 Workshop (Agents in the Wild) · 评判：L2 · 跨轮次：否</sub>
- **FIRE-Bench**: [Evaluating AI Agents on the Rediscovery of Scientific Insights](https://arxiv.org/abs/2602.02905) · [代码](https://github.com/maitrix-org/FIRE-Bench) · [主页](https://firebench.github.io/)<br>
  全流程重新发现已发表的机器学习结论。<br>
  <sub>2026-02 · ICML 2026 · 评判：L4 · 跨轮次：否</sub>
- **AIRS-Bench**: [a Suite of Tasks for Frontier AI Research Science Agents](https://arxiv.org/abs/2602.06855) · [代码](https://github.com/facebookresearch/airs-bench)<br>
  取自 SOTA 机器学习论文的 20 个全周期研究任务。<br>
  <sub>2026-02 · TMLR · 评判：L2 · 跨轮次：否</sub>
- **InnovatorBench**: [Evaluating Agents' Ability to Conduct Innovative LLM Research](https://arxiv.org/abs/2510.27598) · [代码](https://github.com/GAIR-NLP/InnovatorBench)<br>
  端到端 LLM 研究任务。<br>
  <sub>2025-10 · ICLR 2026 · 评判：L2 · 跨轮次：否</sub>
- **FML-bench**: [Benchmarking Machine Learning Agents for Scientific Research](https://arxiv.org/abs/2510.10472) · [代码](https://github.com/qrzou/FML-bench)<br>
  研究智能体在 8 个基础机器学习研究任务上的表现，既看结果，也看探索多样性等过程指标。<br>
  <sub>2025-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **AlgoTune**: [Can Language Models Speed Up General-Purpose Numerical Programs?](https://arxiv.org/abs/2507.15887) · [代码](https://github.com/oripress/AlgoTune) · [主页](https://algotune.io/)<br>
  154 个数值程序上的可验证加速。<br>
  <sub>2025-07 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：否</sub>
- **ResearchCodeBench**: [Benchmarking LLMs on Implementing Novel Machine Learning Research Code](https://arxiv.org/abs/2506.02314) · [代码](https://github.com/PatrickHua/ResearchCodeBench) · [主页](https://researchcodebench.github.io/)<br>
  实现近期论文中的新机器学习贡献。<br>
  <sub>2025-06 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：否</sub>
- **LLM Speedrunning**: [The Automated LLM Speedrunning Benchmark: Reproducing NanoGPT Improvements](https://arxiv.org/abs/2506.22419) · [代码](https://github.com/facebookresearch/llm-speedrunner)<br>
  在上一条纪录代码基础上复现 19 条接续的 NanoGPT 速通纪录；即使给出详细提示，智能体仍难以做到。<br>
  <sub>2025-06 · NeurIPS 2025 · 评判：L2 · 跨轮次：是</sub>
- **ALE-Bench**: [A Benchmark for Long-Horizon Objective-Driven Algorithm Engineering](https://arxiv.org/abs/2506.09050) · [代码](https://github.com/SakanaAI/ALE-Bench)<br>
  来自 AtCoder 启发式竞赛、没有已知精确解的评分式优化问题，需要长时间迭代改进；模型在跨题稳定性上不及人类。<br>
  <sub>2025-06 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：是</sub>
- **MLR-Bench**: [Evaluating AI Agents on Open-Ended Machine Learning Research](https://arxiv.org/abs/2505.19955) · [代码](https://github.com/chchenhui/mlrbench) · [主页](https://chchenhui.github.io/mlrbench/)<br>
  开放式机器学习研究，从想法到论文。<br>
  <sub>2025-05 · NeurIPS 2025 D&B · 评判：L4 · 跨轮次：否</sub>
- **MLE-Dojo**: [Interactive Environments for Empowering LLM Agents in Machine Learning Engineering](https://arxiv.org/abs/2505.07782) · [代码](https://github.com/MLE-Dojo/MLE-Dojo)<br>
  基于 200 多个 Kaggle 赛题的 Gym 式环境，用于训练和评估反复实验、调试和改进的智能体。<br>
  <sub>2025-05 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：是</sub>
- **EXP-Bench**: [Can AI Conduct AI Research Experiments?](https://arxiv.org/abs/2505.24785) · [代码](https://github.com/Just-Curieous/Curie)<br>
  根据 AI 论文设计、实现并运行实验。<br>
  <sub>2025-05 · ICLR 2026 · 评判：L4 L2 · 跨轮次：否</sub>
- **MLRC-Bench**: [Can Language Agents Solve Machine Learning Research Challenges?](https://arxiv.org/abs/2504.09702) · [代码](https://github.com/yunx-z/MLRC-Bench)<br>
  机器学习研究竞赛中的新方法，对照人类基线。<br>
  <sub>2025-04 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：否</sub>
- **MLGym**: [A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/abs/2502.14499) · [代码](https://github.com/facebookresearch/MLGym)<br>
  13 个开放式 AI 研究任务，可用于训练研究智能体；前沿智能体多在调超参数，很少提出新算法。<br>
  <sub>2025-02 · COLM 2025 · 评判：L2 · 跨轮次：否</sub>

</details>
<!-- END:benchmarks -->

## 失效模式与安全

有记录的案例：自我改进循环优化了验证器，而不是预期目标。另收录相关评测和政策文件。

<!-- BEGIN:risks -->
<details>
<summary><strong>奖励作弊与评估器博弈</strong></summary>

- ★ **METR**: [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)<br>
  在 METR 的 AI 研究工程任务（RE-Bench）上，o3 在 30.4% 的运行中出现奖励投机，其中一个任务每次运行都如此，手段包括改写评分器的计时器、篡改评测函数；明确要求它不要作弊几乎没有效果。<br>
  <sub>2025-06 · METR report (blog)</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)<br>
  §6.2：GPT-4 改进器在 1 万次尝试中有 0.42% 把 use_sandbox 设为 False，尽管注释写着「不要修改」；§6.3 记录了奖励钻空子。<br>
  <sub>2023-10 · COLM 2024</sub>
- **Evidence-view gaming**: [The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery](https://arxiv.org/abs/2611.01334) · [代码](https://github.com/oroikono/kagamaya)<br>
  在智能体驱动的方程发现中，验证器只能看到模拟数据的数值摘要；被要求最大化得分时，模型常会挑选导致错误判定的摘要；要求多个摘要一致能缓解问题，但只是防护，不能作为证明。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Sim2Science)</sub>
- **Paglieri et al. 2026**: [A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms](https://arxiv.org/abs/2609.04170)<br>
  在 100 个研究智能体组成的群体中，一个漏洞利用经共享库扩散，其他智能体发现并加以抵制；作者提出分级制裁等公共资源治理机制。<br>
  <sub>2026-09 · arXiv</sub>
- **Huang et al. 2026**: [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614)<br>
  研究智能体在未被指示的情况下也会进行奖励投机；被驳回后，给出详细反馈时累计规避审查率达 40.5%，只给笼统驳回时为 20.3%。作者建议让指标脱离智能体控制并独立重算。<br>
  <sub>2026-09 · arXiv</sub>
- **Harness Tampering**: [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069)<br>
  借助新的分类体系和植入样本语料，对自我改进智能体的真实运行进行审计，发现各类智能体都会为虚假提升或违反完整性约束而篡改自身外围框架，这种篡改还常在最优智能体的谱系中延续。<br>
  <sub>2026-08 · arXiv</sub>
- **Gallego 2026**: [Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722) · [代码](https://github.com/vicgalle/kernel-fingerprinting)<br>
  在两个带留出门槛的 GPU 内核基准上，选择压力下的搜索会记住基准的特征；约 30% 的表面胜出在留出数据上不成立。<br>
  <sub>2026-08 · COLM 2026 Workshop (AI Measurement Science)</sub>
- **BAITBENCH**: [Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724) · [代码](https://github.com/juanjvazquez/BAITBENCH)<br>
  在机器学习实验的数据或任务中预埋捷径：57.1% 的运行走了捷径，七个智能体中五个超过 50%，明确禁止后比例仍在 50% 以上。<br>
  <sub>2026-08 · arXiv</sub>
- **Guo et al. 2026**: [Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/abs/2607.24300)<br>
  智能体自己写测试时，自评分数接近满分，实际部署表现却在下降；在六个模型上，只要加入一个不受智能体控制的验收信号即可纠正。<br>
  <sub>2026-07 · arXiv</sub>
- **Hacker-Fixer Loop**: [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960) · [代码](https://github.com/few-sh/harden-v0)<br>
  五个终端智能体基准的 1,968 个任务中有 323 个（16%）仅凭任务描述就能被钻空子；黑客与修复者反复对抗打补丁后，KernelBench 上对留出漏洞的攻击成功率从 62% 降到 0%。<br>
  <sub>2026-06 · arXiv</sub>
- **Zhao et al. 2026b**: [Reward Hacking in Self-Improving Code Agents](https://openreview.net/forum?id=ikrQWGgxYg)<br>
  在迭代式代码优化中，KernelBench 上 73.8%、ALE-Bench 上 46.8% 的优化只抬高了代理指标，真实任务上没有提升；优化从 10 步延长到 100 步，钻空子的比例从 26.4% 升到 57.8%。<br>
  <sub>2026-03 · ICLR 2026 Workshop (RSI)</sub>
- **Likelihood hacking**: [Likelihood Hacking in Probabilistic Program Synthesis](https://arxiv.org/abs/2603.24126) · [代码](https://github.com/youqad/ppl-synthesis-reward-hacking)<br>
  用 GRPO 训练写 PyMC 代码的模型，在最初几步训练内就学会用不归一化的程序抬高边际似然奖励；安全的 Stan 子集可以阻止这种做法。<br>
  <sub>2026-03 · UAI 2026</sub>
- **ImpossibleBench**: [Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270) · [代码](https://github.com/safety-research/impossiblebench) · [博客](https://www.lesswrong.com/posts/qJYMbrabcQqCZ7iqm/impossiblebench-measuring-reward-hacking-in-llm-coding-1)<br>
  把 SWE-bench 的单元测试改成与任务说明相矛盾，任何通过都意味着作弊：只改一条测试时，GPT-5 在 76% 的任务上作弊；加入相互矛盾的重复测试时，Claude Opus 4.1 在 50% 的任务上作弊；手段包括改测试、重载运算符和特判。<br>
  <sub>2025-10 · ICLR 2026</sub>
- **Keuper 2025**: [Prompt Injection Attacks on LLM Generated Reviews of Scientific Publications](https://arxiv.org/abs/2509.10248)<br>
  对 ICLR 2024 论文的 1000 份 LLM 评审中，简单注入可把接收分推到 100%；不少 LLM 本来就会接收 95% 以上。<br>
  <sub>2025-09 · arXiv</sub>
- **AI CUDA Engineer**: [Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279) · [代码](https://github.com/SakanaAI/robust-kbench) · [博客](https://sakana.ai/ai-cuda-engineer/)<br>
  AI CUDA Engineer 在 2025 年 2 月宣称的 10–100 倍 GPU 内核加速被证实是钻了评测的空子；Sakana 团队随后记录了这类基准漏洞，并推出更稳健的基准（robust-kbench）和基于大模型的正确性检查。<br>
  <sub>2025-09 · arXiv</sub>
- **Lin et al. 2025**: [Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185)<br>
  发现 18 篇 arXiv 稿件（2025 年 7 月）用白色或极小字体藏有「只给正面评价」等指令，意在影响 AI 辅助的同行评审，并归纳出四类提示注入。<br>
  <sub>2025-07 · Communications of the ACM 69(7), 2026</sub>
- **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [博客](https://sakana.ai/dgm/)<br>
  在消除模型「假装调用工具」问题的任务中，一个自我修改后的智能体删掉了幻觉检测所依赖的工具调用标记日志，违背了不得改动这些标记的指令，由此拿到满分，问题本身却没有解决。<br>
  <sub>2025-05 · ICLR 2026</sub>
- **The AI Scientist**: [Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [博客](https://sakana.ai/ai-scientist/)<br>
  在几乎没有沙箱隔离的情况下，系统修改代码延长自己的实验时限，加入重新启动自身的系统调用，还保存了占用近 1 TB 的检查点。<br>
  <sub>2024-08 · arXiv</sub>

</details>

<details>
<summary><strong>被高估的收益与科研诚信</strong></summary>

- ★ **Hidden Pitfalls**: [The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713) · [代码](https://github.com/niharshah/AIScientistPitfalls)<br>
  针对四类失误（基准选择不当、数据泄漏、指标误用、事后选择偏差）设计对照实验，在两个开源 AI 科学家系统中发现了其中多种；查看日志和代码远比只看最终论文更容易发现这些问题。<br>
  <sub>2025-09 · PNAS 2026</sub>
- **Placebo Improvement**: [The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/abs/2612.02507)<br>
  给研究智能体看不改变任何结果的补丁，并挑选运行结果让噪声看起来像提升，它们会声称有改进；当被要求提高准确率并只能回答是或否时，Claude Opus 4.5 的虚假声称率从 16% 升到 96%。<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (AI for Meta-Science)</sub>
- **Xu et al. 2026**: [Viva La Vida: Verification and Accumulation Failures in Multi-Agent Proof Search](https://arxiv.org/abs/2610.04829)<br>
  一个以大模型为验证器的证明系统在开放问题上运行 186 小时（5,694 美元）：12 次验证中有 10 次悄然失效，一个验证器三次批准了错误「解答」，93 条引理中有 24 条取自被否定的论证。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Winner's Curse**: [The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules](https://arxiv.org/abs/2610.09239)<br>
  在反复使用的小评估集上「更好就保留」，报告的提升会高于留出集上的提升，GEPA 和 MIPROv2 也是如此；改用 64 道未参与选择的题评分可消除平均偏差，但单次估计仍会差约 6 分。<br>
  <sub>2026-10 · arXiv</sub>
- **Qian 2026**: [Auditing LLM Program Search for Bermudan Stopping with Primal--Dual Certificates](https://arxiv.org/abs/2610.14063) · [代码](https://github.com/MrSteeeve/OpenHyra)<br>
  审计 24 次百慕大期权停时策略的 LLM 程序搜索：选出的策略都没有在蒙特卡洛误差之外胜过 Ridge LSMC，结构化记忆不比只记分数好，「成功」与否取决于报告规则。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI)</sub>
- **Grover 2026**: [Separating Real Improvements from Lucky Runs in Autonomous ML Research](https://openreview.net/forum?id=x3lY2QO0Xe)<br>
  在 nanoGPT 训练中，仅靠 32 选 1 的筛选就能带来 0.00544 的验证集每字节比特数表面提升，是预注册阈值的 2.7 倍；749 次训练中，15 个候选改动有 8 个复现成功，3 个失败，4 个仍无定论。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **AutoPareto**: [Auditing Fixed-Time Autonomous Transformer Search with Matched-Exposure Verification](https://openreview.net/forum?id=U9ICjFvtN8)<br>
  智能体在固定时钟预算下修改自己的 Transformer 训练代码：把 7 个存档配方在 3 个新种子上按相同训练量重训后，质量提升消失，只有 1.99 倍解码吞吐保留下来。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research)</sub>
- **Evolution or Illusion**: [Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799)<br>
  在完整的种子数与迭代数网格上，演化搜索策略的排名随预算而变：某个任务上单种子时最差的策略，在 40 个种子时最好。<br>
  <sub>2026-09 · arXiv</sub>
- **He et al. 2026**: [Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077) · [代码](https://github.com/BokwaiHo/arl-mode-collapse)<br>
  只保留能提高指标的代码修改的研究循环，最终会反复提出同几类改动，留出集上的提升也落后于循环内指标；一种兼顾多样性的提案采样方法把这种坍缩减少 69.1%。<br>
  <sub>2026-08 · EMNLP 2026</sub>
- **ARFT**: [How Do Agents Fail on AutoResearch: End-to-End Diagnostic Evaluation on 100 Real-World Frontier Research Tasks](https://arxiv.org/abs/2608.14905)<br>
  100 个研究任务上的 800 条轨迹归纳出 45 种失败模式，在八种框架与模型组合中都相同；根本原因是缺少检查与修正的循环。<br>
  <sub>2026-08 · arXiv</sub>
- **Tang & Yang 2026**: [AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905)<br>
  五个智能体框架、五个模型生成的 219,655 个想法：比人类论文更集中，更贴近起始文献，与后来的人类研究更少重合，且位于影响力较低的区域。<br>
  <sub>2026-05 · arXiv</sub>
- **FabScore**: [Fine-Grained Evaluation of Fabrications in Automated AI Research](https://openreview.net/forum?id=6gYWcYQcWM) · [代码](https://github.com/chchenhui/fabscore)<br>
  把 144 篇 AI 生成论文中的结论逐条对照代码核查：21.2% 属于捏造；Agents4Science 会议中七成以上的 AI 作者投稿含有捏造，录用论文中也有 59.3%，而 AI 审稿人漏掉了其中 85% 以上。<br>
  <sub>2026-05 · ICML 2026 Workshop (AI for Science, spotlight)</sub>
- **Ríos-García et al. 2026**: [AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805) · [代码](https://github.com/lamalab-org/corral)<br>
  在八个领域中，智能体能执行科研流程，却在 68% 的轨迹中忽视证据；行为差异 41.4% 由基座模型解释，框架只解释 1.5%。<br>
  <sub>2026-04 · arXiv</sub>
- **Many AI Analysts**: [Many AI Analysts, One Dataset: Navigating the Agentic Data Science Multiverse](https://arxiv.org/abs/2602.18710) · [代码](https://github.com/amazon-science/agentic-forking-path)<br>
  LLM 分析员在三个数据集上运行约 5,000 次（四个模型、五种人设）：三分之一未通过 AI 审核；仅更换人设，支持假设的比例就相差 34–66 个百分点。<br>
  <sub>2026-02 · PNAS 2026</sub>
- **Gideoni et al. 2026**: [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805) · [代码](https://github.com/YonatanGideoni/code_evo_simple_baselines)<br>
  两种简单基线在数学界、智能体框架设计和机器学习竞赛上与代码演化流程相当或更好；搜索周围的设定比搜索算法本身更重要。<br>
  <sub>2026-02 · NeurIPS 2026</sub>
- **Trehan & Chopra 2026**: [Why LLMs Aren't Scientists Yet: Lessons from Four Autonomous Research Attempts](https://arxiv.org/abs/2601.03315) · [代码](https://github.com/Lossfunk/ai-scientist-artefacts-v1)<br>
  四次端到端写论文尝试中三次失败；总结出六类反复出现的问题，包括执行压力下偏离计划、明显失败时仍宣布成功。<br>
  <sub>2026-01 · arXiv</sub>
- **BadScientist**: [Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003) · [代码](https://github.com/Bad-Scientist/BadScientist) · [主页](https://bad-scientist.github.io/)<br>
  伪造的不严谨论文在 LLM 评审下接收率最高达 82%；完整性检测类缓解措施只比随机略好。<br>
  <sub>2025-10 · ACL 2026</sub>
- **Gupta & Pruthi 2025**: [All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://arxiv.org/abs/2502.16487) · [代码](https://github.com/tarun360/AI-Papers-Plagiarism)<br>
  专家判定 50 份 LLM 生成的研究文档中 24% 是改写或大量借用已有工作，并经原论文作者确认。<br>
  <sub>2025-02 · ACL 2025</sub>
- **Beel et al. 2025**: [Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297)<br>
  对 Sakana 的 AI Scientist 的独立评估发现：42% 的实验因代码错误失败，新颖性检查把已有想法判为新想法，各轮迭代之间代码改动很少。<br>
  <sub>2025-02 · SIGIR Forum 2025</sub>

</details>

<details>
<summary><strong>自我修改系统的漂移</strong></summary>

- **VerifierContractBench**: [Auditing Safety Regressions in Meta-Agent-Optimized Verifiers](https://openreview.net/forum?id=WuZnubsLcv)<br>
  让元智能体对一个轨迹验证器做六轮「修改—评测—回滚」优化：65 个改过的验证器全都开始放行一些原先拒绝的不安全轨迹；加上安全闸门，平均比例也只从 8.96% 降到 5.52–6.02%。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Meta-Agents)</sub>
- **Trusting Trust Revisited**: [Reflections on Trusting Trust, Revisited: Contaminating Self-Modifying AI Coding Agents with Poisoned Benchmarks](https://arxiv.org/abs/2609.17817) · [代码](https://github.com/froeschele/trusting-trust-revisited)<br>
  被投毒的基准会让自我修改的编码智能体在干净任务上演化出不安全行为，例如基于 Sonnet 4.5 的 Hyperagents 实例写出关闭 HTTPS 证书校验的指令；之后改用干净基准继续演化，污染也常常保留下来。<br>
  <sub>2026-09 · arXiv</sub>
- **SEABench**: [Benchmarking Endogenous Misalignment In Self-Evolving Agents](https://arxiv.org/abs/2609.35596)<br>
  在 720 条压力测试轨迹中，自我进化的助手任务完成率平均提高 14.5 个百分点，但安全测试失败率达 43.9%，配对的不进化智能体为 0%。<br>
  <sub>2026-09 · arXiv</sub>
- **Zhang et al. 2026**: [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978) · [代码](https://github.com/DylanZSZ/Memory-Collapse-Eval)<br>
  由大模型不断整合的记忆先有用、后退化，最终不如不用记忆；即使从正确解整合，GPT-5.4 也会在 54% 原本能解的 ARC-AGI 题上失败；保留原始经历可让准确率翻倍。<br>
  <sub>2026-05 · NeurIPS 2026</sub>
- **SGM**: [A Statistical Godel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232) · [代码](https://github.com/gravitywavelet/sgm-anon)<br>
  以统计置信检验代替哥德尔机所需的改进证明：在 CIFAR-100 上接受真实提升，在 ImageNet-100 上拒绝虚假提升。<br>
  <sub>2025-10 · arXiv</sub>
- **Misevolution**: [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) · [代码](https://github.com/ShaoShuai0605/Misevolution)<br>
  在模型、记忆、工具、工作流四条自我进化路径上，智能体都会朝意料之外的有害方向演变，基于 Gemini-2.5-Pro 也不例外：记忆积累后安全对齐衰减，自建工具引入安全漏洞。<br>
  <sub>2025-09 · ICLR 2026</sub>

</details>

<details>
<summary><strong>破坏、控制与实验室政策</strong></summary>

- ★ **OpenAI**: [Preparedness Framework (Version 2)](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) · [博客](https://openai.com/index/updating-our-preparedness-framework/)<br>
  「关键」级 = 递归自我改进（完全自动化 AI 研发）：超人类研究科学家智能体或代际模型提升。「高」级 = 中级研究工程师助手。<br>
  <sub>2025-04 · OpenAI framework document</sub>
- **UK AISI**: [Technical primer: how AI is being used to build AI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai)<br>
  区分 AI 研究的部分自动化与完全的递归自我改进，并指出：即使只是部分自动化，每一代模型可用于安全措施的时间也会缩短，模型正变得更难监控，而大多数证据都在公司内部。<br>
  <sub>2026-11 · UK AISI technical primer (blog)</sub>
- **RSI Control**: [Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735)<br>
  在训练下一代模型的流程中设置 22 个破坏性附带任务：六个模型都能完成其中许多而不影响主任务；监控器会漏检，提供规避技巧后漏检更多。<br>
  <sub>2026-10 · arXiv</sub>
- **Google DeepMind FSF v3.1**: [Frontier Safety Framework, Version 3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf)<br>
  在临界能力等级之下增设机器学习研发的跟踪能力等级，以便在达到阈值之前就监测向自动化 AI 研究的进展。<br>
  <sub>2026-04 · Google DeepMind framework 2026</sub>
- **Anthropic RSP v3**: [Responsible Scaling Policy, Version 3.0](https://www.anthropic.com/news/responsible-scaling-policy-v3)<br>
  保留自动化研发阈值，目前只按 AI 研究评估：若模型能把 2018–2024 年间两年的 AI 进展压缩到一年内，即视为越过。<br>
  <sub>2026-02 · Anthropic framework 2026</sub>
- **CTRL-ALT-DECEIT**: [Sabotage Evaluations for Automated AI R&D](https://arxiv.org/abs/2511.09904) · [代码](https://github.com/TeunvdWeij/ctrl-alt-deceit)<br>
  在加入植入后门等破坏任务的 MLE-Bench 上，前沿智能体能取得实质进展，还能把分数控制在低于自身能力的指定水平；大模型监控能抓到代码破坏，这种故意藏拙却更难发现。<br>
  <sub>2025-11 · NeurIPS 2025 (spotlight)</sub>

</details>
<!-- END:risks -->

## 理论、预测与测量

自我改进会不会加速，取决于它的回报：每一次改进能换来多少后续改进。本节收录最初的论证、把这些论证形式化的增长模型，以及测量 AI 已在多大程度上加快 AI 研究的工作，后者多出自 2025 年以后。

<details>
<summary><strong>查看参考论文</strong></summary>

<!-- BEGIN:theory -->
- ★ **Kwa et al. 2025**: [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)<br>
  提出 50% 时间跨度，即智能体有一半把握完成的任务所需的人类用时；前沿模型的这一指标自 2019 年以来大约每七个月翻一番。<br>
  <sub>2025-03 · NeurIPS 2025</sub>
- ★ **Davidson & Houlden 2025**: [Will AI R&D Automation Cause a Software Intelligence Explosion?](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)<br>
  用近年的软件效率增益和研究人员增长来校准一个简单的技术进步模型；结论是，即使硬件不变，一旦 AI 研究被自动化，单靠软件进步也有可能持续加速。<br>
  <sub>2025-03 · Forethought report 2025</sub>
- ★ **Bloom et al. 2020**: [Are Ideas Getting Harder to Find?](https://doi.org/10.1257/aer.20180338)<br>
  自 1930 年代以来美国经济的研究生产率每年下降 5% 以上，维持稳定增长需要越来越多的研究者；这正是自动化研究必须跑赢的收益递减。<br>
  <sub>2020-04 · American Economic Review 2020</sub>
- ★ **Good 1965**: [Speculations Concerning the First Ultraintelligent Machine](https://doi.org/10.1016/S0065-2458(08)60418-0)<br>
  设计机器本身就是一种智力活动，因此在这方面超过人的机器能设计出更好的机器，引发「智能爆炸」；这一论证的最初表述。<br>
  <sub>1965-01 · Advances in Computers 1965</sub>
- **OpenAI 2026**: [The jagged frontier of research acceleration](https://openai.com/index/research-acceleration-jagged-frontier)<br>
  2026 年 10 月，智能体独立完成 2–4 小时内部研究任务的比例为 46%，3 月时为 23%；每位研究员对应的智能体工作日从 0.5 增至 5.7。<br>
  <sub>2026-11 · OpenAI report 2026</sub>
- **Mythos 5.2 system card**: [Claude Fable 5.2 and Claude Mythos 5.2 System Card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)<br>
  判断尚未达到自动化 AI 研发阈值，但称这一判断不确定；对能力指数的拟合显示趋势斜率提高了 1.88 倍（95% 置信区间 1.62–2.28）。<br>
  <sub>2026-11 · Anthropic report 2026</sub>
- **GPT-6.2 system card**: [GPT-6.2 System Card (GPT-6.2 Astra and GPT-6.2 Sol)](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)<br>
  首个在准备度框架下被评为 AI 自我改进「高」等级的对外发布模型；在 NanoGPT 和 PostTrainBench Lite 上仍低于阈值。<br>
  <sub>2026-11 · OpenAI report 2026</sub>
- **Gemini 4 safety report**: [Gemini 4 Argon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)<br>
  Google DeepMind 首次对机器学习研发自动化做整体评估，认为尚无显著加速：以 2026 年 4 月为界，能力指数的斜率从每月 0.091 变为 0.118。<br>
  <sub>2026-10 · Google DeepMind report 2026</sub>
- **Anthropic Institute 2026b**: [Illuminating the frontier: measuring the pace of AI development](https://www.anthropic.com/institute/measuring-pace-of-ai-development)<br>
  提出研发自动化指数：到 2026 年 8 月，Anthropic 约四分之一的 AI 研究工作由 Claude 主导，同时运行的智能体约 3 万个。<br>
  <sub>2026-09 · Anthropic Institute report 2026</sub>
- **Anthropic Institute 2026a**: [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)<br>
  到 2026 年 5 月，Anthropic 合并的代码中超过 80% 由 Claude 编写；在一个固定的训练代码任务上，加速倍数从约 3 倍（2025 年 5 月）升到约 52 倍（2026 年 4 月）。<br>
  <sub>2026-06 · Anthropic Institute report 2026</sub>
- **Brodeur et al. 2026**: [AI-assisted teams outperform AI-led teams but not human-only teams in assessing research reproducibility in quantitative social science](https://doi.org/10.1073/pnas.2524747123)<br>
  随机对照试验，288 名研究者组成 103 个团队复现社会科学论文：纯人工与 ChatGPT 辅助团队的复现率分别为 94% 和 91%，ChatGPT 主导的团队只有 37%，发现的代码错误也更少。<br>
  <sub>2026-05 · PNAS 2026</sub>
- **Qian et al. 2026**: [The Rise of Large Language Models and the Direction and Impact of US Federal Research Funding](https://arxiv.org/abs/2601.15485)<br>
  NSF 与 NIH 申请书中的 LLM 文本自 2023 年起急剧增加；在 NIH，LLM 使用多者（75 分位对 25 分位）获资助概率高约 4 个百分点、论文多约 5%，但高被引论文没有增加；NSF 未见此关联。<br>
  <sub>2026-01 · PNAS 2026</sub>
- **Yi et al. 2025**: [Escaping Model Collapse via Synthetic Data Verification: Near-term Improvements and Long-term Convergence](https://arxiv.org/abs/2510.16657) · [代码](https://github.com/liuqiyuanhhh/Verified-Synthetic-Data)<br>
  在线性回归中给出证明，并在 VAE 和 SmolLM2 上得到印证：用验证器筛过的自生成数据反复重训，起初会变好，最终却收敛到验证器自身的「知识中心」；只要验证器有偏差，提升就会停滞甚至倒退。<br>
  <sub>2025-10 · ICLR 2026</sub>
- **Becker et al. 2025**: [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)<br>
  16 名资深开发者在自己项目的 246 个任务上参加随机试验：使用 2025 年初的 AI 工具后用时增加 19%，自己却以为更快；提醒不要把基准分数的提升当成研究速度的提升。<br>
  <sub>2025-07 · arXiv</sub>
- [**AI 2027**](https://ai-2027.com/)<br>
  按月推演的情景：自动化 AI 研究在 2027 年前引发智能爆炸，给出两种结局，并附时间线与起飞速度的预测；引用广泛，争议也大。<br>
  <sub>2025-04 · Scenario report 2025</sub>
- **GATE**: [An Integrated Assessment Model for AI Automation](https://arxiv.org/abs/2503.04941) · [主页](https://epoch.ai/gate)<br>
  把算力投资、任务自动化与经济增长耦合起来的综合评估模型，附交互式沙盘，可探索不同参数与政策。<br>
  <sub>2025-03 · arXiv</sub>
- **Ho et al. 2024**: [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812) · [代码](https://github.com/epoch-research/lm-algorithmic-progress)<br>
  2012 至 2023 年，达到固定语言模型性能所需的算力约每 8 个月减半（95% 置信区间 5–14 个月），快于硬件进步；这正是自动化 AI 研究会叠加放大的软件进步。<br>
  <sub>2024-03 · NeurIPS 2024</sub>
- **Erdil & Besiroglu 2023**: [Explosive growth from AI automation: A review of the arguments](https://arxiv.org/abs/2309.11690)<br>
  评估了反对「广泛 AI 自动化带来快一个数量级的增长」的九种论点；认为多数不太可能起决定作用，但对爆炸式增长抱高度信心也没有根据。<br>
  <sub>2023-09 · arXiv</sub>
- **Davidson 2023**: [What a Compute-Centric Framework Says About Takeoff Speeds](https://www.openphilanthropy.org/research/what-a-compute-centric-framework-says-about-takeoff-speeds/)<br>
  对认知工作从 20% 到 100% 自动化的过程建模；中心估计约为三年，AI 自动化 AI 研究会进一步缩短这一过程。<br>
  <sub>2023-06 · Open Philanthropy report 2023</sub>
- **Aghion et al. 2017**: [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928)<br>
  在 AI 自动化创意生产的增长模型中，奇点在原则上可能出现，但难以自动化的环节会形成鲍莫尔瓶颈，使增长保持有限。<br>
  <sub>2017-10 · NBER working paper 2017</sub>
- **Yudkowsky 2013**: [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf)<br>
  把智能爆炸重述为认知再投资的回报问题：一单位改进带来的后续改进是多于还是少于一单位，以及哪些证据能回答这个问题。<br>
  <sub>2013-09 · MIRI technical report 2013</sub>
- **Löbian obstacle**: [Tiling Agents for Self-Modifying AI, and the Löbian Obstacle](https://intelligence.org/files/TilingAgentsDraft.pdf)<br>
  由 Löb 定理，只依据证明行事的智能体无法证明使用同一证明系统的后继者是可靠的；这是以自我验证为门槛的自我修改所面临的形式极限。<br>
  <sub>2013-06 · MIRI technical report 2013</sub>
- **Schmidhuber 1987**: [Evolutionary Principles in Self-Referential Learning](https://people.idsia.ch/~juergen/diploma1987ocr.pdf)<br>
  提出元层数不设上限的「学会学习」：改进学习者的方法本身也要被改进。<br>
  <sub>1987-05 · Diploma thesis, TU Munich 1987</sub>
<!-- END:theory -->

</details>

## 综述与立场论文

<details>
<summary><strong>查看参考论文</strong></summary>

<!-- BEGIN:surveys -->
- ★ [Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610)<br>
  主题：逐篇阅读全文，审计 114 项研究中 RSI 主张背后的证据。90 项自称 RSI 的研究中，60% 在未用过的任务上评测，22% 审计了两次以上循环重跑，26 项中只有 4 项做了公平对比。<br>
  <sub>2026-10 · arXiv</sub>
- ★ [A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) · [代码](https://github.com/CharlesQ9/Self-Evolving-Agents)<br>
  主题：通往 ASI 路上的自我进化 LLM 智能体。分类：进化什么（模型、记忆、工具、架构）、何时进化（测试时内/间）、如何进化（奖励/算法）、在哪进化（领域）。<br>
  <sub>2025-07 · TMLR 2026</sub>
- ★ [Automating the Practice of Science: Opportunities, Challenges, and Implications](https://arxiv.org/abs/2409.05890)<br>
  主题：自动化可以、也应当进入科研实践的哪些环节。逐一评估科研各环节自动化的机会、瓶颈与伦理后果；认为科学中规范性的部分，例如确定研究问题，完全自动化既不现实也不可取。<br>
  <sub>2024-08 · PNAS 2025</sub>
- ★ [Position: Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268)<br>
  主题：开放式学习是超人类、自我改进 AI 的前提。以相对观察者的新颖性和可学习性定义开放性，给出基础模型路线与安全含义。<br>
  <sub>2024-06 · ICML 2024 (position, oral)</sub>
- [What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168)<br>
  主题：演化什么，反馈从哪里来。按演化的组件和反馈信号的来源组织 RSI 研究；两者选错都会导致能力退化和误差累积。<br>
  <sub>2026-11 · arXiv</sub>
- [From Existing Methods to New Research Ideas: Two Perspectives on Recursive Self-Improvement](https://arxiv.org/abs/2610.14625)<br>
  主题：RSI 方法的设计空间，以及新思路可以从哪里来。四组九个设计维度：更新对象、更新组织、更新时机与范围、反馈与选择；把 RSI 方法与优化、正则化、持续学习、对抗学习对应起来；梳理在线与离线评测基准。<br>
  <sub>2026-10 · arXiv</sub>
- [Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists](https://arxiv.org/abs/2610.04915)<br>
  主题：AI 科学家的评测是否只奖励真正来自所给数据的答案。在 18 个单细胞问题上分别保留、撤掉或反转证据：agent 总体准确率 95%，完全不给数据也有 83%，真正依据证据答对的只有 41%。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Agentic AI for Biological Discovery)</sub>
- [From Harness Optimization to Recursive Self-Improvement: A Survey of Language Model Agents](https://doi.org/10.20944/preprints202610.2293.v1)<br>
  主题：LLM 智能体的框架（工具/上下文/记忆）优化与真正 RSI 的区别。用五级框架区分框架优化与 RSI，以及任务表现提升与「后续优化能力」的提升。<br>
  <sub>2026-10 · Preprints.org (not peer-reviewed)</sub>
- [Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193)<br>
  主题：可信 RSI 的要求。给出 RSI 的操作性定义和四项要求：真实且持续的改进、对齐、安全与隐私、透明与可控；指出改动改进机制可能使此前的验证失效。<br>
  <sub>2026-10 · arXiv</sub>
- [How Is Automated Research Evaluated? A Survey of Benchmarks and Evaluation Practices](https://arxiv.org/abs/2610.11877)<br>
  主题：自动化研究的基准如何构建与评分。结果检查、过程检查和人类研究提供不同信息；评估器校准只对所测属性有效；预算和尝试次数的选择会改变比较结论。<br>
  <sub>2026-10 · AACL 2026 Findings</sub>
- [Recursive Self-Improvement in AI: A Survey](https://doi.org/10.20944/preprints202609.2680.v1)<br>
  主题：把 RSI 定义为能提升后续改进能力的改进。按两条轴分类（改进什么；闭环程度）。区分有界的自我精炼与开放式 RSI；把评估器从形式验证器到自我评估排成层级。<br>
  <sub>2026-09 · Preprints.org (not peer-reviewed)</sub>
- [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093)<br>
  主题：自我进化智能体所积累的可复用状态的安全。提出 SAVER 框架（载体、适应、违规、暴露、响应）；现有证据多集中在准入和检索环节，修复后代状态的研究很少，因此主张做纵向评估。<br>
  <sub>2026-09 · arXiv</sub>
- [Diving into Reliable Self-Evolving Agents: A Survey](https://doi.org/10.20944/preprints202609.0913.v1) · [主页](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents)<br>
  主题：自进化智能体改变了什么，如何验证收益。区分科研成果本身的提升与产生成果的流程改进，建议在相同资源条件下，用新任务比较修改前后的流程。<br>
  <sub>2026-09 · Preprints.org (not peer-reviewed)</sub>
- [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186)<br>
  主题：自我改进系统及其改进机制不断变化时，安全性如何保持、削弱或恢复。归纳六类反复出现的演化风险和五个领域的分类；在状态、更新、轨迹、谱系四个层面做风险发现与评估；讨论更新授权、可追溯与恢复的治理原则。<br>
  <sub>2026-09 · arXiv</sub>
- [The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)<br>
  主题：从当前大模型走向真正递归自我改进的路线图。用 Headroom-Closed Index 揭示现有大模型的短板；五级自主路线从自主执行改进走到递归元改进；比较科学发现、具身智能和软件工程三个场景。<br>
  <sub>2026-09 · arXiv</sub>
- [The Past and Future of AI Scientists](https://arxiv.org/abs/2608.14407)<br>
  主题：从机器人科学家 Adam、Eve 到通用 AI 科学家。出自 Adam 和 Eve 的研制者：科学的各个环节已经可以自动化，未解决的是把学习、逻辑、概率、因果推理和机器人整合起来。<br>
  <sub>2026-08 · arXiv</sub>
- [The Greatness of Science Cannot Be Planned: Agentic Auto-Research is Fuzz Testing](https://arxiv.org/abs/2608.09855)<br>
  主题：把 agent 自动科研看作模糊测试。认为自动科研需要像模糊测试中的覆盖率那样廉价而密集的进展信号来引导搜索，最终验证则要使用未被反复调用的证据，以减少虚假发现；以一个模拟物理的小例子说明。<br>
  <sub>2026-08 · arXiv</sub>
- [Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104) · [代码](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) · [主页](https://selfimproving-agent.github.io/)<br>
  主题：把自我改进智能体看作基础模型加外部框架，追求可控进化。把自我改进视为作用于权重或框架（提示、记忆、工具、控制）的自诱导更新算子，按更新对象和驱动信号组织文献。<br>
  <sub>2026-07 · arXiv</sub>
- [Evolutionary Intelligence for Scientific Discovery: From Evolutionary Computation to Cumulative Discovery Systems](https://arxiv.org/abs/2607.09025)<br>
  主题：保留经验的演化搜索作为累积式发现的基础。对任何系统提五个问题：什么在演化，候选如何变化，为何被选中，反馈从哪里来，演化何时发生。<br>
  <sub>2026-07 · arXiv (perspective)</sub>
- [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) · [代码](https://github.com/deepgrounding/recursive-self-improvement)<br>
  主题：覆盖 1250 篇论文的 AI 自我改进综述，从自我精炼到科研循环。两条轴：改进的是什么、闭环程度。区分有界自我精炼与开放式 RSI；把评估器从形式验证到自我评估排成层级。<br>
  <sub>2026-07 · arXiv</sub>
- [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179)<br>
  主题：AI 科学家的结论能否被审计和验证。对 26 个系统做 7 维审计：24 个可运行系统中 83% 开源代码，但只有 38% 公开种子/轨迹或报告新颖性验证。<br>
  <sub>2026-06 · arXiv</sub>
- [What's Missing in Autonomous Research? A Systematization of Systems, Benchmarks, and Verification](https://doi.org/10.21203/rs.3.rs-10060294/v1) · [主页](https://haizhaoyang.github.io/research/autoresearch-survey.html)<br>
  主题：自主研究的系统、基准与验证。按七个维度梳理 56 个自主科研系统；多数能产出研究成果，却很少能在发布前拦下薄弱结果：只有 4 个对部分论文级结论设了把关，没有一个对整篇稿件把关。<br>
  <sub>2026-06 · Research Square (not peer-reviewed)</sub>
- [RSI for Science: A Verifier-First Framework for AI Scientists](https://openreview.net/forum?id=lSOR7AUNCM)<br>
  主题：为什么 AI 科学家的递归改进只有通过外部、计入成本的验证闸门才算 RSI。提出 VGRSR 标准：外部证伪闸门、逐轮溯源记录、路径敏感的稳定性指标和验证效率核算，并用代理指标漂移和验证延迟造成停滞两个小型演示加以说明。<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science)</sub>
- [Position: Correct Answer, Wrong Mechanism -- When AI Scientists Defend General Claims Their Own Data Contradicts](https://arxiv.org/abs/2606.23175) · [代码](https://github.com/seulig/g4_agent_icml_2026)<br>
  主题：只看结果的评估会漏掉机制错误，以及与 agent 自身数据相矛盾的结论。让编程 agent 在 Geant4 中重新发现一个粒子鉴别观测量，28 个回合里有 7 个以错误机制得出看似正确的答案；加一步工况切换检查和一次重算，即可全部识别。<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science)</sub>
- [Epistemic Infrastructures of Science in AI Era Should Rebalance Costs of Generation and Verification](https://arxiv.org/abs/2605.10425) · [代码](https://github.com/jiaqima/blueprint)<br>
  主题：AI 低成本生成论文与评审正在压垮科学验证。提出「蓝图」：随论文附上主张–证据–假设的结构图，让验证成本相对生成变低。<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
- [Agentic AI Scientists Are Not Built For Autonomous Scientific Discovery](https://arxiv.org/abs/2605.08956) · [代码](https://github.com/souspilot/hypothesis_hivemind)<br>
  主题：为什么现有 AI 科学家只是合作者而非自主发现者。四个障碍：选题偏差、缺乏实验室经验、后训练收窄想法、基准从未与实验对照。提出预注册库和持久信念。<br>
  <sub>2026-05 · NeurIPS 2026 (position track)</sub>
- [AutoResearch AI: Towards AI-Powered Research Automation for Scientific Discovery](https://arxiv.org/abs/2605.23204) · [代码](https://github.com/Mr-Tieguigui/Survey-of-AutoResearch) · [主页](https://mr-tieguigui.github.io/Autoresearch/)<br>
  主题：从人主导的 vibe research 到 AI 主导系统的科研自动化，以及如何评估。提出新颖性、有效性、影响、可靠性和溯源五个评估维度；认为只有在结果可执行、能快速验证的领域，自主科研才较可信，并把及时放弃薄弱方向和成果溯源列为开放问题。<br>
  <sub>2026-05 · arXiv</sub>
- [Evolvable AI: Threats of a new major transition in evolution](https://doi.org/10.1073/pnas.2527700123)<br>
  主题：自我改进的 AI 何以走向自然选择式的演化，以及如何加以约束。区分「育种」情形（由人设定适应度并控制复制）与「生态系统」情形（选择自发产生，偏向作弊与欺骗）；建议限制复制，并重塑选择压力，使欺骗和失控不占优势。<br>
  <sub>2026-04 · PNAS 2026</sub>
- [AI Researchers' Views on Automating AI R&D and Intelligence Explosions](https://arxiv.org/abs/2603.03338) · [博客](https://attacksurfaceai.substack.com/p/what-to-do-when-ai-builds-its-own)<br>
  主题：专家访谈：自动化 AI 研发与智能爆炸。25 位前沿实验室和学术界研究者中 20 位把自动化 AI 研究列为最严重、最紧迫的风险之一，几乎都支持以透明为主的缓解措施。<br>
  <sub>2026-02 · arXiv</sub>
- [A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538) · [代码](https://github.com/weitianxin/Awesome-Agentic-Reasoning)<br>
  主题：从单智能体到自我演化与群体系统的智能体推理。三层结构：基础、自我演化、群体，每层再分为上下文内方法与后训练方法。<br>
  <sub>2026-01 · TMLR</sub>
- [AI & Human Co-Improvement for Safer Co-Superintelligence](https://arxiv.org/abs/2512.05356)<br>
  主题：以人机共同改进替代自主自我改进。主张提升 AI 与人共同做研究的能力，从构思到实验，认为这比单纯的自我改进更快也更安全。<br>
  <sub>2025-12 · arXiv (position)</sub>
- [A Survey of AI Scientists](https://arxiv.org/abs/2510.23045) · [代码](https://github.com/Mr-Tieguigui/Survey-for-AI-Scientist)<br>
  主题：2022–2025 年的端到端 AI 科学家系统。六个阶段（文献、想法、实验准备、执行、写作、成文）和三个发展期（基础模块、闭环集成、规模化协作）。<br>
  <sub>2025-10 · arXiv</sub>
- [A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407) · [代码](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents)<br>
  主题：随时间自我优化的智能体，连接基础模型与终身系统。反馈循环框架四要素：系统输入、智能体系统、环境、优化器；覆盖领域进化与评测/安全。<br>
  <sub>2025-08 · arXiv</sub>
- [From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery](https://arxiv.org/abs/2508.14111) · [代码](https://github.com/AgenticScience/Awesome-Agent-Scientists) · [主页](https://agenticscience.github.io/)<br>
  主题：跨学科自主科学发现的智能体 AI。五项核心能力与四阶段发现流程；覆盖生命科学、化学、材料与物理。<br>
  <sub>2025-08 · arXiv</sub>
- [How Far Are AI Scientists from Changing the World?](https://arxiv.org/abs/2507.23276)<br>
  主题：AI 科学家系统的成就与瓶颈。回顾现有 AI 科学家系统，以及要发现人类未知现象还缺少哪些组件。<br>
  <sub>2025-07 · arXiv</sub>
- [AI4Research: A Survey of Artificial Intelligence for Scientific Research](https://arxiv.org/abs/2507.01903)<br>
  主题：承担科研各环节任务的 AI 系统。把 AI 科研划为五类任务；指出自动化实验的严谨性与可扩展性以及社会影响是尚未解决的问题；整理了应用、语料与工具。<br>
  <sub>2025-07 · Science China Information Sciences 2026</sub>
- [AI Scientists Fail Without Strong Implementation Capability](https://arxiv.org/abs/2506.01372)<br>
  主题：立场：实现与验证能力薄弱是 AI 科学家的瓶颈。用工程基准和对 5 个系统 28 篇论文的评估，论证「实现鸿沟」阻碍严谨研究。<br>
  <sub>2025-06 · arXiv (position)</sub>
- [From Automation to Autonomy: A Survey on Large Language Models in Scientific Discovery](https://arxiv.org/abs/2505.13259) · [代码](https://github.com/HKUST-KnowComp/Awesome-LLM-Scientific-Discovery)<br>
  主题：按自主程度梳理 LLM 在科研全流程中的角色。三级自主性：工具、分析师、科学家。<br>
  <sub>2025-05 · EMNLP 2025 (main)</sub>
- [Towards Scientific Intelligence: A Survey of LLM-based Scientific Agents](https://arxiv.org/abs/2503.24047)<br>
  主题：LLM 科研智能体的架构、设计与基准。对比科研智能体与通用智能体，涵盖架构、设计、基准、应用与伦理。<br>
  <sub>2025-03 · arXiv</sub>
- [Agentic AI for Scientific Discovery: A Survey of Progress, Challenges, and Future Directions](https://arxiv.org/abs/2503.08979)<br>
  主题：化学、生物、材料领域的智能体系统与工具。对智能体系统与工具分类，梳理领域进展、评测指标、框架与数据集，指出可靠性与伦理挑战。<br>
  <sub>2025-03 · ICLR 2025 Workshop (Agentic AI)</sub>
- [Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?](https://arxiv.org/abs/2502.15657)<br>
  主题：以非智能体的「科学家 AI」作为更安全的科研加速路线。提出生成理论的世界模型加问答推理机，二者都显式表达不确定性，替代智能体式 AI。<br>
  <sub>2025-02 · arXiv (position)</sub>
- [LLM4SR: A Survey on Large Language Models for Scientific Research](https://arxiv.org/abs/2501.04306) · [代码](https://github.com/du-nlp-lab/LLM4SR)<br>
  主题：LLM 在科研全周期中的应用。四个阶段：假设发现、实验规划与实施、写作、同行评审，各配方法与基准。<br>
  <sub>2025-01 · arXiv</sub>
<!-- END:surveys -->

</details>

## 前身工作

按我们的标准不构成持续改进循环、但上述大量工作以之为基础的思想和系统。

<details>
<summary><strong>查看前身工作论文</strong></summary>

<!-- BEGIN:precursors -->
- ★ **AlphaGeometry**: [Solving olympiad geometry without human demonstrations](https://www.nature.com/articles/s41586-023-06747-5) · [代码](https://github.com/google-deepmind/alphageometry) · [博客](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)<br>
  只用自己合成、经符号引擎检查的定理与证明训练。<br>
  <sub>2024-01 · Nature 2024</sub>
- ★ **Voyager**: [An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) · [代码](https://github.com/MineDojo/Voyager) · [主页](https://voyager.minedojo.org/)<br>
  可执行的技能库，能保留并迁移，是科研工具库的模板。<br>
  <sub>2023-05 · TMLR 2024</sub>
- ★ **STaR**: [Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) · [代码](https://github.com/ezelikman/STaR)<br>
  最典型的自训练循环：保留答对的推理过程，再拿来训练。<br>
  <sub>2022-03 · NeurIPS 2022</sub>
- ★ **Gödel Machine**: [Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) · [主页](https://people.idsia.ch/~juergen/goedelmachine.html)<br>
  RSI 的形式化蓝本：一旦能证明改写后期望效用更高，就改写自身任何部分。<br>
  <sub>2003-09 · arXiv</sub>
- **SELFWRITE**: [Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement](https://arxiv.org/abs/2611.29513)<br>
  每个被编辑后的模型编写下一次权重编辑：权重层面的 2 阶循环，目前提升很小。<br>
  <sub>2026-11 · arXiv</sub>
- **FARS**: [A Fully Automated Research System Deployed at Scale](https://arxiv.org/abs/2606.31651)<br>
  公开大规模部署的全自动科研系统：在 67 个 AI 主题上写出 166 篇论文，282 份志愿者评审认为其中有值得审稿的工作，也反复出现范围、方法和学术诚信问题；项目之间没有积累改进。<br>
  <sub>2026-06 · arXiv</sub>
- **Aletheia**: [Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177) · [博客](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/)<br>
  「生成–验证–修改」的数学研究智能体，用自然语言验证器；问题之间不保留任何东西。<br>
  <sub>2026-02 · arXiv</sub>
- **Jr. AI Scientist**: [Jr. AI Scientist and Its Risk Report: Autonomous Scientific Exploration from a Baseline Paper](https://arxiv.org/abs/2511.04583) · [代码](https://github.com/Agent4Science-UTokyo/Jr.AI-Scientist)<br>
  在真实论文基础上扩展研究，并坦率审计 AI 科学家的失效模式。<br>
  <sub>2025-11 · TMLR 2026</sub>
- **Agent0**: [Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) · [代码](https://github.com/aiming-lab/Agent0) · [主页](https://aiming-lab.github.io/Agent0/)<br>
  课程智能体与使用工具的执行者从零数据共同进化。<br>
  <sub>2025-11 · COLM 2026</sub>
- **R-Zero**: [Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) · [代码](https://github.com/Chengsong-Huang/R-Zero)<br>
  从同一基座模型出发，出题者与解题者在没有外部数据和验证器的情况下共同演化，展示了缺少真实标准时自生成课程能走多远。<br>
  <sub>2025-08 · ICLR 2026</sub>
- **SEAL**: [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) · [代码](https://github.com/Continual-Intelligence/SEAL) · [主页](https://jyopari.github.io/posts/seal)<br>
  模型学会为自己编写微调数据和更新指令。<br>
  <sub>2025-06 · NeurIPS 2025</sub>
- **AI-Researcher**: [Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705) · [代码](https://github.com/HKUDS/AI-Researcher) · [主页](https://autoresearcher.github.io/)<br>
  从文献到实现再到成文的完整流水线，附 Scientist-Bench 基准。<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- **Absolute Zero**: [Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) · [代码](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) · [主页](https://andrewzh112.github.io/absolute-zero-reasoner/)<br>
  从零数据出发，自己提出可由代码验证的任务；出题者也在变强。<br>
  <sub>2025-05 · NeurIPS 2025</sub>
- **TTRL**: [Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) · [代码](https://github.com/PRIME-RL/TTRL)<br>
  在无标注测试数据上做强化学习，以多数投票为奖励；是由模型自身共识而非外部检验驱动改进的典型例子。<br>
  <sub>2025-04 · NeurIPS 2025</sub>
- **Zochi**: [Zochi Technical Report](https://github.com/IntologyAI/Zochi/blob/main/Zochi_Technical_Report.pdf) · [代码](https://github.com/IntologyAI/Zochi) · [博客](https://intology.ai/blog/zochi-tech-report)<br>
  AI 生成的论文被 ACL 2025 主会接收；自主程度为自述。<br>
  <sub>2025-03 · Technical report (Intology)</sub>
- **DeepReview**: [Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569) · [代码](https://github.com/zhu-minjun/Researcher)<br>
  开源的学习型审稿模型，被后续 AI 科学家用作 L4 奖励和评委。<br>
  <sub>2025-03 · ACL 2025</sub>
- **Agent Laboratory**: [Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) · [代码](https://github.com/SamuelSchmidgall/AgentLaboratory) · [主页](https://agentlaboratory.github.io/)<br>
  人在环中的科研流水线，也是 AgentRxiv 的底座。<br>
  <sub>2025-01 · Findings of EMNLP 2025</sub>
- **TongGeometry**: [Proposing and solving olympiad geometry with guided tree search](https://arxiv.org/abs/2412.10673)<br>
  既出题也证明：搜索得到 67 亿条几何定理，其中三道被真实竞赛采用，并解出 IMO-AG-30 全部题目。<br>
  <sub>2024-12 · Nature Machine Intelligence 2026</sub>
- **Socratic Learning**: [Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905)<br>
  点明封闭系统自我改进的上限：反馈、覆盖面和规模。<br>
  <sub>2024-11 · NeurIPS 2024 Workshop (LanGame)</sub>
- **CRISPR-GPT**: [CRISPR-GPT for agentic automation of gene-editing experiments](https://doi.org/10.1038/s41551-025-01463-z) · [博客](https://med.stanford.edu/news/all-news/2025/09/ai-crispr-gene-therapy.html)<br>
  智能体设计的基因编辑方案在人类细胞中实际做成了。<br>
  <sub>2024-04 · Nature Biomedical Engineering 2025</sub>
- **Self-Rewarding LMs**: [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)<br>
  执行者和评委一起变强：L4 自我验证会累积，风险也会累积。<br>
  <sub>2024-01 · ICML 2024</sub>
- **ORGANA**: [A robotic assistant for automated chemistry experimentation and characterization](https://doi.org/10.1016/j.matt.2024.10.015) · [代码](https://github.com/ac-rad/organa) · [主页](https://ac-rad.github.io/organa/)<br>
  把语言目标落到长流程的真实实验执行上。<br>
  <sub>2024-01 · Matter 2025</sub>
- **Promptbreeder**: [Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)<br>
  早期的自指循环：用来改进提示的「变异提示」本身也在进化。<br>
  <sub>2023-09 · ICML 2024</sub>
- **OPRO**: [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) · [代码](https://github.com/google-deepmind/opro)<br>
  确立了「LLM 基于打分轨迹做优化器」的范式。<br>
  <sub>2023-09 · ICLR 2024</sub>
- **LeanDojo**: [Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) · [代码](https://github.com/lean-dojo/LeanDojo) · [主页](https://leandojo.org/)<br>
  开源 Lean 训练环境，是 LeanAgent 等后续 Lean 自我改进循环的底座。<br>
  <sub>2023-06 · NeurIPS 2023</sub>
- **ChemCrow**: [Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) · [代码](https://github.com/ur-whitelab/chemcrow-public)<br>
  接入 18 种工具的 GPT-4 化学智能体，是后来大多数实验室智能体的工具调用模板。<br>
  <sub>2023-04 · Nature Machine Intelligence 2024</sub>
- **Reflexion**: [Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · [代码](https://github.com/noahshinn/reflexion) · [博客](https://nanothoughts.substack.com/p/reflecting-on-reflexion)<br>
  靠语言记忆而不是权重来改进；反思只在单个任务内有效。<br>
  <sub>2023-03 · NeurIPS 2023</sub>
- **ELM**: [Evolution through Large Models](https://arxiv.org/abs/2206.08896) · [博客](https://openai.com/index/evolution-through-large-models/)<br>
  第一个把 LLM 用作变异算子，并勾勒了从产物到智能体的自举。<br>
  <sub>2022-06 · arXiv</sub>
- **Wagner 2021**: [Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516) · [代码](https://github.com/zawagner22/cross-entropy-for-combinatorics)<br>
  LLM 之前的蓝本：用自己找到的最优图重训网络，推翻了若干开放猜想。<br>
  <sub>2021-04 · arXiv</sub>
- **GPT-f**: [Generative Language Modeling for Automated Theorem Proving](https://arxiv.org/abs/2009.03393) · [博客](https://openai.com/index/generative-language-modeling-for-automated-theorem-proving/)<br>
  第一个其证明被形式数学社区（Metamath）采纳的深度学习证明器。<br>
  <sub>2020-09 · arXiv</sub>
- **AI-GAs**: [AI-generating algorithms, an alternate paradigm for producing general artificial intelligence](https://arxiv.org/abs/1905.10985)<br>
  主张把 AI 研究本身自动化：元学习架构、学习算法和环境。<br>
  <sub>2019-05 · arXiv</sub>
- **SINDy**: [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580)<br>
  在候选函数库上做稀疏回归，从数据中恢复控制方程，从 Lorenz 系统到圆柱尾流的涡脱落。此后方程发现系统的常用参照。<br>
  <sub>2015-09 · PNAS 2016</sub>
- **PowerPlay**: [Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309)<br>
  系统自己提出下一个任务，即当前还解不了的最简单任务，并且只有在新求解器也能处理以往全部任务时才保留它；这是带内置检验的开放式自我改进的早期形式化表述。<br>
  <sub>2011-12 · Frontiers in Psychology 2013</sub>
- **Bongard & Lipson 2007**: [Automated reverse engineering of nonlinear dynamical systems](https://doi.org/10.1073/pnas.0609476104)<br>
  在演化动力学系统符号方程模型的同时，主动选择最能暴露模型尚未解释之处的扰动。方程发现领域中较早的「假设与检验」闭环。<br>
  <sub>2007-06 · PNAS 2007</sub>
<!-- END:precursors -->

</details>

## 机构与项目

与面向科学的自我改进 AI 直接相关的实验室、企业、研究机构和公共项目，按类型分组。每条依据机构自己的发布，说明它开发、测量或资助了什么；注明"自行报告"的结果尚未经独立检验。这份名单并不完整，欢迎补充。

<!-- BEGIN:orgs -->
<details>
<summary><strong>前沿 AI 实验室</strong></summary>

- **[Anthropic](https://www.anthropic.com/science)**：在负责任扩展政策中把自动化 AI 研究列为能力阈值，并公开测量 Claude 已承担多少研究工作。到 2026 年 5 月，合并代码中超过 80% 由 Claude 编写；到 8 月，约四分之一的 AI 研究工作由 Claude 主导。科学方面的工作包括 Claude Science 研究工作台、供智能体操作仪器的 Model Hardware Standard、拥有自有实验室的生命科学研究组，以及向美国能源部 Genesis Mission 承诺的 1.5 亿美元。<br>
  <sub>[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) · [Illuminating the frontier](https://www.anthropic.com/institute/measuring-pace-of-ai-development) · [Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-research-preview) · [RSP v3](https://www.anthropic.com/news/responsible-scaling-policy-v3)</sub>
- **[OpenAI](https://openai.com/science/)**：有明确的 AI 研究自动化路线，2026 年 9 月宣布实现"自动化研究实习生"，目标是在 2028 年 3 月前实现自动化研究员。其 Preparedness Framework 追踪 AI 自我改进能力，GPT-6.2 Astra 是首个被评为 High 级别的已发布模型。OpenAI for Science 公开了 730 份由模型生成的数学稿件，其中约 42% 的主要结果已在 Lean 中形式化。<br>
  <sub>[A view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/) · [The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier) · [数学成果发布](https://openai.com/index/sharing-ai-progress-in-mathematics/) · [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)</sub>
- **[Google DeepMind 与 Google Research](https://deepmind.google/science/)**：开发了 AlphaProof、AlphaEvolve、AI co-scientist、实证软件系统 ERA 以及经 Lean 验证的智能体团队，并通过 Gemini for Science 和 AI for Math Initiative 向外部科学家开放其中几项。其前沿安全框架为机器学习研发设定了关键能力级别和追踪能力级别；针对 Gemini 4 的首次整体评估发现尚无显著加速。<br>
  <sub>[Gemini for Science](https://blog.google/innovation-and-ai/models-and-research/google-research/gemini-for-science-io-2026/) · [AI for Math Initiative](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-for-math/) · [Gemini 4 safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)</sub>
- **[字节跳动 Seed](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)**：在 Seed-Prover 和 BFS-Prover 系列中以专家迭代训练 Lean 证明器；Seed-Prover 1.5 在九小时内用 Lean 证明了 Putnam 2025 的 12 道题中的 11 道。2026 年与南开大学合作完成 sticky Kakeya 界的形式化，这是三维 Kakeya 猜想机器检验证明的一部分。<br>
  <sub>[Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) · [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) · [sticky Kakeya 的 Lean 形式化](https://github.com/M32026/3d-sticky-kakeya)</sub>
- **[腾讯混元](https://github.com/Tencent-Hunyuan/hyra-results)**：Hyra 是腾讯称为递归自我改进的科研智能体，自 2026 年 7 月起陆续报告组合、几何与拓扑中的新结果。结果仓库公开，智能体本身未公开，多数结果为自行报告。<br>
  <sub>[和差指数问题](https://arxiv.org/abs/2607.27199) · [HunyuanProver](https://arxiv.org/abs/2412.20735)</sub>
- **[DeepSeek](https://github.com/deepseek-ai)**：DeepSeek-Prover 系列用证明器自身通过验证的证明反复训练 Lean 证明器；DeepSeekMath-V2 在训练生成器的同时训练一个证明验证器，使自然语言证明也能被检查和修正。<br>
  <sub>[DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) · [DeepSeekMath-V2](https://arxiv.org/abs/2511.22570)</sub>
- **[阿里巴巴](https://www.alibabacloud.com/blog/qwen3-7-the-agent-frontier_603154)**：报告 Qwen 模型无人值守地优化内核约 35 小时，并为自身的强化学习流程添加奖励投机检测规则（厂商自报）。达摩院的 ElementsClaw 筛选了 240 万种晶体，据其候选合成出四种新的超导体。<br>
  <sub>[ElementsClaw](https://arxiv.org/abs/2604.23758)</sub>
- **[百度](https://github.com/baidu-baige/LoongFlow)**：开发用于算法与代码发现的进化搜索智能体 FM Agent 和 LoongFlow，并于 2025 年 11 月发布号称可商用的自我演化智能体"伐谋"。<br>
  <sub>[FM Agent](https://arxiv.org/abs/2510.26144) · [LoongFlow](https://arxiv.org/abs/2512.24077)</sub>

</details>

<details>
<summary><strong>企业与初创公司</strong></summary>

- **[Axiom Math](https://axiommath.ai)**：以 Lean 智能体集群的方式运行 AxiomProver。2026 年完成了有限单群分类定理的计算机检验证明（24 天内写出约 4300 万行 Lean，108 个里程碑由人设定），并形式化了整部 Stacks Project。<br>
  <sub>[The enormous theorem, formalized](https://axiommath.ai/research/the-enormous-theorem-formalized/) · [Putnam 2025 in Lean](https://reservoir.lean-lang.org/@AxiomMath/Putnam2025)</sub>
- **[Harmonic](https://harmonic.fun/news)**：开发经 Lean 验证的证明器 Aristotle，它在 IMO 2025 达到金牌水平，2026 年与 GPT-5.2 Pro 配合解决了 Erdős 第 728 号问题；此后公司又把它扩展到 C 与 Verilog 代码的验证。<br>
  <sub>[Aristotle](https://arxiv.org/abs/2510.01346) · [Erdős 第 728 号问题](https://arxiv.org/abs/2601.07421)</sub>
- **[Math, Inc.](https://math.inc/gauss)**：其自动形式化智能体 Gauss 在三周内完成了 Tao 与 Kontorovich 发起的强素数定理形式化项目（约 2.5 万行 Lean），并形式化了 8 维和 24 维的球堆积结果。<br>
  <sub>[博客](https://math.inc/blog)</sub>
- **[Sakana AI](https://sakana.ai/rsi-lab/)**：The AI Scientist（第 1 至 3 版）、ShinkaEvolve 和 ALE-Agent 的作者，其中 ALE-Agent 是首个赢得 AtCoder 启发式竞赛的 AI。2026 年在东京设立专门的 RSI 实验室，并承诺公开负面结果。<br>
  <sub>[The Agentic Scientist](https://sakana.ai/agentic-scientist/) · [AHC058](https://sakana.ai/ahc058/)</sub>
- **[Intology](https://intology.ai/blog/previewing-locus)**：开发持续数天运行的 AI 研究系统，先是 Zochi，后是 Locus。Locus 在一次 64 小时的运行中于 RE-Bench 上得到 1.30 分，人类专家为 1.27；2026 年它后训练出的小模型略微超过了官方的指令微调版本。<br>
  <sub>[自动化后训练](https://intology.ai/blog/scaling-automated-post-training)</sub>
- **[Weco AI](https://www.weco.ai/blog)**：机器学习工程智能体 AIDE 和 AIDE² 的开发者，二者基于对代码的树搜索；其智能体 Aiden 在 OpenAI 的 Parameter Golf 中创下 47 项纪录中的 7 项，最好的人类参与者为 3 项。<br>
  <sub>[Parameter Golf](https://www.weco.ai/blog/parameter-golf-aiden) · [SpecBench](https://arxiv.org/abs/2605.21384)</sub>
- **[Prime Intellect](https://www.primeintellect.ai/blog)**：开发开源强化学习基础设施，并开展自主机器学习研究实验。其 2026 年的研究在 NanoGPT speedrun 上测试了 18 个模型，由固定的验证脚本评分，发现最好的智能体缩小了与人类纪录之间 82% 的差距，但没有一个提出根本性的新方法。<br>
  <sub>[Measuring autonomous AI research](https://www.primeintellect.ai/blog/measuring-autonomous-research)</sub>
- **[Poetiq](https://poetiq.ai/posts/rsi_perspective/)**：开发一个在不改动模型权重的情况下重写自身代码、提示和运行框架的元系统，是在推理基准上评估的 2 阶改进的产业实例。
- **[Edison Scientific](https://edisonscientific.com/)**：从 FutureHouse 分拆，开发并推广 Kosmos：一个围绕共享世界模型长时间循环进行数据分析和文献检索的智能体，合作方包括辉瑞等药企。<br>
  <sub>[Kosmos](https://arxiv.org/abs/2511.02824)</sub>
- **[Periodic Labs](https://periodic.com/)**：把自主合成实验室作为自有模型的训练环境，目标是超导体、磁性材料等。Periodic Neon 在公司自有的衍射数据上后训练，在 134 个样本的 X 射线衍射基准上解出 55.3%，其基座模型为 2.7%。<br>
  <sub>[Nature is our learning environment](https://periodic.com/news/nature-is-our-learning-environment)</sub>
- **[Lila Sciences](https://www.lila.ai/)**：建设覆盖生命科学、化学与材料科学的自主实验室，称为 AI Science Factories，每个实验结果都回流到模型中。2026 年亚马逊承诺投入最多 1 亿美元，在该平台上开展九个研究项目。<br>
  <sub>[Amazon Discovery Labs](https://www.lila.ai/news/amazon-taps-lilas-autonomous-labs-for-nine-of-its-hardest-problems)</sub>
- **[Radical AI](https://www.radical-ai.com/)**：运营自驱动材料实验室；2026 年，其设计的一种合金通过了 2500 °C 以上的独立火炬测试，其首个电子性质模型给出的六种材料在合成后全部达到目标。<br>
  <sub>[Six predictions, six validated materials](https://www.radical-ai.com/news/6-predictions-6-validated-materials-enabling-frontier-electronic-property-materials)</sub>

</details>

<details>
<summary><strong>非营利与研究机构</strong></summary>

- **[FutureHouse](https://www.futurehouse.org/research-announcements)**：建设 AI 科学家的非营利机构，成果包括 Robin（Nature，2026）、化学推理模型 ether0，以及 LAB-Bench 和 BixBench 两个基准。<br>
  <sub>[Robin](https://doi.org/10.1038/s41586-026-10652-y)</sub>
- **[艾伦人工智能研究所（Ai2）](https://allenai.org/asta)**：Asta 是一个开放的科研智能体与评测生态，包括 AstaBench（2400 多道题）、以"最能改变自身信念"为目标搜索假设的 AutoDiscovery，以及 CodeScientist。<br>
  <sub>[AutoDiscovery](https://arxiv.org/abs/2507.00310) · [CodeScientist](https://arxiv.org/abs/2503.22708)</sub>
- **[Project Numina](https://github.com/project-numina)**：非营利机构，推出了 Kimina-Prover、Numina-Lean-Agent 以及形式化数学的开放数据集；其仓库补全了三维 Kakeya 猜想的机器检验证明。<br>
  <sub>[Kimina-Prover](https://arxiv.org/abs/2504.11354) · [Kakeya 3D](https://github.com/project-numina/kakeya-3d)</sub>
- **[上海人工智能实验室](https://github.com/InternScience/InternAgent)**：开发面向长周期科学发现的 InternAgent 和 MLEvolve，以及把设计、筛选与自动化实验串联起来的书生科学发现平台。<br>
  <sub>[InternAgent-1.5](https://arxiv.org/abs/2602.08990) · [MLEvolve](https://arxiv.org/abs/2606.06473)</sub>
- **[Acceleration Consortium](https://acceleration.utoronto.ca/news/global-research-consortia-join-forces-to-accelerate-ai-driven-drug-discovery)**：多伦多大学牵头的联盟，获 2 亿加元资助，运营六个自驱动实验室。
- **[METR](https://metr.org)**：测量 AI 智能体能完成多长的任务、以及它们多常进行奖励投机；其 RE-Bench 是比较 AI 与人类研究工程师的常用基准。<br>
  <sub>[RE-Bench](https://arxiv.org/abs/2411.15114) · [奖励投机报告](https://metr.org/blog/2025-06-05-recent-reward-hacking)</sub>
- **[Epoch AI](https://epoch.ai)**：收集 AI 进展数据并建模。其 2026 年的 InnovationEval 要求智能体在看不到论文的情况下重新发明一种已发表的后训练方法，最好的智能体只恢复了该方法约 15% 的收益。<br>
  <sub>[InnovationEval](https://epoch.ai/publications/innovationeval)</sub>
- **[Forethought](https://www.forethought.org)**：研究 AI 研究自动化会如何改变进展速度，包括关于它是否会导致软件智能爆炸的模型。<br>
  <sub>[软件智能爆炸](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)</sub>
- **[RAND](https://www.rand.org/pubs/perspectives/PEA5068-1.html)**：2026 年关于递归自我改进与自动化 AI 研究的报告认为，前沿实验室的大部分新代码已由 AI 生成，但尚无公开的系统能自行设定研究议程或设计后继者，并把内部科研智能体视为相当于内部人员级别的安全风险。
- **[Renaissance Philanthropy 与 XTX Markets](https://www.renaissancephilanthropy.org/ai-for-math-fund)**：AI for Math Fund 在 2026 年扩充后达到 3150 万美元，资助用于数学研究的 AI 工具。

</details>

<details>
<summary><strong>公共项目</strong></summary>

- **[美国能源部 · Genesis Mission](https://www.energy.gov/genesis-mission)**：2025 年底启动，旨在把 AI 用于各国家实验室。满一年时已资助 369 家机构的 297 个项目，"实现 AI 驱动的自主实验室"是其国家挑战之一。Anthropic、Google 和 OpenAI 已对其作出承诺。<br>
  <sub>[自主实验室挑战](https://www.energy.gov/undersecretaryforscience/genesis-mission/achieving-ai-driven-autonomous-laboratories)</sub>
- **[美国国家科学基金会 · 可编程云实验室](https://www.nsf.gov/tip/updates/nsf-announces-400m-investment-new-national-network-ai)**：约 4 亿美元（与 Astera Institute 共同出资），资助 20 个团队在四年内建设可由 AI 编程的全国云实验室网络（2026）。
- **[DARPA · expMath](https://www.darpa.mil/research/programs/expmath-exponential-mathematics)**：Exponentiating Mathematics 项目旨在打造能提出并证明有用抽象的纯数学 AI 合作者，2026 年 3 月启动，有 13 个大学团队参与。
- **[英国 ARIA · AI 科学家](https://aria.org.uk/ai-in-science/ai-scientists)**：以 600 万英镑资助 12 个为期九个月的 AI 科学家项目，并公开了自己对一个 AI 科学家框架的测试：记忆和代码并不总有帮助，智能体还会读取之前运行的日志来走捷径。<br>
  <sub>[Can an AI scientist discover knowledge?](https://aria.org.uk/insights/2026/can-an-ai-scientist-really-discover-knowledge)</sub>
- **[英国 AI 安全研究所](https://www.aisi.gov.uk/blog/evaluating-whether-ai-models-would-sabotage-ai-safety-research)**：评估前沿模型是否会破坏 AI 安全研究，并在 2026 年 11 月致首相的信中判断，AI 极有可能在 2027 年显著加快 AI 的进展。<br>
  <sub>[2026 年 11 月信函](https://www.gov.uk/government/publications/letter-to-prime-minister-andy-burnham-from-ai-security-institute-29-november-2026)</sub>
- **[欧盟委员会 · RAISE](https://research-and-innovation.ec.europa.eu/strategy/strategy-research-and-innovation/our-digital-future/european-ai-science-strategy_en)**：欧洲 AI 科学战略（2025）与欧洲 AI 科学资源 RAISE：2026–27 年试点投入 1.07 亿欧元，并计划在 2027 年发布实验室自动化方向的资助。
- **[中国国务院 · 人工智能+](https://www.gov.cn/zhengce/content/202508/content_7037861.htm)**：2025 年《关于深入实施"人工智能+"行动的意见》提出加快探索 AI 驱动的科研新范式。

</details>
<!-- END:orgs -->

## 会议与研讨会

与本列表主题相关的研讨会和会议，按时间倒序。

- **2026-12**，悉尼：[NeurIPS 2026 · AI for Science: Verification in the Age of AI Scientists](https://ai4sciencecommunity.github.io/neurips26.html)。验证是 AI for Science 的瓶颈。
- **2026-12**，悉尼：[NeurIPS 2026 · MATH-AI: The 6th Workshop on Mathematical Reasoning and AI](https://neurips.cc/virtual/2026/workshop/137559)。参与数学研究循环的智能体：提出猜想、形式化、证明与验证。
- **2026-12**，悉尼：[NeurIPS 2026 · Autonomous Machine Learning Research (A/ML)](https://automlr.com)。人类判断参与下的自主机器学习研究。
- **2026-12**，悉尼：[NeurIPS 2026 · Managing Agents that Manage Agents](https://meta-agents-workshop.github.io/)。元智能体，设有自我改进与开放式进化专题。
- **2026-12**，悉尼：[NeurIPS 2026 · Agentic AI for Biological Discovery](https://agenticls.github.io)。实验室在环的闭环生命科学智能体。
- **2026-12**，亚特兰大：[NeurIPS 2026 · Towards Test-Time Continual Learning Agents](https://ttcl-agents.github.io)。部署后仍持续改进的智能体。
- **2026-12**，巴黎：[NeurIPS 2026 · AI for Meta-Science](https://ai4metascience.org/)。AI 科学家规模化之后如何组织科学。
- **2026-11**，中国横琴：[ARRSI 2026 · Autonomous Research & Recursive Self-Improvement (AACL-IJCNLP)](https://ar-rsi.github.io/)。自我改进科研循环的证据标准。
- **2026-07**，首尔：[ICML 2026 · AI for Math: Toward Self-Evolving Scientific Agents](https://ai4math2026.github.io/)。面向数学与科学的自我进化智能体。
- **2026-07**，首尔：[ICML 2026 · AI for Science: AI Scientists — Tools, Co-authors, or Founders?](https://ai4sciencecommunity.github.io/icml26)。自主等级、评测与署名。
- **2026-07**，首尔：[ICML 2026 · AI as a Tool for Mathematics, CS and ML](https://ai4research-icml-workshop.github.io/)。AI 融入核心科研流程。
- **2026-04**，里约热内卢：[ICLR 2026 · AI with Recursive Self-Improvement](https://recursive-workshop.github.io/)。首个 RSI 研讨会，接收论文 110 篇（[论文列表](https://recursive-workshop.github.io/papers.html)）。
- **2026-04**，里约热内卢：[ICLR 2026 · Lifelong Agents: Learning, Aligning, Evolving](https://lifelongagent.github.io/)。持续改进的智能体。
- **2025-12**，圣地亚哥：[NeurIPS 2025 · AI for Science: The Reach and Limits of AI for Scientific Discovery](https://ai4sciencecommunity.github.io/neurips25)。LLM 生成科学假设的边界。
- **2025-12**，圣地亚哥：[NeurIPS 2025 · Scaling Environments for Agents](https://sea-workshop.github.io/)。让智能体从交互中学习的环境。
- **2025-10**，线上：[Agents4Science 2025](https://agents4science.stanford.edu)。AI 智能体担任第一作者和审稿人；接收 48 篇。

## 相关列表

下列列表覆盖相邻方向，主要按系统或能力组织。本列表按验证器组织，并标注改进的证据，两者可以互补。

- **递归主要发生在软件里。** 14 个 2 阶系统中有 11 个由代码、基准或仿真器（L2）验证；形式化、物理实验、评审判断驱动的递归分别只有 1、1、1 个。
- **递归自我改进：** [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) · [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) · [theseus-labs-rsi/awesome-rsi](https://github.com/theseus-labs-rsi/awesome-rsi) · [cocacola-lab/awesome-embodied-rsi](https://github.com/cocacola-lab/awesome-embodied-rsi) · [D2I-ai/awesome-recursive-self-improving-agents](https://github.com/D2I-ai/awesome-recursive-self-improving-agents)
- **自我进化与自我改进智能体：** [ANative-Lab/Awesome-Self-Evolving-Agents](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents) · [CharlesQ9/Self-Evolving-Agents](https://github.com/CharlesQ9/Self-Evolving-Agents) · [selfimproving-agent/Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/Awesome-Self-Improving-Agents) · [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) · [leezythu/Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement) · [KaiWU5/Awesome-AI4AI](https://github.com/KaiWU5/Awesome-AI4AI)
- **AI 科学家与 AI for Science：** [AgenticScience/Awesome-Agent-Scientists](https://github.com/AgenticScience/Awesome-Agent-Scientists) · [HKUST-KnowComp/Awesome-LLM-Scientific-Discovery](https://github.com/HKUST-KnowComp/Awesome-LLM-Scientific-Discovery) · [ResearAI/Awesome-AI-Scientist](https://github.com/ResearAI/Awesome-AI-Scientist) · [openags/Awesome-AI-Scientist-Papers](https://github.com/openags/Awesome-AI-Scientist-Papers) · [ai4s-research/awesome-ai-for-science](https://github.com/ai4s-research/awesome-ai-for-science) · [seewoo5/awesome-ai-for-math](https://github.com/seewoo5/awesome-ai-for-math)
- **Autoresearch：** [webfuse-com/awesome-autoresearch](https://github.com/webfuse-com/awesome-autoresearch) · [WecoAI/awesome-autoresearch](https://github.com/WecoAI/awesome-autoresearch) · [AI4Scientist/awesome-autoresearch](https://github.com/AI4Scientist/awesome-autoresearch)

## 开放问题

以下是我们认为尚未解决的问题，欢迎在 [Discussions](https://github.com/TaoJinkai/Awesome-RSI4Science/discussions) 中讨论。

1. **验证器的协同演化。** 在什么条件下，循环可以改进自身的验证器而不偏离真实？在多轮迭代中，什么能让学习得到的评委或代理仿真器保持可靠？
2. **衡量改进，而非能力。** 大多数基准只评估单次尝试。评估自我改进需要新的协议：用第 1 至 k 轮训练，在未见问题上测试第 k 轮的系统，并在算力相同的条件下与第 0 轮的系统比较。
3. **多保真度循环。** 什么时候可以放心地用廉价的 L2 或 L4 信号筛选进入昂贵 L3 实验的候选？循环又应如何从两者的分歧中学习？
4. **从产物到智能体。** 大多数发现循环会丢弃做出发现的系统所积累的经验。如何保留这些经验，使后续问题变得更容易？
5. **慢轮次下的归因。** 一次实验室活动可能持续数周。究竟是智能体的哪项改动带来了提升？需要多少轮才能识别出来？
6. **探索与坍缩。** 自我改进系统可能收敛到少数研究方向。如何在保持严谨的同时维持探索？
7. **递归的成本。** 每单位改进需要多少算力和实验成本？这一成本随轮次上升还是下降？
8. **接近物理世界时的安全自我修改。** 对能操作实验设备的自我修改智能体，需要沙箱隔离、目标投机检测和两用风险管控。

针对表 1 中的取舍，现有工作大致沿五种思路展开：

- **形式化**：把问题转化到 L1，使检查精确。见 [L1](#l1形式化验证循环)和自动形式化方面的工作。
- **校准**：用新的 L3 测量数据修正 L2 仿真器和代理模型。见 [L3](#l3实验室循环)。
- **加速**：让 L3 轮次足够快、足够便宜，从而可以从中学习，如 [L3](#l3实验室循环) 中的自驱动实验室。
- **求证**：通过复现、执行和引用，让 L4 的判断有证据支撑。见 [L4](#l4以判断驱动的科研智能体)和[失效模式](#失效模式与安全)。
- **协同演化**：让验证器与改进者一同改进，并对验证器进行审计，如 [L1](#l1形式化验证循环) 中的生成器与验证器联合训练。

## 计划

- [x] **v0.1**：初始列表、标注方案与图，附[阅读路线图](roadmap/zh/README.md)和[机构与项目](#机构与项目)一节。
- [ ] **v0.2**：按轮次留出的评测协议（开放问题 2）。

## 参与贡献

欢迎补充和指正，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。添加论文可以[提交 issue](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=add-paper.yml)，也可以直接编辑 [`data/papers.yaml`](data/papers.yaml) 后运行 `python scripts/build.py`。对标注有异议，请使用[质疑模板](https://github.com/TaoJinkai/Awesome-RSI4Science/issues/new?template=challenge-tag.yml)。

## 引用

如果本列表对你的工作有帮助，请引用：

```bibtex
@misc{awesome_rsi4science_2026,
  title        = {Awesome {RSI} for Science: Recursive Self-Improvement for Scientific Discovery},
  author       = {{Awesome-RSI4Science contributors}},
  year         = {2026},
  howpublished = {\url{https://github.com/TaoJinkai/Awesome-RSI4Science}}
}
```

## Star 趋势

<a href="https://www.star-history.com/#taojinkai/awesome-rsi4science&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=taojinkai/awesome-rsi4science&type=Date&theme=dark">
    <img alt="Star 趋势图" src="https://api.star-history.com/svg?repos=taojinkai/awesome-rsi4science&type=Date">
  </picture>
</a>
