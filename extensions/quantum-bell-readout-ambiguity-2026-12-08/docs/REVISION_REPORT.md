# Revision report: the integration pass

Baseline: `~/scratch/quantum-realizers-bell-readout-final-audit-2026-12-08/`, 14 pages,
84 assertions in 6 scripts, 16 Lean theorems. Every reported baseline fact was re-verified
before any edit (`inputs/INITIAL_STATE.txt`); no discrepancy was found.

Result: **26 pages**, 163 assertions in 12 scripts, 36 Lean theorems, 0 `sorryAx`.
(25 pages before the fourth-review corrections of section H of `CORRECTION_LEDGER.md`;
see the closure table in section 10 below for the final version.)

**Two further external reviews arrived after this report was first written. Both were
correct on every point** — the second including two places where it corrected a *correction*
of mine, the third including three defects my own edits had introduced. Sections F and G of
`CORRECTION_LEDGER.md` record all nineteen items. The four that change claims are: the
palindromic half of (H-RSF) is **not** proved (the old inference is false in general); the
calibration tolerance `176` is **sound** (my change to `352` is withdrawn); the measurement
protocol had a real gap and is now a *discrimination* result; and internal-pulse visibility,
formerly a census, is now **proved** via a degree law that the baseline had only asserted.
All are reflected below.

**The pattern across the three reviews matters more than any single item.** The computational
suite — 163 assertions — caught none of them. Every error lay in a written proof, an analytic
estimate, a protocol specification, or prose and typesetting: four categories the suite does
not cover by construction. Two reached a compiled PDF that I had read.

## 1. Two substantive corrections to the baseline manuscript

**C1. The calibration derivation contained an invalid inequality; the constant itself was
correct.** (Revised after the second review — my first version of this item overreached.)
`prop:gate` asserted `|dS/dchi| = 2p^2|chi|/S <= p^2` and concluded
`|dS| <= 44 p^2 N eps`, hence `eps < delta_N/(176 p^2 N)`. Re-deriving: with
`S = 2 sqrt(1 + p^2(1-chi^2))` one has `sqrt(1+p^2(1-chi^2)) = S/2`, so

    dS/dchi = -2p^2 chi / sqrt(1+p^2(1-chi^2)) = -4 p^2 chi / S,

twice the stated value. Since `S >= 2` and `|chi| <= 1`, the sharp Lipschitz constant is
`2p^2`, attained at `|chi| = 1`; `p^2` is not an upper bound at all. The corrected chain is
`|dS| <= 2p^2 . |chi'|`. Bounding `chi'` term-wise by `4|V_1'| <= 44N` would give
`88 p^2 N` and `eps < delta_N/(352 p^2 N)`, and that is what I first published. But
Cauchy-Schwarz gives the sharper

    |chi'| <= 2(|V_1||V_1'| + |V_2||V_2'|) <= 2 ||V|| ||V'|| = 2 ||V'|| <= 22 N

using `||V|| = 1`, hence `|dS| <= 44 p^2 N eps` and

    eps < delta_N/(176 p^2 N),

which is the baseline's own constant. **Two slips in opposite directions cancelled exactly** —
a factor 2 lost on `dS/dchi`, a factor 2 given away on `chi'`. So the defensible statement is
that the *derivation* was invalid, **not** that the tolerance was unsafe; my `352` is withdrawn
as safe but needlessly weak. Corrected in the manuscript, in this ledger, and in
`CORRECTION_LEDGER.md` where the old constant was quoted. Verified in `code/ckO.py` (O2.1–O2.7)
and formalized in `lean/BellReadout.lean` (`lipschitz_correct`, `lipschitz_old_bound_false`,
`calibration_constant`, `calibration_routes_agree`), including a theorem certifying that the
invalid inequality **does** fail at the extreme point and another recording that the two
routes land on the same number — which is precisely why a false step in the derivation left no
trace in the constant.

**C2. The observer count in two headings.** The section and subsection read "four distinct
observers" while the list has five (O1–O5). Corrected to "five".

## 2. A gap closed: the physical gates

The baseline defined the letter matrices directly on the single-excitation sector, so a paper
about a *two-qubit model* never named its gates. They are now stated and the correspondence
proved (`prop:physgates`): with

    U_0 = exp(-i theta_0 S_1.S_2),   S_1.S_2 = (1/4) sum_a sigma_a (x) sigma_a
    U_1 = exp(-i (theta_1/2) sigma_z (x) I)

