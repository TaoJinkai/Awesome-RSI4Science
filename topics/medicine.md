# Medicine

[All topics](README.md) · [Main list](../README.md) · [中文](zh/medicine.md)

10 entries in the [main list](../README.md) are tagged Medicine. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [code](https://github.com/DrShushen/IGSR)<br>
  The LLM proposes basis terms, each scored by its marginal effect on held-out accuracy and pruned within tree search; found a link between DNA methylation and RNA polymerase II pausing that a later wet-lab experiment supported.<br>
  <sub>2026-05 · ICML 2026 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Bio, Medicine · Evidence ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [project](https://google-research.github.io/era/) · [blog](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  LLM-guided tree search over research code that maximises a quality metric: 40 single-cell integration methods above the best human ones on a public leaderboard; 14 COVID-19 hospitalisation models better than the CDC ensemble.<br>
  <sub>2025-09 · Nature 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Bio, Medicine, Earth · Evidence ● (Fig. 2b; Extended Data Fig. 2)</sub>

## L3: Laboratory loops

- **OriGene**: [A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [code](https://github.com/GENTEL-lab/OriGene)<br>
  Nominated GPR160 (liver) and ARG2 (colorectal) targets with anti-tumor activity in patient-derived organoids.<br>
  <sub>2025-06 · bioRxiv · Order 1 (agent) · Improves: Prompt, Skills · Loop: open · Bio, Medicine · Evidence ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [code](https://github.com/Future-House/robin) · [blog](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  Lab-in-the-loop rounds proposed and validated ripasudil for dry AMD, then an RNA-seq follow-up implicating ABCA1.<br>
  <sub>2025-05 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 4)</sub>
- **LUMI-lab**: [A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [code](https://github.com/bowenli-lab/LUMI-lab) · [blog](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  1,700+ lipid nanoparticles made and screened; model updated by its own robotic rounds; LUMI-6 gave 20.3% lung gene editing in mice.<br>
  <sub>2025-02 · Cell 2026 · Order 1 (agent) · Improves: Artifact, Weights · Loop: closed · Bio, Medicine · Evidence ●</sub>
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [code](https://github.com/zou-group/virtual-lab) · [blog](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  Agent team built its own design pipeline and 92 nanobodies; two bound JN.1/KP.3 and ancestral spike.<br>
  <sub>2024-11 · Nature 2025 · Order 0 (artifact) · Improves: Artifact, Code · Loop: open · Bio, Medicine · Evidence ○</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [code](https://github.com/tansey-lab/batchie)<br>
  Bayesian active learning guided 15 rounds of prospective drug-combination screening, sampling about 4% of 1.4 million experiments and predicting unseen responses with Pearson's r = 0.91.<br>
  <sub>2023-12 · Nature Communications 2025 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: partial · Bio, Medicine · Evidence ● (Fig. 3; Supplementary Fig. 3d; Fig. 4e)</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [blog](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  QSAR-learning screen cycles beat standard screening economically; found TNP-470 inhibits P. vivax DHFR.<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · Order 0 (artifact) · Improves: Artifact, WorldModel · Loop: closed · Bio, Medicine · Evidence ● (Fig. 7; Fig. 8)</sub>

## L4: Judgment-driven research agents

- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  Tournament Elo/quality rises with test-time compute; AML drug-repurposing candidates validated in vitro.<br>
  <sub>2025-02 · Nature 2026 · Order 0 (artifact) · Improves: Artifact · Loop: partial · Bio, Medicine · Evidence ● (Fig. 2a; Fig. 2b)</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  Experts prefer RL-tuned Qwen3-30B-A3B plans for 70% of goals; 12–22% relative gains, cross-domain transfer.<br>
  <sub>2025-12 · ICML 2026 · Order 1 (agent) · Improves: Weights · Loop: closed · CS/ML, Medicine · Evidence ● (Table 1; Fig. 3)</sub>
