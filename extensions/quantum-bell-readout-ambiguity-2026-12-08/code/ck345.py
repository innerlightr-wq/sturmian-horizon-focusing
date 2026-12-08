"""Task 3: the actual Bell response.  Task 4: the exact history decoder and its
finite-horizon error guarantee.  Task 5: the elementary instability witness."""
import sys, os, itertools, math, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp
mp.mp.dps = 40
V = Verdict()
A_, B_ = 7, 11
TH0, TH1 = mp.mpf(7)/10, mp.mpf(11)/10
def ells(w):
    out=[]; c=0
    for ch in w:
        if ch==0: out.append(c)
        else: c+=1
    return out
def G(w):
    L=ells(w); n=len(L)
    return 0 if n==0 else n*sum(l*l for l in L)-sum(L)**2

# chi_w(e^{ix}) to high precision from the EXACT Laurent coefficients
_K={}
def chi_at(w, x):
    if w not in _K: _K[w]=[(e, mp.mpf(c.numerator)/c.denominator) for e,c in chi(w).items()]
    return mp.fsum(c*mp.cos(e*x) for e,c in _K[w])
def Sw(w, p, x=mp.mpf(1)/10):
    ch = chi_at(w, x)
    return 2*mp.sqrt(1 + p*p*(1 - ch*ch))
def Sstar(p): return 2*mp.sqrt(1+p*p)
def Delta(w, p, x=mp.mpf(1)/10): return Sstar(p)**2 - Sw(w,p,x)**2

print("="*78)
print("3  TRANSLATING THE COEFFICIENTS INTO THE BELL RESPONSE")
print("="*78)
print("""   CONVENTIONS, fixed once.  In the single-excitation basis (|01>,|10>),
       W_0(T) = P_(x,+) + T^7 P_(x,-),   W_1(T) = P_(z,+) + T^11 P_(z,-) = diag(1,T^11),
       t = exp(i/10),   e_2 = (0,1)^T,
       V_w(T) = W_(w_(N-1))(T) ... W_(w_0)(T) e_2        [CHRONOLOGICAL: w_0 acts FIRST]
       |psi_w(p)> = sqrt(1-p)|00> + sqrt p [V_(w,1)(t)|01> + V_(w,2)(t)|10>]
       chi_w(T)   = V_(w,1)(T)V_(w,1)(1/T) - V_(w,2)(T)V_(w,2)(1/T) = sum_e c_e T^e
       S_w(x)     = 2 sqrt[1 + p^2(1 - chi_w(e^(ix))^2)],   S_* = 2 sqrt(1+p^2)
       Delta_w(x) = S_*^2 - S_w(x)^2 = 4 p^2 chi_w(e^(ix))^2.
   S_w is the OPTIMIZED CHSH score COMPUTED FROM THE STATE VECTOR -- not a measured value.
   The Horodecki criterion for a pure two-qubit state gives max CHSH = 2 sqrt(1 + C^2) with
   C the concurrence; here C = 2p|V_1 V_2| and |V_1|^2 + |V_2|^2 = 1, so
   C^2 = 4p^2 |V_1|^2|V_2|^2 = p^2(1 - chi^2), which is where S_w comes from.""")
# Horodecki / concurrence cross-check, independent of the chi route
def Sw_concurrence(w, p, x=mp.mpf(1)/10):
    T = mp.exp(1j*x)
    v = Vword(w)
    V1 = mp.fsum((mp.mpf(c.numerator)/c.denominator)*T**e for e,c in v[0].items()) if v[0] else mp.mpc(0)
    V2 = mp.fsum((mp.mpf(c.numerator)/c.denominator)*T**e for e,c in v[1].items()) if v[1] else mp.mpc(0)
    C = 2*p*abs(V1)*abs(V2)
    return 2*mp.sqrt(1+C*C)
bad=0; n_=0
for w in [ww for k in range(0,9) for ww in itertools.product((0,1),repeat=k)]:
    for p in (mp.mpf('0.5'), mp.mpf('0.25'), mp.mpf(1)):
        if abs(Sw(w,p)-Sw_concurrence(w,p)) > mp.mpf('1e-30'): bad+=1
        n_+=1
V.check("3.0  the chi route and the Horodecki/concurrence route give the same S_w", bad==0,
        f"{n_} (word, p) pairs at 40-digit precision; C = 2p|V_1 V_2| and p^2(1-chi^2) = 4p^2|V_1|^2|V_2|^2")
