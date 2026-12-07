# Geodesic Memory

Script: `code/cpEG.py` (10/10), checkpoint E1. Lean: `M2.palindrome_diag`,
`M2.offdiag_product`, `M2.palindrome_offdiag_product`.

## The transfer matrix is the memory

In Brinkmann coordinates the transverse geodesic deviation obeys the **same** equation as
the focusing variable, `X'' = −(ε/2)fX`. Let `Φ(L,0) = [[c₁₁,c₁₂],[c₂₁,c₂₂]]` carry
`(X, X')` from `u = 0` to `u = L`. The Wronskian is constant, so `det Φ = 1` (verified:
`max|det − 1| = 1.64×10⁻¹³`).

The published observable solves **backwards** from `ψ(L) = 1`, `ψ'(L) = 0`, so

```
(ψ(0), ψ'(0)) = Φ⁻¹(1,0) = (c₂₂, −c₂₁)
```

Hence

> **The published area response is exactly `ΔA = 1 − c₂₂²`.**

Physically, `c₂₂` is the final transverse **velocity** of a geodesic launched from the
axis with unit transverse velocity. The blindness is therefore blindness to *one entry*
of a unimodular 2×2 matrix — not to memory as a whole.

## Which components are shared

Measured on the half-shift sandwich pair at `ε = 0.5, 2, 8, 25`:

| entry | meaning | status | magnitude |
|---|---|---|---|
| `c₂₂` | area observable | **shared** | `≤ 2.11×10⁻¹³` |
| `c₁₁` | displacement memory `c₁₁ − 1` | **shared** | `≤ 1.06×10⁻¹³` |
| `c₁₂ c₂₁` | off-diagonal product | **shared** | `≤ 2.14×10⁻¹³` |
| `c₂₁` | velocity memory, initially static geodesic | **DIFFERS** | up to `9.64×10⁻²` |
| `c₁₂` | | **DIFFERS** | up to `2.18×10⁻²` |

## Why — predicted before it was measured

Both witnesses are palindromes, so the reflection involution `τ` fixes each transfer
matrix. `τ` **swaps the diagonal** and **fixes the off-diagonals**, so `τM = M` forces
`c₁₁ = c₂₂` *within each profile separately* (verified: `max|c₁₁ − c₂₂| = 8.18×10⁻¹²`).
Since `c₂₂` is shared across the pair by the half-shift theorem, `c₁₁` is shared too —
so **displacement memory is also blind**. And `det Φ = 1` with both diagonal entries
shared forces the off-diagonal **product** to be shared:

```
c₁₂ c₂₁ = c₁₁ c₂₂ − 1 = c₂₂² − 1
```

This is `M2.palindrome_offdiag_product` in Lean. The two off-diagonal entries are
therefore exchanged in a **correlated** way; they are not independent degrees of
freedom.

## The claim that is NOT made

**Endpoint-area equivalence does not imply equality of complete gravitational memory.**
The full matrix separates the pair: either off-diagonal entry alone distinguishes the two
spacetimes, at every amplitude tested, by up to eleven orders of magnitude more than the
residual in the shared entries. The brief's caution on this point is honoured
quantitatively rather than merely verbally.

## Relation to the persistent-observables literature

Flanagan, Grant, Harte and Nichols (Phys. Rev. D **101**, 104033, 2020) describe a
"degeneracy" of persistent observables in plane wave spacetimes and highlight the
Wronskian `aḃ − ȧb` as the nonlinear relation that replaces the linear-order
degeneracies. That Wronskian **is** the `det Φ = 1` used above, and it is what forces the
correlated exchange of off-diagonal entries.

Their notion and this one are different and must not be conflated:

- **Theirs:** functional relations *among different observables within a single
  spacetime*.
- **Here:** *two non-isometric spacetimes* sharing one observable.

See `PRIOR_ART.md`.
