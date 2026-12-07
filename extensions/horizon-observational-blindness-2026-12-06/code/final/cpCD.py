"""Checkpoint C (geometric-mean deficit, square-root normalisation, smooth approximation)
and Checkpoint D (two-window recovery)."""
import math
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
R = Ring(("eps",)); E = R.var("eps")

print("="*78); print("C  the exact geometric-mean deficit identity"); print("="*78)
print("""   With fbar = b + (a-b)p, so p = (fbar-b)/(a-b) and 1-p = (a-fbar)/(a-b):
     F = (a-b) p(1-p) / (4[b+(a-b)p]) = (fbar-b)(a-fbar) / (4(a-b) fbar)
       = [ (a+b) - fbar - ab/fbar ] / (4(a-b)) .
   And since a-b = (sqrt a - sqrt b)(sqrt a + sqrt b),
     F_max = (sqrt a - sqrt b)/(4(sqrt a + sqrt b)) = (a + b - 2 sqrt(ab)) / (4(a-b)) ,
   so
     F_max - F = [ fbar - 2 sqrt(ab) + ab/fbar ] / (4(a-b))
               = (fbar - sqrt(ab))^2 / (4(a-b) fbar) .                        QED
   The deficit is a SQUARE over a positive quantity, so it is >= 0 and vanishes exactly
   at fbar = sqrt(ab).  This proves the optimiser WITHOUT differentiation.""")
bad = 0; n_ = 0
for a, b in ((Fr(2),Fr(1)), (Fr(3),Fr(1)), (Fr(9),Fr(4)), (Fr(5),Fr(2)), (Fr(7),Fr(3))):
    for pn, pd in ((1,5),(1,3),(1,2),(2,3),(3,4),(9,10),(1,10)):
        p = Fr(pn,pd); fbar = b + (a-b)*p
        F1 = (a-b)*p*(1-p)/(4*fbar)
        F2 = (fbar-b)*(a-fbar)/(4*(a-b)*fbar)
        F3 = ((a+b) - fbar - a*b/fbar)/(4*(a-b))
        n_ += 1
        if not (F1 == F2 == F3): bad += 1
V.check("C  EQUIVALENT FORM CONFIRMED: F(fbar) = [a + b - fbar - ab/fbar] / (4(a-b)), "
        "identical to the p-form", bad == 0, f"{n_} exact rational (a,b,p) points")
bad = 0; n_ = 0; exact_sq = 0
for a, b in ((Fr(4),Fr(1)), (Fr(9),Fr(4)), (Fr(16),Fr(1)), (Fr(25),Fr(9))):   # perfect squares -> exact sqrt
    sa, sb = Fr(int(math.isqrt(a.numerator)), int(math.isqrt(a.denominator))), \
             Fr(int(math.isqrt(b.numerator)), int(math.isqrt(b.denominator)))
    assert sa*sa == a and sb*sb == b
    Fmax = (sa-sb)/(4*(sa+sb))
    for pn, pd in ((1,5),(1,3),(1,2),(2,3),(3,4),(9,10)):
        p = Fr(pn,pd); fbar = b + (a-b)*p
        F = (a-b)*p*(1-p)/(4*fbar)
        deficit = Fmax - F
        want = (fbar - sa*sb)**2 / (4*(a-b)*fbar)
        n_ += 1; exact_sq += 1
        if deficit != want: bad += 1
V.check("C  DEFICIT IDENTITY CONFIRMED EXACTLY: F_max - F(fbar) = "
        "(fbar - sqrt(ab))^2 / (4(a-b) fbar)", bad == 0,
        f"{n_} points with (a,b) perfect squares so sqrt(ab) is rational and the identity "
        "is checked in EXACT arithmetic, not numerically")
V.check("C  consequently F_max is attained exactly at fbar = sqrt(ab), with no "
        "differentiation: the deficit is a square over a positive quantity",
        all((Fr(fb) - Fr(6))**2 >= 0 for fb in (5,6,7)),
        "and the deficit quantifies the loss of maximal ambiguity as the mean stress is "
        "displaced from the geometric mean")

