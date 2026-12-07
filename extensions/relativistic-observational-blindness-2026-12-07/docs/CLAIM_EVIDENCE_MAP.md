# Claim → Evidence Map (release audit)

New and corrected claims only; the unchanged claims of the previous round are mapped in
`~/scratch/relativistic-observational-blindness-final-2026-12-07/docs/CLAIM_EVIDENCE_MAP.md`.

**A** analytical proof · **S** symbolic · **E** exact rational · **N** numerical ·
**L** Lean · **C** attributed

| # | claim | assertion | script | type |
|---|---|---|---|---|
| 1 | `f_A=(2,1,1,2)`, `f_B=(1,2,2,1)` are half-shifts sharing total curvature and first moment | A0a | `ckA` | E |
| 2 | `det Φ = 1` exactly as a power series | A1a | `ckA` | E |
| 3 | endpoint data agree through order `ε⁷` | A1 | `ckA` | E |
| 4 | `ψ'_A(0)−ψ'_B(0) = −(3/2)ε²` | A2 | `ckA` | E |
| 5 | same, by the Volterra/by-parts route | A2b | `ckA` | E |
| 6 | `[ε⁴]E_A = 5909/70` | A3a | `ckA` | E |
| 7 | `[ε⁴]E_B = 36217/420` | A3b | `ckA` | E |
| 8 | `E_A − E_B = −109/60` | A3c | `ckA` | E |
| 9 | **optical compensation theorem** | A4 | `ckA` | A, E |
| 10 | the earlier uniqueness conclusion is a non-sequitur, retracted | A4b | `ckA` | — |
| 11 | `O₄ ≥ O₂` (determinant) | B1a | `ckBC` | A |
| 12 | `O₂ ≥ O₄` (Theorem 4.2) | B1b | `ckBC` | A |
| 13 | **`O₂ ≡ O₄`**; "`O₄` complete" retracted | B1c | `ckBC` | A |
| 14 | `O₃ ≤ O₄` is **false**, removed | B2a | `ckBC` | A, E |
| 15 | no claim that one derivative resolves every fibre | B2b | `ckBC` | — |
| 16 | incomparability direction 1, analytic | B3a | `ckBC` | A, E |
| 17 | `Q' = −k²ψ₀⁻²` | B3b | `ckBC` | S |
| 18 | `(Q+uQ')/ψ₀⁻² = Qψ₀²−uk²`, derivative `−2k²ψ₀² < 0` | B3c | `ckBC` | S |
| 19 | `f̃ − f₀ = −(2/ε₀)[r''+2Qr'+(r')²]` | B3d | `ckBC` | S |
| 20 | incomparability direction 2, analytic via IFT | B3e | `ckBC` | A |
| 21 | not extended to the full vacuum transfer | B3f | `ckBC` | — |
| 22 | `r(0)=r'(0)=r(L)=r'(L)=0`; **support restriction removed** | C1 | `ckBC` | A |
| 23 | the algebraic substitution step | C2a | `ckBC` | A |
| 24 | `e^{−x}−1+x ≥ 0`, equality only at `0` | C2b | `ckBC` | S |
| 25 | **constant profile uniquely maximizes `∫f`** | C2c | `ckBC` | A, L |
| 26 | Poincaré constant `π²/L²`, attained | C3a | `ckBC` | S |
| 27 | quantitative inequality | C3b | `ckBC` | A |
| 28 | identity vs inequality kept distinct; constant not claimed optimal | C3c | `ckBC` | — |
| 29 | relation to the antecedent deficit is analogy, not derivation | C4 | `ckBC` | — |
| 30 | `g = ψ''ψ−(ψ')²` strictly monotone where `f' ≠ 0` | D1a | `ckDH` | N (S via criterion) |
| 31 | `2×2` differential invertible, `det = −1.11×10⁻³` | D1b | `ckDH` | N |
| 32 | `(N−2)`-dimensional manifold by the finite-dimensional IFT | D2 | `ckDH` | A |
| 33 | distinct perturbations → distinct profiles | D2b | `ckDH` | A |
| 34 | admissibility preserved for small coefficients | D2c | `ckDH` | A, N |
| 35 | dichotomy with qualified hypotheses; "every nonconstant" removed | D3 | `ckDH` | A |
| 36 | `tr(QP) = tr(PQ)` unconditionally | E1a | `ckDH` | E, L |
| 37 | cyclic exchange ⟹ `c₂₂` equal gives `c₁₁` equal | E1b | `ckDH` | A, L |
| 38 | no claim for arbitrary collisions | E1c | `ckDH` | — |
| 39 | dimensional `ξ` with `ℓ₀` reproduces `c₁₂c₂₁ = d²−1` | E2a | `ckDH` | S |
| 40 | branches and zero-product case handled | E2b | `ckDH` | A |
| 41 | invariant product vs normalization-dependent `ξ`; not a rapidity | E2c | `ckDH` | — |
| 42 | `ΔV = c₂₁X₀ + (c₂₂−1)V₀` | E3 | `ckDH` | S |
| 43 | longitudinal hypothesis list corrected to six items | F | `ckDH` | A |
| 44 | full transverse transfer vs single scalar sector | F2 | `ckDH` | — |
| 45 | vacuum reconstruction uses **three** derivatives of `A` | G1 | `ckDH` | S |
| 46 | `(Aδ)'` avoids *explicit* division only | G2 | `ckDH` | A |
| 47 | hypotheses of Theorem 10.1 enumerated | G3 | `ckDH` | — |
| 48 | sign-indefinite: marked ambiguity vs genuine non-isometry | G4 | `ckDH` | A |
| 49 | Theorem 4.2 extends to **bounded measurable** profiles | H1 | `ckDH` | A |
| 50 | discrete energy identity **with jumps**, exact | H2 | `ckDH` | E |
| 51 | censuses demoted from proof to illustration | H3 | `ckDH` | — |
| 52 | four profile classes kept distinct | H4 | `ckDH` | — |
| 53 | `10.5281/zenodo.24909194` is the **Boolean** paper | J1a | `ckJ` | C (API query) |
| 54 | no Zenodo record located for the antecedent | J1b | `ckJ` | C |
| 55 | antecedent cited by verified GitHub release; no DOI invented | J1c | `ckJ` | C |
| 56 | arXiv:1101.2989 is by **Tourigny** alone | J2 | `ckJ` | C (arXiv record) |
| 57 | HS Thm 7 re-derivation, not an original classification | J3a | `ckJ` | — |
| 58 | HS Thm 8 separate and broader, not subsuming | J3b | `ckJ` | — |
| 59 | non-palindromic existence removed from open problems | J4a | `ckJ` | — |
| 60 | "every assertion machine-checked" removed | J4b | `ckJ` | — |