— an isotropic exchange pulse and a local z-rotation — both commute with the excitation
number, and after dividing out the scalar each applies to `|00>` the sector actions are
**exactly** `W_0(t)` and `W_1(t)`. On the sector `S_1.S_2 = sigma_x/2 - I/4` and
`S_1.S_2|00> = |00>/4`, so the vacuum factor is `exp(-i theta_0/4)` and the quotient is
`exp(i theta_0/2) exp(-i (theta_0/2) sigma_x) = P_x^+ + exp(i theta_0) P_x^-`. Verified
symbolically in `code/ckN.py` (N1.1–N1.7).

Two scope notes accompany it: the quotient removes a **common** factor from both sector
components, which is exactly the real-positive-vacuum convention of `eq:state` and does not
touch the observable sector-to-vacuum relative phase; and the alphabet has **one** coupling,
since `theta_0 = 7x` and `theta_1 = 11x`, so the ratio `11/7` is fixed.

## 3. Five notions of equality, and the tagging rule

`prop:lattice`: for `0 < p < 1`,

    (E5) w = v  ==>  (E3) rho_w = rho_v  ==>  (E1) chi_w = chi_v  <=>  (E2)  <=>  (E4) S_w = S_v

with **(E3) => (E1) strict**: `chi_{u1} = chi_u` while
`V_{u1}(t) = (V_{u,1}(t), t^11 V_{u,2}(t))` differs whenever `V_{u,2}(t) != 0`. So the
score-level fibre is strictly coarser than the state — the same mechanism as the instability
theorem. (E3) is equivalent to `V_w(t) = V_v(t)` precisely because the vacuum amplitude is
real and positive, which pins the global phase; at `p = 1` that pin is lost. No state-level
collision was found among words of length <= 12 and **none is claimed**.

**Where transcendence enters, and only there:** the step (E2) => (E1). `chi_w^2 - chi_v^2` is
a rational Laurent polynomial vanishing at `t = e^{i/10}`, which is transcendental by
Hermite–Lindemann; `chi(1) = -1` then excludes the sign flip. That single step is what lets
one terminal number carry the whole polynomial. It is exact-arithmetic only: **no
finite-precision estimate inherits it**, since every interval of positive length contains the
evaluations of infinitely many distinct rational Laurent polynomials (`scope:transcunstable`).

Every injectivity and blindness claim in the manuscript now names the notion it concerns.

## 4. Information loss, stated correctly

`prop:which`, verified exhaustively in `code/ckN.py` (N3.1–N3.5):

- `chi_w = chi_{core(w)}`, so the maximal **leading and trailing runs** of local pulses are
  invisible to O2 and O4 (all 8191 words of length <= 12).
- **Every internal local pulse is visible to O4** — and this is now **proved for all finite
  cores**, not censused: deleting an internal pulse keeps a core, fixes `n_0` and lowers `m`
  by one, so `deg_+ chi` drops by exactly 11 (`prop:deg`, verified to length 13 in `ckR.py`).
  So "the local pulses are invisible" is false.
- **Placement alone is visible**: `01000` and `00100` have equal letter counts and are not
  reverses, yet differ; their accumulated counts are `(0,1,1,1)` and `(0,0,1,1)`, giving
  `G = 3` and `G = 4`.
- All local pulses are visible to O1 and O3.

Four tempting phrasings are listed and rejected in `scope:phrases`: "the local pulses are
invisible"; "the terminal score sees only the letter counts"; "the direction of time is
erased"; and "the classification is complete" / "those are all the collisions", which are
conditional.

On the third of those, **my own first rejection was itself wrong.** I wrote that physical time
reversal is `M_w -> M_w^{-1}` and that inversion is "not a symmetry of `chi`". Inversion
**does** preserve `chi`: for unitary `M`, `(M^-1)_12 = conj(M_21)` and
`(M^-1)_22 = conj(M_22)`, so `chi(M^-1) = chi(M)` by the same `|M_12| = |M_21|` identity that
gives reversal invariance (verified on all words of length <= 11, `ckQ.py` Q4.2). The passage
now states only the two relations actually proved and declines to model physical time reversal
at all.

A **dependency map** tabulates every result against what it uses: the moment hierarchy, the
decoder, the error guarantee, the calibration bound, the instability witness, the equality
lattice, the completeness statement and the shot bound are **all unconditional**; only the
forward direction of `eq:fibre` needs (H-RSF) and (H-SCI).

## 5. Target-relative completeness

`prop:targets`: the terminal score determines the concurrence (`C^2 = B_max^2/4 - 1`), the
reduced-state eigenvalues `lambda_± = [1 ± sqrt(1-C^2)]/2` — the Schmidt *probabilities*; the
Schmidt coefficients are `sqrt(lambda_±)` — and hence the entanglement entropy —
exactly. It does not determine the full state, the word, or the ordered history. A table
lists each target with the equality notion involved. Both relations are classical
(Horodecki; Verstraete–Wolf, proof of Theorem 1) and are attributed, not claimed; the
pure-state and optimized-value restrictions are stated, and nothing is extended to mixed
states.

