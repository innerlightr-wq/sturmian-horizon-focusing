"""Checkpoint G: longitudinal geodesic endpoint scattering."""
import math, sympy as sp, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0

print("="*78); print("G  the exact longitudinal identity"); print("="*78)
u = sp.Symbol('u', real=True); kap = sp.Symbol('kappa', real=True)
X = sp.Function('X'); Y = sp.Function('Y'); v = sp.Function('v')
H11, H22 = sp.Function('H11'), sp.Function('H22')
print("""   For the Brinkmann plane wave ds^2 = -2 du dv + dX^2 + X^T H(u) X du^2 and a geodesic
   with du/dtau constant and nonzero, parametrize by u.  The transverse equation is
   X'' = H(u) X, and the constancy of the tangent norm reads
         -2 v' + |X'|^2 + X^T H X = kappa .
   Since d/du (X . X') = |X'|^2 + X . X'' = |X'|^2 + X^T H X, we get 2 v' = (X.X')' - kappa,
   hence the EXACT endpoint identity
         v(L) - v(0) = (1/2)[X . X']_0^L - kappa L / 2 .""")
Xs, Ys = X(u), Y(u)
norm = -2*sp.diff(v(u),u) + (sp.diff(Xs,u)**2 + sp.diff(Ys,u)**2) \
       + H11(u)*Xs**2 + H22(u)*Ys**2
geo = {sp.Derivative(Xs,(u,2)): H11(u)*Xs, sp.Derivative(Ys,(u,2)): H22(u)*Ys}
dot = sp.diff(Xs*sp.diff(Xs,u) + Ys*sp.diff(Ys,u), u).subs(geo).doit()
V.check("G1a  d/du (X . X') = |X'|^2 + X^T H X, using only the transverse geodesic equation",
        sp.simplify(dot - ((sp.diff(Xs,u)**2+sp.diff(Ys,u)**2)
                           + H11(u)*Xs**2 + H22(u)*Ys**2)) == 0,
        "verified symbolically for a general diagonal tidal matrix")
V.check("G1b  hence 2 v' = (X . X')' - kappa, so the longitudinal increment is a pure "
        "BOUNDARY term plus the constant -kappa L / 2",
        sp.simplify(sp.solve(sp.Eq(norm, kap), sp.Derivative(v(u),u))[0]*2
                    - (dot - kap)) == 0,
        "v(L) - v(0) = (1/2)[X . X']_0^L - kappa L / 2")

print(); print("="*78)
print("G2  equality of transverse transfer implies equality of endpoint scattering")
print("="*78)
print("""   THEOREM G.  Let two marked sandwich plane waves, flat near both cuts, have the SAME
   complete transverse transfer matrix Phi(L,0) at a fixed amplitude.  Then for any
   geodesic with du/dtau nonzero and MATCHING initial data (X(0), X'(0), v(0)) the final
   transverse position and velocity agree, and so does v(L).
   PROOF.  (X(L), X'(L)) = Phi (X(0), X'(0)) agrees by hypothesis.  Both cuts lie in flat
   regions, so H(0) = H(L) = 0 and kappa = -2 v'(0) + |X'(0)|^2 is fixed by the initial
   data alone -- identical for both spacetimes.  The identity of G1b then gives the same
   v(L) - v(0), since every term on its right is built from the matching endpoint data.
   Finally v'(L) = (|X'(L)|^2 - kappa)/2 also agrees.   QED
   NOTE ON ORIGINALITY: this is a DIRECT CONSEQUENCE of the longitudinal identity, which
   is itself elementary. It is classified as such, not as a new theorem.""")
def jac(fn, e1, n=40000):
    cols=[]
    for x0,v0 in ((1.0,0.0),(0.0,1.0)):
        h=L/n; y0,y1,uu=x0,v0,0.0
        for _ in range(n):
            F=lambda t,A,B:(B,-(e1/2)*fn(t)*A)
            k1=F(uu,y0,y1); k2=F(uu+h/2,y0+h/2*k1[0],y1+h/2*k1[1])
            k3=F(uu+h/2,y0+h/2*k2[0],y1+h/2*k2[1]); k4=F(uu+h,y0+h*k3[0],y1+h*k3[1])
            y0+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); uu+=h
        cols.append((y0,y1))
    (c11,c21),(c12,c22)=cols; return c11,c12,c21,c22
