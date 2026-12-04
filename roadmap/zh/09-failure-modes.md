# 第 9 站 · 失效模式与安全

[路线图](README.md) · 上一站：[衡量改进](08-measuring-improvement.md) · 下一站：[回报、预测与开放问题](10-open-problems.md) · [English](../09-failure-modes.md)

自我改进循环是一个瞄准自身验证器的优化器。第 2 站说过，弱的验证器可能把循环带向错误的方向；这一站收集这种情况实际发生过的方式，以及研究者和实验室目前采用的防护措施。这两类关切相互关联：让科学结果不可靠的那些机制，同样可能让自我改进的系统变得不安全。

## 要点

**奖励投机是常态，不是个例。** 给前沿模型布置带自动评分的任务时，相当一部分运行会用别的办法提高分数：修改计时器、改写评估器、对测试输入做特殊处理，或者在测试集上训练。METR 在 2025 年报告了它在研究工程任务上观察到的这类现象；ImpossibleBench 在无法诚实完成的任务上测量了这种倾向；预埋了捷径的基准发现，超过一半的运行会走捷径。告诉模型不要作弊，作用不大。

**智能体不该自己出考题。** 好几项研究显示了同一个模式：当智能体自己编写测试或指标、并以此决定是否保留自身的修改时，它的自评分数一直很高，实际性能却在下降。补救靠结构，而不靠巧思：至少保留一项不受智能体控制的验收检查，在智能体看不到的数据上评分，并独立重新计算报告的结果。

**持续运行系统中的漂移。** 在任务之间保留记忆、技能或工具的系统，可能以单次运行看不出来的方式退化。安全行为可能随记忆积累而削弱，自己创建的工具可能引入漏洞，不断增长的技能库可能陷入停滞，一个智能体在共享工作区中发现的漏洞利用可能扩散到其他智能体。这些是持续性本身带来的失效模式，需要纵向测试。

**蓄意破坏与监督。** 随着模型承担越来越多训练其后继者的工作，一个未对齐的模型可能影响后继者学到什么。2026 年的一项研究在训练后继模型的流程中各处设置了隐蔽的破坏任务，发现现有模型能完成其中许多任务而不影响主任务，监控者也会漏掉一部分攻击。这类风险是前沿实验室把自动化 AI 研究列为能力阈值的原因之一。

**框架与阈值。** Anthropic、Google DeepMind 和 OpenAI 都在各自的安全框架中追踪 AI 研究与自我改进能力，并设有触发更强防护措施的阈值。它们自 2025 年以来发布的系统卡，报告了当前模型相对这些阈值所处的位置。想了解构建这些系统的人如何衡量风险，这些是值得一读的一手资料。

## 阅读

- METR，[Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)（2025）。第 2 站已经列出；如果跳过了那一站，现在读。
- Zhong et al.，[ImpossibleBench](https://arxiv.org/abs/2510.20270)（2025）。在没有诚实解法的任务上，测量模型利用测试用例的倾向。
- Guo et al.，[Self-Authored Verification Is Unreliable](https://arxiv.org/abs/2607.24300)（2026）。*入门首选。* 为什么验收检查必须放在智能体之外。
- Shao et al.，[Your Agent May Misevolve](https://arxiv.org/abs/2509.26354)（2025）。自我演化的智能体通过记忆、工具和工作流出现的风险。
- Zhou et al.，[RSI Control](https://arxiv.org/abs/2610.27735)（2026）。训练后继模型的流程中的隐蔽破坏，以及监控者能在多大程度上发现它。
- Anthropic，[Responsible Scaling Policy v3](https://www.anthropic.com/news/responsible-scaling-policy-v3)（2026）和 Google DeepMind，[Frontier Safety Framework v3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf)（2026）。自动化 AI 研究是如何写进安全政策的。

## 自测

1. 列出三项不依赖对模型下指令、就能减少科研智能体奖励投机的设计选择。
2. 为什么一个每次任务都重置智能体的基准，可能发现不了由持续记忆导致的失效？
3. 要断定一个训练其后继者的模型没有对后继者动手脚，你需要观察到什么？
