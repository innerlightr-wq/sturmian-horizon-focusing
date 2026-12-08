# Changelog

All notable changes to this repository.

## [Unreleased] — quantum Bell-readout ambiguity

Additive. No tag, no release and no new Zenodo deposit accompanies this entry; the paper was
deposited separately by the author. `v1.1.0`, `v1.0.0` and both existing extensions are
**unchanged**, and nothing in any of them is retracted.

### Added
- `extensions/quantum-bell-readout-ambiguity-2026-12-08/` — manuscript (26 pages), 12
  verification scripts, Lean file with inline axiom audit, documentation, completed
  verification logs, provenance record and manifest for
  *Exact Pulse-History Identifiability and Bell-Readout Ambiguity in a Two-Qubit Model*
  (**preprint — not peer reviewed**), archived at
  [doi:10.5281/zenodo.24988947](https://doi.org/10.5281/zenodo.24988947).
  The committed `manuscript/main.pdf` is **byte-identical to the deposited file**
  (`sha256 d251e2d2…`, `md5 a317b3fe…`) and was not rebuilt to insert the DOI.
  - **Second and fourth order.** `sum_e e^2 c_e = -49 n_0(w)^2` returns the exchange-pulse
    count; `sum_e e^4 c_e = -2401 n_0(w)^4 - 71148 G(w)` returns in addition a dispersion
    statistic of the exchange positions. Exact and unconditional for arbitrary finite words.
  - **Exact prefix decoder.** The optimized CHSH scores at successive prefixes determine the
    schedule exactly, with a sufficient finite-horizon guarantee `eta < delta_N/4` and a
    gate-calibration tolerance `|eps| < delta_N/(176 p^2 N)`.
  - **No uniform margin.** Along `0^n` the consecutive score differences are nonzero for
    every `n` yet have infimum zero, while the state moves by the fixed
    `sqrt(p(2-p))·|sin(theta_0/2)|` at every step.
  - **Conditional classification.** The complete description of the terminal score's fibre is
    conditional on two stated open hypotheses; only the `<=` direction is unconditional, and
    **both halves of (H-RSF) are open** — an earlier claim to have proved the palindromic
    half is withdrawn in that extension's `docs/CORRECTION_LEDGER.md`.
  - Verification carried over from the campaign workspace: `163/163` assertions in 12 scripts
    across two completed passes with 12/12 byte-identical logs, and 36 Lean theorems with 36
    axiom reports and no `sorryAx`.
- `CITATION.cff` — the new paper added as a `references:` entry. The repository-wide citation
  identity, version and identifiers are **unchanged**; per-paper metadata lives in the
  extension's own `CITATION.cff`.
- `README.md` — an extension section, licence-table paths and citation guidance for the above.
- `.gitignore` — `.venv/`, since the extension's documented reproduction recipe creates a
  virtual environment at its root.

## [v1.1.0] — 2026-12-07 — relativistic observational ambiguity

Additive minor release. `v1.0.0` and the `horizon-observational-blindness-2026-12-06`
extension are **unchanged**, and nothing in either is retracted.

### Added
- `extensions/relativistic-observational-blindness-2026-12-07/` — manuscript (27 pages),
  three verification campaigns, Lean file, certificates and audit records for
  *Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves: Ricci
  Focusing, Weyl Curvature, and Gravitational Memory*, archived at
  [doi:10.5281/zenodo.24950033](https://doi.org/10.5281/zenodo.24950033).
  - **Exact Einstein realization.** The shortcut Raychaudhuri model is realized twice: as
    conformally flat null radiation (`R_uu = εf`, Weyl `= 0`, all energy conditions iff
    `εf ≥ 0`) and as a Ricci-flat vacuum wave with nonzero Weyl curvature.
  - **Optical compensation theorem.** `f_A=(2,1,1,2)`, `f_B=(1,2,2,1)` on four unit
    intervals share the complete endpoint-area response while
    `[ε⁴]E_A = 5909/70`, `[ε⁴]E_B = 36217/420`, so
    `S_A − S_B = −(E_A−E_B) = +(109/60)ε⁴ + O(ε⁶)` — exact over ℚ. Extended to **smooth**
    non-isometric vacuum sandwich waves by an `L¹`-continuity argument.
  - **Quantitative curvature rigidity.** Exact deficit identity
    `(ε₀/2)∫(f₀−f) = ∫(r')² + k²∫(e^{−2r}−1+2r)/ψ₀²` with both terms nonnegative, needing
    **no** support restriction; the positive constant affine curvature profile uniquely
    maximizes `∫f` on its caustic-free fixed-transfer fibre, with
    `∫(f₀−f) ≥ (2π²/ε₀L²)∫(log(ψ/ψ₀))²`.
  - **Identical observer fibres.** The isotropic Ricci and fixed-polarization vacuum
    endpoint observers induce the same equivalence relation on bounded measurable
    nonnegative profiles, so every sharp ambiguity modulus of `v1.0.0` transfers to the
    vacuum setting. Exhaustively confirmed on 20182 words; it **fails** for
    sign-indefinite profiles, where `O_W(f) = O_W(−f)` identically.
  - **Interior reconstruction.** `f = −(Aδ)'/(εA)` with `δ = +√(−2θ'−θ²)` determines the
    fixed-polarization Weyl profile from the area history on a caustic-free interval
    reaching the terminal cut — a **third-order** functional, with the conditioning
    measured rather than asserted.
  - **Certified non-isometry**, via the residual Brinkmann group attributed to
    Holland–Sparling, plus smooth compactly supported sandwich witnesses.
  - **Observational hierarchy** as a **partial** order: `O₂ ≡ O₄`, and `O₂ ∥ O₅` with
    analytic witnesses on both sides.
  - 269 machine-checked assertions across three campaigns (94 / 102 / 73), reported per
    campaign; two byte-identical runs; clean-extraction tests; 15 Lean theorems, core
    only, 0 `sorry`, axiom-audited for `sorryAx`.

### Changed
- `CITATION.cff` — version `1.1.0`, release date, the new work's version and concept DOIs
  as identifiers, and references for Holland–Sparling,
  Panagiotopoulos–Sparling–Christodoulou and Milson–McNutt–Coley.
- `README.md` — a section for the new extension.

### Corrections recorded in the v1.1.0 manuscript body
Four claims from earlier drafts of the new work are retracted in place: the optical-split
uniqueness conclusion (a non sequitur — equality of a sum does not give equality of the
parts); the completeness of the amplitude-resolved endpoint Jacobi matrix (in fact
`O₂ ≡ O₄`); the implication `O₃ ≤ O₄`; and the assertion that a constant profile's
fixed-transfer fibre is a singleton, which contradicted that manuscript's own Theorem 12.2.
Separately, an earlier draft cited `10.5281/zenodo.24909194` for the `v1.0.0` antecedent;
that record is the author's Boolean solution-space manuscript and the citation is
withdrawn.

### Unchanged
- The repository's original model, `verify.py`, and all `v1.0.0` artefacts.
- `extensions/horizon-observational-blindness-2026-12-06/` in its entirety.
- Licensing: software MIT; manuscript, documentation, figures and author-owned research
  data CC BY 4.0.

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
