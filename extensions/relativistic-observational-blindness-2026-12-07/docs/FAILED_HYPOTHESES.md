# Failed Hypotheses, Errors Made, and Refutations

Recorded in full, including errors made and caught during this campaign. A campaign that
reports only its successes is not auditable.

## 1. The originality error, and the most important correction

**I presented the residual Brinkmann isometry group as "derived rather than cited",**
justifying it on the grounds that Blau's lecture notes give only the hedged statement that
a plane wave is "specified *almost* uniquely by `A_ab(u)`".

**That was wrong, and the brief had listed the relevant paper.** Holland & Sparling,
arXiv:2405.12748, **Theorem 7** states the classification exactly — isometric iff
`ū = a(u−u₀)` with `a²γᵀp̄γ = p` for constant `γ ∈ O(n)` — for general `n` and general
matrix profiles, which is *more general* than what I derived. My symbolic derivation is an
independent re-derivation and nothing more.

Worse for the framing: the **same paper's Theorem 8** proves plane-wave isometry admits
**no complete Borel invariant at all**, via vacuum families encoding the Bernoulli shift
(following Panagiotopoulos–Sparling–Christodoulou, PRL **131**, 171402, 2023). That is a
*stronger* non-classifiability statement than anything in this campaign. The qualitative
claim "plane waves are not classifiable by observables" is theirs.

**Fix:** `NONISOMETRY_AUDIT.md` now opens with the attribution, Theorem B is reclassified
as a corollary of an established classification, and `PRIOR_ART_FINAL.md` records both
theorems prominently. The lesson is that I should have fetched a paper the brief named
*before* writing a derivation that competes with it.

