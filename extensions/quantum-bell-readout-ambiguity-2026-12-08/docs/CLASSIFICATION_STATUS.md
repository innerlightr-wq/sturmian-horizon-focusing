# Status of the terminal-score classification

Code: `code/ck67.py` (18/18). Manuscript: Section 8.

## The two hypotheses, copied verbatim from Campaign II

Neither is restated, strengthened or renamed. Stable labels are assigned.

> **(H-RSF)** "Factor `V_1` over `Q`. If the core is a **palindrome**, every irreducible
> factor is self-reciprocal up to sign. If it is **not** a palindrome, exactly **one**
> irreducible factor fails to be self-reciprocal, it has multiplicity one, and its reciprocal
> does not divide `V_1`."
> — Campaign II, `docs/INTERNAL_BELL_INVARIANTS.md`; verified for all 512 cores of
> length `<= 10`.

> **(H-SCI)** "`V_1` alone is injective on cores — 2048 cores of length `<= 12`, 2048
> distinct `V_1`, zero collisions."
> — Campaign II, assertion C6.3.

## The chain, arrow by arrow

| arrow | statement | status |
|---|---|---|
| (1) | `S_w = S_v` ⟹ equal `chi^2` | **unconditional** — `S` strictly monotone in `chi^2` for `p > 0` (6.0.1) |
| (2) | equal `chi^2` ⟹ equal `chi` | **unconditional** — `chi(1) = -1` kills `chi_v = -chi_w` (6.0.2) |
| (3) | equal `chi` ⟹ equal autocorrelations of `V_1` | **unconditional** — `chi = 2 V_1(T)V_1(1/T) - 1` (6.0.3) |
| (4) | equal autocorrelation ⟹ restricted spectral-factor set | **CONDITIONAL on (H-RSF)** |
| (5) | restricted factor set ⟹ identical or reversed cores | **CONDITIONAL on (H-SCI)** |

Arrows (1)–(3) are theorems. Each hypothesis supplies exactly **one** arrow.

## A. The domain of scalar-component injectivity

On **unrestricted** words (H-SCI) is **FALSE**, and the counterexample is immediate: the final
letter acts leftmost and `W_1 = diag(1, T^11)` touches only the second component, so

    V_{1,u1}(T) = V_{1,u}(T)   for EVERY prefix u.

The smallest instance is `V_{1,0} = V_{1,01} = (1 - T^7)/2` (6A.1). The **second** components
do differ (6A.2), so the full **vector** map stays injective — which is exactly why
full-vector (or full-matrix) injectivity does **not** imply the scalar statement, and why
Haah's theorem cannot settle (H-SCI).

The intended domain is the set of **stripped cores** — words beginning and ending with `0`,
plus the empty core. Campaign II did state this domain in its deliverables; the
counterexample is recorded here so the unqualified phrase "`V_1` is injective" cannot be
reintroduced.

**Proof status: finite computational evidence.** Verified for all 32767 cores of length
`<= 16`, extending Campaign II's range of 12 (6A.3). A bounded attempt to turn the Campaign II
vector decoder into a `V_1`-only decoder **did not close**: peeling the last letter of a core
requires `V_2`, since
`V_{c,1} = ((1+T^7)/2) V_{c',1} + ((1-T^7)/2) V_{c',2}`, and unitarity returns `V_2` only up
to its own phase-retrieval ambiguity — the same obstruction one level down.

## B. (H-RSF) made precise

Every one of these conventions is load-bearing.

| convention | content |
|---|---|
| **field** | `V_1 in Q[T]`; irreducibility and factorisation over `Q`, not `R` or `C` where every factor would be linear or quadratic |
| **reciprocal** | for `g` with `g(0) != 0`, `ghat(T) := T^{deg g} g(1/T) in Q[T]` |
| **self-reciprocal up to sign** | `ghat = lambda g` for some `lambda in Q*` — i.e. **associate**. Necessary, not cosmetic: `T - 1` has `ghat = -(T-1)`, and a definition demanding `ghat = g` exactly would classify it as non-self-reciprocal and break both halves (6B.5) |
| **multiplicity** | "exactly one ... with multiplicity one" — **both** clauses needed; verified separately (6B.3) |
| **reciprocal clause** | "its reciprocal does not divide `V_1`" excludes `g` and `ghat` both appearing; verified separately (6B.4) |
| **empty core** | `V_1 = 0` there, so (H-RSF) is asserted for **nonempty** cores only; for those `V_1` has nonzero constant term and degree `7n + 11m > 0`, so no degenerate case arises |

**Proof status.** Verified for all 1024 cores of length `<= 11`, extending Campaign II's range
of 10 (6B.1, 6B.2).

### Progress: anti-self-reciprocity, and why it is NOT the palindromic half

**This section previously claimed the palindromic half as a theorem. That claim is
withdrawn** (`CORRECTION_LEDGER.md`, entry F2).

What is proved (`lem:antisr`): on the core domain
`V_{1,rev(w)}(T) = -T^{d(w)} V_{1,w}(1/T)`, so for a palindrome `rev(w) = w` and `V_1` is
**anti-self-reciprocal**.