## 6. What history recovery means experimentally

The highest-value clarification, as `sec:operational`. Protocol P: the model is known (P1);
the preparation is reproducible, each prefix measured on its **own fresh ensemble** (P2);
decoding is sequential, so after `w|_{j-1}` only two continuations remain and both candidate
states and both optimal setting choices are computable (P3) — this is what resolves the
circularity that the optimal settings depend on the word being decoded; and the four
correlators of **`X`'s own** optimal Bell operator are each estimated from `m` shots, where
`X` is the candidate with the larger predicted score (P4). Naming whose settings they are is
the whole content of the repair below.

`prop:shots`, **as repaired after the second review**. The first version said "the four
correlators" without saying whose optimal settings they belong to — a real gap, since the
settings differ between the two candidates and a value measured with `X`'s settings on state
`Y` estimates neither score. The repair drops estimation entirely: both candidates are known
and one score is known exactly (`S_{u1} = S_u`), so the step is a **discrimination between two
known states**. Measure `X`'s own optimal Bell operator (`X` the larger predicted score) and
threshold at `S_X - delta_N/2`; the expectation is `S_X` if the state is `X` and at most
`S_Y <= S_X - delta_N` if it is `Y`, since `S_Y` is the maximum over settings for `Y`. Four
correlators suffice and

    m >= (162/delta_N^2) log(8N/delta),

smaller than the withdrawn `800/delta_N^2` because one side carries no statistical error.

Stated with its weakness: since `delta_N -> 0`, the budget is **not uniformly bounded in the
horizon**. At `delta_13 ~ 5.5163534e-7` — a high-precision estimate, *not* a certified bound
— and `delta = 1e-2` it already asks for `m >= 4.9e15` shots per correlator per step. The
numbers show the shape of the obstruction; no experiment is proposed. Note too that the
protocol decides one **letter** at a time against a predicted score, and never certifies the
value of `S_w` itself.

Explicitly **not** claimed: continuous nondisturbing monitoring of one unknown evolving
system (measurement destroys the state; every prefix needs its own ensemble), and not a
device-independent Bell test. On that last point the third review corrected my phrasing:
optimizing settings for an expected state is **routine and not forbidden** in a Bell
experiment. What is absent here is device independence, because the *conclusion* relies on the
stipulated model being correct.

## 7. Attribution and physics claims

Attribution is now given **at theorem level** in a table: Haah Thm 2 (with the explicit
correspondence `W_j(z^2) = z^{m_j} E_{P_{j,-}}(z)^{m_j}`, `m_0 = 7`, `m_1 = 11`); Horodecki
et al. for `eq:S`; Verstraete–Wolf proof of Thm 1 for `lambda_±`; Beinert–Plonka Prop 2.1 and
Cor 3.5, with the note that their unit-circle criterion does **not** apply here; Edidin;
Hermite–Lindemann; irrationality of pi and Weyl; Hoeffding; de Luca for palindromic prefixes.

