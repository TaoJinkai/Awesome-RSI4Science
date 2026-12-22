# 数学

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../math.md)

[主列表](../../README_zh.md)中有 103 条标注为数学。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L1：形式化验证循环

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

## L2：可执行与仿真循环

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [代码](https://github.com/test-time-training/discover) · [主页](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b 对每个问题做 RL：在 Erdős 重叠问题、GPUMode 内核（最高 2 倍）、AtCoder、单细胞去噪上刷新 SOTA。<br>
  <sub>2026-01 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、生物 · 证据 ●（图 1；表 4）</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [代码](https://github.com/google-deepmind/alphaevolve_results) · [博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  由 Gemini 驱动的代码进化在 50 多个开放数学问题中约 20% 上改进了已知最好构造，用 48 次乘法完成 4×4 复矩阵乘法，并使 Gemini 内核平均提速 23%，训练时间缩短 1%。<br>
  <sub>2025-06 · arXiv · 0 阶（产物） · 改进：产物、代码/框架、提示/策略 · 闭环 · 数学、CS/ML · 证据 ●（第 3.3.2 节；图 8）</sub>
- ★ **PatternBoost**: [Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) · [代码](https://github.com/zawagner22/transformers_math_experiments) · [博客](https://quomodocumque.wordpress.com/2024/12/15/patternboost-yet-another-paper-about-math-and-ai/)<br>
  局部搜索与用最优构造重训 Transformer 交替进行，推翻了一个 30 年的猜想。<br>
  <sub>2024-11 · arXiv · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ●（图 7；表 2）</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [代码](https://github.com/google-deepmind/funsearch) · [博客](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  演化由 LLM 编写、经自动评估器打分的程序：在 8 维找到已知最大的帽集（512 个点，任意三点不共线），并得到在未见实例上优于 best fit 的在线装箱启发式。<br>
  <sub>2023-12 · Nature 2023 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ●（表 1）</sub>
- **Lee et al. 2026**: [Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs](https://arxiv.org/abs/2611.31611)<br>
  由小型开源模型组成的多 agent 循环进化 Krylov 方法、预条件子与神经算子的组合；在三维声散射和弹性问题上，迭代次数分别降到 Jacobi 预条件 Krylov 方法的 1/4.7 和 1/60。<br>
  <sub>2026-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  跨会话保留研究历史与分层记忆，输出由固定验证器评分：120 项刷新纪录的结果，其中 20 项为数值界纪录；在 30 个 FrontierOR 任务上用同一模型比 Codex 高 5.4%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [代码](https://github.com/cheikh025/Organon)<br>
  单个智能体在运行中改写自己的搜索策略、工具、记忆和自我调整规则：在 ALE-Bench Lite 的 10 场 AtCoder 启发式竞赛上全部优于对比框架，留出集平均表现比 EvoX 高 20.5%。<br>
  <sub>2026-10 · arXiv · 2 阶（改进者） · 改进：代码/框架、记忆、技能/工具 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [代码](https://github.com/Human-Agent-Society/reef)<br>
  测试时用强化学习训练一个小引导模型提出策略改动，由冻结的大模型实现：在多联骨牌填充、AtCoder 启发式竞赛 AHC058、Lasso 任务和 GPU 内核 TriMul 上超过此前最好的解。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ○</sub>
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
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  以 PDE 残差和相对参考解的误差为奖励做 GRPO 后训练，14B 模型在训练过的 PDE 类型上 pass@1 从 0.06 升到 0.89；在 10 个未见过的 PDE 上，7B 模型的 pass@8 从 0.28 升到 0.57。<br>
  <sub>2026-07 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、物理 · 证据 ○</sub>
- **MLEvolve**: [A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [代码](https://github.com/InternScience/MLEvolve) · [主页](https://internscience.github.io/MLEvolve/)<br>
  回顾式记忆在搜索分支和任务之间复用：12 小时预算下 MLE-bench 奖牌率最高，并在数学优化任务上超过 AlphaEvolve。<br>
  <sub>2026-06 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [主页](https://open-galapagos.github.io/evolution_finetuning/)<br>
  2B–9B 开源模型在 371 个任务上用自身演化搜索的轨迹微调：在 22 个留出任务上平均比基座模型高 10.22%。<br>
  <sub>2026-06 · NeurIPS 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML · 证据 ●（表 3）</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [代码](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  把 LLM 驱动的程序演化改写为序贯蒙特卡洛采样，并给出所需 LLM 调用次数的上界：在数学、代码加速（AlgoTune）、符号回归和 GPT 预训练任务中，多数任务得分高于另外三个演化框架，调用次数还更少。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Slyvka et al. 2026**: [Learning Minimally Rigid Graphs with High Realization Counts](https://arxiv.org/abs/2605.12427) · [代码](https://github.com/Esestree/RL-min-rigid-graphs)<br>
  策略网络每轮用自己找到的最好图重新训练，逐步构造极小刚性图，寻找同一组边长下可实现形状最多的图：平面情形达到已知最优，球面情形刷新纪录。<br>
  <sub>2026-05 · IJCAI 2026 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  把已解决的问题、所用方法和结果存成案例库，用来指导新问题：Helmholtz 方程一次通过（不用案例库要 10 次），4 个 PDE 上误差低于专家设计的 PINN，阿波罗指令舱高超声速载荷与实验相差不到 1.8%。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：记忆 · 半闭环 · 物理、数学 · 证据 ○</sub>
- **Du et al. 2026**: [Trees and Graphs with Non Log-concave Dominating Set Sequence via AI Tools](https://arxiv.org/abs/2605.02193) · [代码](https://github.com/sheilman77/dominating_sets_PatternBoost)<br>
  PatternBoost 重新找到已知的非对数凹树，并给出新的支配集序列非对数凹的树和图；它没找到有两处违反的例子，这类例子由作者手工构造。<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (MATH-AI) · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Bhan et al. 2026**: [New Bounds for Zarankiewicz Numbers via Reinforced LLM Evolutionary Search](https://arxiv.org/abs/2605.01120)<br>
  用 OpenEvolve 配合专为不含 K3,3 的二部图设计的奖励，首次确定 Z(11,21,3,3)=116、Z(11,22,3,3)=121 和 Z(12,22,3,3)=132 三个精确值，另给出 41 个数的下界，每组参数花费不到 30 美元。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [代码](https://github.com/wq-will/SimpleTES)<br>
  结构化的评估驱动测试时搜索让反馈信号逐步累积，再按轨迹最终结果做后训练：得到误差更低的全脑神经活动预测器、已报道最快的 TriMul 内核，并在留出的数学问题上提升。<br>
  <sub>2026-04 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 数学、CS/ML、物理、生物 · 证据 ●（图 6j；图 6l）</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [代码](https://github.com/Human-Agent-Society/CORAL)<br>
  长时间运行的智能体共享持久记忆，评估器与之隔离：在 10 个任务上取得最好结果，改进速度高 3–10 倍；Anthropic 内核任务从 1,363 降到 1,103 个周期。<br>
  <sub>2026-04 · COLM 2026 · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Nagda et al. 2026**: [Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)<br>
  AlphaEvolve 写出的搜索程序提高了九个经典 Ramsey 数的下界，如 R(4,16) 从 170 到 174、R(4,19) 从 213 到 219，并复现了所有已知精确值。<br>
  <sub>2026-03 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ●（表 1）</sub>
- **ImprovEvolve**: [Basin-Hopping Meets LLM-Guided Evolutionary Search](https://arxiv.org/abs/2602.10233)<br>
  演化盆地跳跃搜索的初始化、局部改进和扰动三个算子：11、12、15、16 个六边形的装填刷新最好结果，第二自相关不等式下界从 0.96102 提到 0.96258，球面码最多改进 2.4%。<br>
  <sub>2026-02 · ICML 2026 Workshop (AI for Math) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [代码](https://github.com/skydiscover-ai/skydiscover) · [主页](https://skydiscover-ai.github.io/)<br>
  在进化解的同时进化自己的搜索策略（如何挑选和改动已有解）：在近 200 个任务的多数上超过 AlphaEvolve、OpenEvolve 和 ShinkaEvolve；在十场 AtCoder 启发式竞赛上平均得分 1958，ShinkaEvolve 为 1915。<br>
  <sub>2026-02 · COLM 2026 · 2 阶（改进者） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [代码](https://github.com/Daviddjddu/Autonumerics)<br>
  根据自然语言描述的 PDE，由 agent 选择数值格式，并实现、调试和验证经典求解器，共测试 24 个问题；在 CodePDE 的 5 道题上，误差的几何平均比 CodePDE 和 FNO 低约 6 个数量级。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [代码](https://github.com/skydiscover-ai/skydiscover)<br>
  探索强度和计算预算随累计改进信号调整：在 185 个优化问题上优于开源演化框架。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [代码](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  测试时从空工具库起步，GPT-3.5 在 SciBench 上准确率 0.45，最强基线为 0.37；在 1590 题的 SciEvo 上为 0.62，基线为 0.56。<br>
  <sub>2026-01 · arXiv · 1 阶（智能体） · 改进：技能/工具 · 闭环 · 物理、化学、数学、材料 · 证据 ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [代码](https://github.com/baidu-baige/LoongFlow)<br>
  LLM 对每次代码修改先规划、再执行、后总结，并借助保留多样解的演化记忆：在 AlphaEvolve 的数学问题和 Kaggle 任务上，搜索效率比代码演化工具 OpenEvolve 和 ShinkaEvolve 最多高 60%。<br>
  <sub>2025-12 · arXiv · 1 阶（智能体） · 改进：记忆 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **ThetaEvolve**: [Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) · [代码](https://github.com/ypwang61/ThetaEvolve)<br>
  测试时 RL 让 8B 开源模型刷新圆填充、自相关等最优界；检查点可迁移到未见任务。<br>
  <sub>2025-11 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ●（图 3）</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [代码](https://github.com/answers111/alpha-research)<br>
  想法先经模拟同行评审奖励筛选，再由程序执行检验：在 8 个开放问题中的 6 个上优于其他发现智能体，并找到已知最好的圆填充。<br>
  <sub>2025-11 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **AlphaEvolve-Math**: [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864) · [代码](https://github.com/google-deepmind/alphaevolve_repository_of_problems) · [主页](https://google-deepmind.github.io/alphaevolve_repository_of_problems/) · [博客](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)<br>
  67 个问题：多数已知最优构造被重新发现，若干被改进；部分推广为对所有 n 成立的公式，并配 AlphaProof 证明。<br>
  <sub>2025-11 · PNAS 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ●（图 1；表 2）</sub>
- **Sadikov 2025**: [LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design](https://arxiv.org/abs/2510.03650) · [代码](https://github.com/hockeyguy123/openevolve-star-discrepancy)<br>
  用 LLM 引导的程序演化设计准蒙特卡洛积分所用的低差异点集：N ≥ 40 的二维点集刷新已知最好结果，三维点集在已证明最优的范围（N ≤ 8）之外也有改进，演化出的 Sobol' 参数积分误差低于常用的 Joe–Kuo 参数。<br>
  <sub>2025-10 · ICLR 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学 · 证据 ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [代码](https://github.com/baidubce/FM-Agent)<br>
  以专家引导的初始解为起点做演化搜索：在 AtCoder 启发式优化竞赛基准 ALE-Bench 上得 1976.3 分（提高 5.2%），在 MLE-bench 上达到 43.56%，GPU 内核最高提速 20 倍（KernelBench），并在若干经典数学问题上刷新最好结果。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · CS/ML、数学 · 证据 ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [代码](https://github.com/liugangcode/deepevolve)<br>
  在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。<br>
  <sub>2025-10 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 化学、生物、材料、数学 · 证据 ○</sub>
- **CodeEvolve**: [an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [代码](https://github.com/inter-co/science-codeevolve)<br>
  开源的岛屿模型演化：在 9 个问题中的 5 个上达到或超过 AlphaEvolve 报告的结果，在 6 个上优于 OpenEvolve 和 ShinkaEvolve；用开源 30B 代码模型即可在两个圆填充实例上超过 AlphaEvolve，成本约为十分之一。<br>
  <sub>2025-10 · EMNLP 2026 Findings · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **ShinkaEvolve**: [Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [代码](https://github.com/SakanaAI/ShinkaEvolve) · [主页](https://sakanaai.github.io/ShinkaEvolve/) · [博客](https://sakana.ai/shinka-evolve/)<br>
  注重采样效率的开源 LLM 程序进化框架：约 150 次采样即得到优于此前报告的 26 圆填充，还进化出 AIME 数学推理框架、更好的竞赛编程解和新的混合专家负载均衡损失。<br>
  <sub>2025-09 · ICLR 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve 找到新的归约构件：MAX-4-CUT 在 0.987 以内近似是 NP 难的（原为 0.9883），度量 TSP 在 111/110 以内（原为 117/116）。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ●（第 3.2 节）</sub>
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [博客](https://huggingface.co/blog/codelion/openevolve)<br>
  AlphaEvolve 的开源复现，重现了其 26 圆填充结果（半径和 2.634 对 2.635），并支撑了后续工作，如 ADRS 的系统算法和首次确定的三个 Zarankiewicz 数精确值。<br>
  <sub>2025-05 · GitHub (software) · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [代码](https://github.com/LithiumDA/CodePDE)<br>
  把 PDE 求解当作 LLM 代码生成，配合自我调试与迭代改进；最多四轮调试把无错率从 41% 提到 84%，改进后的求解器在 5 类 PDE 中有 4 类超过人工编写的参考实现。<br>
  <sub>2025-05 · TMLR · 0 阶（产物） · 改进：产物 · 闭环 · 数学、物理 · 证据 ○</sub>
- **PSL**: [Progressive Self-Learning for Domain Adaptation on Symbolic Regression of Integer Sequences](https://doi.org/10.1609/aaai.v39i2.32162)<br>
  每轮把在 OEIS 目标序列上验证正确的公式加回训练数据；优于此前的整数序列符号回归方法。<br>
  <sub>2025-04 · AAAI 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · 数学 · 证据 ○</sub>
- **OptimAI**: [Optimization from Natural Language Using LLM-Powered AI Agents](https://arxiv.org/abs/2504.16918)<br>
  从自然语言描述出发，自动建模并求解优化问题。在 NLP4LP 上准确率 88.1%（此前最好 71.6%），在 Optibench 上 82.3%。<br>
  <sub>2025-04 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [代码](https://github.com/CLAIRE-Labo/EvoTune) · [主页](https://claire-labo.github.io/EvoTune/)<br>
  用强化学习在自身发现上微调驱动 FunSearch 式进化搜索的 LLM：用 1–3.8B 模型，在留出的装箱、旅行商和 flatpack 实例上均优于 FunSearch（如最优性差距 3.77→3.21）。<br>
  <sub>2025-04 · COLM 2025 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、数学 · 证据 ●（表 1；图 2）</sub>
- **Mehrabian et al. 2023**: [Finding Increasingly Large Extremal Graphs with AlphaZero and Tabu Search](https://arxiv.org/abs/2311.03583)<br>
  课程式地把最好的图和训练好的网络带到更大规模：为一个 Erdős 极值图问题（无 3、4 圈）给出新的下界。<br>
  <sub>2023-11 · IJCAI 2024 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>
- **Gauthier & Urban 2022**: [Learning Program Synthesis for Integer Sequences from Scratch](https://arxiv.org/abs/2202.11908) · [代码](https://github.com/barakeel/oeis-synthesis)<br>
  只用自己验证过的程序训练的自学习树搜索：在没有人工示例的情况下解出 27,987 个 OEIS 序列。<br>
  <sub>2022-02 · AAAI 2023 · 1 阶（智能体） · 改进：权重、产物 · 闭环 · 数学 · 证据 ○</sub>

## L4：以判断驱动的科研智能体

- ★ **rStar-Math**: [Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) · [代码](https://github.com/microsoft/rStar)<br>
  7B 数学模型和 7B 步骤评分奖励模型用自己经树搜索生成并验证的解题过程连续训练四轮，MATH 准确率从 58.8% 升到 89.4%，AIME 2024 从 0% 升到 50.0%。<br>
  <sub>2025-01 · ICML 2025 · 1 阶（智能体） · 改进：权重、验证器 · 闭环 · 数学 · 证据 ●（表 6）</sub>
- **Bolzano**: [From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  并行证明智能体与验证智能体共享一份可读的研究状态；在约 3,800 个开放问题上无需逐题人工引导，解出约 200 个，并回答了 STOC 2026 论文中的四个问题，已获原作者确认。<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · 0 阶（产物） · 改进：产物 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **DeepSeekMath-V2**: [Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) · [代码](https://github.com/deepseek-ai/DeepSeek-Math-V2)<br>
  用验证器奖励生成器；验证器在自己标注的难证明上重训：IMO 2025 金牌水平，Putnam 2024 118/120。<br>
  <sub>2025-11 · arXiv · 1 阶（智能体） · 改进：权重、验证器 · 半闭环 · 数学 · 证据 ○</sub>

## 元层面：改进科研智能体本身

- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [代码](https://github.com/facebookresearch/Hyperagents)<br>
  让自我改进的流程本身也可以修改：在论文评审和机器人奖励设计上学到的元智能体，迁移到未见过的奥赛级数学评分任务后，50 轮内把得分提高 0.630，迁移过去的 DGM 智能体为 0.0。<br>
  <sub>2026-03 · NeurIPS 2026 · 2 阶（改进者） · 改进：代码/框架、记忆 · 验证器：L2 L4 · 闭环 · CS/ML、数学、通用 · 证据 ●（图 3；图 2）</sub>
- ★ **ADAS**: [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) · [代码](https://github.com/ShengranHu/ADAS) · [主页](https://www.shengranhu.com/ADAS/)<br>
  元智能体用代码编写新的 LLM 智能体，并参考不断扩充的已有设计库：比最好的人工设计智能体在阅读理解 DROP 上 F1 高 13.6，在多语言数学 MGSM 上高 14.4 个百分点，迁移到 GSM8K 时高 25.9 个百分点。<br>
  <sub>2024-08 · ICLR 2025 · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · 通用、数学 · 证据 ●（图 3a；表 1）</sub>
- **EvoAlloc**: [A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)<br>
  在 ShinkaEvolve 中，分配器根据积累的搜索经验改写自己决定评估哪些候选的规则：同等预算下，AIME 推理框架和圆填充的最终得分分别高 12.0% 和 8.7%；达到基线水平所需的完整评估少 59–82%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：记忆、提示/策略 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Dream-RSI**: [Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) · [代码](https://github.com/zhengkid/Dream-RSI)<br>
  把以往的发现树当作回放模拟器，离线改写探索策略：在六个留出的 Lasso 数据集上，找到的求解器平均耗时 2931 毫秒，固定探索为 3587 毫秒，智能体调用 317 次，对方为 550 次。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：代码/框架 · 验证器：L2 · 闭环 · 数学、CS/ML · 证据 ○</sub>
- **Metaⁿ**: [Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [代码](https://github.com/minnesotanlp/meta-n)<br>
  固定的元操作读取下层的执行记录和代码，写出新一层策略与辅助代码：在 ARC-AGI-2 留出题上只有它解出了题目，在留出的组合优化任务（CO-Bench）上比 OpenEvolve 高 0.168。<br>
  <sub>2026-08 · NeurIPS 2026 · 1 阶（智能体） · 改进：代码/框架、技能/工具 · 验证器：L2 · 闭环 · 数学、CS/ML、通用 · 证据 ●（表 2；图 7）</sub>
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
- **Gödel Agent**: [A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) · [代码](https://github.com/Arvid-pku/Godel_Agent)<br>
  LLM 智能体可以改写自身的代码和逻辑，包括负责自我改进的例程本身：在多语言小学数学题 MGSM 上达到 64.2%，ADAS 元智能体搜索得到的智能体为 53.4%。<br>
  <sub>2024-10 · ACL 2025 · 2 阶（改进者） · 改进：代码/框架 · 验证器：L2 · 闭环 · 数学、通用 · 证据 ○</sub>
