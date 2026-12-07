# Rosen and Brinkmann Geometry

Scripts: `code/cpA.py`, `code/cpCD1.py`.

## The two charts

| | Rosen | Brinkmann |
|---|---|---|
| metric | `−2dudv + ψ²(dx²+dy²)` | `−2dudV + dX² + dY² + H du²` |
| profile | `ψ(u)`, solves `ψ'' = −(ε/2)fψ` | `H = −(ε/2)f(X²+Y²)` |
| flat case | **non-unique** (many `ψ` give flat) | `H = 0` iff flat |
| transverse metric | `u`-dependent | flat, `u`-independent |

Transformation: `X = ψx`, `Y = ψy`, `V = v + ½ψψ'(x²+y²)` — verified to return the
Rosen metric exactly.

The Rosen chart makes the **focusing variable** `ψ` explicit, which is why the published
ODE lives there; the Brinkmann chart makes the **profile** explicit and is almost unique,
which is why the isometry argument of `ISOMETRY_AND_PHYSICAL_INEQUIVALENCE.md` lives
there. Using the wrong chart for either purpose is the main source of confusion in this
subject: the non-uniqueness of the flat Rosen metric is a chart artefact, not physics.

## Optical decomposition (vacuum, anisotropic)

With `q_± = ψ_±'/ψ_±` and `A = ψ₊ψ₋`:

```
θ  = A'/A = q₊ + q₋
σ_ij σ^ij = ½ (q₊ − q₋)²
θ' + θ²/2 + σ² = ψ₊''/ψ₊ + ψ₋''/ψ₋ = −R_uu
```

verified symbolically. In vacuum (`R_uu = 0`) this is
`θ' = −½θ² − σ_ijσ^ij` exactly: **the focusing is driven entirely by shear**. In the
isotropic class `σ = 0` and the focusing is driven entirely by Ricci.

A sign error here (`−` instead of `+` on the right) was made and corrected during the
campaign; see `FAILED_HYPOTHESES.md`.

## Tidal matrices

Along the focusing ray `ℓ = ∂_u` on the axis `X = Y = 0`:

| class | parallel-frame tidal matrix | trace |
|---|---|---|
| isotropic | `diag(εf/2, εf/2)` — **pure trace** | `εf = R_uu` |
| vacuum | `diag(εf/2, −εf/2)` — **trace-free** | `0` |

**Control, and a trap the brief warned about:** contracting the curvature on the
covariantly constant direction `k` gives **zero** in both classes. The parallel
propagation direction of the radiation is *not* the congruence that focuses. This error
was actually made during the campaign and caught; see `FAILED_HYPOTHESES.md`.
