# Correction Ledger

Every change made in this revision round, with its status and evidence.

## Mandatory mathematical corrections

| # | location | error | correction | evidence |
|---|---|---|---|---|
| **1** | §11.2, old Prop. 11.1 | Concluded from `S+E = −log A(0)` that the **individual** weighted shear and expansion terms must agree for endpoint-equivalent profiles. **A non-sequitur**: equality of a sum does not give equality of the parts. | Proposition replaced by the **optical compensation theorem**: `E_A − E_B = −(109/60)ε⁴`, `S_A − S_B = +(109/60)ε⁴`. The identity itself is retained. | `ckA.py` A3a–A4b, exact over ℚ |
| **2** | §12 | Identified `O₄` (amplitude-resolved endpoint Jacobi matrix) with the classical **two-spectra** datum and concluded `O₄` is **complete**. Wrong: in the fixed-polarization class the Jacobi matrix is `diag(P_f(ε), P_f(−ε))`, whose content is `P_f` alone. | **`O₂ ≡ O₄`**, neither injective. New observer `O₁₀ = (P_f(ε), ψ'_f(0;ε))` is the genuine two-spectra datum, with its source class stated. | `ckBC.py` B1a–B2b |
| **3** | §12 | Asserted `O₃ ≤ O₄`. | **Removed.** The exact half-shift pair shares `O₄` while `ψ'(0)` differs at order `ε²`. | `ckBC.py` B2a |

## Strengthenings

| # | location | change | evidence |
|---|---|---|---|
| **4** | §8 | Rigidity: **compact-support hypothesis removed**. `r(0)=r'(0)=r(L)=r'(L)=0` follow from transfer equality plus terminal normalization, so the theorem covers the whole caustic-free fixed-transfer fibre. | `ckBC.py` C1 |
| **5** | §8 | New **exact curvature-deficit identity** `(ε₀/2)∫(f₀−f) = ∫(r')² + k²∫(e^{−2r}−1+2r)/ψ₀²`, both terms nonnegative ⟹ the constant profile **uniquely maximizes** integrated curvature in its fibre. | `ckBC.py` C2a–C2c |
| **6** | §8 | New **quantitative** bound `∫(f₀−f) ≥ (2π²/ε₀L²)∫(log(ψ/ψ₀))²`, with the constant explicitly **not** claimed optimal. | `ckBC.py` C3a–C3c |
| **7** | §8 | Dichotomy part (ii): the **implicit function theorem argument written out** — `g = ψ²Q'` strictly monotone where `f' ≠ 0`, disjointly supported concentrated bumps, nonzero `2×2` minor, `(N−2)`-dimensional zero set, distinctness, admissibility. | `ckDH.py` D1a–D3 |
| **8** | §6 | Memory extended beyond palindromes via **unconditional cyclic trace equality** `tr(QP) = tr(PQ)`. | `ckDH.py` E1a–E1c; Lean `trace_cyclic` |

## Corrections of statement

| # | location | error | correction |
|---|---|---|---|
| **9** | §6, Eq. (14) | `log|c₁₂/c₂₁|` is **dimensionally ill-formed** (`Φ` acts on `(X,X')`). | Reference length `ℓ₀`: `ξ = ½log|c₁₂/(ℓ₀²c₂₁)|`; branches and the zero-product case handled explicitly. |
| **10** | §6 | Conflated the **final velocity** with the **change** in relative velocity. | `ΔV = c₂₁X₀ + (c₂₂−1)V₀`, with five distinct memory notions tabulated. |
| **11** | §9, Prop. 9.1 | Initial-data list omitted `v(0)`, `v'(0)`/`κ`, the affine normalization and the window length. | All six requirements stated; the flat-cut hypothesis is identified as what lets `κ` be dropped. |
| **12** | §10 | Said the vacuum reconstruction uses "the same two derivatives" of `A`. | It uses **three** (`θ`, `θ'`, then `(Aδ)'`) against two for `R_uu`. |
| **13** | §10 | Overstated that the `(Aδ)'` form removes the instability at vanishing shear. | It avoids **explicit** division by `δ` only; the square root remains, and the measured degradation is reported. |
| **14** | §4 | Theorem stated for **continuous** profiles. | Extended to **bounded measurable** nonnegative profiles, matching the antecedent's class, with the proof's hypotheses checked. |
| **15** | §4 | Discrete positive-root property rested on a finite polynomial **census**. | Replaced by the discrete **energy identity with derivative jumps**, `∫|ψ'|² = (ε/2)Σw_iψ(x_i)² − ψ'(0)ψ(0)`, giving every `n`. |
| **16** | §13 | Holland–Sparling Thm 8 described as "strictly stronger than anything in this paper". | Described as a **separate and broader** classification result; it is explicitly **not** asserted to subsume the observer-specific theorems. |
| **17** | §13 | Open problem listed the **existence** of non-palindromic degenerate pairs. | Removed — already established in the antecedent. Only the **complete classification** remains open, and cyclic-exchange trace equality is noted. |
| **18** | §1.4, §14 | "Every assertion in this paper is machine-checked." | Replaced by five explicitly distinguished evidence types. |
| **19** | Ref. [1] | Cited `10.5281/zenodo.24909194` for the horizon antecedent. **That DOI is the author's Boolean solution-space paper** (verified by direct Zenodo API query: title, type "Technical note", empty version field). | Cited by **verified GitHub release** `v1.0.0`, commit `51c0f021…`, with the misattribution explicitly withdrawn. **No DOI invented.** |
| **20** | Ref. [11] | arXiv:1101.2989 attributed to **Eckhardt and Kostenko**. | It is by **Yves Tourigny** alone, Inverse Problems **27** (2011) 085008 — verified against the arXiv record. |
| **21** | AI disclosure | Did not mention this review round. | Updated: the two substantive errors, the proposed counterexample and deficit identity, and the independent verification. |

