# Failed hypotheses and corrections

Every hypothesis of mine that the verification refuted, and every assertion I had to
weaken. Nothing is silently fixed.

## Refuted hypotheses

**H1. The odd-length analogue.** I expected `w_A = U c U^rev` and `w_B = U^rev c U`,
both palindromic, to be degenerate by the same argument. **FALSE**: 0 of 72 tested
pairs agree. The obstruction is explicit: `MM(w_A) = X C A` and `MM(w_B) = A C X` with
`X = tau(A)`, so the difference of traces is `tr(X [C, A])`, which does not vanish
unless `C` and `A` commute. The even-length structure is essential, not cosmetic.

**H2. "The degenerate twin always leaves the Sturmian family."** I asserted this in a
first draft of Checkpoint F and it **FAILED** immediately: at `q = 8` the half-shift
twin of the Sturmian prefix `11011011` is still balanced. A wider scan found 50
degenerate half-shift pairs among balanced palindromes of even length `<= 14`, of which
**22 have both members balanced**. So exact all-orders horizon degeneracies exist
*inside* the balanced family; the smallest is `0110` vs `1001`. Both outcomes occur
(at length 46 the twin is unbalanced), so no general statement holds either way.

**H3. "Both targets are blind to the amplitude-resolved response."** **FALSE.** The
second central moment has `omega_{F,O_inf}(0) = 4, 12, 32` at `n = 4, 6, 8`, but the
**stress in the first half-window is fully identifiable**, `omega = 0` at every tested
window. The blindness is target-specific, which is what makes it interesting rather
than a trivial loss of information. Reported as the corrected E1/E1b.

**H4. "Balanced refinement homogenises at a clean factor 2 per doubling."**
**FALSE.** Measured error ratios are `2.31, 2.34, 1.01, 1.02, 2.26`. The running
discrepancy of a Sturmian prefix is bounded but not monotone in `N`. Only the `O(eta)`
*bound* is claimed; no rate.

**H5. "The homogenisation error grows monotonically with the drive."** **FALSE.** It
grows by two orders of magnitude from `eps = 0.01` to `eps = 5`, then *decreases*
slightly at `eps = 20` (`3.422e-3` to `3.404e-3`). Once `psi` oscillates, the error
saturates and oscillates. The Grönwall factor `exp((eps/2) L ||fbar||_1)` is an upper
bound, not the behaviour. The non-commutation of the limits survives; the monotonicity
claim does not.

**H6. "Over the unrestricted word class the response spread contracts with
refinement."** **FALSE.** It *increases* slightly and plateaus (`1.532e-1` to
`1.578e-1` over `n = 6..16`), because the clumped extremes remain available at every
`N`. Differential predictability is a property of the **discrepancy budget**, not of
refinement as such. My first G3 test was badly designed and I rewrote it.

**H7. Exact degeneracy for the repository's Gaussian pulses.** **Not exact.** The
per-cell factorisation fails for overlapping tails. Quantified instead: residual
`≈ 0.51 × erfc(h/(2 sigma sqrt 2))` at `eps = 1`, i.e. `2.9e-7` at the released width
`sigma = h/10`. No exact equality is claimed there.

## Errors of mine in the test harness, not in the mathematics

**E1.** I hard-coded `M_1 = 18` for the four-pulse train; the correct value is `12`
(consistent with `J_1 = 4(a+b) = 12`). The assertion failed, I fixed the test.

**E2.** My first homogenisation run used an adaptive ODE solver on up to 128
discontinuous slots and hit a `1e-3` error floor, which I nearly read as a property of
the model. Replaced by **exact slot-by-slot propagation** using the closed-form
constant-curvature matrix `[[cos kl, sin(kl)/k], [-k sin kl, cos kl]]`. The artefact
disappeared.

**E3.** I initially attributed the "unexplained" agreeing cyclic shifts to numerical
coincidence. They are not: they survive symbolically in the amplitudes, and chasing
them produced Theorem 3 (the sharp criterion) and Theorem 5 (the non-palindromic
family) — the two most substantive results of the campaign. **The anomaly was the
result.**

## Hypotheses that survived

- The four-pulse all-orders collision: **confirmed**, symbolically in `(a, b)`.
- Every numerical value reported in the brief: **confirmed** (`J_2 = 48/54`;
  `J_1 = 4(a+b)`; `J_2 = 3a²/2 + 7ab + 3b²/2`; `J_3 = 2a²b + 2ab²`; `J_4 = a²b²/2`;
  the endpoint polynomial `1 - 6ε + 43ε²/8 - 3ε³/2 + ε⁴/8`; the central moments
  `19/2` and `11/2`; `psi'` coefficients `-25/4` and `-19/4`).
- The general palindromic half-shift theorem: **proved**, and verified on 1 092 words.
- Survival under finite-width continuous profiles: **proved and verified at full
  amplitude**.
