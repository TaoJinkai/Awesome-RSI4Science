# Biology

[All topics](README.md) · [Main list](../README.md) · [中文](zh/biology.md)

33 entries in the [main list](../README.md) are tagged Biology. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- ★ **TTT-Discover**: [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) · [code](https://github.com/test-time-training/discover) · [project](https://test-time-training.github.io/discover/)<br>
  gpt-oss-120b with per-problem RL: new SOTA on Erdős overlap, GPUMode kernels (up to 2x), AtCoder, single-cell denoising.<br>
  <sub>2026-01 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Bio · Evidence ● (Fig. 1; Table 4)</sub>
- ★ **LLM-SR**: [Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) · [code](https://github.com/deep-symbolic-mathematics/LLM-SR)<br>
  Equation skeletons as programs, parameters fit to data; beats SR baselines on 4 benchmarks, especially out-of-domain.<br>
  <sub>2024-04 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Bio, Materials · Evidence ○</sub>
- **Virtual Cell Campaign**: [Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign](https://arxiv.org/abs/2611.37759)<br>
  A month of autoresearch steered by a few human messages a day: validation score 0.104 → 0.234 and top 12.6% of the test leaderboard for about $7,700; a learned proxy for the rationed official grader (correlation 0.24 → 0.8) kept the gains coming.<br>
  <sub>2026-11 · arXiv · Order 1 (agent) · Improves: Code, Verifier · Loop: partial · Bio · Evidence ● (Fig. 2a; Table 1)</sub>
- **A-SR**: [Self-Evolving Agentic LLMs for Symbolic Regression via Hierarchical Coordination](https://arxiv.org/abs/2608.04872)<br>
  Generator, analyst, simplifier and reviewer agents routed by evaluator feedback raise LLM-SRBench synthetic-task accuracy from 25.8% to 48.3% with Llama-3.1-8B; distilling search traces into Qwen3-4B lifts it from 24.6% to 38.3%.<br>
  <sub>2026-08 · arXiv · Order 1 (agent) · Improves: Memory, Weights · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **FunctionEvolve**: [Structure-Guided Symbolic Regression with LLMs](https://arxiv.org/abs/2606.07704) · [code](https://github.com/Phoinikas03/FunctionEvolve)<br>
  LLM-guided evolution over expression trees with structure-aware coefficient fitting recovers 107 of 129 exact equations on LLM-SRBench's synthetic set; its top-1 recovery rate is 3.6 times the best previously published.<br>
  <sub>2026-06 · NeurIPS 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **Deliberate Evolution**: [Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360) · [code](https://github.com/Xinyu-Pang/Deliberate-Evolution)<br>
  Separates proposing equations from steering the search, with adaptive operators, diagnostic tools and reflective memory; beats LLM-based symbolic regression baselines across LLM-SRBench domains with 40% of the usual sample budget.<br>
  <sub>2026-06 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio, Materials · Evidence ○</sub>
- **LLM-AutoSciLab**: [Closed-Loop Scientific Discovery via Active Experimentation with LLMs](https://arxiv.org/abs/2605.24043) · [code](https://github.com/scientific-discovery/LLM-AutoSciLab)<br>
  The LLM proposes candidate mechanisms, chooses the simulated experiments that best separate them and refines; 67.6% symbolic accuracy on NewtonBench with 2–5 times the sample efficiency of the strongest baselines.<br>
  <sub>2026-05 · COLM 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Physics, Chem, Bio · Evidence ○</sub>
- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [code](https://github.com/DrShushen/IGSR)<br>
  The LLM proposes basis terms, each scored by its marginal effect on held-out accuracy and pruned within tree search; found a link between DNA methylation and RNA polymerase II pausing that a later wet-lab experiment supported.<br>
  <sub>2026-05 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio, Medicine · Evidence ○</sub>
- **SimpleTES**: [Structured Scaling of AI Discovery Across Diverse Scientific Domains](https://arxiv.org/abs/2604.19341) · [code](https://github.com/wq-will/SimpleTES)<br>
  Evaluation-driven test-time search structured so signals compound, then post-training on trajectory outcomes: a lower-error whole-brain activity predictor, the fastest reported TriMul kernel, and gains on held-out maths problems.<br>
  <sub>2026-04 · arXiv · Order 1 (agent) · Improves: Weights · Loop: closed · Math, CS/ML, Physics, Bio · Evidence ● (Fig. 6j; Fig. 6l)</sub>
- **JSI**: [Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984) · [code](https://github.com/szczurek-lab/jsi)<br>
  Joint generator-surrogate model iteratively self-tuned on high scorers; beats SOTA on docking and antimicrobial peptides under tight budgets.<br>
  <sub>2026-02 · NeurIPS 2026 · Order 1 (agent) · Improves: Weights, Verifier · Loop: closed · Chem, Bio · Evidence ○</sub>
- **Kosmos**: [An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [blog](https://edisonscientific.com/news/announcing-kosmos)<br>
  79.4% of statements judged accurate; valuable findings scale linearly with cycles (to 20); 7 highlighted discoveries.<br>
  <sub>2025-11 · arXiv · Order 0 (artifact) · Improves: WorldModel, Artifact · Loop: closed · Bio, Materials, General · Evidence ● (Fig. 1e; Fig. 1f)</sub>
- **DeepEvolve**: [Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056) · [code](https://github.com/liugangcode/deepevolve)<br>
  Sustained improvement of initial algorithms on 9 benchmarks spanning chemistry, math, biology, materials, patents.<br>
  <sub>2025-10 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, Materials, Math · Evidence ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [project](https://google-research.github.io/era/) · [blog](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  LLM-guided tree search over research code that maximises a quality metric: 40 single-cell integration methods above the best human ones on a public leaderboard; 14 COVID-19 hospitalisation models better than the CDC ensemble.<br>
  <sub>2025-09 · Nature 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Bio, Medicine, Earth · Evidence ● (Fig. 2b; Extended Data Fig. 2)</sub>
- **STELLA**: [Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004) · [code](https://github.com/zaixizhang/STELLA) · [project](https://stella-agent.app/)<br>
  HLE-Biomedicine accuracy nearly doubles with experience (~26%); LAB-Bench DBQA 54%, LitQA 63%.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Prompt, Skills · Loop: closed · Bio · Evidence ○</sub>
- **PerTurboAgent**: [An LLM-based Agent for Designing Iterative Perturb-Seq Experiments](https://proceedings.mlr.press/v311/hao25b.html)<br>
  An LLM agent combines expression analysis, biological knowledge and accumulated feedback to select successive gene-perturbation panels, outperforming agent-based and active-learning baselines in retrospective Perturb-seq evaluation.<br>
  <sub>2025-05 · MLCB 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio · Evidence ○</sub>
- **InternAgent**: [When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938) · [code](https://github.com/InternScience/InternAgent) · [project](https://discovery.intern-ai.org.cn/)<br>
  12 tasks; reaction yield 27.6→35.4% in 12h; enhancer activity 0.65→0.79 in 4h.<br>
  <sub>2025-05 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Chem, Bio, CS/ML · Evidence ○</sub>
- **BioDiscoveryAgent**: [An AI Agent for Designing Genetic Perturbation Experiments](https://arxiv.org/abs/2405.17631) · [code](https://github.com/snap-stanford/BioDiscoveryAgent)<br>
  An LLM selects successive gene perturbations from accumulated feedback; retrospective evaluation across six datasets reports 21% more relevant hits than Bayesian optimization baselines.<br>
  <sub>2024-05 · ICLR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ○</sub>

## L3: Laboratory loops

- ★ **Adam**: [The Automation of Science](https://doi.org/10.1126/science.1165620) · [blog](https://www.aber.ac.uk/en/news/archive/2009/april/title-77781-en.html)<br>
  Robot autonomously formed and tested 20 yeast gene-function hypotheses (13 orphan enzymes); conclusions confirmed manually.<br>
  <sub>2009-04 · Science 2009 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
- **LabEvolver**: [Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690) · [code](https://github.com/AndyGao6186/LabEvolver) · [project](https://andygao6186.github.io/LabEvolver/)<br>
  Trajectories distilled into reusable skills: pH-regulation time −48.2%, safety-gate intercepts −60.0%.<br>
  <sub>2026-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: partial · Chem, Bio · Evidence ● (Fig. 4a; Table 2)</sub>
- **GPT-5 autonomous lab**: [Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](https://doi.org/10.64898/2026.02.05.703998) · [blog](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/)<br>
  Six closed-loop cycles, 36,000+ reaction compositions on 580 plates; protein production cost down about 40%.<br>
  <sub>2026-02 · bioRxiv · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio · Evidence ●</sub>
- **AutoDNA**: [An AI-native experimental laboratory for autonomous biomolecular operations](https://doi.org/10.1038/s41586-026-11228-6) · [code](https://github.com/IPADS-X/AutoDNA)<br>
  20+ instrument types, 11,000+ steps; matched expert-optimized enzymatic DNA synthesis yields with 3.2x faster concurrency.<br>
  <sub>2025-07 · Nature 2026 · Order 1 (agent) · Improves: Artifact, Skills · Loop: closed · Bio · Evidence ● (Fig. 3c; Extended Data Fig. 6)</sub>
- **OriGene**: [A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [code](https://github.com/GENTEL-lab/OriGene)<br>
  Nominated GPR160 (liver) and ARG2 (colorectal) targets with anti-tumor activity in patient-derived organoids.<br>
  <sub>2025-06 · bioRxiv · Order 1 (agent) · Improves: Prompt, Skills · Loop: open · Bio, Medicine · Evidence ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [code](https://github.com/Future-House/robin) · [blog](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  Lab-in-the-loop rounds proposed and validated ripasudil for dry AMD, then an RNA-seq follow-up implicating ABCA1.<br>
  <sub>2025-05 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 4)</sub>
- **LUMI-lab**: [A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [code](https://github.com/bowenli-lab/LUMI-lab) · [blog](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  1,700+ lipid nanoparticles made and screened; model updated by its own robotic rounds; LUMI-6 gave 20.3% lung gene editing in mice.<br>
  <sub>2025-02 · Cell 2026 · Order 1 (agent) · Improves: Artifact, Weights · Loop: closed · Bio, Medicine · Evidence ●</sub>
- **Autonomous enzyme engineering**: [A generalized platform for artificial intelligence-powered autonomous enzyme engineering](https://doi.org/10.1038/s41467-025-61209-y) · [blog](https://news.illinois.edu/self-driving-lab-ai-and-automated-biology-combine-to-improve-enzymes/)<br>
  Four rounds in 4 weeks, <500 variants each: 90-fold AtHMT substrate preference, 26-fold YmPhytase activity.<br>
  <sub>2025-02 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Chem · Evidence ● (Fig. 4)</sub>
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [code](https://github.com/zou-group/virtual-lab) · [blog](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  Agent team built its own design pipeline and 92 nanobodies; two bound JN.1/KP.3 and ancestral spike.<br>
  <sub>2024-11 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: open · Bio, Medicine · Evidence ○</sub>
- **ALDE**: [Active learning-assisted directed evolution](https://doi.org/10.1038/s41467-025-55987-8) · [code](https://github.com/jsunn-y/ALDE)<br>
  An initial random library and two model-guided wet-lab rounds improved the desired cyclopropanation product yield from 12% to 93%.<br>
  <sub>2024-07 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Bio · Evidence ● (Fig. 3D; Fig. 3E; Fig. 3F; Supplementary Fig. S30b)</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [code](https://github.com/tansey-lab/batchie)<br>
  Bayesian active learning guided 15 rounds of prospective drug-combination screening, sampling about 4% of 1.4 million experiments and predicting unseen responses with Pearson's r = 0.91.<br>
  <sub>2023-12 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Bio, Medicine · Evidence ● (Fig. 3; Supplementary Fig. 3d; Fig. 4e)</sub>
- **SAMPLE**: [Self-driving laboratories to autonomously navigate the protein fitness landscape](https://doi.org/10.1038/s44286-023-00002-4) · [blog](https://www.glbrc.org/news/self-driving-lab-speeds-protein-discovery-process)<br>
  Four autonomous agents each converged on glycoside hydrolases at least 12 °C more thermostable than the start.<br>
  <sub>2023-05 · Nature Chemical Engineering 2024 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio · Evidence ● (Fig. 3a; Fig. 5a)</sub>
- **BacterAI**: [BacterAI maps microbial metabolism without prior knowledge](https://doi.org/10.1038/s41564-023-01376-0) · [code](https://github.com/jensenlab/BacterAI)<br>
  Learned amino-acid needs of two streptococci from scratch; transfer learning sped up new media design (up to 39 ingredients).<br>
  <sub>2023-05 · Nature Microbiology 2023 · Order 1 (agent) · Improves: WorldModel, Weights · Loop: closed · Bio · Evidence ●</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [blog](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  QSAR-learning screen cycles beat standard screening economically; found TNP-470 inhibits P. vivax DHFR.<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Medicine · Evidence ● (Fig. 7; Fig. 8)</sub>

## L4: Judgment-driven research agents

- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  Tournament Elo/quality rises with test-time compute; AML drug-repurposing candidates validated in vitro.<br>
  <sub>2025-02 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 2a; Fig. 2b)</sub>
- **S1-NexusAgent**: [a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550) · [code](https://github.com/CASIA-LM/S1-NexusAgent)<br>
  Biomni-Eval1 76.1 with Claude-4.5 (prior best 66.9, different backbone); ablations cover the dual loop and SFT/RL only, never the skill self-evolution.<br>
  <sub>2026-02 · arXiv · Order 1 (agent) · Improves: Skills · Loop: closed · Bio, Chem, Materials · Evidence ○</sub>