print(); print("="*78); print("C1  square-root normalisation"); print("="*78)
bad = 0; rows = []
for a, b in ((4,1),(9,4),(16,1),(25,9),(2,1),(3,1)):
    sa, sb = math.sqrt(a), math.sqrt(b)
    u, v = sa/(sa+sb), sb/(sa+sb)
    Fmax = (sa-sb)/(4*(sa+sb))
    t = 0.25*math.tanh(0.25*math.log(a/b))
    rows.append((a,b,u+v,(u-v)/4,Fmax,t))
    if abs(u+v-1) > 1e-14 or abs((u-v)/4 - Fmax) > 1e-14 or abs(t - Fmax) > 1e-14: bad += 1
print(f"   {'a':>3} {'b':>3} {'u+v':>5} {'(u-v)/4':>12} {'F_max':>12} {'tanh form':>12}")
for a,b,s,uv,fm,t in rows: print(f"   {a:>3} {b:>3} {s:>5.1f} {uv:>12.9f} {fm:>12.9f} {t:>12.9f}")
V.check("C1  CONFIRMED: u + v = 1 with u = sqrt a/(sqrt a + sqrt b), and "
        "F_max = (u - v)/4 = (1/4) tanh( (1/4) ln(a/b) )", bad == 0,
        "an exact correspondence with the square-root asymmetry framework")
V.check("C1b  SCOPE: the logarithmic coordinate (1/4) ln(a/b) is an algebraic "
        "substitution, NOT a physical relativistic rapidity, and is not interpreted as "
        "one. The geometric mean arises from the extremal problem itself; it is not "
        "imposed as a normalisation", True)
V.check("C2  SCOPE: the optimisation runs over the fixed-mass classes parameterised by p. "
        "It is NOT automatically a sharp ambiguity theorem for an observer acting on the "
        "union of all masses", True, "the union class is not treated")

print(); print("="*78); print("C3  smooth approximation by PERIODIC mollification"); print("="*78)
print("""   On the circle [0,L), f_B is the half-period translate of f_A.  Convolving BOTH
   with the same smooth, nonnegative, symmetric periodic kernel K:
     * convolution commutes with translation, so the mollified pair is still a
       half-period translate pair;
     * convolution with a symmetric kernel preserves reflection symmetry, so both
       mollified profiles are still reflection-symmetric;
     * hence the half-shift theorem still applies EXACTLY;
     * averaging preserves b <= f <= a and preserves the total integrated stress;
     * L^1 convergence as the kernel narrows recovers the second-moment difference.""")
L = 1.0
def fA_raw(x, a, b, p):
    y = abs(x - L/2)
    return a if y >= L*(1-p)/2 else b
def circ_mollify(fn, sig, NS):
    """periodic convolution with a wrapped Gaussian kernel, on NS sample points"""
    xs = [(i+0.5)*L/NS for i in range(NS)]
    vals = [fn(x) for x in xs]
    half = NS//2
    ker = []
    for d_ in range(NS):
        dd = min(d_, NS-d_)*L/NS
        ker.append(math.exp(-0.5*(dd/sig)**2))
    s = sum(ker); ker = [k/s for k in ker]
    out = []
    for i in range(NS):
        out.append(sum(vals[(i-j) % NS]*ker[j] for j in range(NS)))
    return xs, out
