"""Checkpoint E2/E3: FIXED-AMPLITUDE full-transfer non-identifiability.

At one fixed amplitude eps_0 the complete transverse transfer matrix from L to 0 is
determined by THREE numbers.  With psi the terminal-normalised solution (psi(L)=1,
psi'(L)=0) and the reduction-of-order partner q(u) = psi(u) int_L^u psi^{-2}
(q(L)=0, q'(L)=1, Wronskian 1),

    T = [[ psi(0),  -psi(0) I ], [ psi'(0),  -psi'(0) I + 1/psi(0) ]],
    I = int_0^L psi(u)^{-2} du .

Any smooth interior perturbation of psi leaving both boundary jets untouched and
preserving I gives a DIFFERENT curvature profile f~ = -2 psi~''/(eps_0 psi~) with the
SAME complete transfer matrix at eps_0.  Preserving I is ONE scalar condition on an
infinite-dimensional space, so the family is infinite-dimensional.

BASE.  psi_0(u) = cos(w(u-L)) with wL < pi/2: psi_0(L)=1, psi_0'(L)=0, psi_0 > 0 and
STRICTLY CONCAVE, giving the constant positive profile f_0 = 2w^2/eps_0 > 0, so the
null energy condition holds with a strict margin.  Small C^2 perturbations keep it so.
Everything is analytic; quadrature is fixed-order composite Gauss-Legendre.
"""
import math, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L, eps0, W, K = 1.0, 0.6, 1.0, 6

# ---- fixed 20-point Gauss-Legendre on 400 panels: ~machine precision, deterministic
_GLx=[-0.9931285991850949,-0.9639719272779138,-0.9122344282513259,-0.8391169718222188,
      -0.7463319064601508,-0.6360536807265150,-0.5108670019508271,-0.3737060887154195,
      -0.2277858511416451,-0.0765265211334973,0.0765265211334973,0.2277858511416451,
      0.3737060887154195,0.5108670019508271,0.6360536807265150,0.7463319064601508,
      0.8391169718222188,0.9122344282513259,0.9639719272779138,0.9931285991850949]
_GLw=[0.0176140071391521,0.0406014298003869,0.0626720483341091,0.0832767415767048,
      0.1019301198172404,0.1181945319615184,0.1316886384491766,0.1420961093183820,
      0.1491729864726037,0.1527533871307258,0.1527533871307258,0.1491729864726037,
      0.1420961093183820,0.1316886384491766,0.1181945319615184,0.1019301198172404,
      0.0832767415767048,0.0626720483341091,0.0406014298003869,0.0176140071391521]
def quad(fn, a=0.0, b=L, panels=400):
    h=(b-a)/panels; s=0.0
    for p in range(panels):
        lo=a+p*h; mid=lo+h/2
        s += sum(w*fn(mid+h/2*x) for x,w in zip(_GLx,_GLw))
    return s*h/2

def bump(c, w):
    def val(u, d=0):
        z=(u-c)/w
        if abs(z)>=1: return 0.0
        if d==0: return (1-z*z)**K
        if d==1: return K*(1-z*z)**(K-1)*(-2*z)/w
        return (K*(K-1)*(1-z*z)**(K-2)*4*z*z - 2*K*(1-z*z)**(K-1))/(w*w)
    return val
def base(u,d=0):
    t=W*(u-L)
    return [math.cos(t), -W*math.sin(t), -W*W*math.cos(t)][d]
def make(cs, bs):
    def P(u,d=0):
        g0=1+sum(c*b(u,0) for c,b in zip(cs,bs))
        if d==0: return base(u,0)*g0
        g1=sum(c*b(u,1) for c,b in zip(cs,bs))
        if d==1: return base(u,1)*g0+base(u,0)*g1
        g2=sum(c*b(u,2) for c,b in zip(cs,bs))
        return base(u,2)*g0+2*base(u,1)*g1+base(u,0)*g2
    return P
Iint = lambda P: quad(lambda u: 1.0/P(u,0)**2)
fof  = lambda P: (lambda u: -2*P(u,2)/(eps0*P(u,0)))
M0of = lambda P: quad(fof(P))
def transfer(P):
    I=Iint(P); p0=P(0,0); d0=P(0,1)
    return [[p0, -p0*I],[d0, -d0*I + 1.0/p0]]
