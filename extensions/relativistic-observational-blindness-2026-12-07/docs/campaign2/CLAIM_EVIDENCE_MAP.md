# Claim → Evidence Map

Every claim in `REPORT.md` and the manuscript, with its script, assertion ID and evidence
type. **S** symbolic · **E** exact rational · **N** numerical with stated residual ·
**L** Lean · **A** attributed · **C** corollary of an attributed result.

| # | claim | assertion | script | type |
|---|---|---|---|---|
| 1 | Rosen: `R_uu = −2ψ''/ψ` only, `R = 0` | A1 | `fpAB` | S |
| 2 | Weyl `= 0`: conformally flat pure radiation | A1b | `fpAB` | S |
| 3 | `R_uu = εf`, `T = (εf/8πG)du⊗du` | A1c | `fpAB` | S |
| 4 | Brinkmann has the same `R_uu` | A2 | `fpAB` | S |
| 5 | Contraction on `k` vanishes (control) | A3 | `fpAB` | S |
| 6 | Tidal matrix along `ℓ` is `−(ε/2)f·I`, nonzero | A3b | `fpAB` | S |
| 7 | Caustic ≠ curvature singularity | A4 | `fpAB` | S |
| 8 | Parallel fields `= ℝ∂_v`, isotropic class | B1a | `fpAB` | S |
| 9 | Same in fixed-polarization vacuum class | B1b | `fpAB` | S |
| 10 | `k_μdx^μ = −du` exact, `u` canonical up to affine | B1c | `fpAB` | S |
| 11 | `R_μν = ρ k⊗k`, `ρ = εf` (frame-free) | B1d | `fpAB` | S |
| 12 | Vacuum rotation gives `f ↦ ±f` | B1e | `fpAB` | S |
| 13 | **Residual group** | — | — | **A** (Holland–Sparling Thm 7) |
| 14 | **Theorem B**: non-isometry, 6 assumptions | B2 | `fpAB` | C, L |
| 15 | No non-classifiability priority claimed | B3 | `fpAB` | A (HS Thm 8; PSC PRL 131) |
| 16 | `J_m(a) = a^mL^{2m}/(2m)!` exactly | C1a | `fpC` | N |
| 17 | `0 ≤ J_m(f) ≤ J_m(a)` (75 checks) | C1b | `fpC` | N |
| 18 | `|P_f| ≤ cosh(L√(a|z|/2))`, order `≤ 1/2` | C1c | `fpC` | N, A |
| 19 | Energy identity ⟹ zeros real positive | C2a,C2b | `fpC` | S, N, A |
| 20 | Genus-zero product, no exponential factor | C3a | `fpC` | A, N |
| 21 | **Theorem C**: identical fibres | C4 | `fpC` | S, L |
| 22 | Exhaustive discrete fibre equality, 20182 words | C1d | `fpCd` | E |
| 23 | Collisions present in 9 of 21 cases | C1e | `fpCd` | E |
| 24 | `O_W(f) = O_W(−f)` identically; strictly coarser | C5a,C5b | `fpC` | S, N |
| 25 | `θ=(log A)'`, `θ'=−½(θ²+δ²)` | D1a,D1b | `fpD` | S |
| 26 | **`δ' = −εf − θδ`** | D1c | `fpD` | S |
| 27 | **`(Aδ)' = −εAf`**, `δ ≥ 0` | D1d | `fpD` | S |
| 28 | `δ² = −2θ' − θ²` | D1e | `fpD` | S |
| 29 | **Theorem D**: round trip on `[0.1L,0.9L]` | D2a | `fpD` | S, N |
| 30 | Terminal-null returns exactly 0 | D2b | `fpD` | N |
| 31 | Ill-conditioning also at interior junctions | D2c | `fpD` | N |
| 32 | Ricci formula is direct, no square root | D3a | `fpD` | S |
| 33 | Square-root mechanism quantified | D4a | `fpD` | N |
| 34 | Stencil trade-off: factor 1300 | D4a2 | `fpD` | N |
| 35 | Perturbing `A` degrades recovery | D4b | `fpD` | N |
| 36 | `det Φ = 1` | E1a | `fpE` | N |
| 37 | `c₁₁ = c₂₂`; displacement also shared | E1b | `fpE` | N, L |
| 38 | Velocity memory `c₂₁` differs | E1c | `fpE` | N |
| 39 | `bc = d²−1`; `ξ` is the hidden datum | E2a,E2b | `fpE` | N, L |
| 40 | `ξ` asymmetry grows with drive | E2c0 | `fpE` | N |
| 41 | `ξ` is **not** a physical rapidity | E2d | `fpE` | — |
| 42 | `f̃ = f − (2/ε₀)[r''+2Qr'+(r')²]` | F1b | `fpF` | S |
| 43 | Transfer determined by `ψ(0),ψ'(0),∫ψ⁻²` | F1c | `fpF` | A |
| 44 | **`(ψ''ψ−(ψ')²)' = −(ε₀/2)f'ψ²`** | F1d | `fpF` | S |
| 45 | `Q' = −k²ψ⁻²` for constant `f` | F2b | `fpF` | N |
| 46 | **Theorem F**: rigidity, 24 adversarial cases | F2c | `fpF` | S, N, L |
| 47 | **One-sided**: total curvature only decreases | F2d | `fpF` | N, L |
| 48 | Nonconstant family: 2 and 3 free parameters | F3b | `fpF` | N |
| 49 | Conditioning limit of the bump basis recorded | F3b2 | `fpF` | N |
| 50 | Family members strictly positive (NEC) | F3c | `fpF` | N |
| 51 | Family non-isometric via certified group | F3e | `fpF` | C |
| 52 | Single-amplitude: `10⁻¹³` vs `10⁻⁶` | F3g | `fpF` | N |
| 53 | `(X·X')' = |X'|² + XᵀHX` | G1a | `fpG` | S |
| 54 | `v(L)−v(0) = ½[X·X']₀^L − κL/2` | G1b | `fpG` | S |
| 55 | **Theorem G** (classified: direct consequence) | — | `fpG` | C |
| 56 | Control: half-shift pair differs in `v(L)` | G2a,G2b | `fpG` | N |
| 57 | G's limitations enumerated | G3 | `fpG` | — |
| 58 | `−log A(0) = ∫u(R_kk+σ²+½θ²)du` | H1a | `fpH` | S |
| 59 | Isotropic: shared `M₀`+1st moment ⟹ shared `∫uθ²` | H1c | `fpH` | N |
| 60 | Vacuum identity verified | H2a | `fpH` | N |
| 61 | **Vacuum split is a tautology** | H2c | `fpH` | S, N |
| 62 | `−log A(0;ε) = (ε²/2)∫uM²+O(ε⁴)` | H3a | `fpH` | N |
| 63 | Reproduces antecedent `2J₂−J₁² = −2∫uM²` | H3b | `fpH` | — |
| 64 | Order distinction is not a time-rate claim | H3c | `fpH` | — |
| 65 | Clausius flux agrees to `1.3×10⁻¹⁵` | H4a | `fpH` | N |
| 66 | Identity ≠ finite-window Clausius relation | H4b | `fpH` | — |
| 67 | No microscopic-gravity / entanglement claim | H4c | `fpH` | — |
| 68 | `O₀` trivial (VSI) | I1a | `fpI` | A |
| 69 | `O₅ ≡ O₆` by Theorem G | I1c | `fpI` | C |
| 70 | `O₇ ≡ O₈ ≡ O₉` complete | I1d | `fpI` | S |
| 71 | `O₄` complete (two spectra) | I1e | `fpI` | A |
| 72 | **`O₂` ‖ `O₅`: not a total order** | I2a,I2c | `fpI` | N |
| 73 | Every separation has a witness | I3 | `fpI` | N |
| 74 | Narrow framing of the interpretation | I4 | `fpI` | — |

**Totals:** 102 machine-checked assertions across 9 scripts; 13 Lean theorems.
Every claim in `REPORT.md` appears above; no claim in `REPORT.md` lacks an entry.