The model ceiling is separated from Tsirelson's bound: at `p = 1/2`, `S_* = sqrt 5 =
2.2360679...`, **strictly below** `2 sqrt 2 = 2.8284271...`. `sqrt 5` is an artifact of the
excitation weight and carries no information about Tsirelson's bound, which is reached only
as `p -> 1` with `chi_w(x) -> 0`.

The **negative Sturmian finding is preserved** (`scope:sturmian`): the apparent separation was
an artefact of a generator that reseeded on every draw and so emitted constant words, making
the comparison class `0^N`/`1^N`. The rejected claim is not reintroduced; only the classical
combinatorial fact (palindromic cores have singleton fibres; mechanical words have
palindromic prefixes at unboundedly many lengths) is retained, and not as physics.

## 8. What remains open, and is labelled so

**(H-RSF) in full — both halves**, since the former proof of the palindromic half is
withdrawn (`rem:notproof`); (H-SCI); the asymptotic rate of `delta_N`; a certified rather than
high-precision value for `delta_N`; and a general-`n` Lagrange identity in Lean. Resolving
these is not required for this manuscript, and the unconditional results do not depend on
them.

---

# 9. Direct answers

**1. What does the final Bell readout provably lose?**
Three things, provably and exactly. (a) The maximal **leading and trailing runs of local
pulses**: `chi_w = chi_{core(w)}` unconditionally, so no observer of the score can see them.
(b) The **order** of the core: `chi_{c^rev} = chi_c` unconditionally, because every letter
matrix is symmetric, so `M_{w^rev} = M_w^T` and the scalar equals its own transpose. (c) The
**state itself**: appending a local pulse maps `V_u(t)` to `(V_{u,1}, t^11 V_{u,2})`, which
moves the state while leaving the score fixed — so the score-level fibre is strictly coarser
than the state, and along `0^n` the state moves by a fixed positive amount at every step
while the score differences have infimum zero.
What it does **not** lose: the internal local pulses (every internal one changes `chi` —
**now proved for all finite cores**, since deleting one lowers `deg_+ chi` by exactly 11 by
`prop:deg`, rather than merely censused to length 12), the letter counts, the internal run
count, or `G`. And it is
*not* true that "the direction of time is erased": reversal is a relabelling of a fixed
schedule, `M_w -> M_w^T`, not the physical inverse `M_w -> M_w^{-1}`, which is not a symmetry
of `chi` at all.

**2. What can the prefix-score history provably recover?**
The entire word, exactly, for every `0 < p <= 1`. `S_{u1} = S_u` always and `S_{u0} != S_u`
always, so pulse `j` is a local pulse if and only if `S_j = S_{j-1}`: the schedule is read off
by testing consecutive equality, one comparison per pulse, with no search. This is
unconditional and depends on neither (H-RSF) nor (H-SCI). It fails at exactly one parameter
value, `p = 0`, where `S == 2` and every word decodes as `1^N` — the vacuum is the phase
reference, so removing it removes the signal.

**3. Which targets are completely determined by the final statistic?**
The **concurrence** (`C^2 = B_max^2/4 - 1`), the **Schmidt spectrum**
(`lambda_± = [1 ± sqrt(1-C^2)]/2`), and therefore every function of them, including the
entanglement entropy — exactly, with no residual ambiguity. Also, in exact arithmetic, the
whole Bell polynomial `chi_w` and hence `n_0`, the internal local count, the internal run
count and `G`. **Not** determined: the full state, the final word, the ordered history. Both
completeness relations are classical (Horodecki; Verstraete–Wolf) and are attributed, not
claimed; both are statements about pure states and the optimized value, and neither is
extended to mixed states.

**4. Which statements still depend on H-RSF or H-SCI?**
Exactly one: the **forward** implication of the fibre classification `eq:fibre`, that
`S_w = S_v` forces `core(v) ∈ {core(w), core(w)^rev}`. Nothing else does. The dependency map
in the manuscript tabulates this: the two moment identities, the Bell response, the prefix
decoder, `delta_N > 0` and its monotonicity, the finite-horizon guarantee, the calibration
bound, the instability theorem, the equality lattice, the completeness proposition and the
shot bound are all hypothesis-free. The reverse implication of `eq:fibre` is also
unconditional. **Both halves of (H-RSF) are open**: the second review's counterexample
`(T-1)(T-2)(2T-1)` shows that anti-self-reciprocity does not force every irreducible factor to
be self-reciprocal, so the former proof of the palindromic half is withdrawn; what survives is
that `V_{1,c}` *is* anti-self-reciprocal at a palindromic core, which any proof must use. And
(H-SCI) is **false** as stated on unrestricted words — `V_{1,u1} = V_{1,u}`, smallest instance
`V_{1,0} = V_{1,01} = (1-T^7)/2` — so it is stated on stripped cores, with the counterexample
on the record so the unqualified phrase cannot return.

**5. What does the stability theorem guarantee at finite horizon?**
A *sufficient, deterministic* threshold guarantee: if every estimated prefix score carries
absolute error at most `eta < delta_N/4`, then thresholding the estimated consecutive
difference at `delta_N/2` decodes every word of length at most `N` correctly. The proof is a
two-case argument — the true difference is either exactly `0` or at least `delta_N` — and it
is the paper's one quantitative decoding guarantee, machine-checked in Lean as
`threshold_decoding` (one of 29 theorems, whose collective scope is the arithmetic core only;
see the manuscript's verification section for what is *not* formalized).
Separately, a common miscalibration `eps` of the shared coupling is tolerable when
`eps < delta_N/(176 p^2 N)`; the baseline's derivation of that constant contained an invalid
inequality, but the constant itself is correct, as a Cauchy-Schwarz bound on `chi'` shows.
What it does **not** guarantee: anything uniform in `N`. `delta_N` is non-increasing and tends
to `0`, so no single error budget works at all horizons, and `delta_N` is computed exhaustively
only for `N <= 13`. The guarantee is sufficient, not necessary, and says nothing about an
optimal decoder.

