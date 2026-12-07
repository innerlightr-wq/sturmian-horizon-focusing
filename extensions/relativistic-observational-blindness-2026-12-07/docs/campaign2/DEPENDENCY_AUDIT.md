# Dependency Audit

## Logical structure

```
A  exact Einstein realisation            symbolic, self-contained
│
├─ B1 residual isometry group            ATTRIBUTED (Holland-Sparling Thm 7);
│   │                                     re-derived here symbolically
│   └─ THEOREM B  non-isometry           corollary; needs 6 listed assumptions
│       ├─ sandwich witnesses             numerical
│       └─ F3e  family non-isometry       uses the certified group
│
├─ C  identical fibres                   Steps 1-3 ATTRIBUTED (Krein string);
│   │                                     Step 4 new
│   ├─ needs f >= 0 and f not a.e. 0
│   └─ transfers every sharp modulus to the vacuum observer
│
├─ D  vacuum interior reconstruction     symbolic identities + sign from f >= 0
│   └─ needs fixed polarization, caustic-free interval
│
├─ E  memory decomposition               needs det Phi = 1 and palindromy
│
├─ F1d independence criterion            symbolic, self-contained
│   ├─ THEOREM F  rigidity                needs f_0 > 0, caustic-free, interior r
│   └─ F3  nonconstant family             needs f nonconstant
│
├─ G  longitudinal identity              elementary; needs flat cuts, du/dtau != 0
│
├─ H  integrated optical identity        exact; H2c shows the vacuum split is vacuous
│
└─ I  hierarchy                          needs witnesses 1 and 2; O_4, O_7 completeness
```

## Single points of failure

| result | critical hypothesis | what breaks it |
|---|---|---|
| Theorem B | support **exactly** `[0,L]` | different supports admit `|α| ≠ 1` |
| Theorem B | `f_A` palindromic | a non-palindrome has a 2-element orbit that could contain `f_B` |
| Theorem B (vacuum) | `f ≥ 0`, not identically 0 | `−f_A` survives the `O(n)` rotation |
| **Theorem C** | `f ≥ 0` | sign-indefinite ⟹ `O_W(f) = O_W(−f)`, strictly coarser; **verified** |
| Theorem C | `f ≤ a` bounded | the order-`≤1/2` bound, hence Hadamard genus 0 |
| Theorem D | fixed polarization | rotating polarization does not decouple into two scalar equations |
| Theorem D | `f ≥ 0`, `ε > 0` | fixes the sign of `δ`; otherwise the square root branches |
| Theorem D | caustic-free (`A > 0`) | division by `A` |
| **Theorem F** | `f₀ > 0` | `k² = 0` removes the first nonnegative term |
| Theorem F | caustic-free window `kL < π/2` | `ψ > 0` is needed for `ψ⁻²` |
| Theorem F | `r` compactly supported inside | otherwise the endpoint jet moves and (S),(T) are not the only constraints |
| F3 (family exists) | `f` **nonconstant** | by F1d the constraints degenerate |
| Theorem G | both cuts in flat regions | otherwise `κ` is not fixed by initial data alone |
| `O₄` completeness | two-spectra uniqueness | attributed, not proved here |

## External dependencies

**Load-bearing and attributed:**
- **Holland–Sparling Thm 7** (residual group). Theorem B rests on it — though B1 here is
  an independent machine-checked re-derivation, so Theorem B would survive even if the
  citation were withdrawn.
- **Krein-string theory** (order `≤ 1/2`, positive zeros, genus-zero product). Theorem C
  Step 4 rests on Steps 1–3; those are re-verified numerically here, so the chain is
  checkable, but the general statements are classical.
- **Two-spectra uniqueness** for `O₄`'s completeness. Purely a hierarchy statement; no
  other result depends on it.
- **VSI** for `O₀`'s triviality. Only `R`, `R_abR^ab` and Kretschmann are verified
  directly; the all-orders statement is attributed. If it failed, `O₀` would weaken to
  those three invariants, which still supports every claim made.

**Cited but NOT load-bearing:**
- **Holland–Sparling Thm 8** / Panagiotopoulos–Sparling–Christodoulou. Cited so that no
  non-classifiability priority is claimed here. No result depends on it.
- **Milson–McNutt–Coley** (Karlhede). Cited for attribution; not used as a premise.
- Penrose limits, Jacobson's papers, Flanagan–Grant–Harte–Nichols. Framing and scope only
  — except that the `det Φ = 1` Wronskian constraint, which FGHN emphasise, is used in E.

## Numerical dependencies

Every agreement claim is paired with a separation claim orders of magnitude larger:

| claim | agreement | separation | ratio |
|---|---|---|---|
| `O₂` vs `O₃` (witness 1) | `7.6×10⁻¹⁴` | `9.6×10⁻²` | `1.3×10¹²` |
| transfer vs amplitude (witness 2) | `9.96×10⁻¹³` | `2.1×10⁻⁶` | `2.1×10⁶` |
| `d` vs `ξ` (memory) | `≲10⁻¹³` | `5.9×10⁻⁴`–`1.1×10⁻²` | `10⁹`–`10¹⁰` |
| Clausius flux vs 2nd moment | `1.3×10⁻¹⁵` | `2.3×10⁻³` | `1.8×10¹²` |
| F3 constraints vs profile motion | `10⁻¹⁸` | `0.24` | `10¹⁷` |

**Per the brief, numerical agreement is never used to establish an exact identity.** Every
exact identity — A1–A3, B1, C2 energy identity, D1, F1b, F1d, G1, H1a — is **symbolic**
(sympy); the discrete fibre theorem is **exact rational**. Numerics establish only
existence of witnesses and residual/separation ratios.

Two places where the numerics carry real weight, and are flagged as such:
- **Theorem D's round trip** is numerical; the *theorem* is symbolic, and the numerics
  only confirm the formula is implementable. Its conditioning is reported, not hidden.
- **F3's family** is numerical; the *dimension* claim rests on F1d, symbolically.

## Tooling

| tool | version | role |
|---|---|---|
| Python | 3.14 | all scripts; **no numpy, no scipy** available |
| sympy | 1.14.0 | all symbolic curvature and identity checks |
| Lean | 4.36.0 | `lean/BoundaryBlindness.lean`, **core only, no Mathlib** |

`code/tensors.py` implements Christoffel, Riemann, Ricci, scalar, Einstein, Weyl and index
raising from scratch — no GR package. It is validated by the checks in `fpAB.py` (Weyl
`= 0` for the conformally flat case, `R_μν = 0` for the vacuum case), which would fail
loudly if the toolkit were wrong.

**Lean caveat, twice realised:** `ring`, `positivity` and `nlinarith` are unavailable
core-only, and a failed tactic **silently inserts `sorryAx`** into a theorem that compiles
with exit code 0. This happened again in this campaign (`sq_inj_pos`,
`support_forces_unit`). The `#print axioms` audit is therefore **inlined in the source
file** so it runs on every compile.
