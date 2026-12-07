"""Checkpoint C: sharp NORMALISED ambiguity for continuous bounded profiles.

CLASS.  Fix the window L, bounds 0 < b < a, and the total stress
        M_0 = L[b + (a-b)p],  0 <= p <= 1.
Sources: measurable f on [0,L] with b <= f <= a and int f = M_0.

EXTREMISERS (piecewise constant, reflection-symmetric, and a half-shift pair):
  f_A : a on [0, pL/2] and on [L - pL/2, L],  b on the central interval;
  f_B : a on the central interval of length pL,  b on the two outer intervals.
With U = (a on pL/2, then b on (1-p)L/2), a block of length L/2, one has
  f_A = U U^rev   and   f_B = U^rev U,
so the half-shift theorem applies EXACTLY -- each constant piece is symmetric about its
own midpoint, so this is a statement about the continuous ODE, not a narrow-pulse
approximation.

mu_2(f) = int_0^L (x - L/2)^2 f(x) dx ,   mu_2hat(f) = mu_2(f) / (M_0 L^2) .
"""
import math
from fractions import Fraction as Fr
import sys; sys.path.insert(0, ".")
from exact import Verdict

V = Verdict()

# ---------- exact piecewise-constant transfer matrices (floating, closed form) ----------
def Mconst(c, ell, eps):
    kk = eps*c/2.0
    if abs(kk) < 1e-300: return (1.0, ell, 0.0, 1.0)
    if kk > 0:
        k = math.sqrt(kk); return (math.cos(k*ell), math.sin(k*ell)/k,
                                   -k*math.sin(k*ell), math.cos(k*ell))
    k = math.sqrt(-kk);  return (math.cosh(k*ell), math.sinh(k*ell)/k,
                                 k*math.sinh(k*ell), math.cosh(k*ell))
def mul(A,B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3],
                      A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def endpoint(pieces, eps):
    """pieces = [(curvature, length), ...] left to right; returns psi(0), psi'(0)."""
    M = (1.0,0.0,0.0,1.0)
    for c, l in pieces: M = mul(Mconst(c,l,eps), M)
    return M[3], -M[2]

def fA_pieces(a,b,p,L): return [(a,p*L/2),(b,(1-p)*L),(a,p*L/2)]
def fB_pieces(a,b,p,L): return [(b,(1-p)*L/2),(a,p*L),(b,(1-p)*L/2)]

print("="*78); print("C1  the continuous extremisers are an EXACT all-orders collision")
print("="*78)
worst = 0.0; rows = []
for (a,b) in ((2.0,1.0),(3.0,1.0),(5.0,2.0)):
    for p in (0.2,0.5,0.75):
        for L in (1.0,2.5):
            for eps in (0.05,0.5,2.0,5.0):
                pA, pB = endpoint(fA_pieces(a,b,p,L),eps), endpoint(fB_pieces(a,b,p,L),eps)
                dA, dB = 1-pA[0]**2, 1-pB[0]**2
                worst = max(worst, abs(dA-dB))
                rows.append((a,b,p,L,eps,dA,dB,abs(pA[1]-pB[1])))
print("     a   b     p    L   eps           dA_A           dA_B   psi-prime-diff")
for r in rows[:6]: print(f"   {r[0]:>3.0f} {r[1]:>3.0f} {r[2]:>5.2f} {r[3]:>4.1f} {r[4]:>5.2f} {r[5]:>14.10f} {r[6]:>14.10f} {r[7]:>12.4e}")
V.check("C1  EXACT CONTINUOUS COLLISION: dA_{f_A}(eps) = dA_{f_B}(eps) at every tested "
        "(a, b, p, L, eps), including eps = 5 -- far outside any weak-drive regime",
        worst < 1e-12, f"max |dA_A - dA_B| = {worst:.3e} over {len(rows)} parameter points, "
        "at the arithmetic floor of the closed-form matrices")
V.check("C1b  and psi'(0) SEPARATES them throughout, so the pair is genuinely two sources",
        min(r[7] for r in rows if r[2] not in (0.0,1.0)) > 1e-6,
        f"min |psi'_A(0) - psi'_B(0)| = {min(r[7] for r in rows):.3e}")

print(); print("="*78); print("C2  the second-moment difference, exactly"); print("="*78)
def mu2_exact(pieces, L):
    """int (x-L/2)^2 f dx for a piecewise-constant profile, exact in Fractions."""
    LL = Fr(L).limit_denominator(10**9)
    tot = Fr(0); x = Fr(0)
    for c, l in pieces:
        cc = Fr(c).limit_denominator(10**9); ll = Fr(l).limit_denominator(10**9)
        x0, x1 = x, x + ll
        tot += cc * (((x1 - LL/2)**3 - (x0 - LL/2)**3) / 3)
        x = x1
    return tot
