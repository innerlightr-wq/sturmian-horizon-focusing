"""Machine-readable certificates for Campaign II (exact rationals as strings)."""
import json
from fractions import Fraction as Fr
from itertools import product
from exact import *
R = Ring(("eps",)); E = R.var("eps")
psi = lambda w,h=1: psi0(R,[R.const(x) for x in w],E,h=h)
mu2 = lambda w,h=1: sum(Fr(x)*(Fr(i)-Fr(len(w)-1,2))**2 for i,x in enumerate(w))*Fr(h)**2
def omega(n,a=2,b=1):
    fib={}
    for w in product((b,a),repeat=n): fib.setdefault(tuple(sorted(psi(w).c.items())),[]).append(mu2(w))
    return max(max(v)-min(v) for v in fib.values())

c = {}
c["model"] = {"equation":"psi'' = -(eps/2) f psi on [0,L], psi(L)=1, psi'(L)=0",
  "readout":"psi(0) = MM_22, psi'(0) = -MM_21, det MM = 1",
  "observer":"O_inf = {dA(eps) : eps in I}; for point pulses dA is a polynomial, so the fibres are exact"}
c["criterion"] = {"identity":"psi_{p.s}(0) - psi_{s.p}(0) = P_12 Q_21 - P_21 Q_12",
  "condition":"vanishing of det [[P_12,P_21],[Q_12,Q_21]] identically in eps",
  "note":"a DETERMINANT condition, not a proportionality: it also covers a vanishing off-diagonal vector",
  "verified_pairs":4923}
c["palindromic_block_word_theorem"] = {
  "lemma":"K with off-diagonals (beta,gamma) and M in D(N) implies K M K in D(N), D(N)={M: M_12 gamma = M_21 beta}",
  "theorem":"every block word over {X, X^rev} that is a palindrome in the blocks has MM(B) in D(N)",
  "corollary":"B1.B2 and B2.B1 have identical complete endpoint responses",
  "contains":["half-shift U U^rev vs U^rev U","arbitrary power X^j R^k vs R^k X^j",
              "the three n=8 exceptions B1=X, B2=XRX or RXR"],
  "exhaustive_to_n":9, "degenerate_pairs_found":20, "conjugate_pairs_scanned":3487,
  "unexplained":0,
  "over_generalisation_refuted":"arbitrary block words: 244 of 340 fail"}
c["sharp_discrete_modulus"] = {
  "formula":"omega_{mu2,O_inf}(0) = (a-b) h^2 n floor(n^2/16)  for n = 2m",
  "minimax":"E* = omega/2",
  "class":"n equally spaced point pulses, masses in {a,b}, a > b > 0, spacing h, window L = nh fixed",
  "target":"midpoint-centred second moment, about L/2, NOT the source centroid",
  "values":{str(n):str(omega(n)) for n in (2,4,6,8,10,12)},
  "formula_check":{str(n):str(Fr(n*((n*n)//16))) for n in (2,4,6,8,10,12)},
  "range_formulas":{"even":"D(2l) = n l (m-l)","odd":"D(2l+1) = m[2l(m-l) + m - 2l - 1]"},
  "odd_count_never_exceeds_even":"verified m = 1..24; equality exactly when m is odd",
  "attainment":"U = a^l b^(m-l), l = floor(m/2); w_A = U U^rev outermost, w_B = U^rev U innermost",
  "top_coefficient":"J_n = (h^n/2) prod_i w_i, which fixes the high-mass count"}
c["odd_lengths"] = {"omega":{"3":"0","5":"0","7":"0","9":"24","11":"0","13":"0","15":"120"},
  "dichotomy":"zero at every odd PRIME tested, with zero degenerate fibres; positive at odd composite",
  "mechanism":"the block-word theorem needs m | n with 1 < m < n; a prime admits none",
  "status":"explanation consistent with the data, NOT a proof: exhaustiveness verified only to n = 9",
  "general_formula":"OPEN"}
c["continuous"] = {
  "extremisers":"f_A = a on the two outer intervals of length pL/2; f_B = a on the central interval of length pL",
  "half_shift":"f_A = U U^rev and f_B = U^rev U with U of length L/2 -- an EXACT ODE statement",
  "difference":"mu_2(f_A) - mu_2(f_B) = (a-b) L^3 p(1-p) / 4",
  "normalised":"(a-b) p(1-p) / (4[b + (a-b)p]) -- independent of L",
  "p_half":"(a-b)/(8(a+b)); = 1/24 for a=2,b=1",
  "optimal_fraction":"p* = sqrt(b)/(sqrt a + sqrt b)",
  "optimal_value":"(sqrt a - sqrt b)/(4(sqrt a + sqrt b))",
  "geometric_mean_identity":"at p*, M_0/L = b + (a-b)p* = sqrt(ab) exactly",
  "sharpness":"bathtub principle; extremisers lie in one O_inf fibre",
  "class_assumption":"FIXED TOTAL STRESS is assumed, not derived from the response",
  "smooth":"half-shift needs NO cell-symmetry hypothesis; supremum APPROACHED not attained in a smooth class"}
c["embedding"] = {"obstruction":"(P A Q)_22 - (P B Q)_22 = P_21 Delta_12 Q_22 + P_22 Delta_21 Q_12",
  "half_shift_form":"2(d-a)[ b P_21 Q_22 - c P_22 Q_12 ]",
  "empirical":"2 of 84 embeddings of the invisible core remain invisible",
  "compositional_notion":"full transfer equality; endpoint equality is NOT compositional"}
c["reconstruction"] = {"recovers":["pulse count","spacing h","ordered masses"],
  "h_formula":"h = -2 [eps^n] psi(0) / [eps^n] psi'(0)",
  "mass_formula":"a_i = 2 [eps^{n-i+1}] psi'_{i-1} / [eps^{n-i}] psi_i",
  "verified_words":3279,
  "provenance":"the Stieltjes continued-fraction algorithm for a discrete Krein string; CLASSICAL",
  "corollary":"psi'(0) separation is a THEOREM, not a finite sample",
  "not_claimed":["stability or conditioning","uniqueness for continuous densities"]}
c["target_visibility"] = {"recoverable":["total stress M_0","first moment M_1"],
  "blind":["midpoint second moment","centroid-centred variance","quarter-window stress"],
  "unresolved":"first half-window stress: omega = 0 to n = 12, proved only for the palindromic sub-family, NOT promoted"}
c["not_claimed"] = [
  "originality for the reversal identity, cyclic trace invariance, Cayley-Hamilton, Volterra iteration, the bathtub principle, Krein/Stieltjes inverse theory, Borg-Marchenko, or the Chebyshev-centre identity",
  "originality for the isospectrality of a word with its cyclic permutations or its mirror image -- our object is the BOUNDARY VALUE, which is strictly finer",
  "a complete classification of the determinant criterion beyond n = 9",
  "a general odd-length modulus",
  "uniqueness or stability for continuous densities",
  "any new result of gravitational physics, or any contradiction of Jacobson",
  "that an all-orders endpoint collision establishes equality of complete spacetime geometries"]
print(json.dumps(c, indent=1))
