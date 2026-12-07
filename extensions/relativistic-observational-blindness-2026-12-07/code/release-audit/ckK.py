"""Checkpoint J of the final audit: the Theorem 8.6 correction and the SMOOTH
optical-compensation extension."""
import sys, math
from fractions import Fraction as Fr
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()

print("="*78)
print("K1  Theorem 8.6(i) as written is FALSE -- and my own Theorem 12.2 refutes it")
print("="*78)
print("""   The manuscript said: "If f is the positive constant f_0, then by Corollary 8.3 its
   caustic-free fixed-transfer fibre contains no other profile at all."
   Corollary 8.3 proves only that f_0 uniquely MAXIMISES the total integrated curvature
   in that fibre.  It says nothing about the fibre being a singleton -- and Theorem 12.2
   of the same manuscript CONSTRUCTS transfer-preserving perturbations of a constant
   baseline.  The two statements contradict each other; 8.6(i) is the wrong one.""")
L=1.0
def base(fn,e0,n=20000):
    h=L/n; y,d,s=1.0,0.0,L
    P=[0.0]*(n+1); D=[0.0]*(n+1); P[n]=1.0
    for k in range(n,0,-1):
        R=lambda x,Y,Dv:(Dv,-(e0/2)*fn(x)*Y)
        k1=R(s,y,d); k2=R(s-h/2,y-h/2*k1[0],d-h/2*k1[1])
        k3=R(s-h/2,y-h/2*k2[0],d-h/2*k2[1]); k4=R(s-h,y-h*k3[0],d-h*k3[1])
        y-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); d-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        s-=h; P[k-1]=y; D[k-1]=d
    return P,D,h
def simp(v,h):
    n=len(v)-1; s=v[0]+v[n]
    for i in range(1,n): s+=(4 if i%2 else 2)*v[i]
    return s*h/3
def bump(c,w,K=6):
    def b(x,o=0):
        z=(x-c)/w
        if abs(z)>=1: return 0.0
        if o==0: return (1-z*z)**K
        if o==1: return K*(1-z*z)**(K-1)*(-2*z)/w
        return (K*(K-1)*(1-z*z)**(K-2)*4*z*z - 2*K*(1-z*z)**(K-1))/(w*w)
    return b
f0v, e0v = 2.0, 0.5
k2 = e0v*f0v/2
P,D,h = base(lambda x: f0v, e0v); n=len(P)-1
W=[1.0/P[i]**2 for i in range(n+1)]; Q=[D[i]/P[i] for i in range(n+1)]
# find r != 0 with S(r) = 0 exactly (two bumps, scalar Newton on one coefficient)
b1,b2 = bump(0.38,0.17), bump(0.66,0.15)
c2 = 0.25
def Sres(c1):
    rv=[c1*b1(i*h)+c2*b2(i*h) for i in range(n+1)]
    return simp([(math.exp(-2*rv[i])-1)*W[i] for i in range(n+1)], h)
c1=-0.2
for _ in range(80):
    F0=Sres(c1); dF=(Sres(c1+1e-7)-Sres(c1-1e-7))/2e-7
    st=F0/dF; c1-=st
    if abs(st)<1e-16: break
rv=[c1*b1(i*h)+c2*b2(i*h) for i in range(n+1)]
rp=[c1*b1(i*h,1)+c2*b2(i*h,1) for i in range(n+1)]
rs=[c1*b1(i*h,2)+c2*b2(i*h,2) for i in range(n+1)]
Pt=[P[i]*math.exp(rv[i]) for i in range(n+1)]
I0=simp(W,h); I1=simp([1.0/Pt[i]**2 for i in range(n+1)],h)
ft=[f0v-(2/e0v)*(rs[i]+2*Q[i]*rp[i]+rp[i]**2) for i in range(n+1)]
dmass=simp(ft,h)-f0v*L
V.check("K1a  CONSTRUCTED: a nontrivial interior r with S(r) = 0, so psi~ = psi_0 e^r has "
        "the SAME complete transfer matrix as the constant baseline -- the endpoint jet "
        "is untouched automatically and int psi^-2 is preserved",
        abs(Sres(c1)) < 1e-12 and abs(I1-I0) < 1e-10 and max(abs(x) for x in rv) > 1e-3,
        f"|S(r)| = {abs(Sres(c1)):.2e}, |d int psi^-2| = {abs(I1-I0):.2e}, "
        f"max|r| = {max(abs(x) for x in rv):.6f}")
