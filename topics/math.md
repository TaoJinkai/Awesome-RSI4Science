# Mathematics

[All topics](README.md) · [Main list](../README.md) · [中文](zh/math.md)

103 entries in the [main list](../README.md) are tagged Mathematics. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L1: Formally verified loops

- ★ **AlphaProof**: [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [blog](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)<br>
  RL on millions of autoformalized problems plus test-time RL: 3/5 non-geometry IMO 2024 problems (silver with AlphaGeometry 2).<br>
  <sub>2025-11 · Nature 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 3; Table 1)</sub>
- ★ **Minimo**: [Learning Formal Mathematics From Intrinsic Motivation](https://arxiv.org/abs/2407.00695) · [code](https://github.com/gpoesia/minimo)<br>
  From axioms only, conjectures grow harder each iteration; held-out textbook theorems increasingly proved.<br>
  <sub>2024-06 · NeurIPS 2024 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Fig. 2)</sub>
- ★ **DeepSeek-Prover**: [Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)<br>
  4 autoformalize–prove–retrain iterations: miniF2F-test pass@128 34.0% → 46.3%; ~8M synthetic proved statements.<br>
  <sub>2024-05 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 4)</sub>
- ★ **Polu et al. 2022**: [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) · [code](https://github.com/openai/lean-gym) · [blog](https://openai.com/index/formal-math/)<br>
  8 expert-iteration rounds: miniF2F-test pass@64 33.6% → 36.6%, valid 41.2% → 47.3%.<br>
  <sub>2022-02 · ICLR 2023 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 2; Fig. 4)</sub>
- **SO-RSI**: [Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)<br>
  Asks why a workflow fails before editing it, keeping an inquiry memory across rounds: held-out pass rate +21.8 points on Lean 4 and +25.8 on Verus over naive RSI at the same 24-hour budget.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Code, Memory · Loop: closed · Math, CS/ML · Evidence ● (Table 3; Fig. 3)</sub>
