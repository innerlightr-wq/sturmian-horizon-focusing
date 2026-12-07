# Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves

**Campaign:** `relativistic-observational-blindness-final-2026-12-07`
**Author:** Elias De Jesús (ORCID 0009-0007-0190-9143) · 7 December 2026
**Status:** complete. **102/102 assertions pass**; two runs byte-identical;
clean-extraction test from two working directories; **13 Lean theorems, 0 `sorry`, no
`sorryAx`**; 
**nothing pushed, tagged, released or deposited.**

---

## 0. The headline, stated honestly

Two findings dominate this report, and one of them cuts against an earlier draft.

**The result.** Within exact plane-wave solutions of Einstein's equations there is a
precise, measurable gap between what two cross-sections can carry and what an interior
history can. Two **non-isometric** exact solutions can agree on the endpoint area at
*every* amplitude, on the affine-weighted Clausius heat flux, on the horizon entropy
change, and on the fixed-cut displacement memory — while an interior area history
determines the source **pointwise**. The two endpoint observers one might expect to differ
— Ricci and vacuum — turn out to have *identical* fibres. And a constant-curvature
baseline is **rigid** where every nonconstant baseline admits large degeneracy families.

**The correction.** An earlier draft presented the residual Brinkmann isometry group as
"derived rather than cited". It is **Holland–Sparling, arXiv:2405.12748, Theorem 7**, in
greater generality than I derived it. Worse for any non-classifiability framing, the *same
paper's* **Theorem 8** proves plane-wave isometry admits **no complete Borel invariant at
all**, via vacuum families encoding the Bernoulli shift (following
Panagiotopoulos–Sparling–Christodoulou, Phys. Rev. Lett. **131**, 171402). That is
strictly stronger than anything here, and the qualitative claim "plane waves are not
classifiable by observables" belongs to that work.

What survives is the **quantitative and constructive complement**: *which* explicitly
specified observables fail, on *which* explicit pairs, by *how much*, which memory
components survive, and what suffices instead. See `PRIOR_ART_FINAL.md`.

---

## 1. Theorem C — the two endpoint observers have identical fibres

Let `P_f(z) = ψ_f(0;z)` for `ψ'' = −(z/2)fψ`, `ψ(L)=1`, `ψ'(L)=0`, and

```
O_R(f) = P_f(z)²          (isotropic Ricci endpoint area)
O_W(f) = P_f(z)P_f(−z)    (fixed-polarization vacuum endpoint area)
```

> **Theorem C.** For `0 ≤ f ≤ a` continuous, not identically zero:
> `O_R(f) = O_R(g) ⟺ P_f = P_g ⟺ O_W(f) = O_W(g)`.

The proof runs: order `≤ 1/2` (and the bound is *attained* — `J_m(a) = a^mL^{2m}/(2m)!` is
not an estimate but the exact value on the constant profile, with domination for
`0 ≤ f ≤ a` immediate from nonnegativity); all zeros real and positive by the energy
identity `∫|ψ'|² = (z/2)∫f|ψ|²`; Hadamard with `deg g ≤ 1/2` forcing a genus-zero product
with **no exponential factor**; and then `O_W = ∏(1−z²/r_k²)` determining `{r_k²}`, hence
`{r_k}` by positivity, hence `P_f`.

**Steps 1–3 are classical Krein-string theory and are attributed.** Step 4 — that the
*even* product determines `P_f`, so two physically different observers coincide — is the
contribution.

Verified exhaustively in the discrete case: **21 (alphabet, length) cases, 20182 words,
identical set partitions**, exact over `ℚ`, with genuine collisions in 9 of the 21.

**Consequence:** every sharp ambiguity modulus of the published antecedent transfers
verbatim to the vacuum observer. **Failure mode:** for sign-indefinite profiles
`O_W(f) = O_W(−f)` *identically* (verified to `0.00×10⁰`) while `O_R(f) ≠ O_R(−f)`, so the
vacuum observer is strictly coarser and Theorem C is **false** there. Nonnegativity is not
cosmetic.

## 2. Theorem D — the interior area history determines the vacuum profile

The optical identities `θ' = −½(θ²+δ²)`, **`δ' = −εf − θδ`** and **`(Aδ)' = −εAf`** give

