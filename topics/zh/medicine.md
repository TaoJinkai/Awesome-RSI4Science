# 医学

[全部主题](README.md) · [主列表](../../README_zh.md) · [English](../medicine.md)

[主列表](../../README_zh.md)中有 10 条标注为医学。这里按主要验证器分组，先列标志性工作，其余按时间由新到旧。标注了多个领域的条目会出现在每个对应的页面上。

## L2：可执行与仿真循环

- **IGSR**: [Influence-Guided Symbolic Regression: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback](https://arxiv.org/abs/2605.29184) · [代码](https://github.com/DrShushen/IGSR)<br>
  LLM 提出基函数项，按每一项对留出集精度的边际贡献打分，并在树搜索中剪枝；发现 DNA 甲基化与 RNA 聚合酶 II 暂停之间的联系，随后的湿实验支持了这一结果。<br>
  <sub>2026-05 · ICML 2026 · 0 阶（产物） · 改进：产物 · 闭环 · 生物、医学 · 证据 ○</sub>
- **ERA**: [An AI system to help scientists write expert-level empirical software](https://doi.org/10.1038/s41586-026-10658-6) · [主页](https://google-research.github.io/era/) · [博客](https://research.google/blog/accelerating-scientific-discovery-with-ai-powered-empirical-software/)<br>
  以质量指标为目标、由 LLM 引导的科研代码树搜索：在公开榜单上 40 种单细胞整合方法超过最好的人类方法；14 个 COVID-19 住院预测模型优于 CDC 集成模型。<br>
  <sub>2025-09 · Nature 2026 · 0 阶（产物） · 改进：产物、代码/框架 · 闭环 · 生物、医学、地球 · 证据 ●（图 2b；扩展数据图 2）</sub>

## L3：实验室循环

- **OriGene**: [A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](https://doi.org/10.1101/2025.06.03.657658) · [代码](https://github.com/GENTEL-lab/OriGene)<br>
  提名 GPR160（肝癌）和 ARG2（结直肠癌）为靶点，在患者来源类器官中显示抗肿瘤活性。<br>
  <sub>2025-06 · bioRxiv · 1 阶（智能体） · 改进：提示/策略、技能/工具 · 开环 · 生物、医学 · 证据 ○</sub>
- **Robin**: [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [代码](https://github.com/Future-House/robin) · [博客](https://www.futurehouse.org/research-announcements/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)<br>
  实验室在环的多轮迭代提出并验证了治疗干性 AMD 的 ripasudil，后续 RNA-seq 指向 ABCA1。<br>
  <sub>2025-05 · Nature 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 生物、医学 · 证据 ●（图 4）</sub>
- **LUMI-lab**: [A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](https://doi.org/10.1016/j.cell.2026.01.012) · [代码](https://github.com/bowenli-lab/LUMI-lab) · [博客](https://www.pharmacy.utoronto.ca/news-announcements/ai-powered-platform-accelerates-discovery-new-mrna-delivery-materials)<br>
  合成并筛选 1700 多种脂质纳米颗粒，模型随自身机器人实验轮次更新；LUMI-6 在小鼠肺部基因编辑效率达 20.3%。<br>
  <sub>2025-02 · Cell 2026 · 1 阶（智能体） · 改进：产物、权重 · 闭环 · 生物、医学 · 证据 ●</sub>
- **The Virtual Lab**: [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [代码](https://github.com/zou-group/virtual-lab) · [博客](https://med.stanford.edu/news/all-news/2025/07/virtual-scientist.html)<br>
  智能体团队自建设计流程，设计出 92 个纳米抗体；其中两个能结合 JN.1/KP.3 及原始刺突蛋白。<br>
  <sub>2024-11 · Nature 2025 · 0 阶（产物） · 改进：产物、代码/框架 · 开环 · 生物、医学 · 证据 ○</sub>
- **BATCHIE**: [A Bayesian active learning platform for scalable combination drug screens](https://doi.org/10.1038/s41467-024-55287-7) · [代码](https://github.com/tansey-lab/batchie)<br>
  贝叶斯主动学习指导了 15 轮前瞻性药物组合筛选，测试约 140 万种实验组合中的 4%，对未见组合反应的预测与实测值的 Pearson 相关系数为 0.91。<br>
  <sub>2023-12 · Nature Communications 2025 · 0 阶（产物） · 改进：产物、世界模型 · 半闭环 · 生物、医学 · 证据 ●（图 3；补充图 3d；图 4e）</sub>
- **Eve**: [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [博客](https://www.manchester.ac.uk/about/news/robot-scientist-eve-could-boost-search-for-new-drugs/)<br>
  以 QSAR 学习驱动的筛选循环在经济性上胜过常规筛选；发现 TNP-470 抑制间日疟原虫 DHFR。<br>
  <sub>2015-03 · J. R. Soc. Interface 2015 · 0 阶（产物） · 改进：产物、世界模型 · 闭环 · 生物、医学 · 证据 ●（图 7；图 8）</sub>

## L4：以判断驱动的科研智能体

- ★ **AI co-scientist**: [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) · [博客](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)<br>
  锦标赛 Elo 与假设质量随测试时算力上升；AML 药物重定位候选经体外实验验证。<br>
  <sub>2025-02 · Nature 2026 · 0 阶（产物） · 改进：产物 · 半闭环 · 生物、医学 · 证据 ●（图 2a；图 2b）</sub>
- **Rubric Rewards**: [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)<br>
  专家在 70% 的目标上更偏好 RL 微调后的 Qwen3-30B-A3B 方案；相对提升 12–22%，可跨领域迁移。<br>
  <sub>2025-12 · ICML 2026 · 1 阶（智能体） · 改进：权重 · 闭环 · CS/ML、医学 · 证据 ●（表 1；图 3）</sub>
