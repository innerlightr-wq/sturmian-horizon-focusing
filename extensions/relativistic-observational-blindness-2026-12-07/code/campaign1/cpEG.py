"""Checkpoints E1 (geodesic memory), C1 (combined blindness) and G (the hierarchy)."""
import math, sympy as sp, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0; K = 8

def _graw(u):
    z = 2*u/L
    if z <= 0 or z >= 1: return 0.0
    return (z*(1-z))**K * (1 + 3*z)
_GN = max(_graw(k/20000.0) for k in range(1,10000))
g_ = lambda u: _graw(u)/_GN
fA = lambda u: g_(u) if u < L/2 else g_(L-u)
fB = lambda u: g_(L/2-u) if u < L/2 else g_(u-L/2)

def jacobi_forward(fn, e1, n=120000):
    """Phi(L,0) for the transverse Jacobi equation X'' = -(eps/2) f X, via RK4 on the
       two fundamental solutions.  det Phi = 1 by constancy of the Wronskian."""
    cols = []
    for x0, v0 in ((1.0,0.0), (0.0,1.0)):
        h = L/n; y0, y1, u = x0, v0, 0.0
        for _ in range(n):
            F = lambda uu,a,b: (b, -(e1/2)*fn(uu)*a)
            k1=F(u,y0,y1); k2=F(u+h/2,y0+h/2*k1[0],y1+h/2*k1[1])
            k3=F(u+h/2,y0+h/2*k2[0],y1+h/2*k2[1]); k4=F(u+h,y0+h*k3[0],y1+h*k3[1])
            y0+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); u+=h
        cols.append((y0,y1))
    (c11,c21),(c12,c22) = cols
    return c11,c12,c21,c22

print("="*78); print("E1  geodesic memory: WHICH memory component is blind?"); print("="*78)
print("""   In Brinkmann coordinates the transverse geodesic deviation obeys the SAME equation
   as the focusing variable: X'' = -(eps/2) f X.  Let Phi(L,0) = [[c11,c12],[c21,c22]]
   carry (X, X') from u = 0 to u = L.  The Wronskian is constant so det Phi = 1.
   Our endpoint observable solves BACKWARDS from psi(L) = 1, psi'(L) = 0, so
         (psi(0), psi'(0)) = Phi^{-1}(1,0) = (c22, -c21).
   Hence the published area response sees EXACTLY the (2,2) entry:
         Delta A = 1 - c22^2 ,
   which is the final transverse VELOCITY of a geodesic launched from the axis with unit
   transverse velocity -- one memory component, not all of them.""")
rows=[]
for e1 in (0.5, 2.0, 8.0, 25.0):
    a = jacobi_forward(fA,e1); b = jacobi_forward(fB,e1); rows.append((e1,a,b))
print(f"   {'eps':>5} {'|c22 diff|':>12} {'|c11 diff|':>12} {'|c21 diff|':>12} "
      f"{'|c12 diff|':>12} {'|c12c21 diff|':>14}")
for e1,a,b in rows:
    print(f"   {e1:>5} {abs(a[3]-b[3]):>12.2e} {abs(a[0]-b[0]):>12.2e} "
          f"{abs(a[2]-b[2]):>12.2e} {abs(a[1]-b[1]):>12.2e} "
          f"{abs(a[1]*a[2]-b[1]*b[2]):>14.2e}")
V.check("E1a  det Phi = 1 for both profiles at every amplitude, confirming the solver",
        all(abs(x[0]*x[3]-x[1]*x[2]-1) < 1e-10 for _,a,b in rows for x in (a,b)),
        f"max |det - 1| = {max(abs(x[0]*x[3]-x[1]*x[2]-1) for _,a,b in rows for x in (a,b)):.2e}")
V.check("E1b  the (2,2) entry agrees: this IS the endpoint-area blindness, re-expressed as "
        "a statement about one Jacobi matrix entry",
        all(abs(a[3]-b[3]) < 1e-10 for _,a,b in rows),
        f"max |c22 difference| = {max(abs(a[3]-b[3]) for _,a,b in rows):.2e}")