V.check("3.0b  the normalisation |V_1|^2 + |V_2|^2 = 1 holds formally, so |psi_w(p)> is a unit "
        "vector for every word",
        all(pkey(padd(pmul(Vword(w)[0],pconj(Vword(w)[0])), pmul(Vword(w)[1],pconj(Vword(w)[1]))))
            == pkey(pc(1)) for w in [ww for k in range(0,10) for ww in itertools.product((0,1),repeat=k)]),
        "verified as an identity in Q[T,1/T], not numerically")

# second derivative in x
def d2(f, h=mp.mpf('1e-8')):
    return (f(h) - 2*f(mp.mpf(0)) + f(-h))/(h*h)
def d4(f, h=mp.mpf('1e-5')):
    return (f(2*h) - 4*f(h) + 6*f(mp.mpf(0)) - 4*f(-h) + f(-2*h))/h**4
print("\n    word     n_0   G     Delta''(0) numeric        -392 p^2 n_0^2      Delta^(4)(0) numeric      32p^2a^4n^4+96p^2a^2b^2G")
p = mp.mpf('0.5'); bad2=bad4=0; rows=[]
for w in [(0,),(0,1,0),(0,0,1),(0,1,0,1,0),(1,1,0,1,0,0,1),(1,),(),(0,0,1,0)]:
    n=w.count(0); g=G(w)
    f = lambda xx, w=w: Delta(w,p,xx)
    e2 = d2(f); t2 = -392*p*p*n*n
    e4 = d4(f); t4 = 32*p*p*A_**4*n**4 + 96*p*p*A_*A_*B_*B_*g
    if abs(e2-t2) > mp.mpf('1e-6')*max(1,abs(t2)): bad2+=1
    if abs(e4-t4) > mp.mpf('1e-4')*max(1,abs(t4)): bad4+=1
    print(f"    {''.join(map(str,w)) or '(empty)':<9}{n:>3}{g:>5}   {mp.nstr(e2,12):>20}   {mp.nstr(t2,12):>17}   "
          f"{mp.nstr(e4,12):>20}   {mp.nstr(t4,12):>22}")
V.check("3.1  Delta_w''(0) = -392 p^2 n_0(w)^2, with respect to x in T = exp(ix)", bad2==0,
        "central second differences at 40-digit precision; the EXACT statement is the x^2 "
        "coefficient of chi^2, which Task 2 establishes")
V.check("3.2  Delta_w^(4)(0) = 32 p^2 a^4 n_0^4 + 96 p^2 a^2 b^2 G(w)", bad4==0,
        "so once p, the coupling calibration and n_0 are known, the FOURTH derivative of the "
        "squared deficit determines G(w) exactly: G = [Delta^(4)(0) - 32p^2a^4n_0^4]/(96p^2a^2b^2)")
# exact symbolic confirmation of both, from the chi expansion
xs = sp.Symbol('xs'); ps = sp.Symbol('ps', positive=True)
n_s, G_s = sp.symbols('n_s G_s')
chi_sym = -1 + sp.Rational(A_**2,2)*n_s**2*xs**2 - (sp.Rational(A_**4,24)*n_s**4
          + sp.Rational(A_**2*B_**2,2)*G_s)*xs**4
D_sym = sp.expand(4*ps**2*chi_sym**2)
V.check("3.3  the same two coefficients derived SYMBOLICALLY from the chi expansion of Task 2",
        sp.simplify(sp.diff(D_sym,xs,2).subs(xs,0) + 392*ps**2*n_s**2) == 0 and
        sp.simplify(sp.diff(D_sym,xs,4).subs(xs,0)
                    - (32*ps**2*A_**4*n_s**4 + 96*ps**2*A_**2*B_**2*G_s)) == 0,
        "an exact symbolic identity, independent of the numerical differences above")
# the s-parametrisation
print("""
    COUPLING PARAMETRISATION.  If theta_0(s) = 0.7 s and theta_1(s) = 1.1 s then, since the
    model's exponents are a = 7 and b = 11 with theta_j = m_j x, one has x = s/10.  Hence
        d^2 Delta_w / ds^2 |_(s=0) = (1/100)(-392 p^2 n_0^2) = -(98/25) p^2 n_0(w)^2.""")
bads=0
for w in [(0,),(0,1,0),(0,1,0,1,0)]:
    n=w.count(0)
    f = lambda ss, w=w: Delta(w,p,ss/10)
    if abs(d2(f) - (-mp.mpf(98)/25*p*p*n*n)) > mp.mpf('1e-6')*max(1,abs(mp.mpf(98)/25*p*p*n*n)): bads+=1
V.check("3.4  d^2 Delta_w/ds^2 at s = 0 equals -(98/25) p^2 n_0(w)^2", bads==0,
        "the chain rule factor is (dx/ds)^2 = 1/100; quoting the x-coefficient as an s-coefficient "
        "would be wrong by exactly that factor")
