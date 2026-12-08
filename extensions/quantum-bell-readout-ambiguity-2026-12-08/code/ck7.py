"""Task 7: audit of the reported 5.734e-09 rad quantity, and its certified replacement."""
import sys, os, itertools, math, cmath, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import mpmath as mp
mp.mp.dps = 40
V = Verdict()
A_, B_ = 7, 11
TH0, TH1 = mp.mpf(7)/10, mp.mpf(11)/10
P = mp.mpf('0.5')

print("="*78)
print("7  AUDIT OF THE REPORTED 5.734e-09 RAD QUANTITY")
print("="*78)
print("""   LOCATED.  Campaign II, code/ckIJ.py, assertion J2.2, printed as
       "the resolution requirement: eps must beat 2^(-N/2)/(C N).  At N = 40 that is
        already 5.734e-09 radians"
   with C = 4.1581 taken from assertion J2.1.  The two ingredients come from DIFFERENT
   computations in that script:
     J1  the spherical-cap pigeonhole bound  min_(w != v, |w|=|v|=N) D <= 2 * 2^(-N/2),
         a PROVED upper bound on the MINIMUM over all pairs at length N;
     J2  C := max over a SAMPLE of 40 random words at each N in {4, 8, 12, 16} and
         eps in {1e-6, 1e-7} of  D(psi_w(x), psi_w(x+eps)) / (N eps).
   The quoted number is their quotient evaluated at N = 40.""")
RECOMP = mp.mpf(2)**mp.mpf(-40.0/2) / (mp.mpf('4.1581')*40)
V.check("7.1  the arithmetic is reproduced: 2^(-40/2)/(4.1581*40) = 5.734e-09",
        abs(RECOMP - mp.mpf('5.734e-9')) < mp.mpf('1e-12'),
        f"recomputed at 40 digits: {mp.nstr(RECOMP,10)}")
print("""
   THE EIGHT ITEMS THE BRIEF ASKS FOR.
   (1) PARAMETER PERTURBED.  Not an angle.  The script perturbs the COMMON COUPLING
       SCALE x in t = exp(ix), via tt = exp(i(0.1 + eps)).  Since theta_0 = 7x and
       theta_1 = 11x, a shift eps in x shifts BOTH pulse angles, by 7 eps and 11 eps.  So
       the number is a tolerance on x, and calling it an angle tolerance in radians
       overstates it by a factor of 7 or 11 depending on which angle is meant.  It is also
       a SINGLE common perturbation, not independent per-gate error.
   (2) WORD OR PAIR.  Neither consistently.  C is a per-WORD Lipschitz ratio, maximised
       over 40 RANDOMLY DRAWN words at each length.  The 2^(-N/2) factor is about the
       closest PAIR among all 2^N words.  The quotient therefore mixes a sampled per-word
       quantity with a bound on a global pairwise minimum.
   (3) MEANING OF N = 40.  Schedule length.  But C was measured only up to N = 16, so the
       N = 40 figure is an EXTRAPOLATION of the measured constant, not a measurement.
   (4) OBSERVABLE AND PROTOCOL.  The half-trace-norm distance between the two-component
       SECTOR states psi_w, not between the dressed states rho_w(p), and no measurement
       protocol is specified at all.
   (5) ERROR CRITERION.  Informal: "eps must beat" the packing scale.  No decoding rule, no
       threshold, no failure probability.
   (6) PERTURBATION NORM.  eps is an absolute shift of x; the response is a trace distance.
   (7) STATUS.  NOT a certified bound and NOT an empirical minimum over length-40 words.
       It is a heuristic quotient of a proved bound and an extrapolated sampled constant.
   (8) NECESSARY, SUFFICIENT OR ILLUSTRATIVE.  Illustrative only.  It is not sufficient --
       no decoding guarantee follows from it.  It is not necessary for anything proved
       here: the decoder of Task 4 needs the margin delta_N, a different quantity in
       different units (Bell score, not radians).""")
