# Dependency Audit

Checkpoint J. What each result rests on, and what would break it.

## Logical dependency graph

```
A (exact Einstein realisation)          — symbolic, self-contained
 ├─ C (VSI scalar blindness)            — symbolic; VSI property ATTRIBUTED
 ├─ B2c/B2d (residual Brinkmann group)  — symbolic, self-contained
 │   └─ THEOREM B (non-isometry)        — needs: support exactly [0,L], palindrome,
 │                                         nonnegative (vacuum class only)
 │       └─ B3 (sandwich witnesses)     — numerical; needs Theorem B for meaning
 ├─ D (vacuum transfer of sharp results)— exact rational; needs D3c (positivity)
 │   └─ D3d (identical fibres)          — needs nonnegative sources
 ├─ E1 (memory decomposition)           — numerical; needs det Φ = 1 and palindromy
 ├─ E (fixed-amplitude degeneracy)      — numerical; needs non-constant base
 └─ G1 (interior reconstruction)        — symbolic, self-contained; BOUNDS everything
```

## Single points of failure

| result | critical hypothesis | what breaks it |
|---|---|---|
| Theorem B | support **exactly** `[0,L]` | profiles with different supports admit `|α| ≠ 1` |
| Theorem B | `f_A` palindromic | a non-palindrome has a 2-element orbit; reflection could map `f_A ↦ f_B` |
| Theorem B (vacuum) | `f ≥ 0`, not identically `0` | sign-indefinite profiles: `−f_A` could equal `f_B` |
| D3d | sources nonnegative | a sign-changing source could give `ψ(0;·)` a nonpositive root |
| E1c | both witnesses palindromic | non-palindromic degenerate pairs need not share `c₁₁` |
| E (fixed amplitude) | base has **non-constant** curvature | constant curvature ⟹ first-order constraints collapse (E2g2) |
| sharp moduli in sandwich class | **fails** | compact support ⟹ no `b > 0`; explicitly not claimed |

## External dependencies

**Attributed, load-bearing:**
- The **VSI property** of pp-waves (all polynomial scalar invariants vanish, including
  with covariant derivatives). Checkpoint C verifies `R`, `R_abR^ab` and Kretschmann
  directly; the general statement for *all* orders is taken from the literature. If that
  were false, C would weaken to the three verified invariants — which would still
  support every claim actually made, since `C1` is stated for polynomial invariants and
  the non-isometry does not use scalars at all.

**Attributed, NOT load-bearing:**
- The Karlhede/Cartan solution of the pp-wave equivalence problem (arXiv:1209.5081). It
  is cited for **attribution** — to make clear Theorem B claims no priority — not as a
  premise. Theorem B is derived independently.
- Blau's near-uniqueness statement. Explicitly **not** relied upon; the residual group is
  derived because the quoted statement is hedged.
- The Penrose limit construction. Used only in the scope document.

## Numerical dependencies

All numerical results are RK4 or Gauss–Legendre with explicitly reported residuals and a
stated separation ratio. Every "agreement" claim is paired with a "separation" claim many
orders of magnitude larger, so no conclusion rests on a quantity near solver tolerance:

| claim | agreement residual | separation | ratio |
|---|---|---|---|
| B3e/B3f | `7.0×10⁻¹³` | `4.7×10⁻¹` | `6.7×10¹¹` |
| E1b/E1d | `2.1×10⁻¹³` | `9.6×10⁻²` | `4.6×10¹¹` |
| F2/F2b | `2.5×10⁻¹⁵` | `2.3×10⁻³` | `9.4×10¹¹` |
| E2c/E2d | `0.00×10⁰` | `1.4×10⁻¹` | `≥10¹⁵` |

**Per the brief, numerical agreement is never used to establish an exact identity.**
Every exact identity in the campaign (A1–A3, B2c–B2d, D5b, G1a, Theorem B) is **symbolic
or exact-rational**. The numerics establish only (i) that the witnesses exist and are
distinct, and (ii) residual/separation ratios.

## Tooling

| tool | version | role |
|---|---|---|
| Python | 3.14 | all scripts |
| sympy | 1.14.0 | symbolic curvature (`code/tensors.py`) |
| Lean | 4.36.0 | `lean/BoundaryBlindness.lean`, **core only, no Mathlib** |

`code/tensors.py` implements Christoffel, Riemann, Ricci, scalar, Einstein, Weyl and
index raising from scratch — no GR package. It is itself validated by the checks in
`cpA.py` (e.g. Weyl `= 0` for the conformally flat case, `R_μν = 0` for the vacuum case),
which would fail loudly if the toolkit were wrong.

**Lean caveat recorded:** `ring`, `positivity`, `nlinarith` and `Int.mul_self_nonneg`
are unavailable core-only. In an earlier campaign a failed `nlinarith` **silently
inserted `sorryAx`**, caught only by `#print axioms`. Accordingly every theorem here is
axiom-checked; see `out/lean_axioms.log`. `grind` is used and works.
