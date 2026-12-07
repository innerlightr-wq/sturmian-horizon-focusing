# Theorems — Campaign II

Model, conventions and scope are those of Campaign I
(`~/scratch/horizon-observational-blindness-2026-12-06/THEOREMS.md`), restated here only
where needed. Throughout, `x in [0,L]`, `psi'' = -(eps/2) f(x) psi`, `psi(L) = 1`,
`psi'(L) = 0`, `A = psi^2`, `dA_f(eps) = 1 - psi_f(0;eps)^2`, and

```
v(L) = MM(w) v(0),   det MM = 1,   psi_f(0) = (MM)_22 ,   psi'_f(0) = -(MM)_21 .
```

`tau(M) = S M^{-1} S = [[d,b],[c,a]]`: exchanges the diagonal, **fixes** both
off-diagonal entries, and is an anti-homomorphism. `tau(MM(w)) = MM(w^rev)` for any
integrable profile.

Everything is conditional on: shear-free, twist-free Raychaudhuri reduction; two
transverse dimensions; Jacobson's endpoint condition; a **prescribed** curvature
profile, not a coupled Einstein–matter evolution; the null-contracted Einstein equation
**assumed**; and `psi != 0` wherever an interpretation through `theta` is used.

---

## Theorem 1 (block-exchange identity and criterion) — sign verified

For `w = p.s` and `v = s.p`, with `P = MM(p)`, `Q = MM(s)`:

```
psi_w(0;eps) - psi_v(0;eps) = P_12 Q_21 - P_21 Q_12 .                        (1.1)
```

Hence `psi_w(0;.) = psi_v(0;.)` **iff the determinant `det[[P_12,P_21],[Q_12,Q_21]]`
vanishes identically in `eps`.**

The determinant form is the correct statement. Calling the two off-diagonal vectors
"proportional" presumes at least one is nonzero; the condition also holds when either
**vanishes**, which is a different degenerate case. For nonempty point-pulse blocks
with positive amplitudes neither vanishes identically (`MM_12` carries the free-flight
length at order `eps^0`, `MM_21` carries `-eps(sum a_i)/2`), so there the two readings
agree — but the general statement is the determinant.

*Verified:* 4 923 (word, split) pairs, 3-letter alphabet, `n = 2..6`, symbolic
amplitudes, `code/cpA.py` A0. Lean `conj_diff`, `conj_iff`.

---

## Theorem 2 (arbitrary-power equivalence)

For any block `X`, `R = X^rev`, and any `j, k >= 1`,

```
w = X^j R^k      and      v = R^k X^j
```

have identical complete endpoint responses.

*Proof.* `N = MM(X)` with off-diagonals `(beta, gamma)`. By Cayley–Hamilton and
`det N = 1`, `N^j = u_j N + v_j I`, so `(N^j)_12 = u_j beta`, `(N^j)_21 = u_j gamma`.
Reflection preserves off-diagonals, so `tau(N)` also has `(beta, gamma)` and
`tau(N)^k` has `(u'_k beta, u'_k gamma)`. The determinant in (1.1) is
`u_j u'_k (beta gamma - gamma beta) = 0`. QED

The two words are **distinct** unless `X` is a palindrome or `j = k` with `X^j = R^k`;
they are **palindromic exactly when `j = k`**; their **total length is odd** whenever
`|X|(j+k)` is odd, which does occur. The full transfer matrices never coincided in the
census, and `psi'(0)` separated every distinct pair.

*Verified:* 351 `(X, j, k)` triples with symbolic amplitudes; 216 distinct, 144
non-palindromic, 120 of odd length. `code/cpA.py` A2.

> This is a **different mechanism** from the refuted odd-length construction
> `U c U^rev` vs `U^rev c U` of Campaign I, whose obstruction is the commutator
> `tr(X[C,A])`. Here the middle does commute through, because every factor lies in the
> same off-diagonal ray.

---

## Theorem 3 (palindromic block words) — **strictly stronger, and exhaustive to n = 9**

Let `X` be a block, `R = X^rev`, `N = MM(X)` with off-diagonal vector `(beta, gamma)`,
and put

```
D(N) = { M : M_12 gamma = M_21 beta } .
```

**Lemma.** If `K` has off-diagonal vector `(beta, gamma)` and `M in D(N)`, then
`K M K in D(N)`.
*Proof.* `K = [[k1,beta],[gamma,k4]]`, `M = [[m1, lam beta],[lam gamma, m4]]`. Then
`(KMK)_12 = beta[(k1 m1 + lam beta gamma) + k4(k1 lam + m4)]` and
`(KMK)_21 = gamma[k1(m1 + k4 lam) + (lam beta gamma + k4 m4)]`; the two bracketed
scalars agree term by term. QED

