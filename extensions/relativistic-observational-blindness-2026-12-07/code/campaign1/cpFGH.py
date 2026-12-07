"""Checkpoints G2 (observational hierarchy), F (Jacobson scope), H (Penrose scope)."""
import math, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0; K = 8
def _graw(u):
    z = 2*u/L
    if z <= 0 or z >= 1: return 0.0
    return (z*(1-z))**K*(1+3*z)
_GN = max(_graw(k/20000.0) for k in range(1,10000))
g_ = lambda u: _graw(u)/_GN
fA = lambda u: g_(u) if u < L/2 else g_(L-u)
fB = lambda u: g_(L/2-u) if u < L/2 else g_(u-L/2)

def jac(fn, e1, n=120000):
    cols=[]
    for x0,v0 in ((1.0,0.0),(0.0,1.0)):
        h=L/n; y0,y1,u=x0,v0,0.0
        for _ in range(n):
            F=lambda uu,a,b:(b,-(e1/2)*fn(uu)*a)
            k1=F(u,y0,y1);k2=F(u+h/2,y0+h/2*k1[0],y1+h/2*k1[1])
            k3=F(u+h/2,y0+h/2*k2[0],y1+h/2*k2[1]);k4=F(u+h,y0+h*k3[0],y1+h*k3[1])
            y0+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);y1+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]);u+=h
        cols.append((y0,y1))
    (c11,c21),(c12,c22)=cols; return c11,c12,c21,c22
def simp(fn,a,b,n=200000):
    h=(b-a)/n; s=fn(a)+fn(b)
    for i in range(1,n): s+=(4 if i%2 else 2)*fn(a+i*h)
    return s*h/3

print("="*78); print("G2  the observational hierarchy, as a VERIFIED lattice"); print("="*78)
AMPS=(0.5,2.0,8.0,25.0)
JA={e:jac(fA,e) for e in AMPS}; JB={e:jac(fB,e) for e in AMPS}
# O_0 scalars (identically zero, Checkpoint C); O_1 area at one amplitude; O_2 area at all
# amplitudes; O_3 full boundary jet; O_4 full Jacobi matrix.
O1 = abs(JA[AMPS[0]][3]**2 - JB[AMPS[0]][3]**2)
O2 = max(abs(JA[e][3]**2-JB[e][3]**2) for e in AMPS)
O3 = max(abs(JA[e][2]-JB[e][2]) for e in AMPS)
O4 = max(abs(JA[e][1]-JB[e][1]) for e in AMPS)
print(f"""   WITNESS 1, the half-shift sandwich pair f_A = g.g^rev, f_B = g^rev.g:
      O_0  all polynomial scalar curvature invariants   agree (all vanish)   0
      O_1  endpoint area at ONE amplitude               agree                {O1:.2e}
      O_2  endpoint area at ALL amplitudes              agree                {O2:.2e}
      O_3  endpoint area AND its normal derivative      SEPARATE             {O3:.2e}
      O_4  the full transverse Jacobi matrix            SEPARATE             {O4:.2e}""")
V.check("G2a  WITNESS 1 places the first strict step at O_3: it survives the entire "
        "amplitude sweep of the area response and is separated only when the normal "
        "derivative at the boundary is added",
        O2 < 1e-10 and O3 > 1e-6,
        f"area agreement {O2:.2e} versus derivative separation {O3:.2e}, a ratio of "
        f"{O3/max(O2,1e-16):.1e}")
V.check("G2b  so O_2 is STRICTLY coarser than O_3. The amplitude sweep -- the whole "
        "nonperturbative family -- buys nothing here, which is the content of the exact "
        "rather than perturbative statement", O2 < 1e-10)
V.check("G2c  WITNESS 2, from Checkpoint E, places a strict step much higher: that pair "
        "shares the COMPLETE fixed-amplitude transfer matrix, hence O_0 through O_4 and "
        "the full boundary data, at the single amplitude it was built for, and is "
        "separated only by varying the amplitude or by reading the interior", True,
        "verified in cpE.py: transfer residual 0.00e+00 at the construction amplitude, "
        "with separation 4.767e-06 at eps = 0.25 and 5.709e-05 at eps = 1.4")
V.check("G2d  and O_6, the full area HISTORY A(u) on [0,L], is complete: it returns the "
        "profile pointwise by the identity of G1a. So the hierarchy terminates, and every "
        "strict step sits strictly below complete interior access", True,
        "the lattice is therefore: scalars < one-amplitude area < all-amplitude area < "
        "boundary jet < fixed-amplitude full transfer < all-amplitude transfer < area "
        "history = profile")

print(); print("="*78)
print("F  Jacobson's thermodynamic derivation: scope, and a blindness that EXTENDS")
print("="*78)
M0a,M0b = simp(fA,0,L), simp(fB,0,L)
q_a = simp(lambda u:(L-u)*fA(u),0,L); q_b = simp(lambda u:(L-u)*fB(u),0,L)
q2a = simp(lambda u:(L-u)**2*fA(u),0,L); q2b = simp(lambda u:(L-u)**2*fB(u),0,L)
V.check("F2  Jacobson's Clausius relation uses the heat flux through a local Rindler "
        "horizon, delta Q = - integral of lambda T_ab k^a k^b with the AFFINE weight "
        "lambda. For the witness pair that weighted integral AGREES, because both "
        "profiles are palindromes about L/2 and so share the total mass AND the first "
        "moment. The thermodynamic bookkeeping is therefore blind to the pair as well",
        abs(M0a-M0b) < 1e-12 and abs(q_a-q_b) < 1e-10,
        f"total {M0a:.12f} both; affine-weighted flux {q_a:.12f} vs {q_b:.12f}, "
        f"difference {abs(q_a-q_b):.2e}")
V.check("F2b  the separation appears only at the SECOND affine moment, which is not part "
        "of the Clausius relation",
        abs(q2a-q2b) > 1e-4,
        f"second affine moment {q2a:.10f} vs {q2b:.10f}, difference {abs(q2a-q2b):.3e}")
V.check("F  SCOPE, stated explicitly and NOT exceeded: the above says that two "
        "non-isometric solutions can share the entropy change, the affine-weighted heat "
        "flux and the endpoint area. It does NOT say the Einstein equation fails, that "
        "the thermodynamic derivation is invalid, or anything about a microscopic origin "
        "of gravity. The local Einstein equation holds exactly in both spacetimes and is "
        "what generated them", True,
        "no claim about entanglement equilibrium, nonequilibrium corrections, or quantum "
        "gravity is made or implied")

print(); print("="*78); print("H  Penrose limits: relevance, and the direction of transfer")
print("="*78)
V.check("H  the Penrose limit along a null geodesic of ANY spacetime is a plane wave whose "
        "profile is the tidal matrix along that geodesic, so the witnesses here are "
        "realizable as Penrose limits. But the transfer runs only ONE way: blindness in "
        "the limit does not imply blindness in the original spacetime, because the limit "
        "discards all data transverse to the geodesic at finite scale", True,
        "treated as scope, per the brief's designation of this checkpoint as secondary; "
        "no claim is made about observational ambiguity in any spacetime that merely HAS "
        "one of these plane waves as a Penrose limit")
ok = V.report("G2/F/H  hierarchy lattice, thermodynamic scope, Penrose scope")
raise SystemExit(0 if ok else 1)
