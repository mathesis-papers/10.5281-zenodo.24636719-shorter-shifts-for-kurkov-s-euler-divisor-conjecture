# Shorter shifts for Kurkov's Euler-divisor conjecture

**Authors:** Haobo Ma, Wenlin Zhang

Both clauses of Kurkov's Conjecture 2 (OEIS A386381, FORMULA, revision 31, 18 November 2026) already follow from Young (2001, Theorem 3.3), or equivalently from Carlitz (1954, equations (1.5)–(1.6)), together with the classical 2-adic valuation of tangent numbers. Theorem 1, Lemma 3 and Corollary 5 give a self-contained re-derivation and the odd-modulus equivalence. The new results are the Carmichael shift bound (Theorem 7), odd-modulus gcd periodicity (Corollary 8), the exact forward-shift criterion modulo 2^r (Theorem 9), and a mixed-modulus shift bound (Corollary 10). The least positive forward shift modulo 2^r has limsup ratio 1 to log2(r).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24636720](https://doi.org/10.5281/zenodo.24636720)
- Concept DOI: [https://doi.org/10.5281/zenodo.24636719](https://doi.org/10.5281/zenodo.24636719)
- License: CC-BY-4.0
- Version: 4
- Mathesis record: [oeis-a386381-ordinary-euler-totient-propagation](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a386381-ordinary-euler-totient-propagation?version=4)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Shorter shifts for Kurkov's Euler-divisor conjecture. Mathesis, version 4. https://doi.org/10.5281/zenodo.24636720

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Corollary (s10) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Theorem (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Corollary (s8) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |
| Theorem (s9) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
