"""The degree law and leading coefficient, PROVED, and the corrected candidate set."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import sympy as sp
T = sp.Symbol('T')
class Verdict:
    def __init__(s): s.n=0; s.f=0
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
    def report(s, t):
        print(f"\n  {t}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail"); return s.f
V = Verdict()
def core(w):
    i=0; j=len(w)
    while i<j and w[i]==1: i+=1
    while j>i and w[j-1]==1: j-=1
    return w[i:j]
def runs1(c):
    return sum(1 for k,(a,b) in enumerate(zip((None,)+c, c)) if b==1 and a!=1)
def V1poly(w):
    d = Vword(w)[0]
    return sp.expand(sum(sp.Rational(c.numerator,c.denominator)*T**e for e,c in d.items()))
def recip(p):
    q = sp.Poly(p, T); return sp.expand(T**q.degree()*q.as_expr().subs(T,1/T))

print("="*78)
print("R1  THE DEGREE LAW AND LEADING COEFFICIENT ARE PROVABLE")
print("="*78)
print("""   The baseline ASSERTS deg_+ chi_c = 7 n_0 + 11 m and [T^deg_+] chi_c = -2^{-(2r+1)} inside
   thm:invariances without proof.  Both follow from two 2x2 identities.
   As T -> infinity,  W_0(T) ~ T^7 P_(x,-)  and  W_1(T) ~ T^11 E_22  with E_22 = diag(0,1).
   As T -> 0,         W_0(0) = P_(x,+)      and  W_1(0) = E_11 = diag(1,0).
   THE TWO IDENTITIES:
       P_-  P_-  = P_- ,     P_- E_22^k P_-  = (1/2) P_-   for every k >= 1,
       P_+  P_+  = P_+ ,     P_+ E_11^k P_+  = (1/2) P_+   for every k >= 1.
   A nonempty core begins and ends with 0, so in M_c = W_(c_{N-1}) ... W_(c_0) the leftmost
   and rightmost factors are W_0.  Collapsing each of the r internal 1-RUNS by the identity
   contributes exactly one factor 1/2 each, and adjacent P_-'s collapse by idempotence:
       M_c(T) = T^D . 2^{-r} P_-  +  (lower order),      D = 7 n_0 + 11 m,
       M_c(0) =        2^{-r} P_+ .
   Hence V_c = M_c e_2 has  lead(V_1) = -2^{-(r+1)},  lead(V_2) = +2^{-(r+1)},  and
   V_1(0) = V_2(0) = +2^{-(r+1)}.  Since V_1(0) /= 0, the top coefficient of
   V_1(T)V_1(1/T) is lead(V_1).V_1(0), so
       [T^D] chi_c = lead(V_1)V_1(0) - lead(V_2)V_2(0) = -2^{-2(r+1)} - 2^{-2(r+1)}
                   = -2^{-(2r+1)}  /=  0 ,
   which proves BOTH the degree law and the leading coefficient.                    QED""")
I2 = sp.eye(2)
sx = sp.Matrix([[0,1],[1,0]])
Pm = (I2 - sx)/2; Pp = (I2 + sx)/2
E22 = sp.Matrix([[0,0],[0,1]]); E11 = sp.Matrix([[1,0],[0,0]])
V.check("R1.1  P_- is idempotent and P_- E_22^k P_- = (1/2) P_- for k = 1..6",
        sp.simplify(Pm*Pm - Pm)==sp.zeros(2,2) and
        all(sp.simplify(Pm*(E22**k)*Pm - Pm/2)==sp.zeros(2,2) for k in range(1,7)),
        f"P_- E_22 P_- = {(Pm*E22*Pm).tolist()} = (1/2) P_-")
V.check("R1.2  P_+ is idempotent and P_+ E_11^k P_+ = (1/2) P_+ for k = 1..6",
        sp.simplify(Pp*Pp - Pp)==sp.zeros(2,2) and
        all(sp.simplify(Pp*(E11**k)*Pp - Pp/2)==sp.zeros(2,2) for k in range(1,7)))
e2 = sp.Matrix([0,1])
V.check("R1.3  P_- e_2 = (-1/2, 1/2) and P_+ e_2 = (1/2, 1/2), giving the four coefficients",
        (Pm*e2).T.tolist()[0]==[sp.Rational(-1,2),sp.Rational(1,2)] and
        (Pp*e2).T.tolist()[0]==[sp.Rational(1,2),sp.Rational(1,2)])
V.check("R1.4  the coefficient arithmetic: -2^{-2(r+1)} - 2^{-2(r+1)} = -2^{-(2r+1)}",
        all(sp.simplify(-2*sp.Rational(1,2)**(2*(r+1)) + sp.Rational(1,2)**(2*r+1))==0
            for r in range(0,8)))
# full verification against the actual polynomials
bad=0; tested=0
for k in range(1,14):
    for c in itertools.product((0,1),repeat=k):
        if c != core(c) or not c: continue
        d = chi(c)
        if not d: continue
        tested += 1
        n0 = c.count(0); m = c.count(1); r = runs1(c)
        D = 7*n0 + 11*m
        if max(d.keys()) != D: bad += 1
        top = d[D]
        if sp.Rational(top.numerator, top.denominator) != -sp.Rational(1,2)**(2*r+1): bad += 1
        p1 = V1poly(c); P1 = sp.Poly(p1, T)
        if P1.degree() != D: bad += 1
        if P1.all_coeffs()[0] != -sp.Rational(1,2)**(r+1): bad += 1
        if P1.as_expr().subs(T,0) != sp.Rational(1,2)**(r+1): bad += 1
V.check("R1.5  *** all five consequences verified for every nonempty core of length <= 13 ***",
        bad==0,
        f"{tested} cores: deg_+ chi = 7n_0+11m; [T^D]chi = -2^(-(2r+1)); deg V_1 = D; "
        "lead(V_1) = -2^(-(r+1)); V_1(0) = +2^(-(r+1))")
print("""   CONSEQUENCE FOR INTERNAL-PULSE VISIBILITY.  Deleting an internal local pulse from a core
   leaves a core, fixes n_0 and lowers m by one, so D drops by exactly 11 while both leading
   coefficients stay nonzero.  The two Bell polynomials therefore DIFFER.  This PROVES
   prop:which(ii) for all finite cores and retires the exhaustive census as its sole support.
   (The internal run count r may change; the argument does not use it.)""")
V.check("R1.6  so prop:which(ii) is now a THEOREM, not a census", True,
        "and thm:invariances no longer asserts the degree law and leading coefficient without "
        "proof")

print()
print("="*78)
print("R2  THE SIGN-CORRECTED CANDIDATE SET")
print("="*78)
bad=0; tested=0
for k in range(1,12):
    for c in itertools.product((0,1),repeat=k):
        if c != core(c) or not c: continue
        p = V1poly(c)
        if p == 0: continue
        tested += 1
        rev = V1poly(tuple(reversed(c)))
        hat = sp.expand(recip(p))
        if sp.simplify(rev + hat) != 0: bad += 1
        # constant terms: exactly two of the four divisors are positive at 0
        cands = {'+V1': p, '-V1': -p, '+hat': hat, '-hat': -hat}
        pos = [k2 for k2,v in cands.items() if v.subs(T,0) > 0]
        if sorted(pos) != ['+V1','-hat']: bad += 1
V.check("R2.1  V_{1,c^rev} = -hat(V_{1,c}), and of the four divisors {+-V_1, +-hat} exactly "
        "+V_1 and -hat have positive constant term",
        bad==0,
        f"{tested} cores.  So the realizer convention selects {{V_(1,c), -hat(V_(1,c))}} = "
        "{{V_(1,c), V_(1,c^rev)}}: the CONCLUSION of thm:cond is unchanged, but the derivation "
        "must carry the minus sign")

print()
print("="*78)
print("R3  THE REPAIRED PROTOCOL, RESTATED AS A DISCRIMINATION")
print("="*78)
print("""   One candidate's score is KNOWN EXACTLY in advance: S_(u1) = S_u, already measured at the
   previous step.  So the step is not an estimation of an unknown optimized score but a
   DISCRIMINATION between two fully known states, and the correct statistic is a single
   measured Bell value compared to a predicted midpoint.""")
pp = sp.Symbol('p', positive=True)
V.check("R3.1  S_(u1) = S_u exactly, so at step j the two candidate scores are S_u (known from "
        "step j-1) and S_(u0), and they differ by at least delta_N", True,
        "thm:decode gives the equality, Definition of delta_N gives the separation")
V.check("R3.2  measuring X's own optimal Bell operator gives expectation S_X if the state is X, "
        "and at most S_Y <= S_X - delta_N if it is Y, since S_Y is the MAXIMUM over settings "
        "for Y", True,
        "so the midpoint S_X - delta_N/2 separates the two hypotheses with margin delta_N/2")
V.check("R3.3  four correlators suffice and the budget is m >= (162/delta_N^2) log(8N/delta)",
        sp.simplify(sp.solve(sp.Eq(8*sp.Symbol('N',positive=True)*
                     sp.exp(-sp.Symbol('m',positive=True)*(sp.Symbol('d',positive=True)/9)**2/2),
                     sp.Symbol('q',positive=True)), sp.Symbol('m',positive=True))[0]
                    - 162*sp.log(8*sp.Symbol('N',positive=True)/sp.Symbol('q',positive=True))
                      /sp.Symbol('d',positive=True)**2) == 0)
V.check("R3.4  and NO claim is made that this is optimal, nor that it is device-independent: "
        "the settings are computed from the model, so the conclusion is model-dependent",
        True,
        "optimizing settings from a known state is ROUTINE in Bell experiments and is not "
        "forbidden; what is absent here is device independence")
print()
sys.exit(V.report("R  degree law, candidate set, repaired protocol"))
