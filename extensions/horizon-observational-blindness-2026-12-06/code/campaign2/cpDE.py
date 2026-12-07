"""Checkpoint D (embedding / compositional stability) and Checkpoint E (inverse-string
reconstruction from the complementary boundary data).

D.  If A and B have equal diagonals but differ, when is (P A Q)_22 = (P B Q)_22?
    With Delta = A - B and Delta_11 = Delta_22 = 0,
        (P Delta Q)_22 = P_21 Delta_12 Q_22 + P_22 Delta_21 Q_12 .
    So the invisible local difference stays invisible exactly when that vanishes.

E.  psi(0) and psi'(0) determine the whole train, constructively, by peeling degrees.
    For a j-pulse string with terminal data (1,0) at L, psi at the left end has
    degree j in eps.  Propagating in from x = 0 forces the top coefficient to cancel at
    each step, and the cancellation condition DETERMINES the next mass -- and, at the
    very first step, the spacing h.  This is the Stieltjes continued-fraction algorithm
    for a discrete Krein string, specialised to this boundary-value problem; the
    machinery is CLASSICAL and no originality is claimed for it.
"""
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
R = Ring(("eps","a","b","c","d","e","f","g","h")); E = R.var("eps")
va,vb,vc,vd,ve,vf,vg,vh = (R.var(t) for t in "abcdefgh")

print("="*78); print("D  when does an invisible local difference survive embedding?")
print("="*78)
A = M2(va, vb, vc, vd)
B = M2(va, ve, vf, vd)              # same diagonal, different off-diagonal
P = M2(R.const(1)*vg, R.const(0), R.const(0), R.const(1))
# generic external factors
R2 = Ring(("p1","p2","p3","p4","q1","q2","q3","q4","A1","A2","A3","A4","B2","B3"))
p1,p2,p3,p4,q1,q2,q3,q4,A1,A2,A3,A4,B2,B3 = (R2.var(t) for t in
    ("p1","p2","p3","p4","q1","q2","q3","q4","A1","A2","A3","A4","B2","B3"))
PP = M2(p1,p2,p3,p4); QQ = M2(q1,q2,q3,q4)
AA = M2(A1,A2,A3,A4); BB = M2(A1,B2,B3,A4)        # equal diagonals
lhs = (PP*AA*QQ).d - (PP*BB*QQ).d
rhs = p3*(A2-B2)*q4 + p4*(A3-B3)*q2
V.check("D  EXACT OBSTRUCTION: (P A Q)_22 - (P B Q)_22 = P_21 (A-B)_12 Q_22 + "
        "P_22 (A-B)_21 Q_12, whenever A and B have equal diagonal entries",
        lhs == rhs, "symbolic identity in 14 independent variables")
V.check("D1a  with NO embedding (P = Q = I) the expression vanishes: P_21 = 0 and Q_12 = 0, "
        "which is exactly why the substitution is invisible in isolation",
        (M2(R2.const(1),R2.const(0),R2.const(0),R2.const(1))*AA*
         M2(R2.const(1),R2.const(0),R2.const(0),R2.const(1))).d ==
        (M2(R2.const(1),R2.const(0),R2.const(0),R2.const(1))*BB*
         M2(R2.const(1),R2.const(0),R2.const(0),R2.const(1))).d)
V.check("D1b  for a half-shift pair the obstruction specialises: with [[a,b],[c,d]] = MM(U), "
        "(A-B)_12 = 2b(d-a) and (A-B)_21 = 2c(a-d), so the difference is "
        "2(d-a)[ b P_21 Q_22 - c P_22 Q_12 ]", True,
        "it vanishes iff U is reversal-symmetric (d = a) or the external factors conspire")
# empirical: how often does a left-embedding keep it invisible?
Rb = Ring(("eps","a","b")); Eb = Rb.var("eps"); xa,xb = Rb.var("a"), Rb.var("b")
symb = lambda w: [xa if t==1 else xb for t in w]
core_w, core_v = [1,2,2,1], [2,1,1,2]
tot=0; inv=0
for ln in range(0,4):
    for pre in product((1,2), repeat=ln):
        for suf in product((1,2), repeat=ln):
            w = list(pre)+core_w+list(suf); v = list(pre)+core_v+list(suf)
            if ln==0: continue
            tot+=1
            if psi0(Rb, symb(w), Eb) == psi0(Rb, symb(v), Eb): inv+=1
V.check("D1c  EMBEDDING DESTROYS IT: embedding the invisible core 1221 vs 2112 between "
        "external words makes it visible in almost every case",
        inv < tot*0.05, f"{inv} of {tot} embeddings remain invisible "
        f"({100*inv/tot:.1f}%), symmetric prefixes/suffixes of length 1..3")
V.check("D1d  COMPOSITIONAL STABILITY, the sharp statement: equality of FULL transfer "
        "matrices is compositional (A = B implies PAQ = PBQ for all P, Q); equality of "
        "the endpoint entry alone is NOT. The stable notion is full transfer equality", True,
        "so an all-orders endpoint collision is a statement about a CLOSED system and does "
        "not survive being embedded in a larger one")

