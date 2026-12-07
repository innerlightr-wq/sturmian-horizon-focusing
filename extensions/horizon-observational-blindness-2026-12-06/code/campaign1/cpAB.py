"""Checkpoint A (Volterra hierarchy) and Checkpoint B (the four-pulse all-orders collision).

Everything exact over Q, or over Q[a,b] where amplitudes are kept symbolic.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from exact import *

V = Verdict()
print("="*78); print("A  the Volterra hierarchy, verified against the transfer matrices"); print("="*78)

# ---- A0.  psi(0;eps) = 1 + sum_m (-eps/2)^m J_m,  for point pulses, checked exactly.
R = Ring(("eps", "a", "b"))
eps, a, b = R.var("eps"), R.var("a"), R.var("b")

def volterra_psi0(R, eps, xs, amps, mmax):
    out = R.const(1)
    for m in range(1, mmax+1):
        Jm = J(m, xs, amps)
        if Jm is None: continue
        out = out + R.const(Fr((-1)**m, 2**m)) * (eps ** m if False else _pw(eps, m)) * Jm
    return out
def _pw(p, m):
    out = p.R.const(1)
    for _ in range(m): out = out * p
    return out

bad = 0; cases = 0
rng_words = [
    (1,), (1,2), (2,1), (1,1,1), (1,2,3), (3,1,2), (2,2,1,3), (1,3,2,2,1),
    (1,1,2,2,1), (1,2,1,1,2), (2,1,1,2), (1,2,2,1), (1,2,3,4,5,1),
]
for w in rng_words:
    n = len(w); h = 1
    xs = [Fr(2*i+1, 2) for i in range(n)]            # cell centres, unit cells, L = n
    amps = [R.const(c) for c in w]
    lhs = psi0(R, [R.const(c) for c in w], eps, h=1)
    rhs = volterra_psi0(R, eps, xs, amps, n)
    cases += 1
    if lhs != rhs: bad += 1
V.check("A0  psi(0;eps) = 1 + sum_{m>=1} (-eps/2)^m J_m exactly, with J_m the ordered Volterra "
        "integral; and J_m = 0 for m > #pulses",
        bad == 0, f"{cases} point-pulse words, transfer matrix vs Volterra series, over Q[eps]")

# ---- A1.  first order depends only on the zeroth and first moments
bad = 0; cases = 0
for w in rng_words:
    n = len(w); xs = [Fr(2*i+1, 2) for i in range(n)]; L = Fr(n)
    M0 = sum(Fr(c) for c in w)
    M1_translated = sum(Fr(c)*x for c, x in zip(w, xs))     # in x = lambda + L
    J1 = J(1, xs, [R.const(c) for c in w]).rational()
    c1 = psi0(R, [R.const(c) for c in w], eps, h=1).coeff(eps=1).rational()
    dA1 = (R.const(1) - psi0(R, [R.const(c) for c in w], eps, h=1)**2
           if False else None)
    cases += 1
    if J1 != M1_translated: bad += 1
    if c1 != Fr(-1,2)*J1: bad += 1
    # area response first-order coefficient = +J1  (dA = 1 - psi^2, psi = 1 - (eps/2)J1 + ...)
    dA = arearesp(R, [R.const(c) for c in w], eps, h=1)
    if dA.coeff(eps=1).rational() != J1: bad += 1
V.check("A1  FIRST-ORDER BLINDNESS: the area response coefficient is exactly J_1 = int x f(x) dx, "
        "i.e. it sees only the zeroth and first moments of the stress profile",
        bad == 0, f"{cases} words; J_1 = sum a_i x_i verified against the exact transfer matrix")

# ---- A2.  second-order area expansion  dA = eps J1 - eps^2 (J1^2/4 + J2/2) + O(eps^3)
bad = 0
for w in rng_words:
    n = len(w); xs = [Fr(2*i+1, 2) for i in range(n)]
    amps = [R.const(c) for c in w]
    J1 = J(1, xs, amps); J2 = J(2, xs, amps)
    J2 = R.const(0) if J2 is None else J2
    dA = arearesp(R, amps, eps, h=1)
    want2 = R.const(-1) * (R.const(Fr(1,4))*J1*J1 + R.const(Fr(1,2))*J2)
    if dA.coeff(eps=1) != J1: bad += 1
    if dA.coeff(eps=2) != want2: bad += 1
V.check("A2  dA_f(eps) = eps J_1 - eps^2 (J_1^2/4 + J_2/2) + O(eps^3), exactly",
        bad == 0, f"{len(rng_words)} words, coefficients compared as exact rationals")

# ---- A2b.  the five-slot second-order separation witness
xs5 = [Fr(2*i+1, 2) for i in range(5)]
fA = [R.const(c) for c in (1,1,2,2,1)]
fB = [R.const(c) for c in (1,2,1,1,2)]
J1A, J1B = J(1, xs5, fA).rational(), J(1, xs5, fB).rational()
J2A, J2B = J(2, xs5, fA).rational(), J(2, xs5, fB).rational()
tot = lambda w: sum(w)
V.check("A2b  five-slot witness f_A=(1,1,2,2,1), f_B=(1,2,1,1,2): identical total stress 7 and "
        "identical J_1 = 37/2, but DIFFERENT J_2",
        tot((1,1,2,2,1)) == tot((1,2,1,1,2)) == 7 and J1A == J1B == Fr(37,2) and J2A != J2B,
        f"J_2(f_A) = {J2A}, J_2(f_B) = {J2B}   (ChatGPT reported 48 and 54)")
V.check("A2b(values)  the reported values J_2(f_A) = 48 and J_2(f_B) = 54 are CONFIRMED",
        J2A == 48 and J2B == 54)
dAA = arearesp(R, fA, eps, h=1); dAB = arearesp(R, fB, eps, h=1)
diff2 = (dAA - dAB).coeff(eps=2).rational()
V.check("A2b(area)  the resulting second-order area-response difference is exactly "
        f"dA_A - dA_B = {diff2} eps^2 + O(eps^3) = -(J_2A - J_2B)/2 eps^2",
        diff2 == Fr(-1,2)*(J2A - J2B) and diff2 == 3,
        "so increasing perturbative resolution RESTORES information lost at first order")

print(); print("="*78); print("B  the four-pulse exact all-orders collision"); print("="*78)
# symbolic amplitudes a, b
wA = [a, b, b, a]
wB = [b, a, a, b]
xs4 = [Fr(2*i+1, 2) for i in range(4)]
JA = {m: J(m, xs4, wA) for m in range(1, 6)}
JB = {m: J(m, xs4, wB) for m in range(1, 6)}
claims = {1: 4*(a+b),
          2: R.const(Fr(3,2))*a*a + 7*a*b + R.const(Fr(3,2))*b*b,
          3: 2*a*a*b + 2*a*b*b,
          4: R.const(Fr(1,2))*a*a*b*b}
ok = all(JA[m] == claims[m] for m in (1,2,3,4)) and JA[5] is None
V.check("B1  the reported symbolic moments are CONFIRMED for w_A = (a,b,b,a): "
        "J_1 = 4(a+b), J_2 = 3a^2/2 + 7ab + 3b^2/2, J_3 = 2a^2 b + 2a b^2, J_4 = a^2 b^2 / 2, "
        "and J_m = 0 for m > 4", ok,
        f"J_1={JA[1]} | J_2={JA[2]} | J_3={JA[3]} | J_4={JA[4]}")
V.check("B2  w_B = (b,a,a,b) has the SAME J_m for every m -- not merely the same J_1",
        all(JA[m] == JB[m] for m in (1,2,3,4)) and JB[5] is None)

pA = psi0(R, wA, eps, h=1); pB = psi0(R, wB, eps, h=1)
V.check("B3  EXACT ALL-ORDERS COLLISION, symbolic in a and b: psi_A(0;eps) = psi_B(0;eps) "
        "identically as polynomials in Q[a,b][eps]", pA == pB,
        f"degree {pA.deg('eps')} in eps, {len(pA.c)} monomials, compared coefficientwise")
dA_A = arearesp(R, wA, eps, h=1); dA_B = arearesp(R, wB, eps, h=1)
V.check("B4  hence the area responses agree identically: dA_A(eps) = dA_B(eps) for EVERY eps "
        "and every a, b > 0", dA_A == dA_B)

pA21 = pA.subs(a=2, b=1)
target = (R.const(1) - 6*eps + R.const(Fr(43,8))*eps*eps
          - R.const(Fr(3,2))*eps*eps*eps + R.const(Fr(1,8))*eps*eps*eps*eps)
V.check("B5  at a = 2, b = 1 the endpoint polynomial is CONFIRMED to be "
        "1 - 6 eps + (43/8) eps^2 - (3/2) eps^3 + (1/8) eps^4",
        pA21 == target, f"computed: {pA21}")

print(); print("="*78); print("B1  the two sources are genuinely different"); print("="*78)
# Distinguishing statistics at a = 2, b = 1
A, B = (2,1,1,2), (1,2,2,1)
def stats(w):
    n = len(w); xs = [Fr(2*i+1,2) for i in range(n)]; L = Fr(n)
    M0 = sum(Fr(c) for c in w)
    M1 = sum(Fr(c)*x for c, x in zip(w, xs))
    mid = L/2
    cen = M1/M0
    mu2 = sum(Fr(c)*(x-mid)**2 for c, x in zip(w, xs))             # about the window midpoint
    mu2c = sum(Fr(c)*(x-cen)**2 for c, x in zip(w, xs))            # about the centroid
    return M0, M1, cen, mu2, mu2c
sA, sB = stats(A), stats(B)
V.check("B1a  identical total stress and identical energy centroid",
        sA[0] == sB[0] == 6 and sA[1] == sB[1] == 12 and sA[2] == sB[2] == 2,
        f"M_0 = {sA[0]}, M_1 = {sA[1]}, centroid = {sA[2]} = window midpoint L/2 = 2")
V.check("B1b  DIFFERENT unnormalised second central moments about the window midpoint; the "
        f"reported values 19/2 and 11/2 are CONFIRMED",
        sA[3] == Fr(19,2) and sB[3] == Fr(11,2),
        f"mu_2(w_A = (2,1,1,2)) = {sA[3]},  mu_2(w_B = (1,2,2,1)) = {sB[3]}")
V.check("B1c  the sources are DISTINCT and are NOT related by reflection: both are individually "
        "palindromic, so reversal fixes each one",
        list(A) != list(B) and list(A) == list(A)[::-1] and list(B) == list(B)[::-1],
        "the degeneracy is therefore NOT the known reversal identity")

# intermediate trajectory: psi at the cell boundaries
def traj(w):
    out = []; cur = I2(R)
    for amp in w:
        cur = cell(R, R.const(amp), eps, 1) * cur
        out.append(cur)
    return out
tA, tB = traj(A), traj(B)
# psi at interior point x_k, given the endpoint data at x = L: v(x_k) = MM(0->x_k) MM^{-1} (1,0)
full_A, full_B = tA[-1], tB[-1]
def psi_at(prefix, full):
    v = full.inv()                       # v(0) = (full_22, -full_21)
    p0, d0 = v.a*0 + full.d, R.const(-1)*full.c
    return prefix.a*p0 + prefix.b*d0
inter_differ = [ (psi_at(tA[k], full_A) != psi_at(tB[k], full_B)) for k in range(3) ]
V.check("B1d  the INTERMEDIATE area trajectory differs: psi(x_k) is a different polynomial for "
        "w_A and w_B at the interior cell boundaries",
        any(inter_differ), f"differs at cell boundaries {[k+1 for k,t in enumerate(inter_differ) if t]} of 1,2,3")

dpA = dpsi0(R, wA, eps, h=1); dpB = dpsi0(R, wB, eps, h=1)
V.check("B1e  the INITIAL EXPANSION separates the sources: psi'_A(0;eps) != psi'_B(0;eps)",
        dpA != dpB, f"difference = {(dpA - dpB).subs(a=2,b=1)}")
dpA21, dpB21 = dpA.subs(a=2,b=1), dpB.subs(a=2,b=1)
V.check("B1f  at a = 2, b = 1 the reported coefficients are CONFIRMED: "
        "psi'_A(0) = 3 eps - (25/4) eps^2 + O(eps^3) and psi'_B(0) = 3 eps - (19/4) eps^2 + O(eps^3)",
        dpA21.coeff(eps=1).rational() == 3 and dpA21.coeff(eps=2).rational() == Fr(-25,4)
        and dpB21.coeff(eps=1).rational() == 3 and dpB21.coeff(eps=2).rational() == Fr(-19,4),
        f"psi'_A = {dpA21}   |   psi'_B = {dpB21}")

ok = V.report("A/B  Volterra hierarchy and the four-pulse exact all-orders collision")
raise SystemExit(0 if ok else 1)
