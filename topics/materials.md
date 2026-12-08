# Materials

[All topics](README.md) · [Main list](../README.md) · [中文](zh/materials.md)

38 entries in the [main list](../README.md) are tagged Materials. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [code](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  Equation skeletons as programs, parameters fit to data; beats SR baselines on 4 benchmarks, especially out-of-domain.<br>
  <sub>2024-04 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Bio, Materials · Evidence ○</sub>
- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  Revises battery-model mechanisms and equations from experimental mismatch and reuses learned procedures across tasks; plating onset within 1.79% SOC, driving-cycle voltage 7.62 mV RMSE; model and physics failures fall from 33 to 21 over 45 paired runs.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Artifact, Memory, Skills · Loop: closed · Chem, Materials · Evidence ● (Fig. 4b; Table 8)</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  Generator, analyst, simplifier and reviewer agents routed by evaluator feedback raise LLM-SRBench synthetic-task accuracy from 25.8% to 48.3% with Llama-3.1-8B; distilling search traces into Qwen3-4B lifts it from 24.6% to 38.3%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Weights · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Liu et al. 2026**: [Harnessing agent memory to build lifelong AI partners for materials scientists](https://arxiv.org/abs/2608.11224)<br>
  Persistent memory nearly doubles GPT-5.2's success on 49 materials tool-use questions, avoids 92% of repeated errors and halves token use by the third round across 13 simulation workflows.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Materials · Evidence ○</sub>
- **Tan et al. 2026**: [Does Verbal Self-Reflection Transfer to Long-Horizon Scientific Discovery?](https://openreview.net/forum?id=GvyXc6bCSs)<br>
  Self-reflections carried across 8 MADE discovery episodes on 30 chemical systems: +4.6 and +6.5 new stable materials per episode over no reflection (Qwen3-30B, Qwen3.5-122B), but search narrows from breadth to depth.<br>
  <sub>2026-06 · ICML 2026 Workshop (AI for Science) · Order 1 (agent) · Improves: Memory · Loop: closed · Materials · Evidence ○</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [code](https://github.com/Phoinikas03/FunctionEvolve)<br>
  LLM-guided evolution over expression trees with structure-aware coefficient fitting recovers 107 of 129 exact equations on LLM-SRBench's synthetic set; its top-1 recovery rate is 3.6 times the best previously published.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [code](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  Separates proposing equations from steering the search, with adaptive operators, diagnostic tools and reflective memory; beats LLM-based symbolic regression baselines across LLM-SRBench domains with 40% of the usual sample budget.<br>
  <sub>2026-06 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050) · [code](https://github.com/AI4QC/catdt-gs)<br>
  Self-evolving digital twin of a working catalyst: barrier-calculation success 41% → 84% over 600 surfaces, predictions within 0.5–2× of experiment; proposes a non-precious Ni@ZrO2 catalyst that rivals Pt in simulation.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [code](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  Building its tool library from empty at test time, GPT-3.5 reaches 0.45 accuracy on SciBench vs 0.37 for the strongest baseline, and 0.62 vs 0.56 on the 1,590-task SciEvo benchmark.<br>
  <sub>2026-01 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, Chem, Math, Materials · Evidence ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [code](https://github.com/CederGroupHub/CASCADE)<br>
  Agents turn tool use into accumulated, shareable skills: 93.3% on 116 materials and chemistry research tasks with GPT-5, against 35.4% without the evolution mechanisms.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [blog](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% of statements judged accurate; valuable findings scale linearly with cycles (to 20); 7 highlighted discoveries.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: WorldModel, Artifact · Loop: closed · Bio, Materials, General · Evidence ● (Fig. 1e; Fig. 1f)</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [code](https://github.com/GAIR-NLP/SR-Scientist)<br>
  The LLM analyses data, writes the equation as code, submits it for evaluation and revises over a long horizon, then is trained further by RL: 6–35 points above baselines across four disciplines, with out-of-domain generalisation.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics, Chem, Materials · Evidence ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- **PiFlow**: [Principle-Aware Scientific Discovery with Multi-Agent Collaboration](https://arxiv.org/abs/2505.15047) · [code](https://github.com/amair-lab/PiFlow)<br>
  Hypothesis search treated as uncertainty reduction guided by scientific principles, with surrogate models as the experiment: discovery efficiency up 31.18-41.73% and solution quality up 12.47-31.72% over prior agents, 5.6x faster.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- **LLM-Feynman**: [Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery](https://arxiv.org/abs/2503.06512)<br>
  LLM-proposed formulas scored on fit, complexity and self-rated interpretability over 500 iterations: 90% of the harder Feynman formulas recovered at 10^-2 noise (AI-Feynman 55%), plus interpretable materials-science formulas.<br>
  <sub>2025-03 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Materials · Evidence ○</sub>
- **MatLLMSearch**: [Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933) · [code](https://github.com/JingruG/MatLLMSearch)<br>
  A pretrained LLM, without fine-tuning, proposes crossovers and mutations in an evolutionary search for crystal structures: 78.38% of outputs metastable by machine-learned potentials and 31.7% DFT-verified stable, ahead of the specialised CrystalTextLLM.<br>
  <sub>2025-02 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  Bayesian active learning on first-principles singlet-triplet gaps screened 7 million molecules, cut model error to 0.090 eV and flagged 5,357 candidates; four synthesized ones matched or beat commercial photosensitizers.<br>
  <sub>2021-11 · JACS 2021 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○</sub>

## L3: Laboratory loops

- ★ **A-Lab**: [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [code](https://github.com/CederGroupHub/alabos)<br>
  A robotic solid-state synthesis lab, with recipes from literature-trained language models refined by active learning, made 36 of 57 computationally predicted inorganic targets in 17 days (count and title amended in 2026; first reported as 41 of 58).<br>
  <sub>2023-11 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ● (Fig. 2; Fig. 3e)</sub>
- ★ **Mobile robotic chemist**: [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [blog](https://news.liverpool.ac.uk/2020/07/08/experiment-too-big-hire-a-mobile-robot-scientist/)<br>
  688 autonomous experiments over 8 days found photocatalyst mixtures 6x more active than initial formulations.<br>
  <sub>2020-07 · Nature 2020 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem, Materials · Evidence ● (Fig. 3)</sub>
- **LabApprentice**: [Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)<br>
  Skill store grown across runs cut agent-robot time 22–59%; empty-store controls took 1.3–3.5x longer.<br>
  <sub>2026-11 · arXiv · Order 2 (improver) · Improves: Skills, Code, Memory · Loop: closed · Chem, Materials · Evidence ● (Table 2; Fig. 1)</sub>
- **FLEX**: [Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689) · [code](https://github.com/AI4QC/FLEX)<br>
  LLMs pick battery additives from 24,327 candidates, experts choose what to test, and results feed back without retraining: two additives keep at least 78.9% capacity after 80 cycles at 4.7 V, against 11.3% for the base electrolyte.<br>
  <sub>2026-11 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: partial · Chem, Materials · Evidence ○</sub>
- **Zhao et al. 2026**: [Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](https://doi.org/10.1021/jacs.6c13252)<br>
  An LLM fused three literatures into a hydrogen-bonding hypothesis and refined it over six loops on an automated platform: 31 Pt@UiO-67 variants, best H2 rate 2.33 mmol/g/h, 36-fold over the parent MOF.<br>
  <sub>2026-09 · JACS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ○</sub>
- **SynAgent**: [Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)<br>
  Agents run thin-film deposition and keep a revisable model of the process as the main output: in 18 experiments they find an abrupt crystallisation threshold and a 650–690 °C growth window for LiCoO2(001).<br>
  <sub>2026-09 · arXiv · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials · Evidence ○</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [code](https://github.com/KIST-CSRC/SPACESHIP)<br>
  Robotic Au nanoparticle and nanorod synthesis mapped the synthesizable region to 90% accuracy in 23 experiments against a 512-run grid; a model pretrained on one hot plate regained 90% on another in 14 cycles.<br>
  <sub>2026-04 · JACS 2026 · Order 1 (agent) · Improves: Artifact, WorldModel, Weights · Loop: closed · Materials, Chem · Evidence ●</sub>
- **ElementsClaw**: [Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)<br>
  An agent combines atomic-scale models with language-model reasoning to choose synthesis targets: four new superconductors made and confirmed, with Tc from 2.5 to 6.5 K.<br>
  <sub>2026-04 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: open · Materials, Physics · Evidence ○</sub>
- **A-Lab GPSS**: [Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957) · [code](https://github.com/CederGroupHub/alab_gpss_public)<br>
  An LLM agent directed a glovebox robot synthesizing air-sensitive lithium halide spinel ion conductors: over 352 samples, the share both conductive and phase-pure rose from 1.33% in the first 75 to 5.33% in the last 75.<br>
  <sub>2026-04 · arXiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Materials · Evidence ● (Fig. 3d)</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT deep research planned 96-well batches from literature and prior PXRD: best TpPa-SO3H crystallinity index rose over three batches to 3.70 (human-designed baseline 3.10), and 381% over four batches for new COF-2000.<br>
  <sub>2026-02 · JACS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Kim et al. 2026**: [Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](https://doi.org/10.1021/jacs.5c03875)<br>
  A droplet-flow reactor with in situ SAXS/WAXS and Gaussian-process optimization ran 365 experiments over about 19,000 recipes, steering citrate Au nanoparticles to 4–60 nm with crystallite size tunable at fixed diameter.<br>
  <sub>2025-12 · JACS 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Polybot (electrochromic)**: [Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](https://doi.org/10.1021/jacs.5c12241)<br>
  LLM-assisted literature mining and a physics-informed copolymer model drove robotic synthesis: within 72 h the system made electrochromic polymers with previously unreported target colors, tuning three-monomer compositions in 5% steps.<br>
  <sub>2025-11 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **CRESt**: [A multimodal robotic platform for multi-element electrocatalyst discovery](https://doi.org/10.1038/s41586-025-09640-5) · [code](https://github.com/zhang21mit/CRESt) · [blog](https://news.mit.edu/2025/ai-system-learns-many-types-scientific-information-and-runs-experiments-discovering-new-materials-0925)<br>
  A copilot combining multimodal models, Bayesian optimization and robotics explored over 900 catalyst chemistries in 3,500 electrochemical tests over three months, finding an eight-element formate fuel-cell catalyst with 9.3× palladium's power density per dollar.<br>
  <sub>2025-09 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Memory, WorldModel · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Vriza et al. 2026**: [Operating advanced scientific instruments with AI agents that learn on the job](https://doi.org/10.1038/s41524-026-02005-0) · [code](https://github.com/AdvancedPhotonSource/CALMS)<br>
  Teachable agents store operator corrections in vector memory and reuse them on new X-ray nanoprobe and robotic-station tasks.<br>
  <sub>2025-08 · npj Computational Materials 2026 · Order 1 (agent) · Improves: Memory, Skills · Loop: open · Materials, Physics · Evidence ○</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  A robot ran 10 reactions per cycle where an XGBoost classifier was least certain; over 18 cycles its F1 rose from 0.67 to above 0.8, and nine new polyoxometalate-based metal–organic frameworks were found, all logged as executable χDL code.<br>
  <sub>2024-10 · JACS 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Materials, Chem · Evidence ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [code](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  A robotic chemist directed by a hierarchy of agents on a locally run Llama-3.1-70B completed six experimental tasks, from simple synthesis up to discovering functional materials, then ran photocatalytic reactions in a new robotic lab.<br>
  <sub>2024-07 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [blog](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  Cloud planner ran closed-loop synthesis and characterization across distributed labs to discover organic laser emitters.<br>
  <sub>2024-05 · Science 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ●</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [code](https://github.com/AbolhasaniLab/AlphaFlow) · [blog](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  Reinforcement learning steering a microdroplet reactor found, without prior knowledge of standard parameters, a multi-step shell-growth route for core–shell semiconductor nanoparticles (up to 40 parameters) that outperformed conventional colloidal atomic-layer-deposition sequences.<br>
  <sub>2023-03 · Nature Communications 2023 · Order 0 (artifact) · Improves: Artifact, Weights, WorldModel · Loop: closed · Chem, Materials · Evidence ● (Fig. 3b)</sub>
- **CAMEO**: [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [code](https://github.com/KusneNIST/CAMEO_NComm)<br>
  Human-assisted Bayesian active learning updated phase maps and chose X-ray measurements, finding the best Ge–Sb–Te composition in 19 iterations (~10 hours versus ~90 for exhaustive characterization).<br>
  <sub>2020-11 · Nature Communications 2020 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Materials · Evidence ● (Fig. 3a; Fig. 4)</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  A cloud lab used SNOBFIT-based reinforcement learning to optimize temperature and precursor concentration over 250 loops, discovering optically active CsPbBr3 nanocrystals and a possible screw-dislocation mechanism.<br>
  <sub>2020-04 · Nature Communications 2020 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○ (Fig. 2)</sub>

## L4: Judgment-driven research agents

- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [code](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1 with Claude-4.5 (prior best 66.9, different backbone); ablations cover the dual loop and SFT/RL only, never the skill self-evolution.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Bio, Chem, Materials · Evidence ○</sub>
