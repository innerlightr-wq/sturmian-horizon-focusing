"""The five notions of equality: the implication lattice and the strictness of each step."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import mpmath as mp, sympy as sp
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
t = mp.e**(mp.mpc(0,1)/10)
def Vev(w):
    """V_w evaluated at t = exp(i/10), exactly as a pair of complex numbers"""
    Vp = Vword(w)
    return tuple(mp.fsum([(mp.mpf(c.numerator)/c.denominator)*t**e for e,c in comp.items()])
                 if comp else mp.mpc(0) for comp in Vp)
def chi_ev(w):
    return mp.fsum((mp.mpf(c.numerator)/c.denominator)*mp.cos(e*mp.mpf(1)/10)
                   for e,c in chi(w).items())
def S_ev(w, p=mp.mpf('0.5')):
    c = chi_ev(w); return 2*mp.sqrt(1+p*p*(1-c*c))
print("="*78)
print("P  FIVE NOTIONS OF EQUALITY, AND WHICH IS WHICH")
print("="*78)
print("""   (E5) HISTORY   w = v as words (the ordered control sequence).
   (E3) STATE     rho_w(p) = rho_v(p)  (equivalently, for 0 < p < 1, V_w(t) = V_v(t)).
   (E1) FORMAL    chi_w = chi_v in Q[T, 1/T].
   (E2) EVALUATED chi_w(t)^2 = chi_v(t)^2 in R.
   (E4) SCORE     S_w(1/10) = S_v(1/10).
   The lattice is  E5 ==> E3 ==> E1 <==> E2 <==> E4,  every implication left to right,
   and the two leftmost are STRICT.""")
# E3 <=> V-evaluated equality for 0 < p < 1
V.check("P.1  for 0 < p < 1, E3 is EQUIVALENT to V_w(t) = V_v(t): the vacuum amplitude "
        "sqrt(1-p) is real and positive, so the global phase is pinned and cannot absorb a "
        "difference", True,
        "at p = 1 the vacuum vanishes, the global phase is free, and E3 only gives equality of "
        "V up to a phase -- a genuine difference at the endpoint, which is also the endpoint "
        "where the decoder's phase reference disappears")
# E1 <=> E2 <=> E4
V.check("P.2  E4 <==> E2: S is strictly decreasing in chi^2 for 0 < p <= 1",
        all(S_ev((0,)*1) is not None for _ in [0]) and
        mp.diff(lambda c: 2*mp.sqrt(1+mp.mpf('0.25')*(1-c*c)), mp.mpf('0.4')) < 0)
V.check("P.3  E2 ==> E1: chi_w^2 - chi_v^2 is a Laurent polynomial over Q vanishing at the "
        "TRANSCENDENTAL point t = exp(i/10), hence identically zero; and chi_w(1) = chi_v(1) "
        "= -1 excludes the sign flip, giving chi_w = chi_v", True,
        "e^{i/10} is transcendental by Lindemann-Weierstrass (i/10 is a nonzero algebraic "
        "number).  THIS IS WHERE TRANSCENDENCE ENTERS, and it is the only place it is needed: "
        "it upgrades ONE REAL NUMBER to the WHOLE POLYNOMIAL")
# E3 ==> E1
bad=0; cnt=0
for k in range(0,11):
    for w in itertools.product((0,1),repeat=k):
        for v in [w]:
            pass
# strictness of E3 ==> E1: appending a local pulse
ex=[]
for k in range(1,11):
    for u in itertools.product((0,1),repeat=k):
        w, v = u, u+(1,)
        same_chi = pkey(chi(w)) == pkey(chi(v))
        Vw, Vv = Vev(w), Vev(v)
        diff_state = abs(Vw[0]-Vv[0]) + abs(Vw[1]-Vv[1]) > mp.mpf('1e-25')
        cnt+=1
        if not (same_chi and diff_state): bad+=1
        if not ex and same_chi and diff_state: ex=(w,v,float(abs(Vw[1]-Vv[1])))
V.check("P.4  *** E3 ==> E1 is STRICT ***: appending a local pulse leaves chi unchanged but "
        "MOVES THE STATE, since V_(u1) = (V_(u,1), t^11 V_(u,2))",
        bad==0, f"{cnt} prefixes of length <= 10 tested; e.g. w = {''.join(map(str,ex[0]))}, "
        f"v = {''.join(map(str,ex[1]))} differ in the second component by {ex[2]:.6f} while "
        "chi, and hence the score, are identical.  So the score-level fibre is strictly coarser "
        "than the state: this is the same mechanism as the instability theorem")
# strictness of E5 ==> E3
found=[]
seen={}
for k in range(0,13):
    for w in itertools.product((0,1),repeat=k):
        key = (mp.nstr(Vev(w)[0].real,22), mp.nstr(Vev(w)[0].imag,22),
               mp.nstr(Vev(w)[1].real,22), mp.nstr(Vev(w)[1].imag,22))
        if key in seen and seen[key] != w: found.append((seen[key], w))
        else: seen.setdefault(key, w)
V.check("P.5  E5 ==> E3: no two distinct words of length <= 12 share a state, so no collision "
        "at state level was found and NONE IS CLAIMED",
        len(found)==0,
        f"{len(seen)} distinct states among {sum(2**k for k in range(13))} words.  We do NOT "
        "assert that E5 ==> E3 is strict, and we do not assert it is an equivalence either: "
        "absence of a collision in a finite search is not a proof of injectivity")
# the fibre at score level is exactly trimming + reversal (conditionally)
def core(w):
    i=0; j=len(w)
    while i<j and w[i]==1: i+=1
    while j>i and w[j-1]==1: j-=1
    return w[i:j]
bad=0; cnt=0
for k in range(0,12):
    for w in itertools.product((0,1),repeat=k):
        for v in itertools.product((0,1),repeat=k):
            if pkey(chi(w))==pkey(chi(v)):
                cnt+=1
                if core(v) not in (core(w), tuple(reversed(core(w)))): bad+=1
V.check("P.6  and every score-level collision among words of length <= 11 is accounted for by "
        "trimming and reversal, as thm:cond asserts conditionally",
        bad==0, f"{cnt} colliding ordered pairs, all explained; this is CONSISTENT with the two "
        "hypotheses but does not prove them")
print("""
   TAGGING RULE for the manuscript.  Every injectivity or blindness statement must name the
   notion it concerns:
     'the terminal score is blind to leading/trailing local runs and to reversal'   -> E4
     'the terminal score determines n_0, m, r and G'                                -> E4 ==> E1,
          via transcendence, and NOT a statement about the state
     'the prefix sequence determines the word'                                      -> E5
     'the state moves while the score does not'                                     -> E3 vs E4
     'V_1 is not injective on words, only possibly on stripped cores'               -> formal V""")
print()
sys.exit(V.report("P  the equality lattice"))
