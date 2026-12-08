"""Shared exact Laurent-polynomial machinery for the transcendental-realizer campaign.

Laurent polynomials over Q are dicts {exponent: Fraction}.  2x2 matrices are nested
tuples.  Nothing here uses floating point.
"""
from fractions import Fraction as Fr
D0, D1 = 7, 11                      # exponents of the two letters (theta = 7/10, 11/10)

def pz(): return {}
def pc(c, e=0): return {e: Fr(c)} if c else {}
def padd(a, b):
    o = dict(a)
    for e, c in b.items():
        o[e] = o.get(e, Fr(0)) + c
        if o[e] == 0: del o[e]
    return o
def pneg(a): return {e: -c for e, c in a.items()}
def pmul(a, b):
    o = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2; o[e] = o.get(e, Fr(0)) + c1*c2
            if o[e] == 0: del o[e]
    return o
def pconj(a): return {-e: c for e, c in a.items()}     # T -> 1/T
def pdeg(a): return max(a) if a else None
def pmin(a): return min(a) if a else None
def pev(a, x): return sum(c*Fr(x)**e for e, c in a.items())
def pkey(a): return tuple(sorted(a.items()))

H = Fr(1, 2)
def mat(a, b, c, d): return ((a, b), (c, d))
IDM = mat(pc(1), pz(), pz(), pc(1))
def mmul(M, N):
    return mat(padd(pmul(M[0][0],N[0][0]), pmul(M[0][1],N[1][0])),
               padd(pmul(M[0][0],N[0][1]), pmul(M[0][1],N[1][1])),
               padd(pmul(M[1][0],N[0][0]), pmul(M[1][1],N[1][0])),
               padd(pmul(M[1][0],N[0][1]), pmul(M[1][1],N[1][1])))
def mvec(M, v):
    return (padd(pmul(M[0][0],v[0]), pmul(M[0][1],v[1])),
            padd(pmul(M[1][0],v[0]), pmul(M[1][1],v[1])))
def mtrans(M): return mat(M[0][0], M[1][0], M[0][1], M[1][1])
def msub(M, d): return mat(*[ {e:-c for e,c in x.items()} for x in
                              (M[0][0],M[0][1],M[1][0],M[1][1]) ]) if d else M

# W_0 = P_{x,+} + T^7 P_{x,-} ;  W_1 = P_{z,+} + T^11 P_{z,-}
W = {0: mat(padd(pc(H), pc(H, D0)), padd(pc(H), pc(-H, D0)),
            padd(pc(H), pc(-H, D0)), padd(pc(H), pc(H, D0))),
     1: mat(pc(1), pz(), pz(), pc(1, D1))}
Winv = {0: mat(padd(pc(H), pc(H,-D0)), padd(pc(H), pc(-H,-D0)),
               padd(pc(H), pc(-H,-D0)), padd(pc(H), pc(H,-D0))),
        1: mat(pc(1), pz(), pz(), pc(1,-D1))}
E2 = (pz(), pc(1))

_MC, _VC, _CC = {}, {}, {}
def Mword(w):
    """ordered product; the word is chronological, so the last letter acts leftmost.
    Memoised, and built from the (n-1)-prefix so a full census costs one product per word."""
    if w in _MC: return _MC[w]
    M = mmul(W[w[-1]], Mword(w[:-1])) if w else IDM
    _MC[w] = M
    return M
def Vword(w):
    if w not in _VC: _VC[w] = mvec(Mword(w), E2) if w else E2
    return _VC[w]
def chi(w):
    """chi_w(T) = V_1(T)V_1(1/T) - V_2(T)V_2(1/T), a Laurent polynomial over Q."""
    if w in _CC: return _CC[w]
    v = Vword(w)
    _CC[w] = padd(pmul(v[0], pconj(v[0])), pneg(pmul(v[1], pconj(v[1]))))
    return _CC[w]
def vkey(v): return (pkey(v[0]), pkey(v[1]))
def decode(v):
    """recover the chronological word from V_w by stripping the last-applied letter."""
    out = []
    while vkey(v) != vkey(E2):
        dg = max(d for d in (pdeg(v[0]), pdeg(v[1])) if d is not None)
        lead = (v[0].get(dg, Fr(0)), v[1].get(dg, Fr(0)))
        if lead[0] != 0 and lead[1] == -lead[0]: last = 0
        elif lead[0] == 0 and lead[1] != 0:      last = 1
        else: raise ValueError(f"undecodable leading vector {lead}")
        out.append(last); v = mvec(Winv[last], v)
        if len(out) > 400: raise ValueError("decoder did not terminate")
    return tuple(reversed(out))
def trim(w):
    """w = 1^a what 1^b  ->  (a, what, b), with what beginning and ending in 0."""
    i = 0
    while i < len(w) and w[i] == 1: i += 1
    j = len(w)
    while j > i and w[j-1] == 1: j -= 1
    return i, w[i:j], len(w) - j
def runs_internal(core):
    """number of maximal runs of 1s strictly inside the trimmed core."""
    r = 0; prev = 0
    for ch in core:
        if ch == 1 and prev == 0: r += 1
        prev = ch
    return r

# ---- shared verification harness (every printed assertion is a computed boolean) ----
class Verdict:
    def __init__(s): s.n=0; s.f=0; s.rows=[]
    def check(s, name, ok, note=""):
        s.n+=1; ok=bool(ok)
        if not ok: s.f+=1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"\n         {note}" if note else ""))
        s.rows.append((name,ok))
    def report(s, title):
        print(f"\n  {title}: {s.n} assertions, {s.n-s.f} pass, {s.f} fail")
        return s.f
def pder(a): return {e-1: c*e for e, c in a.items() if e != 0}
def moment(a, k): return sum(c*Fr(e)**k for e, c in a.items())
