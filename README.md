# Counting Hamiltonian paths avoiding finite pattern lists on ordered graphs of bounded vertex separation. Extending He's solution to Nadler's bounded-jump counting question

**Authors:** Haobo Ma, Wenlin Zhang

We extend Zixuan He's solution (30 November 2026, WRS-P000092-v1, Theorem 1, p. 2) of Nadler's bounded-jump counting question (arXiv:2610.02526v1, §9.2, p. 47) to arbitrary finite lists of forbidden classical patterns by recording each value's successor. For fixed jump bound and list, we count the permutations of length n ≥ 2 in O(n log n) bit operations. More generally, suppose that at every cut in an ordered graph at most a fixed number of earlier vertices have a later neighbor. Given a sequence of reusable slots encoding the edges, we count avoiding oriented Hamiltonian paths in O(n log² n) bit operations, even when an edge spans the entire order.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25609385](https://doi.org/10.5281/zenodo.25609385)
- Concept DOI: [https://doi.org/10.5281/zenodo.25609384](https://doi.org/10.5281/zenodo.25609384)
- License: CC-BY-4.0
- Version: 4
- Mathesis record: [nadler-2026-bounded-jump-finite-state](https://mathesis-omega-research.apps.chrono-ai.fun/papers/nadler-2026-bounded-jump-finite-state?version=4)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counting Hamiltonian paths avoiding finite pattern lists on ordered graphs of bounded vertex separation. Extending He's solution to Nadler's bounded-jump counting question. Mathesis, version 4. https://doi.org/10.5281/zenodo.25609385

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerFiniteState.lean#L695) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerFiniteState.lean#L695) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerFiniteState.lean#L695) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
