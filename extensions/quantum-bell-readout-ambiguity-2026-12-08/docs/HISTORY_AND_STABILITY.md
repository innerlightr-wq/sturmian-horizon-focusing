# Exact decoding from prefix Bell scores, and the absence of a uniform margin

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

Code: `code/ck345.py` (18/18) and `code/ck5.py` (12/12). Manuscript: Sections 6 and 7.

## The decoder

> **Theorem.** For every finite prefix `u` and every fixed `p` with `0 < p <= 1`,
> `S_{u1} = S_u` and `S_{u0} != S_u`.

**Proof.** Four ingredients, none of them a census.

1. **Population preservation.** The final letter acts leftmost and
   `W_1 = diag(1, T^11)` is diagonal, so it multiplies `V_1` by 1 and `V_2` by `T^11`; both
   products `V_i(T)V_i(1/T)` are unchanged and `chi_{u1} = chi_u` **identically** in
   `Q[T,1/T]`. Since `S` depends on `w` only through `chi`, `S_{u1} = S_u`. (4.1)
2. **The count invariant.** By the second-moment identity,
   `sum_e e^2 c_e(u0) = -49(n_0(u)+1)^2` while `sum_e e^2 c_e(u) = -49 n_0(u)^2`, which differ
   for every `n_0(u) >= 0`. So `chi_{u0} != chi_u`. (4.2)
3. **The sign alternative.** `S` sees only `chi^2`, so `chi_{u0} = -chi_u` must also be
   excluded. It is: `chi_w(1) = -1` for every `w`, and `-1 = +1` is false. (4.3)
4. **Transcendence.** By 2 and 3, `chi_{u0}^2 - chi_u^2` is a **nonzero** element of
   `Q[T,1/T]`; `t = exp(i/10)` is transcendental over `Q`, so it does not vanish at `t`.
   Finally `S = 2 sqrt(1 + p^2(1 - chi^2))` is strictly decreasing in `chi^2` for `p > 0`.
   **QED**

**The rule.** `S_empty = 2` (since `chi_empty = -1`), and then

> pulse `j` is `1` iff `S_j = S_{j-1}`;  pulse `j` is `0` iff `S_j != S_{j-1}`.

Verified on all 4095 words of length `<= 11` at 40-digit precision (4.5). It **extends to
`p = 1`** (4.6) and **fails at `p = 0`**, where `S == 2` and every word decodes as all-`1`s
(4.7).

### The observation protocol, stated explicitly

A "history of optimized scores" means an **ensemble** of experiments, each halted after a
successive prefix and each followed by the CHSH measurement that is optimal for *that*
prefix's state. The optimal settings differ from prefix to prefix. It is **not** repeated
nondisturbing measurement of one individual trajectory.

## Finite-horizon error guarantee

For a horizon `N` put `delta_N = min_{|u| <= N-1} |S_{u0} - S_u|`. Each of these finitely
many numbers is nonzero by the theorem, so `delta_N > 0`: the minimum of a finite set of
positive reals is positive (4.8), and it is non-increasing in `N` (4.9).

> **Guarantee.** If each estimated prefix score has absolute error at most `eta`, each
> estimated consecutive difference has error at most `2 eta`. Thresholding the absolute
> estimated difference at `delta_N / 2` decodes correctly whenever **`eta < delta_N / 4`**.

If the letter is `1` the estimate is at most `2 eta < delta_N/2`; if it is `0` it is at least
`delta_N - 2 eta > delta_N/2`. Exercised against adversarially-signed perturbations of size
just under `delta_N/4` at three horizons (4.10). Formalised in Lean as `threshold_decoding`.

**This is a sufficient deterministic guarantee under the exact gate model.** Gate
miscalibration is a *different* perturbation; its bound is separate (`PRECISION_AUDIT.md`,
7.6): a shift `eps` in the coupling `x` moves every score by at most `44 p^2 N eps`, so
correct decoding is guaranteed when `eps < delta_N / (176 p^2 N)`.

### Four things that are not the same

- the **existence** of `delta_N` — proved;
- its **efficient computation** — not claimed;
- the **minimum over all prefixes** — what the definition says, and what is computed
  exhaustively for `N <= 13`;
- the **smallest value found in a sampled collection** — never substituted for it.

