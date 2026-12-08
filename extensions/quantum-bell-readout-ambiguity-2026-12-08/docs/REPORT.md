# Campaign report — Exact Pulse-History Identifiability and Bell-Readout Ambiguity

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

Workspace `~/scratch/quantum-realizers-bell-readout-final-audit-2026-12-08/`, 8 December 2026.
**84/84 assertions across 6 scripts, two byte-identical passes. 16 Lean theorems, 0
`sorryAx`. Manuscript: 14 pages.** Nothing pushed, merged, tagged, published, deposited, and
no external metadata modified.

## The three unconditional results

### 1. Fourth order recovers an ordering statistic — PROVED

Campaign II left the fourth moment known only to be "not a function of the pulse counts".
It is now identified exactly. Numbering the exchange pulses chronologically and letting
`ell_j` be the number of local pulses before the `j`-th exchange pulse,

    G(w) = sum_{i<j}(ell_i - ell_j)^2 = n sum_j ell_j^2 - (sum_j ell_j)^2,

> **`sum_e e^4 c_e = -2401 n_0(w)^4 - 71148 G(w)`**

Proved by a path sum over odd flip subsets, with the three-flip paths supplying exactly the
`a^3 n(n-1)(n-2)/48` that turns `3n^2 - 2n` into `n^3`. The `O(x^6)` remainder is *not*
licensed by a cubic amplitude expansion: it follows from self-reciprocity of `chi_w`, which
makes `x -> chi_w(e^{ix})` even. Verified by **three genuinely independent routes** — the
exact Laurent moment, a path sum that never forms a matrix product, and the closed form — and
for six rate pairs in the general-`(a,b)` version.

The hierarchy is sharp: order 2 sees `n_0`; order 4 sees `n_0` and `G`; and the full
polynomial sees strictly more, witnessed by the cores `0000110` and `0001010`, which share
`(n_0, n_1, G) = (5, 2, 16)`, are not reverses, and have different `chi`. **Fourth order
records a statistic of the ordering, not the ordering.**

In response terms, `Delta^{(4)}(0) = 32p^2a^4n_0^4 + 96p^2a^2b^2 G(w)`, so `G` is determined
by the fourth derivative once `p`, the calibration and `n_0` are known — an exact functional
identity, explicitly **not** an estimation procedure.

### 2. The prefix history decodes the schedule — PROVED, with a simple rule

> `S_{u1} = S_u` and `S_{u0} != S_u` for every prefix `u` and every `0 < p <= 1`.

So, from `S_empty = 2`: **pulse `j` is `1` iff `S_j = S_{j-1}`.** Four ingredients, no census:
population preservation under the diagonal final `W_1`; the second-moment count invariant;
`chi_w(1) = -1` to kill the sign alternative; and transcendence of `t` to pass from
polynomials to values. This is cleaner and sharper than Campaign II's injectivity argument,
which gave no rule.

With it comes a **certified** finite-horizon guarantee: if each estimated prefix score has
error at most `eta`, thresholding consecutive differences at `delta_N/2` decodes correctly
whenever **`eta < delta_N/4`**. Gate miscalibration is bounded separately:
`eps < delta_N/(176 p^2 N)`.

### 3. Bell sensitivity and state change are decoupled — PROVED

On the all-exchange family alone, with no controllability theorem:

    S_n = 2 sqrt[1 + p^2 sin^2(n theta_0)],
    S_{n+1} - S_n = 4p^2 sin(theta_0) sin((2n+1)theta_0)/(S_{n+1}+S_n),
    D(rho_{0^n}, rho_{0^{n+1}}) = sqrt[p(2-p)] |sin(theta_0/2)|   -- independent of n.

The difference is nonzero for every finite `n` (else `pi` would be rational) but has infimum
zero (the orbit of an irrational rotation is dense), so `delta_N -> 0`; while the state moves
by a **fixed** `0.2415` at every step at `p = 1/2`.

> **Arbitrarily small changes in the optimized Bell score coexist with a fixed positive change
> in the full quantum state.**

That is compatible with exact decoding because decoding needs each difference merely
**nonzero**, while robustness needs a **uniform lower bound**. Exactness is about the field;
robustness is about a margin.

## The audits

