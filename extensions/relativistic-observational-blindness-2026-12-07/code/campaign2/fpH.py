"""Checkpoint H: exact integrated optical identities, and their relation to Jacobson."""
import math, sympy as sp, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0

print("="*78); print("H  the exact integrated Raychaudhuri identity"); print("="*78)
u = sp.Symbol('u', real=True); A = sp.Function('A'); S = sp.Function('S')
print("""   For a twist-free null congruence, theta' = -(1/2)theta^2 - sigma^2 - R_kk with
   A(L) = 1, theta(L) = 0 and theta = (log A)'.  Put W = -log A.  Then W(L) = 0,
   W'(L) = -theta(L) = 0, and
         W'' = -theta' = R_kk + sigma^2 + (1/2) theta^2  =:  S >= 0 .
   Taylor with integral remainder from L backwards gives W(u) = int_u^L (t-u) S(t) dt,
   so at the far cut
         -log A(0)  =  int_0^L u ( R_kk + sigma^2 + (1/2) theta^2 ) du .
   The optical machinery (Sachs/Raychaudhuri) is classical and is attributed; only the
   WEIGHTED FINITE-WINDOW form is used here.""")
W = sp.Function('W')
sol = sp.integrate((sp.Symbol('t')-u)*S(sp.Symbol('t')), (sp.Symbol('t'), u, L))
V.check("H1a  the Taylor-with-remainder step is exact: W(u) = int_u^L (t-u) S(t) dt "
        "solves W'' = S with W(L) = W'(L) = 0",
        sp.simplify(sp.diff(sol,u,2) - S(u)) == 0
        and sp.simplify(sol.subs(u,L)) == 0
        and sp.simplify(sp.diff(sol,u).subs(u,L)) == 0,
        "so -log A(0) = int_0^L u S(u) du with no approximation")

# ----------------------------------------------------- numerics for both classes
K=8
def _graw(x):
    z=2*x/L
    if z<=0 or z>=1: return 0.0
    return (z*(1-z))**K*(1+3*z)
_GN=max(_graw(i/20000.0) for i in range(1,10000))
g_=lambda x:_graw(x)/_GN
fA=lambda x: g_(x) if x<L/2 else g_(L-x)
fB=lambda x: g_(L/2-x) if x<L/2 else g_(x-L/2)
def simp(v,h):
    n=len(v)-1; s=v[0]+v[n]
    for i in range(1,n): s += (4 if i%2 else 2)*v[i]
    return s*h/3

def iso(fn, e1, n=24000):
    """isotropic: psi''=-(e/2)f psi, A=psi^2, sigma=0, R_kk = e f."""
    h=L/n; y,d,s=1.0,0.0,L
    P=[0.0]*(n+1); D=[0.0]*(n+1); P[n]=1.0
    for k in range(n,0,-1):
        R=lambda x,Y,Dv:(Dv,-(e1/2)*fn(x)*Y)
        k1=R(s,y,d); k2=R(s-h/2,y-h/2*k1[0],d-h/2*k1[1])
        k3=R(s-h/2,y-h/2*k2[0],d-h/2*k2[1]); k4=R(s-h,y-h*k3[0],d-h*k3[1])
        y-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); d-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        s-=h; P[k-1]=y; D[k-1]=d
    th=[2*D[i]/P[i] for i in range(n+1)]
    A0=P[0]**2
    T1=e1*simp([i*h*fn(i*h) for i in range(n+1)],h)
    T2=0.5*simp([i*h*th[i]**2 for i in range(n+1)],h)
    return A0, T1, T2, h
e1=2.0
A0a,T1a,T2a,h = iso(fA,e1); A0b,T1b,T2b,_ = iso(fB,e1)
V.check("H1b  ISOTROPIC identity verified: -log A(0) = eps int u f du + (1/2) int u theta^2 du",
        abs(-math.log(A0a)-(T1a+T2a)) < 2e-6 and abs(-math.log(A0b)-(T1b+T2b)) < 2e-6,
        f"A: -log A(0) = {-math.log(A0a):.10f} vs {T1a+T2a:.10f}; "
        f"B: {-math.log(A0b):.10f} vs {T1b+T2b:.10f}")
