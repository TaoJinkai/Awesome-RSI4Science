# Earth sciences

[All topics](README.md) · [Main list](../README.md) · [中文](zh/earth.md)

5 entries in the [main list](../README.md) are tagged Earth sciences. They are grouped here by primary verifier, landmarks first and the rest newest first. An entry tagged with several domains appears on each of their pages.

## L2: Executable and simulated loops

- **GeoEvolve**: [Automating Geospatial Model Discovery via Multi-Agent Large Language Models](https://arxiv.org/abs/2509.21593)<br>
  Code evolution steered by retrieval from a geospatial knowledge base: kriging interpolation RMSE down 13-21%, uncertainty estimates from geospatial conformal prediction 17% better.<br>
  <sub>2025-09 · arXiv · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Earth · Evidence ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [project](https://google-research.github.io/era/) · [blog](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  LLM-guided tree search over research code that maximises a quality metric: 40 single-cell integration methods above the best human ones on a public leaderboard; 14 COVID-19 hospitalisation models better than the CDC ensemble.<br>
  <sub>2025-09 · Nature 2026 · Order 0 (artifact) · Improves: Artifact, Code · Loop: closed · Bio, Medicine, Earth · Evidence ● (Fig. 2b; Extended Data Fig. 2)</sub>
- **EarthLink**: [A Self-Evolving AI Agent System for Climate Science](https://arxiv.org/abs/2507.17311) · [code](https://github.com/OpenEarthLab/EarthLink)<br>
  Near junior-researcher level on 36 climate tasks; a second round with updated libraries needed fewer debug rounds and less time; found Atlantic Niño precursors at 8-month lead with forecast skill 0.46 vs 0.39 for prior models.<br>
  <sub>2025-07 · arXiv · Order 1 (agent) · Improves: Memory, Skills · Loop: partial · Earth · Evidence ○</sub>
- **DiSciPLE**: [Learning Interpretable Programs for Scientific Visual Discovery](https://arxiv.org/abs/2502.10060)<br>
  LLM-driven evolution of interpretable programs over visual data: 35% lower error than the closest black-box baseline for population density.<br>
  <sub>2025-02 · CVPR 2025 · Order 0 (artifact) · Improves: Artifact · Loop: closed · Earth · Evidence ○</sub>

## Meta-level: improving the research agent

- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [blog](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  In the main run a fixed outer agent rewrote the research agent's code, keeping 7 of 99 rewrites and lifting its hidden-task score 0.703→0.778 (human-built agent 0.749); gains carried over to held-out benchmarks including weather forecasting (WeatherBench 2).<br>
  <sub>2026-09 · arXiv · Order 1 (agent) · Improves: Code, Memory · Verifier: L2 · Loop: closed · CS/ML, Earth · Evidence ● (Fig. 3; Table 1)</sub>
