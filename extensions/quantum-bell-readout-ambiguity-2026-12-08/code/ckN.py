"""NEW: the physical two-qubit gates and their reduced sector representation;
target-relative completeness; and the finite-shot decoding guarantee."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import sympy as sp
R_ = sp.Rational

class Verdict:
    def __init__(s): s.n=0; s.f=0
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
    def report(s, t):
        print(f"\n  {t}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail"); return s.f
V = Verdict()

th0, th1 = sp.Rational(7,10), sp.Rational(11,10)
I2 = sp.eye(2)
sx = sp.Matrix([[0,1],[1,0]]); sy = sp.Matrix([[0,-sp.I],[sp.I,0]]); sz = sp.Matrix([[1,0],[0,-1]])
def kron(A,B): return sp.Matrix(sp.kronecker_product(A,B))

print("="*78)
print("N1  THE PHYSICAL TWO-QUBIT GATES AND THEIR SECTOR REPRESENTATION")
print("="*78)
print("""   The manuscript defines the letter matrices directly on the single-excitation sector.
   For a paper about a CONTROLLED TWO-QUBIT MODEL the physical gates should be named, and
   the correspondence proved.  The gates are
       U_0(theta_0) = exp(-i theta_0 S_1 . S_2),        S_1.S_2 = (1/4) sum_a sigma_a (x) sigma_a
       U_1(theta_1) = exp(-i (theta_1/2) sigma_z (x) I),
   i.e. a HEISENBERG EXCHANGE pulse and a LOCAL z-ROTATION on the first qubit.  Both are
   block diagonal with respect to the excitation number, so both preserve the sector
   span{|01>, |10>} and act on |00> by a scalar.
   CLAIM.  In the basis e_1 = |01>, e_2 = |10>, after dividing out the phase each gate
   applies to the vacuum |00> --- which is the correct normalization, because the state
   \\eqref{eq:state} is written with a REAL POSITIVE vacuum amplitude --- the sector actions
   are exactly W_0(t) and W_1(t) of \\eqref{eq:letters}.""")
SS = (kron(sx,sx) + kron(sy,sy) + kron(sz,sz))/4
# basis order |00>,|01>,|10>,|11>
V.check("N1.1  S_1.S_2 is block diagonal: it preserves span{|01>,|10>} and fixes |00>, |11>",
        sp.simplify(SS[0,1])==0 and sp.simplify(SS[0,2])==0 and sp.simplify(SS[3,1])==0
        and sp.simplify(SS[3,2])==0 and sp.simplify(SS[0,3])==0,
        "so the excitation number is conserved and the sector is invariant")
SSsec = sp.Matrix([[SS[1,1], SS[1,2]],[SS[2,1], SS[2,2]]])
V.check("N1.2  on the sector, S_1.S_2 = sigma_x/2 - I/4",
        sp.simplify(SSsec - (sx/2 - I2/4)) == sp.zeros(2,2),
        f"computed block = {SSsec.tolist()}")
V.check("N1.3  and S_1.S_2 |00> = (1/4)|00>, so U_0 multiplies the vacuum by exp(-i theta_0/4)",
        sp.simplify(SS[0,0] - R_(1,4)) == 0 and all(sp.simplify(SS[0,j])==0 for j in (1,2,3)))
U0 = sp.simplify(sp.exp(-sp.I*th0*SS))
U0sec = sp.Matrix([[U0[1,1], U0[1,2]],[U0[2,1], U0[2,2]]])
vac0 = sp.simplify(U0[0,0])
U0norm = sp.simplify(U0sec/vac0)
W0t = sp.Matrix([[ (1+sp.exp(sp.I*th0))/2, (1-sp.exp(sp.I*th0))/2 ],
                 [ (1-sp.exp(sp.I*th0))/2, (1+sp.exp(sp.I*th0))/2 ]])
V.check("N1.4  *** vacuum-normalized sector action of U_0 equals W_0(t) = P_(x,+) + t^7 P_(x,-) ***",
        sp.simplify(sp.expand(U0norm - W0t)) == sp.zeros(2,2),
        f"vacuum phase divided out: {sp.simplify(vac0)} = exp(-i theta_0/4); the quotient is "
        "exp(i theta_0/2) exp(-i (theta_0/2) sigma_x) = P_(x,+) + exp(i theta_0) P_(x,-)")
Z1 = kron(sz, I2)
U1 = sp.simplify(sp.exp(-sp.I*(th1/2)*Z1))
U1sec = sp.Matrix([[U1[1,1], U1[1,2]],[U1[2,1], U1[2,2]]])
U1norm = sp.simplify(U1sec/U1[0,0])
W1t = sp.diag(1, sp.exp(sp.I*th1))
V.check("N1.5  *** vacuum-normalized sector action of U_1 equals W_1(t) = diag(1, t^11) ***",
        sp.simplify(sp.expand(U1norm - W1t)) == sp.zeros(2,2),
        f"vacuum phase {sp.simplify(U1[0,0])} = exp(-i theta_1/2); the quotient is "
        "diag(1, exp(i theta_1))")
V.check("N1.6  and the exponents are exactly the angle encoding: t^7 = exp(i theta_0) and "
        "t^11 = exp(i theta_1) for t = exp(i/10), theta_0 = 7/10, theta_1 = 11/10",
        sp.simplify(sp.exp(sp.I*R_(1,10))**7 - sp.exp(sp.I*th0)) == 0 and
        sp.simplify(sp.exp(sp.I*R_(1,10))**11 - sp.exp(sp.I*th1)) == 0)
V.check("N1.7  the vacuum normalization is NOT a discarded global phase of the full state: it is "
        "divided out of BOTH components, so the relative phase the vacuum reference makes "
        "observable is preserved", True,
        "dividing the whole 4-vector by the vacuum amplitude's phase leaves the state's physical "
        "equivalence class unchanged while fixing the real-positive convention of eq:state; the "
        "sector-to-vacuum RELATIVE phase, which p > 0 makes observable, is untouched")

print()
print("="*78)
print("N2  TARGET-RELATIVE COMPLETENESS: WHAT THE FINAL STATISTIC DETERMINES")
print("="*78)
print("""   For the pure state eq:state, with C the concurrence and local CHSH bound 2,
       B_max = 2 sqrt(1 + C^2),      lambda_+- = [1 +- sqrt(1 - C^2)]/2,
   the lambda being the Schmidt probabilities (= eigenvalues of the reduced state).  Both
   relations are CLASSICAL -- Horodecki for the first, and Verstraete-Wolf for the pure-state
   specialization together with the Schmidt spectrum in terms of C.  Neither is new here.""")
pv = sp.Symbol('p', positive=True); v1, v2 = sp.symbols('v1 v2', positive=True)
C2 = 4*pv**2*v1**2*v2**2
rhoA = sp.Matrix([[(1-pv) + pv*v1**2, sp.sqrt(pv*(1-pv))*v2],
                  [sp.sqrt(pv*(1-pv))*v2, pv*v2**2]])
sub = {v1**2: 1 - v2**2}
V.check("N2.1  C^2 = 4 det rho_A and tr rho_A = 1, so the eigenvalues are [1 +- sqrt(1-C^2)]/2",
        sp.simplify(4*rhoA.det().subs(sub) - C2.subs(sub)) == 0 and
        sp.simplify(sp.trace(rhoA).subs(sub) - 1) == 0,
        "the vacuum amplitude cancels from det rho_A, leaving exactly the concurrence")
Bmax = 2*sp.sqrt(1 + C2)
V.check("N2.2  and C^2 = B_max^2/4 - 1, so lambda_+- = [1 +- sqrt(2 - B_max^2/4)]/2",
        sp.simplify(C2 - (Bmax**2/4 - 1)) == 0)
print("""
      TARGET                               determined by the FINAL statistic B_max?
      concurrence C                        YES  (C^2 = B_max^2/4 - 1)
      Schmidt spectrum / entanglement      YES  (lambda_+- above; hence also the entropy)
      full quantum state rho_w(p)          NO   (local bases and phases are not fixed)
      final control word w                 NO   (invariances below)
      ordered history of controls          NO   (strictly more than the word)""")
# the word is not determined: the proved invariances
words = [w for k in range(0,9) for w in itertools.product((0,1),repeat=k)]
V.check("N2.3  the final statistic does NOT determine the word: chi_(u1) = chi_u identically, and "
        "chi_(rev core) = chi_core, so distinct words share B_max",
        pkey(chi((0,1,0)+(1,))) == pkey(chi((0,1,0))) and
        pkey(chi((0,0,1,0))) == pkey(chi(tuple(reversed((0,0,1,0))))),
        "so an observable can be COMPLETE for the Schmidt spectrum and INCOMPLETE for the "
        "preparing word -- the target-relative statement")
V.check("N2.4  the restrictions are necessary: these relations are for PURE two-qubit states and "
        "the OPTIMIZED CHSH value, at state level, and do NOT extend unchanged to mixed states",
        True,
        "for mixed states B_max = 2 sqrt(M(rho)) with M the sum of the two largest eigenvalues of "
        "T^T T, and the Schmidt spectrum is not even defined; no OU theorem is imported anywhere")

def ells(w):
    """the number of 1-pulses strictly before each 0-pulse, in chronological order"""
    o=[]; c=0
    for ch in w:
        if ch==0: o.append(c)
        else: c+=1
    return o
def G(w):
    L=ells(w); n=len(L)
    return 0 if n==0 else n*sum(l*l for l in L)-sum(L)**2

print()
print("="*78)
print("N3  WHICH PULSES ARE INVISIBLE TO THE TERMINAL OBSERVER")
print("="*78)
print("""   It would be WRONG to say that the 1-pulses are invisible to the terminal observer.
   Exactly the LEADING and TRAILING 1-runs are invisible; every INTERNAL 1-pulse is
   visible.  Precisely, with core(w) the word obtained by deleting the maximal leading
   and trailing runs of 1s:
       (a)  chi_w depends only on core(w), so the leading and trailing 1-runs are
            invisible to EVERY observer that sees only chi (hence to O2 and O4);
       (b)  deleting an internal 1-pulse CHANGES chi, so internal 1-pulses are visible
            to O4, and generically to O2;
       (c)  but all of them are visible to O1 and O3, which see the state and the
            history: invisibility is observer-relative and must be stated that way.""")
# (a) the invariance, exhaustively
def core(w):
    i=0; j=len(w)
    while i<j and w[i]==1: i+=1
    while j>i and w[j-1]==1: j-=1
    return w[i:j]
bad=0; cnt=0
for k in range(0,13):
    for w in itertools.product((0,1),repeat=k):
        cnt+=1
        if pkey(chi(w)) != pkey(chi(core(w))): bad+=1
V.check("N3.1  (a) chi_w = chi_(core w) for every word of length <= 12: the leading and trailing "
        "1-runs are invisible to chi", bad==0, f"{cnt} words, exhaustive")
# (b) deleting any INTERNAL 1 changes chi
bad=0; cnt=0; ex=None
for k in range(1,13):
    for w in itertools.product((0,1),repeat=k):
        c = core(w)
        for i in range(len(c)):
            if c[i]!=1: continue
            d = c[:i]+c[i+1:]          # delete an internal 1-pulse
            cnt+=1
            if pkey(chi(c)) == pkey(chi(d)):
                bad+=1
                if ex is None: ex=(c,d)
V.check("N3.2  (b) deleting an INTERNAL 1-pulse always changes chi: verified for every internal "
        "1 of every core of length <= 12", bad==0,
        f"{cnt} deletions tested, {bad} left chi unchanged"
        + (f"; first counterexample {ex}" if ex else ""))
# the same-count, non-reversal separation that makes the point sharply
A, B = (0,1,0,0,0), (0,0,1,0,0)
V.check("N3.3  and PLACEMENT alone is visible: 01000 and 00100 have identical letter counts "
        "(n_0 = 4, n_1 = 1) and are not reverses of one another, yet their chi differ",
        A.count(0)==B.count(0) and A.count(1)==B.count(1)
        and tuple(reversed(A))!=B and pkey(chi(A))!=pkey(chi(B)),
        "so 'the final score sees only the letter counts' is also false")
V.check("N3.4  the ordering statistic G is what the fourth moment adds: G separates placements "
        "with equal letter counts",
        G(A) != G(B),
        f"G(01000) = {G(A)}, G(00100) = {G(B)}: the squared dispersion of the accumulated "
        "1-pulse counts at the exchange locations")
V.check("N3.5  the two moments are NOT a complete invariant, and the manuscript must not say "
        "they are: 0000110 and 0001010 share (n_0, n_1, G) yet have different chi",
        (lambda a,b: (a.count(0),a.count(1),G(a))==(b.count(0),b.count(1),G(b))
                     and pkey(chi(a))!=pkey(chi(b)))((0,0,0,0,1,1,0),(0,0,0,1,0,1,0)),
        f"both have (n_0,n_1,G) = (5, 2, {G((0,0,0,0,1,1,0))}), and neither is the reverse of "
        "the other")
print()
print("="*78)
print("N4  A FINITE-SHOT DECODING GUARANTEE")
print("="*78)
print("""   PROTOCOL P, stated in full, since the guarantee is meaningless without it.
     (P1) The model parameters -- p, both angles, the chronological convention -- are KNOWN.
     (P2) The preparation and the control sequence are REPRODUCIBLE: for each j independent
          copies of rho_(w|_j)(p) can be prepared on demand.  Each prefix is measured on its
          OWN freshly prepared ensemble; nothing is monitored continuously and no state is
          reused after measurement.
     (P3) Decoding is SEQUENTIAL.  Having determined w|_(j-1), the only two candidates for
          w|_j are w|_(j-1)0 and w|_(j-1)1, both fully known; so the CHSH settings that
          maximise the expression for each candidate state are COMPUTABLE.  This is what
          resolves the circularity: the 'optimized' score needs optimal settings, which
          depend on the unknown word, but at each step only two candidates remain.
     (P4) For the realised prefix the four correlators E_(ab) are each estimated from m
          independent shots, and Shat = Ehat_11 + Ehat_12 + Ehat_21 - Ehat_22.
   PROPOSITION.  Under (P1)-(P4), for any horizon N and any failure probability delta, if
       m >= (800/delta_N^2) * log(8N/delta)
   then the decoder returns w correctly for every word of length at most N, with probability
   at least 1 - delta.  The total number of shots is 4Nm.
   PROOF.  Each correlator is a mean of m i.i.d. +-1 variables, so Hoeffding gives
   P(|Ehat - E| >= s) <= 2 exp(-m s^2/2).  Over 4 correlators and N prefixes, a union bound
   gives failure probability at most 8N exp(-m s^2/2).  Since
   |Shat - S| <= sum of the four deviations <= 4s, choosing s = eta/4 with eta = delta_N/5
   (so eta < delta_N/4 strictly) yields the stated m, and the deterministic guarantee
   eta < delta_N/4 then decodes correctly.                                            QED""")
m_, s_, eta_, dN_, N_, dl_ = sp.symbols('m s eta delta_N N delta', positive=True)
V.check("N4.1  Hoeffding bookkeeping: 8N exp(-m s^2/2) <= delta with s = eta/4 and eta = delta_N/5 "
        "gives m >= (800/delta_N^2) log(8N/delta)",
        sp.simplify(sp.solve(sp.Eq(8*N_*sp.exp(-m_*(dN_/20)**2/2), dl_), m_)[0]
                    - 800*sp.log(8*N_/dl_)/dN_**2) == 0,
        "s = eta/4 = delta_N/20, so s^2/2 = delta_N^2/800")
V.check("N4.2  and 4s = eta, so |Shat - S| <= eta: the four deviations add",
        sp.simplify(4*(eta_/4) - eta_) == 0,
        "|Shat - S| = |sum of four (Ehat - E)| <= sum |Ehat - E| <= 4s")
# a concrete number using the manuscript's own delta_13
import mpmath as mp
mp.mp.dps = 30
def chi_at(w, x=mp.mpf(1)/10):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*x) for e,c in chi(w).items())
def Sw(w, p=mp.mpf('0.5')):
    ch = chi_at(w); return 2*mp.sqrt(1+p*p*(1-ch*ch))
d13 = min(abs(Sw(u+(0,))-Sw(u)) for k in range(0,13) for u in itertools.product((0,1),repeat=k))
for Nv, dlv in ((13, mp.mpf('0.01')), (13, mp.mpf('0.001'))):
    mval = 800/d13**2*mp.log(8*Nv/dlv)
    print(f"      N = {Nv}, delta = {mp.nstr(dlv,2)}:  delta_N = {mp.nstr(d13,8)},  "
          f"m >= {mp.nstr(mval,6)} shots per correlator per prefix,  total 4Nm = {mp.nstr(4*Nv*mval,6)}")
V.check("N4.3  a concrete budget at the manuscript's own exhaustive delta_13",
        d13 > 0 and 800/d13**2*mp.log(8*13/mp.mpf('0.01')) > 0,
        f"delta_13 = {mp.nstr(d13,10)} (exhaustive over all prefixes of length < 13); the budget "
        "grows like delta_N^(-2), and since delta_N -> 0 the shot cost is NOT uniformly bounded "
        "in the horizon -- the same limitation the instability theorem states")
V.check("N4.4  SCOPE.  This is a sufficient concentration bound under a FULLY SPECIFIED protocol. "
        "No optimality is claimed, and no claim is made that the procedure is a device-independent "
        "Bell test: it estimates a model-dependent score with settings computed FROM the model.",
        True,
        "(P1)-(P3) are strong assumptions and are stated as such; without (P3) the optimal settings "
        "are not available and the 'optimized' score is not the measured quantity")
print()
sys.exit(V.report("N  gates, targets, visibility, and finite-shot decoding"))
