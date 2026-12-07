# Vacuum Interior Reconstruction

Script: `code/fpD.py` (14/14).

## The optical identities

For the fixed-polarization vacuum Brinkmann wave with
`H = −(ε/2)f(u)(X²−Y²)`, the transverse Jacobi factors obey `ψ₊'' = −(ε/2)fψ₊` and
`ψ₋'' = +(ε/2)fψ₋`, with `ψ_±(L) = 1`, `ψ_±'(L) = 0`. With `A = ψ₊ψ₋`,
`q_± = ψ_±'/ψ_±`, `θ = q₊+q₋`, `δ = q₊−q₋`, all verified symbolically for general `f`:

| identity | status |
|---|---|
| `θ = (log A)'` | D1a |
| `θ' = −½(θ² + δ²)` | D1b |
| **`δ' = −εf − θδ`** | D1c — the key shear-evolution identity |
| **`(Aδ)' = −εAf`** | D1d |
| `δ(u) = (ε/A(u)) ∫_u^L A f dt` | from `δ(L) = 0`; `≥ 0` for `ε > 0`, `f ≥ 0` |
| `δ² = −2θ' − θ²` | D1e — the shear magnitude is recoverable from `A` alone |

## Theorem D

> Fix `ε > 0`. Within the fixed-polarization vacuum plane-wave class with `f ≥ 0`
> continuous, the complete interior area trajectory `A` on `[0,L]` determines `f`
> **uniquely** on any caustic-free interval where `A > 0`.

**Proof.** `A` gives `θ = (log A)'` and `θ'`. By D1e, `δ² = −2θ' − θ²`, and by D1d
`δ ≥ 0`, so `δ = +√(−2θ'−θ²)` is determined with **no sign ambiguity**. By D1d again,

```
f(u) = − (A δ)'(u) / (ε A(u)) .
```

Every quantity on the right is a functional of `A`. ∎

Two remarks that matter:

1. Using `(Aδ)'` rather than `δ' + θδ` **avoids dividing by `δ`**, so zeros of `δ` cause
   no breakdown: `Aδ = ε∫_u^L Af` is `C¹` whenever `f` is continuous, even where `δ = 0`.
2. `δ(u) = 0` iff `∫_u^L Af = 0` iff `f` vanishes a.e. on `[u,L]`. So `δ > 0` on `[0,L)`
   unless `f` has a terminal null interval, and there the formula correctly returns `f = 0`.

## Round trip

Reconstruction `f → A → f` on the interior window `[0.1L, 0.9L]`, stencil width
`H = 6.7×10⁻⁴`:

| profile | max abs error | profile scale | relative |
|---|---|---|---|
| smooth bump | `2.22×10⁻⁴` | 2.000 | `1.1×10⁻⁴` |
| asymmetric | `3.70×10⁻⁵` | 1.244 | `3.0×10⁻⁵` |
| two bumps | `3.01×10⁻⁴` | 1.100 | `2.7×10⁻⁴` |

The **terminal-null** profile (`f = 0` on `[0.6,L]`) is the sharp test of remark (1):
`δ ≡ 0` on a whole interval, which would break any formula dividing by `δ`. The `(Aδ)'`
form gives relative error `1.5×10⁻⁴` on the support and returns `max|f_rec| = 0.00×10⁰`
— exactly zero — on the null interval.

## Conditioning: identifiability is not stability

Two distinct amplification mechanisms, both measured rather than asserted.

**(a) Two derivatives of `A`, and an optimal differentiation scale.** Roundoff
contributes `~macheps/H²` and truncation `~H²`, so there is a balance point. **Refining
the integration grid while keeping a narrow stencil makes the result worse**, and
measurably so:

| integration `n` | stencil `m` | effective `H` | max abs error |
|---|---|---|---|
| 6000 | 1 | `1.67×10⁻⁴` | `4.19×10⁻³` |
| 6000 | 4 | `6.67×10⁻⁴` | `2.22×10⁻⁴` |
| **24000** | **1** | `4.17×10⁻⁵` | **`4.88×10⁻¹`** |
| 24000 | 4 | `1.67×10⁻⁴` | `1.58×10⁻²` |
| 24000 | 16 | `6.67×10⁻⁴` | `3.78×10⁻⁴` |

At a *fixed* grid, narrowing the stencil degrades the reconstruction by a factor of
**1300**. This is the classic noise-dominated-differentiation trap and it was initially
walked into; see `FAILED_HYPOTHESES.md`.

Perturbing `A` itself confirms the same mechanism: a relative perturbation of `10⁻⁶`
raises the error from `2.2×10⁻⁴` to `2.4×10²`.

**(b) The square root, which is absent from the Ricci formula.**
`δ = √(−2θ'−θ²)` has infinite derivative in its argument where `δ → 0`. Measured against
the distance from the terminal cut:

| window right endpoint | max abs error |
|---|---|
| 0.900 | `2.22×10⁻⁴` |
| 0.970 | `1.16×10⁻³` |
| 0.995 | `3.38×10⁻²` |
| 0.9995 | `3.61×10⁻²` |

**A refinement found by this test rather than assumed:** mechanism (b) is **not confined
to the observation cut**. For the terminal-null profile the error near the interior
*junction* `u = 0.6` is larger than on the support interior by a factor of order `10³`,
because `δ → 0` there too. So the ill-conditioning occurs wherever the shear vanishes,
including in the interior.

## Comparison with the Ricci model

The isotropic formula is
`R_uu = −A''/A + (A')²/(2A²) = −2ψ''/ψ` — **direct**: two derivatives of `A`, no square
root and no sign choice. The vacuum formula needs the same two derivatives *plus* a square
root whose sign is fixed only by nonnegativity of `f`.

So the two models differ in **conditioning**, not in identifiability. In both: endpoint
blindness persists; interior access removes it, under their respective structural
hypotheses.

## What is NOT claimed

- Reconstruction of arbitrary vacuum spacetime curvature from one scalar area function.
  Theorem D is confined to the fixed-polarization, nonnegative-profile plane-wave class on
  a caustic-free interval.
- If the **polarization rotates**, the transverse problem no longer decouples into two
  scalar equations and the argument fails at its first step.
- For **sign-indefinite** `f` the sign of `δ` is no longer fixed by D1d, so the square root
  acquires a genuine branch ambiguity and uniqueness fails.
- Robust numerical recovery. Exact identifiability and numerical stability are different
  statements, and the gap between them is quantified above.
