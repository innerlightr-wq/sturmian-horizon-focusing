# The Corrected Observer Hierarchy

Script: `code/ckBC.py` (19/19). Manuscript: Proposition 12.1 (`prop:O2O4`),
Theorem 12.2 (`thm:partial`), §12.

## The error being corrected

The previous manuscript identified `O₄`, the complete amplitude-resolved endpoint Jacobi
matrix, with the **classical two-spectra datum** of the inverse string problem, and
concluded that `O₄` is **complete**.

**That is wrong.** In the fixed-polarization vacuum class the endpoint Jacobi matrix is
**diagonal**:

```
J_f(0;ε) = [[ P_f(ε), 0 ], [ 0, P_f(−ε) ]] ,     det J_f(0;ε) = P_f(ε)P_f(−ε) = O_W(f)(ε)
```

because the two transverse sectors obey `ψ₊'' = −(ε/2)fψ₊` and `ψ₋'' = +(ε/2)fψ₋`, i.e.
`ψ₋(ε) = ψ₊(−ε)`. So its **entire** information content is the pair
`(P_f(ε), P_f(−ε))` — not two independent spectra.

## Proposition: O₂ ≡ O₄

- `O₄ ≥ O₂`: the endpoint area is the determinant.
- `O₂ ≥ O₄`: by the identical-fibre theorem, `O_W = P_f(ε)P_f(−ε)` determines `P_f` on
  the admissible class, and `P_f` determines **both** diagonal entries.

Hence `O₂ ≡ O₄`, and **neither is injective** — the half-shift pair lies in a single
fibre of both. In the isotropic Ricci model the same conclusion follows from the
normalized analytic square root: the area is `P_f²` and `P_f(0) = 1` fixes the branch.

## Removed: O₃ ≤ O₄

The implication `O₃ ≤ O₄` (complementary boundary derivative at one amplitude) is
**false** and is removed. The exact pair `f_A = (2,1,1,2)`, `f_B = (1,2,2,1)` shares
`P_f` at every order — hence shares `O₄` — while its complementary boundary derivative
differs at order `ε²`. The amplitude-resolved Jacobi matrix does **not** determine
`ψ'(0)`.

Nor is the converse claimed: a single complementary derivative measurement at one
amplitude does not resolve every endpoint fibre.

## The genuine complementary observer, O₁₀

```
O₁₀(f) :  ε ↦ ( P_f(ε), ψ'_f(0;ε) )
```

This — and **not** `(P_f(ε), P_f(−ε))` — is the datum related to the classical
inverse-string problem: `ψ(0;·)` and `ψ'(0;·)` are the two boundary responses of the
mixed Dirichlet/Neumann string.

**Exact source class for classical uniqueness:** positive finite Krein strings of fixed
total length with **no terminal stress-free interval**. The last proviso is necessary:
appending `f ≡ 0` on `[L, L']` changes neither `ψ(L)` nor `ψ'(L)` while lengthening the
window, so invisible terminal padding must be excluded by making the window length part
of the datum.

## Analytic incomparability, replacing numerical residuals

> **`O₂` and `O₅` are incomparable**, within the isotropic Ricci profile class.

**Direction 1 (same `O₂`, different `O₅`).** The exact half-shift collision:
`ψ(0;ε)` agrees identically while `ψ'_A(0;ε) − ψ'_B(0;ε) = −(3/2)ε² + O(ε³)`. The
transfer matrices therefore differ for **all sufficiently small nonzero `ε`**. This is a
statement about a power-series coefficient in exact rational arithmetic, not a numerical
residual.

**Direction 2 (same `O₅`, different `O₂`).** Constant baseline `f₀ > 0`,
`ψ₀ = cos(k(L−u))`, `k² = ε₀f₀/2`, `kL < π/2`; `ψ̃ = ψ₀e^r` with `r` interior.
Preserving the complete transfer requires `S(r) = ∫ψ₀⁻²(e^{−2r}−1) = 0`. The first-order
endpoint coefficient is governed by `J₁(f) = ∫uf`, with variation

```
J₁(f̃) − J₁(f₀) = (4/ε₀)∫(Q + uQ')r du − (2/ε₀)∫u(r')² du
```

The two linearized weights are `ψ₀⁻²` and `Q + uQ'`, and — **verified symbolically** —

```
(Q + uQ')/ψ₀⁻² = Qψ₀² − uk² ,        d/du(Qψ₀² − uk²) = −2k²ψ₀² < 0
```

on a caustic-free window. The ratio is **strictly monotone**, so the weights are linearly
independent and the implicit function theorem gives an exact transfer-preserving
perturbation that changes `J₁`, hence `O₂`.

**Scope:** this construction preserves the **scalar** transfer of the isotropic Ricci
model. It is **not** extended to equality of the complete vacuum transfer matrix, which
would require preserving both polarization sectors simultaneously. The incomparability is
therefore established in the isotropic Ricci class and is not claimed for full
two-polarization vacuum transfer.

**Consistency with the rigidity theorem.** The perturbations used in direction 2 are
exactly the transfer-preserving perturbations of a constant baseline whose existence
Theorem 8.6(i) previously denied. They are consistent with the corrected rigidity
statement, which forbids only those that *also* preserve the total integrated curvature:
these change `J₁` and, by the deficit identity, strictly decrease `∫f`. See
`QUANTITATIVE_CURVATURE_RIGIDITY.md`.

## Final hierarchy

| observer | class | amplitude | exact observable | status |
|---|---|---|---|---|
| `O₀` | pp-wave | — | polynomial scalar invariants | **trivial** (all vanish, VSI) |
| `O₁` | both | fixed | one area value | `< O₂` |
| `O₂` | both | family | `A(0;ε)` for all `ε` | **`≡ O₄`**; not injective |
| `O₃` | both | fixed | `ψ'(0;ε₀)` | `≰ O₄`; one scalar |
| `O₄` | vacuum | family | `diag(P_f(ε), P_f(−ε))` | **`≡ O₂`** (corrected) |
| `O₅` | isotropic (scalar) / vacuum (full) | fixed | transfer matrix at `ε₀` | **`∥ O₂`** |
| `O₆` | both | fixed | endpoint scattering map | `≡ O₅` |
| `O₇` | both | fixed | interior `A(u)` | **complete** |
| `O₈` | vacuum | fixed | interior `A`, `σ` | `≡ O₇` |
| `O₉` | both | fixed | parallel-propagated tidal history | `≡ O₇` |
| `O₁₀` | both | family | `(P_f(ε), ψ'_f(0;ε))` | `> O₂`; classical two-spectra datum |

**Proven implications:** `O₀ < O₁ < O₂ ≡ O₄ < O₁₀`; `O₅ ≡ O₆`;
`O₇ ≡ O₈ ≡ O₉`; `O₅ < O₂+O₅`; `O₅ < O₇`.
**Incomparable:** `O₂ ∥ O₅`.
**Removed as unproved:** `O₃ ≤ O₄`; `O₄` complete.

Scalar transfer matrices in the isotropic model are distinguished throughout from full
transverse transfer matrices in vacuum.