## No uniform all-length margin

The witness uses only the all-exchange family `0^n`. No controllability theorem and no
Sturmian claim is involved.

`V_{0^n} = ((1 - T^{7n})/2, (1 + T^{7n})/2)`, so `chi_{0^n} = -cos(n theta_0)` and

    S_n = 2 sqrt[1 + p^2 sin^2(n theta_0)],
    S_{n+1} - S_n = 4 p^2 sin(theta_0) sin((2n+1) theta_0) / (S_{n+1} + S_n).

(5.1.1, 5.1.2.) Then:

1. **Nonzero at every finite `n`.** A vanishing difference forces
   `pi = 7(2n+1)/(10k)`, a rational number. Hypothesis used: **the irrationality of `pi`**,
   nothing stronger. (5.2.1)
2. **Infimum zero.** `n -> (2n+1) theta_0 mod pi` is the orbit of rotation by `2 theta_0`
   with rotation number `2 theta_0 / pi = 7/(5 pi)`, irrational again because `pi` is. By
   Weyl the orbit is dense in `[0, pi)`, so `sin((2n+1) theta_0)` comes arbitrarily close to
   zero. (5.2.2 exhibits `|S_{n+1}-S_n| = 5.33e-07` at `n = 126581`, from the continued-fraction
   convergents of `pi/theta_0`.)
3. **Hence `delta_N -> 0`.** `0^n` is itself a prefix. (5.2.3)

### The state, by contrast, moves by a fixed amount

Up to a global phase `V_{0^n} = (-i sin(phi/2), cos(phi/2))` with `phi = n theta_0`, so
`|<x,±|V_{0^n}>|^2 = 1/2` for **both** signs independently of `n`. Hence
`<V_{0^n}|W_0|V_{0^n}> = (1 + e^{i theta_0})/2` and

    <psi_{0^n}(p)|psi_{0^{n+1}}(p)> = 1 - p/2 + (p/2) e^{i theta_0}        (5.3.1)
    D(rho_{0^n}, rho_{0^{n+1}})     = sqrt[p(2-p)] |sin(theta_0/2)|        (5.3.2)

**independent of `n`** — at `p = 1/2` this is `0.2415005`.

> **Arbitrarily small changes in the optimized Bell score coexist with a fixed positive
> change in the full quantum state.**

**Keep two distances apart.** This is the distance between **consecutive** all-exchange
states `rho_{0^n}` and `rho_{0^{n+1}}`. Campaign II's `D_min` was the distance between the two
**alternative continuations** `rho_{u0}` and `rho_{u1}` of a common prefix, a different pair
established by a different argument. Neither implies the other.

### Why this is compatible with exact decoding

Exact decoding needs only that each difference be **nonzero**, which (1) gives at every finite
`n`. A noise-tolerant decoder needs a positive **lower bound** on those differences, which (2)
denies uniformly in `n`. Exactness is a statement about the field; robustness is a statement
about a margin. The margin exists at every finite horizon and degrades as the horizon grows —
the finite-horizon guarantee above is exactly the quantitative form of that distinction.

## Robustness in the pulse angles

**(a) All-word faithfulness is not an open property of the angles.** If
`theta_0 = 2 pi r/s` with `s` odd and `gcd(r,s) = 1`, then with `j = (s+1)/2` one has
`sin^2(j theta_0) = sin^2((j-1) theta_0)`, so `S_{0^j} = S_{0^{j-1}}` and the decoder misreads
the `j`-th pulse. Such angles are **dense**, so the faithful set has empty interior.
Concretely `theta_0 = 2 pi/9` lies within `0.0019` of `7/10` and breaks the decoder at length
5; there `W_0` has order 9 and the all-exchange family is periodic (5.4.1, 5.4.2).

**(b) Faithfulness on a fixed finite word set is stable.** The relevant separations are
finitely many continuous functions of `(theta_0, theta_1)`, positive at the stipulated point,
hence positive on a neighbourhood. Verified: the decoder still reads every word of length
`<= 8` correctly after perturbing both angles by `1e-3`, `1e-4`, `1e-6`, with the margin
remaining positive (5.4.3, 5.4.4).

These are statements about **different quantifiers** and must not be merged.
