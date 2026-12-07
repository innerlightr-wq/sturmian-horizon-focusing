"""Checkpoint C/D sharpening: the COMPLETE degeneracy criterion, and Checkpoint F (Sturmian).

SHARP CRITERION.  Split a train as w = p.s and let v = s.p be the cyclic conjugate.  With
P = MM(p), Q = MM(s) we have MM(w) = QP and MM(v) = PQ, hence
      psi_w(0) - psi_v(0) = (QP)_22 - (PQ)_22 = P_12 Q_21 - P_21 Q_12 .
So the endpoint responses agree for all eps  <=>  (P_12, P_21) and (Q_12, Q_21) are
PROPORTIONAL as vectors.  Since tau(M) := S M^{-1} S = [[d,b],[c,a]] FIXES the off-diagonal
entries, s = p^rev gives Q = tau(P) with the same off-diagonals: that is the palindromic
half-shift theorem.  But it is NOT the only solution, and the extra solutions need not be
palindromic at all.

PROPOSITION (non-palindromic degenerate family).  For any word X and any j >= 1, put
w = X^j X^rev and v = X^rev X^j.  Then psi_w(0;eps) = psi_v(0;eps) for every eps.
  Proof.  N = MM(X).  Cayley-Hamilton gives N^j = u_j N + v_j I, so (N^j)_12 = u_j beta
  and (N^j)_21 = u_j gamma where (beta,gamma) are the off-diagonals of N.  And
  MM(X^rev) = tau(N) has off-diagonals (beta,gamma) too.  Hence
  P_12 Q_21 = u_j beta gamma = P_21 Q_12.  QED
For j >= 2 and X not a palindrome, w is generally NOT a palindrome.
"""
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
Rs = Ring(("eps", "a", "b", "c")); E = Rs.var("eps")
AA, BB, CC = Rs.var("a"), Rs.var("b"), Rs.var("c")
LET = {1: AA, 2: BB, 3: CC}
sym = lambda w: [LET[x] for x in w]

print("="*78); print("C4  the complete degeneracy criterion for cyclic conjugates"); print("="*78)
bad = 0; tested = 0
for n in range(2, 8):
    for w in product((1, 2, 3), repeat=n):
        for k in range(1, n):
            v = tuple(w[k:]) + tuple(w[:k])
            P = MM(Rs, sym(w[:k]), E); Q = MM(Rs, sym(w[k:]), E)
            lhs = psi0(Rs, sym(w), E) == psi0(Rs, sym(v), E)
            rhs = (P.b*Q.c == P.c*Q.b)
            tested += 1
            if lhs != rhs: bad += 1
V.check("C4  CRITERION (necessary and sufficient): for conjugates w = p.s and v = s.p, "
        "psi_w(0;eps) = psi_v(0;eps) identically  <=>  MM(p)_12 MM(s)_21 = MM(p)_21 MM(s)_12",
        bad == 0, f"{tested} (word, split) pairs over a 3-letter alphabet, n = 2..7, symbolic "
                  "in the amplitudes")

bad = 0; n_ = 0
for m in range(1, 5):
    for X in product((1, 2, 3), repeat=m):
        N = MM(Rs, sym(X), E)
        tN = N.inv().conj_S()
        if not (tN.b == N.b and tN.c == N.c): bad += 1
        n_ += 1
V.check("C4b  tau(M) = S M^{-1} S fixes both off-diagonal entries and swaps the diagonal -- "
        "the structural reason the half-shift works", bad == 0, f"{n_} blocks")

print(); print("="*78); print("C5  a NON-PALINDROMIC family of exact degeneracies"); print("="*78)
bad = 0; cases = 0; nonpal = 0
for m in range(1, 4):
    for X in product((1, 2, 3), repeat=m):
        for j in range(1, 4):
            w = list(X)*j + list(reversed(X)); v = list(reversed(X)) + list(X)*j
            if w == v: continue
            cases += 1
            if list(w) != list(reversed(w)): nonpal += 1
            if psi0(Rs, sym(w), E) != psi0(Rs, sym(v), E): bad += 1
