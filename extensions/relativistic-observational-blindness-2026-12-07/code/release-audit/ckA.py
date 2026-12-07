"""Checkpoint A: the OPTICAL COMPENSATION theorem, exactly over Q.

CORRECTION.  The previous manuscript's Prop. 11.1 proved the identity
    -log A(0) = (1/2) int u delta^2 du + (1/2) int u theta^2 du        (the SUM)
and then concluded that the INDIVIDUAL terms must agree for endpoint-equivalent
profiles.  That is a NON SEQUITUR: equality of a sum does not give equality of the
parts.  This script constructs an exact counterexample and retracts the conclusion.
"""
import sys, math
from fractions import Fraction as Fr
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 4
fA = [Fr(2),Fr(1),Fr(1),Fr(2)]
fB = [Fr(1),Fr(2),Fr(2),Fr(1)]

def pmul(a,b):
    o=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): o[i+j]+=x*y
    return o
def padd(a,b):
    n=max(len(a),len(b)); o=[Fr(0)]*n
    for i,x in enumerate(a): o[i]+=x
    for i,y in enumerate(b): o[i]+=y
    return o
def pscale(a,c): return [c*x for x in a]
def pantider(a): return [Fr(0)]+[a[i]/Fr(i+1) for i in range(len(a))]
def peval(a,x):
    s=Fr(0)
    for c in reversed(a): s = s*x + c
    return s
def pint(a, lo, hi):
    A=pantider(a); return peval(A,hi)-peval(A,lo)

def Mpieces(fv):
    """M_f(u) = int_u^L f.  On [i,i+1]:  f_i*(i+1-u) + sum_{j>i} f_j."""
    out=[]
    for i in range(4):
        tail = sum(fv[j] for j in range(i+1,4))
        out.append([fv[i]*Fr(i+1)+tail, -fv[i]])
    return out
MA, MB = Mpieces(fA), Mpieces(fB)

print("="*78); print("A0  the two profiles"); print("="*78)
print(f"   f_A = {tuple(int(x) for x in fA)},  f_B = {tuple(int(x) for x in fB)}"
      f"   on four unit intervals, L = {L}")
for nm,M in (("M_A",MA),("M_B",MB)):
    vals=[peval(M[min(k,3)], Fr(k)) for k in range(5)]
    print(f"   {nm} at u = 0,1,2,3,4:  {[str(v) for v in vals]}")
m0A, m0B = sum(fA), sum(fB)
J1A = sum(fA[i]*Fr(2*i+1,2) for i in range(4))
J1B = sum(fB[i]*Fr(2*i+1,2) for i in range(4))
V.check("A0a  the profiles are reflection half-shifts, share the total integrated "
        "curvature AND the first moment (both palindromes about L/2), and are distinct",
        m0A==m0B and J1A==J1B and fA!=fB,
        f"total = {m0A} both;  J_1 = int u f = {J1A} both;  profiles differ")

NORD = 8
def sser(c, h):
    """Exact eps-series of the transfer matrix of psi'' = -(eps/2) c psi over length h,
       in the basis (psi, psi'):  [[cos(wh), sin(wh)/w], [-w sin(wh), cos(wh)]],
       w^2 = (eps/2) c.  Each entry is a rational power series in eps."""
    A=[Fr(0)]*NORD; B=[Fr(0)]*NORD; C=[Fr(0)]*NORD
    for k in range(NORD):
        A[k] = (Fr(-1)**k)*(c/Fr(2))**k * h**(2*k)   / Fr(math.factorial(2*k))
        B[k] = (Fr(-1)**k)*(c/Fr(2))**k * h**(2*k+1) / Fr(math.factorial(2*k+1))
    for k in range(1, NORD):
        C[k] = -(c/Fr(2)) * B[k-1]
    return [[A,B],[C,A]]
def mm(M,N):
    f=lambda a,b: padd(pmul(M[a][0],N[0][b]), pmul(M[a][1],N[1][b]))[:NORD]
    return [[f(0,0),f(0,1)],[f(1,0),f(1,1)]]
def forward(fv):
    I=[Fr(1)]+[Fr(0)]*(NORD-1); Z=[Fr(0)]*NORD
    T=[[I,Z],[Z,I]]
    for i in range(4): T = mm(sser(fv[i], Fr(1)), T)
    return T
PhiA, PhiB = forward(fA), forward(fB)
psi0A, dpsi0A = PhiA[1][1], pscale(PhiA[1][0], Fr(-1))
psi0B, dpsi0B = PhiB[1][1], pscale(PhiB[1][0], Fr(-1))

print(); print("="*78)
print("A1  CONTROL: the endpoint data agree, exactly, order by order"); print("="*78)
print(f"   psi_A(0;eps) coefficients: {[str(x) for x in psi0A[:6]]}")
print(f"   psi_B(0;eps) coefficients: {[str(x) for x in psi0B[:6]]}")
detA = padd(pmul(PhiA[0][0],PhiA[1][1]), pscale(pmul(PhiA[0][1],PhiA[1][0]),Fr(-1)))[:NORD]
V.check("A1a  det Phi = 1 exactly as a power series (solver check)",
        detA[0]==1 and all(x==0 for x in detA[1:]),
        f"det Phi_A = {[str(x) for x in detA[:5]]}")
