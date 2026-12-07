# Quantitative Curvature Rigidity

Script: `code/ckBC.py` (Checkpoint C block). Lean: `M2.rigidity_core`,
`M2.rigidity_sign`. Manuscript: Lemma 8.2, Theorem 8.3 (`thm:deficit`),
Corollaries 8.4–8.5, §8.

This strengthens the previous Theorem 8.1 in two ways: the **compact-support hypothesis
is removed**, and the obstruction becomes an **exact identity with a quantitative
consequence**.

## C1 — the support restriction is unnecessary

Let `f₀ > 0` be constant, `ψ₀ = cos(k(L−u))`, `k² = ε₀f₀/2`, `kL < π/2`. Let `f` be
another admissible profile whose positive terminal-normalized solution `ψ` has the **same
complete transfer matrix** at `ε₀`. Put `r = log(ψ/ψ₀)`. Then

| from | gives |
|---|---|
| transfer equality: `ψ(0)=ψ₀(0)`, `ψ'(0)=ψ₀'(0)` | `r(0) = 0`, `r'(0) = Q(0)−Q₀(0) = 0` |
| terminal normalization: `ψ(L)=ψ₀(L)=1`, `ψ'(L)=ψ₀'(L)=0` | `r(L) = 0`, `r'(L) = 0` |

**All four boundary values vanish as a *consequence* of the hypotheses.** Every
integration by parts below is therefore legitimate without any support assumption, and
the theorem applies throughout the caustic-free fixed-transfer fibre rather than only to
compactly supported perturbations.

## C2 — the exact curvature-deficit identity

> **Theorem.**
> ```
> (ε₀/2) ∫₀^L (f₀ − f) du  =  ∫₀^L (r')² du  +  k² ∫₀^L (e^{−2r} − 1 + 2r)/ψ₀² du
> ```
> and both right-hand terms are nonnegative.

**Proof.** From `f = −(2/ε₀)(Q' + Q²)` and `Q = Q₀ + r'`,

```
(ε₀/2)∫(f₀ − f) = ∫[ r'' + 2Q₀r' + (r')² ] .
```

`∫r'' = r'(L) − r'(0) = 0` by C1. Since `r(0) = r(L) = 0`,

```
∫2Q₀r' = −2∫Q₀'r = 2k²∫ψ₀⁻²r
```

using `Q₀' = −k²ψ₀⁻²` (verified symbolically). The transfer constraint
`∫ψ₀⁻²(e^{−2r}−1) = 0` then permits

```
2k²∫ψ₀⁻²r = k²∫ψ₀⁻²(e^{−2r}−1+2r) − k²∫ψ₀⁻²(e^{−2r}−1) = k²∫ψ₀⁻²(e^{−2r}−1+2r) .
```

**Nonnegativity:** `∫(r')² ≥ 0`; and `e^{−x} − 1 + x ≥ 0` for every real `x` with
equality only at `x = 0`, since its derivative `1 − e^{−x}` changes sign only there —
verified symbolically. Apply with `x = 2r`, and `ψ₀² > 0`. ∎

> **Corollary (rigidity and extremality).** The positive constant-curvature profile
> **uniquely maximizes** the total integrated curvature throughout its caustic-free
> fixed-amplitude transfer fibre: `∫f ≤ ∫f₀`, with equality iff `f = f₀`.

Equality forces `∫(r')² = 0`, so `r` is constant, so `r ≡ 0` by `r(0) = 0`.

### THREE FIBRES, which must not be conflated

This is where an earlier version of the manuscript went wrong. The extremality statement
above is **not** a statement that the fixed-transfer fibre is a singleton.

| | set | size |
|---|---|---|
| 1 | **endpoint-area fibre** — share `A_f(0;ε)` for all `ε` | contains the half-shift witnesses |
| 2 | **fixed-transfer fibre** — share `Φ_f` at one `ε₀` | **can be infinite, even above a constant baseline** |
| 3 | **joint** fibre `{Φ_f = Φ_{f₀}} ∩ {∫f = ∫f₀}` | **`= {f₀}`** |