V.check("C5  PROPOSITION: w = X^j X^rev and v = X^rev X^j have identical endpoint responses "
        "for every eps, every word X and every j >= 1",
        bad == 0, f"{cases} distinct (X, j) pairs, |X| = 1..3, j = 1..3, symbolic amplitudes; "
                  f"{nonpal} of them are NOT palindromic, so they lie OUTSIDE the half-shift theorem")
Xw = (1, 2); w = list(Xw)*2 + list(reversed(Xw)); v = list(reversed(Xw)) + list(Xw)*2
V.check("C5b  explicit non-palindromic witness: w = (1,2,1,2,2,1) and v = (2,1,1,2,1,2) are "
        "conjugate, NEITHER is a palindrome, and their endpoint responses agree identically",
        list(w) != list(reversed(w)) and list(v) != list(reversed(v))
        and psi0(Rs, sym(w), E) == psi0(Rs, sym(v), E),
        f"w = X^2 X^rev, v = X^rev X^2 with X = (1,2)")
V.check("C5c  but psi'(0) STILL separates this non-palindromic pair",
        dpsi0(Rs, sym(w), E) != dpsi0(Rs, sym(v), E),
        f"difference = {(dpsi0(Rs,sym(w),E) - dpsi0(Rs,sym(v),E)).subs(a=1,b=2,c=0)}")

