# Counterexamples to the infinite-zero criterion for cyclotomicity suggested by Ciolan, García-Sánchez, Herrera-Poyatos and Moree

**Authors:** Haobo Ma, Wenlin Zhang

We answer the suggestion after Question 7.9 of Ciolan, García-Sánchez, Herrera-Poyatos and Moree (arXiv:2101.08826v1, Section 7.1, p. 24) negatively by constructing noncyclotomic numerical semigroups with infinitely many zero cyclotomic exponents. For each integer k ≥ 2 coprime to 3, the numerical semigroup ⟨3,4k,5k⟩ is noncyclotomic and its zero exponents have density exactly 1 − 1/k. The construction uses a Hilbert series identity of Ciolan, García-Sánchez and Moree. We prove that the zero indices of the cyclotomic exponents of every integer polynomial with constant term one are eventually periodic. The proof groups the terms in Möbius inversion before applying Evertse’s estimates for linear recurrences.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25582369](https://doi.org/10.5281/zenodo.25582369)
- Concept DOI: [https://doi.org/10.5281/zenodo.25582368](https://doi.org/10.5281/zenodo.25582368)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [ciolan-2021-cyclotomic-exponents-infinite-zeros](https://mathesis-omega-research.apps.chrono-ai.fun/papers/ciolan-2021-cyclotomic-exponents-infinite-zeros?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counterexamples to the infinite-zero criterion for cyclotomicity suggested by Ciolan, García-Sánchez, Herrera-Poyatos and Moree. Mathesis, version 2. https://doi.org/10.5281/zenodo.25582369

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/01851c4782d86d570386db76e7bc4bd5db7d4e39/D5/S3/Arith/NumericalSemigroups/CiolanInfiniteZeros.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/01851c4782d86d570386db76e7bc4bd5db7d4e39/D5/S3/Arith/NumericalSemigroups/CiolanInfiniteZeros.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/01851c4782d86d570386db76e7bc4bd5db7d4e39/D5/S3/Arith/NumericalSemigroups/CiolanInfiniteZeros.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/01851c4782d86d570386db76e7bc4bd5db7d4e39/D5/S3/Arith/NumericalSemigroups/CiolanInfiniteZeros.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