# the UNSQUARED deficit has a different coefficient
badu=0
for w in [(0,),(0,1,0),(0,1,0,1,0),(0,0,1,0)]:
    n=w.count(0)
    f = lambda xx, w=w: Sstar(p) - Sw(w,p,xx)
    if abs(d2(f) - (-98*p*p*n*n)) > mp.mpf('1e-6')*max(1,98*p*p*n*n): badu+=1
V.check("3.5  the UNSQUARED deficit has a DIFFERENT coefficient: (S_* - S_w)''(0) = -98 p^2 n_0^2, "
        "one quarter of Delta''(0), and it does not vanish at x = 0", badu==0,
        f"S_w(0) = 2 and S_* = 2 sqrt(1+p^2), so S_* - S_w(0) = {mp.nstr(Sstar(p)-2,10)} > 0 at "
        "p = 1/2.  The two conventions must not be interchanged.")
V.check("3.6  SCOPE: an exact functional identity is not an estimation procedure.  Delta^(4)(0) "
        "determines G, but numerically differentiating an estimated response four times "
        "amplifies error as h^-4", True,
        "no claim is made here that G is extractable from finite-precision data; that would "
        "require a stated measurement and regression model, which this campaign does not supply")

print()
print("="*78)
print("4  THE EXACT HISTORY DECODER")
print("="*78)
print("""   THEOREM.  For every finite prefix u and every fixed p with 0 < p <= 1,
       S_(u1) = S_u      and      S_(u0) != S_u.
   PROOF.  (i) POPULATION PRESERVATION.  The final letter acts leftmost.  W_1 = diag(1,T^11)
   is diagonal, so it multiplies V_1 by 1 and V_2 by T^11; both products V_i(T)V_i(1/T) are
   therefore unchanged and chi_(u1) = chi_u IDENTICALLY in Q[T,1/T].  Since S depends on the
   word only through chi, S_(u1) = S_u.
   (ii) THE COUNT INVARIANT.  By the second-moment identity,
       sum_e e^2 c_e(u0) = -49(n_0(u)+1)^2   while   sum_e e^2 c_e(u) = -49 n_0(u)^2,
   and these differ for every n_0(u) >= 0.  Hence chi_(u0) != chi_u as polynomials over Q.
   (iii) THE SIGN ALTERNATIVE.  S sees only chi^2, so chi_(u0) = -chi_u must also be excluded.
   It is: chi_w(1) = -1 for every w, and -1 = +1 is false.
   (iv) TRANSCENDENCE.  By (ii) and (iii), chi_(u0)^2 - chi_u^2 is a NONZERO element of
   Q[T,1/T]; t = exp(i/10) is transcendental over Q, so it does not vanish at t.  Finally
   S = 2 sqrt(1 + p^2(1 - chi^2)) is strictly decreasing in chi^2 for p > 0, so distinct
   values of chi^2 give distinct scores.                                            QED
   None of this is inferred from a census.
   DECODER.  S_empty = 2 (chi_empty = -1).  Then
       pulse j is 1  iff  S_j = S_(j-1),        pulse j is 0  iff  S_j != S_(j-1).""")
bad={'u1':0,'u0':0,'sign':0,'dec':0}; nu=0
allw=[w for k in range(0,13) for w in itertools.product((0,1),repeat=k)]
for u in [ww for ww in allw if len(ww)<=11]:
    if pkey(chi(u+(1,))) != pkey(chi(u)): bad['u1']+=1
    if moment(chi(u+(0,)),2) == moment(chi(u),2): bad['u0']+=1
    if pkey(chi(u+(0,))) == pkey(pneg(chi(u))): bad['sign']+=1
    nu+=1
V.check("4.1  (i) chi_(u1) = chi_u identically, so S_(u1) = S_u exactly", bad['u1']==0,
        f"{nu} prefixes, |u| <= 11; an identity in Q[T,1/T]")
V.check("4.2  (ii) the second moments of the two continuations always differ", bad['u0']==0, f"{nu} prefixes")
V.check("4.3  (iii) chi_(u0) = -chi_u never happens, because chi_w(1) = -1 always", bad['sign']==0, f"{nu} prefixes")
V.check("4.4  S_empty = 2, since chi_empty = -1",
        pkey(chi(())) == pkey(pc(-1)) and abs(Sw((),p)-2) < mp.mpf('1e-35'))
# the decoder, run
def decode_from_scores(S):
    out=[]
    for j in range(1,len(S)):
        out.append(1 if S[j]==S[j-1] else 0)
    return tuple(out)
