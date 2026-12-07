# Claim → Evidence Map

Every claim made in `REPORT.md`, with the script, assertion ID and evidence type.
Types: **S** = exact symbolic · **E** = exact rational arithmetic · **N** = numerical
with stated residual · **L** = Lean · **A** = attributed to literature.

| # | claim | evidence | where | type |
|---|---|---|---|---|
| 1 | Rosen metric has `R_uu = −2ψ''/ψ` as only Ricci component | A1 | `cpA.py` | S |
| 2 | `R = 0`, `G_uu = R_uu` | A1b, A1c | `cpA.py` | S |
| 3 | Weyl vanishes — conformally flat | A1d | `cpA.py` | S |
| 4 | Source is null radiation `T = (εf/8πG)du⊗du` | A1e | `cpA.py` | S |
| 5 | `k = du` null and covariantly constant; conservation automatic | A2, A2b | `cpA.py` | S |
| 6 | NEC/WEC/SEC/DEC hold **iff** `εf ≥ 0` | A2c | `cpA.py` | S |
| 7 | Brinkmann `H = −(ε/2)f(X²+Y²)`; transformation verified | A3, A3b, A3c | `cpA.py` | S |
| 8 | Vacuum realisation `H = −(ε/2)f(X²−Y²)`, `R_μν = 0`, Weyl ≠ 0 | D1 | `cpCD1.py` | S |
| 9 | All three polynomial invariants vanish, both classes | C, C(vac) | `cpCD1.py` | S |
| 10 | VSI property is classical | C(attrib) | `cpCD1.py` | A |
| 11 | Tidal matrices pure-trace / trace-free | C2, C2b | `cpCD1.py` | S |
| 12 | Contraction on `k` gives zero in both classes | C2c | `cpCD1.py` | S |
| 13 | Vanishing scalars do **not** imply flatness | C2d, C1b | `cpCD1.py`, `cpEG.py` | S |
| 14 | Vacuum Raychaudhuri, shear-driven focusing | D1b–D1d | `cpCD1.py` | S |
| 15 | Parallel fields are exactly `ℝ·∂_v` (two routes) | B2c(1), B2c(2) | `cpB2.py` | S |
| 16 | `k_μdx^μ = −du`, so `u` canonical up to affine | B2d(i) | `cpB2.py` | S |
| 17 | `R_μν = ρ(u)k⊗k` with `ρ = εf` — frame-free | B2d(v) | `cpB2.py` | S |
| 18 | Deviation equation forces `f̃ = α^{−2}f` | B2d(iv) | `cpB2.py` | S |
| 19 | **Theorem B**: non-isometry of palindromic same-support pairs | B2e | `cpB2.py` | S |
| 20 | Vacuum residual group is larger (`f ↦ ±f`); Theorem B survives | B2g(i)–(iv) | `cpB2.py` | S |
| 21 | Karlhede already solves the equivalence problem | — | `PRIOR_ART.md` | A |
| 22 | Smooth sandwich witnesses: compact support, unit peak, nonnegative | B3a | `cpB.py` | N |
| 23 | Distinct: `max|f_A−f_B| = 0.177` | B3b | `cpB.py` | N |
| 24 | Both palindromes to `1.78×10⁻¹⁵` | B3c | `cpB.py` | N |
| 25 | Share `M₀` and first moment; differ in `μ₂` by `2.34×10⁻³` | B3d | `cpB.py` | N |
| 26 | Endpoint equivalence `≤ 7×10⁻¹³` up to `ε = 60` | B3e | `cpB.py` | N |
| 27 | `ψ'(0)` separates, `0.470` at `ε = 60` | B3f | `cpB.py` | N |
| 28 | Normalised `μ₂/(M₀L²)` affine-invariant | B1, B1b | `cpB.py` | N |
| 29 | Compact support ⟹ no positive lower bound; sharp theorem not transferred | B3g, B3h | `cpB.py` | N |
| 30 | Sharp constants unchanged in vacuum (`4,12,32,60,108`) | D3 | `cpD.py` | E |
| 31 | `ψ(0;ε) > 0` for `ε ≤ 0`, nonnegative words | D3c | `cpD.py` | E |
| 32 | Vacuum and Ricci observers have identical fibres | D3b, D3d | `cpD.py` | E |
| 33 | Vacuum response even, degree `2n`, top coeff `(−1)^n(J_n/2^n)²` | D4, D4b | `cpD.py` | E |
| 34 | Composite-length constructions transfer | D4c | `cpD.py` | E |
| 35 | `2J₂−J₁² = −2∫tM(t)²dt`; deficit never positive | D5, D5b | `cpD.py` | E |
| 36 | Degenerate pairs do **not** share full Jacobi matrices | D2b | `cpD.py` | E |
| 37 | `det Φ = 1` | E1a | `cpEG.py` | N |
| 38 | `ΔA = 1 − c₂₂²`; `c₂₂` shared `≤ 2.11×10⁻¹³` | E1b | `cpEG.py` | N |
| 39 | `c₁₁ = c₂₂` per profile; displacement memory shared | E1c | `cpEG.py`, `palindrome_diag` | N, L |
| 40 | `c₂₁` differs, up to `9.64×10⁻²` | E1d | `cpEG.py` | N |
| 41 | `c₁₂c₂₁` shared, `≤ 2.14×10⁻¹³` | E1e | `cpEG.py`, `offdiag_product` | N, L |
| 42 | Complete memory **separates** the pair; no memory-equivalence claim | E1f | `cpEG.py` | N |
| 43 | Fixed-amplitude full transfer degenerate, residual `0.00×10⁰` | E2c, E2h | `cpE.py` | N |
| 44 | Profile moves `0.136` in sup norm, `f̃ > 0` | E2d, E2e, E2h | `cpE.py` | N |
| 45 | `dI/dt ≠ 0` ⟹ infinite-dimensional family | E2f | `cpE.py` | N |
| 46 | Constant-curvature first-order degeneracy, ratio `= ω²` | E2g2, E2g3 | `cpE.py` | N |
| 47 | Separation at other amplitudes (`4.77×10⁻⁶`, `5.71×10⁻⁵`) | E3c | `cpE.py` | N |
| 48 | `−A''/A + (A')²/(2A²) = R_uu`; interior fully reconstructible | G1a, G1b | `cpEG.py` | S |
| 49 | `O₂ ⊊ O₃` strictly, ratio `6.1×10¹¹` | G2a, G2b | `cpFGH.py` | N |
| 50 | Hierarchy terminates at `O₆` | G2c, G2d | `cpFGH.py` | N |
| 51 | Affine-weighted heat flux agrees to `2.50×10⁻¹⁵` | F2 | `cpFGH.py` | N |
| 52 | Separation only at second affine moment | F2b | `cpFGH.py` | N |
| 53 | No claim re Einstein equation, microscopic gravity, quantum gravity | F | `cpFGH.py` | — |
| 54 | Penrose transfer runs one way only | H | `cpFGH.py` | — |
| 55 | Combined blindness: scalars **and** endpoint area | C1 | `cpEG.py` | — |

**Totals:** 94 machine-checked assertions across 8 scripts; 8 Lean theorems.
Every claim in `REPORT.md` appears above. No claim in `REPORT.md` lacks an entry.
