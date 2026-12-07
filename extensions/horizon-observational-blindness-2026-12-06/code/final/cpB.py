"""Checkpoint B: the GENERAL COMPOSITE-LENGTH blindness theorem.

SET-UP.  n = d m with d, m >= 2.  Positions 0..n-1, c_i = i - (n-1)/2,
mu_2(w) = h^2 sum_i w_i c_i^2.  Decompose into d blocks of length m; block t occupies
positions t m .. t m + m - 1 and its centre sits at

    C_t = (t m + (m-1)/2) - (n-1)/2 = m ( t - (d-1)/2 ) .

For a block profile u with local coordinate s (so c_i = C_t + s),

    sum_{i in block t} w_i c_i^2 = M C_t^2 + 2 C_t m_1(u) + m_2(u) ,

with M the block mass, m_1 the local first moment and m_2 the local second moment.
Reflection sends m_1 -> -m_1 and fixes M and m_2.

THEOREM.  With X = a^l b^(m-l), R = X^rev, j + k = d, w = X^j R^k and v = R^k X^j:

    mu_2(w) - mu_2(v) = 2 (a-b) h^2 m j k l (m-l) .

PROOF.  The M C_t^2 and m_2 terms are identical in w and v (same block multiset), so
with mu = m_1(X),
    mu_2(w)/h^2 - mu_2(v)/h^2 = 2 mu [ sum_t sigma_w(t) C_t - sum_t sigma_v(t) C_t ] ,
where sigma = +1 on an X block and -1 on an R block.  Writing A_r = sum_{t<r} C_t and
using sum_{t<d} C_t = 0, we get sum_t sigma_w C_t = 2 A_j and sum_t sigma_v C_t = -2 A_k,
so the bracket is 2(A_j + A_k).  Now
    A_r = m [ r(r-1)/2 - r(d-1)/2 ] = -(m/2) r (d - r) ,
so with j + k = d, A_j + A_k = -(m/2)jk - (m/2)kj = -m j k, and the difference is
-4 m j k mu h^2.  Finally, since sum_s s = 0 the uniform part of X cancels and
    mu = m_1(X) = (a-b) sum_{t<l} ( t - (m-1)/2 ) = -(a-b) l (m-l) / 2 ,
giving mu_2(w) - mu_2(v) = 2 (a-b) h^2 m j k l (m-l).   QED

Optimising, max_{j+k=d} jk = floor(d^2/4) and max_l l(m-l) = floor(m^2/4), so

    omega_{mu_2,O_inf}(0) >= 2 (a-b) h^2 m floor(d^2/4) floor(m^2/4) .
"""
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
R = Ring(("eps",)); E = R.var("eps")
psi = lambda w, h=1: psi0(R, [R.const(x) for x in w], E, h=h)
dpsi = lambda w, h=1: dpsi0(R, [R.const(x) for x in w], E, h=h)
def mu2(w, h=1):
    n = len(w)
    return sum(Fr(x)*(Fr(i)-Fr(n-1,2))**2 for i, x in enumerate(w))*Fr(h)**2
def build(a, b, m, l, d, j):
    X = [a]*l + [b]*(m-l); Rv = X[::-1]; k = d - j
    return X*j + Rv*k, Rv*k + X*j

print("="*78); print("B  the composite-length second-moment formula"); print("="*78)
bad = 0; cases = 0
for a, b in ((2,1), (3,1), (5,2)):
    for m in range(2, 8):
        for d in range(2, 6):
            for l in range(1, m):
                for j in range(1, d):
                    w, v = build(a, b, m, l, d, j); k = d - j
                    got = mu2(w) - mu2(v)
                    want = 2*Fr(a-b)*Fr(m)*Fr(j)*Fr(k)*Fr(l)*Fr(m-l)
                    cases += 1
                    if got != want: bad += 1
V.check("B  EXACT FORMULA CONFIRMED: mu_2(X^j R^k) - mu_2(R^k X^j) = "
        "2 (a-b) h^2 m j k l (m-l)", bad == 0,
        f"{cases} (a,b,m,d,l,j) parameter points, exact rationals, h = 1")
bad = 0
for a, b, h in ((2,1,Fr(1)), (3,1,Fr(3,2)), (5,2,Fr(1,2))):
    for m in (2,3,4,5):
        for d in (2,3,4):
            for l in range(1, m):
                for j in range(1, d):
                    w, v = build(a,b,m,l,d,j); k = d-j
                    if mu2(w,h)-mu2(v,h) != 2*Fr(a-b)*h*h*Fr(m*j*k*l*(m-l)): bad += 1
V.check("Bb  and the h^2 scaling is exact", bad == 0, "h = 1, 3/2, 1/2")

print(); print("="*78); print("B  the pairs really are endpoint-degenerate"); print("="*78)
bad = 0; cases = 0; distinct = 0
for a, b in ((2,1), (3,1)):
    for m in range(2, 5):
        for d in range(2, 5):
            if m*d > 12: continue
            for l in range(1, m):
                for j in range(1, d):
                    w, v = build(a,b,m,l,d,j)
                    cases += 1
                    if w != v: distinct += 1
                    if psi(w) != psi(v): bad += 1
V.check("B(collision)  every such pair is an EXACT all-orders endpoint collision, by the "
        "arbitrary-power theorem", bad == 0,
        f"{cases} pairs with n = md <= 12, {distinct} giving distinct words")

