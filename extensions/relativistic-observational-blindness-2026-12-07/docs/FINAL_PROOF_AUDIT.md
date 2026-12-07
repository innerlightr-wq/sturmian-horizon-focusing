# Final Proof Audit

Each principal claim with its logical status and the exact evidence. Types: **A**
analytical proof in the manuscript · **S** symbolic identity check · **E** exact rational
arithmetic · **N** numerical (witness construction / conditioning only) · **L** Lean ·
**C** attributed to the literature.

## Theorem 4.2 — identical fibres

| step | content | type |
|---|---|---|
| 1 | `J_m(a) = a^m L^{2m}/(2m)!` exactly; `0 ≤ J_m(f) ≤ J_m(a)`; order `≤ 1/2` | A, **C** (classical Krein) |
| 2 | energy identity `∫|ψ'|² = (z/2)∫f|ψ|²` ⟹ zeros real positive | A, S, **C** |
| 3 | Hadamard, `deg g ≤ 1/2` ⟹ genus-zero product, no exponential factor | A, **C** |
| 4 | even product determines the multiset — **the new step** | A, L (`sq_inj_pos`) |
| class | extended to **bounded measurable** `0 ≤ f ≤ a` | A |
| discrete | positive roots via energy identity **with jumps** (not a census) | A, E |
| failure | `O_W(f) = O_W(−f)` identically on sign-indefinite profiles | A, S |

**Verdict: sound.** Steps 1–3 attributed; Step 4 is the contribution.

## Theorem 11.1 — optical compensation (NEW)

| step | content | type |
|---|---|---|
| endpoint equality of `f_A=(2,1,1,2)`, `f_B=(1,2,2,1)` | through order `ε⁷` | **E** |
| `det Φ = 1` as a power series | solver check | **E** |
| `[ε⁴]E_A = 5909/70`, `[ε⁴]E_B = 36217/420` | exact rational integration | **E** |
| `E_A − E_B = −109/60` | | **E** |
| `S_A − S_B = −(E_A−E_B)` | from `S+E = −log A(0)` and endpoint equality | A |
| `ψ'_A(0)−ψ'_B(0) = −(3/2)ε²` | **two independent routes** | **E** |

**Verdict: sound.** Numerical integration is not used anywhere in this chain.

## Theorem 8.3 / Corollaries 8.4–8.5 — quantitative rigidity (STRENGTHENED)

| step | content | type |
|---|---|---|
| `r(0)=r'(0)=r(L)=r'(L)=0` from the hypotheses | **removes compact support** | A |
| `Q₀' = −k²ψ₀⁻²` | | S |
| exact deficit identity | `∫r''=0`, by-parts, transfer constraint | A |
| `e^{−x}−1+x ≥ 0`, equality only at `0` | derivative `1−e^{−x}` | A, S |
| constant profile uniquely maximizes `∫f` | | A, L (`rigidity_core`) |
| Poincaré constant `π²/L²` attained by `sin(πu/L)` | | S |
| one-sided version, 24 adversarial perturbations | special case, compact support | N, L (`rigidity_sign`) |

**Verdict: sound.** The identity is exact; the inequality's constant is **not** claimed
optimal.

## Theorem 8.6(ii) — nonconstant existence (NOW PROVED)

| step | content | type |
|---|---|---|
| `g' = −(ε₀/2)f'ψ²` ⟹ `g` strictly monotone where `f' ≠ 0` | | A, S |
| disjointly supported concentrated bumps ⟹ `2×2` minor `≠ 0` | | A |
| minor nonzero for a concrete base | `det = −1.11×10⁻³` | N |
| `(N−2)`-dimensional zero set | finite-dimensional IFT | A |
| distinct members, distinct profiles | via `r(0) = 0` | A |
| admissibility preserved for small `c` | `C²` convergence, strict margins | A, N |

**Verdict: sound**, with hypotheses now qualified ("suitable smooth nonconstant").

## Proposition 12.1 / Theorem 12.2 — corrected hierarchy (CORRECTED)

| step | content | type |
|---|---|---|
| `J_f(0;ε) = diag(P_f(ε), P_f(−ε))` | from the vacuum pair | A |
| `O₄ ≥ O₂` (determinant); `O₂ ≥ O₄` (Theorem 4.2) ⟹ `O₂ ≡ O₄` | | A |
| `O₃ ≤ O₄` **false** | exact half-shift witness | A, **E** |
| `O₁₀` source class, terminal-padding caveat | | A, **C** |
| incomparability, direction 1 | `ψ'` separation at order `ε²` | A, **E** |
| incomparability, direction 2 | ratio `Qψ₀²−uk²`, derivative `−2k²ψ₀² < 0`, IFT | A, S |

**Verdict: sound**, and both directions are now analytic rather than numerical.

## Theorem 10.1 — interior reconstruction

| step | content | type |
|---|---|---|
| optical identities, `(Aδ)' = −εAf` | | S |
| uniqueness on a caustic-free interval | | A |
| **three** derivatives of `A`, not two | | S |
| `(Aδ)'` avoids *explicit* division by `δ` only | | A |
| conditioning: stencil factor 1300; terminal and junction degradation | | N |

**Verdict: sound**, with the derivative count and the stability caveat corrected.

## Proposition 6.1 — memory (EXTENDED + CORRECTED)

| step | content | type |
|---|---|---|
| `tr(QP) = tr(PQ)` unconditionally | extends beyond palindromes | A, E, L |
| `c₁₂c₂₁ = c₁₁c₂₂ − 1` | unimodularity | A, L |
| dimensional `ξ` with `ℓ₀` | | A, S |
| `ΔV = c₂₁X₀ + (c₂₂−1)V₀` | | A, S |

**Verdict: sound** after the dimensional and terminology corrections.

## Proposition 9.1 — longitudinal scattering

Classified as a **direct consequence** of the identity
`v(L)−v(0) = ½[X·X']₀^L − κL/2`. Hypothesis list corrected to six requirements.
**Verdict: sound, not original.**

## Attribution

| item | source |
|---|---|
| residual Brinkmann isometry group | Holland–Sparling arXiv:2405.12748 Thm 7 |
| no complete Borel invariant (separate, broader) | ibid. Thm 8; Panagiotopoulos–Sparling–Christodoulou PRL **131** 171402 |
| Karlhede/Cartan solution of the vacuum pp-wave equivalence problem | Milson–McNutt–Coley arXiv:1209.5081 |
| non-polynomial invariants in VSI spacetimes | Coley–Hervik–Pelavas CQG **26** 055016 |
| Krein-string growth / zeros / factorization; Krein's correspondence | Krein; **Tourigny**, Inverse Problems **27** 085008 |
| Wronskian constraint in plane-wave observables | Flanagan–Grant–Harte–Nichols PRD **101** 104033 |

## Residual risks a referee may raise

1. **Smooth extension of compensation** is not carried out (stated).
2. **Poincaré constant** optimality unknown (stated).
3. **Theorem 10.1's conditioning** is genuinely poor; exact identifiability ≠ stability
   (stated, with measurements).
4. **Theorem 8.6(ii)** rests on an IFT argument whose nondegeneracy is proved in a
   shrinking-support limit; the concrete determinant is numerical (stated).
