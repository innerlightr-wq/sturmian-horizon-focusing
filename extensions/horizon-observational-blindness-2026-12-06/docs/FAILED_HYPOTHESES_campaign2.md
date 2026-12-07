# Failed hypotheses and corrections — Campaign II

Every hypothesis the verification refuted, and every assertion I had to weaken.
Nothing is silently fixed.

## Refuted hypotheses

**H1. "The arbitrary-power family accounts for every degenerate cyclic exchange."**
**FALSE.** My first A3 assertion claimed exhaustiveness and failed immediately: three
binary pairs at `n = 8` lie outside it, e.g. `p = X`, `s = X R X` with `X = (1,2)`.
Chasing them produced **Theorem 3**, the palindromic-block-word theorem, which is
strictly stronger and *is* exhaustive to `n = 9`. **The failure was the result.**

**H2. "`p` and `s` arbitrary block words over `{X, X^rev}` suffices."** The natural
over-generalisation of Theorem 3. **FALSE**: 244 of 340 tested pairs are not
degenerate. Palindromicity of each block word is essential. Counterexample `p = X`,
`s = XR` with `X = (1,2)`.

**H3. "The first half-window stress will stop being recoverable at larger `n`."**
I expected Campaign I's `n <= 8` observation to break. **It did not** — `omega = 0` at
every `n` tested up to 12, including `n = 9`. I found a proof for the **palindromic
sub-family** (both halves carry `M_0/2`, and `M_0` is recoverable) and the general case
remains **unproved and unpromoted**, exactly as the brief requires. The quarter-window
*is* separated, so this is not a trivially-recoverable target.

**H4. "Every smooth half-shift pair is separated by `psi'(0)`."** As stated, **FALSE** —
one of my three smooth generators was accidentally reflection-symmetric on `[0, L/2]`,
which makes `f_A = f_B`, so there is nothing to separate. Replaced with an off-centre
generator, and the assertion now checks distinctness before testing separation.

**H5. An absolute separation threshold of `1e-4` for the smooth pairs.** Too tight: the
off-centre bump separates by `3.5e-5`, which is still eleven orders of magnitude above
the `6e-15` residual. The threshold is now **relative to the measured residual**, which
is the meaningful comparison.

## Hypotheses that survived, including everything proposed in the brief

- **Arbitrary-power equivalence (A2)**: **TRUE**, proof as proposed. 351 symbolic
  triples; 144 non-palindromic, 120 of odd total length.
- **The sharp even-length modulus `(a-b)h^2 n floor(n^2/16)` (B)**: **TRUE and sharp**,
  exhaustively confirmed to `n = 12`. Every tabled value matches.
- **`Delta mu_2 = (a-b) h^2 n l (m-l)` and `max_l l(m-l) = floor(m^2/4)` (B2)**:
  confirmed exactly, with the **odd** high-mass count derived separately and shown never
  to exceed the even maximum (equality exactly when `m` is odd).
- **`J_n = (h^n/2) prod w_i` (B1)**: confirmed.
- **The continuous collision and `(a-b)L^3 p(1-p)/4` (C1, C2)**: confirmed, exactly,
  at `eps` up to 5.
- **`(a-b)p(1-p)/(4[b+(a-b)p])`, and `(a-b)/(8(a+b)) = 1/24` at `p = 1/2` (C2, C3)**:
  confirmed.
- **`p_* = sqrt b/(sqrt a + sqrt b)` and `F(p_*) = (sqrt a - sqrt b)/(4(sqrt a + sqrt b))`
  (C4)**: confirmed, with the additional exact identity that the mean stress at the
  optimum is the **geometric mean** `sqrt(ab)`.
- **The sign convention of the block-exchange identity (A0)**: confirmed with no flip.

## Corrections of statement, not of mathematics

**S1. "Proportional off-diagonal vectors".** Campaign I described the criterion as
proportionality. The brief's caution is right: the condition
`P_12 Q_21 = P_21 Q_12` is the **vanishing of a determinant**, which also covers the
case where either vector is zero — not a proportionality statement. The determinant
form is now used throughout. (For nonempty point-pulse blocks with positive amplitudes
neither vector vanishes identically, so the two readings coincide there; that is
verified, not assumed.)

**S2. The cell-symmetry hypothesis was unnecessary for the half-shift.** Campaign I
stated the two-block half-shift theorem with a cell-symmetry hypothesis. The reflection
identity holds for *arbitrary* integrable `f`, so for the two-block case the generator
`g` is completely arbitrary. Cell symmetry is needed only for the **block-word**
generalisation, where individual blocks are reversed in place. Campaign I's statement
was true but weaker than necessary.

**S3. Campaign I's `psi'(0)` separation was a finite sample.** It is now a **theorem**,
via the reconstruction: `(psi(0;.), psi'(0;.))` determines the train, so two distinct
trains cannot share both.

## Tooling notes

**T1.** Two `SyntaxError`s from an escaped apostrophe inside an f-string in a heredoc.
Replaced the offending format strings with plain prints.

**T2.** `Fr(L, 1)` fails when `L` is a float. Switched to
`Fr(L).limit_denominator(...)`.

**T3.** In Lean 4 core there is no `ring`, `positivity` or `nlinarith`, and
`Int.mul_self_nonneg` does not exist. `grind` handles the ring identities; square
non-negativity needed an explicit `Int.le_total` case split with `Int.mul_nonneg`. My
first version silently introduced a `sorryAx` through the failed `nlinarith`, which the
axiom print caught — **the axiom profile is checked precisely to catch this.**
