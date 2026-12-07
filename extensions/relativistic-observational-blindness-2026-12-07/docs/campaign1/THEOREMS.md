# Theorem Inventory

Status key: **P** proved symbolically/exactly · **N** established numerically with
stated residuals · **L** formalised in Lean · **A** attributed to the literature ·
**R** refuted (see `FAILED_HYPOTHESES.md`).

## Exact Einstein realisation

- **A1 (P).** Rosen `ds² = −2dudv + ψ²(dx²+dy²)` has `R_uu = −2ψ''/ψ` as its only
  nonzero Ricci component, `R = 0`, `G_uu = R_uu`, **`C_μνρσ = 0`**.
- **A1e (P).** With `ψ'' = −(ε/2)fψ`: `R_uu = εf` and
  `T_μν = (εf/8πG)(du)_μ(du)_ν` — null radiation.
- **A2 (P).** `k = du` is null and covariantly constant; conservation automatic.
- **A2c (P).** NEC, WEC, SEC, DEC all hold **iff `εf ≥ 0`**.
- **A3 (P).** Brinkmann `H = −(ε/2)f(X²+Y²)` gives the same `R_uu`; transformation
  `X = ψx, Y = ψy, V = v + ½ψψ'(x²+y²)` verified.
- **D1 (P).** Vacuum: `H = −(ε/2)f(X²−Y²)` gives `R_μν = 0` with 8 nonzero Weyl
  components.
- **D1d (P).** Vacuum Raychaudhuri `θ' = −½θ² − σ_ijσ^ij` exactly, with
  `σ_ijσ^ij = ½(q₊−q₋)²`.

## Scalar blindness

- **C (P, A).** `R = R_abR^ab = Kretschmann = 0` identically in both classes. The VSI
  property is **attributed**, not claimed.
- **C2 (P).** Parallel-frame tidal matrix: `diag(εf/2, εf/2)` (isotropic, pure trace,
  trace `= R_uu`) and `diag(εf/2, −εf/2)` (vacuum, trace-free).
- **C2c (P).** Contracting on the covariantly constant `k` gives **zero** in both
  classes — the radiation direction is not the focusing congruence.

## Isometry — the publication gate

- **B2c (P).** The space of covariantly constant vector fields is exactly `ℝ·∂_v`.
  Two independent derivations: the curvature kernel (6 equations, each of `W^u, W^X, W^Y`
  separately forced to zero, `W^v` unconstrained) and the full `∇X = 0` system.
- **B2d(i) (P).** `k_μdx^μ = −du`: exact, so `u` is canonical up to `u ↦ αu + β`.
- **B2d(v) (P).** `R_μν = ρ(u) k_μ k_ν` with `ρ = εf`, identically. **Frame-free**: no
  frame, axis or transverse rotation enters.
- **THEOREM B (P).** `f_A, f_B` continuous, nonnegative, not identically zero, support
  exactly `[0,L]`, `f_A` a palindrome, `f_A ≠ f_B` ⟹ the plane waves are **not
  isometric**.
- **B2g (P).** In the vacuum class the residual group is larger
  (`f ↦ ±α^{−2}f(·)`, verified via `R(θ)^T diag(1,−1) R(θ)`); Theorem B still holds by
  nonnegativity. Fails for sign-indefinite classes — stated as a limitation.
- **B1b (N).** `μ₂/(M₀L²)` is invariant under the residual affine group; verified at
  `α = 1.7` to `10⁻⁹`.

## Sharp ambiguity in vacuum

- **D3 (P).** Sharp constants `4, 12, 32, 60, 108` unchanged in vacuum; exhaustive
  `2^n` censuses `n = 2..12`.
- **D3c (P).** `ψ(0;ε) > 0` for all `ε ≤ 0` and all nonnegative point-pulse words
  (1092 words, `n = 1..6`).
- **D3d (P).** For nonnegative sources the vacuum and Ricci endpoint observers have
  **identical fibres**; every sharp modulus transfers verbatim.
- **D4 (P).** Vacuum area response is even in `ε`, degree `2n`, top coefficient
  `(−1)^n(J_n/2^n)²`. 3279 words.
- **D5b (P).** `2J₂ − J₁² = −2∫₀^L t M(t)²dt` with `M(t) = ∫_t^L f` — the vacuum area
  deficit is the integrated square of the optical shear, never positive.
- **B3g (N).** Smooth compactly supported profiles cannot have a strictly positive lower
  bound, so the fixed-positive-bound sharp theorem **does not transfer** to the sandwich
  class.

## Witnesses and memory

- **B3e (N).** Half-shift sandwich pair: endpoint equivalence `≤ 7×10⁻¹³` at
  `ε = 0.5, 2, 8, 25, 60`.
- **B3f (N).** `ψ'(0)` separates them, up to `0.470` at `ε = 60`.
- **E1b–E1e (N, L).** `ΔA = 1 − c₂₂²`; `c₂₂` shared (`≤ 2.11×10⁻¹³`); `c₁₁` shared
  (`≤ 1.06×10⁻¹³`); `c₁₂c₂₁` shared (`≤ 2.14×10⁻¹³`); `c₂₁` differs (up to
  `9.64×10⁻²`).
- **E (N).** Fixed-amplitude full-transfer degeneracy: residual `0.00×10⁰`,
  `max|f̃−f| = 0.136`, `f̃ > 0`.
- **E2g2 (N).** Constant-curvature first-order degeneracy: kernel ratio
  `1.000000000000 = ω²`, spread `2.22×10⁻¹⁶`.

## Hierarchy and thermodynamics

- **G1a (P).** `−A''/A + (A')²/(2A²) = −2ψ''/ψ = R_uu`. The area **history** determines
  the source pointwise.
- **G2a (N).** `O₂ ⊊ O₃` strictly: agreement `1.59×10⁻¹³` versus separation
  `9.64×10⁻²`, ratio `6.1×10¹¹`.
- **F2 (N).** Affine-weighted heat flux agrees: `0.148130946282` both, difference
  `2.50×10⁻¹⁵`. Separation only at the second affine moment (`2.339×10⁻³`).

## Lean (`lean/BoundaryBlindness.lean`, core only, 0 `sorry`, no `sorryAx`)

| theorem | statement |
|---|---|
| `M2.tau_det` | `τ` preserves the determinant |
| `M2.tau_involutive` | `τ∘τ = id` |
| `M2.tau_offdiag` | `τ` **fixes** both off-diagonal entries |
| `M2.tau_antihom` | `τ(MN) = τ(N)τ(M)` — **unconditional**, no det hypothesis |
| `M2.exchange` | `(QP)₂₂ − (PQ)₂₂ = P₁₂Q₂₁ − P₂₁Q₁₂` |
| `M2.palindrome_diag` | `τM = M ⟹ M₁₁ = M₂₂` (E1c) |
| `M2.offdiag_product` | `det = 1` + shared diagonal ⟹ shared off-diagonal product (E1e) |
| `M2.palindrome_offdiag_product` | `τM = M`, `det M = 1` ⟹ `M₁₂M₂₁ = M₁₁² − 1` |

Axiom check: `propext`, `Classical.choice`, `Quot.sound` only — **no `sorryAx`**.

## Refuted

- **D2b (R).** Degenerate pairs do **not** share complete endpoint Jacobi matrices.
- **D3b (R).** The vacuum observer is **not** strictly coarser.
- Over-generalisation to arbitrary block words (prior campaign) — 244/340 fail.