Similarly, Steps 1–3 of Theorem C are classical **Krein-string** facts (order `≤ 1/2`,
real positive zeros, genus-zero product, Krein's correspondence), not new; only Step 4 is.
`IDENTICAL_FIBRE_PROOF.md` now says so up front.

## 2. The 9m40 → 1.2s performance error

My first `fpC.py` used an O(n²) double loop for each application of the Volterra operator
with `n = 4000` — 16 million operations per application, up to 17 applications, with **no
caching**. It ran for 9 minutes 40 seconds and was killed twice.

The fix is a one-line mathematical rearrangement:
`(Kg)(u) = ∫_u^L t·fg dt − u∫_u^L fg dt`, i.e. two **suffix cumulative sums**, which is
O(n). Runtime: **1.2 seconds**.

Compounding this, three successive patch attempts silently failed to apply because I was
chaining string replacements against text I had already changed. I confirmed the file
still contained the O(n²) loop only after inspecting it directly. **Lesson: inspect, don't
assume a patch landed; and rewrite the file when the patch chain gets long.**

## 3. The grep buffering misdiagnosis

When the script produced no output under `python -u ... | grep | head`, I briefly treated
this as a hang before the first `print`. It was **`grep` block-buffering when piped**.
Redirecting to a file showed the script was running normally. No code was wrong; my
instrumentation was.

## 4. Theorem D: the classic noise-dominated-differentiation trap

My first round trip reported relative errors of **4 to 8** — i.e. total failure — and I
first suspected an indexing bug. The block was correct in isolation. The real cause: I
used the **narrowest possible differentiation stencil** (`m = 1`) on the **finest** grid
(`n = 24000`), where the second-difference roundoff floor is `macheps/h² ≈ 6×10⁻⁸`.

Measured, at the *same* grid:

| stencil | effective `H` | max abs error |
|---|---|---|
| `m = 1` | `4.2×10⁻⁵` | `4.9×10⁻¹` |
| `m = 16` | `6.7×10⁻⁴` | `3.8×10⁻⁴` |

A factor of **1300**, from the stencil alone. Refining the integration grid without
widening the stencil makes the result *worse*. This is now reported as finding **D4a2**
rather than hidden, because it is the honest content of "identifiability is not
stability".

A **genuine refinement** came out of the same investigation: the terminal-null profile
still failed on `[0.1, 0.9]` after the stencil fix, because `δ → 0` at the **interior
junction** `u = 0.6`. So mechanism (b) is not confined to the observation cut — it occurs
wherever the shear vanishes. That is now assertion **D2c**.

## 5. Checkpoint F: four successive numerical failures

- **Newton diverged**, `exp` overflowed. Added step damping and a clamp.
- **Perturbation scale wildly wrong**: narrow bumps make `r'' ∼ 2K/w² ≈ 1660`, so `f̃`
  swung by **200** against a base of 2. Fixed by widening the bumps and scaling amplitudes
  as `w²`.
- **`N = 5` stalled** at `1.6×10⁻⁸` with *more* iterations not helping — a near-singular
  Jacobian for a symmetric bump arrangement against a near-symmetric base. Jittering the
  centres fixed `N = 5` and broke `N = 6`.
- **I then misdiagnosed the floor as quadrature error** and refined the grid from 4000 to
  16000. It did **not** help, which refuted my own diagnosis. The actual mechanism is F1d
  itself: the `2×2` determinant is controlled by the variation of `ψ''ψ−(ψ')²` between the
  two solve bumps. Choosing the outermost pair made things *worse* (all `N` stalled at
  `~10⁻⁹`).

**Resolution, and the honest one:** I stopped forcing `N = 6`. The rigorous content is the
**symbolic** independence F1d; the numerics are illustrative. The campaign reports `N = 4`
and `N = 5` at residuals `10⁻¹⁸`–`10⁻¹⁹`, with a conditioning note stating that the
particular bump basis degrades at larger `N` and that the dimension claim rests on F1d.

## 6. Interpolation bias in the amplitude sweep

My first sweep showed the fixed-amplitude family separating by `1.2×10⁻⁵` **at the
construction amplitude**, where it should agree. Cause: `f̃` was sampled by
nearest-neighbour lookup on the construction grid while the base `f` was evaluated
analytically — an `O(h) ≈ 1.7×10⁻⁴` bias applied to only one side. Treating both
identically (linear interpolation from the same grid) gives `9.96×10⁻¹³` at `ε₀`.

I also added the observation that **no integration is needed at `ε₀` at all**: `r` vanishes
near `u = 0`, so `ψ̃(0) = ψ(0)e^{r(0)} = ψ(0)` identically.

## 7. The factor-of-2 shear error

In `fpH.py` I applied `σ² = ½δ²` **twice**, giving `∫uσ²` half its correct value and
breaking the vacuum identity by exactly a factor of 2 (`0.01544` vs `0.00774`). Caught by
the identity check itself, which is what that assertion is for.

## 8. Two Lean theorems that compiled with `sorryAx`

`lean BoundaryBlindness.lean` exited **0**, with no error, while `sq_inj_pos` and
`support_forces_unit` depended on **`sorryAx`** — both `grind` calls had failed silently.
This is the second campaign in which this has happened.

Caught only by the inlined `#print axioms` audit. Replaced with explicit proofs via
`(r−s)(r+s) = r²−s²` and `(a−1)L = 0` together with `Int.mul_eq_zero`. **The audit is now
part of the source file**, so it cannot be skipped.

## Hypotheses refuted (by me, against my own expectations)

- **The vacuum weighted optical split does not separate anything.** I set out to find a
  family where `∫uσ²` and `½∫uθ²` differ individually while summing to the same `−log A(0)`.
  No such family exists: `θ²+δ² = −2θ'` makes the weighted sum a **tautology** equal to
  `−log A(0)` identically. The brief explicitly asked for this to be *reported* rather
  than forced if the terms turned out invariant; they are, for a structural reason.
- **The vacuum observer is not strictly coarser** than the Ricci observer on nonnegative
  profiles. The antecedent campaign refuted my expectation numerically; this campaign
  proves the fibres identical (Theorem C).
- **Theorem G is not a new theorem.** I had it provisionally as a result; it is two lines
  from the constancy of the tangent norm, and is now classified as a direct consequence.

## Carried forward, unresolved

- Exhaustiveness of the palindromic classification beyond `n = 9` (3 exceptions at `n = 8`
  killed the arbitrary-power family in an earlier campaign).
- Non-palindromic degenerate pairs — would break `c₁₁ = c₂₂` and give displacement-memory
  blindness too.
- Whether Theorem F extends to perturbations that move the endpoint jet.
- Stable recovery, as opposed to identifiability, in Theorem D.
- The odd-prime injectivity conjecture remains open and was deliberately **not** pursued.


---

# Final review round (release audit)

## 9. The optical-split non-sequitur — my worst reasoning error in this work

I proved the identity `−log A(0) = ½∫uδ² + ½∫uθ²`, observed that the integrand is `−uθ'`
and integrates straight back to `−log A(0)`, and concluded that the **individual** terms
must therefore agree for endpoint-equivalent profiles — calling the split "a tautology
carrying no information" and asserting that "no separation can be engineered for *any*
family."

**Equality of a sum does not give equality of the parts.** The identity constrains
`S + E`; it says nothing about `S` and `E` separately. I had the correct identity and drew
a conclusion it does not support, then presented the non-sequitur as a *finding* —
"reported as found, not forced" — which made it more persuasive than it deserved.

The counterexample is explicit and small: `f_A = (2,1,1,2)`, `f_B = (1,2,2,1)` on four
unit intervals give `E_A − E_B = −109/60 · ε⁴` with identical endpoint areas. My numerical
check had found `S_A ≈ S_B` and `E_A ≈ E_B` to `10⁻⁶` at `ε = 2` for the *smooth* witness
pair — which I read as confirmation, when in fact an `O(ε⁴)` difference in that
configuration was simply below what I was looking at. **A numerical check that agrees with
a false conclusion is worse than no check.**

## 10. `O₄` is not two-spectra data

I identified the amplitude-resolved endpoint Jacobi matrix with the classical two-spectra
datum and concluded `O₄` is complete. But in the fixed-polarization class that matrix is
`diag(P_f(ε), P_f(−ε))` — its content is `P_f` alone, so `O₂ ≡ O₄` and neither is
injective. I then compounded it by asserting `O₃ ≤ O₄`, which my own half-shift witness
refutes. **I reasoned from the words "two boundary responses" to "two spectra" without
checking what the matrix actually contains.**

## 11. Three process failures in this round

- **`pkill -f ckA.py` killed its own shell**, because the heredoc I was writing contained
  the string `ckA.py`. The file was never written and the old version ran for 9½ minutes.
  Never `pkill -f` on a pattern that appears in the current command line.
- **`grep` block-buffering** led me to report a hang before the first `print`, for the
  second time in this project. Redirect to a file; do not pipe through `grep` when
  diagnosing progress.
- **A 9m30 sympy `Piecewise`/`Max` integration** became **0.037 s** with plain
  per-interval polynomial arithmetic over `Fraction`. The same lesson as the earlier
  O(n²) Volterra incident: choose the representation before optimising the loop.

## 12. Corrections of overstatement, not error

- The vacuum reconstruction uses **three** derivatives of `A`, not "the same two" as the
  Ricci formula. I had counted the square root as free.
- The `(Aδ)'` form avoids **explicit** division by `δ`; I wrote as if it removed the
  instability, which it does not.
- Holland–Sparling Thm 8 is **separate and broader**, not "strictly stronger than anything
  in this campaign" — a Borel statement about the isometry relation does not answer
  observer-specific questions.
- `log|c₁₂/c₂₁|` is **dimensionally ill-formed**; `Φ` acts on `(X, X')`.
- I conflated the **final velocity** with the **change** in relative velocity.
- Prop. 9.1's initial-data list omitted `v(0)`, `κ`, the affine normalisation and the
  window length.
- Ref. [1] cited the DOI of my own **Boolean** paper for the horizon antecedent.
- Ref. [11] attributed Tourigny's paper to **Eckhardt and Kostenko**.
- "Every assertion in this paper is machine-checked" was false as written.

## 13. An open problem that was not open

I listed the **existence** of non-palindromic endpoint-degenerate pairs as open. It was
already established in the antecedent. And the motivation I gave for wanting them — that
they would break `c₁₁ = c₂₂` and so give displacement-memory blindness — is wrong:
**cyclic exchange preserves the trace unconditionally**, so non-palindromicity alone does
not give unequal fixed-cut displacement. Both the problem and my reason for posing it were
mistaken.


---

# Final consistency audit round

## 14. I contradicted myself inside one manuscript

Theorem 8.6(i) asserted that a constant profile's fixed-transfer fibre "contains no other
profile at all." Theorem 12.2 of **the same paper** constructs transfer-preserving
perturbations of a constant baseline. Both cannot be true, and 8.6(i) is the false one.

The source of the error is precise: Corollary 8.3 proves the constant profile uniquely
*maximizes* `∫f` **on** the fixed-transfer fibre. I read an extremality statement on a set
as a statement that the set is a singleton. The correct conclusion is about the **joint**
fibre `{Φ_f = Φ_{f₀}} ∩ {∫f = ∫f₀}`.

What makes this worse than an isolated slip: I had *already verified* the counterexample.
The previous round's F2c constructed 24 transfer-preserving perturbations of a constant
baseline and measured their curvature strictly decreasing. Those are exactly the profiles
whose existence 8.6(i) denies. **I had the refutation in my own logs and did not connect it
to the claim.** Three fibres are now distinguished explicitly in the manuscript so the
conflation cannot recur.

## 15. Two predicate errors of my own in this round

- My smooth-witness check required `f_A > 0` at *every* interior point. But
  `f_A = g·g^rev` necessarily **vanishes at the junction**, since `g` vanishes at its own
  endpoint. The support condition in the non-isometry corollary is about the **closure** of
  `{f ≠ 0}`, which is unaffected. The predicate was wrong, not the construction.
- Worse, the adjacent line in the same block *did* exclude the junction while the zero-scan
  did not, so the two tests disagreed with each other. The scan was flagging the very point
  the claim exempts.

## 16. A cutoff that converged far too slowly to show anything

My first smooth generator used `p_η(x) = exp(−η/(x(2−x)))`, which tends to 1 pointwise but
so slowly that at `η = 0.05` it still suppressed the profile to `0.77` at `x = 0.1`. The
optical coefficients came out at 17–63 against a limit of 84.4, and the separation at
`−0.26` against `−1.82`. Replacing it with `φ(x/η)φ((2−x)/η)` for the standard `C^∞`
transition — **identically 1 on `[η, 2−η]`** — gave `−1.43, −1.62, −1.71, −1.76`,
converging visibly to `−109/60`. The analytic argument was never in doubt; my illustration
of it was useless.
