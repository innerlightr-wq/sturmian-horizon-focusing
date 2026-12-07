# Non-Isometry Audit

Script: `code/fpAB.py` (14/14). Lean: `M2.support_forces_unit`, `M2.orbit_singleton`.

## ATTRIBUTION FIRST: the residual group is ALREADY IN THE LITERATURE

**This document's central technical ingredient is not new, and an earlier draft of this
campaign wrongly presented it as "derived rather than cited".** The correction:

> **Holland & Sparling, *Sachs equations and plane waves II: Isometries and conformal
> isometries*, arXiv:2405.12748 (May 2024), Theorem 7.** Two Brinkmann plane waves
> `G = 2dudv + xᵀp(u)x du² − dxᵀdx` and `Ḡ` are isometric **if and only if** `Ū` is the
> image of `U` under an affine transformation `ū = a(u − u₀)` with `a` a nonzero real
> constant, and there exists a constant `γ ∈ O(n)` with
> ```
> a² γᵀ p̄(ū) γ = p(u) .
> ```
> The isometry is then `x̄ = γx`, `v̄ = v/a`.

That is **exactly** the residual action `f ↦ α^{−2}f((·−β)/α)` together with a constant
rotation, for general `n` and general matrix profiles — more general than the two classes
treated here. Their proof uses the central null geodesic, the standard dilation, and the
fact that `∂_x` is parallel-transported along the central geodesic.

Blau (*Plane Waves and Penrose Limits*, §2.2) states only that a plane wave is
"specified **almost** uniquely by `A_ab(u)`", which is too hedged to carry a non-isometry
claim; but Holland–Sparling Theorem 7 is not hedged, and it settles the matter.

**What follows below is therefore an INDEPENDENT RE-DERIVATION**, specialised to the two
classes used here and carried out symbolically. It is retained because it is
self-contained and machine-checked, and because the two-class split (Ricci route versus
Weyl route) is useful for seeing *why* the vacuum residual group is effectively larger
once the polarization is fixed. **No priority is claimed for it.**

**A second, stronger prior result must also be recorded.** The same paper's **Theorem 8**
proves there is *no Borel measurable function* `f : P → X` into a Polish space such that
`p ≅ p′` iff `f(p) = f(p′)` — i.e. plane-wave isometry admits **no complete Borel
invariant at all**, demonstrated via a family of vacuum spacetimes encoding the Bernoulli
shift, following Panagiotopoulos, Sparling and Christodoulou, *Incompleteness theorems for
observables in general relativity*, Phys. Rev. Lett. **131**, 171402 (2023). That is a
far stronger non-classifiability statement than anything in this campaign, and **the
qualitative claim "plane waves are not classifiable by observables" belongs to them, not
here.** See `PRIOR_ART_FINAL.md` for how the present results differ.

## B1 — uniqueness of the parallel null line, re-derived in BOTH classes

A parallel vector field satisfies `∇X = 0`, hence `R_μνρσ X^σ = 0`. Solving that
symbolically for general `f`:

**Isotropic class** (`H = −(ε/2)f(X²+Y²)`). Six independent kernel equations. Both pair
symmetries contribute: `R_uAuB W^B` forces the two transverse components to vanish and
`R_AuBu W^u` forces the `u` component; **no equation involves `W^v`**. So the kernel is
the line `ℝ·∂_v` wherever `f ≠ 0`. Independently, imposing the full `∇X = 0` on
`X = p∂_u + q∂_v` yields component equations proportional to `p` alone with coefficients
`εfX/2` and `εfY/2`, forcing `p = 0`; the remaining four equations say exactly
`∂_μ q = 0`.

**Fixed-polarization vacuum class** (`H = −(ε/2)f(X²−Y²)`). The **same** conclusion, and
it must be checked separately because Ricci vanishes identically here and only the Weyl
tensor is available. The transverse tidal matrix `−(ε/2)f·diag(1,−1)` has **full rank**
wherever `f ≠ 0`, which is exactly what makes the annihilation argument work. Verified
independently (B1b).

So in both classes the space of covariantly constant fields is exactly `ℝ·∂_v`.

## B1 — the affine parameter is canonical