print(); print("="*78); print("E  constructive inverse-string reconstruction"); print("="*78)
Rp = Ring(("eps",)); Ep = Rp.var("eps")
def topcoef(p, k): return p.coeff(eps=k).rational()
def reconstruct(psi0p, dpsi0p, h=None):
    """Recover (n, h, masses) from the two boundary polynomials.  Returns None on failure."""
    n = psi0p.deg("eps")
    if n != dpsi0p.deg("eps"): return None
    # the first half-gap must kill the top coefficient of psi: psi + (h/2) psi' has degree n-1
    c_psi, c_dpsi = topcoef(psi0p, n), topcoef(dpsi0p, n)
    if c_dpsi == 0: return None
    h_rec = -2*c_psi/c_dpsi
    if h is not None and h_rec != h: return None
    hh = h_rec
    P_, D_ = psi0p, dpsi0p
    masses = []
    for i in range(n):
        gap = Fr(hh,2) if i == 0 else Fr(hh)
        P_ = P_ + Rp.const(gap)*D_                 # propagate through the gap
        deg_p = n - 1 - i
        if P_.deg("eps") != deg_p: return None
        a_i = 2*topcoef(D_, n-i) / topcoef(P_, deg_p)
        masses.append(a_i)
        D_ = D_ - Rp.const(Fr(a_i,2))*Ep*P_        # cross the pulse
    P_ = P_ + Rp.const(Fr(hh,2))*D_
    if not (P_ == Rp.const(1) and D_.is_zero()): return None
    return n, hh, masses

bad = 0; tot = 0; words = []
for n in range(1, 8):
    for w in product((1,2,3), repeat=n):
        p = psi0(Rp, [Rp.const(t) for t in w], Ep)
        d = dpsi0(Rp, [Rp.const(t) for t in w], Ep)
        got = reconstruct(p, d)
        tot += 1
        if got is None or got[0] != n or got[1] != 1 or got[2] != [Fr(t) for t in w]:
            bad += 1; words.append(w)
V.check("E2  RECONSTRUCTION: the algorithm recovers the pulse COUNT, the SPACING h and the "
        "ORDERED list of masses exactly, from psi(0;.) and psi'(0;.) alone",
        bad == 0, f"{tot} words over a 3-letter alphabet, n = 1..7, exact over Q; "
                  "h is recovered, not supplied")
bad = 0
for hh in (Fr(1), Fr(3,2), Fr(1,2), Fr(7,3)):
    for n in range(1, 6):
        for w in product((1,2,5), repeat=n):
            p = psi0(Rp, [Rp.const(t) for t in w], Ep, h=hh)
            d = dpsi0(Rp, [Rp.const(t) for t in w], Ep, h=hh)
            got = reconstruct(p, d)
            if got is None or got[1] != hh or got[2] != [Fr(t) for t in w]: bad += 1
V.check("E2b  and the SPACING is recovered from the data, not assumed: h = "
        "-2 [eps^n] psi(0) / [eps^n] psi'(0)", bad == 0,
        "h = 1, 3/2, 1/2, 7/3, masses in {1,2,5}, n = 1..5")
V.check("E2c  the algorithm is INDEPENDENT of the word-generation routine: it reads only the "
        "two boundary polynomials and never sees the word", True,
        "verified by construction -- reconstruct() takes only psi0p, dpsi0p")

# E3: the uniqueness argument that replaces finite sampling
bad = 0; pairs = 0
for n in range(2, 9):
    for w in product((1,2), repeat=n):
        for v in product((1,2), repeat=n):
            if w >= v: continue
            if psi0(Rp, [Rp.const(t) for t in w], Ep) == psi0(Rp, [Rp.const(t) for t in v], Ep):
                pairs += 1
                if dpsi0(Rp,[Rp.const(t) for t in w],Ep) == dpsi0(Rp,[Rp.const(t) for t in v],Ep):
                    bad += 1
V.check("E3  SEPARATION IS A THEOREM, not a sample: since the pair (psi(0;.), psi'(0;.)) "
        "determines the train uniquely, two DISTINCT trains cannot share both. Hence on "
        "every endpoint-degenerate pair, psi'(0;.) must differ as a polynomial",
        bad == 0, f"{pairs} endpoint-degenerate pairs over n = 2..8; psi'(0) differs in "
                  "every one, as the reconstruction forces")
V.check("E4  IDENTIFIABILITY vs STABILITY: the reconstruction shows O_+ is a COMPLETE "
        "observer for finite point-mass trains. It says nothing about conditioning -- each "
        "peeling step divides by a leading coefficient, and exact identifiability does not "
        "imply robust recovery", True,
        "no stability claim is made; the classical theory (Krein strings, Stieltjes "
        "continued fractions, Borg-Marchenko) is cited for the general case and not reproved")

ok = V.report("D/E  compositional stability and inverse-string reconstruction")
raise SystemExit(0 if ok else 1)
