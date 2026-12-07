# Final Report — Publication Consistency Audit (round 3)

**Campaign:** `relativistic-observational-blindness-release-audit-2026-12-07`
**Author:** Elias De Jesús (ORCID 0009-0007-0190-9143) · 7 December 2026
**Verdict: PROCEED.**

**73/73 assertions this round; 269/269 across the three campaigns; two byte-identical
runs; clean extraction from two directories; 15 Lean theorems, 0 `sorry`, no `sorryAx`;
manuscript 27 pages, clean compile, no undefined references. Nothing pushed, merged,
tagged, released or deposited.**

---

## 1. The residual error — I contradicted myself inside one manuscript

Theorem 8.6(i) asserted that a constant profile's caustic-free fixed-transfer fibre
"contains no other profile at all." Theorem 12.2 of **the same paper** constructs
transfer-preserving perturbations of a constant baseline. Both cannot hold, and 8.6(i) is
the false one.

The error is precise: Corollary 8.3 proves `f₀` uniquely **maximizes** `∫f` *on* that
fibre. I read an extremality statement on a set as a statement that the set is a
singleton. And I had already verified the counterexample — the previous round's 24
transfer-preserving perturbations with strictly decreasing curvature are exactly the
profiles 8.6(i) denies. **The refutation was in my own logs.**

Corrected statement:

> If `f₀ > 0` is constant, its caustic-free fixed-transfer fibre contains no other profile
> **having the same total integrated curvature**; every distinct member has strictly
> smaller `∫f`. Equivalently `{f : Φ_f = Φ_{f₀}, ∫f = ∫f₀} = {f₀}`, a.e. for measurable
> `f`.

A dedicated Remark now distinguishes **three** fibres — endpoint-area; fixed-transfer
(**can be infinite**); joint fixed-transfer-plus-fixed-curvature (**the singleton**) — so
the conflation cannot recur. "Constant curvature" is clarified to mean the constant affine
curvature *profile*, not constant sectional curvature of the spacetime.

## 2. The smooth optical-compensation corollary — a previously open question, now closed

The continuity argument works, and it is short.

**Lemma.** `f_η → f` in `L¹` with a uniform bound ⟹ `C(f_η) → C(f)`, because
`‖M_{f_η} − M_f‖_∞ ≤ ‖f_η − f‖₁`, hence uniform convergence of `M`, then of `G`, then of
`C`.

**Generators.** `g_η = [2(1−χ_η) + χ_η]·φ(u/η)φ((2−u)/η)` with `φ` the standard `C^∞`
transition. All derivatives vanish at `0` and `2`; the cutoff is **identically 1 on
`[η, 2−η]`**, so `g_η = g` off a set of measure `O(η)`; `supp g_η = [0,2]` exactly.

**Corollary.** `f_{A,η} = g_η·g_η^rev`, `f_{B,η} = g_η^rev·g_η` are smooth, nonnegative,
compactly supported, **non-isometric** vacuum sandwich waves whose amplitude-resolved
endpoint-area responses agree **identically** — by the exact transfer-matrix reflection
theorem, not by quadrature — while their weighted optical contributions differ and
compensate exactly.

Convergence of the separation: `−1.4317, −1.6153, −1.7137, −1.7646` at
`η = 0.08, 0.04, 0.02, 0.01`, against the limit `−109/60 = −1.81667`.

## 3. The twelve questions

1. **Has the incorrect singleton-fibre assertion been corrected?** **Yes** — replaced by
   the same-total-curvature statement with the joint fibre written explicitly, and
   verified by construction (`ckK.py` K1a–K1d).
2. **Are the two fibres now consistently distinguished?** **Yes** — three of them, in a
   dedicated Remark, and propagated to the abstract, introduction, theorem statements,
   discussion, release notes and Zenodo description.
3. **Does the smooth optical-compensation theorem hold?** **Yes**, by the `L¹`-continuity
   lemma plus the exact reflection theorem. The numerics illustrate it; the proof is
   analytic.
4. **Are the smooth witnesses genuinely non-isometric vacuum sandwich spacetimes?**
   **Yes** — nonnegative, not identically zero, support exactly `[0,4]`, palindromic,
   distinct (certified by differing optical coefficients), so Corollary 3.3 applies under
   the attributed Holland–Sparling residual group.
5. **Have all obsolete scope statements been removed?** **Yes.** The compact-support
   requirement, the "verified numerically at `N = 4,5`" basis, and the open-question
   wording for the smooth extension are gone. A textual sweep for nine specific outdated
   phrases returns zero hits outside clearly marked retractions.
6. **Is the observer hierarchy internally consistent?** **Yes.** `O₂ ≡ O₄`; `O₃ ≤ O₄`
   removed; `O₁₀` introduced with its source class; incomparability confined to the
   isotropic Ricci class; and the direction-2 perturbations are explicitly reconciled with
   the corrected rigidity statement.
7. **Are the Jacobson claims properly qualified?** **Yes** — "leading-order
   affine-weighted boost-energy integral", "assigned area-associated entropy response",
   "exact finite-window optical focusing". "Equal Clausius heat flux" is gone, and the
   six not-claimed items are listed.
8. **Final verification totals and Lean coverage?** 94 / 102 / **73** = **269**
   assertions, reported per campaign and separate from the antecedent repository's own
   verification. **15** Lean theorems, all in `lean/BoundaryBlindness.lean`, no double
   counting, 0 `sorry`, no `sorryAx`, audit inlined.
9. **Final manuscript page count?** **27 pages.**
10. **Candidate commit and archival paths?** No commit is created — nothing is staged or
    pushed. Candidate release `v1.1.0` of `innerlightr-wq/sturmian-horizon-focusing` as a
    separately versioned extension; archival package at
    `~/Downloads/relativistic-observational-blindness-v1.1.0/`.
11. **Does the clean-extracted archive reproduce?** **Yes** — 73/73 from the extracted
    root and from `/`.
12. **Any substantive mathematical blockers left?** **No.** Open items are secondary and
    stated as open: optimality of the coercivity constant on the constrained fibre;
    complete classification of endpoint-degenerate pairs; extension of rigidity past the
    endpoint jet; numerical stability of interior reconstruction.

## 4. The four retractions, all in the manuscript body

1. The optical-split uniqueness conclusion (§11.2) — **non sequitur**.
2. `O₄` completeness (§12) — **`O₂ ≡ O₄`**.
3. `O₃ ≤ O₄` (§12) — **removed**.
4. The singleton fixed-transfer fibre (§8) — **corrected**, with the contradiction against
   Theorem 12.2 noted.

## 5. Preservation and hygiene

| | status |
|---|---|
| three earlier/current workspaces | preserved; manifests verify |
| published `v1.0.0` | clean tree at `51c0f02`, tag intact, nothing staged |
| `feature/balance-contrast-bound` | untouched, unmerged |
| GitHub–Zenodo webhook | none; checked read-only, unmodified |
| SAT metadata corrections | left outside this campaign |
| package contents | no credentials; no private absolute paths in the manuscript or notes; no third-party material redistributed |