**6. What experimental access would be needed to realize the history observer?**
Four things, and they are strong. (i) **Full model knowledge**: `p`, both angles, the gates,
the chronological convention. (ii) **A reproducible preparation** — each prefix must be
measured on its own freshly prepared ensemble, because measurement destroys the state; the
number of preparations grows with the horizon. (iii) **Settings optimized per candidate
continuation.** The optimal CHSH settings depend on the state, hence on the word being
learned; this is resolved only because decoding is sequential, so after `w|_{j-1}` just two
candidates remain and both optimal setting choices are computable. (iv) **A shot budget**
`m >= (162/delta_N^2) log(8N/delta)` per correlator per step, which at `delta_13` and
`delta = 10^-2` is already `4.9 x 10^15`, and which is not uniformly bounded in the horizon.
So: a reproducible, fully characterized preparation, not a single unknown system. It is **not**
nondisturbing monitoring of one evolving system, and it is **not** a device-independent Bell
test, since the settings are computed from the model. No experimental realization is proposed.

**7. Did the operational analysis add a theorem, or only clarify a limitation?**
Mostly it clarified a limitation, and the first attempt at the theorem was **wrong**. Writing
the protocol down made explicit a **circularity** the baseline left implicit — optimized
settings presuppose the state — and showed sequentiality resolves it. But my first `prop:shots`
then measured "the four correlators" without saying whose optimal settings they were, which
the second review correctly identified as a gap: with `X`'s settings on state `Y` the measured
value estimates neither score. The repaired proposition is sound and is a genuine theorem, but
it is a *discrimination* result, not an estimation one: both candidates are known and one score
is known exactly, so a single measured Bell value against a predicted threshold decides the
letter, with `m >= (162/delta_N^2) log(8N/delta)`. Its mathematical content is one application
of Hoeffding. The durable gain is that the cost of the obstruction is now quantitative: since
`delta_N -> 0`, the budget provably diverges with the horizon. So: a limitation made precise,
with a modest theorem attached — and a reminder that writing an operational claim down is what
exposed that I had not thought the measurement through.

**8. What is the strongest defensible contribution after classical attribution?**
The **fourth-moment identity** `sum_e e^4 c_e = -2401 n_0^4 - 71148 G(w)`, with its
combinatorial right-hand side. It is exact, unconditional, holds for arbitrary finite words,
and identifies precisely what the next order of the Bell response adds over the second: a
squared-dispersion statistic of where the exchange pulses sit relative to the accumulated
local pulses. Its proof is not an application of anything quoted — the path sum where
three-flip paths contribute `a^3 n(n-1)(n-2)/48` and turn `3n^2 - 2n` into `n^3`, with the
`O(x^6)` remainder licensed by self-reciprocity rather than by the cubic expansion, is the
one derivation in the paper that is genuinely its own.
Close behind, and worth stating separately: the **decoupling witness** — score motion with
infimum zero alongside a fixed positive state motion along `0^n` — because it shows exact
identifiability and metric robustness are independent properties rather than two aspects of
one. The decoder's uniqueness ingredient is Haah's; the score formula is Horodecki's; the
completeness relations are Verstraete–Wolf's; the ambiguity framework is phase retrieval's.
Those are instances and are labelled as such.

**9. Is the revised manuscript internally consistent and ready for independent review?**
**Internally consistent: yes**, and checked rather than assumed. The compiled PDF — 22 pages
when this answer was first written, **26** in the final version described in section 10 — has
zero undefined references, zero multiply-defined labels and no overfull box above 20pt (the
final version has exactly one, of 2.07pt, and five harmless underfull boxes); every row of
every new table was confirmed present in the extracted PDF text, because a dropped table row
produces no warning; the observer count, the `G` values, the calibration constant and the
`delta_13` figure were each reconciled against the computation; and one apparent
inconsistency I suspected (`thm:invariances` attributing polynomial-level knowledge to a
single number) turned out to be correct and was left alone, with the transcendence step that
justifies it now isolated as `prop:lattice`.
**Ready for independent review: yes. Ready to deposit: not yet.** The reason is specific. The
errors found in these two passes sat in **analytic** steps — the one class here that is
neither exact arithmetic nor Lean-checked — and in a **written proof** (`prop:palhalf`,
`lem:rev`) whose statement was true or plausible while its argument was not. A second reader
found both after a computational suite of 124 assertions did not. Four analytic steps remain
(`||dW_k/dx|| <= 11`, `|dchi| <= 4|dV_1|`, the product-rule bound `11N`, the Hoeffding
assembly); I re-derived all four and they are correct, but one independent reader on those
four lines is worth more than another computational pass. Separately, claim 20 (internal
pulses visible to O4) is exhaustive to length 12 and stated as such, but deserves the general
proof that the degree law plus the leading-coefficient formula should supply. Neither point
affects the unconditional results as stated.

## 10. Closure table for the fourth-review corrections (final version)

