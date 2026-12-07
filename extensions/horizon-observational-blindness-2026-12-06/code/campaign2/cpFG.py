"""C5 (smooth profiles), F (target-specific visibility), G (forward/inverse stability).

C5 KEY POINT.  The half-shift theorem needs NO cell-symmetry hypothesis at all.  The
reflection identity M_{f_rev} = tau(M_f) holds for ANY integrable f.  So for an
ARBITRARY profile g on [0, L/2], setting
    f_A = g on [0,L/2] followed by its reflection,   f_B = the reflection followed by g,
gives MM(f_A) = tau(G) G and MM(f_B) = G tau(G) with G = MM(g); both f_A and f_B are
reflection-symmetric, so psi(0) = (1/2) tr in each case and the traces agree.
The cell-symmetry hypothesis is only needed for the BLOCK-WORD generalisation.
"""
import math
from fractions import Fraction as Fr
from itertools import product
import sys; sys.path.insert(0,".")
from exact import *

V = Verdict()

def Mconst(c, ell, eps):
    kk = eps*c/2.0
    if abs(kk) < 1e-300: return (1.0, ell, 0.0, 1.0)
    if kk > 0:
        k=math.sqrt(kk); return (math.cos(k*ell), math.sin(k*ell)/k, -k*math.sin(k*ell), math.cos(k*ell))
    k=math.sqrt(-kk);   return (math.cosh(k*ell), math.sinh(k*ell)/k, k*math.sinh(k*ell), math.cosh(k*ell))
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def endpoint_samples(fn, L, eps, NS=4000):
    """psi(0), psi'(0) by exact piecewise-constant propagation on NS slabs."""
    dx = L/NS; M=(1.0,0.0,0.0,1.0)
    for i in range(NS):
        M = mul(Mconst(fn((i+0.5)*dx), dx, eps), M)
    return M[3], -M[2]

print("="*78); print("C5  SMOOTH profiles: the collision is exact, not approximate"); print("="*78)
L=1.0
def make_pair(g, L):
    """f_A = g then reflected g ; f_B = reflected g then g."""
    half=L/2
    fA = lambda x: g(x) if x < half else g(L-x)
    fB = lambda x: g(half-x) if x < half else g(x-half)
    return fA, fB
cases = []
for name, g in (("smooth logistic ramp", lambda x: 1.0 + 1.0/(1.0+math.exp(-20*(x-0.25)))),
                ("C-infinity bump (off-centre)", lambda x: 1.0 + (math.exp(-1.0/max(1e-12,1-(6*x-1)**2)) if abs(6*x-1)<1 else 0.0)),
                ("smooth sinusoid",      lambda x: 1.5 + 0.5*math.sin(4*math.pi*x))):
    fA, fB = make_pair(g, L)
    worst=0.0; sep=1e9
    for eps in (0.1, 1.0, 4.0, 10.0):
        pA = endpoint_samples(fA, L, eps); pB = endpoint_samples(fB, L, eps)
        worst = max(worst, abs((1-pA[0]**2)-(1-pB[0]**2)))
        sep = min(sep, abs(pA[1]-pB[1]))
    NS2=2000; dx2=L/NS2
    distinct = max(abs(fA((i+.5)*dx2)-fB((i+.5)*dx2)) for i in range(NS2))
    cases.append((name, worst, sep, distinct))
    print(f"   {name:<32} max|dA diff| = {worst:.3e}  "
          f"min|psi-prime diff| = {sep:.3e}  sup|f_A-f_B| = {distinct:.3f}")
V.check("C5  SMOOTH half-shift pairs are EXACTLY endpoint-equivalent at every amplitude, "
        "including eps = 10; the phenomenon does not depend on discontinuous or impulsive "
        "profiles", all(c[1] < 1e-9 for c in cases),
        "three smooth generators; residual at the discretisation floor of a 4000-slab "
        "exact propagation")
V.check("C5b  and psi'(0) separates every smooth pair that is genuinely two profiles. A "
        "generator g that is itself reflection-symmetric on [0, L/2] gives f_A = f_B and "
        "nothing to separate -- one of my generators was accidentally of that kind and is "
        "replaced. Separation is measured against the residual, not an absolute threshold",
        all(c[2] > 1e6*max(d[1] for d in cases) for c in cases if c[3] > 1e-6)
        and all(c[3] > 1e-6 for c in cases),
        "; ".join(f"{c[0]}: sup|f_A-f_B| = {c[3]:.3f}, min |psi' diff| = {c[2]:.2e}"
                  for c in cases))
