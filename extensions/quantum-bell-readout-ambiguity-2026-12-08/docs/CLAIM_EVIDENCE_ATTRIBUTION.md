# Claim / evidence / attribution table

One row per claim, with the seven fields the brief requires: the claim, its assumptions, its
proof location, its computational support, its formalized coverage, its classical
attribution, and its unconditional or conditional status.

Conventions. "Proof" means a written proof in `manuscript/main.tex` at the label given.
"Computation" names the script and assertion identifiers in `code/`; an exhaustive finite
check is recorded as such and is **never** listed as establishing a general statement.
"Formalized" names machine-checked theorems in `lean/BellReadout.lean`, each covered by the
inline `#print axioms` audit; where a theorem covers only part of a claim (a coefficient, an
instance, a numerical value) that is stated in the cell. A dash means the field does not
apply.

| # | Claim | Assumptions | Proof | Computation | Formalized (Lean) | Classical attribution | Status |
|---|---|---|---|---|---|---|---|
| 1 | `W_k` are the vacuum-normalized single-excitation actions of the two physical gates | the model is stipulated | `prop:physgates` | ckN N1.1-N1.7 (symbolic) | — | mine | unconditional |
| 2 | formal unitarity; `V_1V_1(1/T)+V_2V_2(1/T)=1` | none | `lem:unitary` | ckN, qlib | — | mine | unconditional |
| 3 | `V_w(1)=e_2`, hence `chi_w(1)=-1` for every `w` | none | `eq:Vat1` | all scripts | — | mine | unconditional |
| 4 | `S_w(x)=2sqrt(1+p^2(1-chi^2))` | pure state; optimized settings | `prop:S` | ck345 | — | **Horodecki et al. 1995** | unconditional (borrowed) |
| 4b | `deg_+ chi_c = 7n_0+11m` and `[T^D]chi_c = -2^{-(2r+1)}` | nonempty core | `prop:deg` (**newly proved**; baseline asserted it) | ckR R1.1-R1.5 | `leading_coeff_combination` | mine | unconditional |
| 5 | `sum e^2 c_e = -49 n_0^2` | none | `thm:second` | ck2, ckN | `second_order_combination` (coefficient only) | mine | unconditional |
| 6 | `sum e^4 c_e = -2401 n_0^4 - 71148 G` | none | `thm:fourth` | ck2 (three independent routes) | `fourth_order_combination` (coefficient only) | mine | unconditional |
| 7 | the `O(x^6)` remainder is licensed by self-reciprocity, not the cubic expansion | none | `thm:fourth` | ck2 | — | mine | unconditional |
| 8 | `Delta''(0)=-392p^2n_0^2`; `Delta^(4)(0)=32p^2a^4n_0^4+96p^2a^2b^2G` | none | `cor:response` | ck345 | — | mine | unconditional |
| 9 | `(n_0,n_1,G)` is not a complete invariant (`0000110`/`0001010`) | none | `prop:4.5` | ckN N3.5 | `witness_same_G` (equal `G` only) | mine | unconditional (witness) |
| 10 | `S_{u1}=S_u`, `S_{u0}!=S_u`; the word is decoded by consecutive equality | `0<p<=1` | `thm:decode` | ck345 (exhaustive) | — | **full-matrix uniqueness: Haah 2019 Thm 2**; vector form and decoder mine | unconditional |
| 11 | `delta_N>0` for finite `N`, non-increasing | `0<p<=1` | `prop:deltapos` | ck5, ck7 | `margin_pos`, `margin_antitone` | mine | unconditional |
| 12 | `eta<delta_N/4` with threshold `delta_N/2` decodes correctly | error `<=eta` per score | `thm:guarantee` | ck7 | **`threshold_decoding`** | mine | unconditional |
| 13 | `|dS|<=44p^2N eps`, so `eps<delta_N/(176p^2N)` | a shift in the **common** coupling only | `prop:gate` | ckO O2.1-O2.7; ckQ Q6.1-Q6.2 | `lipschitz_correct`, `lipschitz_old_bound_false`, `calibration_constant`, `calibration_routes_agree` | mine (both the invalid step and the over-correction were mine) | unconditional; derivation repaired, constant restored |
| 14 | `eps` moves both angles along the ray `(7,11)`; independent angle errors are out of scope | none | `scope:onecoupling` | ckO O1.1 | — | mine | unconditional |
| 15 | `chi_{0^n}=-cos(n th_0)`; differences nonzero for all `n`; infimum 0; `delta_N->0` | `th_0/pi` irrational | `thm:instability` | ck5 | `continuation_separates` | **irrationality of pi; Weyl density** | unconditional |
| 16 | the state moves by `sqrt(p(2-p))|sin(th_0/2)|` at every step, independent of `n` | `0<p<=1` | `thm:instability` | ck5 | — | mine | unconditional |
| 17 | (E5)=>(E3)=>(E1)<=>(E2)<=>(E4), with (E3)=>(E1) strict | `0<p<1` for the (E3) equivalence | `prop:lattice` | ckP P.1-P.4 | — | **Hermite-Lindemann** for (E2)=>(E1) | unconditional |
| 18 | in exact arithmetic O2 and O4 determine the same object, `chi_w`; they differ in stability | exact arithmetic | `scope:observers` | ckP P.3 | — | mine | unconditional |
| 19 | no finite-precision estimate inherits the transcendence step | none | `scope:transcunstable` | — | — | mine | unconditional |
| 20 | leading and trailing local **runs** are invisible to O2, O4 | none | `lem:trail` | ckN N3.1 (exhaustive, len<=12) | — | mine | unconditional |
| 21 | every **internal** local pulse is visible to O4 | none | **no general proof** | ckN N3.2 (exhaustive, core len<=12) | — | mine | **verified, not proved** |
| 22 | placement alone is visible: `01000`/`00100`, `G=3` vs `4` | none | `prop:which`(iii) | ckN N3.3-N3.4 | `G_01000`, `G_00100`, `G_separates_placements` | mine | unconditional (witness) |
| 23 | `chi_{c^rev}=chi_c`; reversal is `M_w->M_w^T`, **not** `M_w^{-1}` | none | `lem:rev`, `scope:phrases` | ck67 | `G_reflect_two` (instance) | mine | unconditional |
| 24 | `S_w` determines `C`, the Schmidt spectrum and the entropy, exactly | pure state; optimized | `prop:targets` | ckN N2.1-N2.2 | `schmidt_product`, `schmidt_sum`, `concurrence_from_score` | **Horodecki et al.; Verstraete-Wolf 2002 proof of Thm 1** | unconditional (borrowed) |
| 25 | `S_w` does **not** determine the state, the word, or the history | none | `prop:lattice` | ckN N2.3 | — | mine | unconditional |
| 26 | ceiling at `p=1/2` is `sqrt5 < 2sqrt2`; Tsirelson only as `p->1` | none | `prop:S` discussion | ckO O3.1-O3.4 | `ceiling_below_tsirelson`, `ceiling_at_half` | **Tsirelson's bound is external** | unconditional |
| 27 | under P1-P4, `m>=(162/delta_N^2)log(8N/delta)` suffices for the **discrimination** rule | **P1-P4**; both candidates known | `prop:shots`, `rem:margin` | ckN N4.1-N4.2; ckQ Q8.1-Q8.4; ckR R3.1-R3.3 | `shot_margin`, `shot_constant`, `shot_budget_smaller` | **Hoeffding** | unconditional given P1-P4 |
| 28 | the shot budget is not uniformly bounded in the horizon | `delta_N->0` | `scope:shotscope` | ck5, ckN N4.3 | — | mine | unconditional |
| 29 | the procedure is **not** nondisturbing monitoring and **not** device-independent | — | `scope:notmonitoring` | — | — | — | scope statement |
| 30 | `eq:fibre` `<=` direction | none | `thm:cond` | ck67 | — | mine | unconditional |
| 31 | `eq:fibre` `=>` direction | **(H-RSF) and (H-SCI)** | `thm:cond` | ck67 (exhaustive to core len 11: consistency only) | — | mine | **CONDITIONAL** |
| 32 | palindromic half of (H-RSF) | **(H-RSF)**; `prop:palhalf` is **WITHDRAWN** (ledger F2) | `lem:antisr` + `rem:notproof` | ck67; ckQ Q1.1-Q1.3, Q2.1 (palindromic cores `\|core\| <= 14`: census) | `lem:antisr` only | mine | **OPEN** — anti-self-reciprocity is proved and is necessary, but a counterexample shows it does not suffice |
| 33 | (H-SCI) is **false** unrestricted: `V_{1,u1}=V_{1,u}` | none | `rem:domain` | ck67 (counterexample `V_{1,0}=V_{1,01}`) | — | mine | unconditional (counterexample) |
| 34 | Beinert-Plonka's unit-circle criterion does not apply (25 of 32 roots off-circle, core `0010`) | none | `rem:Qbuys` | ck8 | — | **Beinert-Plonka** for the criterion | unconditional |
| 35 | Sturmian confinement: **negative**, an artefact of a reseeding generator | — | `scope:sturmian` | Campaign I bug record | — | **de Luca** for palindromic prefixes | negative finding |

## Claims explicitly NOT made

- No claim that Collatz or any symbolic dynamics governs quantum mechanics.
- No Bell-local or hidden-variable account of entanglement; no modification of Bell's theorem.
- No new fundamental law of quantum dynamics.
- No extension of pure-state conclusions to arbitrary mixed states.
- No import of any Ornstein–Uhlenbeck theorem into the quantum setting.
- No density, equidistribution or ergodicity claim from a finite computation.
- No claim that absence of an antecedent in the literature reviewed is evidence of novelty.
- No experimental realization is claimed or proposed.
