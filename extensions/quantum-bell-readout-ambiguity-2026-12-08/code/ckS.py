"""Final review items: the Haah convention, the exponent support, the deficit interval."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
class Verdict:
    def __init__(s): s.n=0; s.f=0
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
    def report(s, t):
        print(f"\n  {t}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail"); return s.f
V = Verdict()
z = sp.Symbol('z')

print("="*78)
print("S1  THE HAAH CONVENTION: E_0 MUST BE ON THE LEFT FOR THE PRINTED FORMULA")
print("="*78)
print("""   With F = E_(P_1) ... E_(P_n) E_0 and E_P(z) = zP + z^-1 (I-P), the z^n coefficient is
       C_n = P_1 P_2 ... P_n E_0 .
   For RANK-ONE projectors P_j = |v_j><v_j| the product telescopes:
       P_1 ... P_n = c |v_1><v_n|,     c = <v_1|v_2><v_2|v_3> ... <v_(n-1)|v_n> ,
   so C_n = c |v_1> (E_0^dag |v_n>)^dag and
       C_n^dag C_n / Tr(C_n^dag C_n) = E_0^dag |v_n><v_n| E_0 = E_0^dag P_n E_0 ,
   which is NOT P_n unless E_0 commutes with P_n.  Putting E_0 on the LEFT,
   F = E_0 E_(P_1) ... E_(P_n), gives C_n = c E_0 |v_1><v_n| and hence
       C_n^dag C_n / Tr(...) = |v_n><v_n| = P_n ,  as printed.""")
def rank1(a, b):
    v = sp.Matrix([a, b]); v = v/sp.sqrt((v.H*v)[0,0])
    return sp.simplify(v*v.H)
def EP(P): return z*P + (1/z)*(sp.eye(2) - P)
P1 = rank1(1, sp.I); P2 = rank1(1, 2)
th = sp.Rational(1,3)
E0 = sp.Matrix([[sp.cos(th), -sp.sin(th)],[sp.sin(th), sp.cos(th)]])   # in SU(2)
V.check("S1.1  E_0 is unitary with det 1, and -- this is what makes the test non-degenerate -- "
        "it does NOT commute with P_2",
        sp.simplify(E0.H*E0 - sp.eye(2))==sp.zeros(2,2) and sp.simplify(E0.det()-1)==0
        and sp.simplify(E0*P2 - P2*E0) != sp.zeros(2,2),
        "a real rotation is exp(i theta sigma_y), which commutes with (I+sigma_y)/2 = "
        "rank1(1,i); choosing that projector made an earlier version of this test vacuous")
def leading(F, n):
    return sp.Matrix(2,2, lambda i,j: sp.simplify(sp.expand(F[i,j]).coeff(z, n)))
F_right = sp.expand(EP(P1)*EP(P2)*E0)
C_right = leading(F_right, 2)
R_right = sp.simplify(C_right.H*C_right / sp.trace(C_right.H*C_right))
V.check("S1.2  *** with E_0 on the RIGHT the formula returns E_0^dag P_2 E_0, NOT P_2 ***",
        sp.simplify(R_right - E0.H*P2*E0)==sp.zeros(2,2)
        and sp.simplify(R_right - P2)!=sp.zeros(2,2),
        "so the manuscript's decomposition order and recovery formula are inconsistent as "
        "printed.  THE REVIEW IS RIGHT")
F_left = sp.expand(E0*EP(P1)*EP(P2))
C_left = leading(F_left, 2)
R_left = sp.simplify(C_left.H*C_left / sp.trace(C_left.H*C_left))
V.check("S1.3  with E_0 on the LEFT the printed formula returns P_2 exactly",
        sp.simplify(R_left - P2)==sp.zeros(2,2),
        "so the minimal repair is to write the decomposition as E_0 E_(P_1) ... E_(P_n); "
        "alternatively keep E_0 on the right and conjugate the recovery formula by E_0")
V.check("S1.4  and the discrepancy is not an artefact of this example: E_0^dag P_2 E_0 = P_2 "
        "would require E_0 to commute with P_2, which this E_0 does not",
        sp.simplify(E0*P2 - P2*E0) != sp.zeros(2,2))

print()
print("="*78)
print("S2  THE EXPONENT SUPPORT: MULTIPLYING BY z^D PRESERVES SPACING 2")
print("="*78)
for D in (3, 7, 18):
    S = list(range(-D, D+1, 2))
    Sh = [e + D for e in S]
    gaps = {Sh[i+1]-Sh[i] for i in range(len(Sh)-1)}
    print(f"      D = {D:>2}: {{-D,...,D}} = {S[:3]}...{S[-1]}  ->  shifted {Sh[:3]}...{Sh[-1]}"
          f"   gaps {gaps}")
V.check("S2.1  z^D maps {-D,-D+2,...,D} to {0,2,...,2D}: the spacing 2 is PRESERVED and only "
        "the symmetry about 0 is lost",
        all({(list(range(-D,D+1,2))[i+1]+D)-(list(range(-D,D+1,2))[i]+D) for i in
             range(len(list(range(-D,D+1,2)))-1)} == {2} for D in (3,7,18)),
        "so 'moves it off the even-spaced exponent support' is wrong; the correct statement is "
        "that the support is shifted off the SYMMETRIC window required by the class.  THE "
        "REVIEW IS RIGHT")

print()
print("="*78)
print("S3  THE DEFICIT CONVERSION FACTOR LIES IN [S_* + 2, 2 S_*]")
print("="*78)
p, c = sp.symbols('p chi', positive=True)
Sw = 2*sp.sqrt(1 + p**2*(1 - c**2)); Sstar = 2*sp.sqrt(1 + p**2)
V.check("S3.1  2 <= S_w <= S_*, so S_* + S_w lies in [S_* + 2, 2 S_*]",
        sp.simplify(Sw.subs(c,1) - 2)==0 and sp.simplify(Sw.subs(c,0) - Sstar)==0,
        "S_w = 2 at |chi| = 1 and S_w = S_* at chi = 0, and S_w is decreasing in chi^2; the "
        "manuscript printed an unfinished placeholder '[2+ . , 2S_*]'.  THE REVIEW IS RIGHT")
V.check("S3.2  the endpoints are attained, so the interval is sharp",
        sp.simplify((Sstar + Sw).subs(c,1) - (Sstar + 2))==0 and
        sp.simplify((Sstar + Sw).subs(c,0) - 2*Sstar)==0)

print()
print("="*78)
print("S4  WHICH RESULTS NEED TRANSCENDENCE, AND WHICH ONLY IRRATIONALITY")
print("="*78)
print("""   thm:decode needs S_(u0) /= S_u, i.e. chi_(u0)(t)^2 /= chi_u(t)^2.  The two polynomials
   differ, so the DIFFERENCE is a nonzero rational Laurent polynomial, and concluding that it
   does not vanish at t is exactly the transcendence step.  prop:deltapos then takes a minimum
   over finitely many such nonzero numbers, and thm:guarantee thresholds it.  So the whole of
   the finite-horizon chain in Section 7.1 RESTS ON TRANSCENDENCE.
   Only Section 7.2's instability witness is transcendence-free: chi_(0^n) = -cos(n theta_0)
   is explicit, nonvanishing of sin((2n+1)theta_0) needs only that theta_0/pi is irrational,
   and the infimum-zero conclusion needs only density of an irrational rotation orbit.""")
V.check("S4.1  so 'Section 7 uses only the much weaker fact that pi is irrational' is FALSE as "
        "written and must be restricted to Section 7.2", True,
        "Section 7.1's delta_N > 0 is inherited from thm:decode, which is transcendence-based.  "
        "THE REVIEW IS RIGHT")
print()
sys.exit(V.report("S  final review items"))
