# Final proof audit

Every principal result, with its classification and its proof status.

| # | result | classification | proof status |
|---|---|---|---|
| 1 | Reversal identity `M_{f_rev} = S M_f^{-1} S`; `tau` exchanges diagonals and fixes off-diagonals | **classical** | two-line ODE proof reproduced; Lean `tau_anti` |
| 2 | Monodromy-trace invariance under cyclic exchange; Floquet discriminant | **classical** | cited, not reproved |
| 3 | Cayley–Hamilton in `SL(2)`; Volterra iteration; bathtub principle; Chebyshev centre; Krein/Stieltjes; Borg–Marchenko | **classical** | cited, not reproved |
| 4 | **Exchange criterion** `psi_w(0) - psi_v(0) = P_12 Q_21 - P_21 Q_12`, with equality iff the determinant vanishes identically | **direct consequence**, but the *boundary-value* framing is a new application | proved; 4 923 symbolic pairs; Lean `conj_diff`, `conj_iff` |
| 5 | **Arbitrary-power equivalence** `X^j R^k` vs `R^k X^j` | **valid new application** | proved (Cayley–Hamilton); 351 symbolic triples |
| 6 | **`D(N)` lemma and the palindromic-block-word theorem** | **potentially original sharp theorem** | proved by induction; 780 + 648 symbolic checks; Lean `D_conj`, `D_tau` |
| 7 | Exhaustiveness of #6 for binary cyclic exchanges to `n = 9` | **computational finding** | 20 of 3 487, zero unexplained; **not extrapolated** |
| 8 | **Sharp discrete modulus** `(a-b)h^2 n floor(n^2/16)` | **potentially original sharp theorem** | four-step proof; exhaustive `2^n` census to `n = 12`; Lean range identities |
| 9 | **Composite-length gap** `2(a-b)h^2 m j k l(m-l)` and bound `2(a-b)h^2 m floor(d^2/4) floor(m^2/4)` | **potentially original sharp theorem** (lower bound) | proved; 630 exact points; matches every census; `d=2` recovers #8 |
| 10 | Every composite length has positive ambiguity, for every alphabet `a > b > 0` | **theorem** | corollary of #9 |
| 11 | Prime-length injectivity for `{1,2}, {1,3}, {2,5}, {3,7}` at `n = 3,5,7,11,13` | **computational finding** | exhaustive `2^n` censuses; alphabets named |
| 12 | Prime-length injectivity in general | **open conjecture** | **not proved, not claimed** |
| 13 | **Sharp continuous modulus** `(a-b)p(1-p)/(4[b+(a-b)p])` | **potentially original sharp theorem** | exact ODE collision + bathtub; 60 exact points; 9 000 random profiles |
| 14 | **Geometric-mean deficit** `(fbar - sqrt(ab))^2/(4(a-b)fbar)` | **potentially original** | proved algebraically; exact at 24 rational points; Lean `geometric_mean_deficit` |
| 15 | `F_max = (u-v)/4 = (1/4) tanh((1/4) ln(a/b))` | **direct consequence** of #14 | verified at six `(a,b)` |
| 16 | **Smooth approximation by periodic mollification**, preserving bounds, mass, symmetry and exactness | **valid new application** | proved; convergence verified; **monotonicity not claimed** |
| 17 | **Reconstruction** of count, spacing and ordered masses from `(psi(0;.), psi'(0;.))` | **classical machinery**, new specialisation | proved with positivity ensuring no zero denominator; 3 279 words |
| 18 | `psi'(0)` separation as a theorem (not a sample) | **direct consequence** of #17 | proved |
| 19 | **Two-window identifiability** from two area responses across a stress-free offset | **valid new application**; the *strategy* is classical (Rundell–Sacks) | proved, including the squaring; 1 092 words reconstructed |
| 20 | **Embedding obstruction** `P_21 D_12 Q_22 + P_22 D_21 Q_12` | **direct consequence**, observational reading is new | proved symbolically in 14 variables |
| 21 | Full transfer equality is compositional, endpoint equality is not | **direct consequence** | proved; 2 of 84 embeddings survive |
| 22 | **Caustic-free condition** `\|eps\| L M_0 < 1` | **direct consequence** | proved from the Volterra bound; 240 random profiles |
| 23 | **Homogenisation bound** with explicit constant | **classical technique**, specialised | proved (parts by parts + Grönwall); constant `<= 0.454` measured |
| 24 | Factor-two refinement rate; monotone growth in `eps`; contraction over the unrestricted class | **refuted** | all three refuted in Campaign I; **not resurrected** |
| 25 | `J_2` determined by Sturmian convergent parity | **refuted** | refuted in Campaign I; **not resurrected** |
| 26 | Half-window stress recoverability | **computational finding** + proof on a subclass | `omega = 0` to `n = 12`; proved only for palindromic pairs; **not promoted** |

## Gates

| gate | status |
|---|---|
| every principal theorem has a complete written proof | **PASS** |
| every proposed formula independently verified in exact arithmetic | **PASS** |
| classical machinery attributed, not claimed | **PASS** |
| sharp claims have matching upper bounds, or are labelled as lower bounds | **PASS** |
| conjectures separated from theorems from computational findings | **PASS** |
| refuted hypotheses recorded and not resurrected | **PASS** |
| Lean: no `sorry`, no custom axiom, coverage stated | **PASS** (16 theorems) |
| determinism: two runs, byte-identical | **PASS** |
| prior campaigns and repository unmodified | **PASS** |
