# Attribution

Primary sources consulted on 7–8 December 2026. Each principal claim carries **two separate
statuses**. "Not located in the literature reviewed" is **not** a proof of originality and is
not used as one anywhere.

## Sources verified

### 1. Haah, *Product decomposition of periodic functions in quantum signal processing*, Quantum 3 (2019) 190 — arXiv:1806.10236

**Theorem 2, as stated in the paper.** Let `E_n` be the class of `2x2`-matrix Laurent
polynomials `F(t) = sum_{j=-n}^{n} C_j t^j` with `F(eta) in SU(2)` for `|eta| = 1` and
exponents in `{-n, -n+2, ..., n-2, n}`. The elementary factor is
`E_P(t) = t P + t^{-1}(I - P)` with `P` a rank-one orthogonal projector. Then every
`n`-fold product `E_{P_1}...E_{P_n}` lies in `E_n`, and conversely every `F in E_n` of degree
`n` admits a **unique** decomposition into such primitive factors together with an `SU(2)`
residual `E_0`; the projectors are uniquely determined and recovered from the **leading
coefficient** via `P_n = C_n^dagger C_n / Tr(C_n^dagger C_n)`.

**The correspondence, verified symbolically** (8.1.1, 8.1.2). Since
`E_P(z)^m = z^m P + z^{-m}(I - P)` for a projector,

    W_j(z^2) = z^{m_j} E_{P_{j,-}}(z)^{m_j},     m_0 = 7, m_1 = 11,

so `M_w(z^2) = z^D (product of D elementary factors)` with `D = 7 n_0 + 11 n_1`. Our model is
a **sub-family** of Haah's class in which the projectors repeat in blocks of 7 and 11, up to
the explicit monomial `z^D` that moves it off the even-spaced exponent support.

**What Theorem 2 supplies:** injectivity of `w -> M_w` as a Laurent-matrix function, and a
leading-coefficient recovery procedure — which is precisely the mechanism of the Campaign I/II
vector decoder. Those are **instances**, claimed as such.

**What it does not supply:**
(a) the Bell observable sees only `chi_w`, the autocorrelation of **one scalar component** of
`M_w e_2`, which is strictly less data — appending a trailing `1` changes `M_w` but leaves
`V_{w,1}` unchanged (8.1.3). A full-matrix factorisation theorem consequently cannot settle
(H-SCI) or (H-RSF);
(b) evaluation at a single transcendental point, which needs Hermite–Lindemann;
(c) the monomial prefactor `z^D`, which must be stated explicitly.

### 2. Beinert and Plonka, *Ambiguities in one-dimensional discrete phase retrieval from Fourier magnitudes*, J. Fourier Anal. Appl. 21 (2015) 1169–1198

**Proposition 2.1** (quoted): the **trivial** ambiguities are (i) shifts
`y[n] = x[n - n_0]`, (ii) the reflected conjugated signal `y[k] = conj(x[-k])`, and
(iii) rotation `y[n] = e^{i alpha} x[n]`.

**Corollary 3.5** (quoted): "the number of nontrivial solutions `B(omega)` of
`|B(omega)|^2 = A(omega)` may vary from 1 up to `2^{N-2}` depending on the zero set. In
particular, the phase problem is uniquely solvable up to trivial ambiguities if either
`P_A(z)` has only zeros on the unit circle or if all zeros up to one pair
`{gamma_j, gamma_j^{-1}}` lie on the unit circle."

**Their three trivial ambiguities are exactly ours** (8.2.1), and must be attributed:

| Beinert–Plonka | here |
|---|---|
| shift | multiplication by `T^k` |
| reflection + conjugation | reversal (conjugation vacuous: real coefficients) |
| rotation by `e^{i alpha}` | the sign `±1`, the only unimodular rational scalar |

So the normalisations (N1)–(N5) of `CLASSIFICATION_STATUS.md` **are** the classical
trivial-ambiguity quotient, not a device of this campaign.

**Does Corollary 3.5 subsume (H-RSF)? NO** (8.2.2, 8.2.3). Their uniqueness criterion is that
the autocorrelation's zeros lie on the unit circle up to one reciprocal pair. Here they do
not: `V_1` has many off-circle roots — 25 of 32 for the core `0010` — giving up to `2^25`
**complex** square-root solutions against 4 **rational** ones. The mechanism here is
**`Q`-irreducibility**, not unit-circle localisation: a self-reciprocal `Q`-irreducible factor
cannot be split, so its reciprocal pairs are not independently flippable over `Q` even though
they are over `C`.