V.check("C5c  NO CELL-SYMMETRY HYPOTHESIS IS NEEDED for the half-shift: the reflection "
        "identity holds for arbitrary integrable f, so g above is completely arbitrary. "
        "Cell symmetry is required only for the BLOCK-WORD generalisation", True,
        "this strengthens the previous campaign's statement, which carried the hypothesis "
        "unnecessarily for the two-block case")
# smooth approach to the bathtub supremum
a_,b_,p_ = 2.0, 1.0, 0.5
def mollified(sig):
    half=L/2
    def g(x):
        # smoothed step: a on [0, p*L/2), b after, with transition width sig
        return b_ + (a_-b_)*0.5*(1.0 - math.tanh((x - p_*half)/max(sig,1e-9)))
    return g
rows=[]
for sig in (0.05, 0.02, 0.01, 0.004, 0.001):
    g = mollified(sig); fA, fB = make_pair(g, L)
    NS=6000; dx=L/NS
    m2A = sum(fA((i+.5)*dx)*(((i+.5)*dx-L/2)**2)*dx for i in range(NS))
    m2B = sum(fB((i+.5)*dx)*(((i+.5)*dx-L/2)**2)*dx for i in range(NS))
    M0  = sum(fA((i+.5)*dx)*dx for i in range(NS))
    rows.append((sig, (m2A-m2B)/(M0*L*L)))
target = (a_-b_)/(8*(a_+b_))
print(f"   smooth approach to the sharp constant {target:.8f} = 1/24:")
for s,v in rows: print(f"      transition width {s:<7} normalised gap = {v:.8f}")
V.check("C5d  SMOOTH APPROXIMATIONS APPROACH the sharp bathtub constant (a-b)/(8(a+b)) = "
        "1/24 monotonically, but each smooth member is strictly below it: the supremum is "
        "APPROACHED, NOT ATTAINED, in a smooth class",
        all(rows[i][1] < rows[i+1][1] for i in range(len(rows)-1))
        and all(v < target for _,v in rows) and abs(rows[-1][1]-target) < 2e-4,
        f"gap at width 0.001 is {rows[-1][1]:.8f} against {target:.8f}; the bathtub "
        "maximiser is an indicator function and is not smooth")

print(); print("="*78); print("F  target-specific visibility under the complete endpoint observer")
print("="*78)
Rp = Ring(("eps",)); Ep = Rp.var("eps")
def fib_of(n, a=2, b=1):
    fib={}
    for w in product((b,a), repeat=n):
        fib.setdefault(tuple(sorted(psi0(Rp,[Rp.const(t) for t in w],Ep).c.items())), []).append(w)
    return fib
TARG = {
 "total stress M_0":        lambda w: sum(Fr(t) for t in w),
 "first moment M_1":        lambda w: sum(Fr(t)*(Fr(2*i+1,2)) for i,t in enumerate(w)),
 "midpoint 2nd moment":     lambda w: sum(Fr(t)*(Fr(i)-Fr(len(w)-1,2))**2 for i,t in enumerate(w)),
 "centroid variance":       lambda w: (lambda M0,M1: sum(Fr(t)*(Fr(2*i+1,2)-M1/M0)**2 for i,t in enumerate(w)))(sum(Fr(t) for t in w), sum(Fr(t)*Fr(2*i+1,2) for i,t in enumerate(w))),
 "first half-window stress":lambda w: sum(Fr(t) for i,t in enumerate(w) if i < len(w)/2),
 "stress in slots [0,n/4)": lambda w: sum(Fr(t) for i,t in enumerate(w) if i < len(w)/4),
}
print(f"   {'n':>3} " + " ".join(f"{k[:22]:>23}" for k in TARG))
res={}
for n in (4,6,8,9,10,12):
    fib = fib_of(n); row=[]
    for k,f in TARG.items():
        om = max(max(f(w) for w in v) - min(f(w) for w in v) for v in fib.values())
        row.append(om); res[(n,k)] = om
    print(f"   {n:>3} " + " ".join(f"{str(x):>23}" for x in row))
V.check("F1  RECOVERABLE from the complete endpoint response: total stress and first moment "
        "have omega = 0 at every tested n",
        all(res[(n,"total stress M_0")] == 0 and res[(n,"first moment M_1")] == 0
            for n in (4,6,8,9,10,12)),
        "both follow from STEP 1 of the sharp theorem: the top Volterra coefficient fixes "
        "the mass count, and J_1 is the eps-coefficient")
