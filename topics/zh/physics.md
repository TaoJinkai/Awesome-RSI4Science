# 物理

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../physics.md)

[主列表](../../README_zh.md)中有 39 条标注为物理。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- ★ **AI-Newton**: [A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538) · [代码](https://github.com/Science-Discovery/AI-Newton) · [博客](https://newsen.pku.edu.cn/news_events/news/research/15329.html)<br>
  无先验、从带噪声的多实验力学数据中重新发现牛顿第二定律、能量守恒和万有引力。<br>
  <sub>2025-04 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 物理 · 证据 ○</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [代码](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  把方程骨架写成程序、用数据拟合参数；在 4 个基准上超过符号回归基线，分布外尤其明显。<br>
  <sub>2024-04 · ICLR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、生物、材料 · 证据 ○</sub>
- **Feynman-0 Flash**: [First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814) · [博客](https://www.benchflow.ai/feynman/blog)<br>
  从 GLM-5.3-Flash 出发，在物理学家编写、仅由程序化测试给奖励的物理研究任务上做智能体强化学习；Terminal-Bench-Science 的 pass@1 为 10.0%，Artificial Analysis 公布的 GLM-5.3-Flash 成绩为 4.8%。<br>
  <sub>2026-12 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 物理 · 证据 ○</sub>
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
- **EasyFoam**: [Skill-Oriented OpenFOAM Agents with Evidence-Driven Evolution](https://arxiv.org/abs/2611.14525)<br>
  根据任务轨迹改写可复用的 OpenFOAM 技能文件，只有在验证集上胜出才保留；模型参数不变，57 个留出 CFD 任务的通过率从 31.6% 升到 47.4%。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理 · 证据 ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  共同进化的代理评估器以少 59.1% 的真实仿真调用达到基线 99% 的提升（5 个任务）。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · 物理、化学、CS/ML · 证据 ○</sub>
- **AutoSR**: [Automatic Symbolic Regression by Searching Research States](https://arxiv.org/abs/2608.16876) · [代码](https://github.com/AutoResearch-Factory/AutoSR) · [主页](https://autosr.app)<br>
  提出者与评审者两个 agent 在蒙特卡洛树搜索中逐步完善研究状态（方程、推理、证据和评审）；挑选的 9 道难题全部还原，其中 3 道 cp3-bench 题此前 12 个已发表系统都没有解出。<br>
  <sub>2026-08 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理 · 证据 ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  生成、分析、化简、评审四个 agent 按评估反馈分工，用 Llama-3.1-8B 把 LLM-SRBench 合成题准确率从 25.8% 提到 48.3%；把搜索轨迹蒸馏进 Qwen3-4B 后，其准确率从 24.6% 升到 38.3%。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆、权重 · 闭环 · 物理、化学、生物、材料 · 证据 ○</sub>
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  以 PDE 残差和相对参考解的误差为奖励做 GRPO 后训练，14B 模型在训练过的 PDE 类型上 pass@1 从 0.06 升到 0.89；在 10 个未见过的 PDE 上，7B 模型的 pass@8 从 0.28 升到 0.57。<br>
  <sub>2026-07 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、物理 · 证据 ○</sub>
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
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [代码](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  LLM 提出候选机制，挑选最能区分它们的模拟实验，再据结果修正；NewtonBench 符号准确率 67.6%，样本效率是最强基线的 2–5 倍。<br>
  <sub>2026-05 · COLM 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学、生物 · 证据 ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  把已解决的问题、所用方法和结果存成案例库，用来指导新问题：Helmholtz 方程一次通过（不用案例库要 10 次），4 个 PDE 上误差低于专家设计的 PINN，阿波罗指令舱高超声速载荷与实验相差不到 1.8%。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：记忆 · 半闭环 · 物理、数学 · 证据 ○</sub>
- **AI CFD Scientist**: [Toward Open-Ended Computational Fluid Dynamics Discovery with Physics-Aware AI Agents](https://arxiv.org/abs/2605.06607) · [代码](https://github.com/csml-rpi/cfd-scientist)<br>
  agent 在 OpenFOAM 上开展研究，结果先经视觉语言模型做物理检查；找到一个 Spalart–Allmaras 模型修正，使周期山算例的壁面摩擦误差（相对 DNS）降低 7.89%，物理检查抓出 16 个预埋静默错误中的 14 个。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [代码](https://github.com/wq-will/SimpleTES)<br>
  结构化的评估驱动测试时搜索让反馈信号逐步累积，再按轨迹最终结果做后训练：得到误差更低的全脑神经活动预测器、已报道最快的 TriMul 内核，并在留出的数学问题上提升。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、物理、生物 · 证据 ●（图 6j；图 6l）</sub>
- **Cmbagent (weak lensing)**: [Competing with AI Scientists: Agent-Driven Approach to Astrophysics Research](https://arxiv.org/abs/2604.09621)<br>
  智能体编写并多轮改进的推断流程在人工引导下拿下 FAIR Universe 弱引力透镜不确定性挑战赛第一名（得分 11.70）；完全自主运行未达到专家水平。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 半闭环 · 物理 · 证据 ○</sub>
- **PiT-PO**: [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://arxiv.org/abs/2602.10576) · [代码](https://github.com/CAS-CLab/PiT-PO)<br>
  提出方程的 LLM 在物理有效性约束下根据搜索反馈做强化学习更新；发现了新的湍流模型。<br>
  <sub>2026-02 · KDD 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理 · 证据 ○</sub>
- **MadEvolve**: [Evolutionary Optimization of Cosmological Algorithms with Large Language Models](https://arxiv.org/abs/2602.15951) · [主页](https://madevolve.org)<br>
  AlphaEvolve 式代码演化，并显式优化自由参数：在宇宙学初始条件重建、21 厘米前景去除和 N 体模拟重子效应三项任务上都明显优于人类算法。<br>
  <sub>2026-02 · Machine Learning: Science and Technology 2026 · 0 阶（产物） · 改进：代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [代码](https://github.com/Daviddjddu/Autonumerics)<br>
  根据自然语言描述的 PDE，由 agent 选择数值格式，并实现、调试和验证经典求解器，共测试 24 个问题；在 CodePDE 的 5 道题上，误差的几何平均比 CodePDE 和 FNO 低约 6 个数量级。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [代码](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  测试时从空工具库起步，GPT-3.5 在 SciBench 上准确率 0.45，最强基线为 0.37；在 1590 题的 SciEvo 上为 0.62，基线为 0.56。<br>
  <sub>2026-01 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、化学、数学、材料 · 证据 ○</sub>
- **SR-LLM**: [An incremental symbolic regression framework driven by LLM-based retrieval-augmented generation](https://doi.org/10.1073/pnas.2516995122) · [代码](https://github.com/ThuOneLab/SR-LLM)<br>
  LLM 从不断积累的知识库中检索、组合符号单元，再由深度强化学习拼成方程；精确还原 100 个 Feynman 方程中的 76.1%，并从真实驾驶数据中推出新的跟车模型。<br>
  <sub>2025-12 · PNAS 2025 · 0 阶（产物） · 改进：产物、记忆 · 闭环 · 物理、通用 · 证据 ○</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [代码](https://github.com/GAIR-NLP/SR-Scientist)<br>
  LLM 自行分析数据、把方程写成代码提交评估并长程修改，再用强化学习进一步训练：在四个学科上比基线高 6–35 个百分点，并能泛化到域外数据。<br>
  <sub>2025-10 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 物理、化学、材料 · 证据 ○</sub>
- **Evo-MCTS**: [Automated Algorithmic Discovery for Scientific Computing through LLM-Guided Evolutionary Search: A Case Study in Gravitational-Wave Detection](https://arxiv.org/abs/2508.03661) · [代码](https://github.com/iphysresearch/evo-mcts)<br>
  对 LLM 编写的引力波探测流程做演化树搜索：在 MLGWSC-1 上比领域专用方法高 20.2%，比 LLM 优化框架高 59.1%，适应度在独立测试集上依然成立。<br>
  <sub>2025-08 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 物理 · 证据 ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [代码](https://github.com/LithiumDA/CodePDE)<br>
  把 PDE 求解当作 LLM 代码生成，配合自我调试与迭代改进；最多四轮调试把无错率从 41% 提到 84%，改进后的求解器在 5 类 PDE 中有 4 类超过人工编写的参考实现。<br>
  <sub>2025-05 · TMLR · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM 提出公式，按拟合误差、复杂度和自评可解释性打分，迭代 500 轮：较难的一组 Feynman 公式在 10^-2 噪声下找回 90%（AI-Feynman 为 55%），还给出了可解释的材料科学公式。<br>
  <sub>2025-03 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理、材料 · 证据 ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [主页](https://trishullab.github.io/lasr-web/)<br>
  由 LLM 从优秀方程中抽象出自然语言概念库，并用它引导符号回归：在费曼方程基准上找回 100 个方程中的 66 个（此前最好方法 59 个），并提出了一条新的 LLM 缩放律。<br>
  <sub>2024-09 · NeurIPS 2024 · 1 阶（智能体） · 改进：产物、记忆 · 闭环 · 物理、CS/ML · 证据 ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [代码](https://github.com/PingchuanMa/SGA)<br>
  LLM 提出离散假设（本构方程或分子结构），可微仿真拟合其中的连续参数；这一循环得到的本构定律和分子设计与人类的惯常设想不同，但经分析是合理的。<br>
  <sub>2024-05 · ICML 2024 · 0 阶（产物） · 改进：产物 · 闭环 · 物理、化学 · 证据 ○</sub>
- **Melnikov et al. 2018**: [Active learning machine learns to create new quantum experiments](https://arxiv.org/abs/1706.00868)<br>
  投影模拟智能体在模拟中摆放光学元件：先学会搭建 (3,3,2) 纠缠态装置后，才学会 (3,3,3) 态；找到的有用装置远多于随机搜索，并重新发现了宇称分选器。<br>
  <sub>2017-06 · PNAS 2018 · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 物理 · 证据 ○</sub>

## L3：实验室循环

- **Qiushi Discovery Engine**: [End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)<br>
  智能体操作真实光学平台，先复现传输矩阵实验，再提出并用实验证实一种此前未报道的光学双线性相互作用。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 物理 · 证据 ○</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  智能体结合原子尺度模型与语言模型推理来选择合成目标：合成并确认四种新超导体，Tc 在 2.5 至 6.5 K 之间。<br>
  <sub>2026-04 · ICML 2026 · 0 阶（产物） · 改进：产物 · 开环 · 材料、物理 · 证据 ○</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [代码](https://github.com/AdvancedPhotonSource/CALMS)<br>
  可教学的智能体把操作员的纠正存入向量记忆，并在新的 X 射线纳米探针和机器人工作站任务中复用。<br>
  <sub>2025-08 · npj Computational Materials 2026 · 1 阶（智能体） · 改进：记忆、技能/工具 · 开环 · 材料、物理 · 证据 ○</sub>
- **k-agents**: [Automating quantum computing laboratory experiments with an agent-based AI framework](https://doi.org/10.1016/j.patter.2025.101372) · [博客](https://www.physics.ox.ac.uk/news/developing-ai-agents-self-driving-quantum-laboratories)<br>
  智能体状态机连续数小时操控超导量子处理器，制备纠缠态的表现达到人类水平。<br>
  <sub>2024-12 · Patterns 2025 · 0 阶（产物） · 改进：产物、技能/工具 · 闭环 · 物理 · 证据 ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [代码](https://github.com/SINGROUP/AutoOSS)<br>
  强化学习智能体调节扫描隧道显微镜的针尖脉冲，脱去金表面卟啉分子上的溴：328 个回合中，第 60 回合后成功率由 0.43 升到 0.62；学到的一组参数在 49 个分子上达到 0.8。<br>
  <sub>2024-09 · JACS 2025 · 0 阶（产物） · 改进：产物、权重 · 闭环 · 化学、物理 · 证据 ○</sub>