for w in [ww for ww in allw if len(ww)<=11]:
    S=[Sw(w[:k],p) for k in range(0,len(w)+1)]
    if decode_from_scores(S) != w: bad['dec']+=1
V.check("4.5  the decoder returns the word, for every schedule", bad['dec']==0,
        f"{nu} words, |u| <= 11, at 40-digit precision; equality of consecutive scores is tested "
        "exactly in the sense of mpmath equality after a 40-digit evaluation")
# p = 1 and p = 0
bad1=bad0=0
for w in [ww for ww in allw if len(ww)<=9]:
    S1=[Sw(w[:k],mp.mpf(1)) for k in range(0,len(w)+1)]
    if decode_from_scores(S1) != w: bad1+=1
    S0=[Sw(w[:k],mp.mpf(0)) for k in range(0,len(w)+1)]
    if len(w)>0 and decode_from_scores(S0) != (1,)*len(w): bad0+=1
V.check("4.6  the decoder extends to p = 1", bad1==0,
        "S = 2 sqrt(2 - chi^2) is still strictly decreasing in chi^2, so the whole argument "
        "survives; this is the one Bell-observer result that does extend to p = 1")
V.check("4.7  and it FAILS at p = 0: S == 2 identically, so every word decodes as all-1s", bad0==0,
        "p = 0 is the degenerate control: with no vacuum phase reference there is no signal at all")
print("""   OBSERVATION PROTOCOL, stated explicitly.  A "history of optimized scores" means an
   ENSEMBLE of experiments, each halted after a successive prefix and each followed by the
   CHSH measurement that is optimal for that prefix's state.  It is NOT repeated
   non-disturbing measurement of one individual trajectory, and the optimal measurement
   settings differ from prefix to prefix.""")
print()
print("    FINITE-HORIZON ERROR GUARANTEE")
print("""   For a maximum length N put  delta_N = min over |u| <= N-1 of |S_(u0) - S_u|.
   Each of these finitely many numbers is nonzero by the theorem, so delta_N > 0: the
   minimum of a finite set of positive reals is positive.  Nothing here asserts that
   delta_N is efficiently computable, nor that a sampled smallest value equals delta_N.
   Suppose every estimated prefix score has absolute error at most eta.  Then each
   estimated consecutive difference has error at most 2 eta.  The TRUE difference is either
   exactly 0 (letter 1) or at least delta_N in absolute value (letter 0).  Thresholding the
   absolute estimated difference at delta_N/2 therefore decodes correctly whenever
       eta < delta_N / 4:
   if the letter is 1 the estimate is at most 2 eta < delta_N/2; if it is 0 the estimate is
   at least delta_N - 2 eta > delta_N/2.  This is a SUFFICIENT deterministic guarantee under
   the EXACT gate model.  Gate-calibration error is a different perturbation and is NOT
   covered by it; Task 5 bounds that separately.""")
print("     N    delta_N (EXHAUSTIVE over all |u| <= N-1)     words examined")
dn={}
for N in range(1,14):
    vals=[abs(Sw(u+(0,),p)-Sw(u,p)) for k in range(0,N) for u in itertools.product((0,1),repeat=k)]
    dn[N]=min(vals)
    if N in (1,2,4,6,8,10,12,13):
        print(f"    {N:>3}    {mp.nstr(dn[N],18):<40}  {len(vals)}")
V.check("4.8  delta_N > 0 at every horizon, computed EXHAUSTIVELY over all prefixes of length "
        "< N for N <= 13", all(dn[N] > 0 for dn_ in [dn] for N in dn),
        f"delta_13 = {mp.nstr(dn[13],18)}; these are exhaustive minima, not sampled ones")
V.check("4.9  delta_N is non-increasing in N, as a minimum over a growing set must be",
        all(dn[N+1] <= dn[N] for N in range(1,13)))
# the guarantee, exercised
badg=0
for N in (6, 9, 12):
    eta = dn[N]/mp.mpf(5)            # eta < delta_N/4
    for w in itertools.product((0,1), repeat=min(N,9)):
        S=[Sw(w[:k],p) for k in range(0,len(w)+1)]
        Sh=[s + eta*(1 if (i%3==0) else -1)*mp.mpf('0.999') for i,s in enumerate(S)]
        dec=tuple(1 if abs(Sh[j]-Sh[j-1]) < dn[N]/2 else 0 for j in range(1,len(Sh)))
        if dec != w: badg+=1
V.check("4.10  the threshold rule decodes correctly under adversarially-signed perturbations of "
        "size just under delta_N/4", badg==0,
        "three horizons N = 6, 9, 12 with eta = delta_N/5, all words of the tested length")
print()
sys.exit(V.report("3/4  Bell response and the exact history decoder"))