# (1) the factor-7/11 point, and a CERTIFIED Lipschitz constant
print("""
   RECOMPUTATION WITH A CERTIFIED CONSTANT.  The sampled C can be replaced by a proved one.
   W_0(x) = P_(x,+) + e^(i a x) P_(x,-) has dW_0/dx = i a e^(iax) P_(x,-), of operator norm
   exactly a; likewise b for W_1.  Differentiating the product of N unitaries and using
   ||.|| <= 1 for each factor gives  ||d psi_w/dx|| <= sum_j (rate of letter j) <= max(a,b) N,
   and for unit vectors the trace distance is at most the Euclidean distance.  Hence
       D(psi_w(x), psi_w(x+eps))  <=  11 N eps     for every word,  CERTIFIED.
   The sampled 4.1581 is consistent with, and well below, this bound.""")
def psi_sector(w, x):
    v = [mp.mpc(0), mp.mpc(1)]
    e0 = mp.exp(1j*A_*x); e1 = mp.exp(1j*B_*x)
    for ch in w:
        if ch == 0:
            s0 = (v[0]+v[1])/2; s1 = (v[0]-v[1])/2
            v = [s0+e0*s1, s0-e0*s1]
        else:
            v = [v[0], e1*v[1]]
    return v
def tdist2(a, b):
    ov = abs(a[0].conjugate()*b[0] + a[1].conjugate()*b[1])
    return mp.sqrt(max(mp.mpf(0), 1-ov*ov))
rng = random.Random(20261208)
x0 = mp.mpf(1)/10
worst = mp.mpf(0); rows = []
for N in (4, 8, 12, 16, 24, 40):
    ws = [tuple(rng.randrange(2) for _ in range(N)) for _ in range(40)]
    for eps in (mp.mpf('1e-6'), mp.mpf('1e-7')):
        d = max(tdist2(psi_sector(w,x0), psi_sector(w,x0+eps)) for w in ws)
        r = d/(N*eps); worst = max(worst, r)
        rows.append((N, eps, d, r))
print("      N      eps        max sector shift (sampled)     shift/(N eps)     certified bound 11")
for N, e, d, r in rows:
    if e == mp.mpf('1e-6'):
        print(f"    {N:>3}   {mp.nstr(e,2):>8}   {mp.nstr(d,12):>24}   {mp.nstr(r,8):>14}          11")
V.check("7.2  the CERTIFIED Lipschitz bound D <= 11 N eps holds on every sampled word, including "
        "at N = 24 and N = 40 where Campaign II never measured", worst <= 11,
        f"largest sampled ratio {mp.nstr(worst,8)} against the certified 11; Campaign II's C = 4.1581 "
        "is a SAMPLED maximum over N <= 16 and is not a bound on anything")
V.check("7.3  with the certified constant the figure changes: 2^(-20)/(11*40) = "
        f"{mp.nstr(mp.mpf(2)**mp.mpf(-20)/(11*40),8)} rather than 5.734e-09",
        abs(mp.mpf(2)**mp.mpf(-20)/(11*40) - RECOMP) > mp.mpf('1e-10'),
        f"a factor {mp.nstr(RECOMP/(mp.mpf(2)**mp.mpf(-20)/(11*40)),6)} smaller.  Neither version is "
        "a certified requirement for anything; replacing a sampled constant by a proved one does "
        "not repair the quantity's interpretation.")
V.check("7.4  and the perturbation is in x, so the corresponding PULSE-ANGLE tolerances are "
        f"7 and 11 times larger: {mp.nstr(7*RECOMP,6)} and {mp.nstr(11*RECOMP,6)} rad", True,
        "quoting the x-tolerance as an angle tolerance conflates three different numbers")

