# Erdős Problem #896 — exact U(N) for N <= 18

> **Correction / citation update (2026-12-26).** The values were already in OEIS A399711 (September 2026, 22 terms) (submission c8dvkk). Any novelty wording below is withdrawn; this is an independent confirmation. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


For `A, B` subsets of `{1,...,N}`, `F(A,B)` counts integers `m` with
exactly one representation `m = ab`, `a in A`, `b in B`.
`U(N) = max F(A,B)`.

**Claim (finite, partial).** Exact values:

    N    1 2 3 4 5  6  7  8  9  10 11 12 13 14 15 16 17 18
    U(N) 1 2 4 7 10 13 18 22 29 32 40 46 56 61 66 75 88 93

with maximising pairs `(A,B)` in `verify.py` / the logs.

This is not a new solution of #896: the order of magnitude
`U(N) ~ N^2 / ((log N)^delta (log log N)^{3/2})`,
`delta = 1 - (1+log log 2)/log 2`, is known (upper bound from Ford's
multiplication-table theorem; lower bound by GPT-5.5 Pro prompted by
Chojecki, April 2026 draft "Uniquely Represented Products from Two
Subsets of an Initial Interval", which explicitly does not address exact
finite-N maximizers). The contribution is the exact finite table.

## How exactness is established

- `N <= 12`: brute force over all `2^(2N)` pairs `(A,B)` (`brute.c`;
  16,777,216 pairs for `N = 12`), direct product counting. Independent
  of the MILP.
- `N = 13..18`: MILP optimisation (`milp.py`, HiGHS via scipy, zero
  MIP gap, optimal status; 11–198 s per `N`). Encoding: binary `a_i`,
  `b_j`; `r_ij = a_i b_j` linearised; for each product `m`,
  `c_m = sum_{ij=m} r_ij` and binary `u_m` with `u_m <= c_m` and
  `c_m + M u_m <= 1 + M`, so maximising `sum u_m` counts exactly the
  uniquely represented products. Symmetry breaking `a_1 >= b_1`.
  Exactness for `N >= 13` rests on this encoding and HiGHS optimality;
  the encoding is cross-validated at `N <= 12` against brute force
  (same values, e.g. `U(12) = 46` both ways).
- Witnesses re-verified by direct counting in `verify.py`; negative
  controls: dropping an element of a maximiser lowers `F`, and a
  `U(N)+1` claim is rejected.

## Reproduce

    gcc -O2 -o brute brute.c
    for n in 1 2 3 4 5 6 7 8 9 10 11 12; do nice -n 10 ./brute $n; done
    nice -n 10 python3 verify.py
    nice -n 10 python3 milp.py 13 14 15 16
    nice -n 10 python3 milp.py 17 18

Logs: `brute.log`, `verify.log`, `milp.log`, `milp-17-18.log`.
Requires Python 3 with scipy (HiGHS) for `milp.py` only.

## Novelty check (2026-12-25)

- Erdős Problem a Day #896 page: status Solved (asymptotic), "NOBODY HAS
  SENT US AN ATTEMPT YET"; no submission found in exact searches.
- April 2026 draft manuscript (ulam.ai) proves the order of magnitude
  and states it does not address exact finite-N maximizers; erdosproblems
  .com #896 discussion declares the GPT-5.5 Pro / Chojecki lower bound
  and Ford upper bound. No exact `U(N)` table found there.
- OEIS term search for `1,2,4,7,10,13,18,22,29,32,40,46` and keyword
  searches: no matching sequence found that day.
- Zenodo/DataCite and web searches for a December 2026 claim on #896:
  none found.
- Absence statements mean "none found in searches on 2026-12-25", not a
  priority proof.

## Disclosure

Prepared with AI assistance (Muse Spark 1.3). David Balsa did not
personally check this work; it has not been peer reviewed.
