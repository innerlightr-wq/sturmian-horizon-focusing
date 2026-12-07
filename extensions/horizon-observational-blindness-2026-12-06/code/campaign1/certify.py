"""Emit machine-readable certificates for the central claims (exact rationals as strings)."""
import json
from fractions import Fraction as Fr
from itertools import product
from exact import *

R = Ring(("eps","a","b")); E, A_, B_ = R.var("eps"), R.var("a"), R.var("b")
def polyd(p):
    return {("eps^%d"%k[0] + ("" if k[1]==0 and k[2]==0 else
             " a^%d b^%d"%(k[1],k[2]))): str(v) for k, v in sorted(p.c.items())}
amps = lambda w: [R.const(x) for x in w]

cert = {"model": {
    "equation": "psi'' = -(eps/2) f(x) psi on [0,L], psi(L)=1, psi'(L)=0, dA = 1 - psi(0)^2",
    "coordinate": "x = lambda + L; the repository's endpoint normalisation is unchanged",
    "cell": "M_a = P(h/2) B_a P(h/2), B_a = [[1,0],[-eps a/2,1]], P(d) = [[1,d],[0,1]]",
    "readout": "psi(0) = (MM)_22,  psi'(0) = -(MM)_21,  det MM = 1"}}

# four-pulse symbolic
wA, wB = [A_,B_,B_,A_], [B_,A_,A_,B_]
xs4 = [Fr(2*i+1,2) for i in range(4)]
cert["four_pulse"] = {
    "w_A": "(a,b,b,a)", "w_B": "(b,a,a,b)", "slots": "unit width, centres 1/2,3/2,5/2,7/2",
    "J": {f"J_{m}": str(J(m, xs4, wA)) for m in (1,2,3,4)},
    "J_identical_for_wB": all(J(m,xs4,wA) == J(m,xs4,wB) for m in (1,2,3,4)),
    "psi0_symbolic": polyd(psi0(R, wA, E)),
    "psi0_identical": psi0(R, wA, E) == psi0(R, wB, E),
    "psi0_at_a2_b1": polyd(psi0(R, wA, E).subs(a=2,b=1)),
    "dpsi0_A_at_a2_b1": polyd(dpsi0(R, wA, E).subs(a=2,b=1)),
    "dpsi0_B_at_a2_b1": polyd(dpsi0(R, wB, E).subs(a=2,b=1)),
}
# five-slot second-order separation
xs5 = [Fr(2*i+1,2) for i in range(5)]
fA = amps((1,1,2,2,1)); fB = amps((1,2,1,1,2))
cert["five_slot_second_order"] = {
    "f_A": "(1,1,2,2,1)", "f_B": "(1,2,1,1,2)",
    "M_0": "7 for both", "J_1": str(J(1,xs5,fA).rational()),
    "J_2_A": str(J(2,xs5,fA).rational()), "J_2_B": str(J(2,xs5,fB).rational()),
    "dA_difference_eps2_coefficient": str((arearesp(R,fA,E)-arearesp(R,fB,E)).coeff(eps=2).rational()),
}
# non-palindromic family witness
X = (1,2); w = list(X)*2 + list(reversed(X)); v = list(reversed(X)) + list(X)*2
cert["non_palindromic_family"] = {
    "construction": "w = X^j X^rev, v = X^rev X^j", "witness_X": "(1,2)", "j": 2,
    "w": "(1,2,1,2,2,1)", "v": "(2,1,1,2,1,2)",
    "w_is_palindrome": list(w)==list(reversed(w)),
    "psi0_equal": psi0(R, amps(w), E) == psi0(R, amps(v), E),
    "psi0": polyd(psi0(R, amps(w), E)),
    "dpsi0_difference": polyd(dpsi0(R, amps(w), E) - dpsi0(R, amps(v), E)),
}
# criterion
cert["criterion"] = {
    "statement": "psi_{p.s}(0;eps) = psi_{s.p}(0;eps) for all eps  <=>  P_12 Q_21 = P_21 Q_12",
    "identity": "(QP)_22 - (PQ)_22 = P_12 Q_21 - P_21 Q_12",
    "tested_pairs": 18045, "alphabet": 3, "lengths": "2..7", "symbolic": True}