**Theorem.** Every block word `B` over `{X, R}` that is a **palindrome in the blocks**
has `MM(B) in D(N)`.
*Proof.* Induction. Empty gives `I` (`lam = 0`); a single block gives `N` or `tau(N)`,
both in `D(N)`. A longer palindrome has equal first and last blocks, `B = c B' c`, and
`MM(B) = M_c MM(B') M_c`, so the lemma applies. QED

**Corollary.** For **any** two palindromic block words `B1, B2` over `{X, R}`, the
trains `w = B1.B2` and `v = B2.B1` have identical complete endpoint responses.

This **contains** Theorem 2 (`B1 = X^j`, `B2 = R^k`), the half-shift theorem of
Campaign I (`B1 = X`, `B2 = R`), and three `n = 8` binary pairs that lie outside both
(e.g. `B1 = X`, `B2 = XRX`).

*Verified:* 780 palindromic block words for the lemma; 648 distinct corollary pairs
(552 non-palindromic as words, 224 of odd length); and **exhaustively, every degenerate
cyclic-exchange pair over the binary alphabet up to `n = 9` is accounted for**
(20 of 3 487 conjugate pairs, 0 unexplained). `code/cpA.py` A3–A3d. Lean `D_conj`,
`D_tau`.

**No complete classification of the determinant criterion is claimed beyond `n = 9`.**

---

## Theorem 4 (sharp discrete ambiguity) — the priority theorem

Class: `n = 2m` equally spaced point pulses of spacing `h`, masses in `{a, b}` with
`a > b > 0`, window `L = nh` fixed. Target
`mu_2(w) = h^2 sum_i w_i (i - (n-1)/2)^2`, the **midpoint-centred** second moment (not
the centroid-centred one). Observer `O_inf(f) = {dA_f(eps) : eps in I}` for a nonempty
open interval `I`. Then

```
omega_{mu_2, O_inf}(0)  =  (a - b) h^2 n floor(n^2 / 16) ,                   (4.1)
```

and by the Chebyshev-centre identity the minimax error of any estimator of `mu_2` from
`O_inf` is exactly half of that.

*Proof, in four steps.*

**Step 1 (the observer determines `psi` and the mass count).** `dA = 1 - psi(0)^2`, so
equality on an open interval gives equality of `psi(0;.)^2` as polynomials; two
polynomials with equal squares differ by a sign, fixed by `psi(0;0) = 1`. Hence
`psi_w(0;.) = psi_v(0;.)`. For pulses at `x_i = (i + 1/2)h`,

```
J_n = x_0 prod_{j=0}^{n-2}(x_{j+1} - x_j) prod_i w_i = (h^n / 2) prod_i w_i ,
```

the `eps^n`-coefficient of `psi(0;eps)` up to `(-1/2)^n`. With two fixed distinct
positive masses, `prod_i w_i = a^k b^{n-k}` is strictly monotone in `k`, so **the
high-mass count `k` is determined**.

**Step 2 (rearrangement).** With `k` fixed and `c_i = i - (n-1)/2`, `mu_2` is maximised
by placing the high masses at the `k` largest `c_i^2` and minimised at the `k` smallest.
So any two words in one fibre satisfy `|mu_2(w) - mu_2(v)| <= (a-b) h^2 D(k)`, where
`D(k)` is the corresponding range of `sum c_i^2`.

**Step 3 (evaluating `D`, even and odd counts separately).** With `n = 2m` the values
`c_i^2` are `((2t-1)/2)^2`, `t = 1..m`, each twice. With `S(r) = sum_{t<=r}(2t-1)^2 =
r(4r^2-1)/3`,

```
D(2l)   = (1/2)[S(m) - S(m-l) - S(l)] = 2 m l (m-l) = n l (m-l) ,
D(2l+1) = m [ 2 l (m-l) + m - 2l - 1 ] ,
```

the first using the polynomial identity `m^3 - (m-l)^3 - l^3 = 3 l (m-l) m`.
`max_l l(m-l) = floor(m^2/4)`, so the even maximum is `n floor(m^2/4)`. For odd counts
the bracket is maximised at `l = (m-1)/2`, giving `m(m^2-1)/2`, which is
`<= 2m floor(m^2/4)` with **equality exactly when `m` is odd**. So the global maximum
over all `k` is `n floor(m^2/4) = n floor(n^2/16)`. The odd case is derived, **not
silently inherited from the even case.**

**Step 4 (attainment).** With `U = a^l b^{m-l}`,

```
w_A = U U^rev = a^l b^{2(m-l)} a^l      (outermost, 2l high masses)
w_B = U^rev U = b^{m-l} a^{2l} b^{m-l}  (innermost, 2l high masses)
```

