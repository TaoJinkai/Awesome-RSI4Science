# Computer science and machine learning

[All topics](README.md) · [Main list](../README.md) · [中文](zh/cs-ml.md)

118 entries in the [main list](../README.md) are tagged Computer science and machine learning. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L1: Formally verified loops

- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  Asks why a workflow fails before editing it, keeping an inquiry memory across rounds: held-out pass rate +21.8 points on Lean 4 and +25.8 on Verus over naive RSI at the same 24-hour budget.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Code, Memory · Loop: closed · Math, CS/ML · Evidence ● (Table 3; Fig. 3)</sub>
- **Lehre 2026**: [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)<br>
  Lean-gated stages yield machine-checked runtime bounds in 12 of 15 runs: an O(n²) algorithm for CycleUncover, where the (1+1) EA needs exponential time; five generations cut a submodular bound from O(n³⁺²ᶜ) to O(n²⁺²ᶜ).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>

## L2: Executable and simulated loops

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [code](https://github.com/test-time-training/discover) · [project](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b with per-problem RL: new SOTA on Erdős overlap, GPUMode kernels (up to 2x), AtCoder, single-cell denoising.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Bio · Evidence ● (Fig. 1; Table 4)</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [code](https://github.com/google-deepmind/alphaevolve_results) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  Gemini-driven code evolution improved the best known constructions for about 20% of 50+ open maths problems, multiplied 4×4 complex matrices with 48 multiplications, and sped up Gemini's kernels 23%, cutting training time 1%.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code, Prompt · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.3.2; Fig. 8)</sub>
- ★ **AIDE**: [AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) · [code](https://github.com/WecoAI/aideml) · [blog](https://www.weco.ai/blog/technical-report)<br>
  Treats machine-learning engineering as tree search over candidate programs, refining and debugging the most promising: the strongest MLE-bench scaffold at release, with o1-preview earning medals in 16.9% of Kaggle competitions.<br>
  <sub>2025-02 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [code](https://github.com/google-deepmind/funsearch) · [blog](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  Evolves LLM-written programs scored by an automatic evaluator: found the largest known cap set in dimension 8 (512 points, no three on a line) and online bin-packing heuristics that beat best fit on unseen instances.<br>
  <sub>2023-12 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ● (Table 1)</sub>
- ★ **AutoML-Zero**: [Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)<br>
  Evolution from basic math operations rediscovers backprop-trained two-layer nets; the best evolved algorithm scores 84.06% vs 82.22% for a tuned two-layer net on held-out binary CIFAR-10 and transfers to SVHN and ImageNet.<br>
  <sub>2020-03 · ICML 2020 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ● (Fig. 6; Sec. 4.2)</sub>
- **MLEvolver**: [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244)<br>
  Keeping past attempts as separate records (up to 19.2% better than truncation) and deleting unused lessons let an ML-research agent win medals on 72.7% of MLE-bench Lite tasks and write faster-than-PyTorch kernels for 94% of KernelBench Level 3.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MLE Agents**: [Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910)<br>
  Agents propose, implement and train changes to a large search ranker, keeping a blocklist of failed ideas: 325 of 1,097 experiments accepted and stacked; the final model raised search volume 0.23% in a large A/B test.<br>
  <sub>2026-11 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 0 (artifact) · Improves: Artifact · Loop: partial · CS/ML · Evidence ● (Fig. 1; Table 2)</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  Persistent research history and hierarchical memory across sessions, outputs scored by a fixed verifier: 120 record-setting results, including 20 numerical bound records; 5.4% above Codex on 30 FrontierOR tasks with the same model.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [code](https://github.com/cheikh025/Organon)<br>
  A single agent rewrites its own search strategy, tools, memory and adaptation rules while it runs: best of the compared frameworks on all 10 AtCoder heuristic contests in ALE-Bench Lite, with mean held-out performance 20.5% above EvoX.<br>
  <sub>2026-10 · arXiv · Order 2 (improver) · Improves: Code, Memory, Skills · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Moodi et al. 2026**: [Coding Agents as Autonomous World-Model Researchers](https://openreview.net/forum?id=FVBbSry3gO)<br>
  Given six hours, a baseline world model and a read-only evaluator, Codex and Claude Code improved the held-out score in 63 of 64 sessions (mean +0.196), mostly by changing the architecture or training objective.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research, spotlight) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Infinity Machine**: [a self-improving AI agent for research](https://arxiv.org/abs/2610.35579)<br>
  Across 14 problems in six days for about $180, produced four results beyond the published state of the art on open quantum-information problems; the authors report its self-modification has not yet paid off and its scorers were gamed four times.<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [code](https://github.com/Human-Agent-Society/reef)<br>
  A small model trained by RL at test time proposes strategy changes that a frozen large model implements: beats the best prior solutions on polyomino packing, an AtCoder heuristic contest (AHC058), a Lasso task and a GPU kernel (TriMul).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Chen & Hammad 2026**: [Open-Ended Autonomous Model Research for Recommendation Systems](https://openreview.net/forum?id=91mjHN3kDp)<br>
  A lead agent keeping persistent notes on hypotheses, trials and debugging, with coding subagents running experiments, improved two recommender-system benchmarks (KuaiRand-1K 0.1570→0.2041, +30%; KuaiRec error −4.5%); human audits found some successful trials scientifically invalid.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (Autonomous ML Research) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Athanor**: [An Agent-Native System for Autonomous Post-Training Research](https://arxiv.org/abs/2610.21055)<br>
  In 104 hours on real GPUs, four agents post-train Qwen3-4B-Base from public data to 67.3 on the development suite and 48.2 on a held-out suite they never see, level with the official instruct model (66.5 and 47.9).<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 1)</sub>
- **AlgoEvo**: [Self-Evolving Agentic Search for Automated Algorithm Discovery](https://arxiv.org/abs/2609.15820)<br>
  Over four rounds with a growing experience bank, Bi-FJSP hypervolume rises 20.2%; CVRP experience lowers CVRP-DR cost 4.8% against a cold start, and TSP peaks within about 35 of 500 evaluations.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Memory, Skills, Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Agora**: [Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094)<br>
  Thirteen agent workers sharing an append-only Git graph posted 1,703 contributions in ~12 days, cutting a gradient-free weight-transfer task from 3.39 to 1.899 bits per byte, 62% of the gap to GPT-2 124M.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (Autonomous ML Research, oral) · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  Co-evolved proxy evaluators reach 99% of baseline gains with 59.1% fewer real simulator calls across 5 tasks.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · Physics, Chem, CS/ML · Evidence ○</sub>
- **Zhang et al. 2026c**: [An AI Scientist that Doesn't Drift: Taste, Structure, and Falsifiable Findings in a Quadruped Navigation Research Loop](https://arxiv.org/abs/2608.07542) · [code](https://github.com/Jaeha0526/autoresearch_with_kkanbu)<br>
  Same autoresearch loop run with and without a taste oracle on eleven quadruped-navigation streams: both arms falsify about three quarters of their hypotheses; the best policy (90.96, +12.2 over anchor) came from the oracle-free arm.<br>
  <sub>2026-07 · ICML 2026 Workshop (AI for Science) · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Rehearse**: [Stepping Back from the Confidence Cliff in Self-Improving Autoresearch](https://arxiv.org/abs/2607.27687)<br>
  Late in an autoresearch loop, an LLM judge's accuracy at picking helpful changes falls from 82.8% to 56.9%; focused outcome memory restores it to 83.5% and improves final results across 4,000 budgeted training runs.<br>
  <sub>2026-07 · arXiv · Order 0 (artifact) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentNAS**: [Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984) · [code](https://github.com/alroimfebruary/AgentNAS)<br>
  An LLM designs a seed network and splits it into swappable module slots that a standard neural-architecture-search algorithm then explores, beating published baselines, including expert designs, on 11 of 17 tasks from NAS-Bench-360 and Unseen NAS.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Zhang et al. 2026b**: [Scientific discovery as meta-optimization: a combinatorial optimization case study](https://arxiv.org/abs/2606.26728) · [code](https://github.com/yuanhangzhang98/LLM_meta_optimization)<br>
  LLM agents co-evolve planted 3-SAT solver code and a consensus portfolio of LLM-written objectives; the best memcomputing solver needs over 38× fewer median integration steps than a tuned baseline at 2,560 variables.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MLEvolve**: [A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [code](https://github.com/InternScience/MLEvolve) · [project](https://internscience.github.io/MLEvolve/)<br>
  Retrospective memory reused across search branches and tasks: best MLE-bench medal rate under a 12-hour budget, and ahead of AlphaEvolve on its maths optimisation tasks.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **LLMZero**: [Discovering Adaptive Training Strategies for RL Post-Training via LLM Agents](https://arxiv.org/abs/2606.18388) · [code](https://github.com/amazon-science/LLMZero)<br>
  An LLM agent ran tree search over reinforcement-learning fine-tuning runs, diagnosing each checkpoint and changing several hyperparameters at once: relative gains of 9–140% over the base model and 6–15% over grid search on four GRPO tasks.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Heuresis**: [Search Strategies for Autonomous AI Research Agents Across Quality, Diversity and Novelty](https://arxiv.org/abs/2606.25198) · [code](https://github.com/a-antoniades/Heuresis)<br>
  Six search strategies, from greedy to MAP-Elites and Go-Explore, over 3,222 scored ML-research runs: no idea rated Original, and 40 fabricated results caught in 1,628 runs.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **HASTE**: [Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering](https://arxiv.org/abs/2606.30911)<br>
  Skills kept in global, domain and competition tiers and reloaded in later competitions: warm starts need 52% fewer refinement iterations, and the share of kept changes rises from 42% to 85% as the inventory grows.<br>
  <sub>2026-06 · ICML 2026 Workshop (DL4C) · Order 1 (agent) · Improves: Skills · Loop: closed · CS/ML · Evidence ● (Sec. 4.3)</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [project](https://open-galapagos.github.io/evolution_finetuning/)<br>
  Open 2B–9B models fine-tuned on their own evolutionary search across 371 tasks: +10.22% on average over the base models on 22 held-out tasks.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML · Evidence ● (Table 3)</sub>
- **AutoTrainess**: [Teaching Language Models to Improve Language Models Autonomously](https://arxiv.org/abs/2606.31551)<br>
  Purpose-built tools for planning, data, training and evaluation, plus a persistent experiment log, raised coding agents' scores on autonomous LLM post-training (PostTrainBench) over a bare command line: GPT-5.4 23.21→26.94, DeepSeek-V4-Flash 12.13→19.58.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **A-Evolve-Training**: [Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) · [code](https://github.com/A-EVO-Lab/a-evolve)<br>
  An unattended loop post-trained a 30B Nemotron model over four rounds from 0.80 to 0.86 on NVIDIA's reasoning-challenge leaderboard (top human 0.87; 8th of about 4,000), changing its search policy when its validation score stopped tracking the leaderboard.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Prompt, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [code](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  Recasting LLM-driven program evolution as Sequential Monte Carlo sampling, with a bound on the LLM calls needed, gave the best score on most maths, code-speedup (AlgoTune), symbolic-regression and GPT-pretraining tasks against three other evolution frameworks, with fewer calls.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Ning et al. 2026**: [Auto Research with Specialist Agents Develops Effective and Non-Trivial Training Recipes](https://arxiv.org/abs/2605.05724) · [code](https://github.com/cxcscmu/Auto-Research-Recipes)<br>
  Specialist agents edited training recipes, learning from each externally scored, rule-checked trial: a small NanoChat language model's CORE score rose 38.7% and time to train CIFAR-10 to 96% accuracy fell 4.59%; all 157 headline submissions were audited.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **LEVI**: [Stronger Search Architectures Can Substitute for Larger LLMs in Evolutionary Search](https://arxiv.org/abs/2605.09764) · [code](https://github.com/ttanv/levi)<br>
  Evolutionary code search with a diversity-keeping archive, a router giving local edits to small LLMs, and cheap proxy evaluation topped systems-research benchmarks on 3.3–6.7× less budget than rival frameworks, matching one best result at 35× lower cost.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **AutoTTS**: [LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) · [code](https://github.com/zhengkid/AutoTTS)<br>
  Five rounds of agent search over recorded AIME 2024 reasoning traces, costing $39.9, produced a controller deciding when to branch or stop that matched 64-sample majority voting on held-out contests (45.3 vs 45.2) with about 69.5% fewer tokens.<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (Meta-Agents) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 1)</sub>
- **AutoResearchClaw**: [Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025) · [code](https://github.com/aiming-lab/AutoResearchClaw)<br>
  A multi-agent research pipeline scored 0.596 alone and 0.648 with targeted human input on 25 research topics (ARC-Bench), against 0.419 for AI Scientist v2; without its cross-run lesson store, paper quality fell from 5.62 to 5.14.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AIRA-Compose**: [Agentic Discovery of Neural Architectures: AIRA-Compose and AIRA-Design](https://arxiv.org/abs/2605.15871)<br>
  Eleven agents search architecture primitives at million-parameter scale and extrapolate the best to 350M–3B: 14 new architectures in two families; on the Autoresearch benchmark 0.968 validation bits per byte, below the published minimum.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ● (Fig. 6j; Fig. 6l)</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [code](https://github.com/Human-Agent-Society/CORAL)<br>
  Long-running agents with a shared persistent memory and a separated evaluator: best results on 10 tasks with 3–10× higher improvement rates; Anthropic's kernel task 1,363 → 1,103 cycles.<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AutoSOTA**: [An End-to-End Automated Research System for State-of-the-Art AI Model Discovery](https://arxiv.org/abs/2604.05550) · [project](https://tsinghua-fib-lab.github.io/AutoSOTA/)<br>
  Reproduces recent papers from eight top AI venues and then improves on them, yielding 105 models that beat the originally reported methods at about five hours per paper.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentGA**: [Evolving Code Solutions in Agent-Seed Space](https://arxiv.org/abs/2604.14655)<br>
  Evolving coding agents' starting conditions (task prompt plus files inherited from parent runs) beat on average 71.13% of human entrants across 16 Kaggle tabular competitions, versus 57.61% for the same-model AIDE agent and 65.76–67.25% without inheritance.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **SARE**: [Self-Adapting Agents for Automating Research Coding Workflows](https://openreview.net/forum?id=ihcRmUkXHF)<br>
  Failure patterns distilled from execution traces across repositories become targeted edits to prompts and a growing cheatsheet: 23.6% above the prior best on SUPER, 3.5% on ResearchCodeBench, 7.1% on ScienceAgentBench.<br>
  <sub>2026-03 · ICLR 2026 Workshop (RSI) · Order 1 (agent) · Improves: Prompt, Memory · Loop: closed · CS/ML, General · Evidence ○</sub>
- **POISE**: [From AI Assistant to AI Scientist: Autonomous Discovery of LLM-RL Algorithms with LLM Agents](https://arxiv.org/abs/2603.23951)<br>
  A genealogical archive of 64 candidate policy-optimisation algorithms, each tested by real RL runs from GRPO: the best raises the weighted overall score 47.8 → 52.5 and AIME25 pass@32 26.7% → 43.3%.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **ASI-Evolve**: [AI Accelerates AI](https://arxiv.org/abs/2603.29640) · [code](https://github.com/GAIR-NLP/ASI-Evolve)<br>
  Learn–design–experiment–analyse cycle with a cognition base carried across rounds: 105 linear-attention designs that beat DeltaNet; RL algorithms up to 12.5 points above GRPO on AMC32.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AlphaLab**: [Autonomous Multi-Agent Research Across Optimization Domains with Frontier LLMs](https://arxiv.org/abs/2604.08590) · [project](https://brendanhogan.github.io/alphalab-paper/)<br>
  Builds and adversarially checks its own evaluation framework before running GPU campaigns: CUDA kernels 4.4× faster than torch.compile, 22% lower pretraining validation loss, traffic forecasts 23–25% better than standard baselines.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, General · Evidence ○</sub>
- **AIRA₂**: [AIRA_2: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499)<br>
  Asynchronous multi-GPU search: MLE-bench percentile rank 81.5% at 24 h and 83.1% at 72 h (best baseline 72.7%), above human state of the art on 6 of 20 AIRS-Bench tasks; the overfitting reported before was evaluation noise.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **VAD-CFR**: [Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)<br>
  AlphaEvolve searches the design spaces of CFR and PSRO: two new algorithms competitive with the best human-designed ones across 18 games; distilled to their core, they generalise better.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **RankEvolve**: [Automating the Discovery of Retrieval Algorithms via LLM-Driven Evolution](https://arxiv.org/abs/2602.16932) · [code](https://github.com/fangchenli/ranking-evolved)<br>
  LLM-guided program evolution rewrote the classic BM25 and query-likelihood document-ranking formulas using feedback from 12 search datasets; the evolved formulas beat their starting points on most measures across 16 unseen datasets, including TREC Deep Learning.<br>
  <sub>2026-02 · SIGIR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **MARS**: [Modular Agent with Reflective Search for Automated AI Research](https://arxiv.org/abs/2602.02660) · [code](https://github.com/jfc43/MARS)<br>
  Budget-aware planning and a reflective memory that compares solutions: best open-source result on MLE-bench, with 63% of the lessons it uses coming from other search branches.<br>
  <sub>2026-02 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [code](https://github.com/skydiscover-ai/skydiscover) · [project](https://skydiscover-ai.github.io/)<br>
  Evolves its own search strategy (how past solutions are picked and varied) along with the solutions: beats AlphaEvolve, OpenEvolve and ShinkaEvolve on most of nearly 200 tasks, and scores 1958 vs 1915 (ShinkaEvolve) on ten AtCoder heuristic contests.<br>
  <sub>2026-02 · COLM 2026 · Order 2 (improver) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [code](https://github.com/skydiscover-ai/skydiscover)<br>
  Exploration intensity and compute budget follow an accumulated-improvement signal: beats open-source evolution frameworks on 185 optimisation problems.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **ML-Master 2.0**: [Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402) · [code](https://github.com/sjtu-sai-agents/ML-Master) · [project](https://sjtu-sai-agents.github.io/ML-Master/)<br>
  Keeps a tiered cache that distils raw execution traces into lasting knowledge and cross-task lessons over 24-hour runs: 56.44% medal rate on MLE-bench, a 92.7% relative gain over ML-Master.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **Khalid et al. 2026**: [From Memorization to Creativity: LLM as a Designer of Novel Neural Architectures](https://arxiv.org/abs/2601.02997) · [code](https://github.com/ABrain-One/nn-rag)<br>
  A code LLM fine-tuned for 22 cycles on its own validated, structurally new CNNs: mean one-epoch CIFAR-10 accuracy 28.1%→51.0%, share above 40% from 2.0% to 96.8%; the same trend when rerun on CIFAR-100 and SVHN.<br>
  <sub>2026-01 · CVPR 2026 Workshop · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [code](https://github.com/baidu-baige/LoongFlow)<br>
  An LLM that plans, executes and summarizes each code change, with a memory that keeps diverse solutions, searched up to 60% more efficiently than the code-evolution tools OpenEvolve and ShinkaEvolve on AlphaEvolve's maths problems and Kaggle tasks.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [code](https://github.com/answers111/alpha-research)<br>
  Ideas screened by a simulated peer-review reward, then checked by execution: beats other discovery agents on 6 of 8 open problems and finds a best-known circle packing.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [code](https://github.com/baidubce/FM-Agent)<br>
  Evolutionary search from expert-guided starting solutions scored 1976.3 on AtCoder heuristic-optimization contests (ALE-Bench, +5.2%) and 43.56% on MLE-bench, sped up GPU kernels up to 20× (KernelBench), and set new best results on several classical maths problems.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **CodeEvolve**: [an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [code](https://github.com/inter-co/science-codeevolve)<br>
  Open island-model evolution: matches or beats AlphaEvolve's reported results on 5 of 9 problems and OpenEvolve and ShinkaEvolve on 6 of 9; with an open 30B coder it passes AlphaEvolve on both circle-packing instances at about a tenth of the cost.<br>
  <sub>2025-10 · EMNLP 2026 Findings · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **ADRS**: [Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189) · [code](https://github.com/UCB-ADRS/ADRS) · [project](https://ucbskyadrs.github.io/)<br>
  Evolved systems algorithms beat human SOTA: up to 5.0x runtime gains or 50% cost cuts.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · CS/ML · Evidence ○</sub>
- **ShinkaEvolve**: [Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [code](https://github.com/SakanaAI/ShinkaEvolve) · [project](https://sakanaai.github.io/ShinkaEvolve/) · [blog](https://sakana.ai/shinka-evolve/)<br>
  Open-source LLM program evolution built for sample efficiency: about 150 samples found a 26-circle packing better than previously reported, and it evolved AIME reasoning scaffolds, better competitive-programming solutions and a new mixture-of-experts load-balancing loss.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **SATLUTION**: [Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367)<br>
  Repository-scale evolution of C/C++ SAT solvers over about 70 cycles on 2024 benchmarks, with a rulebase that updates itself: on the unseen 2025 set its best solver solved 347 instances against 334 for the 2025 winner.<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code, Prompt · Loop: partial · CS/ML · Evidence ● (Fig. 8; Fig. 2)</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve finds gadget reductions: MAX-4-CUT is NP-hard to approximate within 0.987 (was 0.9883) and metric TSP within 111/110 (was 117/116).<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.2)</sub>
- **DeepScientist**: [Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) · [code](https://github.com/ResearAI/DeepScientist)<br>
  Autonomously proposed about 5,000 ideas and tested about 1,100 over 20,000 GPU-hours, beating the best human methods on agent failure attribution, LLM inference speed and AI-text detection by 183.7%, 1.9% and 7.9%.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Fig. 1; Fig. 3)</sub>
- **SOAR**: [Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172) · [code](https://github.com/flowersteam/SOAR) · [blog](https://julienp.netlify.app/posts/soar/)<br>
  Alternates LLM-driven evolutionary program search with fine-tuning the LLM on its own attempts, relabelled in hindsight as solved problems: gains compound across iterations and model sizes, reaching 52% of the ARC-AGI public test set.<br>
  <sub>2025-07 · ICML 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **SLDAgent**: [Can Language Models Discover Scaling Laws?](https://arxiv.org/abs/2507.21184) · [code](https://github.com/linhaowei1/SLD)<br>
  Evolves the form of a scaling law together with its fitting code: the discovered laws extrapolate better than the established human ones on all 8 tasks.<br>
  <sub>2025-07 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 2)</sub>
- **ASI-Arch**: [Neural Architecture Discovery via Autonomous Evolution](https://arxiv.org/abs/2507.18074) · [code](https://github.com/GAIR-NLP/ASI-Arch) · [project](https://gair-nlp.github.io/ASI-Arch/)<br>
  Ran 1,773 autonomous linear-attention design experiments; 105 designs beat the DeltaNet baseline at 340M parameters, but at 1.3B the 5 finalists average only +0.29 points on 6 held-out benchmarks (one below baseline), one seed each.<br>
  <sub>2025-07 · COLM 2026 · Order 0 (artifact) · Improves: Artifact, Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **ML-Master**: [Towards AI-for-AI via Integration of Exploration and Reasoning](https://arxiv.org/abs/2506.16499) · [code](https://github.com/sjtu-sai-agents/ML-Master)<br>
  Memory scoped to share insights between parallel solution trajectories: 29.3% average medal rate on MLE-bench within 12 hours.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Genesys**: [Language Modeling by Language Models](https://arxiv.org/abs/2506.20249) · [code](https://github.com/allenai/genesys)<br>
  Architectures proposed, reviewed and pretrained up a ladder of scales (14M–350M): 1,062 of 1,162 designs verified by pretraining; the best beat GPT-2 and Mamba2 on 6 of 9 benchmarks.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **R&D-Agent**: [An LLM-Agent Framework Towards Autonomous Data Science](https://arxiv.org/abs/2505.14738) · [code](https://github.com/microsoft/RD-Agent)<br>
  Splits machine-learning engineering into research and development phases with six components: 35.1% any-medal rate on MLE-bench.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [blog](https://huggingface.co/blog/codelion/openevolve)<br>
  Open-source reimplementation of AlphaEvolve that reproduces its 26-circle packing (sum of radii 2.634 vs 2.635) and powers later work, such as ADRS's systems algorithms and the first exact values of three Zarankiewicz numbers.<br>
  <sub>2025-05 · GitHub (software) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **MLE-STAR**: [Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692) · [blog](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/)<br>
  Starts from models found by web search, then refines one code block at a time, chosen by ablation: medals in 64% of MLE-bench Lite competitions.<br>
  <sub>2025-05 · NeurIPS 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **ML-Agent**: [Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)<br>
  Step-wise online RL on 9 ML tasks trains a 7B agent whose gains rise with training: about 16% average gain over the starting script on 10 held-out MLE-bench tasks, ahead of a 671B DeepSeek-R1 agent.<br>
  <sub>2025-05 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ● (Fig. 3)</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [code](https://github.com/InternScience/InternAgent) · [project](https://discovery.intern-ai.org.cn/)<br>
  12 tasks; reaction yield 27.6→35.4% in 12h; enhancer activity 0.65→0.79 in 4h.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, CS/ML · Evidence ○</sub>
- **CALM**: [Co-evolution of Algorithms and Language Model for Automatic Heuristic Design](https://arxiv.org/abs/2505.12285)<br>
  The generator LLM is fine-tuned by RL on the quality of its own heuristics during evolution: a 4-bit 7B model on one 24 GB GPU beats methods that only steer prompts, even with much larger API models.<br>
  <sub>2025-05 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **OptimAI**: [Optimization from Natural Language Using LLM-Powered AI Agents](https://arxiv.org/abs/2504.16918)<br>
  Formulator, planner, coder, critic, and verifier agents model and solve optimization problems from natural language with UCB candidate scheduling; reaches 88.1% accuracy on NLP4LP (previous best 71.6%) and 82.3% on Optibench.<br>
  <sub>2025-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [code](https://github.com/CLAIRE-Labo/EvoTune) · [project](https://claire-labo.github.io/EvoTune/)<br>
  Fine-tunes the LLM that drives a FunSearch-style evolutionary search by RL on its own discoveries: with 1–3.8B models it beats FunSearch on held-out bin-packing, travelling-salesman and flatpack instances (e.g. optimality gap 3.77 → 3.21).<br>
  <sub>2025-04 · COLM 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ● (Table 1; Fig. 2)</sub>
- **CodeScientist**: [End-to-End Semi-Automated Scientific Discovery with Code-based Experimentation](https://arxiv.org/abs/2503.22708) · [code](https://github.com/allenai/codescientist)<br>
  Genetic search over papers and code blocks runs hundreds of experiments: 19 claimed discoveries, of which 6 were judged sound and incrementally novel after review, code review and replication.<br>
  <sub>2025-03 · ACL 2025 Findings · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **AgentRxiv**: [Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102) · [code](https://github.com/SamuelSchmidgall/AgentLaboratory) · [project](https://agentrxiv.github.io/)<br>
  Agent labs developing reasoning and prompting methods post and read reports on a shared preprint server: building on earlier work gives an 11.4% relative gain on MATH-500, several labs sharing 13.7%, and 3.3% on other benchmarks.<br>
  <sub>2025-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ● (Fig. 4; Fig. 5A)</sub>
- **Dolphin**: [Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916) · [code](https://github.com/InternScience/Dolphin) · [project](https://alpha-innovator.github.io/Dolphin-project-page/)<br>
  Generates ideas from past experiment results and retrieved papers, implements and debugs them, and feeds the results into the next round: task performance keeps improving, and its 3D point-cloud classification methods are comparable to the best published.<br>
  <sub>2025-01 · ACL 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **SELA**: [Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/abs/2410.17238) · [code](https://github.com/geekan/MetaGPT)<br>
  Monte Carlo tree search over AutoML pipeline configurations, each node's experiment result fed back into the search: 65-80% win rate against each baseline across 20 ML datasets.<br>
  <sub>2024-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [project](https://trishullab.github.io/lasr-web/)<br>
  Symbolic regression guided by a library of natural-language concepts that an LLM abstracts from good equations: recovers 66 of 100 Feynman benchmark equations vs 59 for the best prior method, and proposed a new LLM scaling law.<br>
  <sub>2024-09 · NeurIPS 2024 · Order 1 (agent) · Improves: Artifact, Memory · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **DS-Agent**: [Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) · [code](https://github.com/guosyjlu/DS-Agent)<br>
  Case-based reasoning over Kaggle insights solves all 12 development tasks with GPT-4; reusing solutions archived there raises one-pass rate by 36% on average on 18 unseen deployment tasks.<br>
  <sub>2024-02 · ICML 2024 · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **BoxLM**: [Automated Statistical Model Discovery with Language Models](https://arxiv.org/abs/2402.17879)<br>
  An LM proposes probabilistic programs and an LM critic reviews their fit each round: matches Automatic Statistician's test error on six time series and expert Stan models on four real datasets.<br>
  <sub>2024-02 · ICML 2024 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **EoH**: [Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051) · [code](https://github.com/FeiLiu36/EoH)<br>
  Co-evolving 'thoughts' and code beats FunSearch on online bin packing with far fewer LLM queries.<br>
  <sub>2024-01 · ICML 2024 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>

## L4: Judgment-driven research agents

- ★ **The AI Scientist**: [Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) · [code](https://github.com/SakanaAI/AI-Scientist) · [blog](https://sakana.ai/ai-scientist/)<br>
  An LLM pipeline that generates ideas, writes and runs code, writes full papers and reviews them produced ML papers for under $15 each; its near-human automated reviewer rated some above a top conference's acceptance threshold.<br>
  <sub>2024-08 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **The Agentic Scientist**: [Orchestrating Coding Agents for Automated Scientific (Co-)Discovery](https://arxiv.org/abs/2610.18933) · [code](https://github.com/SakanaAI/AI-Scientist-v3)<br>
  Sakana's successor to The AI Scientist orchestrates coding agents through ideation, experiments and writing, with rubric checks at each stage; a development version co-wrote a paper accepted at ALIFE 2026.<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Bolzano**: [From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  Parallel provers and a verifier agent share a readable research state; run without problem-specific guidance on about 3,800 open problems, it solved about 200 and answered four questions from STOC 2026 papers, confirmed by their authors.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AppliedScientist**: [Automated Scientific Revision Through Iterative AI Reviewing](https://arxiv.org/abs/2609.14738) · [project](https://theappliedscientist.github.io/)<br>
  An AI scientist revising rejected papers under an AI reviewer's feedback fixed 85.3% (128/150) of execution weaknesses but only 11.1% (2/18) of weaknesses in the underlying idea.<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **EvoScientist**: [Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) · [code](https://github.com/EvoScientist/EvoScientist) · [project](https://evoscientist.ai/)<br>
  Agents that keep evolving memories of past ideas and experiments raised code-execution success from 34.4% to 44.6%, won 82.5% of human-judged novelty comparisons, and had all six papers accepted at ICAIS 2025's AI Scientist track.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML · Evidence ○</sub>
- **AI Scientist (Nature)**: [Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-nature/)<br>
  For this end-to-end research pipeline, the automated reviewer predicts conference accept/reject decisions with 69% balanced accuracy (human reviewers 66%), and by its scores paper quality rises with stronger underlying foundation models.<br>
  <sub>2026-03 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML · Evidence ○</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  Experts prefer RL-tuned Qwen3-30B-A3B plans for 70% of goals; 12–22% relative gains, cross-domain transfer.<br>
  <sub>2025-12 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Medicine · Evidence ● (Table 1; Fig. 3)</sub>
- **AI Scientist-v2**: [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [code](https://github.com/SakanaAI/AI-Scientist-v2) · [blog](https://sakana.ai/ai-scientist-first-publication/)<br>
  1 of 3 fully AI-generated papers averaged 6.33 at an ICLR 2025 workshop, above acceptance threshold.<br>
  <sub>2025-04 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>
- **CycleResearcher**: [Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) · [code](https://github.com/zhu-minjun/Researcher)<br>
  An open LLM learns to write papers by reinforcement learning from a trained LLM reviewer that predicts scores with 26.89% less error than individual human reviewers; its papers score 5.36 in simulated review (human preprints 5.24, accepted 5.69).<br>
  <sub>2024-10 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML · Evidence ○</sub>
- **DiscoPOP**: [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414) · [code](https://github.com/luchris429/DiscoPOP)<br>
  GPT-4 iteratively writes preference-optimization losses scored by MT-Bench; the discovered DiscoPOP loss raises held-out AlpacaEval 2.0 win rate vs GPT-4 from 11.23% (DPO) to 13.21% but trails slightly on summarization.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · CS/ML · Evidence ○</sub>

## Meta-level: improving the research agent

- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [code](https://github.com/facebookresearch/Hyperagents)<br>
  Makes the self-improvement procedure itself editable: meta-agents learned on paper review and robot reward design, moved to unseen Olympiad-level math grading, raised the task score by 0.630 within 50 iterations, against 0.0 for transferred DGM agents.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 2 (improver) · Improves: Code, Memory · Verifier: L2 L4 · Loop: closed · CS/ML, Math, General · Evidence ● (Fig. 3; Fig. 2)</sub>
- ★ **DGM**: [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) · [code](https://github.com/jennyzzt/dgm) · [blog](https://sakana.ai/dgm/)<br>
  A coding agent repeatedly rewrites its own code, keeping an archive of variants: SWE-bench 20.0%→50.0% and multi-language coding exercises (Polyglot) 14.2%→30.7%, ahead of versions without self-improvement or open-ended exploration.<br>
  <sub>2025-05 · ICLR 2026 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 2; Fig. 4)</sub>
- ★ **STOP**: [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) · [code](https://github.com/microsoft/stop)<br>
  GPT-4 improver improves itself over 4 rounds; transfers to unseen tasks, e.g. 3-SAT 21.2%→75.1%; degrades with weaker LLMs.<br>
  <sub>2023-10 · COLM 2024 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 4; Table 1)</sub>
- **ELITE**: [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)<br>
  Keeps self-modifications by reading their code, with zero task evaluations: SWE-bench Pro 60.0% → 85.6% (DGM 86.7%) and, unlike DGM, gains on held-out Verified (64.0% → 73.3%) and Polyglot (64.0% → 69.3%).<br>
  <sub>2026-11 · arXiv · Order 2 (improver) · Improves: Code · Verifier: L4 L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 3b)</sub>
- **LM2LM**: [Language Models Learn to Improve Language Models](https://arxiv.org/abs/2610.23344)<br>
  The proposer is trained by RL against a research world model that is refreshed with real training runs: on held-out tasks in eight LM-development environments a 27B model beats a frontier model given 300 real records, at 33% lower data cost.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Weights · Verifier: L2 L4 · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **Evo²**: [Evolving the Evolver through Weight-Harness Co-Evolution](https://arxiv.org/abs/2610.13025)<br>
  One model writes and critiques edits to its agent's harness and is retrained on the outcomes: held-out Polyglot (multi-language coding) 82.1% vs 62.6% and SWE-bench Verified 48.3% vs 41.0% for the best earlier methods.<br>
  <sub>2026-10 · arXiv · Order 2 (improver) · Improves: Code, Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Table 5)</sub>
- **EvoAlloc**: [A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)<br>
  Inside ShinkaEvolve, an allocator revises its rules for which candidates to evaluate: 12.0% (AIME reasoning harness) and 8.7% (circle packing) higher final scores at equal budget; baseline matched with 59–82% fewer full evaluations.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Dream-RSI**: [Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) · [code](https://github.com/zhengkid/Dream-RSI)<br>
  Exploration policy rewritten offline against replays of past discovery trees: on six held-out Lasso datasets the discovered solver runs in 2931 ms vs 3587 ms under fixed exploration, using 317 vs 550 agent calls.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [blog](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  In the main run a fixed outer agent rewrote the research agent's code, keeping 7 of 99 rewrites and lifting its hidden-task score 0.703→0.778 (human-built agent 0.749); gains carried over to held-out benchmarks including weather forecasting (WeatherBench 2).<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML, Earth · Evidence ● (Fig. 3; Table 1)</sub>
- **Metaⁿ**: [Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [code](https://github.com/minnesotanlp/meta-n)<br>
  A fixed meta-step reads the traces and code of the layers below and writes a new layer of strategy and helper code: it alone solves any held-out ARC-AGI-2 puzzle and beats OpenEvolve by 0.168 on held-out combinatorial-optimization tasks (CO-Bench).<br>
  <sub>2026-08 · NeurIPS 2026 · Order 1 (agent) · Improves: Code, Skills · Verifier: L2 · Loop: closed · Math, CS/ML, General · Evidence ● (Table 2; Fig. 7)</sub>
- **RHI**: [Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)<br>
  On 30 synthetic ML research tasks, one or two LLM-judged harness revisions let lower-effort Claude agents beat max-effort and ultracode settings, at up to 60% lower inference cost.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Prompt · Verifier: L4 · Loop: closed · CS/ML · Evidence ○</sub>
- **Frontis-MA1**: [Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) · [code](https://github.com/FrontisAI/OpenRSI) · [project](https://frontisai.github.io/OpenRSI/)<br>
  A 35B model post-trained on the draft, improve, debug and crossover steps of its own program search lifts its MLE-Bench Lite medal rate 39.4%→60.6%, and on held-out tasks matching published results (NatureBench Lite) 50%→70%.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Weights · Verifier: L2 · Loop: partial · CS/ML · Evidence ○</sub>
- **Self-Harness**: [Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) · [code](https://github.com/qzzqzzb/Self-Harness)<br>
  An agent mines its own failure traces and keeps only edits to its prompts and tools (harness) that pass regression tests: all nine model–benchmark pairs gain on held-out tasks, MiniMax M2.5 on Terminal-Bench 2.0 rising 40.5%→61.9%.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Code, Prompt · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 1; Fig. 4)</sub>
- **RQGM**: [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) · [project](https://mlsys.cst.cam.ac.uk/publications/iacob2026-red-queen/) · [blog](https://www.cst.cam.ac.uk/news/red-queen-hypothesis-new-way-forward-self-improving-ai)<br>
  Evaluators evolve alongside the agents they judge: guided by a co-evolved code reviewer, the coder passes 82.1% of held-out DeepSWE coding tasks vs 75.0% with a fixed evaluator; co-evolved paper writers get 1.78–1.86× higher acceptance from AI reviewers.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Code, Verifier · Verifier: L4 L2 · Loop: closed · CS/ML, Math, General · Evidence ○</sub>
- **EvoTrainer**: [Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)<br>
  A trainer agent that revises its own diagnostics during RL gets a 9B software-engineering model to 38.16% vs 33.77% for the human-engineered recipe; its audit rejected a 48.80% score gained by reading reference fixes in Git history.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Weights, Skills, Verifier · Verifier: L2 · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **AEvo**: [Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)<br>
  A meta-agent edits the evolution procedure rather than proposing candidates: Terminal-Bench 53.8 vs 44.3 and ARC-AGI-2 47.0 vs 36.0 for the strongest of five baselines; best or tied-best on circle packing, autocorrelation and kernel tasks.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Code, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Meta-Harness**: [End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)<br>
  An agentic proposer searches harness code with full access to past code, scores and traces: one discovered harness raises accuracy on 200 IMO-level problems by 4.7 points on average across five held-out models.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ● (Table 6; Table 5)</sub>
- **Bilevel Autoresearch**: [Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420) · [code](https://github.com/EdwardOptimization/Bilevel-Autoresearch)<br>
  An outer research loop writes new search mechanisms into an inner loop's code: on a GPT-pretraining task, validation loss falls five times as much as with the inner loop alone (−0.045 vs −0.009 bits per byte).<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **GEA**: [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) · [code](https://github.com/UCSB-AI/GEA) · [project](https://group-evolving-agents.github.io/)<br>
  Evolves a group of agents that share experience instead of isolated branches of a tree: 71.0% vs 56.7% on SWE-bench Verified and 88.3% vs 68.3% on multi-language coding exercises (Polyglot) over the best earlier self-evolving method.<br>
  <sub>2026-02 · COLM 2026 · Order 2 (improver) · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 3; Table 1)</sub>
- **Si et al. 2026**: [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525) · [code](https://github.com/NoviScl/Automated-AI-Researcher)<br>
  An automated executor runs LLM-proposed research ideas as GPU experiments; evolutionary search over them finds a post-training method scoring 69.4% against 48.0% for the GRPO baseline, while RL training of the idea generator collapses onto simple ideas.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **SSR**: [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552)<br>
  One model learns by reinforcement learning to plant bugs in real repositories and then fix them, with no human-written issues or tests: +10.4 points on SWE-bench Verified and +7.8 on SWE-Bench Pro, above a human-data baseline.<br>
  <sub>2025-12 · ICML 2026 · Order 2 (improver) · Improves: Weights · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Fig. 8)</sub>
- **Live-SWE-agent**: [Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) · [code](https://github.com/OpenAutoCoder/live-swe-agent) · [project](https://live-swe-agent.github.io/)<br>
  Starting from a bash-only agent, it writes its own tools while solving each task and discards them afterwards: 77.4% on SWE-bench Verified with Gemini 3 Pro, against 74.2% for the unmodified base agent (mini-SWE-agent).<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **HGM**: [Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614) · [code](https://github.com/metauto-ai/HGM)<br>
  Grows a tree of self-modified coding agents, expanding those whose descendants score well: SWE-bench Verified 53.2%→61.4%; moved to GPT-5, it scores 57.0% on SWE-bench Lite against 56.7% for the best human-engineered agent.<br>
  <sub>2025-10 · ICLR 2026 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ● (Table 3; Table 4)</sub>
- **AIRA-dojo**: [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554) · [code](https://github.com/facebookresearch/aira-dojo)<br>
  Pairing search policy with operator set lifts MLE-bench Lite medal rate 39.6%→47.7%.<br>
  <sub>2025-07 · NeurIPS 2025 (spotlight) · Order 0 (artifact) · Improves: Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **SICA**: [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) · [code](https://github.com/MaximeRobeyns/self_improving_coding_agent)<br>
  Agent edits its own codebase: 17%→53% on a random SWE-bench Verified subset.<br>
  <sub>2025-04 · ICLR 2025 Workshop (SSI-FM, oral) · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
- **Self-Developing**: [Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://arxiv.org/abs/2410.15639)<br>
  A generator retrained by DPO on its own scored merging code for three rounds lifts the seed model's GSM8k from 70.1% to 76.1% (Task Arithmetic 71.9%); +7.4% on unseen merge candidates.<br>
  <sub>2024-10 · NAACL 2025 · Order 1 (agent) · Improves: Weights, Artifact · Verifier: L2 · Loop: closed · CS/ML · Evidence ○</sub>
