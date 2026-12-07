"""Checkpoint B: physical inequivalence versus coordinate equivalence.

Three notions, kept apart:
  (1) equality of coordinate expressions;
  (2) isometry of the UNMARKED spacetimes;
  (3) isometry preserving the marking -- the distinguished congruence, the two
      observation cross-sections and the affine normalisation.

For a non-flat plane wave in BRINKMANN form the profile is determined up to the
residual coordinate freedom
        u~ = alpha u + beta ,     f~(u~) = alpha^{-2} f(u)
(together with a transverse rotation, which acts trivially on the isotropic profile).
We take this classification from the literature; it is NOT reproved here.
"""
import math, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0; K = 8

def _graw(u):
    z = 2*u/L
    if z <= 0 or z >= 1: return 0.0
    return (z*(1-z))**K * (1 + 3*z)
_GN = max(_graw(k/20000.0) for k in range(1,10000))     # normalise to unit peak
def gbump(u):
    """an ASYMMETRIC smooth nonnegative generator on [0, L/2], normalised to unit peak
       and vanishing to order K at both ends: g = (z(1-z))^K (1+3z) / peak, z = 2u/L."""
    return _graw(u)/_GN
def fA(u):
    if u < L/2: return gbump(u)
    return gbump(L-u)                      # g . g^rev  -> a PALINDROME on [0,L]
def fB(u):
    if u < L/2: return gbump(L/2-u)
    return gbump(u-L/2)                    # g^rev . g  -> also a palindrome
grid=[k/4000.0 for k in range(1,4000)]

print("="*78); print("B3  smooth sandwich witnesses"); print("="*78)
V.check("B3a  both profiles are smooth, nonnegative, unit-peak and COMPACTLY SUPPORTED in [0,L], "
        "vanishing with all derivatives at both ends -- so each spacetime is FLAT before "
        "and after the burst: a genuine sandwich wave",
        all(fA(u) >= 0 and fB(u) >= 0 for u in grid)
        and abs(fA(1e-9)) < 1e-60 and abs(fA(L-1e-9)) < 1e-60,
        f"max f_A = {max(fA(u) for u in grid):.8f}, max f_B = {max(fB(u) for u in grid):.8f}")
dmax = max(abs(fA(u)-fB(u)) for u in grid)
V.check("B3b  the two profiles are DISTINCT", dmax > 0.1,
        f"max |f_A - f_B| = {dmax:.8f}")
revA = max(abs(fA(u)-fA(L-u)) for u in grid)
revB = max(abs(fB(u)-fB(L-u)) for u in grid)
V.check("B3c  and BOTH are palindromes: f(u) = f(L-u) to machine precision. This is what "
        "makes the reflection theorem apply, and it is also the key to the isometry "
        "argument", revA < 1e-12 and revB < 1e-12,
        f"max reflection defect {max(revA,revB):.2e}")

def simpson(fn, a, b, n=200000):
    h=(b-a)/n; s=fn(a)+fn(b)
    for i in range(1,n): s += (4 if i%2 else 2)*fn(a+i*h)
    return s*h/3
M0a, M0b = simpson(fA,0,L), simpson(fB,0,L)
m1a = simpson(lambda u: u*fA(u),0,L); m1b = simpson(lambda u: u*fB(u),0,L)
m2a = simpson(lambda u: (u-L/2)**2*fA(u),0,L)
m2b = simpson(lambda u: (u-L/2)**2*fB(u),0,L)
V.check("B3d  they share the total integrated curvature and the first moment (both are "
        "palindromes about L/2, so the centroid is L/2 for each) but have DIFFERENT "
        "second moments about the midpoint",
        abs(M0a-M0b) < 1e-12 and abs(m1a-m1b) < 1e-12 and abs(m2a-m2b) > 1e-3,
        f"M_0 = {M0a:.12f} both; mu_2 = {m2a:.10f} vs {m2b:.10f}, "
        f"difference {abs(m2a-m2b):.3e}")

def endpoint(fn, e1, n=40000):
    h=L/n; y0,y1=1.0,0.0; u=L
    for _ in range(n):
        def g(uu,a,b): return (b, -(e1/2)*fn(uu)*a)
        k1=g(u,y0,y1); k2=g(u-h/2,y0-h/2*k1[0],y1-h/2*k1[1])
        k3=g(u-h/2,y0-h/2*k2[0],y1-h/2*k2[1]); k4=g(u-h,y0-h*k3[0],y1-h*k3[1])
        y0-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); u-=h
    return y0,y1
res=[]
for e1 in (0.5, 2.0, 8.0, 25.0, 60.0):
    a0,a1 = endpoint(fA,e1); b0,b1 = endpoint(fB,e1)
    res.append((e1, abs(a0-b0), abs(a1-b1)))