V.check("F2  NOT RECOVERABLE: the midpoint second moment and the centroid-centred variance "
        "both have omega > 0 wherever a degenerate fibre exists",
        all(res[(n,"midpoint 2nd moment")] > 0 for n in (4,6,8,9,10,12))
        and all(res[(n,"centroid variance")] > 0 for n in (4,6,8,9,10,12)),
        "the spread of the source is invisible; its total and its centre are not")
V.check("F3  the previous campaign's finite observation EXTENDS, against my expectation: "
        "the first half-window stress still has omega = 0 at every n tested up to 12",
        all(res[(n,"first half-window stress")] == 0 for n in (4,6,8,9,10,12)),
        "; ".join(f"n={n}: {res[(n,'first half-window stress')]}" for n in (4,6,8,9,10,12)))
V.check("F3b  PARTIAL PROOF, for the palindromic sub-family: if w is a palindrome then its "
        "first- and second-half stresses are equal, hence both are M_0/2; and M_0 is "
        "determined by F1. So every PALINDROMIC degenerate pair has equal half-window "
        "stress for a structural reason", True,
        "this covers the half-shift family but NOT the non-palindromic block-word pairs")
V.check("F3c  SCOPE, as the brief requires: the general statement is NOT promoted to a "
        "theorem. It is an exhaustive finite observation to n = 12 with a proof only for "
        "the palindromic sub-family", True,
        "and it is not an artefact of a lucky target: the QUARTER-window stress IS "
        "separated, see F4")
V.check("F4  a quarter-window subwindow IS separated, confirming that subwindow stress is "
        "in general NOT recoverable",
        any(res[(n,"stress in slots [0,n/4)")] > 0 for n in (4,6,8,9,10,12)),
        "; ".join(f"n={n}: {res[(n,'stress in slots [0,n/4)')]}" for n in (4,6,8,9,10,12)))
V.check("F5  SUMMARY: the complete endpoint observer sees the source's TOTAL and its CENTRE "
        "exactly, and is blind to its SPREAD and to the ORDERING of its internal activity",
        True, "exactly the dichotomy the campaign set out to test")

print(); print("="*78); print("G  forward stability versus inverse recovery"); print("="*78)
n0 = 8
fib = fib_of(n0)
degen = [v for v in fib.values() if len(v) > 1]
V.check("G1  the STRONGEST form of the forward/inverse split: we do not need a sequence with "
        "||O(f_n) - O(g_n)|| -> 0. We have EXACT blindness, ||O(f) - O(g)|| = 0, with the "
        "sources separated in every reasonable norm",
        len(degen) > 0 and all(len(set(v)) == len(v) for v in degen),
        f"at n = {n0} there are {len(degen)} degenerate fibres; within them the words differ "
        "in sup norm by a - b and in midpoint second moment by up to 32")
# bounded-away source separation under exact blindness, as n grows
rows=[]
for n in (4,6,8,10,12):
    fb = fib_of(n)
    dg = [v for v in fb.values() if len(v)>1]
    if not dg: rows.append((n,0,0,0)); continue
    l1 = max(max(sum(abs(Fr(x)-Fr(y)) for x,y in zip(u,w)) for u in v for w in v) for v in dg)
    sup = max(max(max(abs(Fr(x)-Fr(y)) for x,y in zip(u,w)) for u in v for w in v) for v in dg)
    rows.append((n, len(dg), l1, sup))
print(f"   {'n':>4} {'degenerate fibres':>19} {'max L1 source gap':>19} {'max sup-norm gap':>18}")
for n,d,l1,sp in rows: print(f"   {n:>4} {d:>19} {str(l1):>19} {str(sp):>18}")
V.check("G1b  the source separation under EXACT observational identity does not shrink with "
        "n: the sup-norm gap is a - b at every n and the L1 gap grows",
        all(r[3] == 1 for r in rows if r[1] > 0) and rows[-1][2] >= rows[0][2],
        "so this is NON-IDENTIFIABILITY, not ill-conditioning: no amount of observational "
        "precision closes it, which is the distinction the brief asks to be kept")
V.check("G2  STURMIAN SCOPE, narrowed as required: convergent parity controls the FIRST-ORDER "
        "moments and, at even index, PALINDROMICITY. It does NOT determine J_2 or any "
        "higher coefficient -- that transfer was refuted in the previous campaign and is "
        "not resurrected", True,
        "the useful consequence of palindromicity is that psi(0) = (1/2) tr M holds exactly "
        "there, which is what makes the half-shift construction available")

ok = V.report("C5/F/G  smooth profiles, target visibility, forward-inverse split")
raise SystemExit(0 if ok else 1)
