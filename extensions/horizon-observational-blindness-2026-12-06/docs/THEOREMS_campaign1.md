# Theorems

All statements are for the finite-window model of the repository
`innerlightr-wq/sturmian-horizon-focusing` at commit `c7a05a2`, translated to
`x = lambda + L` so that `x` runs over `[0, L]`, with

```
psi'' = -(eps/2) f(x) psi ,      psi(L) = 1 ,   psi'(L) = 0 ,
A = psi^2 ,   theta = 2 psi'/psi ,   dA_f(eps) = 1 - psi_f(0; eps)^2 .
```

Every statement below is conditional on: the shear-free Raychaudhuri reduction, two
transverse dimensions, Jacobson's endpoint condition `theta = 0` at `P`, affine
normalisation, a prescribed (not self-consistent) curvature profile, and absence of
caustics wherever an interpretation through `theta` is required.

---

## 0. Transfer-matrix set-up

For `v = (psi, psi')^T` the forward transfer matrix `M_f` satisfies `v(L) = M_f v(0)`.
Free flight over `d` is `P(d) = [[1,d],[0,1]]`; a point pulse of amplitude `a` is
`B_a = [[1,0],[-eps a/2, 1]]`; a cell of width `h` with the pulse at its centre is
`M_a = P(h/2) B_a P(h/2)`. For a train `w = (a_1, ..., a_n)` read left to right in `x`,
`MM(w) = M_{a_n} ... M_{a_1}`. Since `det M_f = 1` and `v(L) = (1,0)^T`,

```
psi_f(0) = (M_f)_22 ,        psi'_f(0) = -(M_f)_21 .            (0.1)
```

Write `tau(M) = S M^{-1} S` with `S = diag(1,-1)`. For `det M = 1`,
`tau([[a,b],[c,d]]) = [[d,b],[c,a]]`: **`tau` swaps the diagonal and fixes both
off-diagonal entries**, and `tau` is an anti-homomorphism, `tau(MN) = tau(N) tau(M)`.

---

## Theorem 1 (Volterra hierarchy)

For `f` integrable on `[0,L]`,

```
psi(x) = 1 - (eps/2) int_x^L (t - x) f(t) psi(t) dt ,
psi(0; eps) = 1 + sum_{m>=1} (-eps/2)^m J_m(f) ,
J_m(f) = int_{0<x_1<...<x_m<L} x_1 prod_{j=1}^{m-1}(x_{j+1}-x_j) prod_j f(x_j) dx_j .
```

The series converges absolutely, with `|J_m| <= L^m ||f||_1^m / m!`, so `psi(0; eps)` is
an **entire** function of `eps` for `f` of finite total variation on a finite window.
For point pulses `J_m = 0` for `m` greater than the number of pulses, and `psi(0; eps)`
is a polynomial of degree equal to the pulse count.

The area response is

```
dA_f(eps) = eps J_1 - eps^2 ( J_1^2/4 + J_2/2 ) + O(eps^3) ,
J_1 = int_0^L x f(x) dx ,   J_2 = int_{x<y} x (y-x) f(x) f(y) dx dy .          (1.1)
```

*Status:* Volterra iteration is classical. (1.1) and the point-pulse truncation are
verified exactly against the transfer matrices in `code/cpAB.py` (checks A0, A2).