Lowering, `k_μdx^μ = −du`: the parallel 1-form is **exact**, so its potential `u` is
determined by `k` up to an additive constant, and rescaling `k ↦ αk` sends
`u ↦ αu + β`. The deviation equation then forces `f ↦ α^{−2}f` on profiles.

**Frame-free closer, isotropic class.** The entire Ricci tensor is

```
R_μν  =  ρ(u) k_μ k_ν ,       ρ = εf
```

verified identically. Since `k` is invariant up to scale and Ricci is invariant, `ρ` is an
**invariantly defined scalar function** on the spacetime, and any isometry satisfies

```
ρ_B(αu + β) = α^{−2} ρ_A(u) .
```

No frame, axis or transverse rotation enters. In the **vacuum** class Ricci vanishes so
this route is unavailable; there the trace-free tidal matrix is used, and a constant
transverse rotation acts nontrivially:

```
R(θ)^T diag(1,−1) R(θ) = cos2θ · diag(1,−1) + sin2θ · offdiag
```

so the polarization stabiliser is `{0, π/2}`, acting as `f ↦ ±f`. **The vacuum residual
group is strictly larger.**

## Theorem B — a corollary of the classification, not a new theorem

Given Holland–Sparling Theorem 7 (or the re-derivation above), the following is a short
corollary. It is classified as **a direct consequence of an established classification**;
its value is the explicit witnesses it licenses, not the argument.

> Let `f_A, f_B` be continuous, nonnegative, not identically zero, with support exactly
> `[0,L]`; let `f_A` be a palindrome, `f_A(u) = f_A(L−u)`, and `f_A ≠ f_B`. Then the plane
> waves with profiles `f_A` and `f_B` are **not isometric**.

**Proof.** By B1 any isometry acts on profiles by `f ↦ α^{−2}f((·−β)/α)`, times a sign in
the vacuum class. Support `[0,L]` maps to `[β, β+αL]` or its reflection, so matching
supports forces `|α| = 1`, leaving `β = 0` with `α = 1` (the identity) or `β = L` with
`α = −1` (reflection about `L/2`). The reflection fixes the palindrome `f_A`. So the orbit
of `f_A` is `{f_A}`, or `{f_A, −f_A}` in vacuum, and nonnegativity with `f_A` not
identically zero excludes `−f_A`. Neither contains `f_B`. ∎

The support step is formalised as `M2.support_forces_unit`; the orbit step as
`M2.orbit_singleton`.

## Assumptions, listed explicitly

1. **`f_A, f_B` not identically zero** — otherwise the spacetime is flat and the statement
   is vacuous.
2. **Common fixed nonzero amplitude `ε`** — the profile and amplitude enter only through
   the product `εf`, so this is a normalisation, not a restriction.
3. **Smooth compact support, with support exactly `[0,L]`** — equality of supports is what
   forces `|α| = 1`. This is a *hypothesis*, not a consequence.
4. **The complete spacetime**, extended by zero outside `[0,L]`, not a finite-window
   truncation: the argument uses the support of `f` on all of `ℝ`.
5. **Nonnegativity**, which removes the vacuum sign ambiguity.
6. **Reflection symmetry of `f_A`.**

If *any* of the six is dropped the proof fails: without equal supports `|α|` is free;
without the palindrome the orbit has two elements and could contain `f_B`; without
nonnegativity `−f_A` survives in the vacuum class.

## Attribution summary

| ingredient | status |
|---|---|
| residual Brinkmann isometry group | **Holland–Sparling Thm 7**, arXiv:2405.12748 |
| no complete Borel invariant for plane-wave isometry | **Holland–Sparling Thm 8**, same paper |
| Cartan/Karlhede solution of the vacuum pp-wave equivalence problem | **Milson, McNutt, Coley**, arXiv:1209.5081 (≤ 4th covariant derivative, bound sharp) |
| uniqueness of the parallel null line | classical; re-derived here symbolically |
| Theorem B (palindromic same-support pairs are non-isometric) | corollary of the above |
| the specific observationally-degenerate witnesses | **this campaign** |

**No new solution of the plane-wave equivalence problem is claimed, and no priority is
claimed for the residual group.** The contribution of this campaign is on the
*observational* side: which explicitly specified observables fail to separate which
explicit non-isometric pairs, by how much, and what suffices instead.
