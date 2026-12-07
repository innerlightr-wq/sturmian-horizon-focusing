# Memory Decomposition: Corrections

Script: `code/ckDH.py` (Checkpoint E block). Lean: `M2.trace_cyclic`,
`M2.cyclic_diag_transfer`, `M2.offdiag_product`. Manuscript: Proposition 6.1 and the
following Remark, Eq. (14) and the itemized terminology, §6.

Retained: `c₁₂c₂₁ = c₁₁c₂₂ − 1`, and for palindromic endpoint-equivalent profiles
`c₁₁ = c₂₂ = d`, hence `c₁₂c₂₁ = d² − 1`.

## E1 — extension beyond palindromes

For any **cyclic exchange** of blocks the transfer matrices are `QP` and `PQ`, and

```
tr(QP) = tr(PQ)          unconditionally
```

— no palindromicity, no determinant hypothesis. Verified on 4000 random exact `2×2` pairs
over ℚ, zero failures, and formalized in Lean as `M2.trace_cyclic`.

> **Consequence.** For any cyclic-exchange endpoint collision, equality of `c₂₂` implies
> equality of `c₁₁`, hence of the fixed-cut displacement response — **without
> palindromicity**. The common off-diagonal product then follows from unimodularity.

Formalized as `M2.cyclic_diag_transfer`.

**Not claimed:** fixed-cut displacement equivalence for *arbitrary* endpoint collisions
where trace equality has not been established.

This also corrects an open-problem entry: since cyclic exchange preserves the trace,
**non-palindromicity alone does not establish unequal fixed-cut displacement response**.

## E2 — dimensional correction

`c₁₂` and `c₂₁` carry **different dimensions**, since `Φ` acts on `(X, X')`. So
`log|c₁₂/c₂₁|` as previously written in Eq. (14) is dimensionally ill-formed.

Introduce a reference affine length `ℓ₀ > 0`:

```
ξ = ½ log | c₁₂ / (ℓ₀² c₂₁) |
```

and then, on the branch `c₁₂ > 0` with both off-diagonal entries nonzero,

```
c₁₂ = ℓ₀ √|d²−1| e^{ξ} ,        c₂₁ = (sgn(d²−1)/ℓ₀) √|d²−1| e^{−ξ}
```

**Verified symbolically:** this reproduces `c₁₂c₂₁ = d² − 1` exactly, with `ℓ₀`
cancelling.

**Branches and degeneracies handled explicitly:** the other sign branch carries an overall
sign; if either off-diagonal entry vanishes then `d² = 1`, which happens exactly when the
endpoint area response is trivial, and `ξ` is then undefined — that case is excluded
rather than absorbed.

**The invariant multiplicative product `c₁₂c₂₁ = d² − 1` is distinguished from the
normalization-dependent asymmetry coordinate `ξ`**, which depends on `ℓ₀` and on the
transverse frame. **`ξ` is not a physical Lorentz rapidity.**

## E3 — memory terminology

For incoming data `(X₀, V₀)` the outgoing data are
`X(L) = c₁₁X₀ + c₁₂V₀`, `X'(L) = c₂₁X₀ + c₂₂V₀`. The distinct notions:

| quantity | expression |
|---|---|
| fixed-cut displacement | `X(L) = c₁₁X₀ + c₁₂V₀`; for `V₀ = 0` the fractional change is `c₁₁ − 1` |
| final relative velocity | `X'(L) = c₂₁X₀ + c₂₂V₀` |
| **change** in relative velocity | **`ΔV = c₂₁X₀ + (c₂₂ − 1)V₀`** |
| displacement vs unperturbed free propagation | `X(L) − (X₀ + LV₀)` |
| asymptotic velocity memory (sandwich) | `X'(L)`, the trajectory being affine beyond `L` |
| asymptotic displacement memory | grows linearly with that slope |

**The previous text conflated the final velocity with the velocity change.** Verified
symbolically: `ΔV = V_final − V₀ = c₂₁X₀ + (c₂₂−1)V₀`, **not** simply `c₂₂V₀`. For an
initially comoving pair it reduces to `c₂₁X₀`, the velocity memory.

By `ΔA = 1 − c₂₂²` the endpoint-area observable sees `c₂₂`, the final velocity of a pair
launched from the axis with unit transverse velocity.