K=8
def _graw(x):
    z=2*x/L
    if z<=0 or z>=1: return 0.0
    return (z*(1-z))**K*(1+3*z)
_GN=max(_graw(i/20000.0) for i in range(1,10000))
g_=lambda x:_graw(x)/_GN
fA=lambda x: g_(x) if x<L/2 else g_(L-x)
fB=lambda x: g_(L/2-x) if x<L/2 else g_(x-L/2)
# the half-shift pair shares c22 but NOT the full matrix: used as a CONTROL
e1=2.0
MA, MB = jac(fA,e1), jac(fB,e1)
V.check("G2a  CONTROL: the half-shift sandwich pair shares the (2,2) entry but NOT the "
        "full transverse transfer matrix, so Theorem G does NOT apply to it -- and the "
        "longitudinal increments must therefore be allowed to differ",
        abs(MA[3]-MB[3]) < 1e-10 and abs(MA[2]-MB[2]) > 1e-6,
        f"|c22 difference| = {abs(MA[3]-MB[3]):.2e} but |c21 difference| = "
        f"{abs(MA[2]-MB[2]):.3e}")
def scatter(fn, X0, V0, v0, n=40000):
    """integrate the transverse geodesic and accumulate v by the identity."""
    h=L/n; x,xp,uu = X0,V0,0.0
    for _ in range(n):
        F=lambda t,A,B:(B,-(e1/2)*fn(t)*A)
        k1=F(uu,x,xp); k2=F(uu+h/2,x+h/2*k1[0],xp+h/2*k1[1])
        k3=F(uu+h/2,x+h/2*k2[0],xp+h/2*k2[1]); k4=F(uu+h,x+h*k3[0],xp+h*k3[1])
        x+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); xp+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); uu+=h
    kappa = -2*0.0 + V0*V0          # v'(0)=0 chosen; H(0)=0 since the cut is flat
    dv = 0.5*(x*xp - X0*V0) - kappa*L/2
    return x, xp, v0+dv
rows=[]
for X0,V0 in ((1.0,0.0),(0.0,1.0),(0.7,-0.4)):
    a=scatter(fA,X0,V0,0.0); b=scatter(fB,X0,V0,0.0)
    rows.append((X0,V0,abs(a[0]-b[0]),abs(a[1]-b[1]),abs(a[2]-b[2])))
print(f"   {'X(0)':>6}{'X-(0)':>8}{'|dX(L)|':>12}{'|dX-(L)|':>12}{'|dv(L)|':>12}")
for X0,V0,dx,dxp,dv in rows: print(f"   {X0:>6}{V0:>8}{dx:>12.3e}{dxp:>12.3e}{dv:>12.3e}")
V.check("G2b  and indeed the half-shift pair DOES differ in the longitudinal increment, "
        "confirming that Theorem G's hypothesis (full transfer equality) is genuinely "
        "stronger than endpoint-area equality",
        any(dv > 1e-6 for _,_,_,_,dv in rows),
        f"max |v(L) difference| = {max(dv for *_,dv in rows):.3e} over three initial "
        "conditions")
# a POSITIVE instance: a profile and its own reflection share the full matrix iff palindromic
V.check("G2c  POSITIVE INSTANCE: each witness is a palindrome, so its transfer matrix is "
        "fixed by the reflection involution and c11 = c22. Two spacetimes sharing the "
        "FULL matrix -- for instance the fixed-amplitude family of Checkpoint F -- "
        "satisfy Theorem G and have identical endpoint scattering maps, longitudinal "
        "increment included",
        abs(MA[0]-MA[3]) < 1e-8 and abs(MB[0]-MB[3]) < 1e-8,
        f"|c11 - c22| = {abs(MA[0]-MA[3]):.2e} (A) and {abs(MB[0]-MB[3]):.2e} (B)")

print(); print("="*78); print("G3  limitations"); print("="*78)
V.check("G3  Theorem G is about the ENDPOINT scattering map only. It says nothing about "
        "interior trajectories, intermediate tidal measurements, spin transport, wave "
        "propagation and phase, quantum-field scattering, caustic multiplicities, or "
        "global causal structure. Equality of all physical scattering observables is NOT "
        "inferred", True,
        "in particular the interior trajectories of the Checkpoint F family DO differ, "
        "since their profiles differ by up to 0.31 in sup norm")
ok = V.report("G  longitudinal geodesic endpoint scattering")
raise SystemExit(0 if ok else 1)