print()
print("  7.5  WHY THE 'COST OF BEATING THE LOSS' READING IS UNSUPPORTED")
print("""   The Bell readout's losses in this model are EXACT COINCIDENCES, not near-coincidences:
       chi_(u1) = chi_u          IDENTICALLY in Q[T,1/T]   (Task 4, part (i))
       chi_(core^rev) = chi_core IDENTICALLY                (Campaign II, C5)
   For an exact equality there is no precision at which the two become distinguishable: no
   measurement of THAT SCALAR, however precise, separates them.  Precision is therefore not
   the currency of this loss, and a radian tolerance cannot be "the cost of beating" it.
   THE CORRECT DISTINCTIONS, which the manuscript must make:
     (a) An exact collision of a terminal scalar cannot be resolved by measuring that same
         scalar more precisely -- at any precision.
     (b) What CAN change the observational equivalence relation is a different or larger
         observation: the prefix history (Task 4) or an amplitude-indexed response (Task 3).
     (c) Finite-precision requirements then belong to THAT enlarged protocol.  For the
         prefix history the requirement is the Task 4 guarantee eta < delta_N/4, in units of
         the Bell score, together with the separate gate-calibration bound below.""")
# the certified replacement: the two finite-horizon requirements
def chi_at(w, x=x0):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*x) for e,c in chi(w).items())
def Sw(w, p=P, x=x0):
    ch = chi_at(w,x); return 2*mp.sqrt(1+p*p*(1-ch*ch))
dn = {}
for N in range(1, 14):
    dn[N] = min(abs(Sw(u+(0,))-Sw(u)) for k in range(0,N) for u in itertools.product((0,1),repeat=k))
print("""
   GATE-CALIBRATION BOUND, derived separately as the brief requires.  A shift eps in x moves
   every score by at most
       |dS| <= |dS/d chi| |d chi| <= p^2 * 4 |d V_1| <= 4 p^2 * 11 N eps = 44 p^2 N eps,
   using |dS/d chi| = 2p^2|chi|/S <= p^2 (since S >= 2, |chi| <= 1) and |d chi| <= 4|dV_1|.
   Combining with the Task 4 threshold, correct decoding at horizon N is guaranteed when
       44 p^2 N eps < delta_N / 4,     i.e.    eps < delta_N / (176 p^2 N).""")
print("      N     delta_N (exhaustive)     certified gate tolerance eps at p = 1/2")
badL = 0
for N in (4, 8, 12, 13):
    tol = dn[N]/(176*P*P*N)
    print(f"    {N:>3}    {mp.nstr(dn[N],14):<22}   {mp.nstr(tol,8)}")
    # verify the derived score-Lipschitz bound empirically
    for w in [tuple(rng.randrange(2) for _ in range(N)) for _ in range(40)]:
        e = mp.mpf('1e-8')
        if abs(Sw(w,P,x0+e)-Sw(w,P,x0)) > 44*P*P*N*e*mp.mpf('1.0000001'): badL += 1
V.check("7.6  the score-Lipschitz bound |dS| <= 44 p^2 N eps holds on every word sampled",
        badL == 0, "so the gate-calibration tolerance above is a genuine sufficient condition, "
        "unlike the audited quantity")
V.check("7.7  RECOMMENDATION.  Remove 5.734e-09 from the main claims; keep the calculation and "
        "this correction in the ledger.  Replace it with the two Task 4/7.6 requirements, which "
        "are certified and attached to a stated protocol.", True,
        f"at N = 13 the certified requirements are eta < delta_13/4 = "
        f"{mp.nstr(dn[13]/4,8)} in Bell-score units and eps < {mp.nstr(dn[13]/(176*P*P*13),8)} in x")
V.check("7.8  and the phrase 'minimum over all words of length 40' must not be used: nothing at "
        "length 40 was minimised.  delta_N is exhaustive only for N <= 13.", True,
        f"delta_13 = {mp.nstr(dn[13],14)} over {sum(2**k for k in range(13))} prefixes")
print()
sys.exit(V.report("7  precision audit"))
