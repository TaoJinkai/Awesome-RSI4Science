# Physics

[All topics](README.md) · [Main list](../README.md) · [中文](zh/physics.md)

39 entries in the [main list](../README.md) are tagged Physics. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- ★ **AI-Newton**: [A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538) · [code](https://github.com/Science-Discovery/AI-Newton) · [blog](https://newsen.pku.edu.cn/news_events/news/research/15329.html)<br>
  From noisy multi-experiment mechanics data, no priors: rediscovers Newton's second law, energy conservation, universal gravitation.<br>
  <sub>2025-04 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [code](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  Equation skeletons as programs, parameters fit to data; beats SR baselines on 4 benchmarks, especially out-of-domain.<br>
  <sub>2024-04 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Bio, Materials · Evidence ○</sub>
- **Feynman-0 Flash**: [First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814) · [blog](https://www.benchflow.ai/feynman/blog)<br>
  Agentic RL from GLM-5.3-Flash on physicist-written physics research tasks, rewarded only by programmatic tests, scores 10.0% pass@1 on Terminal-Bench-Science against Artificial Analysis's published 4.8% for GLM-5.3-Flash.<br>
  <sub>2026-12 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Physics · Evidence ○</sub>
- **Simjecture**: [Counterexample-driven autonomous research with application to excess radiated energy in a Z-pinch](https://arxiv.org/abs/2611.03721) · [code](https://github.com/tomzhu0225/simjecture)<br>
  A counterexample-driven agent spent 136 hours studying excess radiated energy in a simulated Z-pinch; broadening the trailing-plasma profile recovers a 153 J bolometric deficit to within 0.08%.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: partial · Physics · Evidence ○</sub>
- **Liu et al. 2026b**: [Gradient-Aware AI Agents for Autonomous Turbulence Model Discovery via Differentiable CFD](https://arxiv.org/abs/2611.16082)<br>
  LLM agents propose analytical, neural or hybrid turbulence closures and train them through a differentiable GPU CFD solver; a hybrid wall model cuts the channel-flow objective by about 70% against the equilibrium wall model.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics · Evidence ○</sub>
- **Lee et al. 2026**: [Multi-agent System for Automatic Discovery of Pareto-optimal Meta-solvers for PDEs](https://arxiv.org/abs/2611.31611)<br>
  Small open-weight models in a multi-agent loop evolve combinations of Krylov methods, preconditioners and neural operators; on 3D acoustic scattering and elasticity, iteration counts fall 4.7- and 60-fold against Jacobi-preconditioned Krylov.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **Infinity Machine**: [a self-improving AI agent for research](https://arxiv.org/abs/2610.35579)<br>
  Across 14 problems in six days for about $180, produced four results beyond the published state of the art on open quantum-information problems; the authors report its self-modification has not yet paid off and its scorers were gamed four times.<br>
  <sub>2026-10 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **EasyFoam**: [Skill-Oriented OpenFOAM Agents with Evidence-Driven Evolution](https://arxiv.org/abs/2611.14525)<br>
  Rewrites reusable OpenFOAM skill files from task traces and keeps a rewrite only if it wins on a validation split; with the model frozen, acceptance on 57 held-out CFD tasks rises from 31.6% to 47.4%.<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics · Evidence ○</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  Co-evolved proxy evaluators reach 99% of baseline gains with 59.1% fewer real simulator calls across 5 tasks.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · Physics, Chem, CS/ML · Evidence ○</sub>
- **AutoSR**: [Automatic Symbolic Regression by Searching Research States](https://arxiv.org/abs/2608.16876) · [code](https://github.com/AutoResearch-Factory/AutoSR) · [project](https://autosr.app)<br>
  Proposer and reviewer agents grow research states (equation, reasoning, evidence, review) under Monte Carlo tree search; recovers all nine hand-picked hard problems, including three cp3-bench equations that none of twelve published systems had solved.<br>
  <sub>2026-08 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics · Evidence ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  Generator, analyst, simplifier and reviewer agents routed by evaluator feedback raise LLM-SRBench synthetic-task accuracy from 25.8% to 48.3% with Llama-3.1-8B; distilling search traces into Qwen3-4B lifts it from 24.6% to 38.3%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Weights · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **RLVP**: [Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards](https://arxiv.org/abs/2607.10474)<br>
  GRPO post-training rewarded by PDE residuals and error against reference solutions lifts a 14B model's pass@1 on trained PDE families from 0.06 to 0.89; on ten unseen PDEs a 7B model's pass@8 rises from 0.28 to 0.57.<br>
  <sub>2026-07 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, Physics · Evidence ○</sub>
- **Sun et al. 2026**: [Self-Evolving Scientific Agent Designs Physically Reasoned White-Box Fluid Control](https://arxiv.org/abs/2606.08405) · [code](https://github.com/scaling-group/agent-fluid)<br>
  Agents inheriting Elo-selected design knowledge evolve an explicit swimmer controller over 20 iterations and 81 CFD runs; it meets its target and passes all 12 generalization tests, where behaviour cloning plus PPO largely fails.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory, Code · Loop: closed · Physics · Evidence ○</sub>
- **HExA**: [Hierarchical Experimentalist Agents](https://arxiv.org/abs/2606.29315) · [code](https://github.com/General-Exp-3-Continual-Learning-Agent/HeXA-Hierarchical-Experimentalist-Agents)<br>
  An LLM agent distilling its own experiments into reusable skills took the two hardest Interphyre simulated-physics puzzles from 0% to 83% and 96% held-out success; skills from easier puzzles lifted one from 11% (standard agent) to 44%.<br>
  <sub>2026-06 · NeurIPS 2026 Workshop (Meta-Agents) · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, General · Evidence ● (Fig. 4)</sub>
- **Heitritter et al. 2026**: [Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870) · [blog](https://qbraid.com/press/qbraid-uses-alphaevolve-for-quantum-error-correction)<br>
  LLM-guided program evolution found superfast fermion-to-qubit encodings for molecules with exact code distance 5 (6 on one instance), the first beyond distance 3 to the authors' knowledge, using 4.2–5.0× fewer data qubits than a Jordan–Wigner plus surface-code route.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Physics, Chem · Evidence ● (Table 2; Table 3)</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [code](https://github.com/Phoinikas03/FunctionEvolve)<br>
  LLM-guided evolution over expression trees with structure-aware coefficient fitting recovers 107 of 129 exact equations on LLM-SRBench's synthetic set; its top-1 recovery rate is 3.6 times the best previously published.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [code](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  Separates proposing equations from steering the search, with adaptive operators, diagnostic tools and reflective memory; beats LLM-based symbolic regression baselines across LLM-SRBench domains with 40% of the usual sample budget.<br>
  <sub>2026-06 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [code](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  The LLM proposes candidate mechanisms, chooses the simulated experiments that best separate them and refines; 67.6% symbolic accuracy on NewtonBench with 2–5 times the sample efficiency of the strongest baselines.<br>
  <sub>2026-05 · COLM 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio · Evidence ○</sub>
- **GRAFT-ATHENA**: [Self-Improving Agentic Teams for Autonomous Discovery and Evolutionary Numerical Algorithms](https://arxiv.org/abs/2605.11117)<br>
  A memory of solved cases (problem, method, outcome) guides new problems: Helmholtz accepted in 1 attempt versus 10 without it, expert PINN baselines beaten on 4 PDEs, Apollo hypersonic loading within 1.8% of experiment.<br>
  <sub>2026-05 · arXiv · Order 1 (agent) · Improves: Memory · Loop: partial · Physics, Math · Evidence ○</sub>
- **AI CFD Scientist**: [Toward Open-Ended Computational Fluid Dynamics Discovery with Physics-Aware AI Agents](https://arxiv.org/abs/2605.06607) · [code](https://github.com/csml-rpi/cfd-scientist)<br>
  Agents run OpenFOAM studies behind a vision-language physics check; found a Spalart–Allmaras correction that cuts wall skin-friction error against DNS by 7.89% on the periodic hill, and the check caught 14 of 16 planted silent failures.<br>
  <sub>2026-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Physics · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ● (Fig. 6j; Fig. 6l)</sub>
- **Cmbagent (weak lensing)**: [Competing with AI Scientists: Agent-Driven Approach to Astrophysics Research](https://arxiv.org/abs/2604.09621)<br>
  Agent-written inference pipelines, refined over many rounds and redirected by humans, took first place (score 11.70) in the FAIR Universe Weak Lensing Uncertainty Challenge; fully autonomous runs fell short of expert level.<br>
  <sub>2026-03 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Physics · Evidence ○</sub>
- **PiT-PO**: [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://arxiv.org/abs/2602.10576) · [code](https://github.com/CAS-CLab/PiT-PO)<br>
  The equation-proposing LLM is updated by RL from search feedback under physical-validity constraints; finds new turbulence models.<br>
  <sub>2026-02 · KDD 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics · Evidence ○</sub>
- **MadEvolve**: [Evolutionary Optimization of Cosmological Algorithms with Large Language Models](https://arxiv.org/abs/2602.15951) · [project](https://madevolve.org)<br>
  AlphaEvolve-style code evolution with explicit tuning of free parameters: substantial gains over the human algorithms for initial-condition reconstruction, 21 cm foreground removal and baryonic effects in N-body simulations.<br>
  <sub>2026-02 · Machine Learning: Science and Technology 2026 · Order 0 (artifact) · Improves: Code · Loop: closed · Physics · Evidence ○</sub>
- **AutoNumerics**: [An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607) · [code](https://github.com/Daviddjddu/Autonumerics)<br>
  Agents choose, implement, debug and verify classical numerical solvers from a natural-language PDE description, tested on 24 problems; on the 5 CodePDE problems the geometric-mean error is about six orders of magnitude below CodePDE and FNO.<br>
  <sub>2026-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [code](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  Building its tool library from empty at test time, GPT-3.5 reaches 0.45 accuracy on SciBench vs 0.37 for the strongest baseline, and 0.62 vs 0.56 on the 1,590-task SciEvo benchmark.<br>
  <sub>2026-01 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, Chem, Math, Materials · Evidence ○</sub>
- **SR-LLM**: [An incremental symbolic regression framework driven by LLM-based retrieval-augmented generation](https://doi.org/10.1073/pnas.2516995122) · [code](https://github.com/ThuOneLab/SR-LLM)<br>
  An LLM retrieves from a growing knowledge base to compose symbol groups that deep reinforcement learning assembles into equations; recovers 76.1% of 100 Feynman equations exactly and derives new car-following models from real driving data.<br>
  <sub>2025-12 · PNAS 2025 · Order 0 (artifact) · Improves: Artifact, Memory · Loop: closed · Physics, General · Evidence ○</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [code](https://github.com/GAIR-NLP/SR-Scientist)<br>
  The LLM analyses data, writes the equation as code, submits it for evaluation and revises over a long horizon, then is trained further by RL: 6–35 points above baselines across four disciplines, with out-of-domain generalisation.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics, Chem, Materials · Evidence ○</sub>
- **Evo-MCTS**: [Automated Algorithmic Discovery for Scientific Computing through LLM-Guided Evolutionary Search: A Case Study in Gravitational-Wave Detection](https://arxiv.org/abs/2508.03661) · [code](https://github.com/iphysresearch/evo-mcts)<br>
  Evolutionary tree search over LLM-written gravitational-wave detection pipelines beats domain-specific methods by 20.2% and LLM optimization frameworks by 59.1% on MLGWSC-1, with fitness holding on an independent test set.<br>
  <sub>2025-08 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Physics · Evidence ○</sub>
- **CodePDE**: [An Inference Framework for LLM-driven PDE Solver Generation](https://arxiv.org/abs/2505.08783) · [code](https://github.com/LithiumDA/CodePDE)<br>
  Treats PDE solving as LLM code generation with self-debugging and refinement; up to four debugging rounds raise the bug-free rate from 41% to 84%, and refined solvers beat human-written references on 4 of 5 PDE families.<br>
  <sub>2025-05 · TMLR · Order 0 (artifact) · Improves: Artifact · Loop: closed · Math, Physics · Evidence ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM-proposed formulas scored on fit, complexity and self-rated interpretability over 500 iterations: 90% of the harder Feynman formulas recovered at 10^-2 noise (AI-Feynman 55%), plus interpretable materials-science formulas.<br>
  <sub>2025-03 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Materials · Evidence ○</sub>
- **LaSR**: [Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359) · [code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) · [project](https://trishullab.github.io/lasr-web/)<br>
  Symbolic regression guided by a library of natural-language concepts that an LLM abstracts from good equations: recovers 66 of 100 Feynman benchmark equations vs 59 for the best prior method, and proposed a new LLM scaling law.<br>
  <sub>2024-09 · NeurIPS 2024 · Order 1 (agent) · Improves: Artifact, Memory · Loop: closed · Physics, CS/ML · Evidence ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [code](https://github.com/PingchuanMa/SGA)<br>
  An LLM proposes discrete hypotheses (constitutive-law equations or molecular structures) and a differentiable simulation fits their continuous parameters; the loop produced laws and molecule designs that differ from human expectations yet hold up on analysis.<br>
  <sub>2024-05 · ICML 2024 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem · Evidence ○</sub>
- **Melnikov et al. 2018**: [Active learning machine learns to create new quantum experiments](https://arxiv.org/abs/1706.00868)<br>
  A projective-simulation agent placing optical elements in simulation learned (3,3,3) entangled-state setups only after first learning (3,3,2) ones, found many more useful setups than random search and rediscovered the parity sorter.<br>
  <sub>2017-06 · PNAS 2018 · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Physics · Evidence ○</sub>

## L3: Laboratory loops

- **Qiushi Discovery Engine**: [End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)<br>
  An agent running a real optical bench reproduces a transmission-matrix experiment, then proposes and experimentally confirms an optical bilinear interaction not reported before.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Memory · Loop: closed · Physics · Evidence ○</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  An agent combines atomic-scale models with language-model reasoning to choose synthesis targets: four new superconductors made and confirmed, with Tc from 2.5 to 6.5 K.<br>
  <sub>2026-04 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: open · Materials, Physics · Evidence ○</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [code](https://github.com/AdvancedPhotonSource/CALMS)<br>
  Teachable agents store operator corrections in vector memory and reuse them on new X-ray nanoprobe and robotic-station tasks.<br>
  <sub>2025-08 · npj Computational Materials 2026 · Order 1 (agent) · Improves: Memory, Skills · Loop: open · Materials, Physics · Evidence ○</sub>
- **k-agents**: [Automating quantum computing laboratory experiments with an agent-based AI framework](https://doi.org/10.1016/j.patter.2025.101372) · [blog](https://www.physics.ox.ac.uk/news/developing-ai-agents-self-driving-quantum-laboratories)<br>
  Agent state machines ran a superconducting processor for hours, producing entangled states at human-level performance.<br>
  <sub>2024-12 · Patterns 2025 · Order 0 (artifact) · Improves: Artifact, Skills · Loop: closed · Physics · Evidence ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [code](https://github.com/SINGROUP/AutoOSS)<br>
  A reinforcement-learning agent tuned scanning-tunneling-microscope tip pulses that strip bromine from porphyrins on gold: success rose from 0.43 to 0.62 after 60 of 328 episodes, and one learned setting reached 0.8 on 49 molecules.<br>
  <sub>2024-09 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Weights · Loop: closed · Chem, Physics · Evidence ○</sub>