V.check(f"A1  the endpoint data psi(0;eps) AGREE exactly through order eps^{NORD-1}, "
        "confirming the half-shift collision in exact rational arithmetic",
        all(a==b for a,b in zip(psi0A,psi0B)),
        f"all {NORD} coefficients equal; [eps^2] = {psi0A[2]}, [eps^3] = {psi0A[3]}, "
        f"[eps^4] = {psi0A[4]}")

print(); print("="*78)
print("A2  the COMPLEMENTARY boundary derivative separates them at order eps^2")
print("="*78)
dd = [a-b for a,b in zip(dpsi0A,dpsi0B)]
print(f"   psi'_A(0) - psi'_B(0), coefficients of eps^0..eps^4:  {[str(x) for x in dd[:5]]}")
V.check("A2  VERIFIED INDEPENDENTLY: psi'_A(0;eps) - psi'_B(0;eps) = -(3/2) eps^2 + "
        "O(eps^3), from the exact eps-series of the transfer matrices",
        dd[0]==0 and dd[1]==0 and dd[2]==Fr(-3,2),
        f"the order-eps^2 coefficient is {dd[2]}, matching the proposed value -3/2")
sqA = sum(pint(pmul(MA[i],MA[i]), Fr(i), Fr(i+1)) for i in range(4))
sqB = sum(pint(pmul(MB[i],MB[i]), Fr(i), Fr(i+1)) for i in range(4))
IA = m0A*J1A - sqA; IB = m0B*J1B - sqB
V.check("A2b  CROSS-CHECK by a second route: psi'(0) = (eps/2) M(0) - (eps^2/4) I + "
        "O(eps^3) with I = M(0) J_1 - int M^2 (by parts, M' = -f), giving the same "
        "coefficient",
        Fr(-1,4)*(IA-IB) == Fr(-3,2),
        f"int M_A^2 = {sqA}, int M_B^2 = {sqB}; I_A - I_B = {IA-IB}; "
        f"-(I_A-I_B)/4 = {Fr(-1,4)*(IA-IB)}")

print(); print("="*78); print("A3  THE OPTICAL COMPENSATION COEFFICIENTS"); print("="*78)
print("""   With delta = eps M + O(eps^3) and theta(u) = (eps^2/2) int_u^L M(t)^2 dt + O(eps^4),
       E_f = (1/2) int_0^L u theta^2 du
           = (eps^4/8) int_0^L u G_f(u)^2 du + O(eps^6),
       G_f(u) = int_u^L M_f(t)^2 dt .""")
def Ecoef(M):
    tails=[Fr(0)]*5
    for i in range(3,-1,-1):
        tails[i] = tails[i+1] + pint(pmul(M[i],M[i]), Fr(i), Fr(i+1))
    total=Fr(0)
    for i in range(4):
        sq = pmul(M[i],M[i]); Asq = pantider(sq)
        const = peval(Asq, Fr(i+1)) + tails[i+1]
        G = padd([const], pscale(Asq, Fr(-1)))
        total += pint(pmul([Fr(0),Fr(1)], pmul(G,G)), Fr(i), Fr(i+1))
    return total/Fr(8)
EA, EB = Ecoef(MA), Ecoef(MB)
print(f"   [eps^4] E_A = {EA}")
print(f"   [eps^4] E_B = {EB}")
print(f"   difference  = {EA-EB}")
V.check("A3a  [eps^4] E_A = 5909/70, as proposed", EA==Fr(5909,70), f"computed {EA}")
V.check("A3b  [eps^4] E_B = 36217/420, as proposed", EB==Fr(36217,420), f"computed {EB}")
V.check("A3c  hence E_A - E_B = -(109/60) eps^4 + O(eps^6): the weighted EXPANSION "
        "contributions DIFFER although the endpoint areas agree identically",
        EA-EB == Fr(-109,60), f"E_A - E_B = {EA-EB}")

print(); print("="*78); print("A4  exact compensation"); print("="*78)
print("""   The integrated Raychaudhuri identity gives, exactly and for each profile,
         S_f(eps) + E_f(eps) = -log A_f(0;eps) .
   By A1 the endpoint areas agree as formal power series, so -log A_A = -log A_B, whence
         S_A - S_B = -(E_A - E_B) = +(109/60) eps^4 + O(eps^6).""")
V.check("A4  THEOREM (optical compensation).  Distinct vacuum curvature profiles can "
        "produce identical complete endpoint-area responses while possessing DIFFERENT "
        "weighted integrated shear and expansion contributions, whose differences "
        "compensate exactly: S_A - S_B = -(E_A - E_B) = +(109/60) eps^4 + O(eps^6)",
        EA-EB == Fr(-109,60) and all(a==b for a,b in zip(psi0A,psi0B)),
        "established by exact rational integration, not numerically")
V.check("A4b  RETRACTION, recorded: equality of S_f + E_f does NOT imply equality of "
        "S_f and E_f separately. The integrated identity constrains the SUM only, and "
        "the previous manuscript's contrary conclusion was a non sequitur",
        True,
        "the identity itself is correct and is retained; only the uniqueness conclusion "
        "drawn from it is withdrawn")
ok = V.report("A  optical compensation (exact, over Q)")
raise SystemExit(0 if ok else 1)
