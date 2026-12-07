"""Checkpoint E: exact gravitational-memory decomposition and the off-diagonal
asymmetry coordinate."""
import math, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L=1.0; K=8
def _graw(x):
    z=2*x/L
    if z<=0 or z>=1: return 0.0
    return (z*(1-z))**K*(1+3*z)
_GN=max(_graw(i/20000.0) for i in range(1,10000))
g_=lambda x:_graw(x)/_GN
fA=lambda x: g_(x) if x<L/2 else g_(L-x)
fB=lambda x: g_(L/2-x) if x<L/2 else g_(x-L/2)
def jac(fn,e1,n=60000):
    cols=[]
    for x0,v0 in ((1.0,0.0),(0.0,1.0)):
        h=L/n; y0,y1,uu=x0,v0,0.0
        for _ in range(n):
            F=lambda t,Aa,Bb:(Bb,-(e1/2)*fn(t)*Aa)
            k1=F(uu,y0,y1); k2=F(uu+h/2,y0+h/2*k1[0],y1+h/2*k1[1])
            k3=F(uu+h/2,y0+h/2*k2[0],y1+h/2*k2[1]); k4=F(uu+h,y0+h*k3[0],y1+h*k3[1])
            y0+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); uu+=h
        cols.append((y0,y1))
    (c11,c21),(c12,c22)=cols; return c11,c12,c21,c22

print("="*78); print("E1  which memory observable is which"); print("="*78)
print("""   Phi(L,0) = [[c11,c12],[c21,c22]] carries (X, X') from u = 0 to u = L, det Phi = 1.
   Solving BACKWARDS from psi(L)=1, psi'(L)=0 gives (psi(0), psi'(0)) = (c22, -c21).
   The correspondence, stated with the definitions actually used in the memory
   literature rather than by analogy:
     c11 - 1   FIXED-CUT DISPLACEMENT for an initially comoving pair: X(0)=X_0, X'(0)=0
               gives X(L) = c11 X_0, so the fractional separation change is c11 - 1.
     c21       RELATIVE VELOCITY acquired by that initially comoving pair:
               X'(L) = c21 X_0.  This is the "velocity memory" of the pp-wave literature.
     c12       RESPONSE TO INITIAL RELATIVE VELOCITY: X(0)=0, X'(0)=V_0 gives
               X(L) = c12 V_0.
     c22       the final velocity of that same pair, X'(L) = c22 V_0 -- and THIS is what
               the published endpoint-area observable sees, via Delta A = 1 - c22^2.
   ASYMPTOTIC displacement and velocity memory, for a SANDWICH wave flat outside [0,L],
   are the u -> infinity limits: the trajectory is affine beyond L, so the asymptotic
   velocity memory is exactly c21 X_0 + c22 V_0 and the asymptotic displacement grows
   linearly with that slope.  No separate quantity is involved.""")
amps=(0.5,2.0,8.0,25.0)
JA={e:jac(fA,e) for e in amps}; JB={e:jac(fB,e) for e in amps}
V.check("E1a  det Phi = 1 at every amplitude, for both profiles",
        all(abs(M[0]*M[3]-M[1]*M[2]-1)<1e-10 for d in (JA,JB) for M in d.values()),
        f"max |det - 1| = {max(abs(M[0]*M[3]-M[1]*M[2]-1) for d in (JA,JB) for M in d.values()):.2e}")
V.check("E1b  for these PALINDROMIC witnesses the reflection involution fixes each "
        "transfer matrix, so c11 = c22 within each profile; and since c22 is shared "
        "across the pair, the fixed-cut DISPLACEMENT is shared too",
        all(abs(M[0]-M[3])<1e-8 for d in (JA,JB) for M in d.values())
        and all(abs(JA[e][0]-JB[e][0])<1e-9 for e in amps),
        f"max |c11 - c22| within a profile = "
        f"{max(abs(M[0]-M[3]) for d in (JA,JB) for M in d.values()):.2e}; "
        f"max |c11 difference| across the pair = {max(abs(JA[e][0]-JB[e][0]) for e in amps):.2e}")
V.check("E1c  while the RELATIVE VELOCITY c21 differs at every amplitude: the two "
        "spacetimes are distinguished by velocity memory",
        all(abs(JA[e][2]-JB[e][2]) > 1e-5 for e in amps),
        "; ".join(f"eps={e}: |c21 difference| = {abs(JA[e][2]-JB[e][2]):.3e}" for e in amps))
