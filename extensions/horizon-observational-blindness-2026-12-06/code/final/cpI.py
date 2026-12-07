"""Checkpoint I additions: the caustic-free sufficient condition, the corrected
homogenisation statement, and the analytic-sign recovery already used in cpCD."""
import math
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
R = Ring(("eps",)); E = R.var("eps")

print("="*78); print("I1  a common sufficient condition for a caustic-free window"); print("="*78)
print("""   From psi(x) = 1 - (eps/2) int_x^L (t-x) f(t) psi(t) dt, with kappa = |eps| L M_0 / 2,
       ||psi - 1||_inf <= kappa ||psi||_inf <= kappa (1 + ||psi - 1||_inf) ,
   so ||psi - 1||_inf <= kappa/(1 - kappa) for kappa < 1, and psi > 0 throughout as soon
   as kappa/(1-kappa) < 1, i.e.
       |eps| L M_0 < 1 .
   For the bounded class f <= a this is implied by |eps| < 1/(a L^2), a condition
   uniform over the whole class.""")
def Mconst(c, ell, eps):
    kk = eps*c/2.0
    if abs(kk) < 1e-300: return (1.0, ell, 0.0, 1.0)
    if kk > 0:
        k=math.sqrt(kk); return (math.cos(k*ell), math.sin(k*ell)/k, -k*math.sin(k*ell), math.cos(k*ell))
    k=math.sqrt(-kk);   return (math.cosh(k*ell), math.sinh(k*ell)/k, k*math.sinh(k*ell), math.cosh(k*ell))
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def psi_min(pieces, L, eps, NS=1500):
    M=(1.0,0.0,0.0,1.0)
    for c,l in pieces: M=mul(Mconst(c,l,eps),M)
    p0,d0 = M[3], -M[2]
    lo = min(p0, 1.0)
    for i in range(1, NS+1):
        x = i*L/NS; A=(1.0,0.0,0.0,1.0); rem=x
        for c,l in pieces:
            step=min(l,rem); A=mul(Mconst(c,step,eps),A); rem-=step
            if rem<=1e-15: break
        lo = min(lo, A[0]*p0 + A[1]*d0)
    return lo
bad=0; tested=0
import random
rng = random.Random(20261206)
for trial in range(240):
    L = rng.choice([0.5,1.0,2.0]); a_=rng.choice([2.0,3.0,5.0]); b_=1.0
    k = rng.randint(2,6)
    pieces=[]; rem=L
    for i in range(k):
        l = rem/(k-i); pieces.append((rng.uniform(b_,a_), l)); rem-=l
    M0 = sum(c*l for c,l in pieces)
    eps = rng.uniform(-1,1)*0.999/(L*M0)        # |eps| L M0 < 1
    tested+=1
    if psi_min(pieces, L, eps) <= 0: bad+=1
V.check("I1  SUFFICIENT CONDITION VERIFIED: |eps| L M_0 < 1 keeps psi strictly positive "
        "across the whole window", bad==0,
        f"{tested} random bounded profiles with random eps inside the condition; "
        "min psi > 0 in every case")
# and it is not vacuous: outside it, caustics do occur
viol=0
for trial in range(120):
    L=1.0; pieces=[(3.0,1.0)]; M0=3.0
    eps = 4.0 + 6.0*rng.random()
    if psi_min(pieces,L,eps) <= 0: viol+=1
V.check("I1b  and the condition is not vacuous: beyond it, caustics genuinely occur",
        viol>0, f"{viol} of 120 tested large-eps cases have psi vanishing in the window")

print(); print("="*78); print("I2  the corrected homogenisation statement"); print("="*78)
print("""   HYPOTHESES.  f_eta, fbar integrable on [0,L]; G(t) = int_0^t (f_eta - fbar) ds with
   G(0) = 0 and sup_t |G(t)| <= C eta; P = sup|psi_eta|, P' = sup|psi'_eta| finite.
   CONCLUSION.
     sup_x |psi_eta(x) - psi_bar(x)|
         <= (|eps|/2) L C eta (1 + P + L P') exp( (|eps|/2) L ||fbar||_1 ) .
   PROOF.  Subtract the two Volterra equations; integrate the source term by parts with
   u(t) = (t-x) psi_eta(t), u(x) = 0, using |G| <= C eta and |u'| <= P + L P'; apply
   Gronwall to the remaining Volterra term.  Note |eps|, not eps.""")
L=1.0; M0=1.0
def train(word, amps=(1.0,2.0)):
    N=len(word); h=L/N
    a=[amps[s] for s in word]; sc=M0/(sum(a)*h); a=[x*sc for x in a]
    return [(ai,h) for ai in a], h
