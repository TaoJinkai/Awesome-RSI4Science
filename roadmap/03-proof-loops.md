# Stage 3 · Loops under proof

[Roadmap](README.md) · Previous: [The verifier decides](02-the-verifier.md) · Next: [Discovery by program search](04-program-search.md) · [中文](zh/03-proof-loops.md)

Formal mathematics is the cleanest setting for self-improvement. A proof assistant either accepts a proof or rejects it, at little cost and with no room for persuasion. A prover can therefore generate attempts, keep the ones the checker accepts, retrain on them, and repeat. Most of what we know about order-1 loops that hold up comes from this setting.

## Key ideas

**Expert iteration.** The basic recipe alternates search with learning. The model searches for proofs; the verified proofs become training data; the retrained model searches again, now on harder statements. Polu et al. (2022) ran eight such rounds in Lean and reported steady gains on held-out problems. The recipe has since been scaled from millions of statements (DeepSeek-Prover) to reinforcement learning on autoformalised competition problems (AlphaProof).

**The curriculum problem.** A prover learns only from problems it can almost solve. Too easy and it learns nothing; too hard and it finds no proofs to learn from. Successful systems manage the curriculum: they drop problems already solved, generate easier variants of hard ones, or let a second model propose conjectures at the edge of the prover's ability. Self-play between a conjecturer and a prover (STP) and systems that start from axioms alone (Minimo) push this to its limit, because the problem supply grows with the prover.

**What the checker does not check.** Lean guarantees that a proof proves the formal statement. It does not guarantee that the formal statement means what the informal one meant. Autoformalisation errors, statements weakened by accident, and benchmark problems that leak into training all sit outside the verifier. The strongest recent results, such as Lean-verified solutions to open Erdős problems, rely on people to confirm that the right statement was proved.

**From competitions to open problems.** Until 2025 the field measured progress on competition benchmarks. Since then, provers and proof-search systems have begun to settle questions that were open in the literature. These results are rare and uneven, but they are the first evidence that L1 loops can contribute to mathematics rather than reproduce it.

## Read

- Polu et al., [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) (2022). *Starting point.* Eight rounds of expert iteration with honest reporting of what each round adds.
- Xin et al., [DeepSeek-Prover](https://arxiv.org/abs/2405.14333) (2024). Autoformalise, prove, retrain, four times over: the scaled-up version of the same loop.
- Hubert et al., [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y) (2025). Reinforcement learning on millions of autoformalised problems, plus learning at test time on the target problem.
- Dong and Ma, [STP: Self-play Theorem Prover](https://arxiv.org/abs/2502.00212) (2025). *Starting point.* A conjecturer and a prover train each other, which addresses the curriculum problem directly.
- Poesia et al., [Minimo](https://arxiv.org/abs/2407.00695) (2024). Learning to conjecture and prove from axioms alone. Small in scale, but it isolates the question of where problems come from.
- Tsoukalas et al., [AlphaProof Nexus](https://arxiv.org/abs/2605.22763) (2026). Evolutionary, Lean-verified proof search applied to open problems; read it with stage 4 in mind.

## Check yourself

1. Why does expert iteration stall if the prover is trained only on problems it already solves?
2. A prover reaches 95% on a benchmark. List two things you would check before concluding that it improved, rather than memorised.
3. Lean has verified a proof of an open conjecture. What remains for a mathematician to check?
