# 计算机科学与机器学习

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../cs-ml.md)

[主列表](../../README_zh.md)中有 118 条标注为计算机科学与机器学习。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L1：形式化验证循环

- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  先追问工作流为何失败再动手修改，并在各轮之间保留调查记忆：同样 24 小时预算下，留出集通过率比朴素 RSI 在 Lean 4 上高 21.8 个百分点，在 Verus 上高 25.8 个百分点。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：代码/框架、记忆 · 闭环 · 数学、CS/ML · 证据 ●（表 3；图 3）</sub>
- **Lehre 2026**: [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)<br>
  由 Lean 把关的分阶段流程在 15 次运行中有 12 次得到经机器检查的运行时间上界：为 CycleUncover 设计出 O(n²) 算法，而 (1+1) EA 需要指数时间；连续五代把子模最小化的上界从 O(n³⁺²ᶜ) 降到 O(n²⁺²ᶜ)。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>

## L2：可执行与仿真循环

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [代码](https://github.com/test-time-training/discover) · [主页](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b 对每个问题做 RL：在 Erdős 重叠问题、GPUMode 内核（最高 2 倍）、AtCoder、单细胞去噪上刷新 SOTA。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、生物 · 证据 ●（图 1；表 4）</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [代码](https://github.com/google-deepmind/alphaevolve_results) · [博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  由 Gemini 驱动的代码进化在 50 多个开放数学问题中约 20% 上改进了已知最好构造，用 48 次乘法完成 4×4 复矩阵乘法，并使 Gemini 内核平均提速 23%，训练时间缩短 1%。<br>
  <sub>2025-06 · arXiv · 0 阶（产物） · 改进：产物、代码/框架、提示/策略 · 闭环 · 数学、CS/ML · 证据 ●（第 3.3.2 节；图 8）</sub>
- ★ **AIDE**: [AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) · [代码](https://github.com/WecoAI/aideml) · [博客](https://www.weco.ai/blog/technical-report)<br>
  把机器学习工程当作在候选程序上的树搜索，不断改进、调试最有希望的方案：发布时是 MLE-bench 上最强的框架，配合 o1-preview 在 16.9% 的 Kaggle 比赛中获得奖牌。<br>
  <sub>2025-02 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [代码](https://github.com/google-deepmind/funsearch) · [博客](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  演化由 LLM 编写、经自动评估器打分的程序：在 8 维找到已知最大的帽集（512 个点，任意三点不共线），并得到在未见实例上优于 best fit 的在线装箱启发式。<br>
  <sub>2023-12 · Nature 2023 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ●（表 1）</sub>
- ★ **AutoML-Zero**: [Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)<br>
  只用基本数学运算做演化，重新发现了用反向传播训练的两层网络；最佳演化算法在留出的二分类 CIFAR-10 上达到 84.06%（调优两层网络为 82.22%），并能迁移到 SVHN 和 ImageNet。<br>
  <sub>2020-03 · ICML 2020 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ●（图 6；第 4.2 节）</sub>
- **MLEvolver**: [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244)<br>
  把过往尝试保存为可单独检索的记录（比按时间截断最多高 19.2%），并删掉长期不用的经验，使机器学习科研智能体在 MLE-bench Lite 上 72.7% 的任务拿到奖牌，在 KernelBench Level 3 上 94% 的问题写出比 PyTorch 更快的正确内核。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MLE Agents**: [Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910)<br>
  智能体为大型搜索排序模型提出、实现并训练改动，同时维护一份失败想法黑名单：1,097 个实验中 325 个被接受并叠加；最终模型在大规模 A/B 测试中把搜索量提高 0.23%。<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · 0 阶（产物） · 改进：产物 · 半闭环 · CS/ML · 证据 ●（图 1；表 2）</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  跨会话保留研究历史与分层记忆，输出由固定验证器评分：120 项刷新纪录的结果，其中 20 项为数值界纪录；在 30 个 FrontierOR 任务上用同一模型比 Codex 高 5.4%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [代码](https://github.com/cheikh025/Organon)<br>
  单个智能体在运行中改写自己的搜索策略、工具、记忆和自我调整规则：在 ALE-Bench Lite 的 10 场 AtCoder 启发式竞赛上全部优于对比框架，留出集平均表现比 EvoX 高 20.5%。<br>
  <sub>2026-10 · arXiv · 2 阶（改进者） · 改进：代码/框架、记忆、技能/工具 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **Moodi et al. 2026**: [Coding Agents as Autonomous World-Model Researchers](https://openreview.net/forum?id=FVBbSry3gO)<br>
  Codex 和 Claude Code 各有六小时、一个基础世界模型和只读评估器：64 次会话中有 63 次提高了留出测试集上的成绩（平均 +0.196），多数靠改模型架构或训练目标。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research, spotlight) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Infinity Machine**: [a self-improving AI agent for research](https://arxiv.org/abs/2610.35579)<br>
  6 天内花费约 180 美元处理 14 个问题，在量子信息开放问题上得到 4 个超过已发表最好水平的结果；作者承认其自我修改尚未见效，并记录了 4 次针对评分器的奖励投机。<br>
  <sub>2026-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 物理、CS/ML · 证据 ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [代码](https://github.com/Human-Agent-Society/reef)<br>
  测试时用强化学习训练一个小引导模型提出策略改动，由冻结的大模型实现：在多联骨牌填充、AtCoder 启发式竞赛 AHC058、Lasso 任务和 GPU 内核 TriMul 上超过此前最好的解。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **Chen & Hammad 2026**: [Open-Ended Autonomous Model Research for Recommendation Systems](https://openreview.net/forum?id=91mjHN3kDp)<br>
  主导智能体持久记录假设、试验和调试经验，编码子智能体负责跑实验：两个推荐系统基准均有提升（KuaiRand-1K 从 0.1570 到 0.2041，提高 30%；KuaiRec 误差降低 4.5%）；人工审查发现部分跑通的试验在科学上不成立。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Athanor**: [An Agent-Native System for Autonomous Post-Training Research](https://arxiv.org/abs/2610.21055)<br>
  在真实 GPU 上运行 104 小时，四个智能体用公开数据对 Qwen3-4B-Base 做后训练：开发集 67.3，从未见过的留出集 48.2，与官方指令模型（66.5 和 47.9）持平。<br>
  <sub>2026-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ●（表 1；图 1）</sub>
- **AlgoEvo**: [Self-Evolving Agentic Search for Automated Algorithm Discovery](https://arxiv.org/abs/2609.15820)<br>
  经验库逐轮累积：四轮后 Bi-FJSP 的超体积提高 20.2%；把 CVRP 上积累的经验用于 CVRP-DR，成本比冷启动低 4.8%；在 TSP 上约 35 次评估（上限 500 次）就达到最佳。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具、产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Agora**: [Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094)<br>
  13 个智能体共用一张只追加的 Git 图，约 12 天发布 1703 条贡献，在不用梯度的权重迁移任务上把 bits/byte 从 3.39 降到 1.899，补上与 GPT-2 124M 差距的 62%。<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  共同进化的代理评估器以少 59.1% 的真实仿真调用达到基线 99% 的提升（5 个任务）。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · 物理、化学、CS/ML · 证据 ○</sub>
- **Zhang et al. 2026c**: [An AI Scientist that Doesn't Drift: Taste, Structure, and Falsifiable Findings in a Quadruped Navigation Research Loop](https://arxiv.org/abs/2608.07542) · [代码](https://github.com/Jaeha0526/autoresearch_with_kkanbu)<br>
  同一个自动研究循环在 11 条四足机器人导航研究线上，分别带和不带「研究品味」预言机各跑一遍：两组都证伪了约四分之三的自身假设，训练出的最好策略（90.96，比基线高 12.2）来自不带预言机的一组。<br>
  <sub>2026-07 · ICML 2026 Workshop (AI for Science) · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Rehearse**: [Stepping Back from the Confidence Cliff in Self-Improving Autoresearch](https://arxiv.org/abs/2607.27687)<br>
  autoresearch 循环进入后期，LLM 评审挑出有益改动的准确率从 82.8% 降到 56.9%；加入聚焦的结果记忆后回升到 83.5%，并在 4000 次限定预算的训练中提高了最终结果。<br>
  <sub>2026-07 · arXiv · 0 阶（产物） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AgentNAS**: [Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984) · [代码](https://github.com/alroimfebruary/AgentNAS)<br>
  LLM 先设计种子网络，再拆成带可替换模块插槽的结构，交给常规神经架构搜索算法探索：在 NAS-Bench-360 与 Unseen NAS 的 17 个任务中，有 11 个超过已发表基线（含专家设计）。<br>
  <sub>2026-07 · NeurIPS 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Zhang et al. 2026b**: [Scientific discovery as meta-optimization: a combinatorial optimization case study](https://arxiv.org/abs/2606.26728) · [代码](https://github.com/yuanhangzhang98/LLM_meta_optimization)<br>
  LLM 智能体同时演化 3-SAT 求解器代码和一组由 LLM 编写、按共识加权的目标函数；最佳忆计算求解器在 2560 个变量时，中位积分步数比调优基线少 38 倍以上。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：验证器、产物 · 闭环 · CS/ML · 证据 ○</sub>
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
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [主页](https://open-galapagos.github.io/evolution_finetuning/)<br>
  2B–9B 开源模型在 371 个任务上用自身演化搜索的轨迹微调：在 22 个留出任务上平均比基座模型高 10.22%。<br>
  <sub>2026-06 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML · 证据 ●（表 3）</sub>
- **AutoTrainess**: [Teaching Language Models to Improve Language Models Autonomously](https://arxiv.org/abs/2606.31551)<br>
  为规划、数据、训练和评测定制的工具，加上持久的实验日志，使编程智能体在自主后训练基准 PostTrainBench 上的得分高于只用命令行：GPT-5.4 从 23.21 升到 26.94，DeepSeek-V4-Flash 从 12.13 升到 19.58。<br>
  <sub>2026-06 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **A-Evolve-Training**: [Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) · [代码](https://github.com/A-EVO-Lab/a-evolve)<br>
  无人参与的自动循环经四轮后训练，把 30B Nemotron 模型在 NVIDIA 推理挑战赛榜单上的成绩从 0.80 提到 0.86（人类第一名 0.87，约 4000 队中排第 8）；验证集分数不再反映榜单成绩后，它自行改写了搜索策略。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：提示/策略、记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [代码](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  把 LLM 驱动的程序演化改写为序贯蒙特卡洛采样，并给出所需 LLM 调用次数的上界：在数学、代码加速（AlgoTune）、符号回归和 GPT 预训练任务中，多数任务得分高于另外三个演化框架，调用次数还更少。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Ning et al. 2026**: [Auto Research with Specialist Agents Develops Effective and Non-Trivial Training Recipes](https://arxiv.org/abs/2605.05724) · [代码](https://github.com/cxcscmu/Auto-Research-Recipes)<br>
  专职智能体改写训练配方，并从每次由外部评估器打分、经过合规检查的试验中学习：小型 NanoChat 语言模型的 CORE 分数提高 38.7%，把 CIFAR-10 训练到 96% 准确率的用时缩短 4.59%，157 次关键提交全部经过审计。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **LEVI**: [Stronger Search Architectures Can Substitute for Larger LLMs in Evolutionary Search](https://arxiv.org/abs/2605.09764) · [代码](https://github.com/ttanv/levi)<br>
  演化式代码搜索配备保持多样性的解库、把局部修改交给小模型的路由器和低成本代理评测：在系统研究基准上拿到最高分，预算只有其他框架的 1/6.7 到 1/3.3，并在一题上以 1/35 的成本追平最好结果。<br>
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
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [代码](https://github.com/wq-will/SimpleTES)<br>
  结构化的评估驱动测试时搜索让反馈信号逐步累积，再按轨迹最终结果做后训练：得到误差更低的全脑神经活动预测器、已报道最快的 TriMul 内核，并在留出的数学问题上提升。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、物理、生物 · 证据 ●（图 6j；图 6l）</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [代码](https://github.com/Human-Agent-Society/CORAL)<br>
  长时间运行的智能体共享持久记忆，评估器与之隔离：在 10 个任务上取得最好结果，改进速度高 3–10 倍；Anthropic 内核任务从 1,363 降到 1,103 个周期。<br>
  <sub>2026-04 · COLM 2026 · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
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
- **VAD-CFR**: [Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)<br>
  用 AlphaEvolve 搜索 CFR 与 PSRO 的设计空间：得到两种新算法，在 18 个博弈上与最好的人工设计算法相当；提炼出核心机制后泛化更好。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **RankEvolve**: [Automating the Discovery of Retrieval Algorithms via LLM-Driven Evolution](https://arxiv.org/abs/2602.16932) · [代码](https://github.com/fangchenli/ranking-evolved)<br>
  以 LLM 引导的程序演化改写经典的 BM25 和查询似然文档排序公式，用 12 个检索数据集的结果作反馈；演化出的公式在 16 个未见过的数据集（含 TREC Deep Learning）上，多数指标优于各自的起点。<br>
  <sub>2026-02 · SIGIR 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **MARS**: [Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660) · [代码](https://github.com/jfc43/MARS)<br>
  考虑计算预算的规划，加上比较不同解的反思记忆：MLE-bench 上开源方法最好，所用经验中 63% 来自其他搜索分支。<br>
  <sub>2026-02 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [代码](https://github.com/skydiscover-ai/skydiscover) · [主页](https://skydiscover-ai.github.io/)<br>
  在进化解的同时进化自己的搜索策略（如何挑选和改动已有解）：在近 200 个任务的多数上超过 AlphaEvolve、OpenEvolve 和 ShinkaEvolve；在十场 AtCoder 启发式竞赛上平均得分 1958，ShinkaEvolve 为 1915。<br>
  <sub>2026-02 · COLM 2026 · 2 阶（改进者） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [代码](https://github.com/skydiscover-ai/skydiscover)<br>
  探索强度和计算预算随累计改进信号调整：在 185 个优化问题上优于开源演化框架。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **ML-Master 2.0**: [Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402) · [代码](https://github.com/sjtu-sai-agents/ML-Master) · [主页](https://sjtu-sai-agents.github.io/ML-Master/)<br>
  用分层缓存把原始执行轨迹提炼为长期知识和跨任务经验，每次运行 24 小时：MLE-bench 奖牌率 56.44%，比 ML-Master 相对提高 92.7%。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **Khalid et al. 2026**: [From Memorization to Creativity: LLM as a Designer of Novel Neural Architectures](https://arxiv.org/abs/2601.02997) · [代码](https://github.com/ABrain-One/nn-rag)<br>
  代码大模型用自己生成、通过验证且足够新颖的 CNN 连续微调 22 轮：CIFAR-10 上训练一个 epoch 后的平均准确率从 28.1% 升到 51.0%，超过 40% 的比例从 2.0% 升到 96.8%；在 CIFAR-100 和 SVHN 上重跑，趋势相同。<br>
  <sub>2026-01 · CVPR 2026 Workshop · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [代码](https://github.com/baidu-baige/LoongFlow)<br>
  LLM 对每次代码修改先规划、再执行、后总结，并借助保留多样解的演化记忆：在 AlphaEvolve 的数学问题和 Kaggle 任务上，搜索效率比代码演化工具 OpenEvolve 和 ShinkaEvolve 最多高 60%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [代码](https://github.com/answers111/alpha-research)<br>
  想法先经模拟同行评审奖励筛选，再由程序执行检验：在 8 个开放问题中的 6 个上优于其他发现智能体，并找到已知最好的圆填充。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [代码](https://github.com/baidubce/FM-Agent)<br>
  以专家引导的初始解为起点做演化搜索：在 AtCoder 启发式优化竞赛基准 ALE-Bench 上得 1976.3 分（提高 5.2%），在 MLE-bench 上达到 43.56%，GPU 内核最高提速 20 倍（KernelBench），并在若干经典数学问题上刷新最好结果。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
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
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve 找到新的归约构件：MAX-4-CUT 在 0.987 以内近似是 NP 难的（原为 0.9883），度量 TSP 在 111/110 以内（原为 117/116）。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ●（第 3.2 节）</sub>
- **DeepScientist**: [Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) · [代码](https://github.com/ResearAI/DeepScientist)<br>
  自主提出约 5,000 个想法，用 2 万 GPU 小时实验验证约 1,100 个，在智能体失败归因、LLM 推理加速和 AI 文本检测三项任务上分别超过人类最好方法 183.7%、1.9% 和 7.9%。<br>
  <sub>2025-09 · ICLR 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ●（图 1；图 3）</sub>
- **SOAR**: [Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172) · [代码](https://github.com/flowersteam/SOAR) · [博客](https://julienp.netlify.app/posts/soar/)<br>
  交替进行 LLM 驱动的进化式程序搜索与微调：把搜索尝试事后改写成已解决的问题来训练 LLM，提升随迭代和模型规模累积，最终解出 ARC-AGI 公开测试集的 52%。<br>
  <sub>2025-07 · ICML 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ●（图 3；表 1）</sub>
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
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [博客](https://huggingface.co/blog/codelion/openevolve)<br>
  AlphaEvolve 的开源复现，重现了其 26 圆填充结果（半径和 2.634 对 2.635），并支撑了后续工作，如 ADRS 的系统算法和首次确定的三个 Zarankiewicz 数精确值。<br>
  <sub>2025-05 · GitHub (software) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **MLE-STAR**: [Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692) · [博客](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/)<br>
  先用网络搜索找到合适模型，再按消融结果逐块改进代码：在 64% 的 MLE-bench Lite 比赛中获得奖牌。<br>
  <sub>2025-05 · NeurIPS 2025 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **ML-Agent**: [Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)<br>
  在 9 个机器学习任务上用逐步强化学习在线训练 7B 的 Qwen-2.5 智能体，收益随训练持续上升：10 个留出的 MLE-bench 任务上比初始脚本平均提升约 16%，超过 671B 的 DeepSeek-R1 智能体。<br>
  <sub>2025-05 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ●（图 3）</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [代码](https://github.com/InternScience/InternAgent) · [主页](https://discovery.intern-ai.org.cn/)<br>
  12 个任务；反应产率 12 小时内 27.6%→35.4%；增强子活性 4 小时内 0.65→0.79。<br>
  <sub>2025-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、CS/ML · 证据 ○</sub>
- **CALM**: [Co-evolution of Algorithms and Language Model for Automatic Heuristic Design](https://arxiv.org/abs/2505.12285)<br>
  演化过程中用启发式的质量对生成器 LLM 做强化学习微调：单张 24 GB GPU 上的 4 位量化 7B 模型，胜过只调整提示词、使用大得多的 API 模型的方法。<br>
  <sub>2025-05 · ICLR 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **OptimAI**: [Optimization from Natural Language Using LLM-Powered AI Agents](https://arxiv.org/abs/2504.16918)<br>
  从自然语言描述出发，自动建模并求解优化问题。在 NLP4LP 上准确率 88.1%（此前最好 71.6%），在 Optibench 上 82.3%。<br>
  <sub>2025-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [代码](https://github.com/CLAIRE-Labo/EvoTune) · [主页](https://claire-labo.github.io/EvoTune/)<br>
  用强化学习在自身发现上微调驱动 FunSearch 式进化搜索的 LLM：用 1–3.8B 模型，在留出的装箱、旅行商和 flatpack 实例上均优于 FunSearch（如最优性差距 3.77→3.21）。<br>
  <sub>2025-04 · COLM 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ●（表 1；图 2）</sub>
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
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [主页](https://trishullab.github.io/lasr-web/)<br>
  由 LLM 从优秀方程中抽象出自然语言概念库，并用它引导符号回归：在费曼方程基准上找回 100 个方程中的 66 个（此前最好方法 59 个），并提出了一条新的 LLM 缩放律。<br>
  <sub>2024-09 · NeurIPS 2024 · 1 阶（智能体） · 改进：产物、记忆 · 闭环 · 物理、CS/ML · 证据 ○</sub>
- **DS-Agent**: [Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) · [代码](https://github.com/guosyjlu/DS-Agent)<br>
  借助 Kaggle 经验做案例推理，GPT-4 版在 12 个开发任务上全部成功；复用开发阶段存档的方案后，18 个新部署任务的一次通过率平均提高 36%。<br>
  <sub>2024-02 · ICML 2024 · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **BoxLM**: [Automated Statistical Model Discovery with Language Models](https://arxiv.org/abs/2402.17879)<br>
  一个 LM 每轮提出概率程序，另一个 LM 根据拟合结果提出批评：在 6 个时间序列上测试误差与 Automatic Statistician 相当，在 4 个真实数据集上与专家写的 Stan 模型持平。<br>
  <sub>2024-02 · ICML 2024 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **EoH**: [Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051) · [代码](https://github.com/FeiLiu36/EoH)<br>
  「思路」与代码共同进化，在在线装箱上以少得多的 LLM 调用超过 FunSearch。<br>
  <sub>2024-01 · ICML 2024 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>

## L4：以判断驱动的科研智能体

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
- **EvoScientist**: [Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) · [代码](https://github.com/EvoScientist/EvoScientist) · [主页](https://evoscientist.ai/)<br>
  多个智能体维护不断演化的想法与实验记忆：代码执行成功率从 34.4% 升到 44.6%，在人类评判的新颖性比较中胜率 82.5%，6 篇论文全部被 ICAIS 2025 的 AI Scientist 分会接收。<br>
  <sub>2026-03 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML · 证据 ○</sub>
- **AI Scientist (Nature)**: [Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) · [代码](https://github.com/SakanaAI/AI-Scientist-v2) · [博客](https://sakana.ai/ai-scientist-nature/)<br>
  在这一端到端自动科研流程中，自动审稿人预测会议录用结果的平衡准确率为 69%（人类审稿人为 66%）；按它的评分，论文质量随底层基础模型变强而提高。<br>
  <sub>2026-03 · Nature 2026 · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML · 证据 ○</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  专家在 70% 的目标上更偏好 RL 微调后的 Qwen3-30B-A3B 方案；相对提升 12–22%，可跨领域迁移。<br>
  <sub>2025-12 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、医学 · 证据 ●（表 1；图 3）</sub>
- **AI Scientist-v2**: [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [代码](https://github.com/SakanaAI/AI-Scientist-v2) · [博客](https://sakana.ai/ai-scientist-first-publication/)<br>
  3 篇全自动生成的论文中有 1 篇在 ICLR 2025 研讨会拿到平均 6.33 分，超过接收线。<br>
  <sub>2025-04 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>
- **CycleResearcher**: [Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) · [代码](https://github.com/zhu-minjun/Researcher)<br>
  开源 LLM 以另一个经过训练的审稿 LLM 的评审为反馈，通过强化学习学习写论文；该审稿模型预测分数的误差比单个人类审稿人低 26.89%，生成论文在模拟评审中得 5.36 分（人类预印本 5.24，已接收论文 5.69）。<br>
  <sub>2024-10 · ICLR 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML · 证据 ○</sub>
- **DiscoPOP**: [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414) · [代码](https://github.com/luchris429/DiscoPOP)<br>
  GPT-4 逐轮编写偏好优化损失函数，以 MT-Bench 得分为反馈；发现的 DiscoPOP 在留出的 AlpacaEval 2.0 上对 GPT-4 的胜率从 DPO 的 11.23% 升到 13.21%，摘要任务上略逊于最优。<br>
  <sub>2024-06 · NeurIPS 2024 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · CS/ML · 证据 ○</sub>

## 元层面：改进科研智能体本身

- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [代码](https://github.com/facebookresearch/Hyperagents)<br>
  让自我改进的流程本身也可以修改：在论文评审和机器人奖励设计上学到的元智能体，迁移到未见过的奥赛级数学评分任务后，50 轮内把得分提高 0.630，迁移过去的 DGM 智能体为 0.0。<br>
  <sub>2026-03 · NeurIPS 2026 · 2 阶（改进者） · 改进：代码/框架、记忆 · 验证器：L2 L4 · 闭环 · CS/ML、数学、通用 · 证据 ●（图 3；图 2）</sub>
- ★ **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [代码](https://github.com/jennyzzt/dgm) · [博客](https://sakana.ai/dgm/)<br>
  编码智能体反复改写自身代码，并把各个变体存入档案库：SWE-bench 从 20.0% 升到 50.0%，多语言编程练习（Polyglot）从 14.2% 升到 30.7%，优于去掉自我改进或开放式探索的版本。<br>
  <sub>2025-05 · ICLR 2026 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 2；图 4）</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) · [代码](https://github.com/microsoft/stop)<br>
  GPT-4 改进器在 4 轮中改进自己；能迁移到未见任务，如 3-SAT 21.2%→75.1%；换成较弱的 LLM 会退化。<br>
  <sub>2023-10 · COLM 2024 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · CS/ML · 证据 ●（图 4；表 1）</sub>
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
