"""Exact arithmetic for the finite-window Raychaudhuri horizon model.

Everything here is EXACT: multivariate polynomials over Q with `fractions.Fraction`
coefficients, and 2x2 matrices over that ring.  No floating point is used for any
assertion.  A `Verdict` harness makes every printed claim a computed boolean.

MODEL (repository conventions, translated by x = lambda + L so x in [0, L]).
    psi'' = -(eps/2) f(x) psi ,    psi(L) = 1 ,  psi'(L) = 0 ,
and we read off psi(0), psi'(0).  Area response  dA = 1 - psi(0)^2.

TRANSFER MATRICES (forward, from x = 0 to x = L; v = (psi, psi')^T):
    free flight over d :  P(d) = [[1, d], [0, 1]]
    point pulse a      :  B_a   = [[1, 0], [-eps a/2, 1]]
    cell of width h with the pulse at its centre :  M_a = P(h/2) B_a P(h/2)
For a word w = (a_1, ..., a_n) read left to right in x, the full matrix is
    MM(w) = M_{a_n} ... M_{a_1}            (rightmost factor acts first)
so that v(L) = MM(w) v(0).  Since det MM = 1 and v(L) = (1,0)^T,
    v(0) = MM^{-1}(1,0)^T = (MM_22, -MM_21)^T,
i.e.   psi(0) = MM_22   and   psi'(0) = -MM_21.
"""
from fractions import Fraction as Fr
from itertools import combinations, product

# ---------------------------------------------------------------- verdict
class Verdict:
    def __init__(self): self.rows = []
    def check(self, label, cond, detail=""):
        self.rows.append((label, bool(cond), detail)); return bool(cond)
    def report(self, title):
        print("=" * 78); print(title); print("=" * 78)
        ok = True
        for l, c, d in self.rows:
            print(("   [PASS] " if c else "   [FAIL] ") + l + (("   " + d) if d else "")); ok &= c
        print("   -> all assertions in this block: " + ("PASS" if ok else "FAIL"))
        return ok

# ---------------------------------------------- multivariate polynomials over Q
class Ring:
    """A polynomial ring Q[v_0, ..., v_{k-1}] with a fixed variable ordering."""
    def __init__(self, names): self.names = tuple(names); self.n = len(names)
    def const(self, c): 
        c = Fr(c)
        return Poly(self, {} if c == 0 else {(0,) * self.n: c})
    def var(self, name):
        i = self.names.index(name); e = [0]*self.n; e[i] = 1
        return Poly(self, {tuple(e): Fr(1)})

class Poly:
    __slots__ = ("R", "c")
    def __init__(self, R, c): self.R = R; self.c = {k: v for k, v in c.items() if v != 0}
    def _co(self, o): return o if isinstance(o, Poly) else self.R.const(o)
    def __add__(self, o):
        o = self._co(o); d = dict(self.c)
        for k, v in o.c.items(): d[k] = d.get(k, Fr(0)) + v
        return Poly(self.R, d)
    __radd__ = __add__
    def __neg__(self): return Poly(self.R, {k: -v for k, v in self.c.items()})
    def __sub__(self, o): return self + (-self._co(o))
    def __rsub__(self, o): return self._co(o) + (-self)
    def __mul__(self, o):
        o = self._co(o); d = {}
        for k1, v1 in self.c.items():
            for k2, v2 in o.c.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                d[k] = d.get(k, Fr(0)) + v1 * v2
        return Poly(self.R, d)
    __rmul__ = __mul__
    def __eq__(self, o): return self.c == self._co(o).c
    def __hash__(self): return hash(frozenset(self.c.items()))
    def is_zero(self): return not self.c
    def coeff(self, **kw):
        """Coefficient of the monomial given by keyword exponents, as a Poly in the rest."""
        idx = {self.R.names.index(k): v for k, v in kw.items()}
        d = {}
        for k, v in self.c.items():
            if all(k[i] == e for i, e in idx.items()):
                kk = tuple(0 if i in idx else k[i] for i in range(self.R.n))
                d[kk] = d.get(kk, Fr(0)) + v
        return Poly(self.R, d)
    def deg(self, name):
        i = self.R.names.index(name)
        return max((k[i] for k in self.c), default=-1)
    def subs(self, **kw):
        """Substitute rational values for some variables; returns a Poly in the rest."""
        idx = {self.R.names.index(k): Fr(v) for k, v in kw.items()}
        d = {}
        for k, v in self.c.items():
            val = v; kk = list(k)
            for i, x in idx.items(): val *= x ** k[i]; kk[i] = 0
            kk = tuple(kk); d[kk] = d.get(kk, Fr(0)) + val
        return Poly(self.R, d)
    def rational(self):
        assert all(all(e == 0 for e in k) for k in self.c), "not a constant"
        return self.c.get((0,) * self.R.n, Fr(0))
    def __str__(self):
        if not self.c: return "0"
        out = []
        for k in sorted(self.c, key=lambda t: (sum(t), t)):
            v = self.c[k]
            mon = "*".join(f"{n}^{e}" if e > 1 else n
                           for n, e in zip(self.R.names, k) if e)
            out.append(f"{v}" + ("*" + mon if mon else ""))
        return " + ".join(out).replace("+ -", "- ")
    __repr__ = __str__