- **SemiBase**: [Proving at Scale for Universal Algebra](https://arxiv.org/abs/2610.02500) · [code](https://github.com/nasqret/semibase-order6)<br>
  Certified finite identity bases for every semigroup of order ≤6 (1,309 of order ≤5, 15,973 of order 6), including no-finite-basis proofs for the four known cases; humans chose targets but wrote no proofs.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: partial · Math · Evidence ○</sub>
- **Lehre 2026**: [Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)<br>
  Lean-gated stages yield machine-checked runtime bounds in 12 of 15 runs: an O(n²) algorithm for CycleUncover, where the (1+1) EA needs exponential time; five generations cut a submodular bound from O(n³⁺²ᶜ) to O(n²⁺²ᶜ).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Rocq-MCP-Evolve**: [Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean](https://arxiv.org/abs/2609.39544) · [code](https://github.com/LLM4Rocq/rocq-mcp-evolve-experiment)<br>
  A frontier model proposes features for the prover interface and keeps only those that help smaller models: on held-out miniF2F-Rocq it beats the bare compiler and an existing MCP server for four models, and carries over to Lean.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ● (Fig. 3; Table 2)</sub>
- **Patel et al. 2026**: [Learning to Discover Interesting Mathematics](https://arxiv.org/abs/2609.28603)<br>
  Each of 6 rounds adds the 10 most interesting Lean-verified theorems to the next round's premises; RL on a learned interestingness reward cuts conjectures' Mathlib overlap from 91.9% to 30.6%.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **ProofEvolve**: [Neuro-Symbolic Evolution for Formal Automated Theorem Proving](https://arxiv.org/abs/2608.26334)<br>
  Evolves Lean-checked partial proofs and stores proved pieces as reusable schemas: retrieving them lifts the held-out Lean Workbook solve rate from 49.5% to 53.4%, and on synthetic tasks a growing library solves 19.8% vs 7.3% if reset.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Skills, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Li et al. 2026**: [Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)<br>
  15 self-modification generations: held-out miniF2F-test 12.7% → 45.1% (fixed-benchmark variant 32.0%).<br>
  <sub>2026-07 · arXiv · Order 2 (improver) · Improves: Code, Prompt · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **Ota et al. 2026**: [Self-Supervised Theorem Discovery in a Formal Axiomatic System](https://arxiv.org/abs/2606.28747)<br>
  Starting from axioms and inference rules alone, alternates proof search with extraction of useful theorems: tens of thousands found, and they help LLM provers when supplied as lemmas.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Math) · Order 1 (agent) · Improves: Memory, Artifact · Loop: closed · Math · Evidence ○</sub>
- **AlphaProof Nexus**: [Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763) · [code](https://github.com/google-deepmind/alphaproof-nexus-results)<br>
  Evolutionary, Lean-verified proof search resolved 9 open Erdős problems and 44/492 OEIS conjectures.<br>
  <sub>2026-05 · Science 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **SGS**: [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209) · [code](https://github.com/LukeBailey181/sgs)<br>
  Self-play in which the model also grades its own synthetic Lean problems for relevance and naturalness, so the problem setter does not degenerate: after 200 rounds a 7B prover beats DeepSeek-Prover-V2-671B at pass@4 (no held-out split).<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Rethlas + Archon**: [Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789) · [code](https://github.com/frenzymath/Rethlas)<br>
  Settled D. D. Anderson's 2014 open problem on quasi-complete rings; Archon turned the informal proof into a 19,448-line Lean 4 project in one week with no mathematical help from humans.<br>
  <sub>2026-04 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **DreamProver**: [Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent](https://arxiv.org/abs/2604.26311) · [code](https://github.com/sunjia72/DreamProver)<br>
  A wake phase proves theorems and proposes lemmas, a sleep phase distils them into a compact library: after 5 cycles it proves 104 of 154 held-out inequality problems vs 55 without a library.<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- **LongCat-Flash-Prover**: [Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/abs/2603.21065) · [code](https://github.com/meituan-longcat/LongCat-Flash-Prover)<br>
  560B MoE trained by hybrid-expert iteration and agentic RL, with legality checks against reward hacking: 97.1% on miniF2F-test at 72 attempts, 41.5% on PutnamBench.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Seed-Prover 1.5**: [Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)<br>
  Agentic RL accumulating Lean experience: PutnamBench 88%, Putnam 2025 11/12.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **ProofOptimizer**: [Training Language Models to Simplify Proofs without Human Demonstrations](https://arxiv.org/abs/2510.15700) · [project](http://proof-optimizer.github.io/)<br>
  Trained by expert iteration and RL with Lean checking every simplification: proofs 87% shorter on miniF2F, 57% on PutnamBench and 49% on Seed-Prover's IMO 2025 proofs; the shorter proofs also make better training data.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **GAR**: [Generative Adversarial Reinforcement Learning for Formal Theorem Proving](https://arxiv.org/abs/2510.11769) · [code](https://github.com/RickySkywalker/GAR-Official)<br>
  Problem composer and prover trained against each other, so difficulty tracks the prover: DeepSeek-Prover-V2 pass@32 on ProofNet-test 22.58% → 25.81%.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Aristotle**: [IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346) · [blog](https://www.harmonic.fun/news/imo-gold/)<br>
  Expert-iteration RL plus test-time training on its own search traces: formal proofs for 5/6 IMO 2025 problems.<br>
  <sub>2025-10 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **CPL**: [Discovering New Theorems via LLMs with In-Context Proof Learning in Lean](https://arxiv.org/abs/2509.14274) · [code](https://github.com/auto-res/ConjecturingProvingLoop)<br>
  Alternately poses and proves Lean conjectures, feeding its own verified theorems back as context: this raises the rate of hard-to-prove discoveries and rediscovered a published topology theorem the model could not prove without that context.<br>
  <sub>2025-09 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Math · Evidence ○</sub>
- **BFS-Prover-V2**: [Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://arxiv.org/abs/2509.06493) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B) · [project](https://bfs-prover.github.io/V2)<br>
  Multi-stage expert iteration with periodic retraining to get past RL plateaus, plus planner-led multi-agent search: 95.08% on miniF2F-test, 41.4% on ProofNet-test.<br>
  <sub>2025-09 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Goedel-Prover-V2**: [Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613) · [code](https://github.com/Goedel-LM/Goedel-Prover-V2)<br>
  Trains on synthetic problems of rising difficulty and revises proofs using Lean feedback: the 8B model reaches 84.6% miniF2F pass@32, the 32B model 90.4% with self-correction, and it solves 86 PutnamBench problems.<br>
  <sub>2025-08 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **StepFun-Prover**: [StepFun-Prover Preview: Let's Think and Verify Step by Step](https://arxiv.org/abs/2507.20199) · [code](https://github.com/stepfun-ai/StepFun-Prover-Preview) · [blog](https://stepfun.ai/research/en/stepfun-prover-preview)<br>
  RL in which the model calls Lean 4 inside its own reasoning and revises on the feedback: 70.0% pass@1 on miniF2F-test.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Seed-Prover**: [Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726) · [code](https://github.com/ByteDance-Seed/Seed-Prover) · [blog](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025)<br>
  A Lean prover that refines whole proofs using compiler feedback, proved lemmas and self-summaries: 78.1% of formalized past IMO problems, over 50% of PutnamBench, and, with a geometry engine, 5 of 6 IMO 2025 problems fully proved.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Kimina-Prover**: [Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354) · [code](https://github.com/MoonshotAI/Kimina-Prover-Preview) · [blog](https://huggingface.co/blog/AI-MO/kimina-prover)<br>
  Large-scale RL from Lean feedback on Qwen2.5-72B: miniF2F 80.7% pass@8192.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **DeepSeek-Prover-V2**: [Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V2)<br>
  DeepSeek-V3 breaks theorems into subgoals, and the solved subgoals become starter data for reinforcement learning: the 671B prover reaches 88.9% on miniF2F-test and solves 49 of 658 PutnamBench problems.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Suda 2025**: [Efficient Neural Clause-Selection Reinforcement](https://arxiv.org/abs/2503.07792) · [code](https://github.com/quickbeam123/deepire2.0-supplementary-materials)<br>
  Vampire's clause-selection network retrained from its own successful proofs: 20% more unseen TPTP problems solved than the baseline strategy.<br>
  <sub>2025-03 · CADE 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2025**: [Learning Conjecturing from Scratch](https://arxiv.org/abs/2503.01389) · [code](https://github.com/ai4reason/oeis-atp-benchmark)<br>
  A neural translator proposes induction predicates for 16,197 integer-sequence (OEIS) problems and is retrained each round on those that let the z3 solver succeed: 5,565 solved vs 2,265 by CVC5, Vampire or Z3 in 60 seconds.<br>
  <sub>2025-03 · CADE 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Goedel-Prover**: [A Frontier Model for Open-Source Automated Theorem Proving](https://arxiv.org/abs/2502.07640) · [code](https://github.com/Goedel-LM/Goedel-Prover) · [project](https://goedel-lm.github.io/)<br>
  8 expert-iteration rounds on 1.64M autoformalized statements: miniF2F 57.6% pass@32.<br>
  <sub>2025-02 · COLM 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Table 8)</sub>
- **BFS-Prover**: [Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving](https://arxiv.org/abs/2502.03438) · [code](https://huggingface.co/ByteDance-Seed/BFS-Prover-V1-7B)<br>
  Expert iteration that drops problems beam search already solves, plus DPO on tactics the Lean compiler rejects: 72.95% on miniF2F-test with plain best-first search.<br>
  <sub>2025-02 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **STP**: [Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212) · [code](https://github.com/kfdong/STP)<br>
  A conjecturer proposes statements the prover can barely prove, and each trains on the other's output: 28.5% of LeanWorkbook competition statements proved vs 13.2% by expert iteration alone, and 65.0% on miniF2F-test (pass@3200).<br>
  <sub>2025-01 · ICML 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 4; Table 1)</sub>
- **HunyuanProver**: [A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving](https://arxiv.org/abs/2412.20735)<br>
  Iterative, low-cost synthesis of Lean training data plus guided tree search: 68.4% on miniF2F-test, including four IMO statements.<br>
  <sub>2024-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **LeanAgent**: [Lifelong Learning for Formal Theorem Proving](https://arxiv.org/abs/2410.06209) · [code](https://github.com/lean-dojo/LeanAgent)<br>
  Learns continually across 23 Lean repositories ordered by difficulty: proved 155 theorems whose proofs had been left missing ('sorry'), and learning later repositories also improved its results on earlier ones.<br>
  <sub>2024-10 · ICLR 2025 · Order 1 (agent) · Improves: Weights, Memory · Loop: closed · Math · Evidence ● (Table 2; Table 4)</sub>
- **InternLM2.5-StepProver**: [Advancing Automated Theorem Proving via Critic-Guided Search](https://arxiv.org/abs/2410.15700) · [code](https://github.com/InternLM/InternLM-Math)<br>
  Prover and critic co-trained by expert iteration (~21K CPU-days): miniF2F-test 65.9%, ProofNet 27.0%.<br>
  <sub>2024-10 · ICML 2025 Workshop (AI4Math) · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Math · Evidence ○</sub>
- **DeepSeek-Prover-V1.5**: [Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152) · [code](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)<br>
  Reinforcement learning from Lean's verification feedback plus RMaxTS, a tree search that rewards exploring new proof paths: 63.5% on miniF2F-test (high-school level) and 25.3% on ProofNet (undergraduate level).<br>
  <sub>2024-08 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **Lean-STaR**: [Learning to Interleave Thinking and Proving](https://arxiv.org/abs/2407.10040) · [code](https://github.com/Lagooon/LeanSTaR) · [project](https://leanstar.github.io/)<br>
  Trains a Lean prover to write an informal thought before each proof step, then runs two rounds of expert iteration on its own verified proofs: miniF2F-test pass@32 29.5% (no thoughts) → 32.8% → 34.0% → 34.8%.<br>
  <sub>2024-07 · ICLR 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **LEGO-Prover**: [Neural Theorem Proving with Growing Libraries](https://arxiv.org/abs/2310.00656) · [code](https://github.com/wiio12/LEGO-Prover)<br>
  Grows a library of verified lemmas while proving: 50.4% vs 47.1% without it on miniF2F-valid (one run, library grown on the test problems); replications find the lemmas almost never reused and no gain at equal compute.<br>
  <sub>2023-10 · ICLR 2024 · Order 1 (agent) · Improves: Skills · Loop: closed · Math · Evidence ○</sub>
- **MizAR 60**: [MizAR 60 for Mizar 50](https://arxiv.org/abs/2303.06686) · [code](https://github.com/ai4reason/ATP_Proofs)<br>
  Incremental loop grows a corpus of millions of ATP proofs and retrains provers on it: about 60% of Mizar theorems proved automatically.<br>
  <sub>2023-03 · ITP 2023 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Isabelle ENIGMA**: [The Isabelle ENIGMA](https://arxiv.org/abs/2205.01981) · [code](https://github.com/ai4reason/isa_enigma_paper)<br>
  Learned clause guidance and premise selection for the E theorem prover, retrained over several rounds on its own proofs of Isabelle problems: 25.3% more problems proved than the best previous E in 15 seconds.<br>
  <sub>2022-05 · ITP 2022 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **HTPS**: [HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491) · [code](https://github.com/facebookresearch/Evariste) · [blog](https://ai.meta.com/blog/ai-math-theorem-proving/)<br>
  An AlphaZero-style proof search (HTPS) that keeps training on the statements it is trying to prove (transductive) raises Metamath accuracy from 65.4% to 82.6% and miniF2F-curriculum from 31% to 42%.<br>
  <sub>2022-05 · NeurIPS 2022 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>

## L2: Executable and simulated loops

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [code](https://github.com/test-time-training/discover) · [project](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b with per-problem RL: new SOTA on Erdős overlap, GPUMode kernels (up to 2x), AtCoder, single-cell denoising.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Bio · Evidence ● (Fig. 1; Table 4)</sub>
- ★ **AlphaEvolve**: [A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) · [code](https://github.com/google-deepmind/alphaevolve_results) · [blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)<br>
  Gemini-driven code evolution improved the best known constructions for about 20% of 50+ open maths problems, multiplied 4×4 complex matrices with 48 multiplications, and sped up Gemini's kernels 23%, cutting training time 1%.<br>
  <sub>2025-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code, Prompt · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.3.2; Fig. 8)</sub>
- ★ **PatternBoost**: [Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) · [code](https://github.com/zawagner22/transformers_math_experiments) · [blog](https://quomodocumque.wordpress.com/2024/12/15/patternboost-yet-another-paper-about-math-and-ai/)<br>
  Alternating local search and transformer retraining on best constructions refuted a 30-year-old conjecture.<br>
  <sub>2024-11 · arXiv · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ● (Fig. 7; Table 2)</sub>
- ★ **FunSearch**: [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [code](https://github.com/google-deepmind/funsearch) · [blog](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)<br>
  Evolves LLM-written programs scored by an automatic evaluator: found the largest known cap set in dimension 8 (512 points, no three on a line) and online bin-packing heuristics that beat best fit on unseen instances.<br>
  <sub>2023-12 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ● (Table 1)</sub>
- **Lee et al. 2026**: [Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs](https://arxiv.org/abs/2611.31611)<br>
  Small open-weight models in a multi-agent loop evolve combinations of Krylov methods, preconditioners and neural operators; on 3D acoustic scattering and elasticity, iteration counts fall 4.7- and 60-fold against Jacobi-preconditioned Krylov.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **Épi**: [Epi: Towards a Persistent, Self-Improving Agent for Autonomous Research](https://arxiv.org/abs/2610.24944)<br>
  Persistent research history and hierarchical memory across sessions, outputs scored by a fixed verifier: 120 record-setting results, including 20 numerical bound records; 5.4% above Codex on 30 FrontierOR tasks with the same model.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Organon**: [From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046) · [code](https://github.com/cheikh025/Organon)<br>
  A single agent rewrites its own search strategy, tools, memory and adaptation rules while it runs: best of the compared frameworks on all 10 AtCoder heuristic contests in ALE-Bench Lite, with mean held-out performance 20.5% above EvoX.<br>
  <sub>2026-10 · arXiv · Order 2 (improver) · Improves: Code, Memory, Skills · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **Guidance-TTT**: [Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269) · [code](https://github.com/Human-Agent-Society/reef)<br>
  A small model trained by RL at test time proposes strategy changes that a frozen large model implements: beats the best prior solutions on polyomino packing, an AtCoder heuristic contest (AHC058), a Lasso task and a GPU kernel (TriMul).<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (TTCL) · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **ESLS**: [LLM-Guided Graph Construction with Elite-Seeded Local Search: Improved Lower Bounds for the Degree-Diameter Problem](https://openreview.net/forum?id=N08HGlJZh5)<br>
  Beat the public lower bounds in 21 degree-diameter cells, each graph rebuilt and checked for order, degree and diameter; orders run from 188 to over 16.6 billion vertices, gains from 1 to 20,623,105.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ○</sub>
- **Yeung 2026**: [Coding Agents for Coding Theory](https://arxiv.org/abs/2609.39081) · [code](https://github.com/Abraham-y/coding-agents-coding-theory)<br>
  Over five weeks a coding agent raised the edit-distance code bound E4(6,3) from 114 to 120 and improved 12 more lower bounds; unrechecked notes caused false dead ends, one costing three weeks.<br>
  <sub>2026-09 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Math · Evidence ● (Table 2; Fig. 1)</sub>
- **Qiushi Kissing Numbers**: [Large-Scale Autonomous Discovery of Kissing Number Constructions](https://arxiv.org/abs/2609.35051) · [code](https://github.com/Oxelra-AI/Qiushi-Engine-Kissing-Number-Research)<br>
  A multi-agent research system finds new kissing-number lower bounds in 19 dimensions, each reduced to an explicit argument and an independently checkable finite certificate.<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **Station**: [Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment](https://arxiv.org/abs/2608.23691) · [code](https://github.com/dualverse-ai/station) · [project](https://dualverse.ai/station/)<br>
  Agents from several model families choose directions, run experiments and publish to a shared archive: new results on 5 of 12 AlphaEvolve problems, including a finite-field Kakeya family, exact 604-point kissing configurations in 11 dimensions and an Erdős overlap bound.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Artifact · Loop: closed · Math · Evidence ● (Fig. 7; Fig. 6a)</sub>
- **EULER**: [Exploring Underused Links with Evidence-Checked Return for Multi-Agent Mathematical Discovery](https://arxiv.org/abs/2609.00032)<br>
  On 120 recent conjectures frozen before search it proved 10 and refuted 3 (mean 12.8 over five seeds); 3 were Lean-checked, 3 program-checked and 7 accepted by two mathematicians.<br>
  <sub>2026-08 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: partial · Math · Evidence ○</sub>
- **Dupont et al. 2026**: [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884)<br>
  AlphaEvolve refines the optimiser at the core of the laser-method analysis: ω < 2.371177, down from 2.371339.<br>
  <sub>2026-08 · arXiv · Order 0 (artifact) · Improves: Code · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  GRPO post-training rewarded by PDE residuals and error against reference solutions lifts a 14B model's pass@1 on trained PDE families from 0.06 to 0.89; on ten unseen PDEs a 7B model's pass@8 rises from 0.28 to 0.57.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, Physics · Evidence ○</sub>
- **MLEvolve**: [A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) · [code](https://github.com/InternScience/MLEvolve) · [project](https://internscience.github.io/MLEvolve/)<br>
  Retrospective memory reused across search branches and tasks: best MLE-bench medal rate under a 12-hour budget, and ahead of AlphaEvolve on its maths optimisation tasks.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **EFT**: [Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082) · [project](https://open-galapagos.github.io/evolution_finetuning/)<br>
  Open 2B–9B models fine-tuned on their own evolutionary search across 371 tasks: +10.22% on average over the base models on 22 held-out tasks.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML · Evidence ● (Table 3)</sub>
- **SMCEvolve**: [Principled Scientific Discovery via Sequential Monte Carlo Evolution](https://arxiv.org/abs/2605.15308) · [code](https://github.com/kongwanbianjinyu/SMCEvolve)<br>
  Recasting LLM-driven program evolution as Sequential Monte Carlo sampling, with a bound on the LLM calls needed, gave the best score on most maths, code-speedup (AlgoTune), symbolic-regression and GPT-pretraining tasks against three other evolution frameworks, with fewer calls.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Slyvka et al. 2026**: [Learning Minimally Rigid Graphs with High Realization Counts](https://arxiv.org/abs/2605.12427) · [code](https://github.com/Esestree/RL-min-rigid-graphs)<br>
  A policy retrained each round on its best graphs builds minimally rigid graphs step by step, seeking those whose edge lengths allow the most distinct shapes: it matches known planar optima and sets new records on the sphere.<br>
  <sub>2026-05 · IJCAI 2026 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  A memory of solved cases (problem, method, outcome) guides new problems: Helmholtz accepted in 1 attempt versus 10 without it, expert PINN baselines beaten on 4 PDEs, Apollo hypersonic loading within 1.8% of experiment.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Memory · Loop: partial · Physics, Math · Evidence ○</sub>
- **Du et al. 2026**: [Trees and Graphs with Non Log-concave Dominating Set Sequence via AI Tools](https://arxiv.org/abs/2605.02193) · [code](https://github.com/sheilman77/dominating_sets_PatternBoost)<br>
  PatternBoost rediscovered the known non-log-concave trees and found new trees and graphs whose dominating-set sequences are not log-concave; it never found two violations, which the authors then built by hand.<br>
  <sub>2026-05 · NeurIPS 2026 Workshop (MATH-AI) · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Bhan et al. 2026**: [New Bounds for Zarankiewicz Numbers via Reinforced LLM Evolutionary Search](https://arxiv.org/abs/2605.01120)<br>
  OpenEvolve with a reward tailored to K3,3-free bipartite graphs gives the first exact values Z(11,21,3,3)=116, Z(11,22,3,3)=121 and Z(12,22,3,3)=132, plus lower bounds for 41 more, at under $30 each.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ● (Fig. 6j; Fig. 6l)</sub>
- **CORAL**: [Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) · [code](https://github.com/Human-Agent-Society/CORAL)<br>
  Long-running agents with a shared persistent memory and a separated evaluator: best results on 10 tasks with 3–10× higher improvement rates; Anthropic's kernel task 1,363 → 1,103 cycles.<br>
  <sub>2026-04 · COLM 2026 · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Nagda et al. 2026**: [Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)<br>
  Search programs written by AlphaEvolve raise lower bounds for nine classical Ramsey numbers, e.g. R(4,16) 170 → 174 and R(4,19) 213 → 219, and recover every known exact value.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ● (Table 1)</sub>
- **ImprovEvolve**: [Basin-Hopping Meets LLM-Guided Evolutionary Search](https://arxiv.org/abs/2602.10233)<br>
  Evolves the initialisation, local-improvement and perturbation operators of a basin-hopping search: new best packings of 11, 12, 15 and 16 hexagons, second autocorrelation bound 0.96102→0.96258, spherical codes up to 2.4% better.<br>
  <sub>2026-02 · ICML 2026 Workshop (AI for Math) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **EvoX**: [Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413) · [code](https://github.com/skydiscover-ai/skydiscover) · [project](https://skydiscover-ai.github.io/)<br>
  Evolves its own search strategy (how past solutions are picked and varied) along with the solutions: beats AlphaEvolve, OpenEvolve and ShinkaEvolve on most of nearly 200 tasks, and scores 1958 vs 1915 (ShinkaEvolve) on ten AtCoder heuristic contests.<br>
  <sub>2026-02 · COLM 2026 · Order 2 (improver) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [code](https://github.com/Daviddjddu/Autonumerics)<br>
  Agents choose, implement, debug and verify classical numerical solvers from a natural-language PDE description, tested on 24 problems; on the 5 CodePDE problems the geometric-mean error is about six orders of magnitude below CodePDE and FNO.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **AdaEvolve**: [Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) · [code](https://github.com/skydiscover-ai/skydiscover)<br>
  Exploration intensity and compute budget follow an accumulated-improvement signal: beats open-source evolution frameworks on 185 optimisation problems.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [code](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  Building its tool library from empty at test time, GPT-3.5 reaches 0.45 accuracy on SciBench vs 0.37 for the strongest baseline, and 0.62 vs 0.56 on the 1,590-task SciEvo benchmark.<br>
  <sub>2026-01 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, Chem, Math, Materials · Evidence ○</sub>
- **LoongFlow**: [Directed Evolutionary Search via a Cognitive Plan-Execute-Summarize Paradigm](https://arxiv.org/abs/2512.24077) · [code](https://github.com/baidu-baige/LoongFlow)<br>
  An LLM that plans, executes and summarizes each code change, with a memory that keeps diverse solutions, searched up to 60% more efficiently than the code-evolution tools OpenEvolve and ShinkaEvolve on AlphaEvolve's maths problems and Kaggle tasks.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **ThetaEvolve**: [Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) · [code](https://github.com/ypwang61/ThetaEvolve)<br>
  Test-time RL lets an 8B open model set new best bounds (circle packing, autocorrelation); checkpoints transfer to unseen tasks.<br>
  <sub>2025-11 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ● (Fig. 3)</sub>
- **AlphaResearch**: [Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522) · [code](https://github.com/answers111/alpha-research)<br>
  Ideas screened by a simulated peer-review reward, then checked by execution: beats other discovery agents on 6 of 8 open problems and finds a best-known circle packing.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **AlphaEvolve-Math**: [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864) · [code](https://github.com/google-deepmind/alphaevolve_repository_of_problems) · [project](https://google-deepmind.github.io/alphaevolve_repository_of_problems/) · [blog](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)<br>
  67 problems: most best-known constructions rediscovered, several improved; some generalized to all-n formulas; AlphaProof proofs.<br>
  <sub>2025-11 · PNAS 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ● (Fig. 1; Table 2)</sub>
- **Sadikov 2025**: [LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design](https://arxiv.org/abs/2510.03650) · [code](https://github.com/hockeyguy123/openevolve-star-discrepancy)<br>
  LLM-guided program evolution designed low-discrepancy point sets for quasi-Monte Carlo integration: new best-known 2D sets for N ≥ 40, better 3D sets beyond the proven-optimal range (N > 8), and Sobol' parameters beating the standard Joe–Kuo set.<br>
  <sub>2025-10 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math · Evidence ○</sub>
- **FM Agent**: [The FM Agent](https://arxiv.org/abs/2510.26144) · [code](https://github.com/baidubce/FM-Agent)<br>
  Evolutionary search from expert-guided starting solutions scored 1976.3 on AtCoder heuristic-optimization contests (ALE-Bench, +5.2%) and 43.56% on MLE-bench, sped up GPU kernels up to 20× (KernelBench), and set new best results on several classical maths problems.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- **CodeEvolve**: [an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) · [code](https://github.com/inter-co/science-codeevolve)<br>
  Open island-model evolution: matches or beats AlphaEvolve's reported results on 5 of 9 problems and OpenEvolve and ShinkaEvolve on 6 of 9; with an open 30B coder it passes AlphaEvolve on both circle-packing instances at about a tenth of the cost.<br>
  <sub>2025-10 · EMNLP 2026 Findings · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **ShinkaEvolve**: [Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) · [code](https://github.com/SakanaAI/ShinkaEvolve) · [project](https://sakanaai.github.io/ShinkaEvolve/) · [blog](https://sakana.ai/shinka-evolve/)<br>
  Open-source LLM program evolution built for sample efficiency: about 150 samples found a 26-circle packing better than previously reported, and it evolved AIME reasoning scaffolds, better competitive-programming solutions and a new mixture-of-experts load-balancing loss.<br>
  <sub>2025-09 · ICLR 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Nagda et al. 2025**: [Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)<br>
  AlphaEvolve finds gadget reductions: MAX-4-CUT is NP-hard to approximate within 0.987 (was 0.9883) and metric TSP within 111/110 (was 117/116).<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ● (Sec. 3.2)</sub>
- **OpenEvolve**: [Open-source implementation of AlphaEvolve](https://github.com/algorithmicsuperintelligence/openevolve) · [blog](https://huggingface.co/blog/codelion/openevolve)<br>
  Open-source reimplementation of AlphaEvolve that reproduces its 26-circle packing (sum of radii 2.634 vs 2.635) and powers later work, such as ADRS's systems algorithms and the first exact values of three Zarankiewicz numbers.<br>
  <sub>2025-05 · GitHub (software) · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [code](https://github.com/LithiumDA/CodePDE)<br>
  Treats PDE solving as LLM code generation with self-debugging and refinement; up to four debugging rounds raise the bug-free rate from 41% to 84%, and refined solvers beat human-written references on 4 of 5 PDE families.<br>
  <sub>2025-05 · TMLR · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **PSL**: [Progressive Self-Learning for Domain Adaptation on Symbolic Regression of Integer Sequences](https://doi.org/10.1609/aaai.v39i2.32162)<br>
  Formulas verified on OEIS target sequences are fed back as training data each round; beats prior symbolic regression of integer sequences.<br>
  <sub>2025-04 · AAAI 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · Math · Evidence ○</sub>
- **OptimAI**: [Optimization from Natural Language Using LLM-Powered AI Agents](https://arxiv.org/abs/2504.16918)<br>
  Formulator, planner, coder, critic, and verifier agents model and solve optimization problems from natural language with UCB candidate scheduling; reaches 88.1% accuracy on NLP4LP (previous best 71.6%) and 82.3% on Optibench.<br>
  <sub>2025-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **EvoTune**: [Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108) · [code](https://github.com/CLAIRE-Labo/EvoTune) · [project](https://claire-labo.github.io/EvoTune/)<br>
  Fine-tunes the LLM that drives a FunSearch-style evolutionary search by RL on its own discoveries: with 1–3.8B models it beats FunSearch on held-out bin-packing, travelling-salesman and flatpack instances (e.g. optimality gap 3.77 → 3.21).<br>
  <sub>2025-04 · COLM 2025 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Math · Evidence ● (Table 1; Fig. 2)</sub>
- **Mehrabian et al. 2023**: [Finding Increasingly Large Extremal Graphs with AlphaZero and Tabu Search](https://arxiv.org/abs/2311.03583)<br>
  Curriculum carries the best graphs and the trained network to larger sizes: new lower bounds for an Erdős extremal problem (no 3- or 4-cycles).<br>
  <sub>2023-11 · IJCAI 2024 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>
- **Gauthier & Urban 2022**: [Learning Program Synthesis for Integer Sequences from Scratch](https://arxiv.org/abs/2202.11908) · [code](https://github.com/barakeel/oeis-synthesis)<br>
  Self-learning tree search, trained only on its own verified programs: 27,987 OEIS sequences solved with no human-written examples.<br>
  <sub>2022-02 · AAAI 2023 · Order 1 (agent) · Improves: Weights, Artifact · Loop: closed · Math · Evidence ○</sub>

## L4: Judgment-driven research agents

- ★ **rStar-Math**: [Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) · [code](https://github.com/microsoft/rStar)<br>
  A 7B maths model and a 7B step-scoring reward model, retrained over four rounds on their own verified tree-search solutions, raised MATH accuracy from 58.8% to 89.4% and AIME 2024 from 0% to 50.0%.<br>
  <sub>2025-01 · ICML 2025 · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Math · Evidence ● (Table 6)</sub>
- **Bolzano**: [From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)<br>
  Parallel provers and a verifier agent share a readable research state; run without problem-specific guidance on about 3,800 open problems, it solved about 200 and answered four questions from STOC 2026 papers, confirmed by their authors.<br>
  <sub>2026-10 · NeurIPS 2026 Workshop (MATH-AI) · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **DeepSeekMath-V2**: [Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) · [code](https://github.com/deepseek-ai/DeepSeek-Math-V2)<br>
  Verifier-rewarded generator; verifier retrained on self-labeled hard proofs: IMO 2025 gold-level, Putnam 2024 118/120.<br>
  <sub>2025-11 · arXiv · Order 1 (agent) · Improves: Weights, Verifier · Loop: partial · Math · Evidence ○</sub>

## Meta-level: improving the research agent

- ★ [**Hyperagents**](https://arxiv.org/abs/2603.19461) · [code](https://github.com/facebookresearch/Hyperagents)<br>
  Makes the self-improvement procedure itself editable: meta-agents learned on paper review and robot reward design, moved to unseen Olympiad-level math grading, raised the task score by 0.630 within 50 iterations, against 0.0 for transferred DGM agents.<br>
  <sub>2026-03 · NeurIPS 2026 · Order 2 (improver) · Improves: Code, Memory · Verifier: L2 L4 · Loop: closed · CS/ML, Math, General · Evidence ● (Fig. 3; Fig. 2)</sub>
- ★ **ADAS**: [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) · [code](https://github.com/ShengranHu/ADAS) · [project](https://www.shengranhu.com/ADAS/)<br>
  A meta-agent that programs LLM agents from an archive of past designs beat the best hand-designed agents by 13.6 F1 on reading comprehension (DROP) and 14.4 points on multilingual maths (MGSM), and 25.9 points when transferred to GSM8K.<br>
  <sub>2024-08 · ICLR 2025 · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · General, Math · Evidence ● (Fig. 3a; Table 1)</sub>
- **EvoAlloc**: [A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)<br>
  Inside ShinkaEvolve, an allocator revises its rules for which candidates to evaluate: 12.0% (AIME reasoning harness) and 8.7% (circle packing) higher final scores at equal budget; baseline matched with 59–82% fewer full evaluations.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Memory, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Dream-RSI**: [Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) · [code](https://github.com/zhengkid/Dream-RSI)<br>
  Exploration policy rewritten offline against replays of past discovery trees: on six held-out Lasso datasets the discovered solver runs in 2931 ms vs 3587 ms under fixed exploration, using 317 vs 550 agent calls.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Metaⁿ**: [Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) · [code](https://github.com/minnesotanlp/meta-n)<br>
  A fixed meta-step reads the traces and code of the layers below and writes a new layer of strategy and helper code: it alone solves any held-out ARC-AGI-2 puzzle and beats OpenEvolve by 0.168 on held-out combinatorial-optimization tasks (CO-Bench).<br>
  <sub>2026-08 · NeurIPS 2026 · Order 1 (agent) · Improves: Code, Skills · Verifier: L2 · Loop: closed · Math, CS/ML, General · Evidence ● (Table 2; Fig. 7)</sub>
- **RQGM**: [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) · [project](https://mlsys.cst.cam.ac.uk/publications/iacob2026-red-queen/) · [blog](https://www.cst.cam.ac.uk/news/red-queen-hypothesis-new-way-forward-self-improving-ai)<br>
  Evaluators evolve alongside the agents they judge: guided by a co-evolved code reviewer, the coder passes 82.1% of held-out DeepSWE coding tasks vs 75.0% with a fixed evaluator; co-evolved paper writers get 1.78–1.86× higher acceptance from AI reviewers.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Code, Verifier · Verifier: L4 L2 · Loop: closed · CS/ML, Math, General · Evidence ○</sub>
- **EvoTrainer**: [Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)<br>
  A trainer agent that revises its own diagnostics during RL gets a 9B software-engineering model to 38.16% vs 33.77% for the human-engineered recipe; its audit rejected a 48.80% score gained by reading reference fixes in Git history.<br>
  <sub>2026-06 · arXiv · Order 2 (improver) · Improves: Weights, Skills, Verifier · Verifier: L2 · Loop: closed · CS/ML, Math · Evidence ○</sub>
- **AEvo**: [Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)<br>
  A meta-agent edits the evolution procedure rather than proposing candidates: Terminal-Bench 53.8 vs 44.3 and ARC-AGI-2 47.0 vs 36.0 for the strongest of five baselines; best or tied-best on circle packing, autocorrelation and kernel tasks.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Code, Prompt · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ○</sub>
- **Escher-Loop**: [Mutual Evolution by Closed-Loop Self-Referential Optimization](https://arxiv.org/abs/2604.23472) · [code](https://github.com/scaling-group/escher-loop)<br>
  Optimizer prompts evolve alongside the programs they improve and are ranked by their offspring's scores: within 10M tokens, normalized 11-D kissing-number score 0.963 vs 0.786 for OpenEvolve, circle packing 0.987 vs 0.961.<br>
  <sub>2026-04 · ICML 2026 Workshop (AI for Math) · Order 2 (improver) · Improves: Prompt, Code · Verifier: L2 · Loop: closed · Math · Evidence ○</sub>
- **Meta-Harness**: [End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)<br>
  An agentic proposer searches harness code with full access to past code, scores and traces: one discovered harness raises accuracy on 200 IMO-level problems by 4.7 points on average across five held-out models.<br>
  <sub>2026-03 · arXiv · Order 1 (agent) · Improves: Code · Verifier: L2 · Loop: closed · Math, CS/ML · Evidence ● (Table 6; Table 5)</sub>
- **Gödel Agent**: [A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) · [code](https://github.com/Arvid-pku/Godel_Agent)<br>
  An LLM agent that can rewrite its own code and logic, including the routine that improves it, reached 64.2% on multilingual grade-school maths (MGSM), against 53.4% for agents found by the ADAS meta-agent search.<br>
  <sub>2024-10 · ACL 2025 · Order 2 (improver) · Improves: Code · Verifier: L2 · Loop: closed · Math, General · Evidence ○</sub>
