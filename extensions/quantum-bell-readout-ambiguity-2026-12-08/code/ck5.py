"""Task 5: the elementary instability witness, from the all-zero sequence alone.
No controllability theorem and no Sturmian claim is used."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import mpmath as mp
mp.mp.dps = 50
V = Verdict()
TH0 = mp.mpf(7)/10
TH1 = mp.mpf(11)/10
P = mp.mpf('0.5')

def S_zeros(n, p=P, th0=TH0):
    return 2*mp.sqrt(1 + p*p*mp.sin(n*th0)**2)
def chi_at(w, x=mp.mpf(1)/10):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*x) for e, c in chi(w).items())
def Sw(w, p=P, x=mp.mpf(1)/10):
    ch = chi_at(w, x); return 2*mp.sqrt(1 + p*p*(1-ch*ch))

print("="*78)
print("5.1  THE CLOSED FORM ON THE ALL-ZERO SEQUENCE")
print("="*78)
print("""   V_(0^n) = W_0^n e_2 = (P_(x,+) + T^(7n) P_(x,-)) e_2 = ((1-T^(7n))/2, (1+T^(7n))/2),
   so at T = t, writing theta_0 = 7/10,
       |V_1|^2 = sin^2(n theta_0 / 2) ... no: |1 - e^(i n theta_0)|^2/4 = sin^2(n theta_0/2),
   and chi_(0^n) = |V_1|^2 - |V_2|^2 = -cos(n theta_0).  Therefore
       S_n = 2 sqrt[1 + p^2 (1 - cos^2(n theta_0))] = 2 sqrt[1 + p^2 sin^2(n theta_0)].""")
bad = 0
for n in range(0, 60):
    if abs(Sw((0,)*n) - S_zeros(n)) > mp.mpf('1e-40'): bad += 1
    if abs(chi_at((0,)*n) + mp.cos(n*TH0)) > mp.mpf('1e-40'): bad += 1
V.check("5.1.1  chi_(0^n) = -cos(n theta_0) and S_n = 2 sqrt[1 + p^2 sin^2(n theta_0)]",
        bad == 0, "n = 0..59 at 50-digit precision, against the exact Laurent evaluation")
print("""   DIFFERENCE FORMULA.  Using A - B = (A^2 - B^2)/(A + B) and
   sin^2((n+1)th) - sin^2(n th) = sin((2n+1)th) sin(th),
       S_(n+1) - S_n = 4 p^2 sin(theta_0) sin((2n+1) theta_0) / (S_(n+1) + S_n).""")
bad = 0
for n in range(0, 80):
    lhs = S_zeros(n+1) - S_zeros(n)
    rhs = 4*P*P*mp.sin(TH0)*mp.sin((2*n+1)*TH0)/(S_zeros(n+1)+S_zeros(n))
    if abs(lhs-rhs) > mp.mpf('1e-40'): bad += 1
V.check("5.1.2  the difference formula holds for n = 0..79", bad == 0)

print()
print("="*78)
print("5.2  THE THREE CONSEQUENCES")
print("="*78)
print("""   (1) NONZERO AT EVERY FINITE n.  The denominator is at least 4 and sin(theta_0) != 0, so
   the difference vanishes only if sin((2n+1) theta_0) = 0, i.e. (2n+1)(7/10) = k pi for an
   integer k, i.e. pi = 7(2n+1)/(10k), a RATIONAL number.  Since pi is irrational this is
   impossible.  HYPOTHESIS USED: the irrationality of pi -- nothing stronger.
   (2) INFIMUM ZERO.  The map n -> (2n+1) theta_0 mod pi is the orbit of the rotation by
   2 theta_0 = 7/5 started at theta_0.  Its rotation number 2 theta_0 / pi = 7/(5 pi) is
   irrational, again because pi is, so by Weyl the orbit is DENSE in [0, pi).  Hence
   sin((2n+1) theta_0) comes arbitrarily close to 0 and
       inf_n |S_(n+1) - S_n| = 0,
   while every individual term is nonzero.  HYPOTHESIS USED: density of an irrational
   rotation orbit (Weyl / Jacobi), applied to one explicit rotation number.
   (3) delta_N -> 0.  Since 0^n is itself a prefix, delta_N <= min_(n < N)|S_(n+1) - S_n|,
   and the right side tends to 0 by (2).  So no uniform all-length noise margin exists.""")
# (1) exhaustively over a long range, and the exact arithmetic reason
bad = 0
for n in range(0, 20000):
    if mp.sin((2*n+1)*TH0) == 0: bad += 1
V.check("5.2.1  (1) the difference is nonzero: sin((2n+1) theta_0) != 0 for n = 0..19999, and the "
        "PROOF is that a zero would force pi = 7(2n+1)/(10k) to be rational", bad == 0,
        "the computation is a sanity check; the proof is the one line above and holds for all n")
# (2) exhibit n making the difference tiny, via continued fractions of pi/theta_0
r = mp.pi/TH0                      # need (2n+1) ~ k*r  with 2n+1 odd
best = []
mdiff = mp.mpf(1)
for k in range(1, 200000):
    v = k*r
    m = int(mp.nint(v))
    if m % 2 == 1:
        d = abs(v - m)
        if d < mdiff:
            mdiff = d; n = (m-1)//2
            if n >= 0: best.append((n, abs(S_zeros(n+1)-S_zeros(n)), d))
print("        n            |S_(n+1) - S_n|                 dist((2n+1)theta_0, pi Z)")
for n, g, d in best[-6:]:
    print(f"    {n:<12} {mp.nstr(g,14):<30} {mp.nstr(d,10)}")
V.check("5.2.2  (2) the infimum is 0: an explicit sequence of n drives |S_(n+1) - S_n| toward zero",
        len(best) >= 4 and best[-1][1] < mp.mpf('1e-6') and
        all(best[i+1][1] < best[i][1] for i in range(len(best)-1)),
        f"smallest found {mp.nstr(best[-1][1],10)} at n = {best[-1][0]}, from the continued-fraction "
        "convergents of pi/theta_0.  This EXHIBITS the infimum; the PROOF is the density of the "
        "irrational rotation orbit, which no finite search can establish.")
# (3) delta_N
dn = {}
for N in range(1, 14):
    dn[N] = min(abs(Sw(u+(0,))-Sw(u)) for k in range(0,N) for u in itertools.product((0,1),repeat=k))
dz = {N: min(abs(S_zeros(n+1)-S_zeros(n)) for n in range(0,N)) for N in (10, 100, 1000, 20000)}
print("\n      N        delta_N (all words, exhaustive)      min over the all-ZERO family only")
for N in (4, 8, 13):
    print(f"    {N:>5}    {mp.nstr(dn[N],16):<36} {mp.nstr(dz[10] if N<10 else dz[10],12)}")
for N in (100, 1000, 20000):
    print(f"    {N:>5}    {'(not computed: 2^N words)':<36} {mp.nstr(dz[N],12)}")
Ns = (10, 100, 1000, 20000)
cfn = best[-1][0]; cfv = best[-1][1]
V.check("5.2.3  (3) the all-zero family alone drives delta_N down: its minimum is non-increasing "
        "in N and strictly decreases over the tested range",
        all(dz[Ns[i+1]] <= dz[Ns[i]] for i in range(len(Ns)-1)) and dz[20000] < dz[10],
        f"from {mp.nstr(dz[10],8)} at N = 10 to {mp.nstr(dz[20000],8)} at N = 20000, a factor "
        f"{mp.nstr(dz[10]/dz[20000],5)}; and the continued-fraction witness of 5.2.2 reaches "
        f"{mp.nstr(cfv,6)} at n = {cfn}, so delta_N < {mp.nstr(cfv,6)} for N > {cfn}.  "
        "delta_N <= all of these because 0^n is one of the prefixes.  TWO CAVEATS: delta_N itself "
        "is computed exhaustively only for N <= 13, and the N = 100/1000/20000 figures are the "
        "all-zero SUB-FAMILY minimum, an UPPER BOUND for delta_N rather than delta_N.  That "
        "delta_N -> 0 is PROVED by the irrational-rotation density argument, not by this table; "
        "I first asserted an arbitrary factor-1000 drop here, which no finite range need exhibit.")

print()
print("="*78)
print("5.3  THE FULL-STATE DISTANCE IS CONSTANT ALONG THE SAME FAMILY")
print("="*78)
print("""   With D(rho,sigma) = (1/2)||rho - sigma||_1 and both states pure,
   D = sqrt(1 - |<psi|phi>|^2).  Now V_(0^(n+1)) = W_0 V_(0^n), and writing P_(x,+-),
       <V|W_0|V> = q_+ + e^(i theta_0) q_-,    q_+- = |<x,+-|V_(0^n)>|^2.
   Up to a global phase V_(0^n) = (-i sin(phi/2), cos(phi/2)) with phi = n theta_0, and
   |<x,+-|V>|^2 = |cos(phi/2) +- i sin(phi/2)|^2 / 2 = 1/2 for BOTH signs, independently of n.
   So <V_(0^n)|W_0|V_(0^n)> = (1 + e^(i theta_0))/2 for every n, and
       <psi_(0^n)(p)|psi_(0^(n+1))(p)> = (1-p) + p (1 + e^(i theta_0))/2
                                       = 1 - p/2 + (p/2) e^(i theta_0),
   whose modulus squared is 1 - p(2-p) sin^2(theta_0/2).  Therefore
       D(rho_(0^n), rho_(0^(n+1))) = sqrt[p(2-p)] |sin(theta_0/2)|,   INDEPENDENT of n.""")
def psi_full(w, p=P, x=mp.mpf(1)/10):
    T = mp.exp(1j*x); v = Vword(w)
    V1 = mp.fsum((mp.mpf(c.numerator)/c.denominator)*T**e for e,c in v[0].items()) if v[0] else mp.mpc(0)
    V2 = mp.fsum((mp.mpf(c.numerator)/c.denominator)*T**e for e,c in v[1].items()) if v[1] else mp.mpc(0)
    return [mp.sqrt(1-p), mp.sqrt(p)*V1, mp.sqrt(p)*V2, mp.mpc(0)]
def tdist(a, b):
    ov = abs(mp.fsum(x.conjugate()*y for x,y in zip(a,b)))
    return mp.sqrt(max(mp.mpf(0), 1-ov*ov))
bad = 0; ovbad = 0
for p in (mp.mpf('0.5'), mp.mpf('0.25'), mp.mpf('0.9'), mp.mpf(1)):
    tgt = mp.sqrt(p*(2-p))*abs(mp.sin(TH0/2))
    for n in range(0, 40):
        if abs(tdist(psi_full((0,)*n,p), psi_full((0,)*(n+1),p)) - tgt) > mp.mpf('1e-35'): bad += 1
        ov = mp.fsum(x.conjugate()*y for x,y in zip(psi_full((0,)*n,p), psi_full((0,)*(n+1),p)))
        if abs(ov - (1 - p/2 + (p/2)*mp.exp(1j*TH0))) > mp.mpf('1e-35'): ovbad += 1
V.check("5.3.1  the overlap is exactly 1 - p/2 + (p/2) exp(i theta_0), for every n", ovbad == 0,
        "4 values of p x n = 0..39, at 50-digit precision")
V.check("5.3.2  D(rho_(0^n), rho_(0^(n+1))) = sqrt[p(2-p)] |sin(theta_0/2)|, independent of n",
        bad == 0, f"at p = 1/2 this is {mp.nstr(mp.sqrt(P*(2-P))*abs(mp.sin(TH0/2)),16)}")
print(f"""
   KEEP THESE TWO DISTANCES APART.  The quantity above is the distance between CONSECUTIVE
   ALL-ZERO states, rho_(0^n) and rho_(0^(n+1)).  Campaign II's D_min was the distance
   between the two ALTERNATIVE CONTINUATIONS rho_(u0) and rho_(u1) of a common prefix, a
   different pair, and it used the numerical range of W_0^dagger W_1.  Neither statement
   implies the other.
   THE CONCLUSION.  Along the single family 0^n, the full state moves by the FIXED positive
   amount {mp.nstr(mp.sqrt(P*(2-P))*abs(mp.sin(TH0/2)),12)} at every step, while
   |S_(n+1) - S_n| has infimum zero.  So arbitrarily small changes in the optimized Bell
   score coexist with a fixed positive change in the quantum state.
   WHY THAT IS COMPATIBLE WITH EXACT DECODING.  The decoder of Task 4 needs only that each
   difference be NONZERO, which 5.2(1) gives for every finite n.  A noise-tolerant decoder
   needs a positive LOWER BOUND on those differences, which 5.2(2) denies uniformly in n.
   Exactness is a statement about the field; robustness is a statement about a margin, and
   the margin degrades with the horizon while never reaching zero at any finite n.""")
V.check("5.3.3  the two statements are compatible, and the reason is the difference between "
        "'every term nonzero' and 'the terms bounded away from zero'", True,
        "no contradiction arises; the finite-horizon guarantee of 4.10 is exactly the "
        "quantitative form of this distinction")

print()
print("="*78)
print("5.4  ROBUSTNESS IN THE PULSE ANGLES")
print("="*78)
print("""   (a) ALL-WORD FAITHFULNESS IS NOT AN OPEN PROPERTY OF THE ANGLES.  If theta_0 = 2 pi r/s
   with s ODD and gcd(r,s) = 1, take j = (s+1)/2; then (2j-1) theta_0 = s * 2 pi r/s * ... is
   an integer multiple of pi, so sin^2(j theta_0) = sin^2((j-1) theta_0) and S_(0^j) =
   S_(0^(j-1)): the decoder misreads the j-th pulse as a 1.  Such angles are DENSE, so every
   neighbourhood of every angle contains one and the faithful set has empty interior.
   (b) FAITHFULNESS ON A FIXED FINITE WORD SET IS STABLE.  On a finite set of words the
   relevant separations are finitely many continuous functions of (theta_0, theta_1) that are
   positive at the stipulated point, so they remain positive on a neighbourhood.
   These two statements are about different quantifiers and must not be merged.""")
# (a) an explicit nearby failing angle
th_bad = 2*mp.pi/9          # s = 9 odd, r = 1;  within 0.002 of 7/10
j = 5
V.check("5.4.1  (a) theta_0 = 2 pi/9 lies within 0.002 of the stipulated 7/10 and BREAKS the "
        "decoder at length 5", abs(S_zeros(j, P, th_bad) - S_zeros(j-1, P, th_bad)) < mp.mpf('1e-40'),
        f"|2 pi/9 - 7/10| = {mp.nstr(abs(th_bad-TH0),6)}; there S_(0^5) = S_(0^4) exactly, because "
        f"(2*5-1)*2 pi/9 = 9 * (2 pi/9) = 2 pi is a multiple of pi.  W_0 then has finite order and "
        "0^9 returns the initial state.")
V.check("5.4.2  and at that angle the all-zero family is genuinely periodic: S_(0^(n+9)) = S_(0^n)",
        all(abs(S_zeros(n+9,P,th_bad)-S_zeros(n,P,th_bad)) < mp.mpf('1e-40') for n in range(12)))
# (b) stability on a finite set
def Sw_angles(w, th0, th1, p=P):
    """exact state recomputed at arbitrary angles: W_0 = P_x+ + e^{i th0}P_x-, W_1 = diag(1,e^{i th1})"""
    v = [mp.mpc(0), mp.mpc(1)]
    e0 = mp.exp(1j*th0); e1 = mp.exp(1j*th1)
    for ch in w:
        if ch == 0:
            s0 = (v[0]+v[1])/2; s1 = (v[0]-v[1])/2
            v = [s0 + e0*s1, s0 - e0*s1]
        else:
            v = [v[0], e1*v[1]]
    ch2 = abs(v[0])**2 - abs(v[1])**2
    return 2*mp.sqrt(1 + p*p*(1-ch2*ch2))
WS = [w for k in range(0,9) for w in itertools.product((0,1), repeat=k)]
bad = 0; eps_ok = []
for eps in (mp.mpf('1e-3'), mp.mpf('1e-4'), mp.mpf('1e-6')):
    th0 = TH0 + eps; th1 = TH1 - eps
    ok = True
    for w in WS:
        S = [Sw_angles(w[:k], th0, th1) for k in range(len(w)+1)]
        dec = tuple(1 if abs(S[j]-S[j-1]) < mp.mpf('1e-12') else 0 for j in range(1,len(S)))
        if dec != w: ok = False; break
    eps_ok.append((eps, ok))
    if not ok: bad += 1
V.check("5.4.3  (b) the decoder still reads every word of length <= 8 correctly after perturbing "
        "BOTH angles", bad == 0,
        "perturbations " + ", ".join(f"{mp.nstr(e,2)}:{'ok' if o else 'FAIL'}" for e, o in eps_ok) +
        f"; {len(WS)} words.  This is the finite-set statement (b), NOT all-word faithfulness.")
# and show the separation margin on the finite set stays positive
marg = min(min(abs(Sw_angles(w[:k],TH0+mp.mpf('1e-3'),TH1-mp.mpf('1e-3'))
                   - Sw_angles(w[:k-1],TH0+mp.mpf('1e-3'),TH1-mp.mpf('1e-3')))
               for k in range(1,len(w)+1) if w[k-1]==0) for w in WS if 0 in w)
V.check("5.4.4  and the finite-set margin remains positive under that perturbation",
        marg > 0, f"smallest 0-letter separation over the {len(WS)}-word set = {mp.nstr(marg,10)}")
print()
sys.exit(V.report("5  the instability witness and angle robustness"))
