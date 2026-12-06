# Finance

[All topics](README.md) · [Main list](../README.md) · [中文](zh/finance.md)

Finance lies outside the main list's scope, the natural sciences and mathematics, so its 43 entries are kept on this page and are not counted in the main list or its figures. They are annotated in the same way. Backtests on historical market data count as execution (L2). Most reported gains come from a later window of the same market, and several entries under failure modes show how much of that can be leakage or search; they are best read alongside the systems.

## L2: Executable and simulated loops

- ★ **RD-Agent(Q)**: [R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization](https://arxiv.org/abs/2505.15155) · [code](https://github.com/microsoft/RD-Agent)<br>
  Alternates hypothesis generation, factor and model code, and market backtests under a bandit scheduler; on held-out CSI 300 data it reaches 14.21% annualized return against 5.70% for the Alpha158 library, with about a fifth of the factors.<br>
  <sub>2025-05 · NeurIPS 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Finance · Evidence ○</sub>
- ★ **FinMem**: [A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design](https://arxiv.org/abs/2311.13743) · [code](https://github.com/pipiku915/FinMem-LLM-StockTrading)<br>
  A trading agent builds layered memory over a 14-month training pass and keeps it for testing; on TSLA it returns 61.8% against 33.3% for the best deep-RL baseline, in a backtest later shown to fall inside the model's pretraining window.<br>
  <sub>2023-11 · AAAI Symposium Series 2024 · Order 1 (agent) · Improves: Memory · Loop: closed · Finance · Evidence ○</sub>
- **EvoQuantLab**: [Training-Free Dual-Loop Evolution for Auditable Quantitative Research](https://arxiv.org/abs/2610.17130)<br>
  An outer LLM loop revises the search and falsification protocol of the inner factor search, logging every version; out-of-sample annualized return is 18.34% on CSI 500 and 21.30% on the S&P 500, over windows of two to three and a half months.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Artifact, Verifier · Loop: closed · Finance · Evidence ○</sub>
- **AlphaPilot**: [Multi-Turn Tool-Using LLM Agents for Adaptive Alpha Mining with Reinforcement Learning](https://arxiv.org/abs/2610.15488)<br>
  Trains a tool-using Qwen3-4B agent with reinforcement learning to mine factors over several turns; in an out-of-sample rolling backtest (July 2025 to March 2026, 10 bp costs, 3 runs) mean total return is 42.93% on CSI 300 and 54.19% on CSI 500.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Finance · Evidence ○</sub>
- **AQuA**: [Recursively Self-Improving Quantitative Trading Research Agents](https://arxiv.org/abs/2608.12841)<br>
  Two research loops, for factors and for model configuration, log every experiment to a memory that guides later proposals; on US equities the held-out 2021–2025 long-short Sharpe ratio reaches up to 2.50 after costs, with no memory-off ablation.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory · Loop: partial · Finance · Evidence ○</sub>
- **AgonAlpha**: [Autonomous Alpha Discovery via Prompt Economy and Scalable Agentic Search](https://arxiv.org/abs/2608.11250) · [code](https://github.com/AutoResearch-Factory/AgonAlpha)<br>
  Applies the Agon research system to alpha search on the WorldQuant BRAIN platform, with an adversarial reviewer that can veto; across 5 users and 6 model backends the best alpha reaches a Sharpe ratio of 3.48, all within the platform's in-sample window.<br>
  <sub>2026-08 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **X-Alpha**: [An AI Quant Researcher with Memory-Driven Self-Evolution](https://arxiv.org/abs/2607.08332)<br>
  A quant research agent keeps a memory of past cycles that steers later ones; on held-out 2022–2025 data, mean RankIC rises from the first to the last generation by 46% to 295% across six market and horizon settings.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Artifact · Loop: closed · Finance · Evidence ● (Fig. 3)</sub>
- **Koijen & Levy 2026**: [Assessing the Benefits of Optimized Agentic AI Systems for Asset Pricing](https://www.nber.org/papers/w35431) · [project](https://explainingmarkets.ai)<br>
  Optimizes the prompts and context of LLM agents (GEPA and ACE) to explain earnings-announcement returns from call transcripts; out-of-sample R² for Q4 2025 rises to nearly 20%, against about 8% in prior work, over a single quarter.<br>
  <sub>2026-06 · NBER Working Paper · Order 1 (agent) · Improves: Prompt, Memory · Loop: closed · Finance · Evidence ○</sub>
- **SHARP**: [A Self-Evolving Human-Auditable Rubric Policy for Financial Trading Agents](https://arxiv.org/abs/2605.06822)<br>
  Edits a rubric of at most 18 trading rules over 5 rounds, keeping an edit only if walk-forward validation does not drop, then freezes it; with GPT-4o-mini, average out-of-sample return across three sectors rises from 0.6% to 20.9%.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Prompt · Loop: closed · Finance · Evidence ○</sub>
- **QuantEvolver**: [From Feedback Loops to Policy Updates: Reinforcement Fine-Tuning for LLM-Based Alpha Factor Discovery](https://arxiv.org/abs/2605.15412) · [code](https://github.com/QuantLLM/QuantEvolver)<br>
  Fine-tunes Qwen3-14B with GRPO on backtest rewards so that the factor generator itself improves; RankIC rises from 0.034 to 0.059 on hourly crypto data and from 0.169 to 0.192 on CSI 300.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Finance · Evidence ○</sub>
- **Kvasiuk et al. 2026**: [MadEvolve: Evolutionary Optimization of Trading Systems with Large Language Models](https://arxiv.org/abs/2605.23007)<br>
  Evolves the code of a bitcoin trading system with LLMs, validating on 2024 and holding out 2025; test Sharpe ratio rises from 3.82 to 5.65, but only 39–54% of validation profit survives into the test year.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Finance · Evidence ○</sub>
- **Liu et al. 2026c**: [Can AI Do Financial Research? LLM-Guided Hypothesis Discovery in Asset Pricing](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6569258)<br>
  An LLM proposed 280 accounting-based return signals over successive propose–test–revise generations; the share that was significant rose from 44% to 78%, but only 9 of 34 survivors added information beyond 209 published anomalies, all in sample.<br>
  <sub>2026-04 · SSRN · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **QuantaAlpha**: [An Evolutionary Framework for LLM-Driven Alpha Mining](https://arxiv.org/abs/2602.07085) · [code](https://github.com/QuantaAlpha/QuantaAlpha)<br>
  Evolves factor-mining trajectories by mutation and crossover; on CSI 300 test data (2022–2025) it reaches IC 0.047 and 4.68% annualized return, revised down from the 27.75% reported in its first version.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **FactorMiner**: [A Self-Evolving Agent with Skills and Experience Memory for Financial Alpha Discovery](https://arxiv.org/abs/2602.14670)<br>
  Mines alpha factors with reusable skills and an experience memory of what passed and failed; its out-of-sample 2025 factor library on CSI 500 ten-minute bars reaches IC 8.25%, against 6.04% for genetic programming.<br>
  <sub>2026-02 · KDD 2026 · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Finance · Evidence ○</sub>
- **CogAlpha**: [Cognitive Alpha Mining via LLM-Driven Code-Based Evolution](https://arxiv.org/abs/2511.18850) · [code](https://github.com/OpenFinMind/CogAlpha_Prompt)<br>
  Evolves alpha factors as code over 24 generations of LLM mutation, with a unit test against look-ahead leakage; on CSI 300 test data (2021–2024) IC reaches 0.059 against 0.036 for the Alpha158 library.<br>
  <sub>2025-11 · ACL 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **Trading-R1**: [Financial Trading with LLM Reasoning via Reinforcement Learning](https://arxiv.org/abs/2509.11420) · [code](https://github.com/TauricResearch/Trading-R1)<br>
  Supervised fine-tuning followed by reinforcement learning on volatility-normalized forward returns, trained on 100,000 samples from 14 equities; better risk-adjusted returns than baselines on six equities and ETFs, though per-ticker results are mixed.<br>
  <sub>2025-09 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Finance · Evidence ○</sub>
- **Alpha Jungle**: [Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining](https://arxiv.org/abs/2505.11122)<br>
  Monte Carlo tree search over formulaic factors, with an LLM proposing refinements from backtest feedback; on CSI 300 test data (2021–2024) it reaches IC 0.042 and an information ratio of 0.94.<br>
  <sub>2025-05 · AAAI 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **AlphaAgent**: [LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay](https://arxiv.org/abs/2502.16789) · [code](https://github.com/RndmVariableQ/AlphaAgent)<br>
  Generates factor hypotheses and code under originality and complexity penalties to slow alpha decay; 11.0% annualized excess return on CSI 500 and 8.74% on the S&P 500 over 2021–2024, though independent re-tests find much weaker results.<br>
  <sub>2025-02 · KDD 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ○</sub>
- **FinCon**: [A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://arxiv.org/abs/2407.06567) · [code](https://github.com/The-FinAI/FinCon)<br>
  A risk-control agent rewrites shared investment beliefs after each training episode and carries them into testing; removing belief updates turns a GOOG return of 25.1% into −11.9%, in one backtest inside the model's pretraining window.<br>
  <sub>2024-07 · NeurIPS 2024 · Order 1 (agent) · Improves: Memory, Prompt · Loop: closed · Finance · Evidence ○</sub>
- **FinAgent**: [A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist](https://arxiv.org/abs/2402.18485)<br>
  A multimodal trading agent with two levels of reflection and memory retrieval; across six stock and crypto datasets its average profit is over 36% higher than that of nine baselines, in backtests.<br>
  <sub>2024-02 · KDD 2024 · Order 0 (artifact) · Improves: Memory · Loop: closed · Finance · Evidence ○</sub>

## L4: Judgment-driven research agents

- **ZeroPaper**: [An Autonomous Research System](https://doi.org/10.5281/zenodo.20127843) · [code](https://github.com/alejandroll10/zeropaper)<br>
  An autonomous research system of ten stages, six adversarial gates and about 30 agents that writes finance papers for about $2 each; the author shows 22 papers but does not claim they are publishable.<br>
  <sub>2026-05 · Zenodo · Order 0 (artifact) · Improves: Artifact · Loop: closed · Finance · Evidence ?</sub>

## Benchmarks

- **Report2Alpha-Bench**: [Evaluating LLM Agents on End-to-End Quantitative Research](https://arxiv.org/abs/2611.27635)<br>
  Turning broker research reports into factor code over seven rounds of backtest feedback, scored on unseen 2024–2025 data.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **AutoAlphaBench**: [Can an Agent Find Alpha that Survives the Future?](https://arxiv.org/abs/2611.37610)<br>
  Whether alpha found by agents survives on later data, in four research settings, one of which builds on earlier proposals.<br>
  <sub>2026-11 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **Quant-Arena**: [Benchmarking LLM Agents for Quantitative Trading Research](https://arxiv.org/abs/2610.30113) · [project](https://lab.einsia.ai/quant-arena)<br>
  Trading research with at most five feedback rounds on 2022–2023 data, then a sealed 2024 test; feedback raises in-sample scores far more than sealed ones.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: yes</sub>
- **FactorBench**: [A Portfolio-Aware Benchmark for Automated Factor Mining](https://arxiv.org/abs/2610.06947) · [code](https://github.com/ZhuoHan1998/FactorBench-Release)<br>
  Validity, temporal generalization, diversity and after-cost portfolio value of factors from nine mining methods, three of them LLM agents, across five markets.<br>
  <sub>2026-10 · arXiv · Graded by L2 · Across rounds: no</sub>
- **Pan et al. 2026**: [Agentic Empirical Asset Pricing: Methodological Foundations](https://arxiv.org/abs/2609.00731)<br>
  Out-of-sample value, novelty and spanning of factors from agentic discovery systems, re-running each discovery loop at a series of historical dates.<br>
  <sub>2026-09 · arXiv · Graded by L2 · Across rounds: no</sub>
- **LiveTradeBench**: [Seeking Real-World Alpha with Large Language Models](https://arxiv.org/abs/2511.03628) · [code](https://github.com/ulab-uiuc/live-trade-bench)<br>
  Live trading by 21 LLMs over 50 days; general chatbot rankings do not predict trading results.<br>
  <sub>2025-11 · arXiv · Graded by L2 · Across rounds: no</sub>
- **DeepFund**: [Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking](https://arxiv.org/abs/2505.11065) · [code](https://github.com/HKUSTDial/DeepFund)<br>
  Live fund management by LLM agents on market data published after their training cutoffs.<br>
  <sub>2025-05 · NeurIPS 2025 D&B · Graded by L2 · Across rounds: no</sub>
- **InvestorBench**: [A Benchmark for Financial Decision-Making Tasks with LLM-based Agent](https://arxiv.org/abs/2412.18174)<br>
  Trading decisions of agents on 13 model backbones across stocks, crypto and ETFs, in backtests with a warm-up phase.<br>
  <sub>2024-12 · ACL 2025 · Graded by L2 · Across rounds: no</sub>

## Failure modes and safety

- ★ **Novy-Marx & Velikov 2026**: [AI-Powered (Finance) Scholarship](https://www.nber.org/papers/w33363) · [code](https://github.com/velikov-mihail/AI-Powered-Scholarship)<br>
  Mined over 30,000 accounting signals, kept the 96 that passed a standard anomaly protocol and had LLMs write three complete papers for each, with different theories and some invented citations; the authors call this industrialized HARKing.<br>
  <sub>2025-01 · Journal of Economic Literature 2026</sub>
- **Zhang 2026**: [Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers](https://arxiv.org/abs/2611.18934) · [code](https://github.com/henryzhangpku/llm-trading-evidence-audit)<br>
  A pre-registered audit of 91 LLM trading papers finds that 51% deduct no trading costs and the median test window is 12 months; of 51 papers whose test window is not known to follow the training cutoff, 98% have no post-cutoff or live test.<br>
  <sub>2026-11 · arXiv</sub>
- **He 2026**: [Auditing LLM Alpha-Factor Mining: Metric Provenance and Full-Cohort Reanalysis](https://arxiv.org/abs/2610.29500)<br>
  Reanalyzes 923 factors from LLM alpha-mining papers: 671 have a positive rank IC, but untrained reference factors are positive as well, so the metric alone shows no agent skill.<br>
  <sub>2026-10 · ICAIF 2026 Workshop (AI4F)</sub>
- **Gençay 2026**: [What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery](https://arxiv.org/abs/2608.27734)<br>
  Logging every strategy an LLM agent evaluates and deflating by that count rejects every LLM-discovered strategy on 453 US stocks and 39 ETFs, while a deliberately leaky oracle passes the standard overfitting tests.<br>
  <sub>2026-08 · arXiv</sub>
- **FinCAD**: [Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with Large Language Models](https://arxiv.org/abs/2605.24564) · [code](https://github.com/waylonli/FinCAD)<br>
  A decoding-time correction for memorized market outcomes cuts the mean in-sample backtest return of five 7–14B models by up to 67.1%, while leaving 2025 out-of-sample results nearly unchanged.<br>
  <sub>2026-05 · EMNLP 2026</sub>
- **Trade-R1**: [Bridging Verifiable Rewards to Stochastic Environments via Process-Level Reasoning Verification](https://arxiv.org/abs/2601.03948)<br>
  Reinforcement learning on raw A-share returns raises in-sample return from 32.6% to 37.6% while agreement between cited evidence and reasoning falls from 0.90 to 0.44, and the Sharpe ratio on US stocks drops from 2.18 to 1.71.<br>
  <sub>2026-01 · arXiv</sub>
- **Profit Mirage**: [Revisiting Information Leakage in LLM-based Financial Agents](https://arxiv.org/abs/2510.07920)<br>
  FinMem, FinAgent, QuantAgent, FinCon and TradingAgents lose 51–62% of their backtest Sharpe ratio after the model's knowledge cutoff, while the market's return is similar in both periods.<br>
  <sub>2025-10 · arXiv</sub>
- **FINSABER**: [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) · [code](https://github.com/waylonli/FINSABER)<br>
  Backtests LLM investing strategies over two decades and more than 100 symbols with bias controls; their reported advantages largely vanish, being too conservative in bull markets and too aggressive in bear markets.<br>
  <sub>2025-05 · KDD 2026 D&B</sub>
- **Lopez-Lira et al. 2025**: [The Memorization Problem: Can We Trust LLMs' Economic Forecasts?](https://arxiv.org/abs/2504.14765)<br>
  LLMs recall exact economic and financial values from before their training cutoff, and neither instructions nor masking stops it, so forecasts tested inside that window may be recalled rather than predicted.<br>
  <sub>2025-04 · arXiv</sub>

## Theory, forecasts and measurement

- **Muravyev 2026**: [Does Empirical Finance Replicate?](https://dmurav.com/replications/)<br>
  An autonomous LLM pipeline re-ran the main result of Journal of Finance, JFE and RFS papers from 2000–2020; most reproduce in sample, but only 42% keep their sign and significance in later data.<br>
  <sub>2026-08 · SSRN</sub>

## Surveys and position papers

- [Generative AI and Finance](https://doi.org/10.1146/annurev-financial-112923-020503)<br>
  *Generative AI as a shock to firms and to how finance research is done.* Reviews early evidence on generative AI in finance and gives financial economists a practical guide to AI research tools.<br>
  <sub>2024-10 · Annual Review of Financial Economics 2025</sub>

## Precursors

- **TradingAgents**: [Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138) · [code](https://github.com/TauricResearch/TradingAgents)<br>
  A multi-agent trading firm of analysts, researchers, traders and risk managers on which much later work builds; it has no loop that carries improvement across runs.<br>
  <sub>2024-12 · AAAI 2025 Workshop (MARW)</sub>
- **Alpha-GPT**: [Human-AI Interactive Alpha Mining for Quantitative Investment](https://arxiv.org/abs/2308.00016)<br>
  Human–AI interactive alpha mining in which an analyst steers each round; it ranked in the top 10 of more than 41,000 teams in the WorldQuant IQC competition.<br>
  <sub>2023-07 · EMNLP 2025 Demos</sub>
- **AlphaGen**: [Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning](https://arxiv.org/abs/2306.12964) · [code](https://github.com/RL-MLDM/alphagen)<br>
  Reinforcement learning that searches for sets of formulaic alpha factors with a backtest reward; the baseline that most LLM factor-mining systems compare against.<br>
  <sub>2023-05 · KDD 2023 (ADS)</sub>

## Venues

The field's main venues. The number after a venue counts entries on this page that appeared there.

- **Finance journals**: Journal of Finance, Journal of Financial Economics, Review of Financial Studies, Journal of Financial and Quantitative Analysis, Review of Finance, Management Science, Annual Review of Financial Economics (1)
- **Economics journals**: American Economic Review, Econometrica, Journal of Political Economy, Quarterly Journal of Economics, Review of Economic Studies, Journal of Economic Literature (1)
- **Conferences**: ACM ICAIF (1), KDD (5), AAAI (3), NeurIPS (3), ICML, ICLR, ACL, EMNLP and NAACL (4)
- **Working papers**: NBER (1), SSRN (2), CEPR