## Not done, and why

| item | status |
|---|---|
| Smooth extension of optical compensation (A4) | **Recorded, not claimed.** The fourth-order coefficient is `L¹`-continuous, but the smoothing must preserve the half-shift structure *exactly* for endpoint equivalence to survive, and that construction is not carried out. Per the brief, publication is not delayed for it. |
| Infinite-dimensional version of the nonconstant family | Not claimed; only the finite-dimensional IFT is invoked, with `N` arbitrary. |
| Optimality of the Poincaré coercivity constant | Open, and stated as open. |
| Extension of rigidity to perturbations moving the endpoint jet | Open, and stated as open. |


---

# Final consistency audit (round 3)

## Mandatory correction

| # | location | error | correction | evidence |
|---|---|---|---|---|
| **22** | Thm 8.6(i) | "its caustic-free fixed-transfer fibre contains **no other profile at all**." **False**, and *internally contradicted by Theorem 12.2 of the same manuscript*, which constructs transfer-preserving perturbations of a constant baseline. Corollary 8.3 proves only that `f₀` uniquely **maximizes** `∫f` on that fibre. | Replaced: the fibre contains no other profile **having the same total integrated curvature**; every distinct member has strictly smaller `∫f`. Formally the **joint** fibre `{f : Φ_f = Φ_{f₀}, ∫f = ∫f₀} = {f₀}`, a.e. for measurable `f`. | `ckK.py` K1a–K1d |

## New result closing a stated open question

| # | content | evidence |
|---|---|---|
| **23** | **Corollary (smooth optical compensation).** `C(f)` is `L¹`-continuous on uniformly bounded families (Lemma: `‖M_{f_η}−M_f‖_∞ ≤ ‖f_η−f‖_1` ⟹ uniform convergence of `M`, then `G`, then `C`). Smooth generators `g_η` with all derivatives vanishing at `0, 2`, positive on `(0,2)`, `→ g` in `L¹`; the half-shift concatenations have **identically equal** endpoint areas by the exact transfer-matrix theorem, and `C(f_{A,η}) − C(f_{B,η}) → −109/60 ≠ 0`. Non-isometry via Cor. 3.3. | `ckK.py` K2a–K3e |

## Consistency corrections

| # | location | change |
|---|---|---|
| **24** | §8 | **Three fibres** now explicitly distinguished in a dedicated Remark: endpoint-area fibre; fixed-transfer fibre (**can be infinite**); joint fixed-transfer + fixed-curvature fibre (**the singleton**). |
| **25** | §8 | "constant curvature" clarified to mean the constant affine curvature **profile** `f₀`, **not** constant sectional curvature of the spacetime. |
| **26** | §8 | Obsolete Scope removed: it still said rigidity needs `r` of compact support, and that the nonconstant family "is verified numerically at `N=4,5`". |
| **27** | §8 | All `N` perturbation directions — not only the two used for the Jacobian minor — are stated to lie in the strict-admissibility region. |
| **28** | §1.3 | Theorem 4.2 summary: continuous → **bounded measurable**, `f` not a.e. zero. |
| **29** | §4 | Energy identity: multiplication by the **complex conjugate** made explicit, in both the continuous and discrete proofs; a.e. equality of profiles stated. |
| **30** | §10 | Reconstruction restricted to a caustic-free interval **reaching the terminal cut**, since `δ(L)=0` supplies both the sign and the constant of integration; a disconnected subinterval does not suffice. |
| **31** | §6 | `ξ` degenerate case: `d² = 1`, i.e. `d = ±1`, not `d = 1` alone; and `ξ` is an *algebraic* freedom, not a claim that every value is realized by an admissible profile. |
| **32** | §11.4 | Jacobson terminology: "leading-order affine-weighted boost-energy integral", "assigned area-associated entropy response", "exact finite-window optical focusing". "Equal Clausius heat flux" removed. Affine weight noted to agree from either endpoint, since the witnesses share mass and first moment. |
| **33** | §11.4 | Not-claimed list expanded to the six items specified, including different physical rates of time and a derivation of Einstein's equations. |
| **34** | §13.2 | Theorems 11.1 and 12.2 **removed from "computational findings"** — both now have analytical proofs. Classification of 8.2/8.3–8.4 corrected. |
| **35** | §13.2 | Two resolved questions removed from the open list (support restriction; smooth extension). Retained: optimal coercivity (now "on the constrained fibre"), complete classification of degenerate pairs, numerical stability. |
| **36** | §14 | Counts corrected: **94 / 102 / 73 = 269** reported per campaign, separate from the antecedent repository's own verification; Lean **fifteen** theorems in one file, no double counting. |
| **37** | §14 | Lean scope: does not constitute formal verification of the manuscript, the differential geometry, the quadrature, or the Einstein equations. |
| **38** | abstract, §1.3 | Smooth extension and the joint-fibre distinction added; "constant-curvature profile" wording. |
| **39** | disclosure | Updated with this round's error identification and the proposed continuity argument. |
