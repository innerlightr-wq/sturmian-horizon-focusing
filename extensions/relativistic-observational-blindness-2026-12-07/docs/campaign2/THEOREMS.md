# Theorem Inventory

Status: **P** proved symbolically/exactly · **E** exact rational arithmetic ·
**N** numerical with stated residuals · **L** formalised in Lean · **A** attributed ·
**C** corollary of an attributed result · **R** refuted.

## Exact realisation (`fpAB.py`, 14/14)

- **A1 (P).** Rosen `−2dudv + ψ²(dx²+dy²)`: `R_uu = −2ψ''/ψ` is the only nonzero Ricci
  component; `R = 0`; **Weyl `= 0`** — conformally flat pure radiation.
- **A1c (P).** With `ψ'' = −(ε/2)fψ`: `R_uu = εf`, so
  `T_μν = (εf/8πG)(du)_μ(du)_ν`.
- **A2 (P).** Brinkmann `H = −(ε/2)f(X²+Y²)` has the same single component `R_uu = εf`.
- **A3 (P).** **Control:** every contraction of curvature on the parallel direction `k`
  vanishes identically. **A3b (P):** the tidal matrix along `ℓ = ∂_u` is
  `−(ε/2)f·I` — nonzero and detectable.
- **A4.** Caustic ≠ singularity: at `ψ → 0`, `A → 0` and `θ` diverges, but `R_uu = εf`
  stays finite and the Brinkmann profile is unaffected.

## Non-isometry (`fpAB.py`)

- **B1a/B1b (P).** The space of covariantly constant fields is exactly `ℝ·∂_v`, verified
  **separately** in the isotropic class and in the fixed-polarization vacuum class (where
  Ricci vanishes and only Weyl is available).
- **B1d (P).** Frame-free closer, isotropic: `R_μν = ρ(u)k_μk_ν` with `ρ = εf`, so `ρ` is
  an invariant scalar function.
- **B1e (P).** Vacuum: `R(θ)ᵀdiag(1,−1)R(θ) = cos2θ·diag(1,−1) + sin2θ·offdiag`, so the
  polarization stabiliser is `{0,π/2}`, acting as `f ↦ ±f`.
- **Residual group (A).** **Holland–Sparling arXiv:2405.12748 Thm 7.** B1 is an
  independent re-derivation; no priority claimed.
- **THEOREM B (C, L).** Palindromic, nonnegative, same-support, distinct ⟹
  **non-isometric**. Six assumptions listed explicitly. Lean:
  `M2.support_forces_unit`, `M2.orbit_singleton`.

## Identical fibres (`fpC.py` 11/11, `fpCd.py` 6/6)

- **C1a (N).** `J_m(a) = a^mL^{2m}/(2m)!` **exactly** for the constant profile (closed
  form `cos(L√(za/2))`); max relative defect `5.1×10⁻⁵`.
- **C1b (N).** `0 ≤ J_m(f) ≤ J_m(a)` by monotonicity — 75 checks, 0 violations.
- **C1c (N).** `|P_f(z)| ≤ cosh(L√(a|z|/2))`, so order `≤ 1/2`; attained by the constant
  profile. **(A: classical Krein-string growth.)**
- **C2 (P, N).** Energy identity `∫|ψ'|² = (z/2)∫f|ψ|²` ⟹ every zero real and positive;
  15 zeros located, `(*)` to `3.2×10⁻⁷`. **(A: classical.)**
- **C3 (A, N).** Hadamard with `deg g ≤ 1/2` ⟹ `g` constant ⟹ genus-zero product, no
  exponential factor. Product over 4000 zeros reproduces direct integration to `10⁻⁵`.
- **THEOREM C (P, L).** `O_R(f) = O_R(g) ⟺ P_f = P_g ⟺ O_W(f) = O_W(g)`. Step 4 — the
  even product determines the multiset — is the new step. Lean: `M2.sq_inj_pos`.
- **C1d (E).** **Exhaustive:** identical set partitions in all 21 (alphabet, length)
  cases, **20182 words**, exact over `ℚ`; 9 cases exhibit genuine collisions.
- **C5 (N).** `O_W(f) = O_W(−f)` **identically** (`0.00×10⁰`) while
  `O_R(f) ≠ O_R(−f)` (`0.4465`): on sign-indefinite classes the vacuum observer is
  **strictly coarser** and Theorem C is **false**.

## Vacuum interior reconstruction (`fpD.py` 14/14)

- **D1 (P).** `θ = (log A)'`; `θ' = −½(θ²+δ²)`; **`δ' = −εf − θδ`**; **`(Aδ)' = −εAf`**;
  `δ = (ε/A)∫_u^L Af ≥ 0`; `δ² = −2θ'−θ²`.
- **THEOREM D (P, N).** The interior area trajectory determines `f` uniquely on a
  caustic-free interval: `f = −(Aδ)'/(εA)` with `δ = +√(−2θ'−θ²)`. Round trip to
  `3.0×10⁻⁵`–`2.7×10⁻⁴` relative on `[0.1L,0.9L]`.
- **D2b (N).** Terminal-null profile: exact `0.00×10⁰` on the null interval — the `(Aδ)'`
  form never divides by `δ`.
- **D2c (N).** **Refinement found by test:** the ill-conditioning occurs wherever `δ → 0`,
  **including interior junctions**, not only at the observation cut.
- **D4a/D4a2 (N).** Two mechanisms quantified: the square root near `δ = 0` (error
  `2.2×10⁻⁴ → 3.6×10⁻²` as the window approaches `L`), and the differentiation stencil
  (factor **1300** at fixed grid between `m=1` and `m=16`).