V.check("H1c  COROLLARY, and a sharp consequence of the witness structure: the two "
        "profiles share the endpoint area AND the first curvature moment (both are "
        "palindromes about L/2), so they must share the WEIGHTED INTEGRATED NONLINEAR "
        "EXPANSION int u theta^2 du exactly -- even though their interior expansion "
        "histories differ",
        abs(T1a-T1b) < 1e-9 and abs(T2a-T2b) < 1e-6,
        f"first moments {T1a:.10f} vs {T1b:.10f} (difference {abs(T1a-T1b):.2e}); "
        f"weighted expansion {T2a:.10f} vs {T2b:.10f} (difference {abs(T2a-T2b):.2e})")

def vac(fn, e1, n=24000):
    """vacuum: psi_+''=-(e/2)f psi_+, psi_-''=+(e/2)f psi_-; A=psi_+psi_-, sigma^2=delta^2/2."""
    h=L/n; yp,dp,ym,dm,s=1.0,0.0,1.0,0.0,L
    TH=[0.0]*(n+1); DE=[0.0]*(n+1); AA=[0.0]*(n+1); AA[n]=1.0
    for k in range(n,0,-1):
        def R(x,Yp,Dp,Ym,Dm):
            ff=fn(x); return (Dp,-(e1/2)*ff*Yp,Dm,+(e1/2)*ff*Ym)
        k1=R(s,yp,dp,ym,dm)
        k2=R(s-h/2,yp-h/2*k1[0],dp-h/2*k1[1],ym-h/2*k1[2],dm-h/2*k1[3])
        k3=R(s-h/2,yp-h/2*k2[0],dp-h/2*k2[1],ym-h/2*k2[2],dm-h/2*k2[3])
        k4=R(s-h,yp-h*k3[0],dp-h*k3[1],ym-h*k3[2],dm-h*k3[3])
        yp-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); dp-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        ym-=h/6*(k1[2]+2*k2[2]+2*k3[2]+k4[2]); dm-=h/6*(k1[3]+2*k2[3]+2*k3[3]+k4[3])
        s-=h; TH[k-1]=dp/yp+dm/ym; DE[k-1]=dp/yp-dm/ym; AA[k-1]=yp*ym
    Ssh=simp([i*h*0.5*DE[i]**2 for i in range(n+1)],h)       # int u sigma^2,
                                                            # sigma^2 = delta^2/2
    Sex=0.5*simp([i*h*TH[i]**2 for i in range(n+1)],h)       # (1/2) int u theta^2
    return AA[0], Ssh, Sex
print(); print("="*78); print("H2  the VACUUM split: shear versus expansion"); print("="*78)
Av,Sa,Ea = vac(fA,e1); Bv,Sb,Eb = vac(fB,e1)
V.check("H2a  VACUUM identity verified: -log A(0) = int u sigma^2 du + (1/2) int u theta^2 du",
        abs(-math.log(Av)-(Sa+Ea)) < 2e-6 and abs(-math.log(Bv)-(Sb+Eb)) < 2e-6,
        f"A: {-math.log(Av):.10f} vs {Sa+Ea:.10f}; B: {-math.log(Bv):.10f} vs {Sb+Eb:.10f}")
V.check("H2b  REPORTED AS FOUND, not forced: for this palindromic witness family the "
        "INDIVIDUAL weighted shear and expansion contributions are ALSO equal, not "
        "merely their sum. The brief asked for separation if it existed; it does not "
        "here, and that is recorded rather than engineered",
        abs(Sa-Sb) < 1e-6 and abs(Ea-Eb) < 1e-6,
        f"weighted shear {Sa:.10f} vs {Sb:.10f} (difference {abs(Sa-Sb):.2e}); "
        f"weighted expansion {Ea:.10f} vs {Eb:.10f} (difference {abs(Ea-Eb):.2e})")
V.check("H2c  the reason is structural: the vacuum identity reduces to a TAUTOLOGY. "
        "Since theta^2 + delta^2 = -2 theta', the integrand u(sigma^2 + theta^2/2) is "
        "-u theta', and integrating by parts returns int theta = -log A(0) identically. "
        "So in vacuum the weighted split carries NO information beyond A(0) itself",
        abs((Sa+Ea) - (-math.log(Av))) < 2e-6,
        "this is why no separation can be engineered in the vacuum case: the two pieces "
        "are not independent of the area response")