The corollary is a statement about (3), obtained via an extremal property on (2). The
earlier Theorem 8.6(i) asserted that (2) is a singleton — which is false, and is
contradicted by the manuscript's own Theorem 12.2. Verified directly (`ckK.py` K1): a
nontrivial interior `r` with `S(r) = 0` gives `|Δ∫ψ⁻²| < 10⁻¹⁰` with
`max|f̃ − f₀| ≈ 0.4` and `∫f̃ − ∫f₀ < 0`.

**Corrected statement:**

> If `f₀ > 0` is constant, its caustic-free fixed-transfer fibre contains no other profile
> **having the same total integrated curvature**; every distinct profile in that fibre has
> strictly smaller total integrated curvature. Equivalently
> `{f : Φ_f = Φ_{f₀}, ∫f = ∫f₀} = {f₀}`, a.e. for measurable `f`.

### Terminology

"Constant curvature" here means the constant affine curvature **profile** `f₀` of the
scalar focusing model. It does **not** mean the Lorentzian spacetime has constant
sectional curvature — it does not; the spacetime is a plane wave.

**Explicitly:** the statement is about **positive terminal-normalized solutions on the
common observation interval**. It does not automatically extend across caustics.

## C3 — the quantitative inequality

Discarding the second nonnegative term and applying Poincaré–Wirtinger (valid because
`r(0) = r(L) = 0`, and the constant `π²/L²` is attained by `sin(πu/L)` — verified):

```
∫₀^L (f₀ − f) du  ≥  (2/ε₀) ∫₀^L (r')² du  ≥  (2π²)/(ε₀L²) ∫₀^L ( log(ψ/ψ₀) )² du
```

**The coercivity constant is NOT claimed optimal on the constrained fibre.** The equality
case of the ordinary Poincaré inequality, `r = sin(πu/L)`, need not satisfy the additional
endpoint-derivative and transfer constraints. Equation C2 is an exact **identity**;
C3 is an **inequality** obtained by discarding a nonnegative term and then applying
Poincaré. The two are kept distinct.

## The earlier one-sided statement

The previous version's corollary — that total integrated curvature strictly *decreases*
under a nontrivial transfer-preserving interior perturbation — is now the special case in
which `r` happens to have compact support. It was tested adversarially over 24 constructed
perturbations with `max|r|` up to `0.133`: every curvature change strictly negative, no
violations.

## C4 — interpretation

The antecedent's geometric-mean deficit identity

```
F_max − F(f̄) = (f̄ − √(ab))² / (4(a−b)f̄)
```

arises from a **different mathematical problem**. The commonality is only that in each
case an extremal configuration is characterized by an **explicitly nonnegative measure of
departure**. **No claim is made that the curvature-rigidity theorem follows from the
antecedent construction.**

## C5 — attribution

Searched: fixed-energy inverse-string problems; transfer-matrix extremal problems;
Sturm–Liouville variational inequalities; Riccati and optical-scalar equations; extremal
integrated-potential problems; ground-state transformations.

Every ingredient is classical: the Riccati substitution `Q = ψ'/ψ`; the ground-state
transformation `ψ = ψ₀e^r`; the inequality `e^{−x} ≥ 1 − x`; Poincaré–Wirtinger; and the
fact that `∫ψ⁻²` completes the transfer matrix by reduction of order. Fixed-energy
non-uniqueness in inverse scattering is a well-known general phenomenon and is attributed
as such.

**The specific combination — an exact deficit identity on a *fixed-transfer fibre*, with
the constant profile as the unique maximizer of integrated curvature, and a Poincaré
coercivity bound on the log-ratio — was not located in the literature reviewed.** Cautious
language is used throughout: this is the campaign's strongest candidate for an original
sharp result, not a claim of priority.
