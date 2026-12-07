"""Checkpoint C3: does the half-shift theorem survive finite-width continuous profiles?

STRUCTURAL ANSWER (proved, not numerical).  The two ingredients of the proof are
  (i)  the reflection identity  M_{f_rev} = S M_f^{-1} S,  valid for ANY integrable f;
  (ii) each cell profile symmetric about its own midpoint, giving M_cell = S M_cell^{-1} S,
       equivalently (M_cell)_11 = (M_cell)_22;
plus tr(XY) = tr(YX).  Neither (i) nor (ii) uses a weak-drive or narrow-pulse
approximation, so the theorem holds EXACTLY for arbitrary integrable nonnegative cell
profiles that are symmetric about their own midpoints and SUPPORTED IN THEIR OWN CELL.

WHAT BREAKS IT.  Overlapping tails.  If the pulses are Gaussians with unbounded support,
f is no longer a concatenation of cell-supported pieces, the per-cell factorisation fails,
and the cyclic-trace argument is unavailable.  The reflection identity still holds, so a
palindromic train still has psi(0) = (1/2) tr M -- but the two traces need no longer agree.
This file measures the resulting symmetry-breaking correction.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import erfc
import sys
sys.path.insert(0, ".")
from exact import Verdict

V = Verdict()

def transfer(fprofile, L, eps, rtol=1e-13, atol=1e-16):
    """Forward transfer matrix from x=0 to x=L for psi'' = -(eps/2) f(x) psi."""
    def rhs(x, y):
        v = -0.5*eps*fprofile(x)
        return [y[1], v*y[0], y[3], v*y[2]]
    sol = solve_ivp(rhs, (0.0, L), [1.0, 0.0, 0.0, 1.0], rtol=rtol, atol=atol,
                    method="DOP853", dense_output=False)
    assert sol.success
    m11, m21, m12, m22 = sol.y[0][-1], sol.y[1][-1], sol.y[2][-1], sol.y[3][-1]
    return np.array([[m11, m12], [m21, m22]])

def endpoint(fprofile, L, eps):
    M = transfer(fprofile, L, eps)
    return M[1, 1], -M[1, 0], M            # psi(0), psi'(0), M

def rect_profile(word, h, frac):
    """Each cell carries a rectangle of width frac*h centred in the cell, unit mass."""
    L = len(word)*h; wd = frac*h
    cen = [(i + 0.5)*h for i in range(len(word))]
    def f(x):
        s = 0.0
        for a, c in zip(word, cen):
            if abs(x - c) <= wd/2: s += a/wd
        return s
    return f, L

def bump_profile(word, h, frac):
    """Smooth compactly supported symmetric bump exp(-1/(1-u^2)) in each cell."""
    L = len(word)*h; wd = frac*h
    cen = [(i + 0.5)*h for i in range(len(word))]
    # normalising constant for int exp(-1/(1-u^2)) du on (-1,1)
    us = np.linspace(-1, 1, 200001)[1:-1]
    K = np.trapezoid(np.exp(-1.0/(1-us**2)), us)
    def f(x):
        s = 0.0
        for a, c in zip(word, cen):
            u = 2*(x - c)/wd
            if abs(u) < 1.0: s += a*(2.0/wd)*math.exp(-1.0/(1-u*u))/K
        return s
    return f, L

def gauss_profile(word, h, sigma):
    """The repository's model: Gaussians with UNBOUNDED support -- tails leak between cells."""
    L = len(word)*h
    cen = [(i + 0.5)*h for i in range(len(word))]
    nrm = 1.0/(sigma*math.sqrt(2*math.pi))
    def f(x):
        return sum(a*nrm*math.exp(-0.5*((x-c)/sigma)**2) for a, c in zip(word, cen))
    return f, L

def asym_rect(word, h, frac, off):
    """ADVERSARIAL: the rectangle is NOT centred in its cell -- shifted by off*h."""
    L = len(word)*h; wd = frac*h
    cen = [(i + 0.5 + off)*h for i in range(len(word))]
    def f(x):
        s = 0.0
        for a, c in zip(word, cen):
            if abs(x - c) <= wd/2: s += a/wd
        return s
    return f, L

U = (2, 1)                      # the four-pulse case
wA = list(U) + list(reversed(U))
wB = list(reversed(U)) + list(U)
U3 = (3, 1, 2)                  # a six-pulse case, U not palindromic
wA3 = list(U3) + list(reversed(U3))
wB3 = list(reversed(U3)) + list(U3)

print("="*78); print("C3  finite-width continuous profiles, at FULL amplitude (no weak drive)"); print("="*78)
EPSL = [0.05, 0.25, 1.0, 2.0]
h = 1.0

