# 金融

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../finance.md)

金融不在主列表的收录范围（自然科学与数学）之内，因此这 43 条单独放在本页，不计入主列表的条目数和图。标注方式与主列表相同，在历史行情上回测算作执行类验证（L2）。多数系统报告的提升来自同一市场较晚时段的回测，失效模式部分的几篇表明，其中不少可能来自信息泄漏或反复搜索，宜与系统部分对照阅读。

## L2：可执行与仿真循环

- ★ **RD-Agent(Q)**: [R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization](https://arxiv.org/abs/2505.15155) · [代码](https://github.com/microsoft/RD-Agent)<br>
  在多臂老虎机调度下交替进行假设生成、因子与模型编码和行情回测；在留出的沪深 300 数据上年化收益 14.21%，Alpha158 因子库为 5.70%，所用因子约为后者的五分之一。<br>
  <sub>2025-05 · NeurIPS 2025 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 金融 · 证据 ○</sub>
- ★ **FinMem**: [A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design](https://arxiv.org/abs/2311.13743) · [代码](https://github.com/pipiku915/FinMem-LLM-StockTrading)<br>
  交易 agent 用 14 个月的训练期建立分层记忆，并保留到测试阶段；TSLA 上收益 61.8%，最好的深度强化学习基线为 33.3%；后续研究指出这段回测落在模型的预训练时间范围内。<br>
  <sub>2023-11 · AAAI Symposium Series 2024 · 1 阶（智能体） · 改进：记忆 · 闭环 · 金融 · 证据 ○</sub>
- **EvoQuantLab**: [Training-Free Dual-Loop Evolution for Auditable Quantitative Research](https://arxiv.org/abs/2610.17130)<br>
  外层 LLM 循环修订内层因子搜索所用的搜索与证伪规程，每个版本都有记录；样本外年化收益中证 500 为 18.34%，标普 500 为 21.30%，测试窗口只有两到三个半月。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：产物、验证器 · 闭环 · 金融 · 证据 ○</sub>
- **AlphaPilot**: [Multi-Turn Tool-Using LLM Agents for Adaptive Alpha Mining with Reinforcement Learning](https://arxiv.org/abs/2610.15488)<br>
  用强化学习训练会调用工具的 Qwen3-4B agent 多轮挖掘因子；在样本外滚动回测（2025 年 7 月至 2026 年 3 月，交易成本 10 个基点，3 次运行）中，平均总收益沪深 300 为 42.93%，中证 500 为 54.19%。<br>
  <sub>2026-10 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 金融 · 证据 ○</sub>
- **AQuA**: [Recursively Self-Improving Quantitative Trading Research Agents](https://arxiv.org/abs/2608.12841)<br>
  因子与模型配置两条研究循环把每次实验写入记忆，用来指导后续提案；在美股上，2021–2025 年留出期扣除成本后的多空夏普比率最高 2.50，但没有关闭记忆的对照实验。<br>
  <sub>2026-08 · arXiv · 1 阶（智能体） · 改进：记忆 · 半闭环 · 金融 · 证据 ○</sub>
- **AgonAlpha**: [Autonomous Alpha Discovery via Prompt Economy and Scalable Agentic Search](https://arxiv.org/abs/2608.11250) · [代码](https://github.com/AutoResearch-Factory/AgonAlpha)<br>
  把 Agon 科研系统用于 WorldQuant BRAIN 平台上的 alpha 搜索，并设有可否决提案的对抗评审；5 位用户、6 种模型后端下最好的 alpha 夏普比率为 3.48，全部来自平台的样本内区间。<br>
  <sub>2026-08 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **X-Alpha**: [An AI Quant Researcher with Memory-Driven Self-Evolution](https://arxiv.org/abs/2607.08332)<br>
  量化研究 agent 把以往各轮的经验存入记忆，指导后续各轮；在 2022–2025 年留出数据上，六种市场与持有期设定下，平均 RankIC 从第一代到最后一代提高 46% 至 295%。<br>
  <sub>2026-07 · arXiv · 1 阶（智能体） · 改进：记忆、产物 · 闭环 · 金融 · 证据 ●（图 3）</sub>
- **Koijen & Levy 2026**: [Assessing the Benefits of Optimized Agentic AI Systems for Asset Pricing](https://www.nber.org/papers/w35431) · [主页](https://explainingmarkets.ai)<br>
  用 GEPA 和 ACE 优化 LLM agent 的提示与上下文，从业绩电话会记录解释财报公告期收益；2025 年第四季度样本外 R² 接近 20%，此前研究约为 8%，检验只覆盖一个季度。<br>
  <sub>2026-06 · NBER Working Paper · 1 阶（智能体） · 改进：提示/策略、记忆 · 闭环 · 金融 · 证据 ○</sub>
- **SHARP**: [A Self-Evolving Human-Auditable Rubric Policy for Financial Trading Agents](https://arxiv.org/abs/2605.06822)<br>
  对至多 18 条交易规则组成的规则表做 5 轮逐条修改，只有滚动验证不下降才保留，随后冻结；用 GPT-4o-mini 时，三个行业的平均样本外收益从 0.6% 升到 20.9%。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：提示/策略 · 闭环 · 金融 · 证据 ○</sub>
- **QuantEvolver**: [From Feedback Loops to Policy Updates: Reinforcement Fine-Tuning for LLM-Based Alpha Factor Discovery](https://arxiv.org/abs/2605.15412) · [代码](https://github.com/QuantLLM/QuantEvolver)<br>
  以回测结果为奖励，用 GRPO 微调 Qwen3-14B，让因子生成模型本身变好；小时级加密货币数据上 RankIC 从 0.034 升到 0.059，沪深 300 上从 0.169 升到 0.192。<br>
  <sub>2026-05 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 金融 · 证据 ○</sub>
- **Kvasiuk et al. 2026**: [MadEvolve: Evolutionary Optimization of Trading Systems with Large Language Models](https://arxiv.org/abs/2605.23007)<br>
  用 LLM 进化比特币交易系统的代码，以 2024 年为验证期、2025 年为留出期；测试期夏普比率从 3.82 升到 5.65，但验证期利润只有 39%–54% 能在测试年保留。<br>
  <sub>2026-05 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 金融 · 证据 ○</sub>
- **Liu et al. 2026c**: [Can AI Do Financial Research? LLM-Guided Hypothesis Discovery in Asset Pricing](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6569258)<br>
  LLM 在逐代的提出、检验、修正循环中提出 280 个基于会计数据的收益信号；显著信号的比例从 44% 升到 78%，但 34 个留存信号中只有 9 个能提供 209 个已发表异象之外的信息，且全部为样本内结果。<br>
  <sub>2026-04 · SSRN · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **QuantaAlpha**: [An Evolutionary Framework for LLM-Driven Alpha Mining](https://arxiv.org/abs/2602.07085) · [代码](https://github.com/QuantaAlpha/QuantaAlpha)<br>
  通过变异与交叉进化因子挖掘轨迹；沪深 300 测试期（2022–2025）IC 为 0.047，年化收益 4.68%，较首版报告的 27.75% 大幅下调。<br>
  <sub>2026-02 · arXiv · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **FactorMiner**: [A Self-Evolving Agent with Skills and Experience Memory for Financial Alpha Discovery](https://arxiv.org/abs/2602.14670)<br>
  借助可复用技能和记录成败的经验记忆挖掘 alpha 因子；在中证 500 十分钟行情上，2025 年样本外因子库的 IC 为 8.25%，遗传编程为 6.04%。<br>
  <sub>2026-02 · KDD 2026 · 1 阶（智能体） · 改进：记忆、技能/工具 · 闭环 · 金融 · 证据 ○</sub>
- **CogAlpha**: [Cognitive Alpha Mining via LLM-Driven Code-Based Evolution](https://arxiv.org/abs/2511.18850) · [代码](https://github.com/OpenFinMind/CogAlpha_Prompt)<br>
  以 LLM 变异把 alpha 因子当作代码进化 24 代，并用单元测试防止前视泄漏；沪深 300 测试期（2021–2024）IC 为 0.059，Alpha158 因子库为 0.036。<br>
  <sub>2025-11 · ACL 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **Trading-R1**: [Financial Trading with LLM Reasoning via Reinforcement Learning](https://arxiv.org/abs/2509.11420) · [代码](https://github.com/TauricResearch/Trading-R1)<br>
  先做监督微调，再以波动率归一化的未来收益为奖励做强化学习，训练样本 10 万条、覆盖 14 只股票；在 6 只股票和 ETF 上风险调整后收益优于基线，但逐个标的看结果不一。<br>
  <sub>2025-09 · arXiv · 1 阶（智能体） · 改进：权重 · 闭环 · 金融 · 证据 ○</sub>
- **Alpha Jungle**: [Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining](https://arxiv.org/abs/2505.11122)<br>
  在公式化因子空间中做蒙特卡洛树搜索，由 LLM 依据回测反馈提出改进；沪深 300 测试期（2021–2024）IC 为 0.042，信息比率 0.94。<br>
  <sub>2025-05 · AAAI 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **AlphaAgent**: [LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay](https://arxiv.org/abs/2502.16789) · [代码](https://github.com/RndmVariableQ/AlphaAgent)<br>
  生成因子假设与代码时对原创性和复杂度加以约束，以减缓 alpha 衰减；2021–2024 年中证 500 年化超额收益 11.0%，标普 500 为 8.74%；独立复测的结果则弱得多。<br>
  <sub>2025-02 · KDD 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ○</sub>
- **FinCon**: [A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://arxiv.org/abs/2407.06567) · [代码](https://github.com/The-FinAI/FinCon)<br>
  风控 agent 在每个训练回合后改写共享的投资信念，并带入测试阶段；去掉信念更新后，GOOG 收益从 25.1% 变为 −11.9%；只有一段回测，且落在模型的预训练时间范围内。<br>
  <sub>2024-07 · NeurIPS 2024 · 1 阶（智能体） · 改进：记忆、提示/策略 · 闭环 · 金融 · 证据 ○</sub>
- **FinAgent**: [A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist](https://arxiv.org/abs/2402.18485)<br>
  多模态交易 agent，带两层反思与记忆检索；在 6 个股票与加密货币数据集上，回测平均收益比 9 个基线高 36% 以上。<br>
  <sub>2024-02 · KDD 2024 · 0 阶（产物） · 改进：记忆 · 闭环 · 金融 · 证据 ○</sub>

## L4：以判断驱动的科研智能体

- **ZeroPaper**: [An Autonomous Research System](https://doi.org/10.5281/zenodo.20127843) · [代码](https://github.com/alejandroll10/zeropaper)<br>
  包含十个阶段、六道对抗性关卡和约 30 个 agent 的自主科研系统，每篇金融论文的成本约 2 美元；作者展示了 22 篇论文，但不声称它们达到发表水平。<br>
  <sub>2026-05 · Zenodo · 0 阶（产物） · 改进：产物 · 闭环 · 金融 · 证据 ?</sub>

## 基准

- **Report2Alpha-Bench**: [Evaluating LLM Agents on End-to-End Quantitative Research](https://arxiv.org/abs/2611.27635)<br>
  在 7 轮回测反馈中把券商研报转写为因子代码，并在未见过的 2024–2025 年数据上评分。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **AutoAlphaBench**: [Can an Agent Find Alpha that Survives the Future?](https://arxiv.org/abs/2611.37610)<br>
  agent 找到的 alpha 能否在之后的数据上存活，共四种研究设定，其中一种在既往提案的基础上继续研究。<br>
  <sub>2026-11 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **Quant-Arena**: [Benchmarking LLM Agents for Quantitative Trading Research](https://arxiv.org/abs/2610.30113) · [主页](https://lab.einsia.ai/quant-arena)<br>
  在 2022–2023 年数据上至多五轮反馈后冻结策略，再在封存的 2024 年数据上检验；反馈对样本内得分的提升远大于对封存测试的提升。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：是</sub>
- **FactorBench**: [A Portfolio-Aware Benchmark for Automated Factor Mining](https://arxiv.org/abs/2610.06947) · [代码](https://github.com/ZhuoHan1998/FactorBench-Release)<br>
  比较 9 种因子挖掘方法（其中 3 个是 LLM agent）在 5 个市场上所得因子的有效性、时间外推、多样性和扣除成本后的组合价值。<br>
  <sub>2026-10 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **Pan et al. 2026**: [Agentic Empirical Asset Pricing: Methodological Foundations](https://arxiv.org/abs/2609.00731)<br>
  在一系列历史时点重跑 agent 的因子发现流程，评估所得因子的样本外价值、新颖性以及相对已有因子的增量。<br>
  <sub>2026-09 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **LiveTradeBench**: [Seeking Real-World Alpha with Large Language Models](https://arxiv.org/abs/2511.03628) · [代码](https://github.com/ulab-uiuc/live-trade-bench)<br>
  21 个 LLM 连续 50 天实盘交易；通用对话排行榜的名次不能预测交易表现。<br>
  <sub>2025-11 · arXiv · 评判：L2 · 跨轮次：否</sub>
- **DeepFund**: [Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking](https://arxiv.org/abs/2505.11065) · [代码](https://github.com/HKUSTDial/DeepFund)<br>
  LLM agent 在其训练截止日期之后的实时行情上管理基金。<br>
  <sub>2025-05 · NeurIPS 2025 D&B · 评判：L2 · 跨轮次：否</sub>
- **InvestorBench**: [A Benchmark for Financial Decision-Making Tasks with LLM-based Agent](https://arxiv.org/abs/2412.18174)<br>
  13 种基础模型驱动的 agent 在股票、加密货币和 ETF 上的交易决策，回测含预热阶段。<br>
  <sub>2024-12 · ACL 2025 · 评判：L2 · 跨轮次：否</sub>

## 失效模式与安全

- ★ **Novy-Marx & Velikov 2026**: [AI-Powered (Finance) Scholarship](https://www.nber.org/papers/w33363) · [代码](https://github.com/velikov-mihail/AI-Powered-Scholarship)<br>
  从 3 万多个会计信号中筛出通过标准异象检验流程的 96 个，再让 LLM 为每个信号写三篇完整论文，各配不同理论，部分引用为虚构；作者称之为工业化的 HARKing（先看结果再编假设）。<br>
  <sub>2025-01 · Journal of Economic Literature 2026</sub>
- **Zhang 2026**: [Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers](https://arxiv.org/abs/2611.18934) · [代码](https://github.com/henryzhangpku/llm-trading-evidence-audit)<br>
  对 91 篇 LLM 交易论文的预注册审查发现：51% 未扣除交易成本，测试窗口中位数为 12 个月；在 51 篇无法确认测试期晚于训练截止日期的论文中，98% 没有截止日期之后或实盘的检验。<br>
  <sub>2026-11 · arXiv</sub>
- **He 2026**: [Auditing LLM Alpha-Factor Mining: Metric Provenance and Full-Cohort Reanalysis](https://arxiv.org/abs/2610.29500)<br>
  重新分析 LLM alpha 挖掘论文中的 923 个因子：671 个 RankIC 为正，但未经训练的参照因子同样为正，因此这一指标本身不能说明 agent 有能力。<br>
  <sub>2026-10 · ICAIF 2026 Workshop (AI4F)</sub>
- **Gençay 2026**: [What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery](https://arxiv.org/abs/2608.27734)<br>
  记录 LLM agent 评估过的每一个策略并按试验次数校正后，在 453 只美股和 39 只 ETF 上，LLM 发现的策略全部被拒；而一个故意泄漏未来信息的策略却能通过常用的过拟合检验。<br>
  <sub>2026-08 · arXiv</sub>
- **FinCAD**: [Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with Large Language Models](https://arxiv.org/abs/2605.24564) · [代码](https://github.com/waylonli/FinCAD)<br>
  在解码时校正模型记住的行情结果后，五个 7B–14B 模型的样本内回测平均收益最多下降 67.1%，而 2025 年样本外结果几乎不变。<br>
  <sub>2026-05 · EMNLP 2026</sub>
- **Trade-R1**: [Bridging Verifiable Rewards to Stochastic Environments via Process-Level Reasoning Verification](https://arxiv.org/abs/2601.03948)<br>
  直接以 A 股收益为奖励做强化学习，样本内收益从 32.6% 升到 37.6%，但推理与所引证据的一致性从 0.90 降到 0.44，在美股上的夏普比率从 2.18 降到 1.71。<br>
  <sub>2026-01 · arXiv</sub>
- **Profit Mirage**: [Revisiting Information Leakage in LLM-based Financial Agents](https://arxiv.org/abs/2510.07920)<br>
  FinMem、FinAgent、QuantAgent、FinCon 和 TradingAgents 在模型知识截止日期之后，回测夏普比率下降 51%–62%，而两个时期的市场收益相近。<br>
  <sub>2025-10 · arXiv</sub>
- **FINSABER**: [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) · [代码](https://github.com/waylonli/FINSABER)<br>
  在二十年、100 多个标的上做控制偏差的回测；LLM 投资策略报告的优势大多消失，牛市中过于保守，熊市中过于激进。<br>
  <sub>2025-05 · KDD 2026 D&B</sub>
- **Lopez-Lira et al. 2025**: [The Memorization Problem: Can We Trust LLMs' Economic Forecasts?](https://arxiv.org/abs/2504.14765)<br>
  LLM 能准确回忆训练截止日期之前的经济与金融数值，指令和遮蔽都无法阻止；因此在这一时段内检验的预测可能只是回忆，而非预测。<br>
  <sub>2025-04 · arXiv</sub>

## 理论、预测与测量

- **Muravyev 2026**: [Does Empirical Finance Replicate?](https://dmurav.com/replications/)<br>
  用自主 LLM 流程重做 2000–2020 年 Journal of Finance、JFE 和 RFS 论文的核心结果；多数能在样本内重现，但只有 42% 在之后的数据中保持原有的符号和显著性。<br>
  <sub>2026-08 · SSRN</sub>

## 综述与立场论文

- [Generative AI and Finance](https://doi.org/10.1146/annurev-financial-112923-020503)<br>
  主题：生成式 AI 对企业的冲击，以及它对金融研究方式的改变。梳理生成式 AI 在金融领域的早期证据，并为金融经济学者提供 AI 研究工具的实用指南。<br>
  <sub>2024-10 · Annual Review of Financial Economics 2025</sub>

## 前身工作

- **TradingAgents**: [Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138) · [代码](https://github.com/TauricResearch/TradingAgents)<br>
  由分析师、研究员、交易员和风控组成的多 agent 交易公司框架，许多后续工作以它为基础；但没有跨运行累积改进的循环。<br>
  <sub>2024-12 · AAAI 2025 Workshop (MARW)</sub>
- **Alpha-GPT**: [Human-AI Interactive Alpha Mining for Quantitative Investment](https://arxiv.org/abs/2308.00016)<br>
  人机交互式 alpha 挖掘，每一轮由分析师把握方向；在 WorldQuant IQC 竞赛的 4.1 万多支队伍中进入前十。<br>
  <sub>2023-07 · EMNLP 2025 Demos</sub>
- **AlphaGen**: [Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning](https://arxiv.org/abs/2306.12964) · [代码](https://github.com/RL-MLDM/alphagen)<br>
  以回测指标为奖励、用强化学习搜索公式化 alpha 因子组合；多数 LLM 因子挖掘系统都以它为基线。<br>
  <sub>2023-05 · KDD 2023 (ADS)</sub>

## 发表渠道

该领域主要的发表渠道。名称后的数字是本页条目中发表于该处的篇数。

- **金融学期刊**: Journal of Finance, Journal of Financial Economics, Review of Financial Studies, Journal of Financial and Quantitative Analysis, Review of Finance, Management Science, Annual Review of Financial Economics (1)
- **经济学期刊**: American Economic Review, Econometrica, Journal of Political Economy, Quarterly Journal of Economics, Review of Economic Studies, Journal of Economic Literature (1)
- **会议**: ACM ICAIF (1), KDD (5), AAAI (3), NeurIPS (3), ICML, ICLR, ACL, EMNLP and NAACL (4)
- **工作论文**: NBER (1), SSRN (2), CEPR