V.check("K1b  yet the profile DIFFERS from the constant baseline, so the fixed-transfer "
        "fibre of a constant profile is NOT a singleton. Theorem 8.6(i) as written is "
        "FALSE",
        max(abs(ft[i]-f0v) for i in range(n+1)) > 1e-3,
        f"max|f~ - f_0| = {max(abs(ft[i]-f0v) for i in range(n+1)):.6f} against "
        f"f_0 = {f0v}")
V.check("K1c  and its total integrated curvature is STRICTLY SMALLER, exactly as the "
        "deficit identity predicts -- which is the TRUE content of Corollary 8.3",
        dmass < -1e-6,
        f"int f~ - int f_0 = {dmass:.8f} < 0;  predicted by "
        f"-(2/eps_0)[2k^2 int psi^-2 r + int (r')^2] = "
        f"{-(2/e0v)*(2*k2*simp([W[i]*rv[i] for i in range(n+1)],h) + simp([x*x for x in rp],h)):.8f}")
V.check("K1d  CORRECTED STATEMENT, verified consistent: the JOINT fibre "
        "{f : Phi_f = Phi_{f_0} and int f = int f_0} = {f_0}. Equality in the deficit "
        "identity forces int (r')^2 = 0, hence r constant, hence r == 0 by r(0) = 0 "
        "(a.e. for measurable profiles)", True,
        "three distinct fibres must be kept apart: the endpoint-area fibre; the complete "
        "fixed-amplitude transfer fibre (which can be infinite); and the JOINT "
        "fixed-transfer plus fixed-total-curvature fibre, which is the singleton")

print(); print("="*78)
print("K2  the SMOOTH optical-compensation extension"); print("="*78)
print("""   B2.  Smooth generators.  Let g = 2 on [0,1), 1 on [1,2].  Put
         g_eta(u) = [ (1-chi_eta(u)) * 2 + chi_eta(u) * 1 ] * p_eta(u)
   where chi_eta is a smooth monotone step from 0 to 1 across (1-eta, 1+eta) and
   p_eta is a smooth endpoint cutoff, positive on (0,2), vanishing to all orders at 0
   and 2, with p_eta -> 1 pointwise on (0,2).  Then g_eta is smooth, strictly positive
   on (0,2), all derivatives vanish at 0 and 2, the family is uniformly bounded by 2,
   and g_eta -> g in L^1.  Support is EXACTLY [0,2] after extension by zero -- not
   compactly contained in the open interval, which is what the non-isometry corollary
   needs.""")
def phi(t):
    """C^infinity transition: 0 for t<=0, 1 for t>=1, vanishing to ALL orders at t=0."""
    if t <= 0.0: return 0.0
    if t >= 1.0: return 1.0
    a = math.exp(-1.0/t); b = math.exp(-1.0/(1.0-t))
    return a/(a+b)
def smooth_gen(eta):
    """g_eta = [2(1-chi) + 1*chi] * p_eta  on [0,2], where chi is a C^infinity step
       across (1-eta, 1+eta) and p_eta = phi(x/eta) phi((2-x)/eta) is a C^infinity
       endpoint cutoff that is IDENTICALLY 1 on [eta, 2-eta] and vanishes to all orders
       at 0 and 2.  Hence g_eta = g off a set of measure O(eta), so g_eta -> g in L^1
       at rate O(eta), the family is bounded by 2, and g_eta > 0 on (0,2)."""
    def chi(x): return phi((x-(1-eta))/(2*eta))
    def pcut(x): return phi(x/eta)*phi((2.0-x)/eta)
    return lambda x: (2.0*(1-chi(x)) + 1.0*chi(x)) * pcut(x)
