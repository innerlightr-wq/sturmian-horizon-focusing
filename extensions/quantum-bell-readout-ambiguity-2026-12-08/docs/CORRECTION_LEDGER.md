# Correction ledger

Everything corrected, withdrawn or restated in this campaign, including defects in my own
tests. Nothing is removed from the record; corrections are recorded, not erased.

## A. Corrections to earlier campaigns' claims

**A1. The `5.734e-09` rad sensitivity figure — WITHDRAWN from the main claims.**
Campaign II presented it as the resolution requirement for identifying a length-40 schedule,
glossed as the "cost of beating the loss". The audit (`PRECISION_AUDIT.md`) finds: it perturbs
the *coupling* `x`, not an angle (so the angle tolerances are 7x and 11x larger); it mixes a
sampled per-word Lipschitz constant with a proved bound on a pairwise minimum; the constant
was measured only to `N = 16` and extrapolated to 40; no protocol or error criterion is
attached; and the underlying blindness consists of **exact** coincidences, which no amount of
precision on the same scalar can resolve. **Status: illustrative only.** The calculation is
preserved and reproduced (7.1); the interpretation is replaced by two certified requirements,
`eta < delta_N/4` and `eps < delta_N/(176 p^2 N)` (that constant was briefly changed to
`352` during this campaign and the change is withdrawn -- see entries **E1** and **F1**).

**A2. "`V_1` is injective" — DOMAIN NOW EXPLICIT WITH A COUNTEREXAMPLE.**
On unrestricted words the statement is **false**: `V_{1,u1} = V_{1,u}` for every prefix `u`,
smallest instance `V_{1,0} = V_{1,01} = (1-T^7)/2` (6A.1). Campaign II did state the
stripped-core domain in its deliverables, so this is a hardening rather than a correction of
an error; the counterexample is now on the record so the unqualified phrase cannot return.

**A3. The packing bound `O(2^{-N/3})` — confirmed as STRENGTHENED, not corrected.**
Campaign II at one point wrote up `2*2^{-N/2}` as correcting an error. It is not: both are
valid upper bounds and the earlier one is simply weaker. Campaign II itself already carried
this correction (its J1.2); it is restated here for completeness.

**A4. Phrases corrected throughout the manuscript, abstract and release notes.**

| was | now |
|---|---|
| "the 1-blocks are invisible" | "invariant under **leading and trailing runs of local pulses**" |
| "the direction of time is lost" | "the observer is **invariant under reversal of the pulse order**" — and reversing the order of unchanged pulses is explicitly distinguished from undoing the evolution with inverse gates, since `M_{rev(w)} = M_w^T`, not `M_w^{-1}` |
| "all information loss is classified" | the forward implication is **conditional**; the all-length version is a **conjecture** |
| "`V_1` is injective" | stated with its domain (stripped cores) and its proof status (finite computational evidence) |
| "the precision cost is ..." | replaced by the two certified requirements with their protocol and assumptions |

## B. Defects in my own tests in this campaign

Each was caught by the harness and fixed; the mathematics was sound in every case.

**B1. `2.4.6`/`2.4.7` — a buggy reversal quotient.** My filter
`not any(v[0] == reversed(y) for y in v[1:])` mishandles groups larger than two, and produced
**no witness at all**, so an assertion claiming "e.g. the pair below" referred to nothing.
Quotienting properly by reversal found the real witness: cores `0000110` and `0001010`, both
with `(n_0, n_1, G) = (5, 2, 16)`, not reverses, with **distinct** `chi`.

**B2. `5.2.3` — an arbitrary factor-1000 threshold.** I demanded that the all-exchange margin
drop by more than 1000x over the tested range. The actual drop is a factor 246 (then
`5.33e-07` at `n = 126581` via continued fractions). No finite range need exhibit any
particular factor; `delta_N -> 0` is proved by the irrational-rotation density argument, not
by a table. Restated as monotone decrease with the factor reported.

**B3. `6D.3` — an inverted assertion.** I counted the off-domain words where the reversal
relation *holds* and then asserted that count to be **positive**, contradicting the
assertion's own prose, which says the relation fails off the domain. The counter was right;
the direction was wrong. `badoff == 0` is the correct claim.

**B4. `8.2.2` — mislabelled root bookkeeping.** I halved the off-circle root count, treating
`V_1`'s own roots as reciprocal pairs. They are not: the reciprocal pairs belong to the
**autocorrelation**, and each off-circle root of `V_1` contributes **one** flippable pair. The
count is 25 for core `0010` — odd, and correctly so. My assertion text had said "24 of 32"
while the table printed 25, an internal inconsistency in my own output.

**B5. Lean `sorryAx`, again.** The file compiled with **exit code 0** while
`G_zero_iff_two` and `radicand_strict_anti` depended on `sorryAx`: `subst` had removed a
variable the next line referred to, and `omega` could not finish across un-expanded products.
Caught only by the inlined `#print axioms` audit. Fixed by probing each primitive in
isolation and rebuilding from confirmed ones. This is the fifth occurrence across campaigns
and the audit block is retained for exactly that reason.