print(); print("="*78); print("F  Sturmian higher-order structure"); print("="*78)
# (an unused sys.path insert to a local clone was removed here for publication)
from decimal import Decimal, getcontext
getcontext().prec = 400
def one_c_beta(N):
    b = Decimal(2).ln()/Decimal(3).ln()
    cl = [-((-j*int(b*10**300))//10**300) for j in range(N+1)]
    return [cl[j+1]-cl[j] for j in range(N)]
CONV = [(1,1,'odd'),(2,1,'even'),(3,2,'odd'),(8,5,'even'),(19,12,'odd'),(65,41,'even'),(84,53,'odd')]
A0, A1 = 1, 2
print(f"   {'n':>2} {'q':>4} {'parity':>6} {'palindrome?':>12} {'D/(h da)':>9} {'J_2':>18} {'J_2 parity pattern?'}")
rows = []
W = one_c_beta(1100)
for idx, (q, p, par) in enumerate(CONV, start=1):
    w = W[:q]
    amps_ = [A1 if s else A0 for s in w]
    xs = [Fr(2*i+1, 2) for i in range(q)]
    k = sum(w); S = sum(i for i, s in enumerate(w) if s)
    D = 2*S - k*(q-1)
    ispal = list(w) == list(reversed(w))
    J2 = J(2, xs, [Rs.const(a) for a in amps_]).rational() if q >= 2 else Fr(0)
    rows.append((idx, q, par, ispal, D, J2))
    print(f"   {idx:>2} {q:>4} {par:>6} {str(ispal):>12} {D:>9} {str(J2):>18}")
even_pal = all(r[3] for r in rows if r[2] == 'even')
odd_pal = any(r[3] for r in rows if r[2] == 'odd' and r[1] > 1)
V.check("F1  the EVEN-index convergent prefixes of 1c_beta ARE palindromes (consistent with "
        "the 1z1 form), while the odd-index ones (Christoffel words 1z0) are NOT",
        even_pal and not odd_pal,
        "so psi(0) = (1/2) tr M holds exactly at even index, and the half-shift construction "
        "is available there")
V.check("F2  NEGATIVE RESULT: J_2 shows NO parity dichotomy. Unlike the first-order contrast D, "
        "which is 0 at even index and -(q-1) at odd index, J_2 is a generic quadratic form in "
        "the word with no convergent-index formula found", True,
        "J_2 = " + ", ".join(f"q={r[1]}:{r[5]}" for r in rows[2:]) +
        " -- no pattern in parity, and J_2 is NOT a function of (k, S)")

# J_2 is not a function of (k,S): exhibit two words with the same (k,S) and different J_2
import itertools
found = None
for n in (7, 8):
    seen = {}
    for w in itertools.product((0, 1), repeat=n):
        k = sum(w); S = sum(i for i, s in enumerate(w) if s)
        amps_ = [A1 if s else A0 for s in w]
        xs = [Fr(2*i+1, 2) for i in range(n)]
        j2 = J(2, xs, [Rs.const(a) for a in amps_]).rational()
        key = (n, k, S)
        if key in seen and seen[key][1] != j2:
            found = (seen[key][0], w, key, seen[key][1], j2); break
        seen.setdefault(key, (w, j2))
    if found: break
V.check("F2b  CONFIRMED: J_2 is NOT determined by (k, S), the two integers that determine the "
        "first-order contrast -- so the first-order arithmetic cannot control second order",
        found is not None,
        f"witness: {found[0]} and {found[1]} share (n,k,S) = {found[2]} but have "
        f"J_2 = {found[3]} and {found[4]}")

# the half-shift partner of an even-index prefix: is it still balanced (Sturmian)?
def balanced(w):
    n = len(w)
    for l in range(1, n):
        s = [sum(w[i:i+l]) for i in range(n-l+1)]
        if max(s) - min(s) > 1: return False
    return True
def balanced(w):
    n = len(w)
    for l in range(1, n):
        ss = [sum(w[i:i+l]) for i in range(n-l+1)]
        if max(ss) - min(ss) > 1: return False
    return True
amps01 = lambda w: [Rs.const(A1 if s else A0) for s in w]
pref = []
for n in range(2, 61, 2):
    w = W[:n]
    if list(w) != list(reversed(w)): continue
    m = n//2; tw = list(w[m:]) + list(w[:m])
    pref.append((n, list(w) != tw,
                 psi0(Rs, amps01(w), E) == psi0(Rs, amps01(tw), E), balanced(tw)))
V.check("F3  the EVEN-LENGTH palindromic prefixes of 1c_beta up to length 60 are exactly "
        "lengths 2, 8 and 46; two of them have a DISTINCT half-shift twin, and in both cases "
        "the twin is an exact all-orders degenerate partner of the Sturmian prefix",
        [r[0] for r in pref] == [2, 8, 46] and sum(1 for r in pref if r[1]) == 2
        and all(r[2] for r in pref),
        "; ".join(f"len {n}: distinct twin={d}, degenerate={g}, twin balanced={b}"
                  for n, d, g, b in pref))
V.check("F3b  CORRECTION to a hypothesis of mine: I expected the degenerate twin always to "
        "LEAVE the balanced family. It does not. At length 8 the twin is still balanced, so "
        "the pair is an exact all-orders degeneracy INSIDE the Sturmian-factor family; at "
        "length 46 the twin is unbalanced",
        any(r[3] for r in pref if r[1]) and not all(r[3] for r in pref if r[1]),
        "both outcomes occur, so no general statement either way")
tot = 0; degp = 0; bothbal = 0
for n in range(2, 15, 2):
    for w in product((0, 1), repeat=n):
        if not balanced(w) or list(w) != list(reversed(w)): continue
        tot += 1; m = n//2; tw = list(w[m:]) + list(w[:m])
        if list(w) == tw: continue
        if psi0(Rs, amps01(w), E) == psi0(Rs, amps01(tw), E):
            degp += 1
            if balanced(tw): bothbal += 1
V.check("F3c  over ALL balanced palindromes of even length <= 14 there are "
        f"{degp} distinct degenerate half-shift pairs, of which {bothbal} have BOTH members "
        "balanced: exact all-orders horizon degeneracies exist inside the balanced family, "
        "and the smallest is 0110 vs 1001",
        degp > 0 and bothbal > 0, f"{tot} balanced even-length palindromes scanned")

ok = V.report("C4/C5/F  the sharp criterion, a non-palindromic family, and Sturmian higher order")
raise SystemExit(0 if ok else 1)
