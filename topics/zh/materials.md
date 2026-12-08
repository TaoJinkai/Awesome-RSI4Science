# 材料

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../materials.md)

[主列表](../../README_zh.md)中有 38 条标注为材料。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [代码](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  把方程骨架写成程序、用数据拟合参数；在 4 个基准上超过符号回归基线，分布外尤其明显。<br>
  <sub>2024-04 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、生物、材料 · 证据 ○</sub>
- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  根据实验偏差修改电池模型的机理和方程，并把学到的研究流程用到相关任务上；析锂起始点预测误差 1.79% SOC，行车工况电压 RMSE 7.62 mV；45 组配对实验中，模型与物理错误从 33 次降到 21 次。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：产物、记忆、技能/工具 · 闭环 · 化学、材料 · 证据 ●（图 4b；表 8）</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  生成、分析、化简、评审四个 agent 按评估反馈分工，用 Llama-3.1-8B 把 LLM-SRBench 合成题准确率从 25.8% 提到 48.3%；把搜索轨迹蒸馏进 Qwen3-4B 后，其准确率从 24.6% 升到 38.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、权重 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **Liu et al. 2026**: [Harnessing agent memory to build lifelong AI partners for materials scientists](https://arxiv.org/abs/2608.11224)<br>
  持久记忆使 GPT-5.2 在 49 个材料计算工具调用问题上的成功率接近翻倍，避免 92% 的重复错误；在 13 个模拟工作流上，到第三轮 token 用量减半。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 材料 · 证据 ○</sub>
- **Tan et al. 2026**: [Does Verbal Self-Reflection Transfer to Long-Horizon Scientific Discovery?](https://openreview.net/forum?id=GvyXc6bCSs)<br>
  在 MADE 基准的 30 个化学体系上，把每轮的自我反思带进下一轮，共 8 轮：与不做反思相比，Qwen3-30B 和 Qwen3.5-122B 每轮分别多找到 4.6 和 6.5 种新的稳定材料，但搜索从广度收缩到深度。<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science) · 1 阶（智能体） · 改进：记忆 · 闭环 · 材料 · 证据 ○</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [代码](https://github.com/Phoinikas03/FunctionEvolve)<br>
  在 LLM 引导下进化表达式树，并按结构拟合系数；在 LLM-SRBench 合成题中精确还原 129 个方程里的 107 个，首选答案的还原率是此前最好结果的 3.6 倍。<br>
  <sub>2026-06 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [代码](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  把提出方程与调控搜索分开，配以自适应算子、诊断工具和反思记忆；在 LLM-SRBench 各领域超过基于 LLM 的符号回归基线，只用常规采样预算的 40%。<br>
  <sub>2026-06 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050) · [代码](https://github.com/AI4QC/catdt-gs)<br>
  自演化的工作态催化剂数字孪生：在 600 个表面上能垒计算成功率从 41% 升到 84%，预测与实验相差 0.5–2 倍以内；提出非贵金属 Ni@ZrO2 催化剂，模拟性能可比 Pt。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 化学、材料 · 证据 ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [代码](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  测试时从空工具库起步，GPT-3.5 在 SciBench 上准确率 0.45，最强基线为 0.37；在 1590 题的 SciEvo 上为 0.62，基线为 0.56。<br>
  <sub>2026-01 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、化学、数学、材料 · 证据 ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [代码](https://github.com/CederGroupHub/CASCADE)<br>
  智能体把工具使用沉淀为可共享的技能：在 116 个材料与化学研究任务上用 GPT-5 达到 93.3%，去掉演化机制只有 35.4%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 材料、化学 · 证据 ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [博客](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% 的陈述被判为准确；有价值发现数随循环次数线性增长（至 20 轮）；7 项重点发现。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：世界模型、产物 · 闭环 · 生物、材料、通用 · 证据 ●（图 1e；图 1f）</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [代码](https://github.com/GAIR-NLP/SR-Scientist)<br>
  LLM 自行分析数据、把方程写成代码提交评估并长程修改，再用强化学习进一步训练：在四个学科上比基线高 6–35 个百分点，并能泛化到域外数据。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理、化学、材料 · 证据 ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [代码](https://github.com/liugangcode/deepevolve)<br>
  在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、材料、数学 · 证据 ○</sub>
- **PiFlow**: [Principle-Aware Scientific Discovery with Multi-Agent Collaboration](https://arxiv.org/abs/2505.15047) · [代码](https://github.com/amair-lab/PiFlow)<br>
  把假设搜索看作由科学原理引导的不确定性消减，用代理模型充当实验：发现效率比已有智能体高 31.18–41.73%，解的质量高 12.47–31.72%，用时缩短到 1/5.6。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM 提出公式，按拟合误差、复杂度和自评可解释性打分，迭代 500 轮：较难的一组 Feynman 公式在 10^-2 噪声下找回 90%（AI-Feynman 为 55%），还给出了可解释的材料科学公式。<br>
  <sub>2025-03 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理、材料 · 证据 ○</sub>
- **MatLLMSearch**: [Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933) · [代码](https://github.com/JingruG/MatLLMSearch)<br>
  未经微调的预训练 LLM 在晶体结构的进化搜索中充当交叉和变异算子：78.38% 的结构经机器学习势判定为亚稳，31.7% 经 DFT 验证稳定，优于专门训练的 CrystalTextLLM。<br>
  <sub>2025-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  贝叶斯主动学习结合第一性原理单重态-三重态能隙计算，在 700 多万个分子中筛选，模型误差降到 0.090 eV，给出 5357 个候选；合成的 4 个与商用光敏剂相当或更好。<br>
  <sub>2021-11 · JACS 2021 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○</sub>

## L3：实验室循环

- ★ **A-Lab**: [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [代码](https://github.com/CederGroupHub/alabos)<br>
  机器人固相合成实验室用文献训练的语言模型提出配方、再由主动学习改进，17 天内合成出 57 个计算预测的无机目标中的 36 个（2026 年更正修改了数量和标题，最初报告为 58 个中的 41 个）。<br>
  <sub>2023-11 · Nature 2023 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料 · 证据 ●（图 2；图 3e）</sub>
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
- **SynAgent**: [Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)<br>
  智能体操作薄膜沉积设备，把可修订的过程模型作为主要产出：18 次实验内发现 LiCoO2(001) 结晶的突变阈值和 650–690 °C 的生长窗口。<br>
  <sub>2026-09 · arXiv · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 材料 · 证据 ○</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [代码](https://github.com/KIST-CSRC/SPACESHIP)<br>
  机器人合成金纳米颗粒和纳米棒，仅用 23 次实验就以 90% 准确率划出可合成区域（真值网格需 512 次）；在一台加热台上预训练的模型换到另一台后，14 轮即恢复到 90%。<br>
  <sub>2026-04 · JACS 2026 · 1 阶（智能体） · 改进：产物、世界模型、权重 · 闭环 · 材料、化学 · 证据 ●</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  智能体结合原子尺度模型与语言模型推理来选择合成目标：合成并确认四种新超导体，Tc 在 2.5 至 6.5 K 之间。<br>
  <sub>2026-04 · ICML 2026 · 0 阶（产物） · 改进：产物 · 开环 · 材料、物理 · 证据 ○</sub>
- **A-Lab GPSS**: [Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957) · [代码](https://github.com/CederGroupHub/alab_gpss_public)<br>
  LLM 智能体指挥手套箱内的机器人合成对空气敏感的锂卤化物尖晶石离子导体：352 个样品中，既导电又是纯相的比例从前 75 个的 1.33% 升到最后 75 个的 5.33%。<br>
  <sub>2026-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 材料 · 证据 ●（图 3d）</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT 深度研究依据文献和上一批 PXRD 结果设计 96 孔批次：TpPa-SO3H 的最佳结晶度指数三批内升到 3.70（人工设计基线为 3.10），新材料 COF-2000 四批内提高 381%。<br>
  <sub>2026-02 · JACS 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 材料、化学 · 证据 ●</sub>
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
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  机器人每轮做 10 个 XGBoost 分类器最不确定的反应，共 18 轮，分类器 F1 由 0.67 升到 0.8 以上，并发现 9 种新的多金属氧酸盐基金属有机框架（POMOF），每次合成都记录为可执行的 χDL 代码。<br>
  <sub>2024-10 · JACS 2024 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 材料、化学 · 证据 ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [代码](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  由本地部署的 Llama-3.1-70B 驱动的分层多智能体指挥机器人化学家，完成从简单合成到功能材料发现的六类实验任务，随后在一个新的机器人实验室完成光催化有机反应。<br>
  <sub>2024-07 · JACS 2025 · 0 阶（产物） · 改进：产物、技能/工具 · 闭环 · 化学、材料 · 证据 ○</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [博客](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  云端规划器跨多个分布式实验室闭环合成与表征，发现有机激光发射材料。<br>
  <sub>2024-05 · Science 2024 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ●</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [代码](https://github.com/AbolhasaniLab/AlphaFlow) · [博客](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  强化学习控制微液滴反应器，在不了解常规参数的情况下，为核壳半导体纳米颗粒找到一条多步壳层生长路线（最多 40 个参数），优于常规的胶体原子层沉积（cALD）顺序。<br>
  <sub>2023-03 · Nature Communications 2023 · 0 阶（产物） · 改进：产物、权重、世界模型 · 闭环 · 化学、材料 · 证据 ●（图 3b）</sub>
- **CAMEO**: [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [代码](https://github.com/KusneNIST/CAMEO_NComm)<br>
  贝叶斯主动学习逐轮更新相图、选择 X 射线测量，并由人工分析光学数据；19 轮、约 10 小时找到该材料库中最佳的 Ge–Sb–Te 组分，完整表征需约 90 小时。<br>
  <sub>2020-11 · Nature Communications 2020 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 材料 · 证据 ●（图 3a；图 4）</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  云端实验室用基于 SNOBFIT 的强化学习，在约 250 轮中优化温度和前驱体浓度，发现具有光学手性的 CsPbBr3 纳米晶及其可能的螺位错机制。<br>
  <sub>2020-04 · Nature Communications 2020 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 化学、材料 · 证据 ○（图 2）</sub>

## L4：以判断驱动的科研智能体

- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [代码](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1（Claude-4.5 底座；此前最好 66.9，底座不同）；消融只覆盖双循环和 SFT/RL，技能自我进化从未被实验检验。<br>
  <sub>2026-02 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 生物、化学、材料 · 证据 ○</sub>
