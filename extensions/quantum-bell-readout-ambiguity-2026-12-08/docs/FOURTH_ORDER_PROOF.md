# The fourth-moment identity

**Status: PROVED** for arbitrary finite words, verified by three independent routes.
Code: `code/ck2.py` (20/20). Manuscript: Theorem 4.2.

## Statement

Number the `0`-letters of `w` chronologically and let `ell_j` be the number of `1`-letters
strictly preceding the `j`-th `0`-letter. With `n = n_0(w)`,

    G(w) = sum_{i<j} (ell_i - ell_j)^2  =  n sum_j ell_j^2 - (sum_j ell_j)^2,   G = 0 if n = 0.

Then, with `a = 7`, `b = 11`,

> **`sum_e e^4 c_e = -a^4 n^4 - 12 a^2 b^2 G(w) = -2401 n^4 - 71148 G(w)`**

equivalently

    chi_w(e^{ix}) = -1 + (49 n^2 / 2) x^2 - [2401 n^4 / 24 + (5929/2) G(w)] x^4 + O(x^6).

## Proof

**Phase convention, derived not assumed.** From `P_{x,±} = (I ± sigma_x)/2`,

    W_0(e^{ix}) = e^{iax/2}[cos(ax/2) I - i sin(ax/2) sigma_x],
    W_1(e^{ix}) = e^{ibx/2}[cos(bx/2) I - i sin(bx/2) sigma_z],

so `M_w = e^{i(an+bm)x/2} U_w` with `U_w` a product of SU(2) rotations. The scalar prefactor
cancels in `chi_w = 2|V_1|^2 - 1`, so with `A_w = <e_1|U_w|e_2>` we have
`chi_w(e^{ix}) = 2|A_w(x)|^2 - 1`.