is a palindromic half-shift pair, hence an exact all-orders collision, and it realises
the extremes of Step 2 for `k = 2l`. Taking `l = floor(m/2)` attains the bound. QED

*Verified:* the exact range formulas for `m = 1..12` and every admissible `l`; the
even/odd comparison for `m = 1..24`; attainment for `n = 2..16`; and the modulus itself
by **exhaustive enumeration of all `2^n` words** at `n = 2, 4, 6, 8, 10, 12`
(4 096 words at `n = 12`). The constant scales exactly as `(a-b)h^2`, checked at
`(a,b,h) = (3,1,1), (5,2,1), (2,1,3), (7,3,2)`. `code/cpB.py`. Lean
`sum_odd_squares_gap`, `even_count_range`, `odd_count_range`,
`product_le_quarter_square`.

### Theorem 4' (odd train lengths): an arithmetic dichotomy

For **odd** `n`, the modulus is **zero for every odd prime `n` tested** — `n = 3, 5, 7,
11, 13` all give `omega = 0` with **not a single degenerate fibre** over the full
`2^n`-word census — and strictly positive for odd composite `n`: `omega(9) = 24`,
`omega(15) = 120`.

The mechanism is consistent: Theorem 3 needs a block length `m` with `1 < m < n` and
`m | n`, which a prime `n` does not admit. **This is an explanation, not a proof**: it
would be a proof only if Theorem 3 were known exhaustive for all `n`, and that is
verified only to `n = 9`. No odd-length formula is fitted to two composite data points.
The odd-length rearrangement bound is **not** attained at any odd `n` tested.

---

## Theorem 5 (sharp normalised continuous ambiguity)

Class: window `L`, bounds `0 < b < a`, total stress `M_0 = L[b + (a-b)p]` with
`0 <= p <= 1` **fixed as a class assumption**; sources measurable with `b <= f <= a`
and `int f = M_0`. Target `mu_2(f) = int (x - L/2)^2 f`, normalised
`mu_2hat = mu_2 / (M_0 L^2)`.

Extremisers: `f_A` = `a` on the two outer intervals of length `pL/2` each and `b` in the
centre; `f_B` = `a` on the central interval of length `pL` and `b` outside. With
`U` = (`a` on `pL/2`, then `b` on `(1-p)L/2`), a block of length `L/2`,

```
f_A = U U^rev ,     f_B = U^rev U ,
```

so the half-shift theorem applies **exactly** — an ODE statement, not a narrow-pulse
approximation. Then

```
mu_2(f_A) - mu_2(f_B) = (a-b) L^3 p(1-p) / 4 ,                               (5.1)
mu_2hat(f_A) - mu_2hat(f_B) = (a-b) p(1-p) / (4[b + (a-b)p]) .               (5.2)
```

**Sharpness.** Write `f = b + (a-b) g` with `0 <= g <= 1` and `int g = pL`. Then
`mu_2(f) = b L^3/12 + (a-b) int (x-L/2)^2 g`, and maximising over `g` is the classical
**bathtub principle**: the maximiser is the indicator of a superlevel set of
`(x-L/2)^2`, i.e. `f_A`; the minimiser the indicator of a sublevel set, i.e. `f_B`.
Both lie in the class and in **one** `O_inf` fibre, so the modulus equals the whole-class
range: (5.1) and (5.2) are **sharp**.

**Equal fractions.** At `p = 1/2`,

```
omega_{mu_2hat, O_inf}(0) = (a - b) / (8(a + b)) ,       = 1/24 for a = 2, b = 1.
```

Dimensionless: the ambiguity survives removal of **both** the window scale `L` and the
total stress `M_0`.

**Optimal asymmetry.** Maximising `F(p) = (a-b)p(1-p)/(4[b+(a-b)p])` gives
`(a-b)p^2 + 2bp - b = 0`, so

```
p_* = sqrt(b) / (sqrt a + sqrt b) ,       F(p_*) = (sqrt a - sqrt b) / (4(sqrt a + sqrt b)) ,
```

and at the optimum `b + (a-b)p_* = sqrt(ab)` exactly: **the worst normalised ambiguity
occurs precisely when the mean stress equals the geometric mean of the amplitude
bounds.**

*Scope.* `F(p_*)` maximises over fixed-mass classes indexed by `p`. It is **not** a
modulus over the union of those classes, in which observationally equivalent sources
could have different total masses; the union class is not treated.

