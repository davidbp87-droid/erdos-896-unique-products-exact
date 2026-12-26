# Submission — Erdős Problem #896 (exact finite values)

> **Correction / citation update (2026-12-26).** The values were already in OEIS A399711 (September 2026, 22 terms) (submission c8dvkk). Any novelty wording below is withdrawn; this is an independent confirmation. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — the asymptotic order of `U(N)` is already
known (Ford upper bound; GPT-5.5 Pro / Chojecki lower bound, April 2026).

Exact `U(N) = max F(A,B)` for `N = 1..18`:
`1, 2, 4, 7, 10, 13, 18, 22, 29, 32, 40, 46, 56, 61, 66, 75, 88, 93`,
with maximising witnesses in `verify.py`.

Exactness: brute force over all subset pairs for `N <= 12`; MILP
(HiGHS, zero gap) for `N = 13..18`, encoding cross-validated against
brute force at `N <= 12`.

## How to check

    gcc -O2 -o brute brute.c && nice -n 10 ./brute 12
    nice -n 10 python3 verify.py
    nice -n 10 python3 milp.py 18

See README.md for encoding, negative controls, logs, and the novelty
check of 2026-12-25 (incl. declaration of the April 2026 asymptotic
manuscript).