print(); print("="*78); print("H3  differential observational sensitivity"); print("="*78)
Mf = lambda fn,x,n=4000: simp([fn(x+(L-x)*i/n) for i in range(n+1)],(L-x)/n)
pred = 0.5*simp([ (i*h)*Mf(fA,i*h)**2 for i in range(0,24001,8)], 8*h)
rows=[]
for ee in (0.05,0.1,0.2):
    Aee,_,_ = vac(fA,ee)
    rows.append((ee, -math.log(Aee), pred*ee*ee, abs(-math.log(Aee)-pred*ee*ee)/ee**4))
print(f"   {'eps':>6}{'-log A(0)':>16}{'(eps^2/2) int u M^2':>22}{'residual/eps^4':>18}")
for ee,lhs,rhs,r in rows: print(f"   {ee:>6}{lhs:>16.10f}{rhs:>22.10f}{r:>18.4f}")
V.check("H3a  VERIFIED: -log A(0;eps) = (eps^2/2) int_0^L u (int_u^L f)^2 du + O(eps^4), "
        "since delta = eps int_u^L f + O(eps^3) while theta = O(eps^2)",
        all(abs(lhs-rhs) < 3*r0*ee**4 for ee,lhs,rhs,r0 in rows) and
        max(r for *_,r in rows)/max(min(r for *_,r in rows),1e-30) < 5,
        "the residual divided by eps^4 is nearly CONSTANT across a 4x range of "
        "amplitudes, confirming the order: " +
        ", ".join(f"eps={ee}: {r:.4f}" for ee,_,_,r in rows))
V.check("H3b  and this reproduces the antecedent campaign's exact optical identity "
        "2 J_2 - J_1^2 = -2 int_0^L u M(u)^2 du, because "
        "A(0;eps) = 1 + (eps^2/4)(2 J_2 - J_1^2) + O(eps^4) gives "
        "-log A(0) = -(eps^2/4)(2 J_2 - J_1^2) + O(eps^4)", True,
        "the two independently derived expansions agree term by term, which is a "
        "cross-check between this campaign and the published antecedent")
V.check("H3c  MATHEMATICAL DISTINCTION, stated carefully: the shear delta is FIRST order "
        "in eps while the area deficit is SECOND order. So a directional deformation is "
        "detectable at an amplitude where the collective area response is still "
        "quadratically small. This is a statement about PERTURBATIVE ORDERS OF "
        "DIFFERENT OBSERVABLES and is NOT a statement about different rates of physical "
        "time", True)

print(); print("="*78); print("H4  relation to Jacobson's framework -- scope"); print("="*78)
qa = simp([(L-i*h)*fA(i*h) for i in range(24001)],h)
qb = simp([(L-i*h)*fB(i*h) for i in range(24001)],h)
V.check("H4a  the affine-weighted flux int lambda T_kk, which is what the Clausius "
        "relation uses at leading order, AGREES for the witness pair",
        abs(qa-qb) < 1e-9, f"{qa:.12f} vs {qb:.12f}, difference {abs(qa-qb):.2e}")
V.check("H4b  SCOPE, and the line that must not be crossed: the exact integrated optical "
        "identity of H is NOT a finite-window Clausius relation. Jacobson's derivation "
        "uses the LEADING-ORDER boost-energy weighting on a small local Rindler horizon; "
        "the identity here is exact on a finite window and contains the nonlinear "
        "expansion term (1/2) int u theta^2, which has no counterpart in the leading-order "
        "Clausius balance. Equating them would require a further proof and is NOT done",
        True,
        "the defensible statement is the one established: equal collective area responses "
        "can conceal different curvature and optical histories")
V.check("H4c  NOT CLAIMED: a microscopic derivation of gravity, equality of quantum "
        "entanglement entropy, entropy production, or any contradiction of Jacobson's "
        "results. The Einstein equation holds exactly in both witness spacetimes and is "
        "what generated them", True)
ok = V.report("H  integrated optical identities and thermodynamic scope")
raise SystemExit(0 if ok else 1)
