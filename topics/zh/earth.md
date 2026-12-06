# 地球科学

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../earth.md)

[主列表](../../README_zh.md)中有 5 条标注为地球科学。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- **GeoEvolve**: [Automating Geospatial Model Discovery via Multi-Agent Large Language Models](https://arxiv.org/abs/2509.21593)<br>
  代码演化过程中检索地理空间知识库来引导方向：克里金插值的 RMSE 降低 13–21%，地理空间共形预测的不确定性估计提升 17%。<br>
  <sub>2025-09 · arXiv · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 地球 · 证据 ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [主页](https://google-research.github.io/era/) · [博客](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  以质量指标为目标、由 LLM 引导的科研代码树搜索：在公开榜单上 40 种单细胞整合方法超过最好的人类方法；14 个 COVID-19 住院预测模型优于 CDC 集成模型。<br>
  <sub>2025-09 · Nature 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 生物、医学、地球 · 证据 ●（图 2b；扩展数据图 2）</sub>
- **EarthLink**: [A Self-Evolving AI Agent System for Climate Science](https://arxiv.org/abs/2507.17311) · [代码](https://github.com/OpenEarthLab/EarthLink)<br>
  36 项气候任务上接近初级研究员水平；第二轮用更新后的库，调试轮数和耗时都下降；在提前 8 个月预测大西洋尼诺的问题上找到前兆组合，预报技巧 0.46，此前最好模型为 0.39。<br>
  <sub>2025-07 · arXiv · 1 阶（智能体） · 改进：记忆、技能/工具 · 半闭环 · 地球 · 证据 ○</sub>
- **DiSciPLE**: [Learning Interpretable Programs for Scientific Visual Discovery](https://arxiv.org/abs/2502.10060)<br>
  LLM 驱动的演化搜索生成可解释的视觉数据程序：人口密度估计误差比最接近的黑盒基线低 35%。<br>
  <sub>2025-02 · CVPR 2025 · 0 阶（产物） · 改进：产物 · 闭环 · 地球 · 证据 ○</sub>

## 元层面：改进科研智能体本身

- **AIDE²**: [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) · [博客](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement)<br>
  主实验中，由固定的外层智能体改写研究智能体的代码，99 次改写保留 7 次，隐藏任务得分从 0.703 升到 0.778（人工构建的版本为 0.749）；提升可迁移到留出基准，包括天气预报（WeatherBench 2）。<br>
  <sub>2026-09 · arXiv · 1 阶（智能体） · 改进：代码/框架、记忆 · 验证器：L2 · 闭环 · CS/ML、地球 · 证据 ●（图 3；表 1）</sub>