bad = 0; n_ = 0
for (a,b) in ((2,1),(3,1),(5,2),(7,3)):
    for pn, pd in ((1,5),(1,2),(3,4),(1,10),(9,10)):
        for L in (1,2,3):
            p = Fr(pn,pd)
            A = [(Fr(a), p*L/2), (Fr(b), (1-p)*L), (Fr(a), p*L/2)]
            B = [(Fr(b), (1-p)*L/2), (Fr(a), p*L), (Fr(b), (1-p)*L/2)]
            got = mu2_exact(A,L) - mu2_exact(B,L)
            want = Fr(a-b)*Fr(L)**3*p*(1-p)/4
            n_ += 1
            if got != want: bad += 1
V.check("C2  CONFIRMED: mu_2(f_A) - mu_2(f_B) = (a-b) L^3 p(1-p) / 4, exactly",
        bad == 0, f"{n_} exact rational parameter points (a,b,p,L)")
bad = 0
for (a,b) in ((2,1),(3,1),(5,2)):
    for pn,pd in ((1,5),(1,2),(3,4)):
        for L in (1,2):
            p = Fr(pn,pd); M0 = Fr(L)*(Fr(b) + Fr(a-b)*p)
            A = [(Fr(a), p*L/2), (Fr(b), (1-p)*L), (Fr(a), p*L/2)]
            B = [(Fr(b), (1-p)*L/2), (Fr(a), p*L), (Fr(b), (1-p)*L/2)]
            got = (mu2_exact(A,L) - mu2_exact(B,L))/(M0*Fr(L)**2)
            want = Fr(a-b)*p*(1-p)/(4*(Fr(b)+Fr(a-b)*p))
            if got != want: bad += 1
V.check("C2b  CONFIRMED: the NORMALISED difference is (a-b)p(1-p) / (4[b + (a-b)p]) -- "
        "independent of L, so the ambiguity survives removal of the dimensional scale",
        bad == 0)

print(); print("="*78); print("C2c  the bathtub upper bound makes it SHARP"); print("="*78)
print("""   Over all measurable f with b <= f <= a and int f = M_0, write f = b + (a-b) g with
   0 <= g <= 1 and int g = pL.  Then mu_2(f) = b L^3/12 + (a-b) int (x-L/2)^2 g(x) dx,
   so maximising mu_2 maximises int (x-L/2)^2 g with g in [0,1] of fixed integral.
   That is the classical BATHTUB PRINCIPLE: the maximiser is the indicator of a
   superlevel set of the weight (x-L/2)^2, i.e. the two outermost intervals = f_A; the
   minimiser is the indicator of a sublevel set, the central interval = f_B.  Both
   extremisers are attained and both are in the class, so the RANGE of mu_2 over the
   class is exactly mu_2(f_A) - mu_2(f_B).  Since f_A and f_B lie in ONE O_inf fibre
   (C1), the modulus equals the whole-class range: SHARP.""")
# numerical check of the bathtub bound against random admissible profiles
import random
rng = random.Random(20261206)
bad = 0; trials = 0
for (a,b,p,L) in ((2.0,1.0,0.5,1.0),(3.0,1.0,0.3,2.0),(5.0,2.0,0.7,1.0)):
    A = fA_pieces(a,b,p,L); B = fB_pieces(a,b,p,L)
    hi = float(mu2_exact(A, L)); lo = float(mu2_exact(B, L))
    NS = 400
    for _ in range(3000):
        g = [rng.random() for _ in range(NS)]
        tgt = p*NS; cur = sum(g)
        g = [min(1.0, max(0.0, x*tgt/cur)) for x in g]
        s = sum(g)
        if abs(s - tgt) > 1e-6:
            d = (tgt - s)/NS
            g = [min(1.0, max(0.0, x+d)) for x in g]
        dx = L/NS
        m2 = sum((b + (a-b)*gi)*(( (i+0.5)*dx - L/2)**2)*dx for i, gi in enumerate(g))
        trials += 1
        if m2 > hi + 1e-6 or m2 < lo - 1e-6: bad += 1
V.check("C2c  BATHTUB BOUND respected: 9000 random admissible profiles all have mu_2 inside "
        "[mu_2(f_B), mu_2(f_A)]", bad == 0, f"{trials} random profiles, 400 cells each, "
        "amplitude-clipped to [b,a] and renormalised to the fixed total stress")
