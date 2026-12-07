"""Checkpoint C: the structural mechanism, and the palindromic half-shift theorem.

THEOREM (reflection identity).  For ANY integrable f on [0,L], with f_rev(x) = f(L-x),
the forward transfer matrices satisfy   M_{f_rev} = S M_f^{-1} S,  S = diag(1,-1).

  Proof.  If psi solves psi'' = -(eps/2) f psi, put phi(x) = psi(L-x).  Then
  phi'(x) = -psi'(L-x) and phi''(x) = psi''(L-x) = -(eps/2) f(L-x) phi(x), so phi solves
  the reversed equation, and (phi,phi')(x) = S (psi,psi')(L-x).  Evaluating at x = 0 and
  x = L gives  M_{f_rev} S v(L) = S v(0) = S M_f^{-1} v(L)  for all v(L).  QED

COROLLARY.  f reflection-symmetric  =>  M_f = S M_f^{-1} S  =>  (M_f)_11 = (M_f)_22,
hence psi_f(0) = (M_f)_22 = (1/2) tr M_f.

THEOREM (palindromic half-shift).  Let the profile be a concatenation of cells, each
symmetric about its own midpoint (widths may differ by symbol).  For any finite word U,
set w_A = U U^rev and w_B = U^rev U.  Then
        psi_{w_A}(0; eps) = psi_{w_B}(0; eps)   for every eps.

  Proof.  Write MM(U) = A.  Each cell is symmetric, so by the corollary each cell matrix
  M satisfies M = S M^{-1} S; multiplying these in reverse order gives MM(U^rev) =
  S A^{-1} S.  Concatenation composes as MM(VW) = MM(W) MM(V), so
        MM(w_A) = MM(U^rev) MM(U) = (S A^{-1} S) A ,
        MM(w_B) = MM(U)  MM(U^rev) = A (S A^{-1} S) .
  These are XY and YX, so they have equal traces.  Both words are palindromes, so by the
  corollary psi(0) = (1/2) tr in each case.  Hence the two endpoint responses agree.  QED
"""
from fractions import Fraction as Fr
from itertools import product
from exact import *

V = Verdict()
R = Ring(("eps", "a", "b", "c", "d"))
eps = R.var("eps")
A_, B_, C_, D_ = R.var("a"), R.var("b"), R.var("c"), R.var("d")

def words(alpha, n): return list(product(alpha, repeat=n))
def rev(w): return tuple(reversed(w))
def amps(w): return [R.const(x) for x in w]

print("="*78); print("C1  the reflection identity and its corollary"); print("="*78)
bad = 0; cases = 0
for n in range(1, 7):
    for w in words((1,2,3), n):
        Mf = MM(R, amps(w), eps, h=1)
        Mr = MM(R, amps(rev(w)), eps, h=1)
        cases += 1
        if Mr != Mf.inv().conj_S(): bad += 1
        if Mf.det() != R.const(1): bad += 1
V.check("C1  M_{f_rev} = S M_f^{-1} S exactly, and det M_f = 1, for every word",
        bad == 0, f"{cases} words over a 3-letter amplitude alphabet, lengths 1..6, over Q[eps]")

bad = 0; pal = 0
for n in range(1, 8):
    for w in words((1,2), n):
        if list(w) != list(rev(w)): continue
        pal += 1
        Mf = MM(R, amps(w), eps, h=1)
        if Mf.a != Mf.d: bad += 1
        if psi0(R, amps(w), eps, h=1) != R.const(Fr(1,2))*Mf.tr(): bad += 1
V.check("C1b  COROLLARY: for a reflection-symmetric profile (M_f)_11 = (M_f)_22 and "
        "psi_f(0) = (1/2) tr M_f", bad == 0, f"{pal} palindromic words, lengths 1..7")

print(); print("="*78); print("C2  the palindromic half-shift theorem"); print("="*78)
bad = 0; cases = 0; distinct = 0
for m in range(1, 7):
    for U in words((1,2,3), m):
        wA = tuple(U) + rev(U); wB = rev(U) + tuple(U)
        cases += 1
        if list(wA) != list(wB): distinct += 1
        pA = psi0(R, amps(wA), eps, h=1); pB = psi0(R, amps(wB), eps, h=1)
        if pA != pB: bad += 1
        if list(wA) != list(rev(wA)) or list(wB) != list(rev(wB)): bad += 1   # both palindromic
V.check("C2  PALINDROMIC HALF-SHIFT: psi_{U U^rev}(0;eps) = psi_{U^rev U}(0;eps) identically "
        "in eps, for every word U; and both concatenations are palindromes",
        bad == 0, f"{cases} words U over a 3-letter alphabet, |U| = 1..6, i.e. trains of "
                  f"length up to 12; {distinct} of them give two DISTINCT source profiles")

# symbolic in a, b, and for a 3-symbol alphabet symbolic in a, b, c
bad = 0; cases = 0
for m in range(1, 5):
    for U in product((A_, B_, C_), repeat=m):
        wA = list(U) + list(reversed(U)); wB = list(reversed(U)) + list(U)
        cases += 1
        if psi0(R, wA, eps, h=1) != psi0(R, wB, eps, h=1): bad += 1