**The `5.734e-09` rad figure is withdrawn from the main claims.** It perturbs the *coupling*
`x`, not an angle (the angle tolerances are 7x and 11x larger); it divides a proved bound on a
*pairwise minimum* by a *sampled per-word* Lipschitz constant measured only to `N = 16` and
extrapolated to 40; and it carries no protocol or error criterion. Decisively, the readout's
losses are **exact coincidences** — `chi_{u1} = chi_u` identically — and no precision on that
same scalar can resolve an exact equality. The calculation is reproduced and preserved in the
ledger; its interpretation is replaced by the two certified requirements above. A certified
Lipschitz constant (11, versus the sampled 4.1581) is supplied.

**The classification stays conditional, but one hypothesis halves.** The chain
`S_w = S_v => equal chi^2 => equal chi => equal autocorrelation => restricted factors =>
cores up to reversal` has unconditional first three arrows; (H-RSF) supplies the fourth and
(H-SCI) the fifth. New here: **the palindromic half of (H-RSF) is a theorem**, since a
palindromic core has `V_1 = -T^d V_1(1/T)`, forcing every irreducible factor to be
self-reciprocal. Only the non-palindromic half remains open. (H-SCI) is also hardened: it is
**false** on unrestricted words (`V_{1,u1} = V_{1,u}`, smallest instance `V_{1,0} = V_{1,01}`),
so its domain — stripped cores — is essential, and full-matrix uniqueness cannot settle it.
Verified ranges extended: (H-SCI) to length 16, (H-RSF) to 11.

**Attribution tightened against primary sources.** Haah's Theorem 2 recovers each projector
from the **leading coefficient** — precisely the decoder's mechanism — so the decoder and
full-matrix injectivity are instances of it, verified via
`W_j(z^2) = z^{m_j} E_{P_{j,-}}(z)^{m_j}`. Beinert–Plonka's Proposition 2.1 trivial ambiguities
(shift, reflection-with-conjugation, rotation) **are** our monomial shift, reversal and sign,
so the counting normalisations are classical. But their Corollary 3.5 does **not** subsume
(H-RSF): `V_1` has 25 of its 32 roots off the unit circle for the core `0010`, giving up to
`2^25` **complex** square-root solutions against **4** rational ones. The mechanism here is
`Q`-irreducibility, not unit-circle localisation — which is the quantitative statement of what
the rational restriction buys.

## My own defects, fixed

Five test-design errors, all caught by the harness: a buggy reversal quotient that produced no
witness for a claim asserting one; an arbitrary factor-1000 threshold; an **inverted
assertion** whose counter contradicted its own prose; mislabelled root bookkeeping that halved
a count and disagreed with my own printed table; and the Lean `sorryAx` trap for the fifth
time across campaigns — exit code 0 with two of sixteen theorems holed, caught only by the
inlined `#print axioms` block. Plus two LaTeX faults, one fatal (`\deg` redefinition) and one
silent (a mistyped `\label`). All in `CORRECTION_LEDGER.md`.

## The five questions

1. **What does fourth order recover that second order cannot?** `G(w)`, the squared dispersion
   of accumulated local-pulse counts at the exchange locations. Second order is first order in
   the amplitude and sees only `M_w'(1)`, an order-blind sum of counts.
2. **Why can the terminal score be ambiguous while the prefix history identifies the word?**
   The terminal ambiguities are exact coincidences created by operations acting trivially on
   `chi` — trailing locals cancel in `V_2(T)V_2(1/T)`, leading locals contribute a global
   monomial, reversal transposes `M_w` — and all three are destroyed by looking at prefixes. A
   trailing `1` is invisible at the word's end but shows up as a step with no score change.
3. **How can the score change arbitrarily little while the state changes by a fixed amount?**
   `S` depends on `chi = |V_1|^2 - |V_2|^2` alone; the state also carries the phase against the
   vacuum reference. Along `0^n` the generator rotates the sector state by a fixed angle every
   step, so the overlap is constant, while `chi_{0^n} = -cos(n theta_0)` samples a cosine at an
   irrational rotation and its consecutive differences return arbitrarily close to zero. The
   state moves on a circle; its Bell shadow has turning points.
4. **Which terminal statements remain conditional?** Only the forward implication of
   `S_w = S_v <=> core up to reversal`, and only on the non-palindromic half of (H-RSF)
   together with (H-SCI). Everything else is unconditional.
5. **What is the strongest defensible contribution?** The two exact low-order identities
   (`n_0` at second order, `G` at fourth), the prefix decoder with its certified guarantee, and
   the explicit decoupling of Bell sensitivity from state change. None is an instance of the
   quoted literature: Haah concerns the full matrix, phase-retrieval theory concerns the
   ambiguity classification, and neither yields the moment identities or the decoder.

## Recommendation

**PROCEED** with the unconditional limits paper. See `RELEASE_DECISION.md`.