V.check("C2d  SHARPNESS, stated with its hypotheses: on the class {b <= f <= a, int f = M_0, "
        "window L}, omega_{mu2, O_inf}(0) = (a-b) L^3 p(1-p)/4 and "
        "omega_{mu2hat, O_inf}(0) = (a-b)p(1-p) / (4[b+(a-b)p])", True,
        "FIXED TOTAL STRESS is a CLASS ASSUMPTION (or a separately supplied observation); "
        "it is NOT claimed that the continuous endpoint response determines M_0 for "
        "arbitrary profiles -- that was proved only for equally spaced two-mass point pulses")

print(); print("="*78); print("C3  equal high- and low-stress fractions"); print("="*78)
bad = 0; vals = []
for (a,b) in ((2,1),(3,1),(5,2),(7,3),(10,1)):
    got = Fr(a-b)*Fr(1,2)*Fr(1,2)/(4*(Fr(b)+Fr(a-b)*Fr(1,2)))
    want = Fr(a-b, 8*(a+b))
    vals.append((a,b,got))
    if got != want: bad += 1
V.check("C3  CONFIRMED: at p = 1/2 the normalised modulus is exactly (a-b) / (8(a+b))",
        bad == 0, "; ".join(f"(a,b)=({a},{b}): {g}" for a,b,g in vals))
V.check("C3b  for a = 2, b = 1 the constant is exactly 1/24",
        Fr(2-1, 8*(2+1)) == Fr(1,24),
        "dimensionless: the ambiguity survives removal of BOTH the window scale L and the "
        "total stress M_0")

print(); print("="*78); print("C4  optimal normalised asymmetry"); print("="*78)
print("""   F(p) = (a-b) p(1-p) / (4[b + (a-b)p]).  Setting F'(p) = 0 and writing d = a-b:
     (1-2p)(b+dp) - (p-p^2) d = 0  =>  b - 2bp - d p^2 = 0  =>  d p^2 + 2bp - b = 0 ,
   whose positive root is p* = (sqrt(ab) - b)/(a - b) = sqrt(b) / (sqrt a + sqrt b).
   At p*, with s = sqrt a and t = sqrt b:  b + d p* = t^2 + (s^2-t^2) t/(s+t) = s t,
   i.e. the MEAN STRESS M_0/L equals the GEOMETRIC MEAN sqrt(ab).  And
     p*(1-p*) = st/(s+t)^2 ,  so  F(p*) = d st / (4 (s+t)^2 st) = (s-t)/(4(s+t)).""")
bad = 0; rows = []
for (a,b) in ((2,1),(3,1),(4,1),(9,4),(5,2)):
    sa, sb = math.sqrt(a), math.sqrt(b)
    pstar = sb/(sa+sb)
    F = lambda p: (a-b)*p*(1-p)/(4*(b+(a-b)*p))
    best = max((F(k/200000.0), k/200000.0) for k in range(0, 200001))
    want = (sa-sb)/(4*(sa+sb))
    rows.append((a,b,pstar,best[1],F(pstar),best[0],want))
    if abs(best[1]-pstar) > 1e-4 or abs(F(pstar)-want) > 1e-12 or abs(best[0]-want) > 1e-10:
        bad += 1
print(f"   {'a':>3} {'b':>3} {'p* formula':>12} {'p* grid':>10} {'F(p*)':>12} {'(sa-sb)/4(sa+sb)':>18}")
for a,b,ps,pg,Fp,Fg,w in rows: print(f"   {a:>3} {b:>3} {ps:>12.8f} {pg:>10.5f} {Fp:>12.8f} {w:>18.8f}")
V.check("C4  CONFIRMED: p* = sqrt(b)/(sqrt a + sqrt b) maximises F, with maximum "
        "F(p*) = (sqrt a - sqrt b) / (4(sqrt a + sqrt b))",
        bad == 0, "verified against a 200001-point grid search at five (a,b) pairs")
bad = 0
for (a,b) in ((2,1),(3,1),(9,4),(5,2)):
    sa, sb = math.sqrt(a), math.sqrt(b)
    pstar = sb/(sa+sb)
    if abs((b + (a-b)*pstar) - math.sqrt(a*b)) > 1e-12: bad += 1
V.check("C4b  AT THE OPTIMUM THE MEAN STRESS IS THE GEOMETRIC MEAN: M_0/L = b + (a-b)p* = "
        "sqrt(ab) exactly. The worst normalised ambiguity occurs precisely when the source "
        "sits at the geometric mean of its own amplitude bounds", bad == 0,
        "a direct link to the author's geometric-mean and asymmetry framework")
V.check("C4c  SCOPE: F(p*) maximises over FIXED-MASS classes indexed by p. It is NOT a "
        "modulus over the union of those classes, in which observationally equivalent "
        "sources could have different total masses", True,
        "the union class is not treated here, and no modulus is claimed for it")

ok = V.report("C  sharp normalised continuous-profile ambiguity")
raise SystemExit(0 if ok else 1)
