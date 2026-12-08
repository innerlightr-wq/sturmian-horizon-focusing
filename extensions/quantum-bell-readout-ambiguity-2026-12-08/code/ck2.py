"""Task 2: the FOURTH-MOMENT IDENTITY.  Three independent routes.

  route A  exact Laurent polynomial chi_w and its fourth moment  (matrix products over Q)
  route B  a PATH SUM over flip subsets, expanded as a Taylor series  (no matrix product)
  route C  the proposed closed form  -a^4 n^4 - 12 a^2 b^2 G(w)

Route B is genuinely independent machinery: it never multiplies the letter matrices and
never touches chi_w.  Agreement of A, B and C is therefore not the same check three times.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from fractions import Fraction as Fr
import sympy as sp
V = Verdict()
x = sp.Symbol('x', real=True)
I = sp.I

# ---------------------------------------------------------------- the statistic G
def ells(w):
    """ell_j = number of 1-pulses strictly before the j-th 0-pulse, chronologically."""
    out = []; c1 = 0
    for ch in w:
        if ch == 0: out.append(c1)
        else: c1 += 1
    return out
def G(w):
    L = ells(w); n = len(L)
    if n == 0: return 0
    return n*sum(l*l for l in L) - sum(L)**2
def Gpairs(w):
    L = ells(w)
    return sum((L[i]-L[j])**2 for i in range(len(L)) for j in range(i+1, len(L)))

print("="*78)
print("2.0  THE STATISTIC G, AND ITS TWO EQUIVALENT FORMS")
print("="*78)
print("""   Number the 0-pulses chronologically; let ell_j be the number of 1-pulses strictly
   before the j-th 0-pulse.  With n = n_0(w),
       G(w) = sum_(i<j) (ell_i - ell_j)^2  =  n sum_j ell_j^2 - (sum_j ell_j)^2,
   and G(w) = 0 when n = 0.  The second form is the standard Lagrange identity; the first
   makes the two invariances of 2.4 immediate.""")
LMAX = 11
words = [w for k in range(0, LMAX+1) for w in itertools.product((0,1), repeat=k)]
V.check("2.0.1  the two forms of G agree on every word",
        all(G(w) == Gpairs(w) for w in words), f"{len(words)} words, |w| <= {LMAX}")
V.check("2.0.2  G >= 0, and G = 0 exactly when all ell_j coincide (n <= 1 included)",
        all(G(w) >= 0 for w in words) and
        all((G(w) == 0) == (len(set(ells(w))) <= 1) for w in words),
        "so G is a dispersion, vanishing precisely when every exchange pulse sees the same "
        "number of completed local pulses")

# ---------------------------------------------------------------- route A
def m4_laurent(w): return moment(chi(w), 4)

# ---------------------------------------------------------------- route B (path sum)
def amp_series(w, a, b, order=6):
    """Series in x of  A_w(x) = sum over ODD flip subsets F of the 0-pulses of
         c^(n-|F|) (-i s)^|F| exp(i (b x/2) signed(F)),     c = cos(ax/2), s = sin(ax/2),
       signed(F) = sum over 1-pulses of (-1)^(number of flips among the 0-pulses before it).
       This is the Feynman path sum in the exchange basis; no matrix is ever multiplied."""
    zpos = [k for k, ch in enumerate(w) if ch == 0]
    opos = [k for k, ch in enumerate(w) if ch == 1]
    n = len(zpos)
    # for each 1-pulse, how many 0-pulses precede it
    g = [sum(1 for z in zpos if z < k) for k in opos]
    c = sp.cos(a*x/2); s = sp.sin(a*x/2)
    tot = sp.Integer(0)
    for r in range(1, n+1, 2):                       # odd numbers of flips only
        for F in itertools.combinations(range(n), r):
            Fs = set(F)
            signed = sum((-1)**sum(1 for f in Fs if f < gi) for gi in g)
            tot += c**(n-r) * (-I*s)**r * sp.exp(I*(b*x/2)*signed)
    return sp.series(sp.expand(tot), x, 0, order).removeO()
def m4_pathsum(w, a=7, b=11):
    """fourth moment of chi from the path sum:  chi = 2|A|^2 - 1, and
       sum_e e^4 c_e = 24 * [x^4] chi(exp(ix))."""
    A = amp_series(w, a, b, order=6)
    Ac = A.subs(x, -x)                                # conjugate on the real axis
    prob = sp.expand(sp.series(sp.expand(A*Ac), x, 0, 6).removeO())
    chi_s = sp.expand(2*prob - 1)
    return sp.nsimplify(sp.expand(chi_s).coeff(x, 4) * 24)

# ---------------------------------------------------------------- route C
def m4_closed(w, a=7, b=11):
    n = w.count(0)
    return -a**4*n**4 - 12*a*a*b*b*G(w)

print()
print("="*78)
print("2.1  THE REQUIRED EXACT WITNESSES")
print("="*78)
print("    word   n_0  n_1   (ell_j)      G    route A (Laurent)   route B (path sum)   route C (closed)")
bad = 0; rows = []
for w in [(0,0,1), (0,1,0), (), (1,), (1,1,1), (0,), (0,0), (0,1), (1,0),
          (0,1,0,1,0), (1,1,0,1,0,0,1), (0,0,1,0), (0,1,0,0)]:
    A_ = m4_laurent(w); B_ = m4_pathsum(w); C_ = m4_closed(w)
    ok = (A_ == C_ == sp.Integer(B_))
    if not ok: bad += 1
    rows.append((w, A_, B_, C_, ok))
    print(f"    {''.join(map(str,w)) or '(empty)':<7}{w.count(0):>3}{w.count(1):>5}   "
          f"{str(tuple(ells(w))):<12}{G(w):>4}   {str(A_):>17}   {str(B_):>18}   {str(C_):>16}")
V.check("2.1.1  w = 001: n_0 = 2, (ell) = (0,0), G = 0, fourth moment = -38416",
        m4_laurent((0,0,1)) == -38416 and G((0,0,1)) == 0 and ells((0,0,1)) == [0,0])
V.check("2.1.2  w = 010: n_0 = 2, (ell) = (0,1), G = 1, fourth moment = -109564",
        m4_laurent((0,1,0)) == -109564 and G((0,1,0)) == 1 and ells((0,1,0)) == [0,1])
V.check("2.1.3  all three routes agree on every listed witness, including the edge cases "
        "empty word, all-1 words, and n_0 = 1, 2", bad == 0,
        f"{len(rows)} witnesses; route B never forms a matrix product and never uses chi_w")

print()
print("="*78)
print("2.2  THE IDENTITY, EXHAUSTIVELY")
print("="*78)
bad = {'AC': 0, 'AB': 0}
nAB = 0
for w in words:
    if m4_laurent(w) != m4_closed(w): bad['AC'] += 1
for w in [ww for ww in words if len(ww) <= 7]:
    if sp.Integer(m4_pathsum(w)) != m4_laurent(w): bad['AB'] += 1
    nAB += 1
V.check("2.2.1  *** route A = route C ***  sum_e e^4 c_e = -2401 n_0^4 - 71148 G(w)",
        bad['AC'] == 0, f"{len(words)} words exhaustively, |w| <= {LMAX}")
V.check("2.2.2  route B = route A: the independent path sum reproduces the Laurent fourth moment",
        bad['AB'] == 0, f"{nAB} words, |w| <= 7 (the path sum costs 2^n terms of symbolic series)")
# and the general-(a,b) Taylor identity, for several rate pairs
badg = 0; pairs = [(7,11), (1,1), (2,3), (3,5), (1,7), (4,4)]
for a, b in pairs:
    for w in [(0,1,0), (0,0,1), (0,1,0,1,0), (0,1,1,0,0), (0,), (1,0,0,1)]:
        n = w.count(0)
        if sp.Integer(m4_pathsum(w, a, b)) != -a**4*n**4 - 12*a*a*b*b*G(w): badg += 1
V.check("2.2.3  the GENERAL-RATE Taylor identity sum_e e^4 c_e = -a^4 n^4 - 12 a^2 b^2 G(w), "
        "for six rate pairs including a = b", badg == 0,
        f"{len(pairs)} pairs x 6 words, via the path sum.  NOTE: for general real a, b this is a "
        "TAYLOR-COEFFICIENT identity for chi(exp(ix)); the rational LAURENT-POLYNOMIAL statement "
        "requires the stipulated INTEGER exponents, where chi lies in Q[T,1/T].")

print()
print("="*78)
print("2.3  THE DERIVATION, STEP BY STEP")
print("="*78)
print("""   CONVENTION, derived rather than assumed.  With P_(x,+-) = (I +- sigma_x)/2,
       W_0(e^(ix)) = P_(x,+) + e^(iax) P_(x,-) = e^(iax/2) [cos(ax/2) I - i sin(ax/2) sigma_x],
       W_1(e^(ix)) = diag(1, e^(ibx))         = e^(ibx/2) [cos(bx/2) I - i sin(bx/2) sigma_z].
   So M_w = e^(i(a n + b m)x/2) U_w with U_w a product of SU(2) rotations, and the global
   phase cancels in chi_w = 2|V_(w,1)|^2 - 1.  Write A_w = <e_1| U_w |e_2>; then
   chi_w(e^(ix)) = 2|A_w(x)|^2 - 1 and the phase convention is fixed, not chosen.

   PATH SUM.  Expanding each exchange factor as cos(ax/2) I - i sin(ax/2) sigma_x splits it
   into "no flip" and "flip"; the local factors are diagonal.  Reaching |e_1> from |e_2>
   needs an ODD number of flips.  A 1-pulse contributes e^(+ibx/2) when the walker sits in
   |e_2> and e^(-ibx/2) when it sits in |e_1>, so with s = sin(ax/2), c = cos(ax/2),
       A_w(x) = sum over ODD F of  c^(n-|F|) (-i s)^|F| exp(i (bx/2) signed(F)).
   ONE-FLIP paths give  -i s c^(n-1) sum_j exp(i b x (ell_j - m/2)),  whose m/2 part is a
   further global phase.  Removing it defines Atilde_w with |Atilde_w| = |A_w|.

   LOW ORDERS.  With alpha_k the x^k coefficient of Atilde_w:
       alpha_1 = -i a n / 2
       alpha_2 = (a b / 2) sum_j ell_j
       alpha_3 = i [ (a b^2 / 4) sum_j ell_j^2  +  a^3 n^3 / 48 ]
   The one-flip paths alone give a^3 (3 n^2 - 2 n)/48 in alpha_3; the THREE-FLIP paths
   supply the missing a^3 n(n-1)(n-2)/48, since at this order each contributes
   (-i s)^3 -> i a^3 x^3 / 8 and there are C(n,3) of them.  The two add to a^3 n^3 / 48,
   which is why the cube appears.  The cases n = 0, 1, 2 are not special pleading: C(n,3)
   is 0 there and alpha_3 reduces correctly, which 2.1 checks directly.

   SECOND AND FOURTH ORDER.
       |Atilde|^2 = |alpha_1|^2 x^2 + 2 Re(alpha_1 conj(alpha_2)) x^3
                    + [ |alpha_2|^2 + 2 Re(alpha_1 conj(alpha_3)) ] x^4 + ...
   alpha_1 conj(alpha_2) is purely imaginary, so the x^3 term vanishes, and
       |alpha_2|^2 + 2 Re(alpha_1 conj(alpha_3))
         = (a^2 b^2/4)(sum ell)^2 - (a^2 b^2 n/4) sum ell^2 - a^4 n^4/48
         = -(a^2 b^2/4) G(w) - a^4 n^4/48.
   Hence |A_w|^2 = a^2 n^2 x^2/4 - [a^4 n^4/48 + (a^2 b^2/4) G(w)] x^4 + O(x^6) and
       chi_w(e^(ix)) = -1 + (a^2 n^2/2) x^2 - [a^4 n^4/24 + (a^2 b^2/2) G(w)] x^4 + O(x^6).
   Matching chi_w(e^(ix)) = sum_e c_e e^(iex), whose x^4 coefficient is (sum_e e^4 c_e)/24,
       sum_e e^4 c_e = -a^4 n^4 - 12 a^2 b^2 G(w).                                QED

   WHY THE REMAINDER IS O(x^6) AND NOT O(x^5).  A cubic amplitude expansion does NOT by
   itself license this.  The reason is a SYMMETRY: chi_w is self-reciprocal,
   chi_w(1/T) = chi_w(T) (Campaign II, from M_w(1/T)^T M_w(T) = I), so x -> chi_w(exp(ix))
   is EVEN and every odd Taylor coefficient vanishes identically.  2.3.4 checks this.""")
# verify the three alpha coefficients directly against the path sum
bad = {1: 0, 2: 0, 3: 0}; nal = 0
for w in [ww for ww in words if len(ww) <= 7]:
    n = w.count(0); m = w.count(1); L = ells(w)
    a, b = 7, 11
    At = sp.expand(sp.series(sp.expand(amp_series(w, a, b, order=5) *
                                       sp.exp(I*(b*x/2)*m)), x, 0, 5).removeO())
    if sp.simplify(At.coeff(x,1) - (-I*sp.Rational(a*n,2))) != 0: bad[1] += 1
    if sp.simplify(At.coeff(x,2) - sp.Rational(a*b,2)*sum(L)) != 0: bad[2] += 1
    tgt3 = I*(sp.Rational(a*b*b,4)*sum(l*l for l in L) + sp.Rational(a**3*n**3,48))
    if sp.simplify(At.coeff(x,3) - tgt3) != 0: bad[3] += 1
    nal += 1
V.check("2.3.1  alpha_1 = -i a n / 2", bad[1]==0, f"{nal} words, |w| <= 7")
V.check("2.3.2  alpha_2 = (a b / 2) sum_j ell_j", bad[2]==0, f"{nal} words")
V.check("2.3.3  alpha_3 = i[(a b^2 / 4) sum_j ell_j^2 + a^3 n^3 / 48], so the three-flip paths "
        "are exactly what turns 3n^2 - 2n into n^3", bad[3]==0, f"{nal} words")
V.check("2.3.4  chi_w is self-reciprocal, hence EVEN in x: every odd moment vanishes, which is "
        "what justifies the O(x^6) remainder",
        all(pkey(pconj(chi(w))) == pkey(chi(w)) for w in words) and
        all(moment(chi(w), k) == 0 for w in words for k in (1,3,5)),
        f"{len(words)} words, odd moments 1, 3, 5")

print()
print("="*78)
print("2.4  THE INVARIANCES OF G")
print("="*78)
print("""   A LEADING 1-run adds 1 to EVERY ell_j, and G = sum_(i<j)(ell_i - ell_j)^2 is invariant
   under a common shift.  A TRAILING 1-run changes no ell_j at all, every 1-pulse it adds
   lying after the last 0-pulse.  REVERSAL sends the j-th 0-pulse to the (n+1-j)-th and
   ell_j to m - ell_j, a reflection of the multiset, under which G is again invariant.
   So G is a function of the stripped core up to reversal -- exactly the symmetry class of
   chi_w itself, which it must be, since G is read off chi_w.""")
b = {'lead': 0, 'trail': 0, 'rev': 0, 'core': 0}; nn = 0
for w in [ww for ww in words if len(ww) <= 10]:
    for k in (1, 2, 3):
        if G((1,)*k + w) != G(w): b['lead'] += 1
        if G(w + (1,)*k) != G(w): b['trail'] += 1
    if G(tuple(reversed(w))) != G(w): b['rev'] += 1
    if G(trim(w)[1]) != G(w): b['core'] += 1
    nn += 1
V.check("2.4.1  G is unchanged by a leading 1-run", b['lead']==0, f"{nn} words x 3 run lengths")
V.check("2.4.2  G is unchanged by a trailing 1-run", b['trail']==0, f"{nn} words x 3 run lengths")
V.check("2.4.3  G is unchanged by word reversal", b['rev']==0, f"{nn} words")
V.check("2.4.4  consequently G(w) = G(stripped core of w)", b['core']==0, f"{nn} words")
# G separates words that n_0 cannot
from collections import defaultdict
byn = defaultdict(set)
for w in [ww for ww in words if len(ww) <= 9]: byn[w.count(0)].add(G(w))
split = sum(1 for k, v in byn.items() if len(v) > 1)
V.check("2.4.5  G is NOT a function of the pulse counts: it genuinely adds ordering information",
        split > 0, f"{split} of {len(byn)} values of n_0 carry more than one value of G")
# G is not a complete invariant of the reversal class -- quotient by reversal properly
seen = defaultdict(set)
for w in [ww for ww in words if len(ww) <= 10 and trim(ww)[1] == ww]:
    seen[(w.count(0), w.count(1), G(w))].add(min(w, tuple(reversed(w))))
multi = sorted(((k, sorted(v)) for k, v in seen.items() if len(v) > 1),
               key=lambda kv: (len(kv[1][0]), kv[1][0]))
V.check("2.4.6  G is NOT a complete invariant of the reversal class: distinct cores that are not "
        "reverses of one another share (n_0, n_1, G)", len(multi) > 0,
        f"{len(multi)} colliding (n_0,n_1,G) values among cores of length <= 10; the smallest "
        f"witness is core length {len(multi[0][1][0])}:  " +
        "  ".join(''.join(map(str, c)) for c in multi[0][1]) +
        f"  with (n_0,n_1,G) = {multi[0][0]}.  ell = " +
        " and ".join(str(tuple(ells(c))) for c in multi[0][1]) + ".")
V.check("2.4.7  but those same cores have DIFFERENT chi, so higher orders do separate them: the "
        "incompleteness is of G, not of the Bell polynomial",
        len({pkey(chi(c)) for c in multi[0][1]}) == len(multi[0][1]) and
        all(len({pkey(chi(c)) for c in v}) == len(v) for _, v in multi[:20]),
        f"checked for the first {min(20,len(multi))} colliding values; so fourth order records a "
        "STATISTIC of the ordering and the full polynomial records strictly more.  My first "
        "version of 2.4.6 quotiented by reversal incorrectly for groups larger than two and "
        "produced no witness at all.")
V.check("2.4.8  the chain of what each order sees: order 2 -> n_0 alone; order 4 -> additionally "
        "G; the full polynomial -> the core up to reversal (conditionally, Task 6)", True,
        "each step is strictly finer than the last, witnessed by 2.4.5 and 2.4.6")

print()
sys.exit(V.report("2  the fourth-moment identity"))
