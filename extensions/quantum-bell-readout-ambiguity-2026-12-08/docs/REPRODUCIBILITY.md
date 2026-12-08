# Reproducibility

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

## Environment

- Python 3, standard library only (`fractions`, `itertools`, `math`, `cmath`, `random`),
  plus **sympy 1.14.0** (polynomial `gcd`, factorisation, symbolic series) and **mpmath**
  (high-precision evaluation, 30–50 digits).
- **No numpy, no scipy.**
- Lean **4.36.0**, core only — no mathlib, no imports.
- TeX Live 2026 (`pdflatex`).

## Running everything

    cd code  && ../.venv/bin/python run_all.py       # 84 assertions, 6 scripts (~11 min)
    cd lean  && lean BellReadout.lean                # 16 theorems + inlined axiom audit
    cd manuscript && pdflatex main.tex               # three times, for cross-references

## The runner is strict

`run_all.py` fails with a nonzero exit code on **any** of: a missing import or other nonzero
subprocess exit; a script whose assertion count differs from the expected count recorded in
the driver; a missing script; a missing report line; or a total differing from the expected
84. Counts are checked **per script and in total**, so a reduced suite cannot masquerade as a
successful full pass — dropping a script is an error, not a smaller "ALL PASS".

| script | assertions | content |
|---|---|---|
| `ck2.py` | 20 | the fourth-moment identity, three independent routes |
| `ck345.py` | 18 | Bell response coefficients; the prefix decoder; the finite-horizon guarantee |
| `ck5.py` | 12 | the all-exchange instability witness; angle robustness |
| `ck67.py` | 18 | the classification audit |
| `ck7.py` | 7 | the precision audit |
| `ck8.py` | 9 | the attribution audit |
| **total** | **84** | |

## A path caveat that matters

The driver must invoke the interpreter **through** the `.venv` symlink, not through its
resolved target. Resolving it with `os.path.realpath()` changes `sys.prefix` to a root whose
`site-packages` lacks sympy, and the sympy-dependent scripts then fail with
`ModuleNotFoundError` while the others pass — a partial failure that is easy to miss. The
driver carries a comment to this effect. The accompanying `RuntimeWarning` about `sys.prefix`
is cosmetic and must be left alone.

## Determinism

Every script is deterministic. The only randomness is `random.Random` seeded with a fixed
literal (`20261207`, `20261208`), seeded **once**, outside any generator expression. Two full
passes produce byte-identical logs; the comparison is in `out/determinism.txt`.

## Clean-extraction and working-directory checks

Verified that the suite runs (i) from the `code/` directory, (ii) from an unrelated working
directory using absolute paths, and (iii) from a fresh `tar` extraction of the package into a
new location. Results are in `out/extraction_check.txt`.

## What is exact and what is not

Structural results are computed in exact rational arithmetic: Laurent polynomials are `dict`
maps from integer exponents to `fractions.Fraction`, and products, reciprocals, derivatives,
moments, `gcd` and factorisation are all exact. Floating point appears only where the
assertion text says "numerical", "FLOAT", "corroborating", or names a digit count — 3.0, 3.1,
3.2, 3.4, 3.5, 4.5–4.10, 5.1–5.4, 7.2–7.6, 8.2.2. No exact claim rests on one. The
high-precision evaluations use mpmath at 30–50 decimal digits with the thresholds stated in
the assertion notes.

## Required edge cases, all exercised

empty word (2.1.3, 4.4); all-`1` words (2.1.3, and the degenerate `chi = -1` fibre); one and
two exchange pulses (2.1.3, where `C(n,3) = 0`); leading and trailing `1`-runs (2.4.1, 2.4.2,
6A.1, 6D.3); reversal and palindromic cores (2.4.3, 6C.2, 6E.1); `p = 0` (4.7, 3.3 of
Campaign II) and `p = 1` (4.6, 5.3.2); finite-order angle controls (5.4.1, 5.4.2); repeated
factors in the spectral-factor audit (6B.3, and the multiplicity bookkeeping of 6C.2).

## File map

    inputs/INPUT_STATE.txt   read-only record of Campaign I/II state before any change
    code/qlib.py             exact Laurent/matrix machinery and the Verdict harness
    code/ck2.py              Task 2
    code/ck345.py            Tasks 3 and 4
    code/ck5.py              Task 5
    code/ck67.py             Task 6
    code/ck7.py              Task 7
    code/ck8.py              Task 8
    code/certs.py            emits certificates/exact_results.txt
    code/run_all.py          strict driver
    lean/BellReadout.lean    16 theorems, 0 sorryAx, scope stated in the header
    manuscript/main.tex      the paper; main.pdf is the build
    out/                     one log per script, Lean log, LaTeX logs, determinism record
    certificates/            the exact numbers quoted in the documents
    MANIFEST.sha256          generated AFTER the final manuscript build and all final edits
