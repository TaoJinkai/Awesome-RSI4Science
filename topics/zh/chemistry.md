# 化学

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../chemistry.md)

[主列表](../../README_zh.md)中有 42 条标注为化学。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  根据实验偏差修改电池模型的机理和方程，并把学到的研究流程用到相关任务上；析锂起始点预测误差 1.79% SOC，行车工况电压 RMSE 7.62 mV；45 组配对实验中，模型与物理错误从 33 次降到 21 次。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：产物、记忆、技能/工具 · 闭环 · 化学、材料 · 证据 ●（图 4b；表 8）</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  共同进化的代理评估器以少 59.1% 的真实仿真调用达到基线 99% 的提升（5 个任务）。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · 物理、化学、CS/ML · 证据 ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  生成、分析、化简、评审四个 agent 按评估反馈分工，用 Llama-3.1-8B 把 LLM-SRBench 合成题准确率从 25.8% 提到 48.3%；把搜索轨迹蒸馏进 Qwen3-4B 后，其准确率从 24.6% 升到 38.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、权重 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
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
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [代码](https://github.com/szczurek-lab/jsi)<br>
  生成器与代理评估器联合模型在高分样本上迭代自我微调；在小预算下的对接和抗菌肽任务上超过 SOTA。<br>
  <sub>2026-02 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 化学、生物 · 证据 ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [代码](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  测试时从空工具库起步，GPT-3.5 在 SciBench 上准确率 0.45，最强基线为 0.37；在 1590 题的 SciEvo 上为 0.62，基线为 0.56。<br>
  <sub>2026-01 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、化学、数学、材料 · 证据 ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [代码](https://github.com/CederGroupHub/CASCADE)<br>
  智能体把工具使用沉淀为可共享的技能：在 116 个材料与化学研究任务上用 GPT-5 达到 93.3%，去掉演化机制只有 35.4%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 材料、化学 · 证据 ○</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [代码](https://github.com/GAIR-NLP/SR-Scientist)<br>
  LLM 自行分析数据、把方程写成代码提交评估并长程修改，再用强化学习进一步训练：在四个学科上比基线高 6–35 个百分点，并能泛化到域外数据。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理、化学、材料 · 证据 ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [代码](https://github.com/liugangcode/deepevolve)<br>
  在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、材料、数学 · 证据 ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [代码](https://github.com/InternScience/InternAgent) · [主页](https://discovery.intern-ai.org.cn/)<br>
  12 个任务；反应产率 12 小时内 27.6%→35.4%；增强子活性 4 小时内 0.65→0.79。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、CS/ML · 证据 ○</sub>
- **ChemAgent**: [Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590) · [代码](https://github.com/gersteinlab/chemagent)<br>
  自我更新的记忆库在四个 SciBench 化学数据集上最多带来 +46%（GPT-4）。<br>
  <sub>2025-01 · ICLR 2025 · 1 阶（智能体） · 改进：记忆 · 闭环 · 化学 · 证据 ○</sub>
- **LLM-EO**: [Generative Design of Functional Metal Complexes Utilizing the Internal Knowledge of Large Language Models](https://arxiv.org/abs/2410.18136)<br>
  以 LLM 充当进化算子，在 137 万个用 xTB 计算性质的 Pd(II) 配合物中搜索：200 次提议找到 HOMO-LUMO 能隙前 20 名中的 8 个，遗传算法和随机搜索没有一个进入前 200。<br>
  <sub>2024-10 · JACS 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
- **MolLEO**: [Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976) · [代码](https://github.com/zoom-wang112358/MOLLEO) · [主页](https://molleo.github.io/)<br>
  LLM 交叉/变异在性质优化、重发现和 EGFR 对接任务上以更少的预言机调用超过 Graph-GA。<br>
  <sub>2024-06 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [代码](https://github.com/PingchuanMa/SGA)<br>
  LLM 提出离散假设（本构方程或分子结构），可微仿真拟合其中的连续参数；这一循环得到的本构定律和分子设计与人类的惯常设想不同，但经分析是合理的。<br>
  <sub>2024-05 · ICML 2024 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学 · 证据 ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  贝叶斯主动学习结合第一性原理单重态-三重态能隙计算，在 700 多万个分子中筛选，模型误差降到 0.090 eV，给出 5357 个候选；合成的 4 个与商用光敏剂相当或更好。<br>
  <sub>2021-11 · JACS 2021 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○</sub>

## L3：实验室循环

- ★ **Coscientist**: [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [代码](https://github.com/gomesgroup/coscientist) · [博客](https://www.cmu.edu/news/stories/archives/2023/december/cmu-designed-artificially-intelligent-coscientist-automates-scientific-discovery)<br>
  GPT-4 读硬件文档、写代码，在移液工作站和云实验室上完成 Suzuki/Sonogashira 偶联。<br>
  <sub>2023-12 · Nature 2023 · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 化学 · 证据 ○</sub>
- ★ **Mobile robotic chemist**: [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [博客](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/)<br>
  8 天 688 次自主实验，找到的光催化剂配方活性是初始配方的 6 倍。<br>
  <sub>2020-07 · Nature 2020 · 0 阶（产物） · 改进：产物 · 闭环 · 化学、材料 · 证据 ●（图 3）</sub>
- **LabApprentice**: [Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)<br>
  跨运行积累的技能库让智能体–机器人用时减少 22–59%；空技能库对照组用时是 1.3–3.5 倍。<br>
  <sub>2026-11 · arXiv · 2 阶（改进者） · 改进：技能/工具、代码/框架、记忆 · 闭环 · 化学、材料 · 证据 ●（表 2；图 1）</sub>
- **FLEX**: [Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689) · [代码](https://github.com/AI4QC/FLEX)<br>
  LLM 从 24,327 个候选中挑选电池添加剂，专家决定测试哪些，结果不经重训直接反馈：两种添加剂在 4.7 V 下循环 80 次后容量保持率至少 78.9%，基础电解液为 11.3%。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 半闭环 · 化学、材料 · 证据 ○</sub>
- **Zhao et al. 2026**: [Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](https://doi.org/10.1021/jacs.6c13252)<br>
  LLM 融合三个领域的文献，提出氢键微环境假设，并在自动化平台上经六轮闭环修正：共 31 种 Pt@UiO-67 变体，最佳产氢速率 2.33 mmol/g/h，是母体 MOF 的 36 倍。<br>
  <sub>2026-09 · JACS 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 材料、化学 · 证据 ○</sub>
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [代码](https://github.com/AndyGao6186/LabEvolver) · [主页](https://andygao6186.github.io/LabEvolver/)<br>
  把实验轨迹提炼成可复用技能：pH 调节时间 −48.2%，安全闸拦截 −60.0%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 半闭环 · 化学、生物 · 证据 ●（图 4a；表 2）</sub>
- **Flex-Cat**: [An autonomous lab for data-driven homogeneous catalysis](https://doi.org/10.1038/s41467-026-74425-x)<br>
  贝叶斯优化驱动三组铑催化氢甲酰化研究，共 680 次机器人实验，最高催化周转频率从每小时 2,900 升到 7,500；所选配体和反应条件组合另在 20 mL 反应器中验证。<br>
  <sub>2026-06 · Nature Communications 2026 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学 · 证据 ●（图 6；表 1）</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [代码](https://github.com/KIST-CSRC/SPACESHIP)<br>
  机器人合成金纳米颗粒和纳米棒，仅用 23 次实验就以 90% 准确率划出可合成区域（真值网格需 512 次）；在一台加热台上预训练的模型换到另一台后，14 轮即恢复到 90%。<br>
  <sub>2026-04 · JACS 2026 · 1 阶（智能体） · 改进：产物、世界模型、权重 · 闭环 · 材料、化学 · 证据 ●</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT 深度研究依据文献和上一批 PXRD 结果设计 96 孔批次：TpPa-SO3H 的最佳结晶度指数三批内升到 3.70（人工设计基线为 3.10），新材料 COF-2000 四批内提高 381%。<br>
  <sub>2026-02 · JACS 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 材料、化学 · 证据 ●</sub>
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
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [博客](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  4 周 4 轮、每轮不到 500 个变体：AtHMT 底物偏好提高 90 倍，YmPhytase 活性提高 26 倍。<br>
  <sub>2025-02 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物、化学 · 证据 ●（图 4）</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  机器人每轮做 10 个 XGBoost 分类器最不确定的反应，共 18 轮，分类器 F1 由 0.67 升到 0.8 以上，并发现 9 种新的多金属氧酸盐基金属有机框架（POMOF），每次合成都记录为可执行的 χDL 代码。<br>
  <sub>2024-10 · JACS 2024 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 材料、化学 · 证据 ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [代码](https://github.com/SINGROUP/AutoOSS)<br>
  强化学习智能体调节扫描隧道显微镜的针尖脉冲，脱去金表面卟啉分子上的溴：328 个回合中，第 60 回合后成功率由 0.43 升到 0.62；学到的一组参数在 49 个分子上达到 0.8。<br>
  <sub>2024-09 · JACS 2025 · 0 阶（产物） · 改进：产物、权重 · 闭环 · 化学、物理 · 证据 ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [代码](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  由本地部署的 Llama-3.1-70B 驱动的分层多智能体指挥机器人化学家，完成从简单合成到功能材料发现的六类实验任务，随后在一个新的机器人实验室完成光催化有机反应。<br>
  <sub>2024-07 · JACS 2025 · 0 阶（产物） · 改进：产物、技能/工具 · 闭环 · 化学、材料 · 证据 ○</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [博客](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  云端规划器跨多个分布式实验室闭环合成与表征，发现有机激光发射材料。<br>
  <sub>2024-05 · Science 2024 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ●</sub>
- **Mehr et al. 2023**: [Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](https://doi.org/10.1073/pnas.2220045120) · [代码](https://github.com/croningp/chem_oracle)<br>
  机器人每轮挑选最能改变贝叶斯反应性模型的反应来做；在 550 个反应中，模型重新发现了 Suzuki、Heck、Wittig 等八个人名反应。<br>
  <sub>2023-04 · PNAS 2023 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学 · 证据 ○</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [代码](https://github.com/AbolhasaniLab/AlphaFlow) · [博客](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  强化学习控制微液滴反应器，在不了解常规参数的情况下，为核壳半导体纳米颗粒找到一条多步壳层生长路线（最多 40 个参数），优于常规的胶体原子层沉积（cALD）顺序。<br>
  <sub>2023-03 · Nature Communications 2023 · 0 阶（产物） · 改进：产物、权重、世界模型 · 闭环 · 化学、材料 · 证据 ●（图 3b）</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  云端实验室用基于 SNOBFIT 的强化学习，在约 250 轮中优化温度和前驱体浓度，发现具有光学手性的 CsPbBr3 纳米晶及其可能的螺位错机制。<br>
  <sub>2020-04 · Nature Communications 2020 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○（图 2）</sub>

## L4：以判断驱动的科研智能体

- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [代码](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1（Claude-4.5 底座；此前最好 66.9，底座不同）；消融只覆盖双循环和 SFT/RL，技能自我进化从未被实验检验。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 生物、化学、材料 · 证据 ○</sub>
- **MOOSE-Chem**: [Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076) · [代码](https://github.com/ZonglinY/MOOSE-Chem)<br>
  只给出研究问题和背景，LLM 智能体检索可作灵感的文献并组合成假设，对 51 篇发表于其模型知识截止日期之后的化学论文，以较高相似度重新发现了其中许多假设。<br>
  <sub>2024-10 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 化学 · 证据 ○</sub>
