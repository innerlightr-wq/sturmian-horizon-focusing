# Gravitational-Memory Decomposition

Script: `code/fpE.py` (9/9). Lean: `M2.palindrome_diag`, `M2.offdiag_product`,
`M2.palindrome_offdiag_product`.

## The correspondence, with the literature's definitions

`Φ(L,0) = [[c₁₁,c₁₂],[c₂₁,c₂₂]]` carries `(X, X')` from `u = 0` to `u = L`;
`det Φ = 1` (verified to `6.3×10⁻¹⁴`). Solving **backwards** from `ψ(L) = 1`,
`ψ'(L) = 0` gives `(ψ(0), ψ'(0)) = (c₂₂, −c₂₁)`.

| entry | observable |
|---|---|
| `c₁₁ − 1` | **fixed-cut displacement** for an initially comoving pair: `X(0)=X₀, X'(0)=0` gives `X(L) = c₁₁X₀` |
| `c₂₁` | **relative velocity** acquired by that pair: `X'(L) = c₂₁X₀` — the "velocity memory" of the pp-wave literature |
| `c₁₂` | **response to initial relative velocity**: `X(0)=0, X'(0)=V₀` gives `X(L) = c₁₂V₀` |
| `c₂₂` | the final velocity of that same pair — and **this** is what the published endpoint-area observable sees, via `ΔA = 1 − c₂₂²` |

**Asymptotic memory.** For a sandwich wave flat outside `[0,L]` the trajectory is affine
beyond `L`, so the asymptotic velocity memory is exactly `c₂₁X₀ + c₂₂V₀` and the
asymptotic displacement grows linearly with that slope. No separate quantity is involved.

## What is shared and what is not

Measured on the half-shift pair at `ε = 0.5, 2, 8, 25`:

| entry | status | magnitude |
|---|---|---|
| `c₂₂` (area observable) | **shared** | `≲ 10⁻¹³` |
| `c₁₁` (displacement) | **shared** | `≲ 10⁻¹³` |
| `c₁₂c₂₁` (product) | **shared** | `≲ 10⁻¹³` |
| `c₂₁` (velocity memory) | **DIFFERS** | `4.3×10⁻⁵` → `9.6×10⁻²` |

Both witnesses are palindromes, so the reflection involution `τ` fixes each transfer
matrix; `τ` swaps the diagonal and fixes the off-diagonals, so `c₁₁ = c₂₂` within each
profile. Since `c₂₂` is shared across the pair, `c₁₁` is shared too — **the fixed-cut
displacement is blind as well**. Then `det Φ = 1` forces the off-diagonal *product* to be
shared.

**The caution is observed.** Equality of the diagonal transfer entry is **not** equality
of every conventional displacement-memory tensor. What is shared here is the fixed-cut
displacement of an initially comoving pair, for *this palindromic family*, and that is the
only displacement statement made. The full matrix separates the pair, so complete memory
does not coincide.

## The preserved scale and the asymmetry coordinate

`det Φ = 1` with `c₁₁ = c₂₂ = d` forces

```
b c = d² − 1 ,        b = c₁₂ ,  c = c₂₁
```

verified to `1.0×10⁻¹³`. So when `bc ≠ 0` the off-diagonal pair can be written

```
b = √|d²−1| · e^ξ ,      c = sgn(d²−1) √|d²−1| · e^{−ξ} ,      ξ = ½ log|b/c| .
```

The **modulus** `√|d²−1|` is fixed by `d` alone — hence by the endpoint area — while `ξ`
is completely unconstrained by it. Measured:

| `ε` | `d` | `bc` | `d²−1` | `ξ_A` | `ξ_B` |
|---|---|---|---|---|---|
| 0.5 | `0.96317355` | `−0.07229672` | `−0.07229672` | `1.299509` | `1.300099` |
| 2.0 | `0.85515338` | `−0.26871270` | `−0.26871270` | `0.600616` | `0.603034` |
| 8.0 | `0.45899848` | `−0.78932040` | `−0.78932040` | `−0.116591` | `−0.105832` |

So `ξ` is **exactly the datum the endpoint area cannot see**: the two spacetimes share `d`
and the modulus, and differ in `ξ` by `10⁹`–`10¹⁰` times the residual in the shared datum.

**The asymmetry grows with the drive.** At weak amplitude the two spacetimes are nearly
indistinguishable in `ξ` as well, because the wave barely acts; the hidden information
becomes large only at strong drive (`5.9×10⁻⁴` at `ε = 0.5` rising to `1.1×10⁻²` at
`ε = 8`).

## Degenerate cases, handled separately

If `b = 0` then `d² = 1` and the parametrization is unavailable (`ξ` would be `−∞`);
likewise if `c = 0`. Both occur only when `d = ±1`, i.e. when the endpoint area response is
exactly trivial. On the witnesses `|d|` stays away from `1` (minimum `||d|−1| = 0.0368`).

## NOT claimed

`ξ` is **not** a physical Lorentz rapidity. It is a coordinate on the fibre of the
observable, defined only relative to a fixed affine normalisation and a fixed transverse
frame, and it changes under a change of either. The multiplicative structure `bc = const`
is what is invariant; the split into `b` and `c` is not.