**B6. LaTeX.** `\DeclareMathOperator{\deg}{deg}` collides with the built-in `\deg` and is a
*fatal* error, not a warning; and a mistyped `\label eq:V1at1}` silently produced an undefined
reference. Both fixed; the final build has zero undefined references, zero citations missing
and no overfull box above 20pt, and the PDF was checked for silent content loss by extracting
its text and confirming the last page and bibliography render.

## C. Observations carried forward, unactioned

**C1. A stale manifest in an earlier, out-of-scope workspace.**
`~/scratch/relativistic-observational-blindness-release-audit-2026-12-07/MANIFEST.sha256`
reports 4 mismatches (`manuscript/main.{tex,pdf,log}`, `out/latex.log`). Cause: the manifest
was written at 14:11 and the manuscript recompiled at 14:28 **within that earlier campaign**,
hours before this workspace existed. The **published** release carries the newer files — their
hashes match the GitHub copy — so the release is correct and only the local manifest is stale.
Documented read-only in `inputs/INPUT_STATE.txt` with the failing paths; **not rewritten**,
since that would erase historical evidence. Not an input to this campaign.

**C2.** Three Zenodo metadata observations on `10.5281/zenodo.24950033` (resource type,
empty version field, no related identifiers) and four discrepancies on
`10.5281/zenodo.24909194`, both carried forward from earlier campaigns and still awaiting the
author's decision. **No external metadata was modified in this campaign.**

**C3.** Wiring the SAT concept DOI `10.5281/zenodo.24909193` into the SAT repository would
need a `v0.4.2`; deliberately outside this campaign's scope.


## E. Corrections made in the integration pass (8 December 2026)

**E1. [SUPERSEDED BY F1 -- READ F1 FIRST.] The calibration constant `176` was wrong; it is
`352`. THE ERROR WAS IN THE UNSAFE DIRECTION.** *This entry's verdict on the CONSTANT is
withdrawn: `176` is sound and `352` is an unnecessary weakening. Its verdict on the
DERIVATION stands: the step `|dS/dchi| <= p^2` is false. See F1.* `prop:gate` wrote `|dS/dchi| = 2 p^2 |chi| / S <= p^2`. The correct derivative is

    S = 2 sqrt(1 + p^2(1-chi^2)),   sqrt(1+p^2(1-chi^2)) = S/2,
    dS/dchi = -2 p^2 chi / (S/2) = -4 p^2 chi / S,

twice the stated value; and since `S >= 2`, `|chi| <= 1`, the sharp constant is `2p^2`,
attained at `|chi| = 1`. So `p^2` was not an upper bound at all. The chain becomes
`|dS| <= 2p^2 * 4 * 11 N eps = 88 p^2 N eps` and the tolerance `eps < delta_N/(352 p^2 N)`.
Because `88 > 44`, the published bound **permitted an epsilon twice as large as certified**.
The other two factors (`|dchi| <= 4|dV_1|`; `||dW_k/dx|| <= 11`) were re-derived and confirmed
as stated. Verified `code/ckO.py` O2.1–O2.7; formalized `lean/BellReadout.lean`
(`lipschitz_correct`, `lipschitz_old_bound_false`, `calibration_constant`,
`calibration_constant_was_wrong`). Every occurrence of the old constant in the manuscript and
in this ledger is corrected.