# ------------------------------------------------------------- 2x2 matrices
class M2:
    __slots__ = ("a", "b", "c", "d")
    def __init__(self, a, b, c, d): self.a, self.b, self.c, self.d = a, b, c, d
    def __mul__(self, o):
        return M2(self.a*o.a + self.b*o.c, self.a*o.b + self.b*o.d,
                  self.c*o.a + self.d*o.c, self.c*o.b + self.d*o.d)
    def inv(self):   # assumes det = 1
        return M2(self.d, -self.b, -self.c, self.a)
    def conj_S(self):
        """S M S with S = diag(1,-1):  negates the off-diagonal entries."""
        return M2(self.a, -self.b, -self.c, self.d)
    def det(self): return self.a*self.d - self.b*self.c
    def tr(self): return self.a + self.d
    def __eq__(self, o):
        return self.a == o.a and self.b == o.b and self.c == o.c and self.d == o.d
    def __str__(self): return f"[[{self.a}, {self.b}], [{self.c}, {self.d}]]"
    __repr__ = __str__

def I2(R): return M2(R.const(1), R.const(0), R.const(0), R.const(1))
def P(R, d): return M2(R.const(1), R.const(d), R.const(0), R.const(1))
def Bpulse(R, amp, eps): return M2(R.const(1), R.const(0), R.const(-1)*eps*amp*R.const(Fr(1,2)), R.const(1))
def cell(R, amp, eps, h):
    """Point pulse of amplitude `amp` at the centre of a cell of width h."""
    return P(R, Fr(h, 2)) * Bpulse(R, amp, eps) * P(R, Fr(h, 2))

def MM(R, word, eps, h=1, cellfn=None):
    """Full forward transfer matrix of a word of cell amplitudes (left to right in x)."""
    cf = cellfn or (lambda amp: cell(R, amp, eps, h))
    out = I2(R)
    for amp in word:          # rightmost factor acts first => multiply on the LEFT
        out = cf(amp) * out
    return out

def psi0(R, word, eps, h=1, cellfn=None):
    M = MM(R, word, eps, h, cellfn); return M.d
def dpsi0(R, word, eps, h=1, cellfn=None):
    M = MM(R, word, eps, h, cellfn); return R.const(-1) * M.c
def arearesp(R, word, eps, h=1, cellfn=None):
    p = psi0(R, word, eps, h, cellfn); return R.const(1) - p*p

# ----------------------------------------------- Volterra moments for point pulses
def J(m, xs, amps):
    """J_m for f = sum_i amps_i delta(x - xs_i), xs strictly increasing rationals.

        J_m = sum_{i_1<...<i_m}  x_{i_1} * prod_{j=1}^{m-1}(x_{i_{j+1}} - x_{i_j})
                                        * prod_j amps_{i_j}
    """
    if m == 0: return None
    tot = None
    for idx in combinations(range(len(xs)), m):
        term = None
        w = Fr(xs[idx[0]])
        for j in range(m - 1): w *= Fr(xs[idx[j+1]]) - Fr(xs[idx[j]])
        term = amps[idx[0]].R.const(w) if hasattr(amps[idx[0]], "R") else w
        for j in idx: term = term * amps[j]
        tot = term if tot is None else tot + term
    return tot