*Verified:* exact collision at 72 `(a,b,p,L,eps)` points including `eps = 5`; (5.1) and
(5.2) on 60 exact rational points; the bathtub bound against 9 000 random admissible
profiles; the `p = 1/2` constant at five `(a,b)`; `p_*` and `F(p_*)` against a
200 001-point grid at five `(a,b)`. `code/cpC.py`.

### Theorem 5' (smooth profiles)

The half-shift theorem needs **no cell-symmetry hypothesis at all**: the reflection
identity holds for arbitrary integrable `f`, so for an arbitrary `g` on `[0, L/2]`,
`f_A = g` then its reflection and `f_B` = the reflection then `g` are an exact
collision. Verified for three smooth generators at `eps` up to 10, residual at the
discretisation floor, with `psi'(0)` separating each.

Smooth approximations of the bathtub extremisers **approach** the sharp constant
monotonically but each lies strictly below it: at transition width `0.001` the
normalised gap is `0.04166612` against `1/24 = 0.04166667`. **The supremum is approached,
not attained, in a smooth class** — the bathtub maximiser is an indicator function.

---

## Theorem 6 (embedding obstruction and compositional stability)

If `A` and `B` have equal diagonal entries, then for any external factors `P, Q`

```
(P A Q)_22 - (P B Q)_22 = P_21 (A-B)_12 Q_22 + P_22 (A-B)_21 Q_12 .          (6.1)
```

With `P = Q = I` this vanishes (`P_21 = Q_12 = 0`) — which is exactly why an isolated
substitution is invisible. For a half-shift pair, `(A-B)_12 = 2b(d-a)` and
`(A-B)_21 = 2c(a-d)` with `[[a,b],[c,d]] = MM(U)`, so (6.1) becomes
`2(d-a)[ b P_21 Q_22 - c P_22 Q_12 ]`.

**Compositional stability, sharply.** Equality of **full transfer matrices** is
compositional; equality of the endpoint entry alone is **not**. Empirically, embedding
the invisible core `1221` vs `2112` between external words leaves it invisible in only
2 of 84 cases. An all-orders endpoint collision is a statement about a **closed**
system.

*Verified:* (6.1) as a symbolic identity in 14 independent variables; the embedding
census. `code/cpDE.py` D, D1a–D1d.

---

## Theorem 7 (constructive inverse-string reconstruction)

For a `j`-pulse train with terminal data `(1,0)` at `L`, `psi` at the left end has
degree `j` in `eps`. Propagating in from `x = 0` forces the top coefficient to cancel at
each step, and the cancellation condition determines the next mass — and, at the first
step, the spacing:

```
h   = -2 [eps^n] psi(0) / [eps^n] psi'(0) ,
a_i = 2 [eps^{n-i+1}] psi'_{i-1} / [eps^{n-i}] psi_i .
```

So `(psi(0;.), psi'(0;.))` determines the pulse **count**, the **spacing** and the
**ordered** list of masses. This is the Stieltjes continued-fraction algorithm for a
discrete Krein string, specialised to this boundary-value problem; **the machinery is
classical and no originality is claimed for it.**

**Consequence (Theorem 7').** Separation by `psi'(0)` is a **theorem**, not a finite
sample: since the pair determines the train uniquely, two distinct trains cannot share
both, so on every endpoint-degenerate pair `psi'(0;.)` must differ as a polynomial.
This supplies the argument Campaign I was missing.

**Identifiability is not stability.** Each peeling step divides by a leading
coefficient. No conditioning claim is made.

*Verified:* exact reconstruction of 3 279 words over a 3-letter alphabet, `n = 1..7`,
with `h` recovered and not supplied; and at `h = 1, 3/2, 1/2, 7/3` with masses in
`{1,2,5}`. The algorithm reads only the two boundary polynomials and never sees the
word. `code/cpDE.py` E2–E4.

---

## Theorem 8 (target-specific visibility)

Under `O_inf`, on the binary point-pulse class:

| target | status |
|---|---|
| total stress `M_0` | **recoverable** (`omega = 0`), by Step 1 of Theorem 4 |
| first moment `M_1` | **recoverable** (`omega = 0`), it is the `eps`-coefficient |
| midpoint second moment | **NOT** recoverable; `omega` given by Theorem 4 |
| centroid-centred variance | **NOT** recoverable |
| stress in the first half-window | `omega = 0` at every `n` tested to 12 — **proved only for the palindromic sub-family**, where both halves carry `M_0/2`; **not promoted to a theorem** |
| stress in a quarter-window | **NOT** recoverable (`omega = 1, 1, 2, 2, 3` at `n = 4, 6, 8, 10, 12`) |
| initial expansion `psi'(0)` | separates, by Theorem 7' |

**The complete endpoint observer sees the source's total and its centre exactly, and is
blind to its spread and to the ordering of its internal activity.**
