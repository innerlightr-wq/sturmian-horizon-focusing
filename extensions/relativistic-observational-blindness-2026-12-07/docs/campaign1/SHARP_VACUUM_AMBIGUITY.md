# Sharp Vacuum Ambiguity

Scripts: `code/cpD.py` (12/12), `code/cpB.py`.

## The sharp moduli, and their fate in vacuum

From the published work, the sharp ambiguity moduli are:

| class | sharp modulus |
|---|---|
| discrete, `n` cells | `(a−b)h²n⌊n²/16⌋` |
| composite length | `2(a−b)h²mjkℓ(m−ℓ)`, bounded by `2(a−b)h²m⌊d²/4⌋⌊m²/4⌋` |
| continuous, `b ≤ f ≤ a` | `(a−b)p(1−p)/(4[b+(a−b)p])`, `= (a−b)/(8(a+b))` at `p = ½` |
| optimised | `p* = √b/(√a+√b)`, `F(p*) = (√a−√b)/(4(√a+√b))` |
| geometric-mean deficit | `F_max − F(f̄) = (f̄−√(ab))²/(4(a−b)f̄)` |

**Checkpoint D3 result: these are unchanged in vacuum.** Exhaustive `2^n` censuses for
`n = 2..12` with `a = 2, b = 1, h = 1` give the vacuum-area sharp constants
`4, 12, 32, 60, 108` at `n = 2,4,…` — identical to the Ricci endpoint observer. The
reason is D3b/D3c (see `VACUUM_WEYL_BLINDNESS.md`): for nonnegative sources the two
observers have **identical fibres**, because `ψ(0;·)` has no nonpositive root.

## The compact-support scope limitation

**This must be stated and is not finessed.** A smooth **compactly supported** profile
vanishes at the endpoints of `[0,L]`, so it cannot satisfy a strictly positive lower
bound `b ≤ f` with `b > 0`. Verified: `min f_A` on the open window is `0.000×10⁰`.

Therefore the sharp fixed-positive-bound continuous theorem **does not transfer** to the
smooth sandwich class, and is not claimed for it. The brief explicitly warned against
silently transferring it, and that warning is honoured.

What *does* transfer to the sandwich class:

- exact endpoint equivalence at every amplitude (`≤ 7×10⁻¹³` up to `ε = 60`);
- the non-isometry of Theorem B.

A family of smooth sandwich waves can **approach** the sharp normalised constant while
remaining exactly observationally equivalent, but **attainment within the compact-support
class is not claimed**. Approximation and attainment are kept distinct, exactly as in
the published work.

## The invariant form of the modulus

The marked-spacetime analysis (`ISOMETRY_AND_PHYSICAL_INEQUIVALENCE.md`) shows the
normalised second moment `μ₂/(M₀L²)` is invariant under the residual affine group. This
is the form in which a sharp modulus is a statement about spacetimes rather than about
coordinate presentations. For the witness pair:

```
M₀ = 0.296261892565  (both)
μ₂ = 0.0183214591   vs   0.0206603688        difference 2.339×10⁻³
normalised μ₂/(M₀L²) = 0.061842105263  (invariant under α = 1.7 rescaling)
```