**Totals:** 60 assertions in this round across 4 scripts; 15 Lean theorems. Every claim in
`FINAL_REPORT.md` appears above.


---

## Final consistency audit (round 3) — 13 further assertions

| # | claim | assertion | script | type |
|---|---|---|---|---|
| 61 | a nontrivial interior `r` with `S(r)=0` preserves the full transfer matrix | K1a | `ckK` | N |
| 62 | **so the fixed-transfer fibre of a constant profile is NOT a singleton** — Thm 8.6(i) as written is false | K1b | `ckK` | N |
| 63 | and its total curvature strictly decreases, matching the deficit identity | K1c | `ckK` | N |
| 64 | corrected statement: the **joint** fibre is `{f₀}` | K1d | `ckK` | A |
| 65 | quadrature reproduces the exact rational limits (reference check) | K2a | `ckK` | N |
| 66 | `C(f_A,η) − C(f_B,η) → −109/60` | K2b | `ckK` | N |
| 67 | separation bounded away from zero, close to the limit | K2c | `ckK` | N |
| 68 | the analytic bound `‖M_{f_η}−M_f‖_∞ ≤ ‖f_η−f‖₁` | K2d | `ckK` | A, N |
| 69 | smooth witnesses are exact palindromes; support exactly `[0,4]` | K3a | `ckK` | N |
| 70 | distinct, certified by differing optical coefficients | K3b | `ckK` | N |
| 71 | endpoint-area equality from the **exact** reflection theorem, not quadrature | K3c | `ckK` | A |
| 72 | hence non-isometric by Cor. 3.3 under the attributed residual group | K3d | `ckK` | A |
| 73 | scope: `−109/60` is the limit only; no positive lower bound at the support boundary | K3e | `ckK` | — |

**Round totals:** 10 + 19 + 23 + 8 + 13 = **73**. Campaign totals: 94 / 102 / 73 = **269**.
