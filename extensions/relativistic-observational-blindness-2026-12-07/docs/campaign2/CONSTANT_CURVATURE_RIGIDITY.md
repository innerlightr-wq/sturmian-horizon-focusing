# Constant-Curvature Rigidity

Script: `code/fpF.py` (20/20). Lean: `M2.rigidity_core`, `M2.rigidity_sign`.

This is the sharpest new theorem of the campaign. The antecedent campaign found the
constant-curvature case only as a **numerical solver obstruction** — a Newton iteration
that refused to converge. It is now a theorem, with a one-sided corollary.

## Setup

Fix `ε₀ > 0` and a positive terminal-normalized solution `ψ`. Reduction of order gives
the second solution `q = ψ∫_L^u ψ⁻²`, so the **full fixed-amplitude transfer matrix** is
determined by

```
ψ(0) ,     ψ'(0) ,     ∫_0^L ψ⁻² .
```

Perturb by `ψ̃ = ψ e^r` with `r` supported **strictly inside** `(0,L)`. Then, verified
symbolically:

- `Q̃ = Q + r'` where `Q = ψ'/ψ` (F1a) — the perturbation acts additively on the
  logarithmic derivative;
- `f̃ = f − (2/ε₀)[r'' + 2Qr' + (r')²]` exactly (F1b).

Because `r` is interior, `ψ̃(0) = ψ(0)` and `ψ̃'(0) = ψ'(0)` **automatically**, with no
constraint. And `∫r'' = 0`. So there are exactly **two** scalar constraints:

```
(S)   ∫_0^L ψ⁻² (e^{−2r} − 1) = 0                      preserve the transfer matrix
(T)   ∫f̃ − ∫f = −(2/ε₀)[ 2∫Qr' + ∫(r')² ] = 0          preserve total curvature
```

## When are the constraints independent?

Linearizing at `r = 0`: `d(S) = −2∫ψ⁻²r` and, integrating by parts,
`d(T) = +(4/ε₀)∫Q'r`. So the two linearized weights are **`ψ⁻²` and `Q'`**. They are
proportional on an open region iff `Q' = cψ⁻²`, i.e. iff `ψ''ψ − (ψ')²` is constant.
Differentiating and substituting the field equation:

```
(ψ''ψ − (ψ')²)'  =  ψ'''ψ − ψ'ψ''  =  −(ε₀/2) f' ψ²
```

verified symbolically (F1d). Therefore:

> **The two linearized constraint weights are proportional on an open region if and only
> if `f` is constant there.**

## Theorem F

> Let `f ≡ f₀ > 0` be constant, `k² = ε₀f₀/2`, and let the window be caustic-free
> (`ψ > 0` on `[0,L]`, i.e. `kL < π/2`). Then the **only** interior perturbation
> `ψ̃ = ψe^r` preserving both the complete fixed-amplitude transfer matrix and the total
> integrated curvature is `r ≡ 0`.

**Proof.** For constant `f`, `ψ = cos(k(u−L))` and `Q' = −k²ψ⁻²` exactly (verified to
`6.4×10⁻¹⁵`). Hence

```
∫(Q̃² − Q²) = 2∫Qr' + ∫(r')² = 2k²∫ψ⁻²r + ∫(r')² .
```

Constraint (T) makes the left side vanish. Meanwhile the elementary inequality
`e^{−2r} ≥ 1 − 2r`, valid for **all** real `r`, applied to (S) gives

```
0 = ∫ψ⁻²(e^{−2r} − 1) ≥ −2∫ψ⁻²r      ⟹      ∫ψ⁻²r ≥ 0 .
```

Both terms of `2k²∫ψ⁻²r + ∫(r')² = 0` are therefore nonnegative, forcing `∫(r')² = 0`,
hence `r' ≡ 0`, hence `r` constant, hence `r ≡ 0` by compact support. ∎

The final algebraic step — two nonnegative quantities summing to zero must both vanish —
is formalised in Lean as `M2.rigidity_core`.