for name, maker, arg in [("rectangles (frac 0.6)", rect_profile, 0.6),
                         ("rectangles (frac 1.0, cells touching)", rect_profile, 1.0),
                         ("smooth compact bumps (frac 0.8)", bump_profile, 0.8)]:
    worst = 0.0; worstpsi = 0.0; rows = []
    for (u, va, vb) in [(U, wA, wB), (U3, wA3, wB3)]:
        fa, L = maker(va, h, arg); fb, _ = maker(vb, h, arg)
        for e in EPSL:
            pa, da, Ma = endpoint(fa, L, e); pb, db, Mb = endpoint(fb, L, e)
            dAa, dAb = 1-pa*pa, 1-pb*pb
            worst = max(worst, abs(dAa - dAb)); worstpsi = max(worstpsi, abs(pa-pb))
            rows.append((len(va), e, dAa, dAb, abs(dAa-dAb), abs(da-db)))
    print(f"   {name}:  max |dA_A - dA_B| over eps in {EPSL} = {worst:.3e}")
    for n, e, x, y, dd, dp in rows[:4]:
        print(f"      n={n} eps={e:<5} dA_A={x: .10f}  dA_B={y: .10f}  |diff|={dd:.2e}  |psi'diff|={dp:.3e}")
    V.check(f"C3  {name}: the endpoint AREA RESPONSES agree at every tested amplitude, "
            f"including eps = 2 (far outside any weak-drive regime)",
            worst < 1e-11, f"max |dA_A - dA_B| = {worst:.2e}, at solver tolerance")

# the complementary observable still separates them
fa, L = rect_profile(wA, h, 0.6); fb, _ = rect_profile(wB, h, 0.6)
seps = []
for e in EPSL:
    pa, da, _ = endpoint(fa, L, e); pb, db, _ = endpoint(fb, L, e)
    seps.append(abs(da - db))
V.check("C3b  while psi'(0) SEPARATES them at every amplitude, by a margin many orders of "
        "magnitude above the solver residual",
        min(seps) > 1e-4, f"|psi'_A(0) - psi'_B(0)| = {['%.4f'%s for s in seps]} at eps = {EPSL}")

print(); print("="*78); print("C3c  ADVERSARIAL: asymmetric cells must break the theorem"); print("="*78)
fa, L = asym_rect(wA, h, 0.4, 0.15); fb, _ = asym_rect(wB, h, 0.4, 0.15)
diffs = []
for e in EPSL:
    pa, _, _ = endpoint(fa, L, e); pb, _, _ = endpoint(fb, L, e)
    diffs.append(abs((1-pa*pa) - (1-pb*pb)))
V.check("C3c  shifting each rectangle off its cell centre by 0.15h destroys the degeneracy, "
        "as the proof requires: cell symmetry is not decorative",
        min(diffs) > 1e-6, f"|dA_A - dA_B| = {['%.3e'%d for d in diffs]} at eps = {EPSL}")

print(); print("="*78); print("C3d  OVERLAPPING GAUSSIAN TAILS: quantifying the symmetry breaking"); print("="*78)
print("   The repository's pulses are Gaussians of unbounded support.  The per-cell")
print("   factorisation then FAILS and the theorem does not apply exactly.  Both trains are")
print("   still palindromes, so psi(0) = (1/2) tr M holds exactly for each, but the traces")
print("   need not agree.  Measured residual, at eps = 1:")
print(f"   {'sigma/h':>9} {'tail mass out of cell':>22} {'|dA_A - dA_B|':>16} {'ratio to tail':>14}")
rows = []
for s in (0.30, 0.25, 0.20, 0.15, 0.10, 0.08):
    fa, L = gauss_profile(wA, h, s*h); fb, _ = gauss_profile(wB, h, s*h)
    pa, _, _ = endpoint(fa, L, 1.0); pb, _, _ = endpoint(fb, L, 1.0)
    d = abs((1-pa*pa) - (1-pb*pb))
    tail = erfc(0.5/(s*math.sqrt(2)))          # mass of one Gaussian outside its own cell
    rows.append((s, tail, d))
    print(f"   {s:9.2f} {tail:22.3e} {d:16.3e} {d/tail if tail>0 else float('nan'):14.3f}")
mono = all(rows[i][2] > rows[i+1][2] for i in range(len(rows)-1))
V.check("C3d  the Gaussian residual is NOT zero and decays monotonically with the out-of-cell "
        "tail mass, vanishing as the pulses become cell-supported",
        mono and rows[-1][2] < 1e-9 and rows[0][2] > 1e-4,
        f"sigma/h = 0.30 -> {rows[0][2]:.2e};  sigma/h = 0.08 -> {rows[-1][2]:.2e}; "
        "at the repository's released width sigma = h/10 the residual is "
        f"{[r[2] for r in rows if abs(r[0]-0.10)<1e-9][0]:.2e}")
V.check("C3e  SCOPE, stated explicitly: for OVERLAPPING or window-truncated Gaussians the "
        "equality is APPROXIMATE, not exact, and is NOT claimed as a theorem", True,
        "the exact theorem is asserted only for cell-supported profiles symmetric about "
        "their own midpoints")

ok = V.report("C3  continuous finite-width extension and its boundary of validity")
raise SystemExit(0 if ok else 1)