```
f(u) = − (Aδ)'(u) / (ε A(u)) ,      δ = +√(−2θ' − θ²) ,     θ = (log A)' .
```

> **Theorem D.** For `ε > 0` fixed and `f ≥ 0` continuous, the complete interior area
> trajectory determines `f` uniquely on any caustic-free interval.

Using `(Aδ)'` rather than `δ' + θδ` **avoids dividing by `δ`**, so terminal null intervals
cause no breakdown — verified on a profile with `f ≡ 0` on `[0.6,L]`, where the formula
returns exactly `0.00×10⁰`.

**Identifiability is not stability, and the limitation is quantified rather than
footnoted.** Two mechanisms: the square root near `δ = 0` (error rising
`2.2×10⁻⁴ → 3.6×10⁻²` as the window approaches the cut), and the differentiation stencil —
at a *fixed* grid, `m=1` versus `m=16` differs by a factor of **1300**. A refinement found
by this test rather than assumed: the ill-conditioning occurs wherever `δ → 0`, **including
interior junctions**, not only at the cut.

## 3. Theorem F — the constant-curvature rigidity dichotomy

The complete fixed-amplitude transfer matrix is fixed by `ψ(0)`, `ψ'(0)` and `∫ψ⁻²`.
Perturbing `ψ̃ = ψe^r` with `r` interior leaves the endpoint jet untouched automatically
and leaves exactly two scalar constraints: `(S) ∫ψ⁻²(e^{−2r}−1) = 0` and
`(T) 2∫Qr' + ∫(r')² = 0`.

**The criterion.** The linearized weights are `ψ⁻²` and `Q'`, and
```
(ψ''ψ − (ψ')²)' = −(ε₀/2) f' ψ²
```
so they are proportional **iff `f` is constant**. Hence:

> **Theorem F.** For constant `f₀ > 0` on a caustic-free window, the *only* interior
> perturbation preserving both the complete fixed-amplitude transfer matrix and the total
> integrated curvature is `r ≡ 0`.
>
> **One-sided corollary.** For any nontrivial such `r`, the total integrated curvature
> **strictly decreases**.

The proof uses `e^{−2r} ≥ 1 − 2r` to get `∫ψ⁻²r ≥ 0` from (S), after which (T) reads
"two nonnegative quantities sum to zero". Tested adversarially over **24** constructed
perturbations with `max|r|` up to `0.133`: zero violations, every curvature change
negative.

> **The dichotomy.** Constant curvature ⟹ **rigid**. Every nonconstant base ⟹ families of
> arbitrarily large finite dimension — constructed with 2 and 3 free parameters,
> constraints solved to `10⁻¹⁸`, profile moving `0.24`–`0.31` in sup norm (≈10%) while
> staying strictly positive, so NEC holds throughout.

The antecedent campaign had found the constant-curvature case only as a numerical solver
obstruction. It is now a theorem with a sharp one-sided corollary — **the strongest
candidate for a new result in this campaign.**

## 4. Memory: exactly which component is blind

`ΔA = 1 − c₂₂²`, one entry of a unimodular matrix. Because the witnesses are palindromes,
`τΦ = Φ` forces `c₁₁ = c₂₂`, so the **fixed-cut displacement is blind too**, and
`det Φ = 1` then shares the off-diagonal *product*. What differs is **velocity memory**
`c₂₁` (`4.3×10⁻⁵ → 9.6×10⁻²`). With `bc = d²−1`, the modulus `√|d²−1|` is fixed by the
area while `ξ = ½log|b/c|` is free — `ξ` is exactly the hidden datum, differing by
`10⁹`–`10¹⁰` times the shared-datum residual, and growing with the drive. **`ξ` is not a
physical rapidity.**

## 5. The hierarchy is not a total order

Ten observers, `O₀` (polynomial scalar invariants, trivial by VSI) through `O₉` (full
parallel-propagated tidal history). Established: `O₅ ≡ O₆` (Theorem G), `O₇ ≡ O₈ ≡ O₉`
(complete), `O₄` complete (two-spectra, attributed).