**Path sum.** Each exchange factor splits into "no flip" (`cos`) and "flip" (`-i sin sigma_x`);
the local factors are diagonal, acting by `e^{+ibx/2}` on `e_2` and `e^{-ibx/2}` on `e_1`.
Reaching `e_1` from `e_2` needs an **odd** number of flips, so with `c = cos(ax/2)`,
`s = sin(ax/2)`,

    A_w(x) = sum over ODD F of  c^{n-|F|} (-is)^{|F|} exp(i (bx/2) sigma(F)),
    sigma(F) = sum over 1-letters of (-1)^{#{f in F : f precedes it}}.

One-flip paths give `-i s c^{n-1} sum_j exp(i b x (ell_j - m/2))`; removing the global phase
`e^{-ibmx/2}` defines `Atilde_w` with the same modulus.

**Low orders.** With `Atilde_w = alpha_1 x + alpha_2 x^2 + alpha_3 x^3 + O(x^4)`:

| coefficient | value | verified |
|---|---|---|
| `alpha_1` | `-i a n / 2` | 2.3.1 |
| `alpha_2` | `(a b / 2) sum_j ell_j` | 2.3.2 |
| `alpha_3` | `i[(a b^2 / 4) sum_j ell_j^2 + a^3 n^3 / 48]` | 2.3.3 |

The one-flip paths alone give `a^3(3n^2 - 2n)/48` in `alpha_3`. The **three-flip** paths
supply the rest: at this order each contributes `(-is)^3 -> i a^3 x^3 / 8` and there are
`C(n,3)` of them, i.e. `i a^3 n(n-1)(n-2)/48`. Since
`3n^2 - 2n + n(n-1)(n-2) = n^3`, the cube appears. For `n = 0, 1, 2` the binomial vanishes and
the formula reduces correctly — these cases are checked directly (2.1.3), not argued away.

**Modulus.** `|Atilde|^2 = |alpha_1|^2 x^2 + 2Re(alpha_1 conj(alpha_2)) x^3 +
[|alpha_2|^2 + 2Re(alpha_1 conj(alpha_3))] x^4 + ...`; `alpha_1 conj(alpha_2)` is purely
imaginary so the cubic term vanishes, and

    |alpha_2|^2 + 2Re(alpha_1 conj(alpha_3))
      = (a^2b^2/4)(sum ell)^2 - (a^2b^2 n/4) sum ell^2 - a^4 n^4/48
      = -(a^2b^2/4) G(w) - a^4 n^4/48.

Matching the `x^4` coefficient against `(sum_e e^4 c_e)/24` gives the identity. **QED**

**Why the remainder is `O(x^6)` and not `O(x^5)`.** A cubic amplitude expansion does *not*
license this by itself. The reason is a **symmetry**: `chi_w` is self-reciprocal
(`chi_w(1/T) = chi_w(T)`, from `M_w(1/T)^T M_w(T) = I`), so `x -> chi_w(e^{ix})` is **even**
and every odd Taylor coefficient vanishes identically (2.3.4).

## Three independent verification routes

| route | machinery | independent of |
|---|---|---|
| **A** | exact Laurent `chi_w` and its fourth moment, via matrix products over `Q` | the closed form |
| **B** | the **path sum** above, expanded as a symbolic Taylor series | matrix products *and* `chi_w` |
| **C** | the closed form `-a^4 n^4 - 12 a^2 b^2 G(w)` | — |

Route B never multiplies the letter matrices and never touches `chi_w`, so agreement of A, B
and C is not the same check three times. A = C exhaustively for all 4095 words of length
`<= 11` (2.2.1); B = A for all words of length `<= 7` (2.2.2); and the general-rate version
`-a^4 n^4 - 12 a^2 b^2 G` holds for six rate pairs including `a = b` (2.2.3).

## Required witnesses

| word | `n_0` | `n_1` | `(ell_j)` | `G` | fourth moment |
|---|---|---|---|---|---|
| `001` | 2 | 1 | `(0,0)` | 0 | `-38416` |
| `010` | 2 | 1 | `(0,1)` | 1 | `-109564` |
| `01010` | 3 | 2 | `(0,1,2)` | 6 | `-621369` |
| `1101001` | 3 | 4 | `(2,3,3)` | 2 | `-336777` |
| `0010` | 3 | 1 | `(0,0,1)` | 2 | `-336777` |
| `0100` | 3 | 1 | `(0,1,1)` | 2 | `-336777` |

All three routes agree on each, including the edge cases: empty word, all-`1` words, `n_0 = 1`
and `n_0 = 2`.

## Two statements, kept apart

- For **general real** rates `a, b` this is a **Taylor-coefficient** identity for
  `chi_w(e^{ix})`, with `sum_e e^4 c_e` read as 24 times the `x^4` coefficient.
- For the **stipulated integer** exponents `7, 11` it is in addition a **rational
  Laurent-polynomial** identity, since then `chi_w` lies in `Q[T,1/T]` and the moments are
  integers.

## Invariances of G

`G` is unchanged by a leading `1`-run (which adds 1 to every `ell_j`, and `G` is
shift-invariant), by a trailing `1`-run (which changes no `ell_j`), and by reversal (which
sends `ell_j` to `m - ell_j`, a reflection). Hence `G(w) = G(core(w))` (2.4.1–2.4.4). This is
**forced**: `chi_w` has exactly those three invariances and `G` is read off `chi_w`.

## What fourth order adds, and what it still misses

- `G` is **not** a function of the letter counts, so fourth order is strictly finer than
  second (2.4.5).
- `G` is **not** a complete invariant of the reversal class: the cores `0000110` and
  `0001010` both have `(n_0, n_1, G) = (5, 2, 16)`, with `ell = (0,0,0,0,2)` and
  `(0,0,0,1,2)`, and are not reverses of one another (2.4.6).
- But their `chi` polynomials **differ**, so the full polynomial is strictly finer than
  `(n_0, n_1, G)` (2.4.7).

So the hierarchy is `n_0` at order 2, then `G` at order 4, then strictly more in the full
polynomial. **Fourth order records a statistic of the ordering — the squared dispersion of
the accumulated local-pulse counts at the exchange locations — not a reconstruction of the
ordering.**

## The Bell-response consequence

`Delta_w(x) = S_*^2 - S_w(x)^2 = 4p^2 chi_w^2` satisfies

    Delta_w''(0)   = -392 p^2 n_0(w)^2                               (3.1, 3.3)
    Delta_w^(4)(0) = 32 p^2 a^4 n_0^4 + 96 p^2 a^2 b^2 G(w)          (3.2, 3.3)

so `G(w) = [Delta^(4)(0) - 32 p^2 a^4 n_0^4] / (96 p^2 a^2 b^2)` once `p`, the calibration and
`n_0` are known. With the coupling parametrised by `s` (`theta_0 = 0.7s`, `theta_1 = 1.1s`),
`x = s/10` and `d^2 Delta/ds^2 = -(98/25) p^2 n_0^2` (3.4). The **unsquared** deficit has a
different coefficient, `-98 p^2 n_0^2`, one quarter of `Delta''(0)`, and does not vanish at
`x = 0` (3.5).

**This is an exact functional identity, not an estimation procedure** (3.6). Differentiating
an estimated response four times amplifies error like `h^-4`, and no measurement or
regression model is supplied here.
