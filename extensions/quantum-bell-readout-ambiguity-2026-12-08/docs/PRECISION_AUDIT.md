# Audit of the reported 5.734e-09 rad quantity

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

Code: `code/ck7.py` (7/7). Manuscript: the quantity does **not** appear in the main claims;
see `CORRECTION_LEDGER.md`.

## Located

Campaign II, `code/ckIJ.py`, assertion **J2.2**, printed as

> "the resolution requirement: eps must beat 2^(-N/2)/(C N). At N = 40 that is already
> 5.734e-09 radians"

with `C = 4.1581` from assertion **J2.1**. The two ingredients come from *different*
computations in that script:

- **J1** — the spherical-cap pigeonhole bound
  `min_{w != v, |w|=|v|=N} D <= 2 * 2^{-N/2}`, a **proved** upper bound on the **minimum over
  all pairs** at length `N`;
- **J2** — `C := max` over a **sample** of 40 random words at each `N in {4, 8, 12, 16}` and
  `eps in {1e-6, 1e-7}` of `D(psi_w(x), psi_w(x+eps)) / (N eps)`.

The quoted number is their quotient at `N = 40`. Reproduced exactly:
`2^{-20}/(4.1581 * 40) = 5.7341e-09` (7.1).

## The eight items

| # | item | finding |
|---|---|---|
| 1 | **parameter perturbed** | **Not an angle.** The script perturbs the *common coupling scale* `x` in `t = exp(ix)`, via `tt = exp(i(0.1+eps))`. Since `theta_0 = 7x` and `theta_1 = 11x`, a shift `eps` in `x` moves **both** angles, by `7 eps` and `11 eps`. Calling it an angle tolerance understates it by a factor 7 or 11. It is also a single *common* perturbation, not independent per-gate error. |
| 2 | **word or pair** | Neither consistently. `C` is a per-**word** Lipschitz ratio maximised over 40 *randomly drawn* words; the `2^{-N/2}` factor is about the closest **pair** among all `2^N` words. The quotient mixes a sampled per-word quantity with a bound on a global pairwise minimum. |
| 3 | **meaning of N = 40** | Schedule length. But `C` was measured only up to `N = 16`, so the `N = 40` figure **extrapolates** the measured constant. |
| 4 | **observable and protocol** | Half-trace-norm distance between the two-component **sector** states `psi_w`, *not* the dressed states `rho_w(p)`. **No measurement protocol is specified at all.** |
| 5 | **error criterion** | Informal: "eps must beat" the packing scale. No decoding rule, no threshold, no failure probability. |
| 6 | **perturbation norm** | `eps` is an absolute shift of `x`; the response is a trace distance. |
| 7 | **status** | **Not a certified bound and not an empirical minimum over length-40 words.** A heuristic quotient of a proved bound and an extrapolated sampled constant. |
| 8 | **necessary / sufficient / illustrative** | **Illustrative only.** Not sufficient — no decoding guarantee follows. Not necessary for anything proved: the decoder needs `delta_N`, a different quantity in different units (Bell score, not radians). |

## Independent recomputation with a certified constant

The sampled `C` can be replaced by a proved one. `W_0(x) = P_{x,+} + e^{iax} P_{x,-}` has
`dW_0/dx = i a e^{iax} P_{x,-}` of operator norm exactly `a`; likewise `b` for `W_1`.
Differentiating a product of `N` unitaries and using `||.|| <= 1` per factor gives
`||d psi_w/dx|| <= max(a,b) N = 11 N`, and for unit vectors the trace distance is at most the
Euclidean distance. So

> `D(psi_w(x), psi_w(x+eps)) <= 11 N eps` for every word — **certified**.

Verified on every sampled word including at `N = 24` and `N = 40`, where Campaign II never
measured; the largest sampled ratio is `3.5`, well below 11 (7.2). With the certified constant
the figure becomes `2^{-20}/(11*40) = 2.167e-09`, a factor `2.646` smaller (7.3); and the
corresponding **pulse-angle** tolerances are `7x` and `11x` larger, `4.01e-08` and `6.31e-08`
rad (7.4). Replacing a sampled constant by a proved one does not repair the quantity's
*interpretation*.

## Why the "cost of beating the loss" reading is unsupported

The Bell readout's losses in this model are **exact coincidences**, not near-coincidences:

    chi_{u1} = chi_u             IDENTICALLY in Q[T,1/T]
    chi_{core^rev} = chi_core    IDENTICALLY

For an exact equality there is **no precision at which the two become distinguishable**. No
measurement of that scalar, however precise, separates them. Precision is therefore not the
currency of this loss, and a radian tolerance cannot be "the cost of beating" it.

### The three distinctions the manuscript makes instead

1. An exact collision of a terminal scalar **cannot** be resolved by measuring that same
   scalar more precisely — at any precision.
2. What **can** change the observational equivalence relation is a different or larger
   observation: the prefix history, or the amplitude-indexed response.
3. Finite-precision requirements then belong to **that enlarged protocol**.

## The certified replacement

Two requirements, both attached to a stated protocol:

| requirement | form | units | status |
|---|---|---|---|
| score-estimation error | `eta < delta_N / 4` | Bell score | **proved** sufficient (Task 4; Lean `threshold_decoding`) |
| gate miscalibration | `eps < delta_N / (176 p^2 N)` | radians of `x` | **proved** sufficient (7.6) |

The gate bound comes from `|dS| <= |dS/d chi| |d chi| <= p^2 * 4 |dV_1| <= 44 p^2 N eps`,
using `|dS/d chi| = 2 p^2 |chi| / S <= p^2` (since `S >= 2`, `|chi| <= 1`), verified on every
word sampled (7.6). At `N = 13` and `p = 1/2` these are `eta < 1.198e-04` in Bell-score units
and `eps < 1.062e-04` in `x`.

## Wording that must not be used

- **"the minimum over all words of length 40"** — nothing at length 40 was minimised.
  `delta_N` is computed exhaustively only for `N <= 13` (7.8).
- **"the precision cost is ..."** without naming the protocol, the assumptions and the
  certification status.
- any translation of an angular quantity into a **shot count** or experimental resource
  requirement — no measurement model is specified anywhere in this work.

## Recommendation

**Remove `5.734e-09` from the main claims.** Keep the calculation and this correction in the
ledger. Replace it with the two certified requirements above (7.7).
