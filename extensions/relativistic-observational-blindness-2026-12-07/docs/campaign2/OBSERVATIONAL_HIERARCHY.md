# The Observational Hierarchy

Script: `code/fpI.py` (10/10).

## The ten observers

| | observer |
|---|---|
| `O₀` | all polynomial scalar curvature invariants |
| `O₁` | one endpoint-area value at a fixed amplitude |
| `O₂` | the complete amplitude-resolved endpoint area `A(0;ε)` |
| `O₃` | the complementary boundary derivative `ψ'(0;ε₀)` at one amplitude |
| `O₄` | the complete amplitude-resolved endpoint Jacobi matrix |
| `O₅` | the full transfer matrix at **one** amplitude (adds `∫_0^L ψ⁻²` at `ε₀`) |
| `O₆` | the full geodesic endpoint scattering map at one amplitude |
| `O₇` | the complete interior area trajectory `A(u)` on `[0,L]` |
| `O₈` | the interior area **and** shear trajectories |
| `O₉` | the complete parallel-propagated tidal curvature history |

## THE HIERARCHY IS NOT A TOTAL ORDER

This is the central structural finding of the checkpoint, and it was **established, not
assumed**: `O₂` and `O₅` are **incomparable**, with explicit verified witnesses on both
sides of the same pair.

**Witness 1** — the half-shift sandwich pair `f_A = g·g^rev`, `f_B = g^rev·g`:
- *same* `O₂`: the endpoint area agrees at **every** amplitude (`7.6×10⁻¹⁴`);
- *different* `O₅`: `ψ'(0)` differs (`9.6×10⁻²`), a ratio of `1.3×10¹²`.

**Witness 2** — the fixed-amplitude family of Checkpoint F:
- *same* `O₅` at `ε₀`: the complete transfer matrix is preserved to `1.0×10⁻¹²`;
- *different* `O₂`: the endpoint area separates by `7.2×10⁻⁷` and `2.1×10⁻⁶` at other
  amplitudes.

Each witness realises one direction, so **neither `O₂ ≤ O₅` nor `O₅ ≤ O₂`**. The brief's
instruction not to assume a total ordering is therefore not merely honoured but verified
to be *necessary*.

## The implications that do hold

- **`O₀` is trivial** on the whole pp-wave class: every polynomial scalar curvature
  invariant vanishes identically (VSI), so `O₀` separates nothing at all. Attributed to
  the VSI literature; verified for `R`, `R_abR^ab` and the Kretschmann scalar.
  Non-polynomial **Cartan** invariants are a *different* observer and are deliberately not
  in this list — they solve the equivalence problem and would sit at the top.
- **`O₁ ≤ O₂ ≤ O₄` and `O₃ ≤ O₄`** trivially, by inclusion of data.
- **`O₅ ≡ O₆`**: equality of the full transverse transfer matrix at a fixed amplitude is
  *equivalent* to equality of the endpoint geodesic scattering map, by Theorem G in both
  directions — forward because the longitudinal increment is a boundary term, backward
  because the scattering map contains the transfer matrix.
- **`O₇ ≡ O₈ ≡ O₉`**: the interior area trajectory alone is **complete**. In the isotropic
  class `R_uu = −A''/A + (A')²/(2A²)`; in the fixed-polarization vacuum class Theorem D
  gives `f = −(Aδ)'/(εA)` with `δ = √(−2θ'−θ²)`. Adding the shear history or the full
  tidal history adds **nothing**.
- **`O₄` is also complete** for this class: the pair of amplitude-resolved boundary data is
  the classical **two-spectra** datum of the inverse string problem, and two spectra
  determine the string. Stated as a classical attribution (Borg-type uniqueness), not as a
  result of this campaign — and it is the reason `O₄` is not an interesting blindness
  level.

## The strict separations, each with a witness

```
O₀ < O₁          any nonflat profile; O₀ carries nothing
O₁ < O₂          witness 1 lies in a single fibre of both
O₂ < O₂ + O₃     WITNESS 1: area agrees to 7.6e-14 at all amplitudes,
                 while psi'(0) separates by 9.6e-02   <-- the central strict step
O₅ < O₂ + O₅     WITNESS 2: full transfer at eps_0 agrees, amplitude sweep separates
O₅ < O₇          WITNESS 2 again: the interior trajectory returns the profile exactly
O₂ ‖ O₅          INCOMPARABLE
```

No separation is asserted without a witness, and no implication is asserted without a
proof or a citation.

## The four distinctions the brief asked to emphasise

1. **All-amplitude endpoint identifiability** — `O₄` is complete (two spectra).
2. **Single-amplitude full-transfer non-identifiability** — `O₅` is not complete; the
   Checkpoint F family lives in one of its fibres.
3. **Complete interior trajectory reconstruction** — `O₇` is complete, by two different
   mechanisms in the two classes.
4. **Geometric isometry** — strictly finer than all of them: Theorem B separates
   spacetimes that `O₂` cannot, and the residual group is a two-parameter affine action,
   not an observable.

## Relation to the author's framework — stated narrowly

The defensible conclusion is **not** that spacetime is fundamentally unpredictable. It is
that **particular projections** of the geometry are insufficient to reconstruct
**particular** curvature properties, and that which projections suffice depends on the
observation geometry: two cross-sections do not suffice, an interior history does, and the
two are separated by an explicitly measured gap.

Collective geometric responses remain **exactly predictable** — the endpoint area is an
exact, computable function of the amplitude — while concealing the distribution that
produced them.
