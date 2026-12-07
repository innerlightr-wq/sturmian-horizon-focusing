# Exact Einstein Realisation

Script: `code/cpA.py` (12/12). Symbolic, sympy 1.14.0, no numerics.

## Isotropic (null-radiation) realisation

Rosen form `ds² = −2dudv + ψ(u)²(dx² + dy²)`:

| quantity | value |
|---|---|
| `R_uu` | `−2ψ''/ψ` (the **only** nonzero Ricci component) |
| `R` | `0` identically |
| `G_μν` | `G_uu = R_uu`, all others zero |
| `C_μνρσ` | **`0` identically** — conformally flat |

With the field equation `ψ'' = −(ε/2)fψ` this is `R_uu = εf`, so

```
T_μν = (εf / 8πG) (du)_μ (du)_ν
```

— **null radiation (null dust)** with energy density proportional to `εf`.

`k = du` is null and covariantly constant (`k^μ = −δ^μ_v`, `k·k = 0`, `∇_μ k_ν = 0`).
Conservation is automatic: `T = Φ k⊗k` with `k` parallel and `Φ = Φ(u)`, so
`∇^μ T_μν = k_ν(k^μ ∂_μ Φ) = 0` because `k^μ∂_μ = −∂_v` and `Φ` is `v`-independent.

**Energy conditions.** For causal `t`, `T_μν t^μ t^ν = Φ(k·t)²` and the trace is
`T = Φ k·k = 0`. Hence NEC, WEC, SEC and DEC all hold **iff `Φ ≥ 0`, i.e. `εf ≥ 0`** —
exactly the nonnegativity the published source class already assumed. The physical
admissibility of the model therefore costs nothing new.

## Brinkmann form

`ds² = −2dudV + dX² + dY² + H du²` with `H = (ψ''/ψ)(X² + Y²)` has the same
`R_uu = −2ψ''/ψ` and no other Ricci component. Substituting the field equation:

```
H = −(ε/2) f(u) (X² + Y²)
```

— the sign proposed in the brief, **confirmed**. The explicit transformation

```
X = ψ x ,   Y = ψ y ,   V = v + ½ ψψ' (x² + y²)
```

returns the Rosen metric exactly; the `du²` coefficient is `[−ψψ'' + cψ²]r²`, verified
symbolically. The Brinkmann form is likewise Weyl-flat, confirming the two coordinate
systems describe the same pure-radiation geometry.

## Vacuum realisation

`H = −(ε/2) f(X² − Y²)` gives `R_μν = 0` identically with **8 nonzero Weyl
components** for nontrivial `f` (`code/cpCD1.py`, D1). In Rosen form the anisotropic
metric `ds² = −2dudv + ψ₊²dx² + ψ₋²dy²` has the single Ricci component

```
R_uu = −(ψ₊''/ψ₊ + ψ₋''/ψ₋)
```

which vanishes exactly for the **vacuum pair** `ψ₊'' = −(ε/2)fψ₊`,
`ψ₋'' = +(ε/2)fψ₋`, i.e. `ψ₋(ε) = ψ₊(−ε)`.

## The distinction that must be preserved

The isotropic case is **conformally flat pure radiation**. It is *not* a vacuum
gravitational wave, and must not be described as one. The vacuum case is a genuine
vacuum wave with nonzero Weyl curvature. Both realise the same scalar focusing equation,
which is why the published results transfer to each — but they are different physics.
