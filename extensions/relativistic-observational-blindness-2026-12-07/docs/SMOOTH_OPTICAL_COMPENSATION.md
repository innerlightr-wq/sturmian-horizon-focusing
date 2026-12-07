# The Smooth Optical-Compensation Corollary

Script: `code/ckK.py` (K2–K3). Manuscript: Lemmas 11.3–11.4, Corollary 11.5, §11.3.

This closes the question that the preceding version left open.

## What was open

Theorem 11.1 established optical compensation for the **piecewise-constant** pair
`f_A = (2,1,1,2)`, `f_B = (1,2,2,1)`, where the coefficients are exact rationals. The
previous Scope note recorded the smooth extension as *expected but not claimed*.

## Continuity of the optical coefficient

Write `C(f) = (1/8)∫₀^L u G_f(u)²du` with `G_f(u) = ∫_u^L M_f(t)²dt`, `M_f(u) = ∫_u^L f`,
so `E_f(ε) = ε⁴C(f) + O(ε⁶)`.

> **Lemma.** If `f_η → f` in `L¹[0,L]` with `0 ≤ f_η ≤ B` uniformly, then
> `C(f_η) → C(f)`.

*Proof.* `|M_{f_η}(u) − M_f(u)| = |∫_u^L(f_η−f)| ≤ ‖f_η−f‖₁` for every `u`, so
`‖M_{f_η} − M_f‖_∞ ≤ ‖f_η−f‖₁ → 0`. With `‖M‖_∞ ≤ BL`,

```
‖G_{f_η} − G_f‖_∞ ≤ ∫₀^L |M_{f_η}² − M_f²| ≤ 2BL² ‖M_{f_η} − M_f‖_∞ → 0
```

and then `|C(f_η) − C(f)| ≤ (L²/8)(‖G_{f_η}‖_∞ + ‖G_f‖_∞)‖G_{f_η} − G_f‖_∞ → 0`. ∎

The first bound was confirmed numerically on the constructed family
(`‖M difference‖_∞ = 0.0218 ≤ ‖f difference‖₁ = 0.0669` at `η = 0.05`), but the
argument is analytic.

## The smooth generators

With `φ` the standard `C^∞` transition — `0` for `t ≤ 0`, `1` for `t ≥ 1`, vanishing to
**all** orders at `t = 0` — set

```
g_η(u) = [ 2(1−χ_η(u)) + χ_η(u) ] · φ(u/η) · φ((2−u)/η) ,    χ_η(u) = φ((u−1+η)/2η)
```

Then `g_η` is `C^∞`, `0 < g_η ≤ 2` on `(0,2)`, **all derivatives vanish at `0` and `2`**,
and the endpoint cutoff is **identically 1 on `[η, 2−η]`** — so `g_η = g` off a set of
measure `O(η)` and `g_η → g` in `L¹` at rate `O(η)`, uniformly bounded by `2`.

`supp g_η = [0,2]` **exactly**, after extension by zero: positive throughout the *open*
interval, not compactly contained in it. That distinction is what the non-isometry
corollary needs.

*(A first attempt used `exp(−η/(u(2−u)))`, which tends to 1 pointwise but far too slowly
to be useful — see `FAILED_HYPOTHESES.md` §16.)*

## The corollary

Put `f_{A,η} = g_η·g_η^rev` and `f_{B,η} = g_η^rev·g_η` on `[0,4]`, extended by zero.

> For all sufficiently small `η` these are smooth, nonnegative, compactly supported
> profiles defining **non-isometric** vacuum sandwich plane waves whose complete
> amplitude-resolved endpoint-area responses agree **identically**, while their weighted
> integrated shear and expansion contributions differ on a nonempty interval of small
> nonzero amplitudes, the differences compensating exactly.

**Smoothness and support.** All derivatives of `g_η` vanish at `0` and `2`, so both
concatenations are `C^∞` across the junction `u = 2` and extend smoothly by zero outside
`[0,4]`. Both are palindromes, `f(u) = f(4−u)` — verified to `1.6×10⁻¹⁴`.

**Endpoint equality is exact, not numerical.** The two profiles are reflection half-shifts,
so the exact transfer-matrix reflection theorem gives
`P_{f_{A,η}}(ε) = P_{f_{B,η}}(ε)` identically. This is an algebraic statement about a
product of block transfer matrices. *This is the one step that must not rest on
quadrature, and it does not.*

**Separation survives.** By the continuity lemma,
`C(f_{A,η}) − C(f_{B,η}) → −109/60 ≠ 0`:

| `η` | `C(f_A,η)` | `C(f_B,η)` | difference |
|---|---|---|---|
| 0.08 | 71.5379 | 72.9696 | `−1.4317` |
| 0.04 | 77.7698 | 79.3851 | `−1.6153` |
| 0.02 | 81.0393 | 82.7530 | `−1.7137` |
| 0.01 | 82.7134 | 84.4780 | `−1.7646` |
| → 0 | | | **`−1.81667 = −109/60`** |

(The quadrature reproduces the exact rational limits `5909/70 = 84.4143` and
`36217/420 = 86.2310` to `2×10⁻⁴` as a reference check.)

**Non-isometry.** Nonnegative, not identically zero, support exactly `[0,4]`, `f_{A,η}` a
palindrome, and `f_{A,η} ≠ f_{B,η}` — the latter certified by their differing optical
coefficients. Corollary 3.3, and with it the attributed Holland–Sparling residual
Brinkmann group, gives non-isometry.

## Scope

- The smoothed difference is **not** claimed to equal `−109/60` for any particular `η`;
  that is the limit inherited from the piecewise-constant extremizers.
- The smooth profiles do **not** satisfy a strictly positive lower bound at their support
  boundaries, so the sharp fixed-positive-bound results are unavailable for them.
- `f_{A,η}` vanishes at the single interior junction `u = 2`. This leaves
  `supp f_{A,η} = [0,4]` unaffected, the support being the closure of `{f ≠ 0}`.
- The common caustic-free amplitude interval is nonempty because `ψ_f(0;ε) → 1` as
  `ε → 0` uniformly over the bounded family.
- The compensating terms are **optical**. They are not identified with thermodynamic
  entropy production.