### 3. Edidin, *The geometry of ambiguity in one-dimensional phase retrieval*, SIAM J. Appl. Algebra Geom. 3 (2019) 644–660 — arXiv:1811.06963

Introduces a **root covering** in which any two signals with the same Fourier intensity differ
by a trivial covering ambiguity, and studies the incidence variety of pairs with equal
intensity modulo global phase. This is the geometric form of the same classical picture; cited
for the framework, with no claim attached.

### 4. Horodecki, Horodecki and Horodecki, Phys. Lett. A 200 (1995) 340–344 — doi:10.1016/0375-9601(95)00214-N

The maximal CHSH value of a two-qubit state is `2 sqrt(M(rho))` with `M` the sum of the two
largest eigenvalues of `T^T T`. For a **pure** two-qubit state this is `2 sqrt(1 + C^2)` with
`C` the concurrence. Here `C = 2p|V_1 V_2|` and `|V_1|^2 + |V_2|^2 = 1`, so
`C^2 = p^2(1 - chi^2)` and `S_w = 2 sqrt(1 + p^2(1 - chi_w^2))`. Verified independently
against the concurrence route at 40 digits (3.0), and `S_* = 2 sqrt(1+p^2) <= 2 sqrt 2` with
equality exactly at `p = 1` (8.3.1) — so the model never exceeds Tsirelson, and Campaign II's
`sqrt 5` boundary is the `p = 1/2` ceiling, **not** Tsirelson's bound.

## The two statuses, separately

| claim | PROOF STATUS | ATTRIBUTION STATUS |
|---|---|---|
| second-moment count identity | proved | candidate contribution |
| **fourth-moment identity with `G(w)`** | **proved** | **candidate contribution** |
| `Delta''` and `Delta^{(4)}` coefficients | proved | application |
| `S_{u1} = S_u`, `S_{u0} != S_u` | proved | candidate contribution |
| **prefix-history decoder** | **proved** | **candidate contribution** |
| finite-horizon guarantee `eta < delta_N/4` | proved | classical thresholding |
| gate-calibration tolerance | proved | application |
| `delta_N -> 0` on the all-exchange family | proved | candidate contribution |
| **fixed state distance along `0^n`** | **proved** | **candidate contribution** |
| `S_w` formula | proved | classical (Horodecki 1995) |
| trivial ambiguities = shift / reversal / sign | proved | classical (Beinert–Plonka Prop. 2.1) |
| complex ambiguity count up to `2^{N-2}` | quoted | classical (Beinert–Plonka Cor. 3.5) |
| full-matrix factorisation uniqueness | quoted | classical (Haah 2019, Thm. 2) |
| vector decoder from the leading coefficient | proved | specialization of Haah Thm. 2 |
| rational divisor count 4 / 2 | proved **given (H-RSF)** | application of Fejér–Riesz |
| (H-RSF) **palindromic half** | **OPEN** — the earlier proof is withdrawn (ledger F2); verified for palindromic cores `|core| <= 14` | candidate contribution |
| (H-RSF) non-palindromic half | conjecture (`|core| <= 11`) | candidate contribution |
| anti-self-reciprocity at a palindromic core (`lem:antisr`) | **proved**, and necessary for any proof of the palindromic half, but shown insufficient by counterexample | candidate contribution |
| (H-SCI) on stripped cores | conjecture (`|core| <= 16`) | candidate contribution |
| terminal fibre = core up to reversal | **conditional** | candidate contribution |

## Earlier Sturmian findings

Retained at their **actual computational scope** and no new Sturmian campaign is opened.
Campaign II's palindromic-core enrichment stands as a finite observation at matched core
length `<= 160`, resting on the **classical** central-word structure (de Luca's iterated
palindromic closure; palindromic prefixes of characteristic Sturmian words are exactly the
central words). The re-seeding bug record is preserved and the artificial Sturmian-versus-random
signal is **not** rehabilitated.

## Remaining prior-art search, directed at the concrete contributions

Searched without locating an antecedent for: the second- and fourth-order **ordering
identities**; **exact history decoding** in this restricted model; the explicit **separation
between Bell sensitivity and state change**; and the **restricted-family phase-retrieval
classification** of (H-RSF). Gate-set tomography and randomised benchmarking address channel
and error estimation, not injectivity of a word-to-state map read through a Bell functional.
This is recorded as "not located", not as originality.
