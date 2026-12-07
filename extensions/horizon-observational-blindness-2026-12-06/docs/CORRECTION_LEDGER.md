# Correction ledger — all three campaigns

Consolidated. Nothing is silently fixed.

## Campaign I (`horizon-observational-blindness-2026-12-06`)

| # | item | outcome |
|---|---|---|
| I1 | odd-length analogue `U c U^rev` vs `U^rev c U` | **REFUTED**, 0 of 72; obstruction `tr(X[C,A])` |
| I2 | "the degenerate twin always leaves the Sturmian family" | **REFUTED**: at length 8 the twin is still balanced |
| I3 | "both targets are blind to the amplitude-resolved response" | **REFUTED**: half-window stress has `omega = 0` |
| I4 | clean factor-two homogenisation rate | **REFUTED**: ratios `2.31, 2.34, 1.01, 1.02, 2.26` |
| I5 | monotone growth of the homogenisation error in `eps` | **REFUTED**: `eps = 20` below `eps = 5` |
| I6 | contraction of the response spread over the unrestricted class | **REFUTED**: it rises and plateaus |
| I7 | exact degeneracy for overlapping Gaussians | **not exact**; residual `~ 0.51 erfc(h/(2 sigma sqrt2))` |
| I8 | hard-coded `M_1 = 18` in a test | test error; correct value 12 |
| I9 | adaptive ODE solver on 128 discontinuous slabs | **artefact**: spurious `1e-3` floor; replaced by exact matrices |
| I10 | `SHA256SUMS.txt` listed the volatile `out/RUNID` | recorded, **not fixed** — Campaign I is preserved unchanged; all 31 content files verify |

## Campaign II (`horizon-sharp-observational-ambiguity-2026-12-06`)

| # | item | outcome |
|---|---|---|
| II1 | "the arbitrary-power family accounts for every degenerate cyclic exchange" | **REFUTED** on the first run; chasing the 3 exceptions produced the palindromic-block-word theorem |
| II2 | "`p` and `s` arbitrary block words over `{X, X^rev}` suffices" | **REFUTED**: 244 of 340 fail |
| II3 | "the half-window stress will stop being recoverable at larger `n`" | **REFUTED**: `omega = 0` to `n = 12` |
| II4 | "every smooth half-shift pair is separated by `psi'(0)`" | one generator was accidentally reflection-symmetric, giving `f_A = f_B`; replaced |
| II5 | absolute `1e-4` separation threshold | too tight; now measured **relative to the residual** |
| II6 | "proportional off-diagonal vectors" | **corrected to a determinant condition**, which also covers a vanishing vector |
| II7 | cell-symmetry hypothesis on the two-block half-shift | **unnecessary**; the reflection identity is general. Campaign I's statement was weaker than needed |
| II8 | Lean: a failed `nlinarith` silently inserted `sorryAx` | **caught by the axiom print**; replaced with an explicit case split |

## Final campaign (this one)

| # | item | outcome |
|---|---|---|
| F1 | observers defined as *sets* of attained values | **corrected**: amplitude-indexed functions, equality at the same `eps`; analyticity via the Volterra bound `\|J_m\| <= L^m \|f\|_1^m/m!`, so `psi(0;.)` is entire and an interval suffices |
| F2 | unqualified "isospectral under cyclic permutation" | **corrected**: monodromy-trace / Floquet-discriminant statement; and the relation is described as a *stronger requirement within the cyclic-exchange family*, not a globally finer equivalence on arbitrary profiles |
| F3 | no explicit caustic-free sufficient condition | **added**: `\|eps\| L M_0 < 1`, implied by `\|eps\| < 1/(aL^2)` uniformly on the bounded class; verified on 240 random profiles, and shown non-vacuous |
| F4(a) | arbitrary-power palindromicity "exactly when `j = k`" | **qualified**: that requires `X != X^rev`; if `X` is reflection-symmetric then `R = X`, every word is a palindrome and `w = v` |
| F4(b) | degenerate off-diagonal cases in `D(N)` | **handled explicitly** in a new remark; the lemma and theorem hold in the degenerate case, with a weaker conclusion |
| F4(c) | reconstruction hypotheses | **added**: strictly positive masses, equally spaced centred slots, terminal data; what is known vs reconstructed; the leading coefficient is `(-1/2)^j (h^j/2) prod a_i != 0` by positivity, so **no denominator vanishes**; terminal padding is **not** identifiable without the centred-slot convention |
| F5 | four moment targets conflated | **separated**: midpoint-centred, centroid-centred, and each normalised. Within a fibre `M_0` and `M_1` agree, so the two unnormalised moments differ by the fibre-constant `M_0(lambdabar - L/2)^2` and have the **same modulus while being distinct targets** |
| F6 | homogenisation stated without hypotheses or proof | **expanded** to a proposition with full hypotheses, a proof, `\|eps\|` rather than `eps`, and explicit `P, P'`; the hypothesis is **small integrated discrepancy**, not unrestricted weak convergence |
| F7 | abstract too long and unfocused | **rewritten** around the six strongest results; the prime-length statement is presented as a conjecture |
| F8 | disclosure predated the new results | **updated** to cover the composite-length theorem, the geometric-mean deficit and two-window recovery, with ChatGPT's proposals and Claude's verifications/extensions separated |
| F9 | "exhausts all endpoint collisions" risk | **added**: the census tested *cyclic-exchange* pairs only, one alphabet, to `n = 9`; non-conjugate collisions and larger lengths were not searched |
| F10 | two-window recovery attribution | **added**: the re-measurement strategy is Rundell–Sacks; only this instance is claimed |

## Standing scope statements carried into v1.0

Shear-free and twist-free congruence; two transverse dimensions; prescribed curvature
profile; fixed affine convention; Jacobson's terminal conditions; null-contracted
Einstein equation **assumed**; caustic-free interpretation wherever `theta` is used.
No microscopic theory, no derivation of Einstein's equations, no contradiction of
Jacobson, no universal rate hierarchy, no equality of spacetime geometries, no
experimental detectability.
