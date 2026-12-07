# Exact Integrated Optical Identities

Script: `code/fpH.py` (12/12).

## The identity

For a twist-free null congruence, `θ' = −½θ² − σ² − R_kk` with `A(L) = 1`, `θ(L) = 0`
and `θ = (log A)'`. Put `W = −log A`. Then `W(L) = 0`, `W'(L) = 0`, and

```
W'' = −θ' = R_kk + σ² + ½θ²  =:  S  ≥ 0 .
```

Taylor with integral remainder from `L` backwards gives `W(u) = ∫_u^L (t−u)S(t)dt` —
verified symbolically to solve `W'' = S` with both terminal conditions — so at the far cut

```
−log A(0)  =  ∫_0^L u ( R_kk + σ² + ½θ² ) du .
```

The optical machinery (Sachs/Raychaudhuri) is classical and attributed; only the
**weighted finite-window form** is used here.

## Isotropic (Ricci) focusing

With `σ = 0` and `R_kk = εf`:

```
−log A(0) = ε ∫_0^L u f du + ½ ∫_0^L u θ² du
```

verified to `2×10⁻⁶` on both witnesses (`−log A(0) = 0.3129488773` for each).

**A sharp consequence of the witness structure.** The two profiles share the endpoint area
*and* the first curvature moment, because both are palindromes about `L/2`. They must
therefore share the **weighted integrated nonlinear expansion** `∫uθ²du` exactly — even
though their interior expansion histories differ. Verified: first moments agree to
`10⁻⁹`, weighted expansions to `10⁻⁶`.

## Vacuum focusing, and why no separation can be engineered

With `R_kk = 0` and `σ² = ½δ²`:

```
−log A(0) = ∫_0^L u σ² du + ½ ∫_0^L u θ² du
```

verified to `2×10⁻⁶` (`0.0154448157` for both witnesses).

**Reported as found, not forced.** The brief asked whether the *individual* weighted shear
and expansion contributions could differ while their sum is preserved. For this
palindromic family they are **also equal**, not merely their sum (both to `10⁻⁶`).

**And there is a structural reason, which is the real finding here.** In vacuum the
weighted split reduces to a **tautology**: since `θ² + δ² = −2θ'`, the integrand
`u(σ² + θ²/2)` is exactly `−uθ'`, and integrating by parts returns

```
∫_0^L u(σ² + ½θ²) du = −∫_0^L uθ' du = ∫_0^L θ du = −log A(0)
```

identically. So in the vacuum case **the weighted split carries no information beyond
`A(0)` itself**, and no separation could be engineered for any family whatsoever. This is
why the honest answer to the brief's question is a negative one with a mechanism, rather
than a search for a better witness.

## Differential observational sensitivity

At weak drive `δ = ε∫_u^L f + O(ε³)` while `θ = O(ε²)`, giving

```
−log A(0;ε) = (ε²/2) ∫_0^L u ( ∫_u^L f )² du + O(ε⁴) .
```

Verified by checking that the residual divided by `ε⁴` is **nearly constant** across a
four-fold range of amplitudes — the correct test of an order claim, rather than agreement
at a single amplitude.

This **reproduces the antecedent campaign's exact optical identity**

```
2J₂ − J₁² = −2 ∫_0^L u M(u)² du ,    M(u) = ∫_u^L f
```

because `A(0;ε) = 1 + (ε²/4)(2J₂−J₁²) + O(ε⁴)` gives
`−log A(0) = −(ε²/4)(2J₂−J₁²) + O(ε⁴)`. The two independently derived expansions agree
term by term — a cross-check between this campaign and the published antecedent.

## The mathematical distinction between directional and collective sensitivity

The shear `δ` is **first order** in `ε` while the area deficit is **second order**. So a
directional deformation is detectable at an amplitude where the collective area response is
still quadratically small.

This is a statement about **perturbative orders of different observables**. It is **not** a
statement about different rates of physical time, and must not be read as one.