**Corollary 1.1 (first-order blindness, the repository's existing result).** The
`eps`-coefficient of `dA_f` is exactly `J_1`, so at first order the response sees only
the zeroth and first moments of the stress profile.

**Corollary 1.2 (second order restores information).** `f_A = (1,1,2,2,1)` and
`f_B = (1,2,1,1,2)` on five unit slots have identical total stress `7` and identical
`J_1 = 37/2`, but `J_2(f_A) = 48` and `J_2(f_B) = 54`, giving
`dA_A - dA_B = 3 eps^2 + O(eps^3)`. Increasing perturbative resolution therefore
recovers information lost at first order.

---

## Theorem 2 (reflection identity)

For **any** integrable `f` on `[0,L]`, with `f_rev(x) = f(L-x)`,

```
M_{f_rev} = S M_f^{-1} S = tau(M_f) .                                           (2.1)
```

*Proof.* If `psi'' = -(eps/2) f psi`, set `phi(x) = psi(L-x)`. Then `phi'(x) = -psi'(L-x)`
and `phi'' = -(eps/2) f_rev phi`, so `phi` solves the reversed problem and
`(phi, phi')(x) = S (psi, psi')(L-x)`. Evaluating at the two endpoints gives
`M_{f_rev} S v(L) = S v(0) = S M_f^{-1} v(L)` for every `v(L)`. QED

**Corollary 2.1.** If `f` is reflection-symmetric then `M_f = tau(M_f)`, i.e.
`(M_f)_11 = (M_f)_22`, and therefore

```
psi_f(0) = (M_f)_22 = (1/2) tr M_f .                                            (2.2)
```

**Corollary 2.2.** A cell profile symmetric about its own midpoint has a cell transfer
matrix with equal diagonal entries, hence `tau`-fixed. No weak-drive or narrow-pulse
assumption is used.

*Status:* (2.1) is standard; it is the Raychaudhuri instance of the reversal/reciprocity
relation for 1-D layered media. Verified exactly in `code/cpC.py` (C1, C1b).

---

## Theorem 3 (cyclic-conjugate criterion) — **sharp, necessary and sufficient**

Let a train be a concatenation of cells, each symmetric about its own midpoint (widths
may differ by symbol). Split it as `w = p.s` and let `v = s.p` be the cyclic conjugate.
Put `P = MM(p)`, `Q = MM(s)`. Then `MM(w) = QP`, `MM(v) = PQ`, and

```
psi_w(0; eps) - psi_v(0; eps) = (QP)_22 - (PQ)_22 = P_12 Q_21 - P_21 Q_12 .     (3.1)
```

Hence

```
psi_w(0; eps) = psi_v(0; eps) for all eps   <=>   P_12 Q_21 = P_21 Q_12 ,
```

i.e. exactly when the off-diagonal vectors `(P_12, P_21)` and `(Q_12, Q_21)` are
proportional.

*Status:* verified as an exact equivalence on 18 045 (word, split) pairs over a
three-letter alphabet with symbolic amplitudes, `code/cpDEF.py` (C4). The arithmetic
core is formalised in Lean, `lean/HalfShift.lean` (`conj_diff`, `conj_iff`).

---

## Theorem 4 (palindromic half-shift) — the headline degeneracy

Let `U` be any finite word over a positive amplitude alphabet, `U^rev` its reversal, and

```
w_A = U U^rev ,     w_B = U^rev U .
```

Both are palindromes and each is a cyclic half-shift of the other. Then

```
psi_{w_A}(0; eps) = psi_{w_B}(0; eps)      for every eps,                        (4.1)
```

and consequently `dA_{w_A}(eps) = dA_{w_B}(eps)` for every amplitude, exactly and at
all orders.

*Proof.* Let `A = MM(U)`. Each cell is symmetric, so by Corollary 2.2 each cell matrix is
`tau`-fixed; since `tau` is an anti-homomorphism, `MM(U^rev) = tau(A)`. Concatenation
composes as `MM(V W) = MM(W) MM(V)`, so `MM(w_A) = tau(A) A` and `MM(w_B) = A tau(A)`.
By Theorem 3 with `P = A`, `Q = tau(A)`, the off-diagonals of `Q` equal those of `P`, so
the cross-product vanishes and the `(2,2)` entries agree. (Equivalently: both words are
palindromes, so (2.2) applies to each, and `tr(XY) = tr(YX)`.) QED

*Status:* verified on 1 092 words `U` over a three-letter alphabet with `|U| <= 6`
(1 014 giving distinct source profiles), and symbolically over `Q[a,b,c]`,
`code/cpC.py` (C2, C2b); Lean core `half_shift`.

**Theorem 4 is exact, not perturbative.** It is an identity of entire functions of `eps`,
verified numerically at `eps = 2` for continuous profiles (Theorem 6).

---

## Theorem 5 (a non-palindromic degenerate family) — **beyond the half-shift**

For any word `X` and any `j >= 1`, put `w = X^j X^rev` and `v = X^rev X^j`. Then
`psi_w(0; eps) = psi_v(0; eps)` for every `eps`.

*Proof.* `N = MM(X)`. By Cayley–Hamilton `N^j = u_j N + v_j I`, so
`(N^j)_12 = u_j beta` and `(N^j)_21 = u_j gamma`, where `(beta, gamma)` are the
off-diagonals of `N`. And `MM(X^rev) = tau(N)` has off-diagonals `(beta, gamma)` as
well. So `P_12 Q_21 = u_j beta gamma = P_21 Q_12` and Theorem 3 applies. QED

For `j >= 2` and `X` not a palindrome, **neither `w` nor `v` is a palindrome**: the
smallest witness is `w = (1,2,1,2,2,1)`, `v = (2,1,1,2,1,2)`. So the palindromic
half-shift is *not* the complete picture; Theorem 3 is.

*Status:* verified on 72 `(X, j)` pairs with symbolic amplitudes, 48 of them
non-palindromic, `code/cpDEF.py` (C5, C5b).

---

## Theorem 6 (continuous finite-width extension)

Theorems 2–5 use only (i) the reflection identity, valid for arbitrary integrable `f`,
(ii) symmetry of each cell about its own midpoint, and (iii) `tr(XY) = tr(YX)`. None of
these is perturbative. Therefore the degeneracies hold **exactly** for arbitrary
integrable nonnegative cell profiles that are symmetric about their own midpoints and
**supported within their own cells**, at every amplitude, with pulse widths and shapes
allowed to vary by symbol.

*Status:* verified at `eps = 0.05, 0.25, 1, 2` for symmetric rectangles (two fill
fractions, including cells touching) and smooth compactly supported bumps; agreement to
`<= 6.3e-12`, i.e. solver tolerance, `code/cpC3.py`.

**Boundary of validity.** For pulses with *overlapping* tails the per-cell factorisation
fails and the theorem does **not** apply. Both trains are still palindromes, so (2.2)
still holds for each, but the traces need not agree. For the repository's Gaussians the
measured residual at `eps = 1` is `0.51` times the out-of-cell tail mass
`erfc(h / (2 sigma sqrt 2))`, giving `4.3e-2` at `sigma = 0.3h` and `2.9e-7` at the
repository's released width `sigma = h/10`. **No exact equality is claimed for
overlapping or window-truncated Gaussians.**

**Necessity of the hypotheses.** Shifting each rectangle off its cell centre by `0.15h`
destroys the degeneracy (`|dA_A - dA_B|` from `7.6e-4` to `2.5e-1`). The odd-length
analogue `U c U^rev` vs `U^rev c U`, with both words palindromic, is **false**: `0` of
`72` tested pairs agree, the obstruction being the commutator term `tr(X [C, A])`.

---

## Theorem 7 (complementary recovery)

With `[[a,b],[c,d]] = MM(U)` and `det = 1`,

```
MM(U U^rev) = [[ad+bc, 2bd], [2ac, ad+bc]] ,
MM(U^rev U) = [[ad+bc, 2ab], [2cd, ad+bc]] .                                    (7.1)
```

The diagonals agree — which is the blindness — and

```
psi'_{w_A}(0) - psi'_{w_B}(0) = 2 c (d - a) .                                   (7.2)
```

So the initial expansion `psi'(0)`, equivalently `theta(0) = 2 psi'(0)/psi(0)`,
**separates the two sources exactly when `MM(U)_21 != 0` and `MM(U)` has unequal
diagonal entries** — the latter meaning precisely that `U` is not itself
reversal-symmetric, in which case `w_A = w_B` as words and there is nothing to separate.
The full transfer matrices coincide only in that degenerate case.

For the four-pulse example at `a = 2, b = 1`:

```
psi_A(0;eps) = psi_B(0;eps) = 1 - 6 eps + (43/8) eps^2 - (3/2) eps^3 + (1/8) eps^4 ,
psi'_A(0;eps) = 3 eps - (25/4) eps^2 + (5/2) eps^3 - (1/4) eps^4 ,
psi'_B(0;eps) = 3 eps - (19/4) eps^2 + 2 eps^3 - (1/4) eps^4 .
```

*Status:* (7.1), (7.2) verified symbolically, `code/cpC.py` (D1a–D1f); the separation
is verified at `eps = 2` for continuous profiles, `code/cpC3.py` (C3b). Lean core
`half_shift_derivative`.

---

## Theorem 8 (homogenisation bound)

Let `G(t) = int_0^t (f_eta - fbar) ds` with `G(0) = 0` and `sup_t |G(t)| <= C eta`. Then

```
sup_x |psi_eta(x) - psi_bar(x)|
    <= (eps/2) L C eta (1 + P + L P') exp( (eps/2) L ||fbar||_1 ) ,
```

with `P = sup |psi_eta|`, `P' = sup |psi_eta'|`.

*Proof sketch.* Subtract the two Volterra equations; integrate the source term by parts
with `u(t) = (t-x) psi_eta(t)`, `u(x) = 0`, using `|G| <= C eta`; apply Grönwall to the
remaining Volterra term. QED

**Weak convergence of the stress suffices**; pointwise convergence is not needed and does
not hold.

*Status:* the bound is respected with a measured constant `<= 0.454` over three
families, `code/cpG.py` (G1c). Balanced trains homogenise (discrepancy and error both
fall by more than an order of magnitude from `N = 8` to `N = 256`); a clumped train with
identical total stress and identical slot count does not homogenise at all (error flat,
a factor 95 larger at `N = 256`). **The decay is not a clean factor 2 per doubling** —
the running discrepancy of a Sturmian prefix is bounded but not monotone in `N` — so only
the `O(eta)` bound is claimed, not a rate.