What does **not** follow: that every irreducible factor is self-reciprocal up to sign. The
counterexample `f = (T-1)(T-2)(2T-1)` satisfies `T^3 f(1/T) = -f(T)` while `T-2` and `2T-1`
are distinct irreducibles exchanged by reciprocation (ckQ Q1.1-Q1.2). Anti-self-reciprocity
gives only that reciprocation *permutes* the factor multiset, so non-self-reciprocal factors
occur in pairs of equal multiplicity; nothing bounds the number of pairs, and that the number
is 0 or 1 is precisely what (H-RSF) asserts (Q1.3).

> **Both halves of (H-RSF) are open.** The palindromic half is verified for every palindromic
> core of length `<= 14` (Q2.1), which is a census, not a proof. `lem:antisr` is the
> ingredient any proof will have to use.

## C. Counting conventions

**Without a support normalisation the count is infinite.** For any integer `k`,
`(T^k U)(T) (T^k U)(1/T) = U(T) U(1/T)`, so every monomial shift of a solution is another
solution with the same autocorrelation (6C.1). The count of "four" or "two" is therefore
meaningful only with:

- **(N1)** `U in Q[T]` — an honest polynomial, not a Laurent polynomial;
- **(N2)** `deg U = d := deg V_1 = 7n + 11m`;
- **(N3)** `U(0) != 0`, equivalently `U` divides `P(T) := T^d V_1(T) V_1(1/T)` in `Q[T]`;
- **(N4)** the target autocorrelation fixed;
- **(N5)** real rational coefficients, with overall **signs counted**.

Under (N1)–(N5): **4** solutions for a non-palindromic core, **2** for a palindromic one,
namely `±V_1` and `±Vhat_1`. Imposing the physical realizer convention
`U(0) = +2^{-(r+1)} > 0` halves each to **2** and **1** — which is the count that matches the
Bell fibre, `{core, reversed core}` and `{core}`. Enumerated exhaustively over divisors of
`P`, not asserted (6C.2).

Note that **(N1)–(N5) are the classical trivial-ambiguity quotient** of Beinert–Plonka
Proposition 2.1 (shift / reflection-with-conjugation / rotation), not a device of this
campaign; see `ATTRIBUTION.md`.

## D. Realizability: spectral factors versus gate-alphabet realizers

These are different sets, and the difference is where the classification could fail. Every
realizer with the given autocorrelation is a rational square-root divisor of `P`; the converse
is an extra condition. Concretely, of the 4 divisors at a non-palindromic core exactly **2 are
realizers** — the two with positive constant term — so the inclusion is strict already in the
verified range (6D.1).

Both directions of the gap matter:

- a **failure** of (H-RSF) would enlarge the divisor set but would **not** by itself produce a
  new realizable Bell collision: the extra divisors would still have to be realizers;
- a finite **census of realizers** does **not** prove (H-RSF), which is a statement about
  factorisations of polynomials, not about words.

The reversal relation holds **on the stripped-core domain**:
`V_{1,rev(w)}(T) = -T^{d(w)} V_{1,w}(1/T)` with `d(w) = deg V_{1,w} = 7 n_0 + 11 m` (6D.2,
all 2048 cores of length `<= 12`). It **fails off** that domain: writing `w = c 1^b` with `c`
a core, `V_{1,w} = V_{1,c}` but `V_{1,rev(w)} = T^{11b} V_{1,rev(c)}`, so the two sides differ
by exactly `T^{11b}` — the relation holds for **none** of the off-domain words tested (6D.3).

## E. Retained status

> **`S_w = S_v  <=>  core(v) in {core(w), core(w)^rev}`**
> — `<==` **unconditional**; `==>` **CONDITIONAL** on (H-RSF) **in full, both halves** and on
> (H-SCI).

The all-length version is retained as a **conjecture**. Verified ranges: the fibre census for
`|core| <= 12` (Campaign II), (H-SCI) now to 16, (H-RSF) now to 11.

**Nothing else depends on either hypothesis.** The count identity, the fourth-order identity,
the decoder, the finite-horizon guarantee, the gate tolerance and the instability witness are
all unconditional and independently readable.

## What the restriction to Q buys, quantified

Beinert–Plonka's uniqueness criterion (zeros on the unit circle, up to one reciprocal pair)
**does not apply** here. `V_1` generally has many off-circle roots, and each one contributes an
independently flippable reciprocal pair of the autocorrelation:

| core | `deg V_1` | roots of `V_1` off the circle | complex solutions | rational count |
|---|---|---|---|---|
| `0` | 7 | 0 | `2^0` | 2 |
| `010` | 25 | 0 | `2^0` | 2 |
| `0010` | 32 | **25** | `2^25` | **4** |
| `0110` | 36 | 0 | `2^0` | 2 |
| `00110` | 43 | 36 | `2^36` | 4 |
| `01010` | 43 | 18 | `2^18` | 2 |
| `011010` | 54 | 47 | `2^47` | 4 |

(Counts stable from tolerance `1e-20` to `1e-4`.) So the mechanism here is
**`Q`-irreducibility, not unit-circle localisation**: a self-reciprocal `Q`-irreducible factor
cannot be split, so its reciprocal pairs are not independently flippable over `Q` even though
they are over `C`. That is the honest statement of what the rational restriction buys, and it
is why (H-RSF) is not an instance of the classical criterion.
