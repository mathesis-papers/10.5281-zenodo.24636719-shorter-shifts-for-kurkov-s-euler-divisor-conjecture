# Euler divisor propagation

Both clauses of Kurkov's Conjecture 2 (OEIS A386381, FORMULA, revision 31, 18 November 2026) already follow from [Young (2001), Theorem 3.3](https://doi.org/10.4064/aa99-3-5), or equivalently from [Carlitz (1954), equations (1.5)–(1.6)](https://doi.org/10.1017/S0027763000018043), together with the classical 2-adic valuation of tangent numbers. Theorem 1, Lemma 3 and Corollary 5 give a self-contained re-derivation and the odd-modulus equivalence. The two clauses are `d | E(k + m*phi(d))` for `d > 2` dividing `E(k)`, and `E(k) | E(k + m*phi(E(k)))` for `k != 3`, both for every nonnegative `m`. At the excluded index `k=3`, divisibility by `E(3)` holds exactly for even `m`. The historical general converse fails at `k=3`, `d=8`, `m=1`.

The new results are Theorem 7, Corollary 8, Theorem 9 and Corollary 10. Theorem 7 strengthens both propagation assertions by replacing `phi(d)` with the Carmichael function `lambda(d)`. Corollary 8 proves `gcd(E(k),d) = gcd(E(k+m*lambda(d)),d)` for odd positive `d` and positive `k`. Theorem 9 exactly classifies positive forward shifts for `2^r`; the least shift has limsup ratio 1 to `log2(r)`. Corollary 10 gives a sufficient shift for mixed even moduli. No least-shift claim is made for odd or mixed moduli.

## Files

- `note.tex`: complete manuscript, proofs and embedded bibliography.
- `metadata.json`: title, authors, licence and problem identity.
- `verify.py`: exact finite calculations using only the Python standard library.
- `verification.json`: expected calculation output, including every finite range.
- `verify-carmichael.py`: exact Carmichael-shift and greatest-common-divisor calculations.
- `verification-carmichael.json`: expected output and ranges for those calculations.
- `verify-two-shifts.py` and `verification-two-shifts.json`: direct divisibility tests of the two-primary shift criterion.

## Build

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex note.tex` twice. The bibliography is embedded; BibTeX is unnecessary. The LaTeX packages are the standard `lmodern`, `amsmath`, `amssymb`, `amsthm`, `booktabs`, `array`, `geometry`, `hyperref` and `xurl` packages. All manuscript inputs are included.

## Exact calculations

Python 3.11 or later suffices:

```sh
python3 verify.py > actual.json
diff -u verification.json actual.json
python3 verify-carmichael.py > actual-carmichael.json
diff -u verification-carmichael.json actual-carmichael.json
python3 verify-two-shifts.py > actual-two-shifts.json
diff -u verification-two-shifts.json actual-two-shifts.json
```

The script constructs Euler numbers from the Entringer triangle, compares an independently implemented differential recurrence, and checks the corrected finite sums, divisibility propagation, powers of two, and exceptional index over the ranges in its JSON output. Finite calculations supplement the written all-index proofs.

The declarations `divisor_propagation` and `particular` prove the two totient-shift assertions. In the same file, `corrected_sum` gives the corrected finite-sum congruence, and `odd_prime_power` proves the forward implication at odd prime powers:

https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerDivisorPropagation.lean

The signed ordinary-Euler identities and tangent/secant divisibility statements are `signed_even`, `signed_odd`, `tangent_power` and `secant_odd`:

https://github.com/the-omega-institute/trureturing/blob/08b9b5837934d0788a827f9a89fc902a6d652e16/D5/S1/Recurrence/Periodic/EulerTwoPrimary.lean

The odd-modulus equivalence, boundary characterization, Carmichael strengthening and greatest-common-divisor periodicity have written proofs in Corollaries 5 and 6, Theorem 7 and Corollary 8. The valuation and least-shift criterion in Section 5, and its mixed-modulus consequence, also have written proofs. Source references and their exact locators appear in the bibliography.

## Licence

Creative Commons Attribution 4.0 International, `cc-by-4.0`.