Scope of this round: correct statements, complete short proof steps, repair the overflowing
table, finish the existing verification. No hypothesis investigated, no new result, no
literature added, no assertion added to the suite. Each row below was checked against the
**final compiled PDF** (`manuscript/main.pdf`, 26 pages), not against the source patch; the
page column is where the revised text actually renders. Full discussion of every item is in
section H of `CORRECTION_LEDGER.md`.

| Requested correction | Exact revised statement or equation | Final PDF page | Status |
|---|---|---|---|
| Thm 8.13: correct the candidate set | eq. (37), displayed in the proof, in the core form only: `V_{1,c′} ∈ { V_{1,c}, −V̂_{1,c} }` (see section 11 — the unrestricted-word form was first printed beside it and has been removed) | 18 | done |
| Thm 8.13: begin by replacing both words with their stripped cores | "*Reduce to cores first.*" — `χ_w = χ_core(w)`, `χ_v = χ_core(v)` by Lem. 6.1, and the argument runs on `c = core(w)`, `c′ = core(v)` throughout | 17 | done |
| Thm 8.13: handle the empty core before the factorization argument | "*The empty core, before any factorization.*" — `χ_c = χ_c′` forces `−49 n_0(c)² = −49 n_0(c′)²`, hence `n_0(c) = n_0(c′)`; a core is empty exactly when `n_0 = 0`, so either both are empty (and `c = c′ = ε = ε^rev`) or both are nonempty | 17 | done |
| Thm 8.13: apply the divisor argument only to nonempty cores | "*Nonempty cores.*" — Prop. 8.12 and Lem. 8.3 are invoked only inside this case | 18 | done |
| Lem 8.3: call them signed candidates, which may coincide; drop the unconditional "four divisors" | "The four **signed candidates** `±V_{1,w}, ±V̂_{1,w}` are divisors of the autocorrelation, and those with positive constant term are exactly `V_{1,w}` and `−V̂_{1,w}`", followed by: they "need not be distinct" (`−V̂_{1,w} = V_{1,w}` exactly at anti-self-reciprocity, i.e. at every palindromic core) and the lemma "does *not* assert that they exhaust the rational square-root divisors" | 15 | done |
| Rem 8.17: condition the divisor count on (H-RSF) | "*Granting* Hypothesis 8.9, there are 4 rational square-root divisors at a non-palindromic core … without the hypothesis the count is not known" | 19 | done |
| Rem 8.17: narrow the failure clause | "A failure of Hypothesis 8.9 **could change the divisor count, or permit additional candidates, without necessarily producing a new realizable collision**" | 19 | done |
| Open questions: both halves of (H-RSF) open; keep Lem 8.14 and the counterexample | "Prove or refute Hypothesis 8.9. ***Both* halves are open.**" — Lem. 8.14 named as the ingredient any proof of the palindromic half will need, Rem. 8.15 cited for the counterexample, palindromic half verified only to length 14 | 26 | done |
| Remove "`O1` is strictly finer than `O3` in the metric sense" | sentence deleted; Scope 1.9 now carries only the consistent description | 5 | done |
| Remove "the prefix-score history is strictly more information than the control word" | "The *sequence of scores* (O3) … in the stipulated exact model it determines the word just as the word determines it" | 20 | done |
| Use the consistent observer description | "In the stipulated exact model, the prefix-score history (O3) determines the control word, and the control word determines that history. The terminal score (O2) alone does *not* determine the word … Small terminal-score differences need not imply small full-state distances" | 5 | done |
| Retain the conditional status of the fibre classification where it is identified with trimming-and-reversal | "its fibre is identified with the trimming-and-reversal class only *conditionally*, by (36)" | 5 | done |
| Ceiling: distinguish the value from its attainment | eq. (12): `S_w(1/10) < S_*` for every finite word `w` and every `p > 0`, justified by `χ_w(1) = −1` and transcendence; "the ceiling equals Tsirelson's bound when `p = 1`, and the model never exceeds it" | 5 | done |
| Keep `S_* + S_w ∈ [S_*+2, 2S_*]`, remove the unqualified attainment | superseded by section 11 below: the upper endpoint is excluded by (12), the lower endpoint **is** attained, and the sharp statement is `S_* + S_w ∈ [S_*+2, 2S_*)` | 6 | done, then corrected |
| QSP: state the precise normalization instead of "only exponent centering" | eq. (14): `det M_w(z²) = z^{2D}`, `F_w(z) = z^{−D} M_w(z²) ∈ E_D` with `D = 7n_0 + 11n_1`; "it is therefore `F_w`, and not `M_w(z²)` itself, that lies in the class"; "Multiplication by `z^D` *preserves* the spacing 2" | 8 | done |
| Finite shots: add the adaptive probability argument | "The decoder is *adaptive* … Fix `j` and condition on the event that every decision at steps `1,…,j−1` was correct … by (P2) the `m` shots taken at step `j` come from a freshly prepared ensemble, hence are independent of everything measured earlier … The probability that step `j` is the *first* error is therefore at most `8 e^{−m δ_N²/162}`", then `Pr_w(ŵ ≠ w) ≤ Σ_{j≤N} 8 e^{−m δ_N²/162} = 8N e^{−m δ_N²/162} ≤ δ` | 21–22 | done |
| Finite shots: state the conclusion unambiguously | eq. (40): `Pr_w( ŵ = w ) ≥ 1 − δ` for each `w` with `\|w\| ≤ N`, "the probability being over the shots with `w` fixed and not random" | 21 | done |
| Preserve the discrimination protocol and its bound | `m ≥ (162/δ_N²) log(8N/δ)` unchanged; (P1)–(P4) and Rem. 10.6 unchanged | 21–22 | unchanged, confirmed |
| Calibration tolerance: use `\|ε\|` | "A shift `ε ∈ ℝ` … moves every score by at most `44 p² N \|ε\|`"; eq. (30): `\|ε\| < δ_N / (176 p² N)`; proof notes the bound is symmetric in the sign of `ε` | 13 | done |
| Preserve the denominator 176 | `176` untouched (settled in ledger F1) | 13 | unchanged, confirmed |
| Replace "no choice of `m` works for all `N`" | "no fixed `m` satisfies this sufficient bound for all `N`" | 22 | done |
| State the finite-precision limitation | "**no fixed positive accuracy uniformly determines `χ_w` from one terminal score over words of unbounded length**"; the following sentence was corrected in section 11 below (finiteness, not Prop. 7.2) | 22 | done, then corrected |
| Keep the exact/numerical distinction | §11.4 unchanged: exact rational arithmetic for polynomial identities, moments, degrees, leading coefficients; `mpmath` fixed precision for scores, deficits, `δ_N`, trace distances; `δ_13` labelled a high-precision estimate | 25 | unchanged, confirmed |
| Repair the overflowing dependency-map table | `\small` plus a `p{0.40\textwidth}` column for "Depends on"; overfull 34.87pt → gone; all 14 rows confirmed present in the extracted PDF text | 18 | done |
| (not requested; found while rebuilding) broken sentence in Scope 11.3 | the fragment ") **and** `δ_N → 0` by Theorem 7.6." completed: "Finally, the decoding margin degrades with the horizon, since `δ_N → 0` by Theorem 7.6." | 25 | done |