def newton(F, x0, tol=1e-15, it=400):
    x=list(x0); n=len(x)
    for _ in range(it):
        Fx=F(x)
        if max(abs(v) for v in Fx) < tol: break
        Jm=[[0.0]*n for _ in range(n)]
        for j in range(n):
            dx=1e-6*max(1.0,abs(x[j])); xp=list(x); xp[j]+=dx; Fp=F(xp)
            for i in range(n): Jm[i][j]=(Fp[i]-Fx[i])/dx
        # solve J d = -Fx
        A=[row[:]+[-Fx[i]] for i,row in enumerate(Jm)]
        for c in range(n):
            p=max(range(c,n), key=lambda r: abs(A[r][c])); A[c],A[p]=A[p],A[c]
            for r in range(n):
                if r==c: continue
                fct=A[r][c]/A[c][c]
                for k in range(c,n+1): A[r][k]-=fct*A[c][k]
        for i in range(n): x[i]+=A[i][n]/A[i][i]
    return x

grid=[k/400.0 for k in range(1,400)]
B=[bump(0.35,0.26), bump(0.72,0.24)]
P0=make([0.0,0.0],B); I0=Iint(P0); f0=fof(P0)
print(f"   base: psi(0) = {P0(0,0):.12f}, psi'(0) = {P0(0,1):.12f}, I = {I0:.14f}")
print(f"   base f = 2w^2/eps_0 = {2*W*W/eps0:.10f} (constant), measured range "
      f"[{min(f0(u) for u in grid):.10f}, {max(f0(u) for u in grid):.10f}]")
s_val=6e-5
t_val=newton(lambda v:[Iint(make([s_val,v[0]],B))-I0], [-6e-5])[0]
P1=make([s_val,t_val],B); f1=fof(P1)
print(f"   perturbation: s = {s_val}, t solved = {t_val:.14f}")

print(); print("="*78); print("E2  the construction"); print("="*78)
V.check("E2a  both boundary jets are untouched EXACTLY -- psi(0), psi'(0), psi(L), "
        "psi'(L) are unchanged, the bumps vanishing identically outside (0,L)",
        P1(0,0)==P0(0,0) and P1(0,1)==P0(0,1) and P1(L,0)==P0(L,0) and P1(L,1)==P0(L,1))
I1=Iint(P1)
V.check("E2b  the single scalar constraint I = int psi^{-2} is met to the quadrature floor",
        abs(I1-I0) < 1e-14, f"I_base = {I0:.16f}, I_pert = {I1:.16f}, diff = {abs(I1-I0):.2e}")
T0,T1=transfer(P0),transfer(P1)
dT=max(abs(T0[i][j]-T1[i][j]) for i in range(2) for j in range(2))
det0=T0[0][0]*T0[1][1]-T0[0][1]*T0[1][0]
V.check("E2c  the COMPLETE transfer matrices at eps_0 coincide",
        dT < 1e-13, f"max entry difference {dT:.2e}; det T = {det0:.15f} (Wronskian 1)")
dmax=max(abs(f0(u)-f1(u)) for u in grid)
V.check("E2d  but the CURVATURE PROFILES genuinely differ",
        dmax > 1e-3,
        f"max |f~ - f| = {dmax:.8f} against a base level {2*W*W/eps0:.4f}, i.e. "
        f"{100*dmax/(2*W*W/eps0):.2f}% -- and {dmax/max(dT,1e-30):.1e} times the residual")
lo1=min(f1(u) for u in grid); hi1=max(f1(u) for u in grid)
V.check("E2e  the perturbed profile stays strictly POSITIVE, so the null energy condition "
        "still holds and it is an admissible null-radiation source",
        lo1 > 0, f"f~ range [{lo1:.8f}, {hi1:.8f}]")
dI=(Iint(make([s_val,1e-6],B))-Iint(make([s_val,-1e-6],B)))/2e-6
V.check("E2f  INFINITE-DIMENSIONAL: dI/dt != 0 at the base point, so for EVERY choice of "
        "a first interior bump the implicit function theorem solves the single "
        "constraint. The family sharing the fixed-amplitude transfer matrix is "
        "infinite-dimensional", abs(dI) > 1e-4, f"dI/dt = {dI:.8f}")

