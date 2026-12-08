# Chemistry

[All topics](README.md) · [Main list](../README.md) · [中文](zh/chemistry.md)

42 entries in the [main list](../README.md) are tagged Chemistry. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- **EvoSim**: [Learning to Model, Modeling to Learn](https://arxiv.org/abs/2610.11344)<br>
  Revises battery-model mechanisms and equations from experimental mismatch and reuses learned procedures across tasks; plating onset within 1.79% SOC, driving-cycle voltage 7.62 mV RMSE; model and physics failures fall from 33 to 21 over 45 paired runs.<br>
  <sub>2026-10 · arXiv · Order 1 (agent) · Improves: Artifact, Memory, Skills · Loop: closed · Chem, Materials · Evidence ● (Fig. 4b; Table 8)</sub>
- **Janus**: [An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)<br>
  Co-evolved proxy evaluators reach 99% of baseline gains with 59.1% fewer real simulator calls across 5 tasks.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Verifier, Artifact · Loop: closed · Physics, Chem, CS/ML · Evidence ○</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  Generator, analyst, simplifier and reviewer agents routed by evaluator feedback raise LLM-SRBench synthetic-task accuracy from 25.8% to 48.3% with Llama-3.1-8B; distilling search traces into Qwen3-4B lifts it from 24.6% to 38.3%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Weights · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Heitritter et al. 2026**: [Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870) · [blog](https://qbraid.com/press/qbraid-uses-alphaevolve-for-quantum-error-correction)<br>
  LLM-guided program evolution found superfast fermion-to-qubit encodings for molecules with exact code distance 5 (6 on one instance), the first beyond distance 3 to the authors' knowledge, using 4.2–5.0× fewer data qubits than a Jordan–Wigner plus surface-code route.<br>
  <sub>2026-06 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Physics, Chem · Evidence ● (Table 2; Table 3)</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [code](https://github.com/Phoinikas03/FunctionEvolve)<br>
  LLM-guided evolution over expression trees with structure-aware coefficient fitting recovers 107 of 129 exact equations on LLM-SRBench's synthetic set; its top-1 recovery rate is 3.6 times the best previously published.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [code](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  Separates proposing equations from steering the search, with adaptive operators, diagnostic tools and reflective memory; beats LLM-based symbolic regression baselines across LLM-SRBench domains with 40% of the usual sample budget.<br>
  <sub>2026-06 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **CatDT**: [Autonomous heterogeneous catalyst discovery with a self-evolving multi-agent digital twin](https://arxiv.org/abs/2606.05050) · [code](https://github.com/AI4QC/catdt-gs)<br>
  Self-evolving digital twin of a working catalyst: barrier-calculation success 41% → 84% over 600 surfaces, predictions within 0.5–2× of experiment; proposes a non-precious Ni@ZrO2 catalyst that rivals Pt in simulation.<br>
  <sub>2026-06 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [code](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  The LLM proposes candidate mechanisms, chooses the simulated experiments that best separate them and refines; 67.6% symbolic accuracy on NewtonBench with 2–5 times the sample efficiency of the strongest baselines.<br>
  <sub>2026-05 · COLM 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio · Evidence ○</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [code](https://github.com/szczurek-lab/jsi)<br>
  Joint generator-surrogate model iteratively self-tuned on high scorers; beats SOTA on docking and antimicrobial peptides under tight budgets.<br>
  <sub>2026-02 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Chem, Bio · Evidence ○</sub>
- **TTE**: [Beyond Static Tools: Test-Time Tool Evolution for Scientific Reasoning](https://arxiv.org/abs/2601.07641) · [code](https://github.com/lujiaxuan0520/Test-Time-Tool-Evol)<br>
  Building its tool library from empty at test time, GPT-3.5 reaches 0.45 accuracy on SciBench vs 0.37 for the strongest baseline, and 0.62 vs 0.56 on the 1,590-task SciEvo benchmark.<br>
  <sub>2026-01 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Physics, Chem, Math, Materials · Evidence ○</sub>
- **CASCADE**: [Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://arxiv.org/abs/2512.23880) · [code](https://github.com/CederGroupHub/CASCADE)<br>
  Agents turn tool use into accumulated, shareable skills: 93.3% on 116 materials and chemistry research tasks with GPT-5, against 35.4% without the evolution mechanisms.<br>
  <sub>2025-12 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Materials, Chem · Evidence ○</sub>
- **SR-Scientist**: [Scientific Equation Discovery With Agentic AI](https://arxiv.org/abs/2510.11661) · [code](https://github.com/GAIR-NLP/SR-Scientist)<br>
  The LLM analyses data, writes the equation as code, submits it for evaluation and revises over a long horizon, then is trained further by RL: 6–35 points above baselines across four disciplines, with out-of-domain generalisation.<br>
  <sub>2025-10 · ICLR 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Physics, Chem, Materials · Evidence ○</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [code](https://github.com/InternScience/InternAgent) · [project](https://discovery.intern-ai.org.cn/)<br>
  12 tasks; reaction yield 27.6→35.4% in 12h; enhancer activity 0.65→0.79 in 4h.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, CS/ML · Evidence ○</sub>
- **ChemAgent**: [Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590) · [code](https://github.com/gersteinlab/chemagent)<br>
  Self-updating memory library gives up to +46% (GPT-4) on four SciBench chemistry datasets.<br>
  <sub>2025-01 · ICLR 2025 · Order 1 (agent) · Improves: Memory · Loop: closed · Chem · Evidence ○</sub>
- **LLM-EO**: [Generative Design of Functional Metal Complexes Utilizing the Internal Knowledge of Large Language Models](https://arxiv.org/abs/2410.18136)<br>
  LLMs as evolutionary operators over 1.37M xTB-scored Pd(II) complexes: 200 proposals recovered 8 of the top 20 HOMO-LUMO gaps, while a genetic algorithm and random search placed none in the top 200.<br>
  <sub>2024-10 · JACS 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **MolLEO**: [Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976) · [code](https://github.com/zoom-wang112358/MOLLEO) · [project](https://molleo.github.io/)<br>
  LLM crossover/mutation beats Graph-GA on property, rediscovery and EGFR docking tasks with fewer oracle calls.<br>
  <sub>2024-06 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
- **SGA**: [LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783) · [code](https://github.com/PingchuanMa/SGA)<br>
  An LLM proposes discrete hypotheses (constitutive-law equations or molecular structures) and a differentiable simulation fits their continuous parameters; the loop produced laws and molecule designs that differ from human expectations yet hold up on analysis.<br>
  <sub>2024-05 · ICML 2024 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem · Evidence ○</sub>
- **Xu et al. 2021**: [Self-Improving Photosensitizer Discovery System via Bayesian Search with First-Principle Simulations](https://doi.org/10.1021/jacs.1c08211)<br>
  Bayesian active learning on first-principles singlet-triplet gaps screened 7 million molecules, cut model error to 0.090 eV and flagged 5,357 candidates; four synthesized ones matched or beat commercial photosensitizers.<br>
  <sub>2021-11 · JACS 2021 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○</sub>

## L3: Laboratory loops

- ★ **Coscientist**: [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [code](https://github.com/gomesgroup/coscientist) · [blog](https://www.cmu.edu/news/stories/archives/2023/december/cmu-designed-artificially-intelligent-coscientist-automates-scientific-discovery)<br>
  GPT-4 read hardware docs, wrote code and ran Suzuki/Sonogashira couplings on a liquid handler and cloud lab.<br>
  <sub>2023-12 · Nature 2023 · Order 0 (artifact) · Improves: Artifact, Code · Loop: partial · Chem · Evidence ○</sub>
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
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [code](https://github.com/AndyGao6186/LabEvolver) · [project](https://andygao6186.github.io/LabEvolver/)<br>
  Trajectories distilled into reusable skills: pH-regulation time −48.2%, safety-gate intercepts −60.0%.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: partial · Chem, Bio · Evidence ● (Fig. 4a; Table 2)</sub>
- **Flex-Cat**: [An autonomous lab for data-driven homogeneous catalysis](https://doi.org/10.1038/s41467-026-74425-x)<br>
  Bayesian optimization guided 680 robotic hydroformylation experiments across three campaigns, raising maximum turnover frequency from 2,900 to 7,500 per hour; selected ligand–condition pairs were validated in a 20 mL reactor.<br>
  <sub>2026-06 · Nature Communications 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem · Evidence ● (Fig. 6; Table 1)</sub>
- **SPACESHIP**: [Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](https://doi.org/10.1021/jacs.6c03132) · [code](https://github.com/KIST-CSRC/SPACESHIP)<br>
  Robotic Au nanoparticle and nanorod synthesis mapped the synthesizable region to 90% accuracy in 23 experiments against a 512-run grid; a model pretrained on one hot plate regained 90% on another in 14 cycles.<br>
  <sub>2026-04 · JACS 2026 · Order 1 (agent) · Improves: Artifact, WorldModel, Weights · Loop: closed · Materials, Chem · Evidence ●</sub>
- **LFAST**: [Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](https://doi.org/10.1021/jacs.5c23233)<br>
  ChatGPT deep research planned 96-well batches from literature and prior PXRD: best TpPa-SO3H crystallinity index rose over three batches to 3.70 (human-designed baseline 3.10), and 381% over four batches for new COF-2000.<br>
  <sub>2026-02 · JACS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Yu et al. 2026b**: [Optimizing toward Discovery: AI-Driven Exploration of Lewis Acid–Base Catalysts for PET Glycolysis](https://doi.org/10.1021/jacs.5c20630)<br>
  To recycle PET plastic, robotic Bayesian optimization over LLM embeddings searched 11,160 catalyst pairs, then LLM hypotheses guided human-led extrapolation to zinc pivalate with a diamine: 95% monomer (BHET) yield in 20 min, also on post-consumer PET.<br>
  <sub>2026-01 · JACS 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Chem · Evidence ○</sub>
- **Kim et al. 2026**: [Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](https://doi.org/10.1021/jacs.5c03875)<br>
  A droplet-flow reactor with in situ SAXS/WAXS and Gaussian-process optimization ran 365 experiments over about 19,000 recipes, steering citrate Au nanoparticles to 4–60 nm with crystallite size tunable at fixed diameter.<br>
  <sub>2025-12 · JACS 2026 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **Polybot (electrochromic)**: [Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](https://doi.org/10.1021/jacs.5c12241)<br>
  LLM-assisted literature mining and a physics-informed copolymer model drove robotic synthesis: within 72 h the system made electrochromic polymers with previously unreported target colors, tuning three-monomer compositions in 5% steps.<br>
  <sub>2025-11 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Materials, Chem · Evidence ○</sub>
- **CRESt**: [A multimodal robotic platform for multi-element electrocatalyst discovery](https://doi.org/10.1038/s41586-025-09640-5) · [code](https://github.com/zhang21mit/CRESt) · [blog](https://news.mit.edu/2025/ai-system-learns-many-types-scientific-information-and-runs-experiments-discovering-new-materials-0925)<br>
  A copilot combining multimodal models, Bayesian optimization and robotics explored over 900 catalyst chemistries in 3,500 electrochemical tests over three months, finding an eight-element formate fuel-cell catalyst with 9.3× palladium's power density per dollar.<br>
  <sub>2025-09 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Memory, WorldModel · Loop: partial · Materials, Chem · Evidence ●</sub>
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [blog](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  Four rounds in 4 weeks, <500 variants each: 90-fold AtHMT substrate preference, 26-fold YmPhytase activity.<br>
  <sub>2025-02 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Chem · Evidence ● (Fig. 4)</sub>
- **He et al. 2024**: [Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](https://doi.org/10.1021/jacs.4c09553)<br>
  A robot ran 10 reactions per cycle where an XGBoost classifier was least certain; over 18 cycles its F1 rose from 0.67 to above 0.8, and nine new polyoxometalate-based metal–organic frameworks were found, all logged as executable χDL code.<br>
  <sub>2024-10 · JACS 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Materials, Chem · Evidence ○</sub>
- **AutoOSS**: [Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014) · [code](https://github.com/SINGROUP/AutoOSS)<br>
  A reinforcement-learning agent tuned scanning-tunneling-microscope tip pulses that strip bromine from porphyrins on gold: success rose from 0.43 to 0.62 after 60 of 328 episodes, and one learned setting reached 0.8 on 49 molecules.<br>
  <sub>2024-09 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Weights · Loop: closed · Chem, Physics · Evidence ○</sub>
- **ChemAgents**: [A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](https://doi.org/10.1021/jacs.4c17738) · [code](https://github.com/pic-ai-robotic-chemistry/ChemAgents)<br>
  A robotic chemist directed by a hierarchy of agents on a locally run Llama-3.1-70B completed six experimental tasks, from simple synthesis up to discovering functional materials, then ran photocatalytic reactions in a new robotic lab.<br>
  <sub>2024-07 · JACS 2025 · Order 0 (artifact) · Improves: Artifact, Skills · Loop: closed · Chem, Materials · Evidence ○</sub>
- **Delocalized SDL**: [Delocalized, asynchronous, closed-loop discovery of organic laser emitters](https://doi.org/10.1126/science.adk9227) · [blog](https://acceleration.utoronto.ca/news/published-in-the-journal-science-new-paper-delocalized-asynchronous-closed-loop-discovery-of-organic-laser-emitters-demonstrates-the-acs-global-leadership-in-self-driving-labs)<br>
  Cloud planner ran closed-loop synthesis and characterization across distributed labs to discover organic laser emitters.<br>
  <sub>2024-05 · Science 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ●</sub>
- **Mehr et al. 2023**: [Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](https://doi.org/10.1073/pnas.2220045120) · [code](https://github.com/croningp/chem_oracle)<br>
  The robot runs whichever reaction would most change a Bayesian model of reactivity; over 550 reactions the model rediscovered eight named reactions, including Suzuki, Heck and Wittig.<br>
  <sub>2023-04 · PNAS 2023 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem · Evidence ○</sub>
- **AlphaFlow**: [autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](https://doi.org/10.1038/s41467-023-37139-y) · [code](https://github.com/AbolhasaniLab/AlphaFlow) · [blog](https://news.ncsu.edu/2023/03/alphaflow-speeds-chemical-discovery/)<br>
  Reinforcement learning steering a microdroplet reactor found, without prior knowledge of standard parameters, a multi-step shell-growth route for core–shell semiconductor nanoparticles (up to 40 parameters) that outperformed conventional colloidal atomic-layer-deposition sequences.<br>
  <sub>2023-03 · Nature Communications 2023 · Order 0 (artifact) · Improves: Artifact, Weights, WorldModel · Loop: closed · Chem, Materials · Evidence ● (Fig. 3b)</sub>
- **MAOSIC cloud lab**: [Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](https://doi.org/10.1038/s41467-020-15728-5)<br>
  A cloud lab used SNOBFIT-based reinforcement learning to optimize temperature and precursor concentration over 250 loops, discovering optically active CsPbBr3 nanocrystals and a possible screw-dislocation mechanism.<br>
  <sub>2020-04 · Nature Communications 2020 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Chem, Materials · Evidence ○ (Fig. 2)</sub>

## L4: Judgment-driven research agents

- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [code](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1 with Claude-4.5 (prior best 66.9, different backbone); ablations cover the dual loop and SFT/RL only, never the skill self-evolution.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Bio, Chem, Materials · Evidence ○</sub>
- **MOOSE-Chem**: [Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076) · [code](https://github.com/ZonglinY/MOOSE-Chem)<br>
  Given only a research question and background, an LLM agent that retrieves inspiring papers and composes them into hypotheses rediscovered, with high similarity, many hypotheses from 51 chemistry papers published after its model's knowledge cutoff.<br>
  <sub>2024-10 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Chem · Evidence ○</sub>