### Final-version facts, as measured

* `manuscript/main.pdf`: **26 pages**, built from `manuscript/main.tex`.
* `pdflatex` run to stability: `main.toc` and `main.aux` are byte-identical from pass 2
  onward (checked over five consecutive passes).
* **0** undefined references, **0** multiply-defined labels, **0** missing citations.
* Boxes: one overfull `\hbox` of **2.07pt** (pre-existing, below this project's 20pt
  threshold) and five underfull boxes, all in ragged attribution and bibliography lines.
  No redesign was undertaken for these, as instructed.
* Table of contents verified against the compiled pages: **32 entries, 0 mismatches** — each
  heading was located in the extracted PDF text on the page the TOC claims. The
  bibliography renders on the last page (26).
* No page-count target was set; 26 is the measured result.

### Documents deliberately not renumbered

`docs/REPORT.md` and `docs/RELEASE_DECISION.md` open with an explicit **BASELINE DOCUMENT**
banner and describe the 14-page / 84-assertion / 16-theorem pre-integration baseline by name.
Their figures are correct for what they describe and were left alone; the superseding
figures live here and in `RECOMMENDATION.md`.

### Verification, as completed (not as expected)

Every figure below is read off a finished artefact. No count in this section is an
expectation, and no check was weakened, re-scoped or re-expected to make it pass.

