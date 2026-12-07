# Isometry and Physical Inequivalence

Scripts: `code/cpB.py` (12/12), `code/cpB2.py` (14/14). **This was the publication gate.**

## Three notions, kept apart

1. **Equality of coordinate expressions** — trivial and uninteresting.
2. **Isometry of the unmarked spacetimes** — the hard question, answered below.
3. **Isometry preserving the marking** — the distinguished null geodesic, the two
   observation cross-sections `u = 0` and `u = L`, and the affine normalisation.

The published result is naturally a statement about (3). The gate is whether it also
says something about (2). It does.

## Why the literature is not enough

Blau (*Plane Waves and Penrose Limits*, §2.2) states only that a plane wave is
"specified almost uniquely by `A_ab(u)`" and that "there is very little redundancy in
the description of plane waves in Brinkmann coordinates". That hedge cannot carry a
non-isometry claim. The residual group is therefore **derived here**.

## The derivation

**Step 1 — the parallel null direction is unique up to scale.** Two independent
symbolic routes, for general `f`:

- *Curvature kernel.* Solving `R_μνρσ W^σ = 0` gives 6 independent equations. Both pair
  symmetries contribute: `R_uAuB W^B` forces the two transverse components to vanish and
  `R_AuBu W^u` forces the `u` component; **no equation involves `W^v`**. So the kernel
  is the line `ℝ·∂_v` wherever `f ≠ 0`.
- *Full parallel condition.* Imposing `∇X = 0` on `X = p∂_u + q∂_v` gives component
  equations with coefficients `εf·X/2` and `εf·Y/2` proportional to `p` alone, forcing
  `p = 0` wherever `f ≠ 0`; the remaining four equations then say exactly
  `∂_μ q = 0`.

So the space of covariantly constant fields is exactly `ℝ·∂_v`.

**Step 2 — the affine parameter is canonical.** Lowering, `k_μ dx^μ = −du`: the parallel
1-form is **exact**, so its potential `u` is determined by `k` up to an additive
constant. Rescaling `k ↦ αk` sends `u ↦ αu + β`. That is the whole freedom in `u`.

**Step 3 — the frame-free closing step.** The entire Ricci tensor is

```
R_μν  =  ρ(u) k_μ k_ν ,     ρ = εf
```

verified symbolically (`R_μν − ρ k⊗k = 0` identically). Since `k` is invariant up to
scale by Step 1 and Ricci is invariant, **`ρ` is an invariantly defined scalar function
on the spacetime**, constant on the wavefronts. Hence for any isometry `Φ : M_A → M_B`:

```
u_B ∘ Φ = α u_A + β        and        ρ_B(α u + β) = α^{−2} ρ_A(u)
```

with no choice of frame, no choice of central geodesic, and no transverse rotation
entering. (An earlier version of this argument routed through a parallel frame along the
axis `X = Y = 0`; that version is also verified — `Γ^μ_{uA} = 0` on the axis, and the
parallel-frame tidal matrix is `−(ε/2)f·I` — but the Ricci route is cleaner and is the
one relied on.)

**Step 4 — the deviation equation confirms the scaling.** Under `ũ = αu + β`,
`d²/du² = α² d²/dũ²`, so `f̃ = α^{−2}f` preserves the deviation equation.

## Theorem B

> Let `f_A, f_B` be continuous, nonnegative, not identically zero, with support exactly
> `[0,L]`; suppose `f_A(u) = f_A(L−u)` and `f_A ≠ f_B`. Then the plane waves with
> profiles `f_A` and `f_B` are **not isometric**.

*Proof.* By Steps 1–4 any isometry acts on profiles by
`f ↦ α^{−2} f((· − β)/α)`. Such a map carries support `[0,L]` to
`[β, β + αL]` or its reflection, so matching supports forces `|α| = 1`, and then
`β = 0` (`α = 1`, the identity) or `β = L` (`α = −1`, reflection about `L/2`). The
reflection fixes `f_A` because `f_A` is a palindrome. So the orbit of `f_A` is `{f_A}`,
which does not contain `f_B`. ∎

## The vacuum class: a larger group

Ricci vanishes, so Step 3 is unavailable and the Weyl tensor must be used. The
parallel-frame tidal matrix is `−(ε/2)f·diag(1,−1)`, which is **trace-free**, so a
constant transverse rotation acts nontrivially. Verified symbolically:

```
R(θ)^T diag(1,−1) R(θ)  =  cos2θ · diag(1,−1) + sin2θ · offdiag
```

so the stabiliser of the polarisation is `{0, π/2}`, acting as `f ↦ ±f`. The residual
group is therefore `f ↦ ±α^{−2}f((·−β)/α)` and the orbit of a palindrome is
`{f_A, −f_A}`. Since the witnesses are **nonnegative and not identically zero**,
`−f_A ≠ f_B`, and Theorem B still holds.

**Limitation:** for a sign-indefinite profile class the extra sign would *not* be
handled this way.

## The marked formulation

Under `ũ = αu + β` the total integrated curvature scales as `α^{−1}` and the midpoint
second moment as `α^{+1}`, so the **normalised** second moment `μ₂/(M₀L²)` is exactly
invariant. Verified at `α = 1.7`: `M₀` goes `0.296261893 → 0.174271702` (predicted
`0.174271702`) while the normalised `μ₂` is `0.061842105263` before and after. So the
sharp normalised modulus is a statement about marked spacetimes that survives affine
reparameterisation.

## Attribution, and what is not claimed

The equivalence problem for vacuum pp-waves is **already solved** by the Karlhede
algorithm (Milson, McNutt, Coley, arXiv:1209.5081), with Cartan invariants and a sharp
bound of fourth-order covariant derivatives. Theorem B is an explicit elementary
instance of a classification that exists in principle. **No new classification result is
claimed.** Its value is that it is self-contained, checkable in a few lines, and
directly tied to the witnesses.