## The one-sided corollary

For **any** nontrivial interior `r` preserving the transfer matrix on a constant-curvature
base, the total integrated curvature **strictly decreases**:

```
∫f̃ − ∫f = −(2/ε₀)[ 2k²∫ψ⁻²r + ∫(r')² ]  <  0 .
```

This is stronger and more easily falsified than "nonzero", so it was tested
adversarially: **24** nontrivial interior perturbations were constructed, each solving
(S) *exactly* by scalar Newton, with `max|r|` up to `0.133`. In every case
`∫ψ⁻²r ≥ 0`, `∫(r')² > 0`, and the curvature change was **strictly negative**. Zero
violations.

Formalised as `M2.rigidity_sign`.

## The complementary case: nonconstant bases DO admit families

For a strictly nonconstant base `f = f₀(1 + 0.55 sin πu)` (caustic-free, `min ψ = 0.56`),
both constraints were solved to machine precision with `N−2` coefficients left **free**,
using disjoint bump supports so the constraint functionals are manifestly independent:

| `N` | free params | `|S|` | `|T|` | `Δ∫ψ⁻²` | `Δ∫f` | `max|f̃−f|` | `min f̃` |
|---|---|---|---|---|---|---|---|
| 4 | 2 | `1.2×10⁻¹⁸` | `1.7×10⁻²⁰` | `1.6×10⁻¹⁵` | `4.0×10⁻¹⁵` | `0.240` | `2.000` |
| 5 | 3 | `7.4×10⁻¹⁹` | `4.2×10⁻¹⁸` | `0.00×10⁰` | `1.0×10⁻¹⁴` | `0.312` | `2.000` |

Every member stays **strictly positive**, so the whole family is physically admissible and
satisfies the null energy condition.

**Conditioning note, recorded rather than hidden:** the residual Newton attains depends
strongly on *which* two bump coefficients are solved for, and at larger `N` this
particular compactly-supported bump basis becomes ill conditioned — residuals stall near
`10⁻⁹` instead of `10⁻¹⁹`. Solving on the two *outermost* bumps stalls at `~10⁻⁹` for
every `N` tested. That is a property of the chosen basis, not of the family: **the
dimension claim rests on the symbolic independence F1d, not on these numerics.**

## The dichotomy

> A **constant-curvature** baseline is *rigid* under (full transfer at one amplitude) +
> (total integrated curvature). Every **nonconstant** baseline admits families of
> arbitrarily large finite dimension.

The obstruction is exactly the proportionality of the two linearized weights, which by
F1d happens exactly when `f` is constant. The two halves of the dichotomy are the same
computation read in opposite directions.

## Single-amplitude, and non-isometric

The degeneracy is built at one `ε₀` and is **broken** by varying the amplitude. At the
construction amplitude the agreement is exact *by construction* (`r` vanishes near `u = 0`
so `ψ̃(0) = ψ(0)e^{r(0)} = ψ(0)` identically); with base and perturbed profiles sampled
and interpolated identically, the endpoint area separates elsewhere:

| `ε` | `|A_base(0) − A_pert(0)|` |
|---|---|
| **0.5** (construction) | `9.96×10⁻¹³` |
| 0.2 | `7.22×10⁻⁷` |
| 0.9 | `2.10×10⁻⁶` |

All family members share support exactly `[0,L]`, so by the certified residual isometry
group the only candidate identifications are the identity and the reflection about `L/2`.
Each isometry class therefore contains at most **two** members, and the family contains
infinitely many pairwise **non-isometric** spacetimes.

## Scope

Theorem F needs `f₀ > 0` (so `k² > 0`), a caustic-free window, and `r` of compact support
strictly inside. It says nothing about perturbations that move the endpoint jet. For
`f₀ = 0` the base is flat, `k = 0`, and (T) alone still forces `r ≡ 0` — but for a
different reason, and that case is stated separately rather than absorbed.