> **`O₂` and `O₅` are incomparable**, with witnesses on *both* sides of the same pair: the
> half-shift sandwich pair has the same `O₂` (`7.6×10⁻¹⁴` at every amplitude) and different
> `O₅` (`9.6×10⁻²`, ratio `1.3×10¹²`); the fixed-amplitude family of §3 has the same `O₅`
> (`10⁻¹²`) and different `O₂` (`10⁻⁶`).

The brief's instruction not to assume a total ordering is therefore not merely honoured but
**verified to be necessary**.

## 6. Optical identities and the Jacobson scope

Exactly: `−log A(0) = ∫_0^L u(R_kk + σ² + ½θ²)du`. In the isotropic class, sharing the
endpoint area *and* the first curvature moment forces sharing the weighted nonlinear
expansion `∫uθ²du`.

**In the vacuum class the weighted split is a tautology.** Since `θ² + δ² = −2θ'`, the
integrand is `−uθ'`, which integrates straight back to `−log A(0)`. So the split carries
**no information beyond `A(0)`** and no separation of the shear and expansion parts can be
engineered for *any* family. The brief asked for this to be reported rather than forced if
the terms turned out invariant; they are, and now there is a mechanism.

On Jacobson: the affine-weighted Clausius flux **agrees** for the witness pair to
`1.3×10⁻¹⁵`, because both palindromes share the first moment; separation appears only at
the second affine moment, which the Clausius relation does not use. The exact integrated
identity is **not** a finite-window Clausius relation — it contains `½∫uθ²`, which has no
counterpart in the leading-order balance — and the two are not equated. **No claim** about
a microscopic origin of gravity, entanglement entropy, entropy production, or any
contradiction of Jacobson's results. The Einstein equation holds exactly in both witness
spacetimes and is what generated them.

## 7. Weak-drive sensitivity

`δ = ε∫_u^L f + O(ε³)` while `θ = O(ε²)`, so

```
−log A(0;ε) = (ε²/2) ∫_0^L u ( ∫_u^L f )² du + O(ε⁴)
```

confirmed by the *constancy of residual/`ε⁴`* across a fourfold amplitude range. This
**reproduces the antecedent's** `2J₂ − J₁² = −2∫uM(u)²du` from an independent derivation —
a cross-check between the two campaigns. The shear is first order while the area deficit
is second: a directional deformation is detectable where the collective area response is
still quadratically small. This is a statement about **perturbative orders of different
observables**, not about rates of physical time.

## 8. What is NOT claimed

- No new solution of the plane-wave equivalence problem; the residual group is
  Holland–Sparling Thm 7 and the Karlhede/Cartan solution is Milson–McNutt–Coley.
- No non-classifiability priority; Holland–Sparling Thm 8 is stronger and prior.
- Vanishing polynomial scalar invariants do **not** imply flatness; non-polynomial
  (Cartan) invariants need not vanish (Coley–Hervik–Pelavas).
- The parallel radiation direction `k` is **not** the focusing congruence; contracting on
  `k` gives zero in both classes.
- Theorem D does not reconstruct arbitrary vacuum curvature from one scalar function, and
  fails if the polarization rotates or `f` changes sign.
- Theorem G concerns the **endpoint** scattering map only; interior trajectories of the
  §3 family *do* differ.
- Fixed-amplitude transfer equality does **not** imply equality at other amplitudes.
- The isotropic realisation is conformally flat **pure radiation**, not a vacuum
  gravitational wave.
- Nothing bears on quantum gravity, Bell inequalities, or emergent spacetime.

## 9. Verification

| | |
|---|---|
| assertions | **102/102**, every printed assertion a computed boolean |
| determinism | two runs, **8/8 logs byte-identical** |
| clean extraction | passes from the extracted root and from `/` |
| Lean | 13 theorems, core-only, 0 `sorry`, **no `sorryAx`** (audit inlined in source) |
| manifest | SHA-256, verifies, no volatile entries |
| exactness | every exact identity is symbolic or exact-rational; **numerical agreement is never used to establish an exact identity** |

## 10. Release

**A separately versioned extension** of `sturmian-horizon-focusing`, suggested `v1.1.0`,
with the attribution correction carried in the manuscript introduction. Nothing pushed or
deposited; author approval required. See `RELEASE_DECISION.md`.
