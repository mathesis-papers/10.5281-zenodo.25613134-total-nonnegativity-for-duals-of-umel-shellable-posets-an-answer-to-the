# Total nonnegativity for duals of UMEL-shellable posets — An answer to the question of Coron, Ferroni and Li

**Authors:** Haobo Ma, Wenlin Zhang

We answer the first part of Coron, Ferroni and Li’s Question 8.9 (arXiv:2511.13819v2, §8.2, p. 41) affirmatively by representing the dual Whitney matrix of a finite bounded graded UMEL-shellable poset by weighted paths. Monotone descent counts force paths with reversed endpoints to meet, so every minor is nonnegative. A greedy rule detects the positive minors. With a separate variable for each rank and label index, every minor has coefficients in {0,1}. Prefix sums describe the Newton polytope of each nonzero minor. For every positive integer q, each integer point of the q-fold dilation is a sum of q exponent vectors.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25613135](https://doi.org/10.5281/zenodo.25613135)
- Concept DOI: [https://doi.org/10.5281/zenodo.25613134](https://doi.org/10.5281/zenodo.25613134)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [dual-whitney-umel](https://mathesis-omega-research.apps.chrono-ai.fun/papers/dual-whitney-umel?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Total nonnegativity for duals of UMEL-shellable posets — An answer to the question of Coron, Ferroni and Li. Mathesis, version 1. https://doi.org/10.5281/zenodo.25613135

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3a04732b5b9c4585922c4477f266d4da28915f7a/D5/S3/Combinatorics/Poset/UMEL/DualWhitneyTotalNonnegativity.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3a04732b5b9c4585922c4477f266d4da28915f7a/D5/S3/Combinatorics/Poset/UMEL/DualWhitneyTotalNonnegativity.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3a04732b5b9c4585922c4477f266d4da28915f7a/D5/S3/Combinatorics/Poset/UMEL/DualWhitneyTotalNonnegativity.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
