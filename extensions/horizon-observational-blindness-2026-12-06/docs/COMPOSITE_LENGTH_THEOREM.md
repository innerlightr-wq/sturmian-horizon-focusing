# The composite-length blindness theorem

## Statement

Let `n = dm` with `d, m >= 2`. Let `X = a^l b^(m-l)` with `1 <= l <= m-1`, `R = X^rev`,
and `j + k = d` with `j, k >= 1`. Put `w = X^j R^k` and `v = R^k X^j`. Then `w` and `v`
have **identical complete endpoint responses** (arbitrary-power theorem), and

```
mu_2(w) - mu_2(v) = 2 (a-b) h^2 m j k l (m-l) .
```

Optimising over `j+k = d` and over `l`,

```
omega_{mu_2, O_inf}(0)  >=  2 (a-b) h^2 m floor(d^2/4) floor(m^2/4) ,
```

maximised over the nontrivial factorisations of `n`.

**Both the formula and the bound are confirmed** — 630 exact rational parameter points
for the formula, and the proposed table reproduced exactly.

## Proof

Split `[0,n)` into `d` blocks of length `m`. Block `t` has centre, relative to the
window midpoint, `C_t = m(t - (d-1)/2)`. With local coordinate `s` inside a block,

```
sum_{i in block t} w_i c_i^2 = M C_t^2 + 2 C_t m_1(u_t) + m_2(u_t) ,
```

where `M` is the block mass and `m_1, m_2` the local first and second moments.
Reflection sends `m_1 -> -m_1` and fixes `M` and `m_2`; `w` and `v` use the **same
multiset of blocks**, so the `M C_t^2` and `m_2` terms cancel in the difference.
Writing `mu = m_1(X)` and `sigma = +1` on an `X` block, `-1` on an `R` block,

```
[mu_2(w) - mu_2(v)] / h^2 = 2 mu [ sum_t sigma_w(t) C_t - sum_t sigma_v(t) C_t ] .
```

Let `A_r = sum_{t<r} C_t = m[r(r-1)/2 - r(d-1)/2] = -(m/2) r (d-r)`. Since
`sum_{t<d} C_t = 0`, we get `sum_t sigma_w C_t = 2 A_j` and
`sum_t sigma_v C_t = -2 A_k`, so the bracket is `2(A_j + A_k) = -2 m j k` using
`j + k = d`. Finally `sum_s s = 0` kills the uniform part of `X`, leaving

```
mu = (a-b) sum_{t<l} ( t - (m-1)/2 ) = -(a-b) l (m-l) / 2 ,
```

which gives the formula. ∎

The two cleared identities (`2A_r = -m r(d-r)`, and `A_j + A_k = -m j k`) and the block
first moment are formalised in Lean: `block_partial_sum`, `block_pair_sum`,
`block_first_moment`.

## The proposed table, reproduced

| `n` | `m` | `d` | lower bound | proposed |
|---|---|---|---|---|
| 9 | 3 | 3 | **24** | 24 |
| 15 | 5 | 3 | **120** | 120 |
| 21 | 7 | 3 | **336** | 336 |
| 25 | 5 | 5 | **360** | 360 |
| 27 | 9 | 3 | **720** | 720 |
| 35 | 7 | 5 | **1008** | 1008 |

(`a = 2`, `b = 1`, `h = 1`; the factorisation shown is the maximising one. For
`n = 21`, `m = 7, d = 3` gives 336 while `m = 3, d = 7` gives only 144.)

## The `d = 2` specialisation recovers the sharp even-length theorem

With `n = 2m`, `d = 2`: `floor(d^2/4) = 1`, so the bound is
`2(a-b)h^2 m floor(m^2/4) = (a-b)h^2 n floor(n^2/16)` — verified identically for
`m = 1..39`. For even `n` a matching **upper** bound is proved (Campaign II), so there
the bound **is** the sharp modulus.

## Agreement with every available exhaustive census

| `n` | 4 | 6 | 8 | 9 | 10 | 12 |
|---|---|---|---|---|---|---|
| bound | 4 | 12 | 32 | 24 | 60 | 108 |
| exhaustive census | 4 | 12 | 32 | 24 | 60 | 108 |

**Exact agreement at every length where an exhaustive census exists**, including the odd
composite `n = 9`. That is strong evidence the bound is sharp for odd composite lengths
too — but it is **evidence, not a proof**, and the modulus is not claimed sharp there.

## The three claims, kept apart

**(1) Theorem.** *Every composite pulse-train length admits two distinct source words
with identical complete endpoint responses and different midpoint-centred second
moments.* Proved by explicit construction, for **every** amplitude alphabet with
`a > b > 0` — the construction needs only `a != b`. Verified for every composite
`n` in `4..60`.

**(2) Computational finding.** For the alphabet `{1,2}` the endpoint observer is
**injective** at `n = 3, 5, 7, 11, 13` — every fibre is a singleton, by exhaustive
`2^n` census. **Not an artefact of `{1,2}`**: injectivity also holds at odd prime
lengths for `(a,b) = (3,1), (5,2), (7,3)`. But this is a finite set of alphabets and a
finite set of lengths.

**(3) Open conjecture.** *Every odd prime length has an injective endpoint observer, for
every positive binary alphabet.* **Not proved and not claimed.** The mechanism — the
palindromic-block-word theorem needs a block length `m | n` with `1 < m < n`, which a
prime does not admit — is consistent with the data but would be a proof only if that
theorem were known exhaustive for all `n`, which is verified only to `n = 9`.

The manuscript records (1) as a theorem, (2) as a computational finding with its
alphabets named, and (3) as a conjecture. No investigation of (3) was undertaken.