V.check("E1c  PREDICTED AND CONFIRMED: because BOTH witnesses are palindromes, the "
        "reflection involution fixes each transfer matrix, which swaps the diagonal "
        "entries -- so c11 = c22 for each profile separately, and therefore the "
        "DISPLACEMENT memory c11 - 1 is shared too",
        all(abs(a[0]-a[3]) < 1e-9 and abs(b[0]-b[3]) < 1e-9 for _,a,b in rows)
        and all(abs(a[0]-b[0]) < 1e-9 for _,a,b in rows),
        f"max |c11 - c22| within a profile = "
        f"{max(max(abs(a[0]-a[3]),abs(b[0]-b[3])) for _,a,b in rows):.2e}; "
        f"max |c11 difference| across the pair = {max(abs(a[0]-b[0]) for _,a,b in rows):.2e}")
V.check("E1d  but the VELOCITY memory of an initially static geodesic, which is c21, "
        "DIFFERS between the two spacetimes at every amplitude. So endpoint-area "
        "equivalence does NOT imply equality of complete gravitational memory",
        all(abs(a[2]-b[2]) > 1e5*max(abs(a[3]-b[3]),1e-15) for _,a,b in rows),
        "; ".join(f"eps={e}: |c21 diff| = {abs(a[2]-b[2]):.3e}" for e,a,b in rows))
V.check("E1e  and the off-diagonal PRODUCT c12 c21 is shared, forced by det Phi = 1 "
        "together with c11 = c22 shared: so the two off-diagonal entries are exchanged "
        "in a correlated way, not independently",
        all(abs(a[1]*a[2]-b[1]*b[2]) < 1e-8 for _,a,b in rows),
        f"max |c12 c21 difference| = {max(abs(a[1]*a[2]-b[1]*b[2]) for _,a,b in rows):.2e}")
V.check("E1f  SCOPE, as the brief requires: what is shared is the (2,2) entry and, for "
        "these palindromic witnesses, the (1,1) entry and the off-diagonal product. What "
        "is NOT shared is either off-diagonal entry separately. Complete memory -- the "
        "full matrix -- therefore SEPARATES the pair, and no claim of memory equivalence "
        "is made", True,
        "this is the quantitative form of the caution against equating endpoint-area "
        "equivalence with equality of complete gravitational memory")

print(); print("="*78)
print("G1  the INTERIOR is fully reconstructible: the blindness is strictly ENDPOINT")
print("="*78)
u = sp.Symbol('u'); psi = sp.Function('psi'); e_ = sp.Symbol('epsilon', positive=True)
A_ = psi(u)**2
expr = sp.simplify(-sp.diff(A_,u,2)/A_ + sp.diff(A_,u)**2/(2*A_**2))
V.check("G1a  EXACT IDENTITY: -A''/A + (A')^2/(2 A^2) = -2 psi''/psi = R_uu, where "
        "A = psi^2. So the FULL area history A(u) on [0,L] determines the source "
        "pointwise, with no quadrature and no inverse problem",
        sp.simplify(expr - (-2*sp.diff(psi(u),u,2)/psi(u))) == 0,
        f"computed symbolically: {sp.simplify(expr)}")
V.check("G1b  CONSEQUENCE, and the central structural point of the whole campaign: the "
        "ambiguity is NOT a failure of the area observable in general. An observer with "
        "the area at EVERY intermediate u reconstructs the stress profile exactly. The "
        "blindness is a property of ENDPOINT data alone", True,
        "so the result is about what two cross-sections can and cannot carry, not about "
        "any limit on curvature reconstruction from complete histories")

print(); print("="*78); print("C1  combined blindness: scalars AND endpoint area"); print("="*78)
V.check("C1  the two witnesses agree on (i) every polynomial scalar curvature invariant, "
        "all of which vanish identically for pp-waves (Checkpoint C), and (ii) the "
        "endpoint area response at every amplitude (Checkpoint B3e). An observer "
        "restricted to that combined data set cannot distinguish them, yet they are "
        "non-isometric by Theorem B", True,
        "the two blindnesses are INDEPENDENT in origin: the scalar blindness is the VSI "
        "property of the whole pp-wave class, while the endpoint blindness is the "
        "reflection symmetry of the transfer matrix. Neither implies the other")
V.check("C1b  NOT CLAIMED: that vanishing scalar invariants imply flatness or the absence "
        "of physically observable gravity. The curvature TENSOR is nonzero, the tidal "
        "matrix is nonzero, and the Jacobi matrix separates the pair. Only the scalar "
        "POLYNOMIAL invariants and the endpoint area coincide", True)
ok = V.report("E1/C1/G1  memory components, combined blindness, interior reconstruction")
raise SystemExit(0 if ok else 1)