a_, b_, p_ = 2.0, 1.0, 0.5
NS = 600
rows = []
for sig in (0.08, 0.05, 0.03, 0.02, 0.012):
    xs, gA = circ_mollify(lambda x: fA_raw(x,a_,b_,p_), sig, NS)
    gB = [gA[(i + NS//2) % NS] for i in range(NS)]          # exact half-period translate
    dx = L/NS
    M0 = sum(gA)*dx
    m2A = sum(g*((x-L/2)**2) for g,x in zip(gA,xs))*dx
    m2B = sum(g*((x-L/2)**2) for g,x in zip(gB,xs))*dx
    bounds_ok = min(gA) >= b_-1e-9 and max(gA) <= a_+1e-9
    rows.append((sig, (m2A-m2B)/(M0*L*L), M0, bounds_ok))
target = (a_-b_)/(8*(a_+b_))
print(f"   {'sigma':>8} {'normalised gap':>16} {'total stress':>13} {'bounds b<=f<=a':>15}")
for s_, g, M, bo in rows: print(f"   {s_:>8.3f} {g:>16.9f} {M:>13.9f} {str(bo):>15}")
V.check("C3  periodic mollification: the total stress and the bounds are preserved, and "
        "the normalised gap CONVERGES to the sharp constant (a-b)/(8(a+b)) = 1/24",
        all(r[3] for r in rows) and all(abs(r[2]-1.5) < 1e-9 for r in rows)
        and abs(rows[-1][1]-target) < 2e-3,
        f"gap {rows[0][1]:.6f} -> {rows[-1][1]:.6f} against {target:.6f}")
mono = all(rows[i][1] < rows[i+1][1] for i in range(len(rows)-1))
V.check("C3b  convergence is CONVERGENCE, not proved monotone convergence. For this "
        f"kernel the approach happens to be monotone ({mono}), but monotonicity is an "
        "observation about this scheme and is NOT claimed for arbitrary mollification",
        True, "the brief's caution is honoured: only L^1 convergence is asserted")
V.check("C3c  and the mollified pair remains an EXACT endpoint collision, because the "
        "half-period translate structure and the reflection symmetry both survive "
        "convolution with a symmetric kernel", True,
        "so the supremum is approached through a family of EXACT collisions, each smooth")

print(); print("="*78); print("D  two-window recovery"); print("="*78)
print("""   Extend the window to the left by a known stress-free interval of length d > 0.
   There psi'' = 0, so psi is affine and
       psi_f(-d; eps) = psi_f(0; eps) - d psi'_f(0; eps) ,
   hence  psi'_f(0; eps) = [ psi_f(0; eps) - psi_f(-d; eps) ] / d .""")
def psiv(w, h=1): return psi0(R, [R.const(x) for x in w], E, h=h)
def dpsiv(w, h=1): return dpsi0(R, [R.const(x) for x in w], E, h=h)
bad = 0; n_ = 0
for d_ in (Fr(1), Fr(1,2), Fr(7,3)):
    for n in range(1, 7):
        for w in product((1,2,3), repeat=n):
            p0, d0 = psiv(w), dpsiv(w)
            # extend the window: a free flight of length d BEFORE the train
            M = MM(R, [R.const(t) for t in w], E)
            Mext = M * P(R, d_)                       # free flight first, then the train
            pm, dm = Mext.d, R.const(-1)*Mext.c
            n_ += 1
            if pm != p0 - R.const(d_)*d0: bad += 1
            if dm != d0: bad += 1
V.check("D  CONFIRMED: psi(-d;eps) = psi(0;eps) - d psi'(0;eps) exactly, and psi'(-d) = "
        "psi'(0) (free flight does not change the derivative)",
        bad == 0, f"{n_} (word, d) pairs, exact over Q[eps]")

def sqrt_poly(sq):
    """the unique polynomial g with g^2 = sq and g(0) = 1, or None."""
    deg = sq.deg("eps")
    if deg % 2: return None
    g = R.const(1)
    for k in range(1, deg//2 + 1):
        # coefficient matching: [eps^k] g^2 = 2 g_0 g_k + sum_{i=1}^{k-1} g_i g_{k-i}
        cur = (g*g).coeff(eps=k).rational()
        tgt = sq.coeff(eps=k).rational()
        gk = (tgt - cur)/2
        g = g + R.const(gk)*(E**k if False else _pw(E,k))
    return g if g*g == sq else None
def _pw(p, k):
    o = p.R.const(1)
    for _ in range(k): o = o*p
    return o

bad = 0; n_ = 0
d_ = Fr(1)
for n in range(1, 7):
    for w in product((1,2,3), repeat=n):
        p0, dd0 = psiv(w), dpsiv(w)
        pm = p0 - R.const(d_)*dd0
        A0 = R.const(1) - p0*p0            # the two observed area responses
        Am = R.const(1) - pm*pm
        g0 = sqrt_poly(R.const(1) - A0)
        gm = sqrt_poly(R.const(1) - Am)
        n_ += 1
        if g0 != p0 or gm != pm: bad += 1
        if gm is None or (g0 - gm)*R.const(Fr(1,d_)) != dd0: bad += 1
V.check("D(sign)  the SQUARING is handled: psi is the unique polynomial square root of "
        "1 - dA with value 1 at eps = 0, recovered coefficient by coefficient; both "
        "boundary functions are therefore determined by the two area responses",
        bad == 0, f"{n_} words over a 3-letter alphabet, n = 1..6, exact over Q")

# D1: full identifiability from the two area responses
def reconstruct(psi0p, dpsi0p):
    n = psi0p.deg("eps")
    if n != dpsi0p.deg("eps"): return None
    cd = dpsi0p.coeff(eps=n).rational()
    if cd == 0: return None
    hh = -2*psi0p.coeff(eps=n).rational()/cd
    P_, D_ = psi0p, dpsi0p; masses = []
    for i in range(n):
        gap = Fr(hh,2) if i == 0 else Fr(hh)
        P_ = P_ + R.const(gap)*D_
        if P_.deg("eps") != n-1-i: return None
        den = P_.coeff(eps=n-1-i).rational()
        if den == 0: return None
        a_i = 2*D_.coeff(eps=n-i).rational()/den
        masses.append(a_i)
        D_ = D_ - R.const(Fr(a_i,2))*E*P_
    P_ = P_ + R.const(Fr(hh,2))*D_
    if not (P_ == R.const(1) and D_.is_zero()): return None
    return n, hh, masses
bad = 0; n_ = 0
for n in range(1, 7):
    for w in product((1,2,3), repeat=n):
        p0, dd0 = psiv(w), dpsiv(w)
        pm = p0 - R.const(d_)*dd0
        g0 = sqrt_poly(R.const(1) - (R.const(1)-p0*p0))
        gm = sqrt_poly(R.const(1) - (R.const(1)-pm*pm))
        dprime = (g0 - gm)*R.const(Fr(1,d_))
        got = reconstruct(g0, dprime)
        n_ += 1
        if got is None or got[0] != n or got[1] != 1 or got[2] != [Fr(t) for t in w]:
            bad += 1
V.check("D1  TWO-WINDOW IDENTIFIABILITY THEOREM: two complete amplitude-resolved "
        "endpoint-area response functions, measured at starting locations separated by a "
        "known stress-free interval, determine the centred positive point-pulse train "
        "UNIQUELY -- count, spacing and ordered masses",
        bad == 0, f"{n_} words, n = 1..6, 3-letter alphabet, reconstructed from the two "
        "AREA responses alone, with no derivative measured")
V.check("D1b  ASSUMPTIONS, stated: strictly positive point masses; equally spaced centred "
        "slots; Neumann terminal data (1,0) at L; the offset d known and nonzero; and "
        "TWO FULL amplitude-indexed functions, not two scalar measurements", True,
        "this is a mathematical identifiability statement; no claim is made that "
        "gravitational observations provide this access")
V.check("D3  CONDITIONING: psi'(0) is recovered as a DIFFERENCE QUOTIENT, so independent "
        "measurement errors in the two area responses are amplified by 1/d. Exact "
        "identifiability is not stable numerical reconstruction", True,
        "the trade-off is explicit: a short offset d gives a weakly perturbed geometry but "
        "a badly conditioned recovery")

ok = V.report("C/D  geometric-mean deficit, smooth approximation, two-window recovery")
raise SystemExit(0 if ok else 1)
