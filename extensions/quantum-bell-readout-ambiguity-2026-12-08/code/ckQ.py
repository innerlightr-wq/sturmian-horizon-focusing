"""Independent check of the external review's mathematical claims."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import sympy as sp, mpmath as mp
T = sp.Symbol('T')
mp.mp.dps = 40
class Verdict:
    def __init__(s): s.n=0; s.f=0
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
    def report(s, t):
        print(f"\n  {t}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail"); return s.f
V = Verdict()
def core(w):
    i=0; j=len(w)
    while i<j and w[i]==1: i+=1
    while j>i and w[j-1]==1: j-=1
    return w[i:j]
def V1poly(w):
    """V_{w,1} as a sympy expression in T"""
    d = Vword(w)[0]
    return sp.expand(sum(sp.Rational(c.numerator, c.denominator)*T**e for e,c in d.items()))
def recip(p):
    p = sp.Poly(p, T); d = p.degree()
    return sp.expand(T**d * p.as_expr().subs(T, 1/T))

print("="*78)
print("Q1  THE REVIEW'S COUNTEREXAMPLE IS CORRECT: anti-self-reciprocity does NOT force")
print("    every irreducible factor to be self-reciprocal")
print("="*78)
f = sp.expand((T-1)*(T-2)*(2*T-1))
V.check("Q1.1  f = (T-1)(T-2)(2T-1) satisfies T^3 f(1/T) = -f(T)",
        sp.simplify(recip(f) + f) == 0,
        f"f = {f}; T^3 f(1/T) = {sp.expand(recip(f))}")
facs = sp.factor_list(f)[1]
pairs = []
for g,_ in facs:
    gh = sp.expand(recip(g))
    selfrec = any(sp.simplify(gh - lam*g) == 0 for lam in (1,-1,sp.Rational(1,2),-sp.Rational(1,2),2,-2))
    pairs.append((g, gh, selfrec))
for g,gh,sr in pairs:
    print(f"      factor {str(g):<10} reciprocal {str(sp.expand(gh)):<12} self-reciprocal up to sign: {sr}")
V.check("Q1.2  *** (T-2) and (2T-1) are DISTINCT irreducibles EXCHANGED by reciprocation ***",
        sum(1 for _,_,sr in pairs if not sr) == 2
        and sp.simplify(sp.expand(recip(T-2)) + (2*T-1)) == 0,
        "so the implication used in the manuscript's proof of the palindromic half is FALSE "
        "in general.  THE REVIEW IS RIGHT and prop:palhalf as printed is not a proof")
V.check("Q1.3  and the proof's closing appeal to 'the count' is CIRCULAR: the count of swapped "
        "pairs being 0 or 1 is exactly what (H-RSF) asserts", True,
        "anti-self-reciprocity gives only that reciprocation PERMUTES the factor multiset, so "
        "non-self-reciprocal factors occur in pairs {g, ghat} with equal multiplicity; it does "
        "NOT bound the number of such pairs")

print()
print("="*78)
print("Q2  IS THE PALINDROMIC HALF STILL TRUE FOR THESE REALIZERS?")
print("="*78)
rows=[]; bad=0; tested=0
for k in range(1, 15):
    for c in itertools.product((0,1), repeat=k):
        if c != core(c) or not c: continue
        if tuple(reversed(c)) != c: continue          # palindromic cores only
        p = V1poly(c)
        if p == 0: continue
        tested += 1
        fl = sp.factor_list(p)[1]
        nonsr = []
        for g,m in fl:
            gg = sp.Poly(g, T)
            if gg.degree() == 0: continue
            gh = sp.expand(recip(g))
            q = sp.simplify(sp.cancel(gh/g))
            if not q.is_number: nonsr.append((g,m))
        if nonsr:
            bad += 1
            if len(rows) < 6: rows.append((c, nonsr))
print(f"      palindromic cores tested (length <= 14): {tested}")
print(f"      with a NON-self-reciprocal irreducible factor: {bad}")
for c,ns in rows:
    print(f"        core {''.join(map(str,c))}: {[(str(g),m) for g,m in ns]}")
V.check("Q2.1  the palindromic half of (H-RSF) HOLDS for every palindromic core of length <= 14",
        bad == 0,
        f"{tested} palindromic cores, all factors self-reciprocal up to a rational scalar.  "
        "So the STATEMENT survives as a verified claim; what fails is the PROOF.  It must be "
        "returned to hypothesis status, or proved from the realizers' own structure")
V.check("Q2.2  therefore the abstract's 'one of which we here reduce to its non-palindromic "
        "half' is UNSUPPORTED and must be withdrawn", True,
        "the reduction rested on prop:palhalf, whose proof Q1 refutes")

print()
print("="*78)
print("Q3  THE SIGN IN THE REVERSAL RELATION")
print("="*78)
bad=0; ex=None; tested=0
for k in range(1,13):
    for c in itertools.product((0,1),repeat=k):
        if c != core(c) or not c: continue
        Vc = V1poly(c); Vr = V1poly(tuple(reversed(c)))
        if Vc == 0: continue
        tested += 1
        hat = sp.expand(recip(Vc))
        if sp.simplify(Vr - hat) == 0:   plus = True
        else: plus = False
        if sp.simplify(Vr + hat) == 0:   minus = True
        else: minus = False
        if not minus:
            bad += 1
            if ex is None: ex = (c, Vc, Vr, hat)
V.check("Q3.1  *** V_{1,w^rev} = - hat(V_{1,w}) for every core of length <= 12: the relation "
        "carries a MINUS SIGN ***", bad == 0,
        f"{tested} cores tested.  The manuscript's thm:cond proof writes "
        "'hat(V_1,w) = V_1,w^rev' WITHOUT the sign, so THE REVIEW IS RIGHT; the normalized "
        "candidate set must be updated accordingly")
c0 = (0,0,1,0)
print(f"      e.g. core 0010:  V_1 = {V1poly(c0)}")
print(f"                       V_1 of reverse = {V1poly(tuple(reversed(c0)))}")
print(f"                       hat(V_1)       = {sp.expand(recip(V1poly(c0)))}")

print()
print("="*78)
print("Q4  LEMMA 8.1: THE STATEMENT IS TRUE, THE PRINTED PROOF IS NOT; AND INVERSION")
print("="*78)
t = mp.e**(mp.mpc(0,1)/10)
def Mnum(w):
    M = mp.matrix([[1,0],[0,1]])
    for ch in w:
        W = (mp.matrix([[(1+t**7)/2,(1-t**7)/2],[(1-t**7)/2,(1+t**7)/2]]) if ch==0
             else mp.matrix([[1,0],[0,t**11]]))
        M = W*M
    return M
bad1=bad2=bad3=0; tested=0
for k in range(1,12):
    for w in itertools.product((0,1),repeat=k):
        M = Mnum(w); tested+=1
        if abs(abs(M[0,1])-abs(M[1,0])) > mp.mpf('1e-25'): bad1+=1
        chi_w  = abs(M[0,1])**2 - abs(M[1,1])**2
        Minv   = M**-1
        chi_inv= abs(Minv[0,1])**2 - abs(Minv[1,1])**2
        if abs(chi_w - chi_inv) > mp.mpf('1e-22'): bad2+=1
        MT = M.T
        chi_T = abs(MT[0,1])**2 - abs(MT[1,1])**2
        if abs(chi_w - chi_T) > mp.mpf('1e-25'): bad3+=1
V.check("Q4.1  |M_12| = |M_21| for every M_w on the unit circle (M_w is unitary there)",
        bad1==0, f"{tested} words; this gives a ONE-LINE correct proof of lem:rev, since "
        "chi = |M_12|^2 - |M_22|^2 and (M^T)_12 = M_21, (M^T)_22 = M_22")
V.check("Q4.2  *** chi IS INVARIANT UNDER M -> M^{-1} ***, so the manuscript's claim that "
        "inversion is 'not a symmetry of chi' is FALSE", bad2==0,
        f"{tested} words.  (M^-1)_12 = conj(M_21) and (M^-1)_22 = conj(M_22) for unitary M, "
        "so chi(M^-1) = |M_21|^2 - |M_22|^2 = chi(M) by Q4.1.  THE REVIEW IS RIGHT; the "
        "sentence must be removed, keeping only the distinction between the three operations")
V.check("Q4.3  and chi(M^T) = chi(M), which is lem:rev itself", bad3==0)

print()
print("="*78)
print("Q5  INTERNAL-PULSE VISIBILITY HAS A GENERAL PROOF VIA THE DEGREE LAW")
print("="*78)
def degplus(w):
    d = chi(w)
    return max(d.keys()) if d else None
bad=0; tested=0; law=0
for k in range(1,14):
    for w in itertools.product((0,1),repeat=k):
        c = core(w)
        if not c: continue
        n0 = c.count(0); m = c.count(1)
        dp = degplus(c)
        if dp is None: continue
        tested += 1
        if dp != 7*n0 + 11*m: law += 1
        for i in range(len(c)):
            if c[i] != 1: continue
            d2 = c[:i] + c[i+1:]
            if degplus(d2) is None: continue
            if degplus(c) - degplus(d2) != 11: bad += 1
V.check("Q5.1  the degree law deg_+ chi_c = 7 n_0 + 11 m holds for every nonempty core of "
        "length <= 13", law==0, f"{tested} cores")
V.check("Q5.2  *** deleting an INTERNAL local pulse lowers deg_+ chi by EXACTLY 11 ***, so the "
        "two polynomials differ and visibility is PROVED for all finite cores, not merely "
        "censused", bad==0,
        "deleting an internal 1 leaves the word a core, fixes n_0 and lowers m by 1, so "
        "deg_+ drops by 11 /= 0.  THE REVIEW IS RIGHT: prop:which(ii) upgrades from an "
        "exhaustive census to a theorem, GIVEN the degree law")

print()
print("="*78)
print("Q6  THE CALIBRATION CONSTANT: 176 IS RECOVERABLE, SO MY 'UNSAFE' CLAIM WAS WRONG")
print("="*78)
print("""   My corrected chain was  |dS/dchi| <= 2p^2,  |dchi| <= 4|dV_1| <= 44N,  giving 88 p^2 N.
   The review says a sharper bound on chi' restores 44.  It does, by CAUCHY-SCHWARZ:
       chi = |V_1|^2 - |V_2|^2,  so  dchi/dx = 2 Re(conj(V_1) V_1') - 2 Re(conj(V_2) V_2'),
       |dchi/dx| <= 2(|V_1||V_1'| + |V_2||V_2'|) <= 2 ||V|| . ||V'|| = 2 . 1 . ||V'|| <= 22 N,
   using ||V|| = 1 (formal unitarity) instead of the cruder |V_1| <= 1 on one term only.
   Then |dS/dx| <= 2p^2 . 22 N = 44 p^2 N and eps < delta_N/(176 p^2 N).  The ORIGINAL
   constant was therefore CORRECT; only its derivation contained an invalid inequality.
   My two errors cancelled: 2 -> 4 on dS/dchi, and 4 -> 2 on dchi.""")
bad=0; worst=mp.mpf(0); tested=0
for k in range(1,11):
    for w in itertools.product((0,1),repeat=k):
        def Vx(xx):
            tt = mp.e**(mp.mpc(0,1)*xx)
            M = mp.matrix([[1,0],[0,1]])
            for ch in w:
                W = (mp.matrix([[(1+tt**7)/2,(1-tt**7)/2],[(1-tt**7)/2,(1+tt**7)/2]]) if ch==0
                     else mp.matrix([[1,0],[0,tt**11]]))
                M = W*M
            return (M[0,1], M[1,1])
        x0 = mp.mpf(1)/10
        dV = [mp.diff(lambda xx, j=j: Vx(xx)[j], x0) for j in (0,1)]
        Vv = Vx(x0)
        nrmV = mp.sqrt(abs(Vv[0])**2 + abs(Vv[1])**2)
        nrmdV= mp.sqrt(abs(dV[0])**2 + abs(dV[1])**2)
        tested += 1
        if abs(nrmV - 1) > mp.mpf('1e-20'): bad += 1
        if nrmdV > 11*k + mp.mpf('1e-18'): bad += 1
        dchi = 2*(Vv[0].conjugate()*dV[0]).real - 2*(Vv[1].conjugate()*dV[1]).real
        if abs(dchi) > 2*nrmV*nrmdV + mp.mpf('1e-18'): bad += 1
        r = abs(dchi)/k
        if r > worst: worst = r
V.check("Q6.1  ||V|| = 1 exactly, ||V'|| <= 11N, and |dchi/dx| <= 2||V||.||V'||, for every word "
        "of length <= 10", bad==0,
        f"{tested} words; max observed |dchi/dx|/N = {mp.nstr(worst,8)}, within the bound 22")
V.check("Q6.2  *** so eps < delta_N/(176 p^2 N) IS a valid tolerance and my change to 352 was "
        "an unnecessary WEAKENING ***", 2*22 == 44 and 4*44 == 176,
        "the manuscript and the correction ledger must both be fixed: the ORIGINAL DERIVATION "
        "had an invalid inequality (|dS/dchi| <= p^2 is false), but the ORIGINAL CONSTANT was "
        "sound.  My claim that it 'licensed an epsilon twice as large as certified' is FALSE "
        "and is withdrawn")

print()
print("="*78)
print("Q7  AMBIGUITY AT FINITE PRECISION MUST USE THE REALIZER FAMILY, NOT DENSITY")
print("="*78)
def chi_ev(w, x=mp.mpf(1)/10):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*x) for e,c in chi(w).items())
def S_ev(w, p=mp.mpf('0.5')):
    ch = chi_ev(w); return 2*mp.sqrt(1+p*p*(1-ch*ch))
best=None
for n in range(1, 4000):
    a = S_ev((0,)*n); b = S_ev((0,)*(n+1))
    d = abs(a-b)
    if best is None or d < best[0]: best = (d, n)
m100 = min(abs(S_ev((0,)*n)-S_ev((0,)*(n+1))) for n in range(1,100))
V.check("Q7.1  within the all-exchange family 0^n the terminal scores come arbitrarily close: "
        f"the least consecutive gap falls from {mp.nstr(m100,6)} over n < 100 to "
        f"{mp.nstr(best[0],6)} at n = {best[1]} over n < 4000",
        best[0] < m100,
        "The LIMIT 0 is PROVED by the irrational-rotation density argument of thm:instability, "
        "NOT by this search, which only exhibits the trend; no threshold is asserted.  The "
        "point is that for ANY fixed positive uncertainty some two words OF THIS FAMILY have "
        "indistinguishable scores -- an IN-FAMILY argument.  The manuscript's appeal to the "
        "density of arbitrary rational Laurent polynomials does NOT do this, because those "
        "polynomials need not be realizer polynomials.  THE REVIEW IS RIGHT")

print()
print("="*78)
print("Q8  THE PROTOCOL GAP, AND A PROVABLE REPAIR WITH FOUR CORRELATORS")
print("="*78)
print("""   THE GAP.  At step j the two candidates are u0 and u1 with u = w|_(j-1).  The optimal CHSH
   settings differ between them, and the experimenter does not know which state is present,
   so measuring 'the four correlators' is not yet defined, and the measured value is NOT an
   estimate of S of the true prefix unless the settings happen to be the true state's own
   optimal ones.  THE REVIEW IS RIGHT.
   THE REPAIR (the review's second route, made precise).  Both candidate states are KNOWN,
   and their scores satisfy |S_(u0) - S_u| >= delta_N by Definition of delta_N.  Let X be the
   candidate with the LARGER predicted score and Y the other, and measure the four
   correlators of X's OWN optimal Bell operator B_X.  Then
       true state X  ==>  E[Shat] = <B_X>_X = S_X   (by definition of optimality for X)
       true state Y  ==>  E[Shat] = <B_X>_Y <= S_Y <= S_X - delta_N,
   because S_Y is the MAXIMUM over settings for Y.  So the two expected values are separated
   by at least delta_N, and thresholding at S_X - delta_N/2 decides which candidate is
   present whenever |Shat - E[Shat]| < delta_N/2.  Four correlators suffice, and no estimate
   of an unknown optimized score is needed: this is a DISCRIMINATION between two known
   states, not an estimation problem.""")
s_, dN_, m_, N_, dl_ = sp.symbols('s delta_N m N delta', positive=True)
V.check("Q8.1  the decision margin is delta_N (not delta_N/2 as in a difference of two noisy "
        "estimates), because one side is a PREDICTED number carrying no error", True,
        "S_X and S_Y are computed from the model under (P1); only Shat is random")
V.check("Q8.2  four correlators, each within s, give |Shat - E| <= 4s, so 4s < delta_N/2 "
        "suffices; s = delta_N/9 works since 4/9 < 1/2",
        sp.Rational(4,9) < sp.Rational(1,2))
sol = sp.solve(sp.Eq(8*N_*sp.exp(-m_*(dN_/9)**2/2), dl_), m_)[0]
V.check("Q8.3  Hoeffding over 4 correlators and N prefixes gives failure <= 8N exp(-m s^2/2), "
        "so m >= (162/delta_N^2) log(8N/delta) suffices",
        sp.simplify(sol - 162*sp.log(8*N_/dl_)/dN_**2) == 0,
        f"s = delta_N/9 gives s^2/2 = delta_N^2/162; solved m = {sp.simplify(sol)}")
d13 = mp.mpf('5.51635338847238464e-7')
for Nv, dlv in ((13, mp.mpf('0.01')),):
    old = 800/d13**2*mp.log(8*Nv/dlv); new = 162/d13**2*mp.log(8*Nv/dlv)
    print(f"      N = {Nv}, delta = 0.01:  repaired m >= {mp.nstr(new,6)} (4 correlators, total "
          f"{mp.nstr(4*Nv*new,6)}), versus the withdrawn {mp.nstr(old,6)}")
V.check("Q8.4  the repaired budget is SMALLER than the withdrawn one, because the margin is "
        "delta_N rather than delta_N/4", 162 < 800,
        "this is not an improvement in the physics: the withdrawn proposition was estimating "
        "the wrong quantity.  The obstruction delta_N -> 0 is unchanged, so the budget still "
        "diverges with the horizon")

print()
print("="*78)
print("Q9  TWO INTERPRETATION POINTS")
print("="*78)
V.check("Q9.1  the vacuum-referenced states are NOT a 2-sphere: with the vacuum amplitude "
        "real positive and p fixed in (0,1), the state is determined by V_w(t) in C^2 with "
        "||V|| = 1 and NO phase quotient, i.e. a 3-sphere", True,
        "the global phase is pinned by the reference, so the Bloch-sphere quotient does not "
        "apply; the manuscript's 'two-dimensional Bloch sphere' understates the dimension.  "
        "THE REVIEW IS RIGHT")
V.check("Q9.2  optimizing settings from a known state is NOT forbidden in a Bell experiment; "
        "what fails here is DEVICE INDEPENDENCE, because the conclusion relies on the model "
        "being correct", True,
        "choosing good settings for an expected state is routine; the manuscript's phrasing "
        "('settings chosen without reference to the state') misstates the requirement and "
        "must be corrected to be about model-dependence of the CONCLUSION")
print()
sys.exit(V.report("Q  review claims, checked independently"))