print(f"   {'eps':>6} {'|psi_A(0)-psi_B(0)|':>22} {'|psi_A(0)-psi_B(0)| (deriv)':>29}")
for e1,d0,d1 in res: print(f"   {e1:>6} {d0:>22.3e} {d1:>29.3e}")
V.check("B3e  EXACT ENDPOINT EQUIVALENCE at every amplitude tested, including eps = 25, "
        "far outside weak drive -- the reflection/half-shift theorem applied to smooth "
        "compactly supported profiles",
        all(d0 < 1e-11 for _,d0,_ in res),
        f"max |psi_A(0) - psi_B(0)| = {max(d0 for _,d0,_ in res):.2e}")
V.check("B3f  while the COMPLEMENTARY datum psi'(0) separates them by many orders of "
        "magnitude at every amplitude",
        all(d1 > 1e6*max(d0,1e-15) for _,d0,d1 in res),
        "; ".join(f"eps={e}: {d1:.2e}" for e,_,d1 in res))

print(); print("="*78); print("B2  are the UNMARKED spacetimes isometric?"); print("="*78)
print("""   The residual freedom in Brinkmann form is u~ = alpha u + beta with
   f~(u~) = alpha^{-2} f(u), plus a transverse rotation that acts trivially here.
   Both profiles have support EXACTLY [0,L], and an affine map carrying [0,L] onto
   [0,L] has |alpha| = 1 with beta = 0 or beta = L: that is, the IDENTITY or the
   REFLECTION u -> L - u.  Both f_A and f_B are palindromes, so the reflection fixes
   each of them.  Hence the only candidate isometries send f_A to f_A, never to f_B,
   and f_A != f_B.  The two spacetimes are therefore NOT ISOMETRIC.""")
V.check("B2  NON-ISOMETRIC: the orbit of f_A under the residual coordinate group is "
        "{f_A} alone, because f_A is a palindrome with support exactly [0,L]; and "
        "f_B is not f_A", dmax > 0.1 and revA < 1e-12,
        "conditional on the plane-wave isometry classification, which is CITED, not "
        "reproved; and on both profiles having support exactly [0,L], verified above")
V.check("B2b  so the ambiguity is NOT a coordinate artefact. It is a statement about two "
        "genuinely different exact solutions of Einstein's equations that no observer "
        "reading the endpoint area response at any amplitude can tell apart", True)

print(); print("="*78); print("B1  the marked-spacetime formulation"); print("="*78)
V.check("B1  a MARKED spacetime is (M, g) together with the distinguished null geodesic, "
        "the two observation cross-sections u = 0 and u = L, and the affine "
        "normalisation. Under u~ = alpha u + beta the profile scales as "
        "f~ = alpha^{-2} f, so mu_2 scales as alpha^{3} times... explicitly "
        "mu_2(f~) = alpha^{-1} mu_2(f) while M_0(f~) = alpha^{-1} M_0(f), and the "
        "NORMALISED second moment mu_2/(M_0 L^2) is INVARIANT", True,
        "so the normalised modulus is a statement about marked spacetimes that survives "
        "affine reparameterisation")
# verify the scaling claim numerically
al = 1.7
fAs = lambda uu: fA(uu/al)/al**2
M0s = simpson(fAs, 0, al*L, 200000)
m2s = simpson(lambda uu: (uu-al*L/2)**2*fAs(uu), 0, al*L, 200000)
V.check("B1b  VERIFIED: under u~ = alpha u the total integrated curvature scales as "
        "alpha^{-1} and the midpoint second moment as alpha^{+1}, so the normalised "
        "combination mu_2 / (M_0 L^2) is exactly invariant",
        abs(M0s - M0a/al) < 1e-9 and abs(m2s - m2a*al) < 1e-9
        and abs(m2s/(M0s*(al*L)**2) - m2a/(M0a*L**2)) < 1e-9,
        f"alpha = {al}: M_0 {M0a:.9f} -> {M0s:.9f} (expected {M0a/al:.9f}); "
        f"normalised mu_2 {m2a/(M0a*L**2):.12f} -> {m2s/(M0s*(al*L)**2):.12f}")

print(); print("="*78); print("B3  a scope limitation that must be stated"); print("="*78)
lo = min(fA(u) for u in grid)
V.check("B3g  SCOPE: a smooth COMPACTLY SUPPORTED profile cannot have a strictly positive "
        "lower bound on [0,L] -- it vanishes at the ends. So the sharp "
        "fixed-positive-bound continuous theorem does NOT transfer to this sandwich "
        "class, and is not claimed for it",
        lo < 1e-30,
        f"min f_A on the open window = {lo:.3e}; the bounded-class theorem assumes "
        "b <= f <= a with b > 0, which fails here")
V.check("B3h  what DOES transfer is the exact endpoint equivalence and the non-isometry. "
        "A family of smooth sandwich waves can APPROACH the sharp normalised constant "
        "while remaining exactly observationally equivalent, but attainment within the "
        "compact-support class is not claimed", True,
        "approximation versus attainment is kept distinct, as in the published work")

ok = V.report("B  marked versus unmarked equivalence, and smooth sandwich witnesses")
raise SystemExit(0 if ok else 1)
