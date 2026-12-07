# Reproducibility

**Campaign:** `relativistic-observational-blindness-final-2026-12-07`
**Author:** Elias De Jesús (ORCID 0009-0007-0190-9143) · 7 December 2026

## One command

```sh
python3 code/run_all.py
```

Expected final lines:

```
TOTAL assertions: 102   pass 102   fail 0
SUITE: ALL PASS
```

Runtime ≈ 67 s. The runner resolves all paths against its **own** location, so it works
from any working directory — verified from the extracted root and from `/`.

## Environment

| component | version |
|---|---|
| Python | 3.14 |
| sympy | 1.14.0 |
| Lean | 4.36.0 (`x86_64-unknown-linux-gnu`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) |
| OS | Linux 7.2.5-3-omarchy |

`sympy` is the only third-party dependency. **No numpy and no scipy** are available in
this environment, so all quadrature and ODE integration is hand-written pure Python; this
is why the scripts carry their own RK4 and Simpson routines.

## Lean

```sh
lean lean/BoundaryBlindness.lean        # compiles clean, exit 0
```

**Core only — no Mathlib, no imports.** 13 theorems, 0 `sorry`.

**The axiom audit is part of the source file**, so it runs on every compile and cannot be
skipped. This is not decoration: in *this* campaign two theorems (`sq_inj_pos`,
`support_forces_unit`) compiled with exit code 0 while depending on **`sorryAx`**, because
`grind` had failed silently. They were caught only by the audit and then proved explicitly.

Expected output: every theorem depends on at most `propext`, `Classical.choice`,
`Quot.sound` — and **none** on `sorryAx`.

**Scope:** the Lean theorems are selected elementary algebraic cores — the reflection
involution, the `det = 1` consequences, Theorem F's nonnegativity step, Theorem C's
positive-root recovery, Theorem B's support and orbit steps. Formalising them does **not**
verify the differential geometry, the entire-function arguments, the quadrature, or the
manuscript.

## Determinism

Two full runs produce **byte-identical** logs for all 8 earlier scripts and for `fpE`.
Where a script prints a sympy *set*, the printed form is sorted, because a log that is not
byte-reproducible cannot serve as a certificate. (A set-ordering nondeterminism of exactly
this kind was found and fixed in the antecedent campaign.)

## Clean-extraction test

The repository is extracted to a fresh directory **without** `.venv`, `__pycache__` or
`out/`, and the suite run twice — once from the extracted root, once from `/`. Both give
102/102. This test exists because in an earlier campaign a runner referenced
`code/<name>.py` while sitting *beside* the scripts, silently exited, and the bug was
caught only by exactly this test.

## Adversarial controls

| control | assertion | purpose |
|---|---|---|
| contraction on the parallel direction `k` gives **zero** | A3 | catches the wrong-congruence trap |
| caustic vs curvature singularity | A4 | prevents reading `ψ → 0` as a singularity |
| energy identity checked *at the located zeros* | C2b | confirms the mechanism, not just the conclusion |
| genus-zero product vs direct integration | C3a | confirms no exponential factor |
| `O_W(f)` vs `O_W(−f)` | C5b | exhibits the exact failure mode of Theorem C |
| terminal-null profile | D2b | the formula must not divide by `δ` |
| stencil sweep at fixed grid | D4a2 | separates solver artefact from mathematics |
| perturbing `A` | D4b | identifiability vs stability |
| `det Φ = 1` | E1a | validates the Jacobi solver |
| 24 adversarial perturbations with the predicted **sign** | F2c, F2d | a one-sided claim is easier to falsify than "nonzero" |
| amplitude sweep of the fixed-amplitude family | F3g | the degeneracy must be single-amplitude |
| identical interpolation of base and perturbed profiles | F3g | removes a sampling bias found in a first attempt |
| half-shift pair as a **negative** control for Theorem G | G2a, G2b | confirms G's hypothesis is genuinely stronger |
| residual/`ε⁴` constancy across a 4× range | H3a | the correct test of an order claim |

Every agreement claim is paired with a separation claim orders of magnitude larger, so no
conclusion sits near solver tolerance; the ratios are tabulated in
`docs/DEPENDENCY_AUDIT.md`.

## What is numerical and what is exact

**Numerical agreement is never used to establish an exact identity.** Every exact identity
— A1–A3, B1, the C2 energy identity, D1, F1b, F1d, G1, H1a — is **symbolic** (sympy); the
discrete fibre theorem is **exact rational** (`Fraction` over `ℚ`, 20182 words). Numerics
establish only the existence and distinctness of witnesses, and residual/separation ratios.

## Layout

```
code/      9 checkpoint scripts + run_all.py + tensors.py + exact.py
docs/      17 deliverables + REPRODUCIBILITY.md + ZENODO_METADATA.md
lean/      BoundaryBlindness.lean  (13 theorems, axiom audit inlined)
manuscript/ main.tex, main.pdf
out/       per-script logs, SUITE.log, lean.log
MANIFEST.sha256
```
