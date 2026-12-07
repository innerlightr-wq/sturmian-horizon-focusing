# Fixed-Amplitude, Fixed-Total-Curvature Degeneracy

Script: `code/fpF.py` (20/20). Companion to `CONSTANT_CURVATURE_RIGIDITY.md`, which
treats the obstruction; this document treats the construction.

## The question

The antecedent campaign showed that the complete fixed-amplitude transfer matrix fails to
determine the source. The brief asks a strictly harder question: can that degeneracy
coexist with **fixed total integrated curvature**?

Answer: **yes for every nonconstant base, and no for a constant one.**

## The two constraints

With `ψ̃ = ψe^r` and `r` supported strictly inside `(0,L)`:

```
(S)   ∫_0^L ψ⁻² (e^{−2r} − 1) = 0           preserves the full transfer matrix
(T)   −(2/ε₀)[ 2∫Qr' + ∫(r')² ] = 0          preserves total integrated curvature
```

The endpoint jet needs no constraint: `r` interior gives `ψ̃(0) = ψ(0)`,
`ψ̃'(0) = ψ'(0)` automatically. And `∫r'' = 0`. Both identities verified symbolically
(F1a, F1b), together with the reduction-of-order fact that `ψ(0)`, `ψ'(0)` and
`∫_0^L ψ⁻²` determine the whole fixed-amplitude transfer matrix (F1c).

## Independence of the linearizations — proved, not assumed

The linearized weights are `ψ⁻²` and `Q'`. Proportionality on an open region means
`ψ''ψ − (ψ')²` is constant there, and

```
(ψ''ψ − (ψ')²)' = −(ε₀/2) f' ψ²
```

verified symbolically. **So the weights are proportional exactly where `f' = 0`.** The
brief's instruction "do not infer independence without proving it" is therefore met by a
symbolic identity rather than by a numerical rank test.

## The construction

Base `f = f₀(1 + 0.55 sin πu)` with `f₀ = 2`, `ε₀ = 0.5`; caustic-free, `min ψ = 0.56`.
Perturbation `r = Σ_j c_j b_j` with `b_j` smooth bumps of **disjoint** support tiling
`(0.15, 0.85)`, amplitudes scaled as `w²` so the profile deviation stays of fixed size as
`N` grows. Two coefficients are solved for by damped Newton under continuation (free
parameters ramped from zero in four stages); `N−2` remain free.

| `N` | free | `|S|` | `|T|` | `Δ∫ψ⁻²` | `Δ∫f` | `max|f̃−f|` | `min f̃` |
|---|---|---|---|---|---|---|---|
| 4 | 2 | `1.2×10⁻¹⁸` | `1.7×10⁻²⁰` | `1.6×10⁻¹⁵` | `4.0×10⁻¹⁵` | `0.240` | `2.000` |
| 5 | 3 | `7.4×10⁻¹⁹` | `4.2×10⁻¹⁸` | `0.00×10⁰` | `1.0×10⁻¹⁴` | `0.312` | `2.000` |

So: the complete fixed-amplitude transfer matrix **and** the total integrated curvature are
both preserved to machine precision, while the profile moves by `0.24`–`0.31` in sup norm
against a base ranging over `[2.0, 3.1]` — a deviation of order **10%**. Every member is
strictly positive, so the family satisfies the null energy condition.

## It is genuinely single-amplitude

At the construction amplitude the agreement is exact *by construction*, not numerically:
`r` vanishes near `u = 0`, so `ψ̃(0) = ψ(0)e^{r(0)} = ψ(0)` identically. With base and
perturbed profiles sampled and interpolated **identically** — so the comparison is not
biased by sampling — the endpoint area separates elsewhere:

| `ε` | `|ΔA(0)|` |
|---|---|
| **0.5** (construction) | `9.96×10⁻¹³` |
| 0.2 | `7.22×10⁻⁷` |
| 0.9 | `2.10×10⁻⁶` |

**Not claimed:** that equality of transfer at one amplitude implies equality at any other.
It does not, and the separation above is the measurement of that.

## Non-isometry

All members share support exactly `[0,L]`, so by the residual isometry group certified in
`NONISOMETRY_AUDIT.md` the only candidate identifications are the identity and the
reflection about `L/2`. Each isometry class therefore contains at most **two** members,
and the family contains infinitely many pairwise **non-isometric** spacetimes.

This uses the certified residual group, **not** merely the observation that the coordinate
profiles differ — which would be the error the brief warns against.

## Consequence for the hierarchy

This family shares the full transfer matrix at one amplitude but differs in the
all-amplitude endpoint area, while the half-shift pair does the opposite. Those two
observers are therefore **incomparable**; see `OBSERVATIONAL_HIERARCHY.md`.
