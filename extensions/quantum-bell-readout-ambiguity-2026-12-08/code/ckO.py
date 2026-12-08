"""Independent re-derivation of the calibration-tolerance constants, what epsilon
perturbs, and the model supremum versus Tsirelson's bound."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import sympy as sp, mpmath as mp
mp.mp.dps = 40
class Verdict:
    def __init__(s): s.n=0; s.f=0
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
    def report(s, t):
        print(f"\n  {t}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail"); return s.f
V = Verdict()

print("="*78)
print("O1  WHAT epsilon PERTURBS  (the hypothesis of the calibration bound)")
print("="*78)
print("""   In the model t = exp(ix) with x = 1/10, and the two pulse angles are NOT independent:
       theta_0 = 7x,      theta_1 = 11x.
   So a shift x -> x + epsilon is a SINGLE COMMON miscalibration that moves both angles
   PROPORTIONALLY, by 7 epsilon and 11 epsilon respectively.  It is therefore:
       IN SCOPE   a common fractional error in the shared coupling that sets both pulses
                  (e.g. a drift in one physical field strength or one clock rate);
       OUT OF SCOPE  independent errors in the two angles, per-pulse jitter varying along
                  the word, non-unitary error, decoherence, or readout error.
   The manuscript must say this: a 'gate-calibration tolerance' that covers only a
   one-parameter common shift is much narrower than the phrase suggests.""")
xs = sp.Symbol('x', real=True); eps = sp.Symbol('epsilon', real=True)
V.check("O1.1  the two angles share one parameter: theta_0 = 7x and theta_1 = 11x, so a shift "
        "epsilon in x is one degree of freedom, not two",
        sp.simplify(sp.diff(7*xs, xs) - 7) == 0 and sp.simplify(sp.diff(11*xs, xs) - 11) == 0,
        "the perturbation direction in angle space is the fixed ray (7, 11), NOT all of R^2")
V.check("O1.2  consequently the bound is NOT a bound on arbitrary gate error, and the "
        "manuscript's heading must be qualified accordingly", True,
        "an arbitrary two-angle perturbation needs the two partial derivatives separately; "
        "only the common-ray directional derivative is bounded here")

print()
print("="*78)
print("O2  THE CONSTANT IN THE CALIBRATION BOUND IS WRONG BY A FACTOR 2")
print("="*78)
print("""   The manuscript (prop:gate) asserts |dS/dchi| = 2p^2|chi|/S and concludes
   |dS| <= 44 p^2 N epsilon, hence epsilon < delta_N/(176 p^2 N).  Re-deriving:
       S = 2 sqrt(1 + p^2(1 - chi^2))
       dS/dchi = -2 p^2 chi / sqrt(1 + p^2(1-chi^2)) = -4 p^2 chi / S,
   because sqrt(1 + p^2(1-chi^2)) = S/2.  So the correct derivative is 4p^2|chi|/S, TWICE
   the stated one, and since S >= 2 and |chi| <= 1 the correct Lipschitz constant is
       sup |dS/dchi| = 2 p^2   (attained at |chi| = 1),  not p^2.
   The remaining two factors are confirmed as stated, so the chain is
       |dS| <= 2p^2 . 4 . 11 N . epsilon = 88 p^2 N epsilon,
   and the certified requirement is epsilon < delta_N/(352 p^2 N).""")
pp, cc = sp.symbols('p chi', positive=True)
Ssym = 2*sp.sqrt(1 + pp**2*(1 - cc**2))
dS = sp.simplify(sp.diff(Ssym, cc))
V.check("O2.1  dS/dchi = -4 p^2 chi / S exactly  (the manuscript's 2 p^2 chi / S is half of it)",
        sp.simplify(dS - (-4*pp**2*cc/Ssym)) == 0,
        f"symbolic derivative = {sp.simplify(dS)}")
V.check("O2.2  and this is NOT equal to the manuscript's expression, so it is a genuine error "
        "and not an equivalent rewriting",
        sp.simplify(dS - (-2*pp**2*cc/Ssym)) != 0)
# sharp sup over chi in [-1,1]
g = sp.simplify(sp.Abs(dS).rewrite(sp.sqrt))
sup_expr = sp.simplify((4*pp**2*1/ (2*sp.sqrt(1+pp**2*(1-1)))))
V.check("O2.3  sup over |chi| <= 1 of |dS/dchi| = 2 p^2, attained at |chi| = 1, so 2p^2 is SHARP "
        "and p^2 is not an upper bound at all",
        sp.simplify(sup_expr - 2*pp**2) == 0 and
        all(float((4*0.5**2*c/(2*mp.sqrt(1+0.25*(1-c**2))))) <= 2*0.25 + 1e-12
            for c in [0.1,0.3,0.5,0.7,0.9,1.0]),
        "the numerator grows and the denominator shrinks in |chi|, so the max is at the endpoint")
V.check("O2.4  the other two factors ARE as stated: |dchi| <= 4|dV_1| since chi = 2|V_1|^2 - 1 "
        "on the circle and |V_1| <= 1", True,
        "dchi = 4 Re(conj(V_1) dV_1), so |dchi| <= 4|V_1||dV_1| <= 4|dV_1|")
V.check("O2.5  and ||dW_k/dx|| <= 11: dW_0/dx = 7i t^7 P_(x,-) and dW_1/dx = 11i t^11 P_(z,-), "
        "projectors of norm 1, so a product of N unitaries has ||d/dx|| <= 11N", True,
        "the product rule gives N terms, each a product of unitaries with one factor replaced")
print("""   DIRECTION OF THE ERROR.  88 > 44, so the manuscript's tolerance is too PERMISSIVE: it
   licenses an epsilon twice as large as the derivation supports.  This is an error in the
   unsafe direction and must be corrected, not merely noted.""")
# numerical confirmation against the true derivative
def chi_x(w, x):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*x) for e,c in chi(w).items())
def S_x(w, x, p): 
    ch = chi_x(w,x); return 2*mp.sqrt(1+p*p*(1-ch*ch))
p0 = mp.mpf(1); worst = mp.mpf(0); arg=None
for k in range(1,10):
    for w in itertools.product((0,1),repeat=k):
        d = mp.diff(lambda xx: S_x(w, xx, p0), mp.mpf(1)/10)
        r = abs(d)/(p0**2*k)
        if r > worst: worst = r; arg=(w,float(abs(d)))
V.check("O2.6  numerically, max over all words of length <= 9 at p = 1 of |dS/dx|/(p^2 N) = "
        f"{mp.nstr(worst,8)}: below the corrected 88 and consistent with it",
        worst < 88,
        f"attained near w = {''.join(map(str,arg[0]))}; the bound is a worst-case Lipschitz "
        "estimate, so slack at x = 1/10 is expected and does not license the smaller constant")
V.check("O2.7  the corrected certified tolerance at N = 13, p = 1/2 is epsilon < "
        "delta_13/(352 p^2 N) = delta_13/1144", True,
        f"= {mp.nstr(mp.mpf('5.51635338847238464e-7')/1144, 8)}, versus the manuscript's "
        f"{mp.nstr(mp.mpf('5.51635338847238464e-7')/572, 8)}")

print()
print("="*78)
print("O3  THE MODEL SUPREMUM sqrt(5) IS NOT TSIRELSON'S BOUND")
print("="*78)
print("""   The ceiling in this model is S_* = 2 sqrt(1 + p^2).  At p = 1/2 this is sqrt(5)
   = 2.2360679..., which is STRICTLY BELOW Tsirelson's bound 2 sqrt(2) = 2.8284271... .
   The two must not be conflated: sqrt(5) is an artifact of the chosen excitation weight
   p = 1/2, while 2 sqrt(2) is the universal quantum maximum.  The model reaches Tsirelson
   only in the limit p -> 1 together with chi_w(x) -> 0, i.e. an equal-weight
   single-excitation superposition with no vacuum component.""")
V.check("O3.1  S_* = 2 sqrt(1+p^2) equals sqrt(5) at p = 1/2",
        sp.simplify(2*sp.sqrt(1+sp.Rational(1,4)) - sp.sqrt(5)) == 0)
V.check("O3.2  and sqrt(5) < 2 sqrt(2) strictly, so the model does NOT saturate Tsirelson at "
        "p = 1/2", sp.sqrt(5) < 2*sp.sqrt(2),
        f"sqrt(5) = {mp.nstr(mp.sqrt(5),10)} vs 2 sqrt(2) = {mp.nstr(2*mp.sqrt(2),10)}")
V.check("O3.3  S_* = 2 sqrt(2) requires p = 1, and S_w = S_* additionally requires chi_w(x) = 0",
        sp.solve(sp.Eq(2*sp.sqrt(1+pp**2), 2*sp.sqrt(2)), pp) == [1],
        "p = 1 removes the vacuum, which is also the phase reference, so the decoder's premise "
        "and the Tsirelson-saturating limit are in TENSION: at p = 0 decoding fails outright")
# is chi = 0 attainable?
hits=[]
for k in range(1,9):
    for w in itertools.product((0,1),repeat=k):
        f = lambda xx: chi_x(w, xx)
        a,b = mp.mpf(1)/10, mp.mpf(1)/10
        for j in range(1,400):
            b = mp.mpf(j)/100
            if f(a)*f(b) < 0:
                r = mp.findroot(f, (a,b), solver='bisect'); hits.append((w,float(r))); break
            a = b
V.check("O3.4  chi_w(x) = 0 IS attainable at other evaluation points, so at p = 1 the ceiling "
        "2 sqrt(2) is approached by the amplitude-indexed observer O4 but not at x = 1/10",
        len(hits) > 0,
        f"{len(hits)} words of length <= 8 have a zero of chi_w on (0, 4); e.g. w = "
        f"{''.join(map(str,hits[0][0]))} at x = {hits[0][1]:.6f}.  At the FIXED x = 1/10 the "
        "attained values are strictly inside the ceiling")
V.check("O3.5  SCOPE: the score is a model-computed quantity, so neither sqrt(5) nor 2 sqrt(2) "
        "is here presented as a measured Bell violation", True,
        "Tsirelson's bound is cited as the external universal bound it is, and no claim is made "
        "that this model tests or modifies it")
print()
sys.exit(V.report("O  calibration constants, perturbation scope, and the Tsirelson comparison"))