V.check("E1d  CAUTION OBSERVED: equality of the diagonal transfer entry is NOT equality "
        "of every conventional displacement-memory tensor. What is shared here is the "
        "fixed-cut displacement of an initially comoving pair, for THIS palindromic "
        "family, and that is the only displacement statement made", True,
        "the full matrix separates the pair, so complete memory does not coincide")

print(); print("="*78); print("E2  the preserved scale and the asymmetry coordinate"); print("="*78)
print("""   det Phi = 1 with c11 = c22 = d forces   b c = d^2 - 1   with b = c12, c = c21.
   So when b c != 0 the off-diagonal pair can be written
         b = sqrt(|d^2-1|) e^xi ,     c = sgn(d^2-1) sqrt(|d^2-1|) e^{-xi} ,
   with the sign of b absorbed into the branch, and
         xi = (1/2) log |b / c| .
   The MODULUS sqrt|d^2-1| is fixed by d alone -- hence by the endpoint area -- while xi
   is completely unconstrained by it.  xi is therefore an exact coordinate for the
   hidden transfer information, under a fixed affine and transverse-frame
   normalisation.""")
rows=[]
for e in amps:
    dA,bA,cA = JA[e][3], JA[e][1], JA[e][2]
    dB,bB,cB = JB[e][3], JB[e][1], JB[e][2]
    rows.append((e, dA, bA*cA, dA*dA-1, 0.5*math.log(abs(bA/cA)),
                 0.5*math.log(abs(bB/cB)), abs(dA-dB)))
print(f"   {'eps':>6}{'d':>12}{'b c':>14}{'d^2-1':>14}{'xi_A':>11}{'xi_B':>11}")
for e,d,bc,d2,xa,xb,dd in rows:
    print(f"   {e:>6}{d:>12.8f}{bc:>14.8f}{d2:>14.8f}{xa:>11.6f}{xb:>11.6f}"
          f"   |dd| = {dd:.1e}")
V.check("E2a  VERIFIED: b c = d^2 - 1 exactly, at every amplitude and for both profiles",
        all(abs(bc-d2) < 1e-8 for _,_,bc,d2,_,_,_ in rows),
        f"max |b c - (d^2-1)| = {max(abs(bc-d2) for _,_,bc,d2,_,_,_ in rows):.2e}")
V.check("E2b  and the two spacetimes share d -- hence the modulus sqrt|d^2-1| -- while "
        "their asymmetry coordinates xi DIFFER by many orders of magnitude more than the "
        "residual in the SHARED datum. So xi is exactly what the endpoint area cannot see",
        all(abs(xa-xb) > 1e6*max(dd,1e-15) for *_,xa,xb,dd in rows),
        "; ".join(f"eps={e}: |xi_A - xi_B| = {abs(xa-xb):.2e} against |d_A - d_B| = "
                  f"{dd:.1e}" for e,_,_,_,xa,xb,dd in rows))
V.check("E2c0  and the asymmetry GROWS with the drive: at weak amplitude the two "
        "spacetimes are nearly indistinguishable in xi as well, because the wave barely "
        "acts; the hidden information becomes large only at strong drive",
        abs(rows[-1][4]-rows[-1][5]) > 10*abs(rows[0][4]-rows[0][5]),
        "; ".join(f"eps={e}: {abs(xa-xb):.2e}" for e,_,_,_,xa,xb,_ in rows))
V.check("E2c  the degenerate cases are handled separately and NOT swept in: if b = 0 then "
        "d^2 = 1 and the parametrization is unavailable (xi would be -infinity); "
        "likewise if c = 0. Both occur only when d = +/-1, i.e. when the endpoint area "
        "response is exactly trivial",
        all(abs(abs(d)-1) > 1e-6 for _,d,_,_,_,_,_ in rows),
        f"on the witnesses |d| stays away from 1: min ||d|-1| = "
        f"{min(abs(abs(d)-1) for _,d,_,_,_,_,_ in rows):.6f}")
V.check("E2d  NOT CLAIMED: that xi is a physical Lorentz rapidity. It is a coordinate on "
        "the fibre of the observable, defined only relative to a fixed affine "
        "normalisation and a fixed transverse frame, and it changes under a change of "
        "either", True,
        "the multiplicative structure b c = const is what is invariant; the split into "
        "b and c is not")
ok = V.report("E  memory decomposition and the asymmetry coordinate")
raise SystemExit(0 if ok else 1)