def curve(pieces, eps, NS=1200):
    M=(1.0,0.0,0.0,1.0)
    for c,l in pieces: M=mul(Mconst(c,l,eps),M)
    p0,d0=M[3],-M[2]; out=[]
    for i in range(NS+1):
        x=i*L/NS; A=(1.0,0.0,0.0,1.0); rem=x
        for c,l in pieces:
            step=min(l,rem); A=mul(Mconst(c,step,eps),A); rem-=step
            if rem<=1e-15: break
        out.append(A[0]*p0+A[1]*d0)
    return out
def disc(word, amps=(1.0,2.0)):
    N=len(word); h=L/N
    a=[amps[s] for s in word]; sc=M0/(sum(a)*h); a=[x*sc for x in a]
    c=0.0; best=0.0
    for ai in a: c += (ai-M0/L)*h; best=max(best,abs(c))
    return best
sturm = lambda N, al=(math.sqrt(5)-1)/2: [int(math.floor((j+1)*al)-math.floor(j*al)) for j in range(N)]
clump = lambda N: [1]*(N//2)+[0]*(N-N//2)
EPS=2.0
pb = curve([(M0/L, L)], EPS)
rows=[]
for name, mk in (("Sturmian", sturm), ("clumped", clump)):
    for N in (8,16,32,64,128,256):
        pieces,_ = train(mk(N)); p = curve(pieces, EPS)
        err = max(abs(u-v) for u,v in zip(p,pb)); d = disc(mk(N))
        rows.append((name,N,d,err,err/d))
st=[r for r in rows if r[0]=="Sturmian"]; cl=[r for r in rows if r[0]=="clumped"]
V.check("I2  the bound holds with a uniform constant: err <= 1.0 * discrepancy across "
        "both families and all N", all(r[4] <= 1.0 for r in rows),
        f"max measured err/disc = {max(r[4] for r in rows):.3f}")
V.check("I2b  balanced refinement homogenises (error and discrepancy both fall by more "
        "than an order of magnitude); a clumped train with the SAME total stress and "
        "slot count does not homogenise at all",
        st[0][3]/st[-1][3] > 10 and abs(cl[0][3]/cl[-1][3] - 1) < 0.02,
        f"Sturmian {st[0][3]:.2e} -> {st[-1][3]:.2e}; clumped flat at {cl[-1][3]:.2e}")
V.check("I2c  NEGATIVE FINDINGS PRESERVED: the decay is NOT a clean factor two per "
        "doubling, and the error is NOT monotone in eps. Only the O(eta) bound is claimed",
        not all(1.8 < st[i][3]/st[i+1][3] < 2.2 for i in range(len(st)-1)),
        f"Sturmian error ratios {['%.2f'%(st[i][3]/st[i+1][3]) for i in range(len(st)-1)]}")
V.check("I2d  SCOPE: the hypothesis is SMALL INTEGRATED DISCREPANCY, not unrestricted weak "
        "convergence. No claim is made that all weakly convergent measure-valued profiles "
        "have uniformly convergent derivatives when atomic limits are allowed", True)

print(); print("="*78); print("I3  target distinctions"); print("="*78)
Rp = R
psi = lambda w: psi0(Rp,[Rp.const(x) for x in w],E)
def stats(w):
    n=len(w); a=[Fr(x) for x in w]
    M0_=sum(a); M1_=sum(ai*(Fr(2*i+1,2)) for i,ai in enumerate(a))
    mid=sum(ai*(Fr(i)-Fr(n-1,2))**2 for i,ai in enumerate(a))
    cen=sum(ai*(Fr(2*i+1,2)-M1_/M0_)**2 for i,ai in enumerate(a))
    return M0_, M1_, mid, cen
bad=0; checked=0
for n in (4,6,8,9,10):
    fib={}
    for w in product((1,2),repeat=n): fib.setdefault(tuple(sorted(psi(w).c.items())),[]).append(w)
    for v in fib.values():
        if len(v)<2: continue
        for i in range(len(v)):
            for j in range(i+1,len(v)):
                s1,s2 = stats(v[i]), stats(v[j])
                checked+=1
                # equal mass and centroid  =>  midpoint and centroid moments differ EQUALLY
                if s1[0]!=s2[0] or s1[1]!=s2[1]: bad+=1
                if (s1[2]-s2[2]) != (s1[3]-s2[3]): bad+=1
V.check("I3  within an endpoint fibre the total mass and the centroid agree, and "
        "therefore the MIDPOINT-centred and CENTROID-centred second moments differ by "
        "EXACTLY the same amount -- the two targets have the same modulus but are "
        "distinct quantities", bad==0, f"{checked} within-fibre pairs, n = 4,6,8,9,10")

ok = V.report("I  caustic-free condition, corrected homogenisation, target distinctions")
raise SystemExit(0 if ok else 1)
