# Stage 3 · Loops under proof

[Roadmap](README.md) · [Glossary](glossary.md) · Previous: [The verifier decides](02-the-verifier.md) · Next: [Discovery by program search](04-program-search.md) · [中文](zh/03-proof-loops.md)

Formal mathematics is the cleanest setting for self-improvement. A proof assistant either accepts a proof or rejects it, at little cost and with no room for persuasion. A prover can therefore generate attempts, keep the ones the checker accepts, retrain on them, and repeat. Most of what we know about order-1 loops that hold up comes from this setting.

## Key ideas

**Expert iteration.** The basic recipe alternates search with learning. The model searches for proofs; the verified proofs become training data; the retrained model searches again, now on harder statements. Polu et al. (2022) ran eight such rounds in Lean and reported steady gains on held-out problems. The recipe has since been scaled from millions of statements (DeepSeek-Prover) to reinforcement learning on autoformalised competition problems (AlphaProof).

**The curriculum problem.** A prover learns only from problems it can almost solve. Too easy and it learns nothing; too hard and it finds no proofs to learn from. Successful systems manage the curriculum: they drop problems already solved, generate easier variants of hard ones, or let a second model propose conjectures at the edge of the prover's ability. Self-play between a conjecturer and a prover (STP) and systems that start from axioms alone (Minimo) push this to its limit, because the problem supply grows with the prover.

**What the checker does not check.** Lean guarantees that a proof proves the formal statement. It does not guarantee that the formal statement means what the informal one meant. Autoformalisation errors, statements weakened by accident, and benchmark problems that leak into training all sit outside the verifier. The strongest recent results, such as Lean-verified solutions to open Erdős problems, rely on people to confirm that the right statement was proved.

**From competitions to open problems.** Until 2025 the field measured progress on competition benchmarks. Since then, provers and proof-search systems have begun to settle questions that were open in the literature. These results are rare and uneven, but they are the first evidence that L1 loops can contribute to mathematics rather than reproduce it.

## What Lean checks, and what it does not

Here is a statement and its proof in Lean, using Mathlib, the community's library of formalised mathematics. The statement says that for every natural number n there is a prime at least as large as n, which is one way of saying that there are infinitely many primes.

```lean
theorem primes_unbounded (n : ℕ) : ∃ p, n ≤ p ∧ Nat.Prime p :=
  Nat.exists_infinite_primes n
```

Lean accepts this, and the acceptance is worth a great deal: every step is checked, and nobody needs to read the proof to trust it. Now suppose an autoformalisation model, translating the same sentence, drops the condition that p be prime.

```lean
theorem primes_unbounded' (n : ℕ) : ∃ p, n ≤ p :=
  ⟨n, le_refl n⟩
```

Lean accepts this too. The proof is correct, but the statement is not the one intended, and it is trivial: take p = n. A prover trained on many such statements would get better at proving things nobody asked about, and every check along the way would pass. Real errors are rarely this obvious. A missing hypothesis, a quantifier in the wrong place, or a convention such as Lean's rule that division by zero gives zero can change what a statement means while leaving it plausible. This is why mathematicians still review results on open problems after Lean has accepted the proof, and why a benchmark of formal problems is only as good as its statements.

## Read

For a gentler start, read Quanta Magazine's [Building the Mathematical Library of the Future](https://www.quantamagazine.org/building-the-mathematical-library-of-the-future-20201001/) (2020), on how mathematicians formalise mathematics in Lean, and Google DeepMind's [post on AlphaProof](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) (2024), which describes how a prover trained in Lean solved olympiad problems.

- Polu et al., [Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344) (2022). *Starting point.* Eight rounds of expert iteration with honest reporting of what each round adds.
- Xin et al., [DeepSeek-Prover](https://arxiv.org/abs/2405.14333) (2024). Autoformalise, prove, retrain, four times over: the scaled-up version of the same loop.
- Hubert et al., [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y) (2025). Reinforcement learning on millions of autoformalised problems, plus learning at test time on the target problem.
- Dong and Ma, [STP: Self-play Theorem Prover](https://arxiv.org/abs/2502.00212) (2025). *Starting point.* A conjecturer and a prover train each other, which addresses the curriculum problem directly.
- Poesia et al., [Minimo](https://arxiv.org/abs/2407.00695) (2024). Learning to conjecture and prove from axioms alone. Small in scale, but it isolates the question of where problems come from.
- Tsoukalas et al., [AlphaProof Nexus](https://arxiv.org/abs/2605.22763) (2026). Evolutionary, Lean-verified proof search applied to open problems; read it with stage 4 in mind.

## Check yourself

Try each question before opening the suggested answer.

1. Why does expert iteration stall if the prover is trained only on problems it already solves?

   <details><summary>Suggested answer</summary>

   Proofs of statements the prover already solves teach it little that is new. It becomes more reliable at what it can already do, but the set of statements it can prove stops growing. Progress comes from problems at the edge of its ability, where a few attempts succeed and each success shows a step it could not take before. That is why successful systems drop solved problems, add easier variants of hard ones, or let a second model propose problems of the right difficulty.

   </details>

2. A prover reaches 95% on a benchmark. List two things you would check before concluding that it improved, rather than memorised.

   <details><summary>Suggested answer</summary>

   First, contamination: whether the benchmark problems, their proofs or close variants appeared in the training data, including data generated by the loop itself. Problems published after the training data was collected are the cleanest test. Second, a fair comparison: the starting prover and the final one should be scored on the same problems with the same number of attempts and the same search budget, so that the gain cannot come from trying harder. It is also worth checking that the formal statements are correct, since a misformalised statement can be trivially easy.

   </details>

3. Lean has verified a proof of an open conjecture. What remains for a mathematician to check?

   <details><summary>Suggested answer</summary>

   That the formal statement says what the conjecture says: the definitions, the hypotheses, the range of the quantifiers and conventions such as division by zero. That the library definitions it relies on mean what mathematicians mean by those words. That the proof uses no unfinished steps or extra axioms; Lean can list the axioms a proof depends on. And, beyond correctness, what the proof shows: whether it is new, and whether it explains why the result holds.

   </details>
