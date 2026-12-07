# Reproducibility (release audit)

**Campaign:** `relativistic-observational-blindness-release-audit-2026-12-07`
**Author:** Elias De Jesús (ORCID 0009-0007-0190-9143) · 7 December 2026

## One command

```sh
python3 code/run_all.py
```

Expected final lines:

```
TOTAL assertions: 73   pass 73   fail 0
SUITE: ALL PASS
```

Runtime ≈ 3.2 s — the heavy computations are **exact rational arithmetic on small
polynomials**, not numerics. The runner resolves paths against its own location and was
verified from the extracted root and from `/`.

## Environment

| component | version |
|---|---|
| Python | 3.14 |
| sympy | 1.14.0 |
| Lean | 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) |
| OS | Linux 7.2.5-3-omarchy |

No numpy, no scipy. All quadrature is either exact rational or hand-written.

## Lean

```sh
lean lean/BoundaryBlindness.lean        # compiles clean, exit 0
```

**Core only — no Mathlib, no imports.** 15 theorems, 0 `sorry`, all in the single file
`lean/BoundaryBlindness.lean` — no double counting across files. The axiom audit is part of
the source file and runs on every compile; expected output is that every theorem depends
on at most `propext`, `Classical.choice`, `Quot.sound`, and **none** on `sorryAx`.

New in this round: `trace_cyclic` and `cyclic_diag_transfer`, the algebraic core of the
extension of the memory decomposition beyond palindromes.

**Scope:** these are selected elementary algebraic components. Formalising them does
**not** verify the differential geometry, the entire-function arguments, the quadrature, or
the manuscript.

## Determinism

Two full runs produce **byte-identical** logs for all 5 scripts.

## Clean-extraction test

Extracted to a fresh directory without `.venv`, `__pycache__` or `out/`, then run from the
extracted root and from `/`. Both give 60/60.

## Regression against the earlier campaigns

Both preserved and re-run unchanged:

| campaign | result | manifest |
|---|---|---|
| `relativistic-boundary-observational-blindness-2026-12-07` | 94/94 | verifies |
| `relativistic-observational-blindness-final-2026-12-07` | 102/102 | verifies |
| this release audit | 73/73 | verifies |

Total across all three: **269 assertions**. These are reported per campaign rather than
merged, and are separate from the antecedent repository's own verification.

## Evidence types, kept distinct

Per the brief, the five kinds are not conflated:

1. **Analytical proofs** — in the manuscript text.
2. **Symbolic identity checks** — `sympy`, for every curvature and optical identity.
3. **Exact rational verification** — over ℚ: the compensation coefficients, the
   `ψ'(0)` separation (two routes), the discrete energy identity, the cyclic trace.
4. **Numerical evidence** — only for witness construction and conditioning measurement;
   never to establish an identity.
5. **Lean formalization of selected algebraic components** — 15 theorems.

The optical compensation coefficients and the `−3/2` separation involve **no floating
point at all**.

## Layout

```
code/      ckA.py ckBC.py ckDH.py ckJ.py ckK.py + run_all.py + tensors.py + exact.py
docs/      13 deliverables + REPRODUCIBILITY.md
lean/      BoundaryBlindness.lean  (15 theorems, axiom audit inlined)
manuscript/ main.tex, main.pdf  (27 pages)
out/       per-script logs, SUITE.log, lean.log, latex.log
MANIFEST.sha256
```