## Memory (`fpE.py` 9/9)

- **E1 (N, L).** `ΔA = 1 − c₂₂²`. For palindromic witnesses `c₁₁ = c₂₂`, so fixed-cut
  displacement is **also** shared; `det Φ = 1` then shares `c₁₂c₂₁`. Velocity memory
  `c₂₁` **differs** (`4.3×10⁻⁵ → 9.6×10⁻²`). Lean: `M2.palindrome_diag`,
  `M2.offdiag_product`, `M2.palindrome_offdiag_product`.
- **E2 (N).** `bc = d²−1` to `1.0×10⁻¹³`; `ξ = ½log|b/c|` is the asymmetry coordinate,
  differing by `10⁹`–`10¹⁰` times the shared-datum residual. Grows with drive.
  **Not** a physical rapidity.

## Fixed amplitude and rigidity (`fpF.py` 20/20)

- **F1b (P).** `f̃ = f − (2/ε₀)[r'' + 2Qr' + (r')²]`.
- **F1d (P).** **`(ψ''ψ − (ψ')²)' = −(ε₀/2) f' ψ²`** — the two linearized constraint
  weights `ψ⁻²` and `Q'` are proportional **iff `f` is constant**.
- **THEOREM F (P, N, L).** Constant `f₀ > 0`, caustic-free window ⟹ the only interior
  perturbation preserving the full fixed-amplitude transfer matrix **and** the total
  integrated curvature is `r ≡ 0`. Lean: `M2.rigidity_core`.
- **F2d (N).** **One-sided corollary:** total curvature can only **decrease**. 24
  adversarial perturbations, zero violations. Lean: `M2.rigidity_sign`.
- **F3b (N).** Nonconstant base: both constraints solved to `10⁻¹⁸`–`10⁻¹⁹` with 2 and 3
  **free** parameters; `max|f̃−f| = 0.24, 0.31`; `f̃ > 0` throughout.
- **F3g (N).** Single-amplitude: `9.96×10⁻¹³` at `ε₀` versus `7.2×10⁻⁷`, `2.1×10⁻⁶`
  elsewhere.

## Longitudinal scattering (`fpG.py` 6/6)

- **G1 (P).** `v(L)−v(0) = ½[X·X']₀^L − κL/2`.
- **THEOREM G (C).** Equal full transverse transfer ⟹ equal endpoint scattering map,
  longitudinal increment included. **Classified as a direct consequence**, not new.
- **G2a/G2b (N).** Control: the half-shift pair shares `c₂₂` but not the full matrix, and
  its longitudinal increments **do** differ — so G's hypothesis is genuinely stronger.

## Integrated optical identities (`fpH.py` 12/12)

- **H1a (P).** `−log A(0) = ∫_0^L u(R_kk + σ² + ½θ²)du`, exactly.
- **H1c (N).** Isotropic: sharing the endpoint area **and** the first moment forces
  sharing `∫uθ²du`.
- **H2c (N, P).** **In vacuum the weighted split is a TAUTOLOGY**: `θ²+δ² = −2θ'` makes
  the integrand `−uθ'`, which integrates back to `−log A(0)`. So no separation of the
  shear and expansion parts can be engineered for **any** family.
- **H3a (N).** `−log A(0;ε) = (ε²/2)∫u(∫_u^L f)²du + O(ε⁴)`, confirmed by constancy of
  residual/`ε⁴` across a 4× amplitude range; **reproduces** the antecedent's
  `2J₂−J₁² = −2∫uM²du`.

## Hierarchy (`fpI.py` 10/10)

- **I1 (A, C).** `O₀` trivial (VSI); `O₅ ≡ O₆` (Theorem G); `O₇ ≡ O₈ ≡ O₉` (G1/Theorem D);
  `O₄` complete (two-spectra, attributed).
- **I2 (N).** **`O₂` and `O₅` are INCOMPARABLE**, with witnesses on both sides: the
  half-shift pair (same `O₂`, different `O₅`, ratio `1.3×10¹²`) and the fixed-amplitude
  family (same `O₅`, different `O₂`). **The hierarchy is not a total order.**

## Lean (`lean/BoundaryBlindness.lean`, core only, no Mathlib, 0 `sorry`)

| theorem | content |
|---|---|
| `tau_det`, `tau_involutive`, `tau_offdiag`, `tau_antihom` | the reflection involution; it **fixes** off-diagonals; anti-homomorphism unconditionally |
| `exchange` | `(QP)₂₂ − (PQ)₂₂ = P₁₂Q₂₁ − P₂₁Q₁₂` |
| `palindrome_diag`, `offdiag_product`, `palindrome_offdiag_product` | E1: shared diagonal; `det = 1` ⟹ shared off-diagonal product |
| `rigidity_core`, `rigidity_sign` | Theorem F's heart, and the one-sided corollary |
| `sq_inj_pos` | Theorem C Step 4's recovery step |
| `support_forces_unit`, `orbit_singleton` | Theorem B's support and orbit steps |

**13 theorems; axiom audit inlined so it runs on every compile; no `sorryAx`.**
**Scope:** these are selected elementary algebraic cores. Formalising them does **not**
verify the differential geometry, the entire-function arguments, the quadrature, or the
manuscript.

## Refuted / negative

- **R.** The vacuum observer is **not** strictly coarser than the Ricci observer on
  nonnegative profiles (antecedent D3b) — identical fibres, now proved as Theorem C.
- **R.** The vacuum weighted optical split carries **no** information beyond `A(0)`
  (H2c), so the separation the brief asked about cannot exist.
- **R.** Degenerate pairs do **not** share complete endpoint Jacobi matrices.
