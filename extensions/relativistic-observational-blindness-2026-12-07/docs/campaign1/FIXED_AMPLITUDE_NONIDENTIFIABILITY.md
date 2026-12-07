# Fixed-Amplitude Non-Identifiability

Script: `code/cpE.py` (15/15), checkpoint E.

## The complete fixed-amplitude observable

At a single amplitude the boundary jet `(ψ(0), ψ'(0))` is not the whole story. The
**full** transfer matrix of the fixed-amplitude problem also involves

```
I = ∫₀^L ψ⁻²  ,        T = [[ψ(0), −ψ(0)I], [ψ'(0), −ψ'(0)I + 1/ψ(0)]]
```

with `det T = 1`. The question is whether `T` determines `f`. It does not.

## The construction

Base `ψ₀ = cos(ω(u−L))` on `[0,1]` with `ω = 1`, `ε₀ = 0.6` — concave and positive, so
`f = 2ω²/ε₀ > 0` is constant and NEC holds. Perturbation: two analytic bumps
`(1−z²)^K` (`K = 6`) at centres `0.35, 0.72` with widths `0.26, 0.24`, amplitude
`s = 6×10⁻⁵`, with a 2-D Newton solve for the coefficient `t`.

Quadrature: fixed 20-point Gauss–Legendre on 400 panels. (An earlier mpmath version with
numerical second derivatives inside the quadrature was far too slow; analytic polynomial
bumps replaced it.)

## Results

| assertion | result |
|---|---|
| E2a | both boundary jets untouched **exactly** |
| E2b | `I_base = 1.5574077246549027`, `I_pert = 1.5574077246549025`, diff `2.22×10⁻¹⁶` |
| E2c | complete transfer matrices coincide, max entry difference `6.66×10⁻¹⁶`, `det T = 1.000000000000000` |
| E2d | `max|f̃ − f| = 0.06628950` against base level `3.3333` — **1.99%**, `1.0×10¹⁴` times the residual |
| E2e | `f̃ ∈ [3.26704383, 3.37183045]`, strictly positive, so **NEC holds** |
| E2f | `dI/dt = −0.35613480 ≠ 0`, so the implicit function theorem gives an **infinite-dimensional** family |
| E2g | `M₀` difference `5.98×10⁻⁷`, `9.0×10⁸` times the residual |

So the complete fixed-amplitude transfer matrix — strictly more than the published
boundary observable — still fails to determine the source, by a 2% margin in sup norm,
within the physically admissible class.

## The obstruction, which is the interesting part

The 2-D Newton solve initially would not converge. **This was not a solver bug.** For a
**constant-curvature** base the first-order constraints are *exactly degenerate*:
`δM₀ ∝ δI` identically, because

```
((ln ψ₀)')'  =  −ω² ψ₀⁻²
```

Verified (E2g2): the kernel ratio is `1.000000000000` at `u = 0.2, 0.4, 0.6, 0.8` with
spread `2.22×10⁻¹⁶`, equal to `ω² = 1.0`. The two constraints one wants to impose
independently are the same constraint.

A non-constant base breaks it (E2g3): the ratio then varies over
`[0.84034689, 0.99036853]`. With base `cos(ω(u−L)) + 0.02(L−u)⁴` and three bumps
(E2h):

```
transfer residual   0.00×10⁰
M₀ residual         0.00×10⁰
max|f̃ − f|          0.13610910      (1.4×10¹⁵ times the residual)
f̃ > 0 throughout
```

## Controls and scope

- **E3b.** ODE solver control: an independent integrator recovers the construction to
  `10⁻⁹`.
- **E3c.** Adversarial separation **at other amplitudes**: `ε = 0.25` gives
  `4.767×10⁻⁶`, `ε = 1.4` gives `5.709×10⁻⁵`. The degeneracy is built for *one*
  amplitude.
- **E3e.** The one-amplitude versus all-amplitude distinction is therefore essential and
  is not blurred. This witness sits at level `O₅` of the hierarchy, not `O₆`.
- **E3a.** Memory consequence recorded.

**Not claimed:** that the full transfer matrix is uninformative in general, or that this
degeneracy persists across amplitudes. It does not — that is exactly what E3c measures.