**E2. "Four distinct observers" in two headings, with five in the list.** The section and
subsection headings said "four"; the enumeration is O1–O5. Corrected to "five". (The same
class of defect as the OU manuscript's "Four→Five", found the same way: by counting the list.)

**E3. `G = 0` and `G = 2` written from memory, not from the computation.** In a first draft of
`prop:which`(iii) I wrote that `01000` and `00100` have `G = 0` and `G = 2`. The actual
accumulated counts are `(0,1,1,1)` and `(0,0,1,1)`, giving **`G = 3` and `G = 4`**
(`code/ckN.py` N3.4). Corrected before the first compile of the final document, and the two
values are now pinned by Lean theorems `G_01000`, `G_00100` so the slip cannot recur silently.

**E4. A test defect of mine, recorded.** My first version of the internal-pulse visibility
check (N3.1) compared `0010` with `0100` as a "same letter counts, different `chi`" pair.
Those two words are **reverses of one another**, so `chi` agrees by `lem:rev` and the test
correctly failed. The claim was fine; the witness was not. Replaced by an exhaustive census
over every internal pulse of every core of length <= 12, plus the genuine non-reversal pair
`01000` / `00100`.

**E5. A false Lean statement, caught by the compiler.** I first wrote
`ceiling_at_half : 4 * (p2den + 4*p2num) = 5*p2den` given `4*p2num = p2den`. Substituting
gives `32 p2num = 20 p2num`, which is false; the intended statement is
`4 * (p2den + p2num) = 5 * p2den`. Corrected. Recorded because the error was in a statement
asserted as formalized, which is exactly the kind that must not pass unexamined.

**E6. The carried-over note "`delta_13` is about `4.79e-4`" was wrong.** The exhaustive value
is `delta_13 = 5.51635338847238464e-7`, reproduced independently this pass (`code/ckN.py`
N4.3) and matching the baseline's `out/ck345.log` and `out/ck7.log` to every printed digit.
The `4.79e-4` figure appears nowhere in the manuscript or package; it was a stale working
note. The all-zero sub-family minimum, which is only an **upper bound** for `delta_N`, is a
different and larger quantity, and the two are kept apart in `ck5.py`.

### Not corrected, because checking showed it was already right

`thm:invariances` says "the terminal score determines `n_0`, the internal `1`-count `m`, the
internal run count `r` and `G`". I suspected this of mixing observers, since O2 is a single
real number and the moment identities are statements about the whole polynomial. It is
**correct**: the transcendence of `e^{i/10}` upgrades equality at the one point `t` to
equality of polynomials, so the single number does carry `chi_w`. This is now stated as
`prop:lattice` with the transcendence step isolated, and `scope:transcunstable` records that
the step is exact-arithmetic only.

## F. Corrections made after the second external review (8 December 2026)

This review was correct on every mathematical point, including two where it corrected a
"correction" of mine. Each claim was re-derived independently before any edit
(`code/ckQ.py`, `code/ckR.py`); none was taken on authority.

**F0. PROVENANCE, stated plainly.** The review reports that, relative to the PDF it had seen
before, only page 3 (the Proposition 1.1 display) and page 2 (the table of contents) changed.
That is accurate and is exactly what my last edit before it did. The review's earlier report,
whose items it describes as "still absent", **never reached this session** — no such review
appears in the conversation record — so the items below are being addressed for the first
time, not for the second. The source edited is
`~/scratch/quantum-bell-readout-manuscript-integration-2026-12-08/manuscript/main.tex`; it is
the only `main.tex` in this workspace, and the PDF beside it is built from it.

**F1. MY ENTRY E1 WAS WRONG ABOUT THE CONSTANT. The tolerance `176` is sound; I have
restored it.** E1 correctly identified that the derivation's step `|dS/dchi| <= p^2` is false
(the sharp constant is `2p^2`). It then wrongly concluded that the *resulting tolerance*
`eps < delta_N/(176 p^2 N)` was unsafe and had to become `352`. It did not. Bounding `chi'`
by Cauchy-Schwarz rather than by the cruder term-wise estimate,

    chi' = 2 Re(conj(V_1)V_1') - 2 Re(conj(V_2)V_2'),
    |chi'| <= 2(|V_1||V_1'| + |V_2||V_2'|) <= 2 ||V|| ||V'|| = 2 ||V'|| <= 22 N,

using `||V|| = 1` from formal unitarity, gives `|dS| <= 2p^2 . 22 N = 44 p^2 N` and hence
`176`. **Two slips in opposite directions cancelled exactly**: a factor 2 lost on `dS/dchi`,
a factor 2 given away on `chi'`. So the correct statement is the one the review insists on —
*the original derivation contained an invalid inequality*, **not** *the tolerance 176 is
unsafe*. My `88`/`352` are safe but unnecessarily weak and are withdrawn. Verified
`ckQ.py` Q6.1-Q6.2; Lean `calibration_constant`, `calibration_routes_agree`,
`withdrawn_constants_are_weaker`.

**F2. THE PALINDROMIC HALF OF (H-RSF) IS NOT PROVED. Proposition `prop:palhalf` is
withdrawn.** It inferred from anti-self-reciprocity of `V_{1,c}` that every irreducible factor
is self-reciprocal up to sign. **That inference is false in general**: the review's
counterexample `f = (T-1)(T-2)(2T-1)` satisfies `T^3 f(1/T) = -f(T)`, yet `T-2` and `2T-1`
are distinct irreducibles exchanged by reciprocation (verified Q1.1-Q1.2). Anti-self-reciprocity
gives only that reciprocation *permutes* the factor multiset, so non-self-reciprocal factors
occur in pairs of equal multiplicity; nothing bounds the number of pairs, and the old proof's
closing appeal to "the count" is **circular** — that the number of swapped pairs is 0 or 1 is
precisely what (H-RSF) asserts (Q1.3).
What survives is `lem:antisr`: for a palindromic core `V_{1,c}` *is* anti-self-reciprocal.
The statement itself holds for every palindromic core of length <= 14 (Q2.1), which is a
census, not a proof. **Both halves of (H-RSF) are now open**, the abstract's claim to have
reduced it to the non-palindromic half is withdrawn, and the dependent sentences in the
classification section and in the answers are corrected.

**F3. Sign error in the reversal relation.** `thm:cond`'s proof wrote
`hat(V_{1,w}) = V_{1,w^rev}`. The correct relation is `V_{1,w^rev} = -hat(V_{1,w})`, verified
for every core of length <= 12 (Q3.1). The conclusion is unaffected, because the two divisors
with positive constant term are exactly `V_{1,w}` and `-hat(V_{1,w})` (R2.1), but the
derivation now carries the sign, as new `lem:revhat`.

**F4. Lemma `lem:rev`: true statement, invalid printed proof.** The old proof transposed a
scalar and silently rearranged factors. Replaced by the review's argument: on the circle
`M_c` is unitary, so `|M_12| = |M_21|`; with `chi_c = |M_12|^2 - |M_22|^2` and
`(M^T)_12 = M_21`, `(M^T)_22 = M_22`, reversal invariance is immediate (Q4.1, Q4.3).

**F5. "Inversion is not a symmetry of chi" was FALSE and is removed.** For unitary `M`,
`(M^-1)_12 = conj(M_21)` and `(M^-1)_22 = conj(M_22)`, so `chi(M^-1) = chi(M)` by the same
identity (Q4.2, verified on all words of length <= 11). `scope:phrases` now keeps only the
true point: schedule reversal, inverse evolution and physical time reversal are three
distinct operations, and the fibre statement concerns the first.

**F6. Internal-pulse visibility is now PROVED, and the degree law with it.** The baseline
*asserted* `deg_+ chi_c = 7n_0 + 11m` and `[T^D]chi_c = -2^{-(2r+1)}` inside
`thm:invariances` without proof. Both follow from two 2x2 identities,
`P_- E_22^k P_- = (1/2)P_-` and `P_+ E_11^k P_+ = (1/2)P_+`, which collapse each internal
1-run at the cost of one factor 1/2; this is new `prop:deg`, with all five of its consequences
verified for every core of length <= 13 (R1.1-R1.5). Deleting an internal local pulse keeps a
core, fixes `n_0` and lowers `m` by one, so `D` drops by exactly 11 and the polynomials differ
— a **general proof** of `prop:which`(ii), replacing the census (R1.6). Lean `degree_drop`,
`degree_drop_nonzero`, `leading_coeff_combination`.

**F7. The measurement protocol had a real gap; it is repaired as a DISCRIMINATION.** The old
(P4) said "the four correlators" without saying whose optimal settings they belong to. The
settings differ between the two candidates, the experimenter does not know which state is
present, and a value measured with `X`'s settings on state `Y` is not an estimate of `S_Y`.
The repair uses the fact that **both candidates are fully known** and one of their scores is
already known exactly (`S_{u1} = S_u`): measure `X`'s own optimal Bell operator, where `X` is
the candidate with the larger predicted score, and threshold at `S_X - delta_N/2`. Then the
expectation is `S_X` if the state is `X` and at most `S_Y <= S_X - delta_N` if it is `Y`,
because `S_Y` is the maximum over settings for `Y`. Four correlators suffice and the budget is

    m >= (162/delta_N^2) log(8N/delta),

**smaller** than the withdrawn `800/delta_N^2`, because one side of the comparison is a
predicted number carrying no statistical error (R3.1-R3.3, Q8.1-Q8.4). This is not an
improvement in physics: the withdrawn proposition was estimating the wrong quantity. The
eight-correlator alternative is recorded in `rem:margin` and not used.

**F8. Finite-precision ambiguity must be argued IN-FAMILY.** `scope:transcunstable` appealed
to the density of arbitrary rational Laurent polynomials; those need not be realizer
polynomials, so the argument did not establish ambiguity within the family. Replaced by the
all-exchange family `0^n`, whose consecutive scores have infimum 0 by `thm:instability`
(Q7.1). The limit is proved by the irrational-rotation argument, **not** by the finite search,
which only exhibits the trend; my first version of that check asserted an invented `1e-5`
threshold and correctly failed.

**F9. `mpmath` is not exact.** The verification section called all arithmetic "exact". It now
separates exact rational computation (polynomial identities, moments, degrees, leading
coefficients) from fixed-precision `mpmath` estimates (scores, deficits, `delta_N`, trace
distances), and states that `delta_13 = 5.5163534e-7` is a **high-precision estimate, not a
certified bound**; a certified margin would need a rigorous error bound or an interval
enclosure, which is not supplied.

**F10. Two interpretation corrections.** (a) The vacuum-referenced states do not live on a
qubit Bloch sphere: for `0 < p < 1` the state is `V_w(t)` in `C^2` with `||V|| = 1` and **no
phase quotient**, the vacuum pinning the global phase, so the schedules occupy a **3-sphere**
(Q9.1). (b) Optimizing measurement settings from a known state is **routine and not
forbidden** in a Bell experiment; what is absent here is *device independence*, because the
conclusion relies on the stipulated model. The old phrasing ("settings chosen without
reference to the state") misstated the requirement (Q9.2).

**F11. The table of contents was stale.** After the Proposition 1.1 edit I ran two LaTeX
passes and then deleted `main.aux`, so the shipped TOC predated the pagination change: 12 of
21 subsection entries were off by one. Confirmed by extracting the PDF and matching each
entry against the page its heading actually appears on. Fixed by rebuilding until `main.toc`
is byte-stable across consecutive passes (it stabilises at pass 3) and re-verifying; 0
mismatches now. The lesson is procedural: **never delete the auxiliary files as a cleanup
step before the manifest, and verify the TOC against the compiled pages rather than assuming
two passes suffice.**

## G. Third review: eight straightforward corrections (8 December 2026)

All eight re-derived independently in `code/ckS.py` before editing; all eight correct.
**Three of them were defects I introduced in this campaign, two of them visible in the
rendered text.** That is the relevant pattern: the earlier passes checked mathematics
carefully and proofread the prose badly.

**G1. The Haah convention was internally inconsistent.** §2.1 wrote the decomposition as
`E_{P_1} ... E_{P_n} E_0` while quoting the recovery formula
`P_n = C_n^dag C_n / Tr(C_n^dag C_n)`. With `E_0` on the right, `C_n = P_1 ... P_n E_0`, the
rank-one product telescopes to a multiple of `|v_1><v_n|`, and the formula returns
**`E_0^dag P_n E_0`**, not `P_n` (S1.2, verified symbolically). With `E_0` on the **left** it
returns `P_n` exactly (S1.3). Fixed by putting `E_0` on the left and saying why.
*My first version of this test was vacuous*: I chose `P_2 = rank1(1,i) = (I+sigma_y)/2` and a
real rotation `E_0 = exp(i theta sigma_y)`, which commute, so both orders agreed and the test
failed for the right reason. Replaced by a non-commuting witness, with the degeneracy noted in
the assertion itself.

**G2. The exponent-support claim was wrong.** §2.1 said the monomial `z^D` "moves it off the
even-spaced exponent support". Multiplying by `z^D` maps `{-D,-D+2,...,D}` to `{0,2,...,2D}`:
the **spacing 2 is preserved** (S2.1) and what is lost is only the symmetry about `0` that the
class requires. Restated.

**G3. A broken sentence on p. 5 — introduced by me.** My Tsirelson edit replaced a single line
whose sentence continued onto the next, leaving the rendered text "Since `S_* <= 2 sqrt 2` with
equality exactly at `p = 1`, **bound.**". This is the same multi-line-fragment failure mode
this project has hit repeatedly, and it reached a compiled PDF that I had inspected. Repaired.

**G4. An unfinished placeholder on p. 6 — introduced by me.** `scope:conv` printed the
interval as `[2+ . , 2S_*]`, a literal placeholder I never filled in. The correct interval is
**`[S_* + 2, 2S_*]`**, both endpoints attained: `S_w = 2` at `|chi| = 1` and `S_w = S_*` at
`chi = 0` (S3.1-S3.2). Repaired.

**G5. The time-reversal sentence contradicted itself — introduced by me.** My F5 rewrite
opened by identifying physical time reversal with `M -> M^-1` and then closed by listing
inverse evolution and physical time reversal as *distinct*. Now the passage states only the
two relations actually proved — `M_{w^rev} = M_w^T`, and the invariance of `chi` under
inversion — and declines to model physical time reversal at all.

**G6. `lambda_±` are not the Schmidt coefficients.** They are the **reduced-state
eigenvalues**, equivalently the Schmidt probabilities or squared Schmidt coefficients; the
Schmidt coefficients are `sqrt(lambda_±)`. Corrected in `prop:targets`.

**G7. "Section 7 uses only irrationality" was false.** §7.1's chain --- `delta_N > 0`, the
finite-horizon guarantee, the calibration bound, the shot bound --- is inherited from
`thm:decode`, which needs `chi_{u0}(t)^2 /= chi_u(t)^2` and is therefore
**transcendence-based** (S4.1). Only §7.2's instability witness is transcendence-free. §2.3
now says exactly which results use which input.

**G8. The state-space phrasing overclaimed.** "The schedules occupy a 3-sphere" asserts that
finitely many points fill a manifold. Now: "the normalized sector vectors lie in `S^3`",
with an explicit note that this identifies the parameter space and does **not** assert the
reachable schedules fill it.

### A process note on this campaign

Across three reviews, the errors found in my work divide cleanly. The computational suite
(now 163 assertions) caught none of them, because every one lay in a **written proof**
(`prop:palhalf`, `lem:rev`), an **analytic estimate** (`prop:gate`), a **protocol
specification** (`prop:shots`), or **prose and typesetting** (G2-G8) --- four categories the
suite does not cover by construction. Two were introduced by this campaign's own edits and
survived my inspection of the compiled PDF. The standing recommendation stands and is
strengthened: this manuscript needs a reader, not another script.

## H. Fourth review: the conditional-classification and measurement corrections (8 December 2026)

This round was deliberately bounded: correct statements, complete short proof steps, repair
the overflowing table, finish the existing verification. No hypothesis was investigated, no
new result introduced, no literature added. One item below (**H11**) is a defect I introduced
in the G round and did not catch; two (**H12**, **H13**) are regressions my own edits in this
round created and the compiler caught before the final build.

**H1. The candidate set in Theorem 8.13 carried the wrong sign.** The proof of `thm:cond`
wrote `V_{1,v} in {V_{1,w}, hat V_{1,w}}` and then said in the next clause that the two
positive-constant-term divisors are `V_{1,w}` and `-hat V_{1,w}`. The set is
`{V_{1,w}, -hat V_{1,w}}`; the displayed set and the prose disagreed. Corrected, and the set
is now displayed rather than written inline, so the sign cannot be lost again. The sign
itself was already proved in `lem:revhat` (entry **F3**).

**H2. The proof of Theorem 8.13 now strips to cores first.** It previously invoked
trimming invariance only implicitly, at the point where `-hat V_{1,w} = V_{1,w^rev}` was
quoted "on the core domain". The reduction is now the proof's first step: by `lem:trail`
both words are replaced by their cores, and the whole argument runs on cores, which is also
the domain on which `prop:deg` and Hypothesis (H-SCI) are stated.

**H3. The empty core was not handled before the factorization argument.** `prop:deg` and
`prop:count` are stated for *nonempty* cores — the degree law needs a core beginning and
ending with `0`, and the autocorrelation normalization needs `deg V_1 > 0` — so the divisor
step was being applied to a case it does not cover. The gap is closed without new
mathematics: `chi_c = chi_{c'}` forces `n_0(c) = n_0(c')` by the second-moment identity
`sum_e e^2 c_e = -49 n_0^2` and non-negativity, and a core is empty exactly when `n_0 = 0`.
So either both cores are empty, in which case both equal the empty word and the conclusion
holds trivially, or both are nonempty and the divisor argument applies. The split is now
explicit and labelled in the proof.

**H4. `lem:revhat` no longer claims an exhaustive divisor set.** It said "of the four
rational divisors ... exactly `V_{1,w}` and `-hat V_{1,w}` have positive constant term",
which asserts unconditionally that `+-V_1, +-hat V_1` are *all* the rational square-root
divisors. They are not known to be: that is the content of Hypothesis (H-RSF) via
`prop:count`. They are now called **signed candidates**, and two cautions follow the lemma:
the four need not be distinct — `-hat V_{1,w} = V_{1,w}` exactly when `V_{1,w}` is
anti-self-reciprocal, which happens at every palindromic core, collapsing the list to
`+-V_{1,w}` — and the lemma asserts only that they are divisors.

**H5. Remark 8.17 now conditions the divisor count on (H-RSF), and its failure clause is
narrowed.** "A failure of (H-RSF) would enlarge the divisor set" was too confident about the
direction of failure. The count `4` is itself a consequence of the hypothesis, so a failure
**could change the divisor count, or permit additional candidates, without necessarily
producing a new realizable collision**. The surviving true point — that a census of
realizers does not prove a statement about factorizations — is kept verbatim.

**H6. The open-question list said only the non-palindromic half of (H-RSF) is open.** Entry
**F2** had already withdrawn the palindromic half in the body of the paper, but the
open-question list in Section 11.5 still carried the pre-F2 wording, so the paper said two
different things about the same hypothesis in two places. The list now asks for (H-RSF) in
full, states that **both halves are open**, retains `lem:antisr` as the ingredient any proof
of the palindromic half will need, and cites `rem:notproof` for the counterexample showing
that anti-self-reciprocity does not by itself suffice. Nothing was attempted on either half.

**H7. Two observer comparisons were unsupported and are removed.** (a) "`O1` is strictly
finer than `O3` in the metric sense" — the paper proves a decoupling (score motion with
infimum zero against fixed state motion along `0^n`), which is not a refinement ordering in
any metric sense, and no metric comparison of the two observers is proved anywhere.
(b) "What is strictly more than either is the sequence of scores `O3`" — in the stipulated
exact model the prefix-score history and the control word **determine each other**
(`thm:decode` one way, the definition of the model the other), so neither is strictly more
than the other. Both are replaced by the single consistent description now used in
`scope:observers` and in Section 9: the prefix-score history determines the control word and
the control word determines that history; the terminal score alone does not determine the
word; small terminal-score differences need not imply small full-state distances. The
identification of the terminal fibre with the trimming-and-reversal class keeps its explicit
**conditional** status at both places. The phrase "the history is strictly more data" in
Section 11.1 is kept only in its true reading — more than the *terminal score*, of which the
terminal score is the last entry.

**H8. Ceiling: the value and its attainment are now separated.** The introduction said the
model "attains [Tsirelson's bound] only in that limit", conflating two statements. As a
value, `S_* = 2 sqrt(1+p^2)` equals Tsirelson's bound exactly when `p = 1`. As for
attainment, `S_*` is a supremum **no finite schedule reaches**: new equation
`eq:strictbelow` states `S_w(1/10) < S_*` for every finite word and every `p > 0`, with the
justification the paper already had — `chi_w(1) = -1` makes `chi_w` a nonzero rational
Laurent polynomial, which cannot vanish at the transcendental `e^{i/10}`.
Correspondingly, `scope:conv`'s claim that both endpoints of `S_* + S_w in [S_* + 2, 2S_*]`
are **attained** is withdrawn. *[OVERCORRECTED -- READ **I1**. The replacement sentence,
"neither `|chi_w| = 1` nor `chi_w = 0` occurs for a finite word at the stipulated coupling",
is **false** in its first half: the lower endpoint IS attained, by the empty word and by
every all-local word `1^m`. Transcendence excludes only `chi_w = 0`, the upper endpoint. The
sharp statement is `S_* + S_w in [S_* + 2, 2S_*)`.]* So entry **G4**'s "both endpoints
attained" is half right, not wrong: the lower endpoint is attained and the upper is not. The
bound itself is unchanged and no variable-coupling sharpness discussion was added.

**H9. The QSP normalization is now stated, not gestured at.** Entry **G2** corrected the
false claim that `z^D` destroys the exponent spacing, but left the positive statement vague
("what is lost is only the symmetry about `0`"). The precise normalization is now displayed:
with `D = 7 n_0 + 11 n_1`,

    det M_w(z^2) = z^{2D},      F_w(z) = z^{-D} M_w(z^2) in E_D,

so it is `F_w`, not `M_w(z^2)`, that lies in Haah's class. Dividing by `z^D` restores
determinant `1` and centers the exponents on `{-D, ..., D}`; multiplication by `z^D`
preserves the spacing `2`. The determinant identity holds because `det E_P = 1` for a
rank-one projector, so each letter contributes `z^{2 m_j}`. Verified independently over all
2047 words of length `<= 10` in exact rational arithmetic before being asserted (the check
is a one-off, not added to the suite, since it tests a one-line consequence of `lem:qsp`
rather than a claim of the paper).

**H10. The finite-shot guarantee was missing its adaptive probability argument.** `prop:shots`
established the per-step discrimination margin and then applied a union bound over the `N`
steps as if the steps were unconditional events. They are not: which two candidates are
compared at step `j` depends on the decisions already made. The argument is now conditional —
condition on every decision at steps `1, ..., j-1` being correct; on that event the prefix is
the true one, so by (P3) the true state is one of the two known candidates, and by (P2) the
`m` shots at step `j` are freshly prepared and hence independent of the past, so Hoeffding
applies conditionally; the probability that step `j` is the **first** error is at most
`8 e^{-m delta_N^2/162}`; summing over `j <= N` bounds the probability of any error by
`delta`. The conclusion is now stated as an inequality rather than in prose:
`Pr_w(hat w = w) >= 1 - delta` for each `w` with `|w| <= N`, with the probability over the
shots and `w` fixed, not random. The bound `m >= (162/delta_N^2) log(8N/delta)` and the
discrimination protocol of entry **F7** are unchanged.

**H11. `prop:gate` quantified over a signed shift and bounded it by an unsigned quantity.**
The statement read "a shift `epsilon` in the common coupling moves every score by at most
`44 p^2 N epsilon`", which is false for `epsilon < 0`, and the tolerance was written
`epsilon < delta_N/(176 p^2 N)`, which is satisfied by every negative `epsilon`. Both now use
`|epsilon|`, and the proof notes that only the magnitude enters because the bound on `|dS|`
is symmetric in the sign. **The constant `176` is untouched** — see **F1**, which settled it.

**H12. Two wording corrections in the same family.** "No choice of `m` works for all `N`"
overstated an impossibility about the shot budget; it is a statement about *this sufficient
bound*, so it now reads "no fixed `m` satisfies this sufficient bound for all `N`". And
`scope:transcunstable` now states the finite-precision limitation as a sentence of its own —
"no fixed positive accuracy uniformly determines `chi_w` from one terminal score over words
of unbounded length" — followed by the point that at each *fixed* length the finitely many
scores are separated by `prop:deltapos` -- *[CORRECTED IN **I3**: that proposition is about
the decoding jump, not about the separation of distinct words' terminal scores, and distinct
words can have exactly equal terminal scores; the fixed-horizon statement follows from
finiteness alone]* -- so what fails is uniformity in the length and not separation.

**H13. The dependency-map table overflowed the text block by 34.87pt.** Repaired with a
minimal local change — `\small` and a `p{0.40\textwidth}` column for "Depends on" — rather
than by cutting content. No row was removed or shortened; all fourteen were confirmed present
in the extracted PDF text afterwards.

**H14. A broken sentence in `scope:phys`, introduced by me in the G round.** The rendered
text read "... we do not assert that the reachable schedules fill it.) **and** `delta_N -> 0`
by Theorem 7.6." — a fragment left by an earlier multi-line replacement, the same failure
mode as **G3** and **G4**. Repaired into a complete sentence. This is the third instance of
this mode in this campaign, all three introduced by my own edits to multi-line sentences.

**H15. Two regressions of my own, caught by the compiler in this round.** My first attempt at
**H11** added "the bounds use its magnitude `|epsilon|`" to the notation table's `epsilon`
row, which pushed that table **90.01pt** over the text block — nine times the overflow I was
sent to fix. Reverted to a short row; the magnitude convention is stated in `prop:gate`,
where it belongs. And my first version of the **H9** paragraph put two long unbreakable math
atoms at line ends, leaving an 11.87pt overfull line; reworded. Both were found by reading
the LaTeX log rather than the PDF, and the lesson is the one this campaign keeps relearning:
**an edit that fixes a typesetting defect can create a larger one, so the box warnings must be
re-read after every repair, not only after the substantive edits.**

### What this round did not touch

No hypothesis was investigated and neither half of (H-RSF) was attempted. No new result,
section, proposition, citation or experiment was added, and no assertion was added to the
suite — the only new computation was the one-off determinant check in **H9**, which lives in
the scratch directory and is not part of the package. No code or Lean source was modified, so
the completed verification passes still correspond exactly to the shipped sources. Nothing was
pushed, tagged, released or deposited, and no external metadata was changed.

## I. Fifth review: three corrections (8 December 2026)

Two of the three correct sentences **I wrote in the H round**, and the first of them is a
false mathematical statement that I compiled, extracted, verified as "present in the PDF",
and reported as done. The verification I ran confirmed that the sentence was *there*, not
that it was *true* — which is exactly the gap this ledger keeps recording.

**I1. "Neither `|chi_w| = 1` nor `chi_w = 0` occurs for a finite word" was FALSE in its first
half.** Entry **H8** correctly withdrew G4's claim that both endpoints of
`S_* + S_w in [S_* + 2, 2S_*]` are attained, and then overcorrected: it denied the attainment
of *both*. The lower endpoint is attained. For the all-local word `w = 1^m` the letter matrix
is `W_1 = diag(1, T^11)`, so `M_w = diag(1, T^{11m})` and

    V_w = (0, T^{11m}),   chi_w(T) = 0 - T^{11m} . T^{-11m} = -1,   S_w = 2,

giving `S_* + S_w = S_* + 2` exactly, for every `m >= 0` including the empty word. Verified in
exact rational arithmetic for `0 <= m <= 6` before the edit (`S_* + 2 = 4.236067977...` at
`p = 1/2`). The transcendence argument of `eq:strictbelow` excludes only `chi_w(t) = 0`, i.e.
only the *upper* endpoint; it says nothing about `|chi_w| = 1`, which is not merely possible
but is the generic value on the all-local family. The sharp statement, now in `scope:conv`, is

    S_* + S_w in [S_* + 2, 2S_*)     for p > 0,

half-open at the top, with the lower endpoint attained and the witness named. **The strict
upper bound `eq:strictbelow` itself is correct and stands**: the all-local words satisfy it,
with `S_w = 2 < S_*`.

**I2. Equation (37) printed a display that is false if read literally.** My H1 edit displayed
the candidate set in both forms — the requested `V_{1,v} in {V_{1,w}, -hat V_{1,w}}` and the
core form `V_{1,c'} in {V_{1,c}, -hat V_{1,c}}` — followed by a paragraph explaining that only
the second is meant, because a leading run of local pulses multiplies `V_1` by a monomial. A
display that needs a paragraph to say it is not what it appears to say does not belong in a
proof. Only the core form is kept; the unrestricted-word display and its explanation are
deleted. The repaired argument is unchanged, since it had already reduced to cores in its
first step.

**I3. The fixed-horizon separation was attributed to the wrong proposition.** My H12 edit
closed `scope:transcunstable` with "at each *fixed* length the finitely many scores are of
course separated, by Proposition 7.2". That proposition (`prop:deltapos`) is about
`delta_N = min |S_{u0} - S_u|`, the *decoding jump*, which is a statement about consecutive
prefixes and is positive for a different reason; it is not a separation of the terminal scores
of distinct words, and indeed distinct words can have *exactly equal* terminal scores --- that
is the whole subject of Section 8. Replaced by what is actually true and
needs no citation: at a fixed finite horizon the finitely many *distinct* terminal-score
values have a positive minimum pairwise separation, by finiteness alone, while words with
equal terminal scores remain observationally equivalent; what fails is a positive separation
uniform over unbounded lengths.

### The pattern, recorded again

Rounds G, H and I have each found defects introduced by the round before it, and the share
lying in **prose and in sentences asserting the status of a result** keeps rising: G had three,
H had two regressions plus one false sentence of its own, I has two. The 163-assertion suite
caught none of them, and could not have: `I1` is a statement about which words attain an
endpoint, and a one-line exact computation refutes it --- but nothing in the suite asks that
question, because the sentence was written after the suite was fixed. The standing
recommendation is unchanged and is now overdetermined: **this manuscript needs a reader, and
every sentence that asserts "no word does X" needs a witness search before it is written, not
a presence check in the PDF afterwards.**
