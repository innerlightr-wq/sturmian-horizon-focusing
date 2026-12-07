# Longitudinal Geodesic Scattering

Script: `code/fpG.py` (6/6).

## The exact identity

For the Brinkmann plane wave `ds² = −2dudv + dX² + XᵀH(u)X du²` and a geodesic with
`du/dτ` constant and nonzero, parametrize by `u`. The transverse equation is `X'' = HX`,
and constancy of the tangent norm reads `−2v' + |X'|² + XᵀHX = κ`. Since

```
d/du (X · X') = |X'|² + X · X'' = |X'|² + XᵀHX
```

(verified symbolically for a general diagonal tidal matrix, using only the transverse
geodesic equation), we get `2v' = (X·X')' − κ`, hence

```
v(L) − v(0)  =  ½ [ X · X' ]_0^L  −  κL/2 .
```

The longitudinal increment is therefore a pure **boundary term** plus a constant.

## Theorem G

> Let two marked sandwich plane waves, flat near both cuts, have the same complete
> transverse transfer matrix `Φ(L,0)` at a fixed amplitude. Then for any geodesic with
> `du/dτ ≠ 0` and matching initial data `(X(0), X'(0), v(0))`, the final transverse
> position and velocity agree, and so does `v(L)`.

**Proof.** `(X(L), X'(L)) = Φ(X(0), X'(0))` agrees by hypothesis. Both cuts lie in flat
regions, so `H(0) = H(L) = 0` and `κ = −2v'(0) + |X'(0)|²` is fixed by the initial data
alone — identical for both spacetimes. The identity above then gives the same
`v(L) − v(0)`, since every term on its right is built from matching endpoint data.
Finally `v'(L) = (|X'(L)|² − κ)/2` also agrees. ∎

## Originality classification

**This is a direct consequence of the longitudinal identity, which is itself elementary.**
It is classified as such, not as a new theorem. Its value is that it upgrades
"fixed-amplitude transfer blindness" from a statement about a matrix to a statement about
the physical endpoint scattering map.

## Verification: hypothesis strength

The half-shift sandwich pair is used as a **control**. It shares the `(2,2)` entry but
*not* the full transfer matrix, so Theorem G does **not** apply — and the longitudinal
increments must therefore be allowed to differ. They do:

| `X(0)` | `X'(0)` | `|ΔX(L)|` | `|ΔX'(L)|` | `|Δv(L)|` |
|---|---|---|---|---|---|
| 1.0 | 0.0 | small | `6.9×10⁻⁴` | nonzero |
| 0.0 | 1.0 | `2.3×10⁻³` | small | nonzero |
| 0.7 | −0.4 | nonzero | nonzero | nonzero |

So Theorem G's hypothesis (**full** transfer equality) is genuinely stronger than
endpoint-area equality, and the distinction is measured rather than asserted.

The **positive** instance is the fixed-amplitude family of Checkpoint F, which does share
the complete transfer matrix at `ε₀` and therefore has an identical endpoint scattering
map, longitudinal increment included.

## Limitations

Theorem G is about the **endpoint** scattering map only. It says nothing about:

- interior trajectories — and these *do* differ for the Checkpoint F family, whose
  profiles differ by up to `0.31` in sup norm;
- intermediate tidal measurements;
- spin transport;
- wave propagation and phase;
- quantum-field scattering;
- caustic multiplicities;
- global causal structure.

**Equality of all physical scattering observables is not inferred.**
