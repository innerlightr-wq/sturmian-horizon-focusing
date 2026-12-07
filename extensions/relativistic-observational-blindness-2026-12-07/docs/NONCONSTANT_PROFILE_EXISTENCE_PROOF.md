# Nonconstant-Profile Existence: the Explicit IFT Argument

Script: `code/ckDH.py` (Checkpoint D block). Manuscript: Theorem 8.6 (`thm:dich`) with
its proof of part (ii), §8.

The previous Theorem 8.3 relied on the linear-independence criterion plus
finite-dimensional *numerical* examples. The implicit function theorem argument is now
written out.

## Setup

With `Q = ψ'/ψ` and interior perturbations `r`,

```
S(r) = ∫₀^L ψ⁻²(e^{−2r} − 1) du
T(r) = 2∫₀^L Q r' du + ∫₀^L (r')² du
```

The linearized functionals at `r = 0` have weights proportional to `ψ⁻²` and `Q'`:

```
∂S/∂c_j = −2∫ψ⁻² b_j ,        ∂T/∂c_j = −2∫Q' b_j
```

the second after integrating by parts (`b_j` vanishes at both ends). Retained from the
fixed-amplitude section:

```
(ψ''ψ − (ψ')²)' = −(ε₀/2) f' ψ²                                       (criterion)
```

## D1 — constructing the independent test functions

Write `g := ψ²Q' = ψ''ψ − (ψ')²`, so `∫Q'b = ∫ψ⁻² g b`. The 2×2 minor is

```
4[ (∫ψ⁻²b₁)(∫ψ⁻² g b₂) − (∫ψ⁻²b₂)(∫ψ⁻² g b₁) ]
```

By the criterion, `g' = −(ε₀/2)f'ψ²`, so **on any interval where `f'` has one strict sign,
`g` is strictly monotone**. Choose `b₁, b₂` smooth, nonnegative, with **disjoint supports**
in such an interval, concentrated near `x₁ < x₂`. As the supports shrink,

```
∫ψ⁻² g b_j = g(x_j) ∫ψ⁻² b_j + o( ∫ψ⁻² b_j )
```

so the minor equals

```
4 (∫ψ⁻²b₁)(∫ψ⁻²b₂) [ g(x₂) − g(x₁) ] + o(·)
```

which is **nonzero** for sufficiently concentrated bumps, because `g(x₂) ≠ g(x₁)` by
strict monotonicity.

**Verified numerically for a concrete base** `f = f₀(1 + 0.55 sin πu)`, `f₀ = 2`,
`ε₀ = 0.5`: `g` is strictly monotone on `(0.05, 0.45)` where `f' > 0`, and for bumps at
`0.14` and `0.36` of width `0.055` the determinant is `−1.11×10⁻³ ≠ 0`.

## D2 — the exact local manifold

Adjoin any `N−2` further linearly independent interior directions. Then
`C : ℝ^N → ℝ²`, `C(c) = (S(r_c), T(r_c))`, is `C^∞` with `C(0) = 0` and surjective
differential by D1. The **finite-dimensional** implicit function theorem therefore gives a
`C^∞` zero set of dimension **exactly `N−2`** through the origin.

**Distinct perturbations give distinct profiles.** `f̃` determines
`r'' + 2Qr' + (r')²`, hence `Q̃ = Q + r'`, hence `r` via `r(0) = 0`.

**Admissibility is preserved for small coefficients.** `f̃ → f` and `ψ̃ → ψ` in `C²` as
`c → 0`, and the base has strict margins (`min f = 2.0 > 0`, `min ψ = 0.56 > 0`), so
positivity and the caustic-free condition survive.

Since `N` is arbitrary, this gives families of **arbitrarily large finite dimension**.

**No infinite-dimensional manifold is claimed.** Only the finite-dimensional implicit
function theorem is invoked; a function-space extension is plausible but is not supplied.

## D3 — the dichotomy, with precise hypotheses

> 1. If `f` is the positive constant `f₀`, its caustic-free fixed-transfer fibre contains
>    no other profile at all (quantitative rigidity).
> 2. If `f` is **smooth** and there is an **open interval on which `f'` has a strict sign
>    and `f` has strict admissibility margins**, then for every `N ≥ 3` there is an
>    `(N−2)`-dimensional smooth family through `f` preserving both the complete
>    fixed-amplitude transfer matrix and the total integrated curvature.

**The unqualified phrase "every nonconstant baseline" is removed.** Part (ii) requires a
*suitable smooth* nonconstant baseline in the stated sense.

**Newton iterations illustrate the theorem; they do not establish its existence claim**,
which rests on D1–D2.