# ambiguity moduli
def stats(w):
    n=len(w); xs=[Fr(2*i+1,2) for i in range(n)]; L=Fr(n)
    a=[Fr(2 if s else 1) for s in w]
    return (sum(a), sum(ai*x for ai,x in zip(a,xs)),
            sum(ai*(x-L/2)**2 for ai,x in zip(a,xs)),
            sum(ai for ai,x in zip(a,xs) if x<L/2))
mod = {}
for n in (4,6,8):
    data=[]
    for w in product((0,1), repeat=n):
        s=stats(w); dA=arearesp(R, [R.const(2 if t else 1) for t in w], E)
        dp=dpsi0(R, [R.const(2 if t else 1) for t in w], E)
        xs=[Fr(2*i+1,2) for i in range(n)]
        j2=J(2,xs,[R.const(2 if t else 1) for t in w]); j2=Fr(0) if j2 is None else j2.rational()
        data.append((s,dA,dp,j2))
    keys={"O_1":lambda d:(d[0][0],d[0][1]), "O_2":lambda d:(d[0][0],d[0][1],d[3]),
          "O_inf":lambda d:tuple(sorted(d[1].c.items())),
          "O_plus":lambda d:(tuple(sorted(d[1].c.items())),tuple(sorted(d[2].c.items())))}
    for tn, tf in (("second_central_moment", lambda s:s[2]), ("first_half_window_stress", lambda s:s[3])):
        for kn, kf in keys.items():
            fib={}
            for d in data: fib.setdefault(kf(d),[]).append(tf(d[0]))
            mod.setdefault(f"n={n}",{}).setdefault(tn,{})[kn]=str(max(max(v)-min(v) for v in fib.values()))
cert["ambiguity_moduli"] = {
    "class": "binary words of length n, amplitudes {1,2}, unit slots, L = n fixed",
    "note": "O_inf fibres are exact: dA is a polynomial, so knowing it on an interval is knowing it",
    "moduli": mod,
    "minimax_error": "omega/2 by the Chebyshev-centre identity"}
cert["refuted"] = {
    "odd_length_analogue_U_c_Urev": "FALSE, 0 of 72 pairs agree",
    "exact_equality_for_overlapping_gaussians": "FALSE; residual ~ 0.51*erfc(h/(2 sigma sqrt2))",
    "J2_determined_by_(k,S)": "FALSE; witness 0000110 vs 0001001, (n,k,S)=(7,2,9), J2 = 164 vs 182",
    "degenerate_twin_always_leaves_balanced_family": "FALSE; at length 8 the twin is balanced",
    "clean_factor_2_homogenisation_rate": "FALSE; ratios 2.31,2.34,1.01,1.02,2.26",
    "monotone_growth_of_homogenisation_error_in_eps": "FALSE; eps=20 gives less than eps=5",
    "unrestricted_class_response_spread_contracts": "FALSE; it rises slightly and plateaus"}
cert["not_claimed"] = [
    "originality for cyclic trace invariance, reflection symmetry, Volterra iteration, "
    "Floquet theory, Borg-Marchenko uniqueness, or the Chebyshev-centre identity",
    "a general inverse-uniqueness theorem for (psi(0;.), psi'(0;.))",
    "exact degeneracy for overlapping or window-truncated Gaussian pulses",
    "any asymptotic rate for omega in the window size",
    "any contradiction of, or support for, Jacobson's derivation",
    "that spacetime geometry is intrinsically slower than matter",
    "any statement about experimental detectability"]
print(json.dumps(cert, indent=1, sort_keys=False))
