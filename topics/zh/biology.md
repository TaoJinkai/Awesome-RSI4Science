# 生物

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../biology.md)

[主列表](../../README_zh.md)中有 33 条标注为生物。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [代码](https://github.com/test-time-training/discover) · [主页](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b 对每个问题做 RL：在 Erdős 重叠问题、GPUMode 内核（最高 2 倍）、AtCoder、单细胞去噪上刷新 SOTA。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、生物 · 证据 ●（图 1；表 4）</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [代码](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  把方程骨架写成程序、用数据拟合参数；在 4 个基准上超过符号回归基线，分布外尤其明显。<br>
  <sub>2024-04 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、生物、材料 · 证据 ○</sub>
- **Virtual Cell Campaign**: [Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign](https://arxiv.org/abs/2611.37759)<br>
  历时一个月的自动研究，人类每天只发几条消息引导：验证分数从 0.104 升到 0.234，测试榜排名前 12.6%，花费约 7,700 美元；为限量使用的官方评分器学到的代理评分器（相关系数 0.24→0.8）让分数得以持续上升。<br>
  <sub>2026-11 · arXiv · 1 阶（智能体） · 改进：代码/框架、验证器 · 半闭环 · 生物 · 证据 ●（图 2a；表 1）</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  生成、分析、化简、评审四个 agent 按评估反馈分工，用 Llama-3.1-8B 把 LLM-SRBench 合成题准确率从 25.8% 提到 48.3%；把搜索轨迹蒸馏进 Qwen3-4B 后，其准确率从 24.6% 升到 38.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、权重 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [代码](https://github.com/Phoinikas03/FunctionEvolve)<br>
  在 LLM 引导下进化表达式树，并按结构拟合系数；在 LLM-SRBench 合成题中精确还原 129 个方程里的 107 个，首选答案的还原率是此前最好结果的 3.6 倍。<br>
  <sub>2026-06 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [代码](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  把提出方程与调控搜索分开，配以自适应算子、诊断工具和反思记忆；在 LLM-SRBench 各领域超过基于 LLM 的符号回归基线，只用常规采样预算的 40%。<br>
  <sub>2026-06 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [代码](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  LLM 提出候选机制，挑选最能区分它们的模拟实验，再据结果修正；NewtonBench 符号准确率 67.6%，样本效率是最强基线的 2–5 倍。<br>
  <sub>2026-05 · COLM 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物 · 证据 ○</sub>
- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [代码](https://github.com/DrShushen/IGSR)<br>
  LLM 提出基函数项，按每一项对留出集精度的边际贡献打分，并在树搜索中剪枝；发现 DNA 甲基化与 RNA 聚合酶 II 暂停之间的联系，随后的湿实验支持了这一结果。<br>
  <sub>2026-05 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 生物、医学 · 证据 ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [代码](https://github.com/wq-will/SimpleTES)<br>
  结构化的评估驱动测试时搜索让反馈信号逐步累积，再按轨迹最终结果做后训练：得到误差更低的全脑神经活动预测器、已报道最快的 TriMul 内核，并在留出的数学问题上提升。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、物理、生物 · 证据 ●（图 6j；图 6l）</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [代码](https://github.com/szczurek-lab/jsi)<br>
  生成器与代理评估器联合模型在高分样本上迭代自我微调；在小预算下的对接和抗菌肽任务上超过 SOTA。<br>
  <sub>2026-02 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 化学、生物 · 证据 ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [博客](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% 的陈述被判为准确；有价值发现数随循环次数线性增长（至 20 轮）；7 项重点发现。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：世界模型、产物 · 闭环 · 生物、材料、通用 · 证据 ●（图 1e；图 1f）</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [代码](https://github.com/liugangcode/deepevolve)<br>
  在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、材料、数学 · 证据 ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [主页](https://google-research.github.io/era/) · [博客](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  以质量指标为目标、由 LLM 引导的科研代码树搜索：在公开榜单上 40 种单细胞整合方法超过最好的人类方法；14 个 COVID-19 住院预测模型优于 CDC 集成模型。<br>
  <sub>2025-09 · Nature 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 生物、医学、地球 · 证据 ●（图 2b；扩展数据图 2）</sub>
- **STELLA**: [Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004) · [代码](https://github.com/zaixizhang/STELLA) · [主页](https://stella-agent.app/)<br>
  随经验积累，HLE 生物医学准确率接近翻倍（约 26%）；LAB-Bench DBQA 54%，LitQA 63%。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：提示/策略、技能/工具 · 闭环 · 生物 · 证据 ○</sub>
- **PerTurboAgent**: [An LLM-based Agent for Designing Iterative Perturb-Seq Experiments](https://proceedings.mlr.press/v311/hao25b.html)<br>
  LLM 智能体结合表达分析、生物学知识和累计反馈，逐轮选择基因扰动集合，在 Perturb-seq 回溯评估中优于智能体与主动学习基线。<br>
  <sub>2025-05 · MLCB 2025 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物 · 证据 ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [代码](https://github.com/InternScience/InternAgent) · [主页](https://discovery.intern-ai.org.cn/)<br>
  12 个任务；反应产率 12 小时内 27.6%→35.4%；增强子活性 4 小时内 0.65→0.79。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、CS/ML · 证据 ○</sub>
- **BioDiscoveryAgent**: [An AI Agent for Designing Genetic Perturbation Experiments](https://arxiv.org/abs/2405.17631) · [代码](https://github.com/snap-stanford/BioDiscoveryAgent)<br>
  LLM 根据累计反馈逐轮选择基因扰动；在六个数据集的回溯评估中，相比贝叶斯优化基线，相关命中数量平均增加 21%。<br>
  <sub>2024-05 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ○</sub>

## L3：实验室循环

- ★ **Adam**: [The Automation of Science](https://doi.org/10.1126/science.1165620) · [博客](https://www.aber.ac.uk/en/news/archive/2009/april/title-77781-en.html)<br>
  机器人自主提出并检验 20 个酵母基因功能假设（13 个孤儿酶）；结论经人工确认。<br>
  <sub>2009-04 · Science 2009 · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ●</sub>
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [代码](https://github.com/AndyGao6186/LabEvolver) · [主页](https://andygao6186.github.io/LabEvolver/)<br>
  把实验轨迹提炼成可复用技能：pH 调节时间 −48.2%，安全闸拦截 −60.0%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 半闭环 · 化学、生物 · 证据 ●（图 4a；表 2）</sub>
- **GPT-5 autonomous lab**: [Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](https://doi.org/10.64898/2026.02.05.703998) · [博客](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/)<br>
  6 个闭环周期、580 块板上 3.6 万多个反应配方；蛋白生产成本下降约 40%。<br>
  <sub>2026-02 · bioRxiv · 0 阶（产物） · 改进：产物 · 闭环 · 生物 · 证据 ●</sub>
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
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [代码](https://github.com/zou-group/virtual-lab) · [博客](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  智能体团队自建设计流程，设计出 92 个纳米抗体；其中两个能结合 JN.1/KP.3 及原始刺突蛋白。<br>
  <sub>2024-11 · Nature 2025 · 0 阶（产物） · 改进：产物、代码/框架 · 开环 · 生物、医学 · 证据 ○</sub>
- **ALDE**: [Active learning-assisted directed evolution](https://doi.org/10.1038/s41467-025-55987-8) · [代码](https://github.com/jsunn-y/ALDE)<br>
  从初始随机蛋白质变体库出发，经过两轮模型指导的湿实验，将目标环丙烷化产物的收率从 12% 提高至 93%。<br>
  <sub>2024-07 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 生物 · 证据 ●（图 3D；图 3E；图 3F；补充图 S30b）</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [代码](https://github.com/tansey-lab/batchie)<br>
  贝叶斯主动学习指导了 15 轮前瞻性药物组合筛选，测试约 140 万种实验组合中的 4%，对未见组合反应的预测与实测值的 Pearson 相关系数为 0.91。<br>
  <sub>2023-12 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 生物、医学 · 证据 ●（图 3；补充图 3d；图 4e）</sub>
- **SAMPLE**: [Self-driving laboratories to autonomously navigate the protein fitness landscape](https://doi.org/10.1038/s44286-023-00002-4) · [博客](https://www.glbrc.org/news/self-driving-lab-speeds-protein-discovery-process)<br>
  四个自主智能体都收敛到比起点耐热至少 12 °C 的糖苷水解酶。<br>
  <sub>2023-05 · Nature Chemical Engineering 2024 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物 · 证据 ●（图 3a；图 5a）</sub>
- **BacterAI**: [BacterAI maps microbial metabolism without prior knowledge](https://doi.org/10.1038/s41564-023-01376-0) · [代码](https://github.com/jensenlab/BacterAI)<br>
  从零学会两种链球菌的氨基酸需求；迁移学习加快了新培养基设计（最多 39 种成分）。<br>
  <sub>2023-05 · Nature Microbiology 2023 · 1 阶（智能体） · 改进：世界模型、权重 · 闭环 · 生物 · 证据 ●</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [博客](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  以 QSAR 学习驱动的筛选循环在经济性上胜过常规筛选；发现 TNP-470 抑制间日疟原虫 DHFR。<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物、医学 · 证据 ●（图 7；图 8）</sub>

## L4：以判断驱动的科研智能体

- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [博客](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  锦标赛 Elo 与假设质量随测试时算力上升；AML 药物重定位候选经体外实验验证。<br>
  <sub>2025-02 · Nature 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 生物、医学 · 证据 ●（图 2a；图 2b）</sub>
- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [代码](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1（Claude-4.5 底座；此前最好 66.9，底座不同）；消融只覆盖双循环和 SFT/RL，技能自我进化从未被实验检验。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 生物、化学、材料 · 证据 ○</sub>