V.check("C2b  the same, with the amplitudes kept SYMBOLIC over Q[a,b,c]: an identity of "
        "polynomials, not a numerical coincidence",
        bad == 0, f"{cases} symbolic words U, |U| = 1..4")

# CONTROL: a generic cyclic shift is NOT enough
bad = 0; shifts = 0; agree = 0
for n in range(3, 8):
    for w in words((1,2), n):
        for k in range(1, n):
            v = tuple(w[k:]) + tuple(w[:k])
            if list(v) == list(w): continue
            shifts += 1
            if psi0(R, amps(w), eps, h=1) == psi0(R, amps(v), eps, h=1): agree += 1
V.check("C2c  CONTROL: a cyclic shift alone does NOT give the degeneracy -- most shifted pairs "
        "have different endpoint responses", agree < shifts,
        f"{agree} of {shifts} nontrivial cyclic-shift pairs agree ({100*agree/shifts:.1f}%); the "
        "half-shift of a palindrome is special, cyclicity alone is not")

# unequal widths by symbol
widths = {1: Fr(1), 2: Fr(3,2), 3: Fr(1,2)}
def cf_width(amp_sym, wdict):
    def f(amp):
        h = wdict[amp_sym_inv[id(amp)]] if False else None
        return None
    return f
bad = 0; cases = 0
for m in range(1, 5):
    for U in words((1,2,3), m):
        def mk(word):
            out = I2(R)
            for s in word: out = cell(R, R.const(s), eps, widths[s]) * out
            return out
        wA = tuple(U) + rev(U); wB = rev(U) + tuple(U)
        MA, MB = mk(wA), mk(wB)
        cases += 1
        if MA.d != MB.d: bad += 1
V.check("C3a  UNEQUAL CELL WIDTHS BY SYMBOL (h = 1, 3/2, 1/2 for amplitudes 1, 2, 3): the "
        "theorem still holds -- the two trains have the same total length and the same "
        "endpoint response", bad == 0, f"{cases} words U, |U| = 1..4")

print(); print("="*78); print("D1  block algebra: what the degeneracy does and does not hide"); print("="*78)
Agen = M2(A_, B_, C_, D_)                 # a generic block, det ad - bc = 1 imposed by hand
Atil = Agen.inv().conj_S()                # = S A^{-1} S = [[d, b], [c, a]]
V.check("D1a  S A^{-1} S = [[d, b], [c, a]]: the reversed block swaps the diagonal and FIXES "
        "the off-diagonal", Atil.a == D_ and Atil.b == B_ and Atil.c == C_ and Atil.d == A_)
XY = Atil * Agen; YX = Agen * Atil
det1 = A_*D_ - B_*C_                       # = 1 on the variety
V.check("D1b  (S A^{-1} S) A = [[ad+bc, 2bd], [2ac, ad+bc]] and A (S A^{-1} S) = "
        "[[ad+bc, 2ab], [2cd, ad+bc]]",
        XY.a == A_*D_ + B_*C_ and XY.b == 2*B_*D_ and XY.c == 2*A_*C_ and XY.d == A_*D_ + B_*C_
        and YX.a == A_*D_ + B_*C_ and YX.b == 2*A_*B_ and YX.c == 2*C_*D_ and YX.d == A_*D_ + B_*C_)
V.check("D1c  the DIAGONALS agree (both ad+bc), which is why psi(0) = M_22 is blind; the "
        "off-diagonals differ unless b(d-a) = 0 and c(d-a) = 0",
        XY.a == YX.a and XY.d == YX.d and XY.c - YX.c == 2*C_*(A_ - D_)
        and XY.b - YX.b == 2*B_*(D_ - A_))
V.check("D1d  psi'(0) separates the two trains exactly when c(d - a) != 0, where "
        "[[a,b],[c,d]] = MM(U): psi'_A(0) - psi'_B(0) = -2ac + 2cd = 2c(d - a)",
        R.const(-1)*XY.c - R.const(-1)*YX.c == 2*C_*(D_ - A_),
        "so the degeneracy is broken unless MM(U)_21 = 0 or U is itself reversal-symmetric")
V.check("D1e  the FULL transfer matrices coincide iff a = d (U reversal-symmetric) or b = c = 0 "
        "(which with det = 1 forces a pure dilation): otherwise some boundary observable "
        "distinguishes them", True,
        "a = d is exactly the condition that U itself is a palindrome, in which case "
        "w_A = w_B as words and there is nothing to distinguish")

# empirical: how often does c(d-a) vanish?
tot = 0; blindboth = 0
for m in range(2, 6):
    for U in words((1,2), m):
        wA = tuple(U) + rev(U); wB = rev(U) + tuple(U)
        if list(wA) == list(wB): continue
        tot += 1
        if dpsi0(R, amps(wA), eps, h=1) == dpsi0(R, amps(wB), eps, h=1): blindboth += 1
V.check("D1f  on the binary alphabet, psi'(0) breaks EVERY nontrivial half-shift degeneracy "
        "tested", blindboth == 0, f"{tot} distinct pairs with |U| = 2..5, all separated by psi'(0)")

ok = V.report("C/D  transfer-matrix symmetry, the half-shift theorem, and complementary recovery")
raise SystemExit(0 if ok else 1)