| check | result | evidence |
|---|---|---|
| suite, pass F1 | `TOTAL assertions: 163   pass 163   fail 0   (1441.6s)`; `SUITE: ALL PASS (163/163 expected assertions, 12/12 scripts)` | `out/runF1.log`, per-script logs in `out/passA/` |
| suite, pass F2 | `TOTAL assertions: 163   pass 163   fail 0   (1376.7s)`; `SUITE: ALL PASS (163/163 expected assertions, 12/12 scripts)` | `out/runF2.log`, per-script logs in `out/ck*.log` |
| two-pass determinism | **12 scripts compared, 12 identical, 0 differing** — claimed only after both passes had completed | `out/determinism.txt` |
| Lean | `lean BellReadout.lean` exit **0**; **36** theorems, **36** `#print axioms` reports, **0** `sorryAx`, 0 errors, one pre-existing unused-variable warning | `out/lean.log` |
| Lean axiom audit | every one of the 36 reports a subset of `[propext, Classical.choice, Quot.sound]`; 0 non-conforming lines | `out/lean.log` |
| manifest | **75 files, 75 OK, 0 mismatches**, generated after the last PDF build and the last file update | `MANIFEST.sha256` |
| clean extraction | `[1]` 80 files extracted; `[2]` manifest 0 mismatches; `[3]` 0 self-references; `[4]` Lean exit 0, 36 axiom lines, 0 `sorryAx`; `[5]` LaTeX **26 pages**, 0 undefined/multiply-defined; `[6]` runner log identical to the shipped log | `out/extraction_check.txt` |
| TOC against compiled pages | 32 entries, **0 mismatches** | checked by extracting the PDF text and locating each heading |
| corrections present in the PDF | all 25 rows of the closure table located in the extracted text of the final PDF, at the pages listed | — |

No code and no Lean source was modified in this round, so both completed passes correspond
exactly to the shipped sources; no assertion was added, and no test's expected outcome was
changed. The only new computations were two one-off checks run in a scratch directory before
asserting anything: `det M_w(T) = T^D` with exponent support in `[0,D]` for all 2047 words of
length `<= 10` (for eq. (14)), and `V_{1u} = T^{11} V_u` with `chi_{1u} = chi_u` for all 1023
words of length `<= 9` (for the leading-run step now supplied in Prop. 8.6(i) and in the proof
of Thm. 8.13). Neither was added to the suite, because each tests a one-line consequence of a
lemma already in the paper rather than a claim of its own.

### Nothing external was touched

No push, no merge, no tag, no release, no Zenodo record, no DOI, no webhook and no change to
any external metadata. All work is local to this workspace.

## 11. Fifth review: three corrections, two of them to this round's own edits (8 December 2026)

All three were re-derived before editing. Two correct text **I introduced in round four** —
one of them a plainly false sentence that reached a compiled PDF I had inspected and reported
on. Full discussion is section I of `CORRECTION_LEDGER.md`.

| Requested correction | Exact revised statement | Final PDF page | Status |
|---|---|---|---|
| Scope 1.10: the claim that neither endpoint is attained is **false** | "At the stipulated coupling, the upper endpoint is excluded by (12), whereas the lower endpoint *is* attained — by the empty word and by every all-local word `w = 1^m`, for which `V_w = (0, T^{11m})^T` and hence `χ_w ≡ −1` and `S_w = 2`. Thus, for `p > 0`, `S_* + S_w ∈ [S_*+2, 2S_*)`." | 6 | done |
| eq. (37): keep only the core version | eq. (37) is now `V_{1,c′} ∈ { V_{1,c}, −V̂_{1,c} }` alone; the unrestricted-word display and the paragraph that reinterpreted it are deleted | 18 | done |
| Scope 10.8: the fixed-horizon separation is not Prop. 7.2 | "At a fixed finite horizon, the finitely many *distinct* terminal-score values have a positive minimum pairwise separation, by finiteness alone; words with *equal* terminal scores remain observationally equivalent. What fails is a positive separation uniform over unbounded lengths." | 22 | done |

Unchanged by this round: the strict upper bound eq. (12) on page 5 (`S_w(1/10) < S_*` for
every finite word and every `p > 0`) is correct and remains — the all-local words satisfy it,
with `S_w = 2 < S_*` — and the repaired argument of Thm 8.13 is unaffected, since it already
worked on stripped cores. Equation numbering is unchanged: (12), (14), (30), (36), (37), (39)
and (40) still carry the same statements, so the section 10 closure table's references hold.

### Re-verification after these three corrections

26 pages; `main.toc`/`main.aux` byte-stable from pass 2; **0** undefined, multiply-defined or
missing references; one 2.07pt overfull hbox and five underfull boxes, as before; TOC
**32 entries, 0 mismatches**. Each new sentence was located in the extracted PDF text, and
each replaced sentence confirmed **absent**. The all-local witness was checked in exact
arithmetic before the edit: `V_{1^m} = (0, T^{11m})` and `χ_{1^m} ≡ −1` for `0 ≤ m ≤ 6`,
giving `S_w = 2` and `S_* + S_w = S_* + 2 = 4.236067977…` exactly at the lower endpoint.
No code or Lean source changed, so the two completed suite passes and the Lean audit stand as
recorded in section 10; `MANIFEST.sha256` and `out/extraction_check.txt` were regenerated
against the new PDF.