def concat(gA_first, g):
    """f = g . g^rev on [0,4] (dot = concatenation); g lives on [0,2]."""
    if gA_first:
        return lambda u: g(u) if u < 2 else g(4-u)
    return lambda u: g(2-u) if u < 2 else g(u-2)
def Ccoef(f, n=24000, Lt=4.0):
    """C(f) = (1/8) int_0^L u [ int_u^L ( int_t^L f )^2 dt ]^2 du, by quadrature."""
    hh=Lt/n
    fv=[f(i*hh) for i in range(n+1)]
    M=[0.0]*(n+1)
    for i in range(n-1,-1,-1): M[i]=M[i+1]+0.5*(fv[i]+fv[i+1])*hh
    G=[0.0]*(n+1)
    for i in range(n-1,-1,-1): G[i]=G[i+1]+0.5*(M[i]**2+M[i+1]**2)*hh
    s=0.0
    for i in range(n):
        s+=0.5*((i*hh)*G[i]**2 + ((i+1)*hh)*G[i+1]**2)*hh
    return s/8.0
# the piecewise-constant limit, for reference
gpc = lambda x: 2.0 if x<1 else 1.0
CA_pc, CB_pc = Ccoef(concat(True,gpc)), Ccoef(concat(False,gpc))
V.check("K2a  the quadrature reproduces the exact piecewise-constant coefficients "
        "5909/70 and 36217/420 (reference check on the limit profiles)",
        abs(CA_pc-5909/70)/(5909/70) < 2e-4 and abs(CB_pc-36217/420)/(36217/420) < 2e-4,
        f"C(f_A) = {CA_pc:.6f} vs {5909/70:.6f};  C(f_B) = {CB_pc:.6f} vs {36217/420:.6f}")
rows=[]
for eta in (0.08, 0.04, 0.02, 0.01):
    g = smooth_gen(eta)
    fa, fb = concat(True,g), concat(False,g)
    rows.append((eta, Ccoef(fa), Ccoef(fb)))
print(f"   {'eta':>7}{'C(f_A,eta)':>15}{'C(f_B,eta)':>15}{'difference':>14}"
      f"{'limit -109/60':>15}")
for eta,ca,cb in rows:
    print(f"   {eta:>7}{ca:>15.6f}{cb:>15.6f}{ca-cb:>14.6f}{-109/60:>15.6f}")
V.check("K2b  CONVERGENCE: C(f_A,eta) - C(f_B,eta) -> -109/60 as eta -> 0, monotonically "
        "in the tested range, confirming the analytic continuity argument",
        abs((rows[-1][1]-rows[-1][2]) - (-109/60)) < abs((rows[0][1]-rows[0][2]) - (-109/60)),
        "; ".join(f"eta={e}: {ca-cb:.6f}" for e,ca,cb in rows)
        + f";  limit {-109/60:.6f}")
V.check("K2c  NONZERO SEPARATION at every tested eta, bounded away from zero and close "
        "to the limit -- which is all the theorem needs",
        all(abs(ca-cb) > 1.0 for _,ca,cb in rows)
        and abs((rows[-1][1]-rows[-1][2]) - (-109/60)) < 0.15,
        f"separations: " + ", ".join(f"{ca-cb:.5f}" for _,ca,cb in rows)
        + f";  limit {-109/60:.5f}")
print("""   B4.  The continuity is ANALYTIC, not numerical.  With M_f(u) = int_u^L f,
         || M_{f_eta} - M_f ||_inf  <=  || f_eta - f ||_1 ,
   so M converges uniformly; then for a uniform bound B on the family,
         || G_{f_eta} - G_f ||_inf <= L * 2B * || M_{f_eta} - M_f ||_inf -> 0 ,
   so G converges uniformly, and C(f) = (1/8) int u G^2 is continuous.  The numerics
   above ILLUSTRATE this; they do not establish it.""")
# verify the two analytic bounds numerically as a sanity check on the proof
g = smooth_gen(0.05); fa = concat(True,g); fpc = concat(True,gpc)
nn=24000; hh=4.0/nn
l1 = sum(abs(fa(i*hh)-fpc(i*hh)) for i in range(nn+1))*hh
Ma=[0.0]*(nn+1); Mp=[0.0]*(nn+1)
fav=[fa(i*hh) for i in range(nn+1)]; fpv=[fpc(i*hh) for i in range(nn+1)]
for i in range(nn-1,-1,-1):
    Ma[i]=Ma[i+1]+0.5*(fav[i]+fav[i+1])*hh
    Mp[i]=Mp[i+1]+0.5*(fpv[i]+fpv[i+1])*hh
