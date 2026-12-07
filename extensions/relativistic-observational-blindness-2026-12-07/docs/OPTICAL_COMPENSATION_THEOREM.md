# The Optical Compensation Theorem

Script: `code/ckA.py` (10/10, exact over ℚ, runtime 0.04 s).
Manuscript: Theorem 11.1 (`thm:comp`), §11.2.

## The error being corrected

The previous manuscript's Proposition 11.1 proved the correct identity

```
−log A(0) = ½∫₀^L u δ² du + ½∫₀^L u θ² du                    (the SUM)
```

and then concluded that two endpoint-equivalent profiles **cannot** have differing
individual shear and expansion contributions, calling the split a "tautology carrying no
information."

**That conclusion is a non-sequitur and is withdrawn.** The identity constrains the
*sum*. Equality of a sum does not give equality of the parts. The identity itself is
correct and is retained.

## Definitions

```
S_f(ε) = ½∫₀^L u δ_f(u;ε)² du          weighted integrated shear
E_f(ε) = ½∫₀^L u θ_f(u;ε)² du          weighted integrated expansion
S_f + E_f = −log A_f(0;ε)              by the integrated Raychaudhuri identity
```

Endpoint equivalence gives equality of `S_f + E_f` only.

## The counterexample

Take `L = 4` and the piecewise-constant profiles on four consecutive unit intervals

```
f_A = (2, 1, 1, 2) ,      f_B = (1, 2, 2, 1) .
```

These are **reflection half-shifts** of one another, so by the reflection theorem of the
antecedent their endpoint data coincide. Verified in exact rational arithmetic: the
coefficients of `ψ(0;ε)` agree **through order ε⁷** (e.g. `[ε²] = 35/6`,
`[ε³] = −34/15`, `[ε⁴] = 1189/2520`), with `det Φ = 1` exactly as a power series. Both
share the total integrated curvature `6` and the first moment `J₁ = 12`.

The tail functions `M_f(u) = ∫_u^L f` are piecewise linear:

```
M_A =  6−2u  on [0,1],   5−u   on [1,3],   8−2u  on [3,4]
M_B =  6−u   on [0,1],   7−2u  on [1,3],   4−u   on [3,4]
```

(continuous, vanishing at `u = 4`; note `M_A` happens to be given by a single formula
`5−u` across `[1,3]`).

## The coefficients

From `δ_f = εM_f + O(ε³)` and `θ_f(u) = (ε²/2)∫_u^L M_f(t)²dt + O(ε⁴)`,

```
E_f = (ε⁴/8) ∫₀^L u G_f(u)² du + O(ε⁶) ,      G_f(u) = ∫_u^L M_f(t)² dt
```

with `G_f` piecewise cubic, so the integrals are exact rationals:

| | value |
|---|---|
| `[ε⁴] E_A` | **`5909/70`** |
| `[ε⁴] E_B` | **`36217/420`** |
| `[ε⁴](E_A − E_B)` | **`−109/60`** |

All three independently verified. Since the endpoint areas agree as formal power series,
`−log A_A = −log A_B`, and `S_f + E_f = −log A_f(0)` forces

```
S_A − S_B = −(E_A − E_B) = +(109/60) ε⁴ + O(ε⁶) .
```

## Theorem

> **Distinct vacuum curvature profiles can produce identical complete endpoint-area
> responses while possessing different weighted integrated shear and expansion
> contributions. Their individual differences compensate exactly.**

## The complementary separation, same pair

The same pair separates the complementary boundary datum at second order:

```
ψ'_A(0;ε) − ψ'_B(0;ε) = −(3/2) ε² + O(ε³)
```

verified by **two independent routes**: (i) the exact ε-power series of the per-interval
transfer matrices `[[cos ωh, sin(ωh)/ω], [−ω sin ωh, cos ωh]]`, `ω² = (ε/2)c`; and
(ii) the Volterra/by-parts route `ψ'(0) = (ε/2)M(0) − (ε²/4)I + O(ε³)` with
`I = M(0)J₁ − ∫M²`, using `M' = −f`. Since the first moments agree, the separation is
`−¼(∫M_B² − ∫M_A²) = −¼ · (154/3 − 136/3) = −¼ · 6 = −3/2`.

This supplies the analytic witness used in the corrected hierarchy.

## Smooth extension (A4) — NOW PROVED

**This is no longer open.** See `SMOOTH_OPTICAL_COMPENSATION.md`: `C(f)` is `L¹`-continuous
on uniformly bounded families, smooth generators `g_η` exist with all derivatives vanishing
at their endpoints and `g_η → g` in `L¹`, the half-shift concatenations have *identically*
equal endpoint areas by the exact transfer-matrix theorem, and
`C(f_{A,η}) − C(f_{B,η}) → −109/60 ≠ 0`. The witnesses are non-isometric by Corollary 3.3.

## Thermodynamic scope (A5)

The same collective area response can conceal different optical contributions to
focusing. That is the whole claim.

**Not claimed:** that these terms are microscopic entropy or thermodynamic entropy
production; or that the exact integrated identity is a finite-window Clausius relation —
it contains `½∫uθ²`, which has no counterpart in the leading-order boost-energy balance.
See `../docs/` and the manuscript §11.4.
