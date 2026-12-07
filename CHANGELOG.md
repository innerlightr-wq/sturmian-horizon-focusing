# Changelog

All notable changes to this repository.

## [v1.0.0] — 2026-12-06 — first stable release

First tagged release. The repository previously had **no tags**; `v1.0.0` is the
author's chosen first stable version.

### Added
- `extensions/horizon-observational-blindness-2026-12-06/` — manuscript, proofs,
  verification suites, Lean files, certificates and audit records for
  *Exact Observational Blindness in Horizon Focusing: Transfer-Matrix Symmetry and
  Sharp Limits on Source Reconstruction* (version 1.0, 12 pages).
  - **Exchange criterion**: `psi_{p.s}(0) - psi_{s.p}(0) = P_12 Q_21 - P_21 Q_12`;
    equality iff an off-diagonal determinant vanishes identically in `eps`.
  - **Palindromic-block-word theorem** and the `D(N)` ray lemma, containing the
    reflection and arbitrary-power degeneracy families.
  - **Sharp discrete modulus** `(a-b) h^2 n floor(n^2/16)` for `n = 2m` point pulses,
    with matching extremisers and the corresponding minimax error.
  - **Composite-length theorem**: every composite `n = dm` admits exact endpoint
    collisions with second-moment gap `2(a-b)h^2 m j k l(m-l)`; `d = 2` recovers the
    sharp even-length constant. Prime-length injectivity is recorded as an **open
    conjecture**, with its computational evidence and the alphabets tested.
  - **Sharp continuous modulus** `(a-b)p(1-p)/(4[b+(a-b)p])`, sharp by the bathtub
    principle, `= (a-b)/(8(a+b))` at `p = 1/2`.
  - **Geometric-mean deficit** `F_max - F(fbar) = (fbar-sqrt(ab))^2/(4(a-b)fbar)`,
    establishing the optimiser without differentiation;
    `F_max = (1/4) tanh((1/4) ln(a/b))`.
  - **Reconstruction** of pulse count, spacing and ordered masses from
    `(psi(0;.), psi'(0;.))`, and **two-window recovery** from two area responses
    across a known stress-free offset.
  - **Embedding obstruction**: endpoint equality is not compositional; full transfer
    equality is.
  - Lean 4 files `HalfShift.lean` (12 theorems) and `SharpAmbiguity.lean`
    (16 theorems), no imports, 0 `sorry`, axiom profiles printed.
  - **164 assertions across three verification campaigns, 0 failures**, deterministic.
- `CHANGELOG.md` (this file).

### Unchanged
- The September–November 2026 first-order results, `predict.py`, `verify.py`,
  `figure.py`, `model.py`, `words.py`, `predictions.csv`, `comparison.csv`,
  `figure.png` and `run.log`. The 65/65 baseline is reproduced and untouched.

### Scope
No new result of gravitational physics, no derivation of Einstein's equations, no
contradiction of Jacobson's thermodynamic argument, no universal hierarchy in which
geometry is slower than matter, no equality of spacetime geometries, and no claim of
experimental detectability. The transfer-matrix, rearrangement and inverse-spectral
machinery is classical and is attributed as such.