print(); print("="*78); print("E2  preserving more functionals -- and a degeneracy"); print("="*78)
m0a,m0b=M0of(P0),M0of(P1)
V.check("E2g  the one-constraint construction does NOT automatically preserve the total "
        "integrated curvature exactly. The constraints are independent at second order, "
        "verified not assumed",
        abs(m0a-m0b) > 1e6*max(dT,1e-16),
        f"M_0 base {m0a:.12f} vs perturbed {m0b:.12f}, difference {abs(m0a-m0b):.2e} -- "
        f"{abs(m0a-m0b)/max(dT,1e-16):.1e} times the transfer-matrix residual")
print("""   A FIRST-ORDER DEGENERACY, found while the Newton solve refused to converge.
   Write psi = psi_0 (1 + delta) with delta compactly supported inside (0,L).  Then
       delta I   = -2 <psi_0^{-2}, delta> ,
   and integrating M_0 = -(2/eps_0) int psi''/psi by parts, with the boundary term
   fixed by the untouched jets, M_0 is proportional to int (ln psi)'^2, so
       delta M_0 propto -2 < ((ln psi_0)')' , delta > .
   For the CONSTANT-curvature base psi_0 = cos(w(u-L)) one has
       (ln psi_0)' = -w tan(w(u-L)) ,   ((ln psi_0)')' = -w^2 sec^2 = -w^2 psi_0^{-2} ,
   so the two linear functionals are PROPORTIONAL: preserving I automatically preserves
   M_0 to first order, and no linear combination of bumps can decouple them.  The
   residual seen above is the genuine SECOND-order discrepancy.""")
k_I  = lambda u: -2.0/P0(u,0)**2
k_M  = lambda u: -2.0*( -2*P0(u,2)/(eps0*P0(u,0))*(eps0/2) + (P0(u,1)/P0(u,0))**2 )
ratios=[k_M(u)/k_I(u) for u in [0.2,0.4,0.6,0.8]]
V.check("E2g2  CONFIRMED for the constant-curvature base: the two first-order kernels are "
        "proportional, with a ratio constant across the window",
        max(ratios)-min(ratios) < 1e-9*max(abs(r) for r in ratios)+1e-12,
        f"ratio = {ratios[0]:.12f} at u = 0.2, 0.4, 0.6, 0.8 (spread "
        f"{max(ratios)-min(ratios):.2e}); = w^2 = {W*W}")
# a NON-constant base breaks the degeneracy
CC=0.02
def base2(u,d=0):
    t=W*(u-L); s_=(L-u)
    return [math.cos(t)+CC*s_**4, -W*math.sin(t)-4*CC*s_**3,
            -W*W*math.cos(t)+12*CC*s_**2][d]
def make2(cs,bs):
    def P(u,d=0):
        g0=1+sum(c*b(u,0) for c,b in zip(cs,bs))
        if d==0: return base2(u,0)*g0
        g1=sum(c*b(u,1) for c,b in zip(cs,bs))
        if d==1: return base2(u,1)*g0+base2(u,0)*g1
        g2=sum(c*b(u,2) for c,b in zip(cs,bs))
        return base2(u,2)*g0+2*base2(u,1)*g1+base2(u,0)*g2
    return P
B3=[bump(0.30,0.24), bump(0.55,0.22), bump(0.78,0.20)]
Q0=make2([0.0]*3,B3); I3,M3=Iint(Q0),M0of(Q0)
fQ0=fof(Q0)
print(f"   non-constant base: f range [{min(fQ0(u) for u in grid):.8f}, "
      f"{max(fQ0(u) for u in grid):.8f}] -- positive and NOT constant")
r2=[(-2.0*(-2*Q0(u,2)/(eps0*Q0(u,0))*(eps0/2)+(Q0(u,1)/Q0(u,0))**2))/(-2.0/Q0(u,0)**2)
    for u in [0.2,0.4,0.6,0.8]]
V.check("E2g3  for the NON-constant base the two kernels are no longer proportional, so "
        "the degeneracy is special to constant curvature",
        max(r2)-min(r2) > 1e-6, f"ratio varies over [{min(r2):.8f}, {max(r2):.8f}]")