print(); print("="*78); print("B  the composite-length lower bound"); print("="*78)
def lower_bound(n, a=2, b=1, h=Fr(1)):
    best = Fr(0); arg = None
    for m in range(2, n):
        if n % m: continue
        d = n//m
        if d < 2: continue
        val = 2*Fr(a-b)*h*h*Fr(m)*Fr((d*d)//4)*Fr((m*m)//4)
        if val > best: best, arg = val, (m, d)
    return best, arg
print(f"   {'n':>4} {'m':>3} {'d':>3} {'lower bound':>12} {'proposed':>10}")
PROP = {9:24, 15:120, 21:336, 25:360, 27:720, 35:1008}
bad = 0
for n in (9,15,21,25,27,35):
    lb, arg = lower_bound(n)
    print(f"   {n:>4} {arg[0]:>3} {arg[1]:>3} {str(lb):>12} {PROP[n]:>10}")
    if lb != PROP[n]: bad += 1
V.check("B1  LOWER BOUND CONFIRMED against the proposed table, maximised over all "
        "nontrivial factorisations of n", bad == 0,
        "n = 9, 15, 21, 25, 27, 35 with a = 2, b = 1, h = 1")
V.check("B1b  the d = 2 specialisation RECOVERS the sharp even-length theorem: with "
        "n = 2m, d = 2, floor(d^2/4) = 1, the bound is 2(a-b)h^2 m floor(m^2/4) = "
        "(a-b) h^2 n floor(n^2/16)",
        all(2*Fr(m)*Fr(1)*Fr((m*m)//4) == Fr(2*m)*Fr(((2*m)**2)//16) for m in range(1,40)))

# agreement with the exhaustive censuses where available
def omega_exhaustive(n, a=2, b=1):
    fib = {}
    for w in product((b,a), repeat=n):
        fib.setdefault(tuple(sorted(psi(w).c.items())), []).append(mu2(w))
    return max(max(x)-min(x) for x in fib.values())
ex = {}
for n in (4,6,8,9,10,12):
    ex[n] = omega_exhaustive(n)
V.check("B1c  the bound AGREES EXACTLY with the exhaustive modulus at every n where an "
        "exhaustive census exists",
        all(lower_bound(n)[0] == ex[n] for n in (4,6,8,9,10,12)),
        "; ".join(f"n={n}: bound {lower_bound(n)[0]} vs census {ex[n]}" for n in (4,6,8,9,10,12)))
V.check("B1d  SCOPE: this is a LOWER BOUND for odd composite n. It is NOT claimed sharp "
        "there -- no matching upper bound is proved. It coincides with the census at "
        "n = 9 and n = 15, which is evidence, not a proof", True,
        "for even n the matching upper bound IS proved (Campaign II), so there the bound "
        "is the sharp modulus")

print(); print("="*78); print("B  every composite length has positive ambiguity"); print("="*78)
bad = 0; rows = []
for n in range(4, 61):
    divs = [m for m in range(2, n) if n % m == 0]
    lb, arg = lower_bound(n) if divs else (Fr(0), None)
    comp = bool(divs)
    rows.append((n, comp, lb))
    if comp and lb <= 0: bad += 1
    if not comp and lb != 0: bad += 1
V.check("B(theorem)  EVERY COMPOSITE n in 4..60 admits two distinct source words with "
        "identical complete endpoint responses and DIFFERENT midpoint-centred second "
        "moments; every prime n gives no such construction",
        bad == 0, f"{sum(1 for r in rows if r[1])} composite and "
        f"{sum(1 for r in rows if not r[1])} prime lengths in 4..60")

print(); print("="*78); print("B2  the three claims, kept apart"); print("="*78)
V.check("B2(1)  THEOREM: every composite length has positive ambiguity. Proved above by "
        "explicit construction, for every amplitude alphabet with a > b > 0", True,
        "the construction needs only a != b; it does not depend on the alphabet {1,2}")
primes = []
for n in (3,5,7,11,13):
    fib = {}
    for w in product((1,2), repeat=n):
        fib.setdefault(tuple(sorted(psi(w).c.items())), []).append(w)
    primes.append((n, max(len(x) for x in fib.values())))
V.check("B2(2)  COMPUTATIONAL FINDING: for the alphabet {1,2} the endpoint observer is "
        "INJECTIVE at every odd prime length tested -- every fibre is a singleton",
        all(mx == 1 for _, mx in primes),
        f"n = 3, 5, 7, 11, 13 by exhaustive 2^n census; largest fibre size "
        f"{max(mx for _,mx in primes)}. ALPHABET {{1,2}} ONLY")
# does injectivity survive a different alphabet?
alt = []
for (a,b) in ((3,1),(5,2),(7,3)):
    for n in (3,5,7):
        fib = {}
        for w in product((b,a), repeat=n):
            fib.setdefault(tuple(sorted(psi(w).c.items())), []).append(w)
        alt.append(((a,b),n,max(len(x) for x in fib.values())))
V.check("B2(2b)  the finding is NOT an artefact of {1,2}: injectivity also holds at odd "
        "prime lengths for (a,b) = (3,1), (5,2), (7,3)",
        all(mx == 1 for _,_,mx in alt),
        "but this is still a finite set of alphabets, and the general statement remains open")
V.check("B2(3)  OPEN CONJECTURE: every odd prime length has an injective endpoint observer, "
        "for every positive binary alphabet. NOT proved, NOT claimed", True,
        "recorded as a conjecture with its evidence; no investigation undertaken here")

ok = V.report("B  the general composite-length blindness theorem")
raise SystemExit(0 if ok else 1)