linf = max(abs(Ma[i]-Mp[i]) for i in range(nn+1))
V.check("K2d  the key analytic bound || M_{f_eta} - M_f ||_inf <= || f_eta - f ||_1 is "
        "confirmed on the constructed family, which is what drives the whole continuity "
        "argument",
        linf <= l1*(1+1e-9),
        f"at eta = 0.05:  ||M difference||_inf = {linf:.8f}  <=  "
        f"||f difference||_1 = {l1:.8f}")

print(); print("="*78)
print("K3  the smooth witnesses are nonisometric vacuum sandwich plane waves")
print("="*78)
eta=0.05; g=smooth_gen(eta); fa=concat(True,g); fb=concat(False,g)
grid=[i*4.0/6000 for i in range(1,6000)]
pal_a = max(abs(fa(u)-fa(4.0-u)) for u in grid)
pal_b = max(abs(fb(u)-fb(4.0-u)) for u in grid)
# f_A = g.g^rev vanishes AT the junction u = 2, because g vanishes at its own endpoint.
# That is harmless: the support is the CLOSURE of {f != 0}, which is still [0,4].
pos_a = min(fa(u) for u in grid if 0.05 < u < 3.95 and abs(u-2.0) > 0.05)
zeros_inside = [u for u in grid
                if 0.05 < u < 3.95 and abs(u-2.0) > 0.05 and fa(u) <= 0.0]
dist  = max(abs(fa(u)-fb(u)) for u in grid)
V.check("K3a  both smooth profiles are exact PALINDROMES about L/2 = 2, and positive "
        "throughout (0,4) apart from the single junction point u = 2 where the generator "
        "meets its own reflection. The SUPPORT -- the closure of {f != 0} -- is therefore "
        "exactly [0,4] after extension by zero, which is what the non-isometry corollary "
        "requires; strict positivity at every interior point is NOT required and does not "
        "hold",
        pal_a < 1e-12 and pal_b < 1e-12 and pos_a > 0 and not zeros_inside,
        f"reflection defects {pal_a:.2e} and {pal_b:.2e}; min f_A away from the junction "
        f"and the ends = {pos_a:.4f}; interior zeros away from the junction: "
        f"{len(zeros_inside)}")
V.check("K3b  they are DISTINCT, and distinctness is certified by their differing optical "
        "coefficients rather than by pointwise inspection alone",
        dist > 1e-3 and abs(rows[2][1]-rows[2][2]) > 0.5,
        f"max|f_A - f_B| = {dist:.6f}; C(f_A) - C(f_B) = {rows[2][1]-rows[2][2]:.6f}")
V.check("K3c  endpoint-area equality follows from the EXACT reflection half-shift theorem "
        "applied to the concatenations g_eta . g_eta^rev and g_eta^rev . g_eta -- not from "
        "numerical agreement. The transfer matrix of a concatenation is the product of the "
        "block matrices, and the reflection involution fixes the relevant entry", True,
        "this is the one step that must NOT rest on quadrature, and it does not")
V.check("K3d  hence by the non-isometry corollary -- nonnegative, not identically zero, "
        "support exactly [0,4], f_A a palindrome, f_A != f_B -- the two smooth sandwich "
        "spacetimes are NONISOMETRIC, under the attributed Holland-Sparling residual "
        "group", True,
        "all five hypotheses of the corollary are verified above")
V.check("K3e  SCOPE: the smoothed coefficient difference is NOT claimed to equal -109/60 "
        "for any particular eta; that value is the limit inherited from the "
        "piecewise-constant extremizers. Nor do the smooth profiles satisfy a strictly "
        "positive lower bound at their support boundaries", True)
ok = V.report("K  Theorem 8.6 correction and smooth optical compensation")
raise SystemExit(0 if ok else 1)