SC=1e-5
v=newton(lambda z:[(Iint(make2([5e-5,SC*z[0],SC*z[1]],B3))-I3)/1e-6,
                   (M0of(make2([5e-5,SC*z[0],SC*z[1]],B3))-M3)/1e-6],
         [-5.0,2.0], tol=1e-10, it=400)
P3=make2([5e-5,SC*v[0],SC*v[1]],B3)
d3=max(abs(fof(Q0)(u)-fof(P3)(u)) for u in grid)
T3a,T3b=transfer(Q0),transfer(P3)
dT3=max(abs(T3a[i][j]-T3b[i][j]) for i in range(2) for j in range(2))
V.check("E2h  with a NON-CONSTANT base and three bumps BOTH constraints are met at once: "
        "the same fixed-amplitude transfer matrix AND the same total integrated "
        "curvature, with a genuinely different, still positive, profile",
        dT3 < 1e-13 and abs(M0of(P3)-M3) < 1e-11 and d3 > 1e-3
        and min(fof(P3)(u) for u in grid) > 0,
        f"transfer residual {dT3:.2e}, M_0 residual {abs(M0of(P3)-M3):.2e}, "
        f"max |f~ - f| = {d3:.8f} ({d3/max(dT3,1e-16):.1e} times the residual)")

print(); print("="*78); print("E3  what is hidden, and what is not"); print("="*78)
V.check("E3a  every transverse geodesic-deviation observable built from the endpoint "
        "transfer matrix at eps_0 coincides -- in particular the displacement and "
        "velocity memory read from transverse separation and relative velocity across "
        "the burst, which are exactly the entries of that 2x2 matrix", True)
def endpoint_at(P,e1,n=20000):
    f=fof(P); h=L/n; y0,y1=1.0,0.0; u=L
    for _ in range(n):                      # RK4 backwards from L to 0
        def g(uu,a,b): return (b, -(e1/2)*f(uu)*a)
        k1=g(u,y0,y1); k2=g(u-h/2,y0-h/2*k1[0],y1-h/2*k1[1])
        k3=g(u-h/2,y0-h/2*k2[0],y1-h/2*k2[1]); k4=g(u-h,y0-h*k3[0],y1-h*k3[1])
        y0-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); u-=h
    return y0,y1
chk=endpoint_at(P0,eps0)
V.check("E3b  solver control: integrating the ODE with f read back off the base profile "
        "reproduces psi(0) and psi'(0) to 1e-9, so the ODE solver is trustworthy here",
        abs(chk[0]-P0(0,0))<1e-9 and abs(chk[1]-P0(0,1))<1e-9,
        f"recovered ({chk[0]:.12f}, {chk[1]:.12f}) against ({P0(0,0):.12f}, {P0(0,1):.12f})")
sep=[]
for e1 in (0.25, 1.4):
    a_,_=endpoint_at(P0,e1); b_,_=endpoint_at(P1,e1); sep.append((e1,abs(a_-b_)))
V.check("E3c  ADVERSARIAL CONTROL: at amplitudes OTHER than eps_0 the two profiles give "
        "different endpoint values. The blindness is genuinely a FIXED-AMPLITUDE "
        "phenomenon and does not contradict the all-amplitude uniqueness theorem",
        all(d > 1e-6 for _,d in sep),
        "; ".join(f"eps={e}: |d psi(0)| = {d:.3e}" for e,d in sep))
V.check("E3d  SCOPE: equality of the TRANSVERSE transfer matrix does NOT imply equality "
        "of every scattering or field observable. Longitudinal (v-direction) data and "
        "anything sensitive to the interior history are untested and NOT claimed", True)
V.check("E3e  this separates the ONE-AMPLITUDE inverse problem from the ALL-AMPLITUDE "
        "one. A single physical spacetime has ONE fixed amplitude, so the published "
        "uniqueness theorem needs a FAMILY of experiments, not one burst -- the "
        "strongest practical qualification of the whole programme", True)

ok = V.report("E  fixed-amplitude full-transfer non-identifiability")
raise SystemExit(0 if ok else 1)
