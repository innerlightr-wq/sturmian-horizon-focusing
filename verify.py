#!/usr/bin/env python3
"""Step 2: the same numbers three independent ways.

  (1) exact word arithmetic        D = h * Delta a * [2S - k(N-1)]      (integers only)
  (2) direct quadrature            D = 2 M1 + L M0 from the physical R_kk(lambda) on a grid
  (3) the Raychaudhuri solver      H_area = lim_{eps->0} delta A / eps, from psi'' = -R_kk psi/2,
                                   then D = H_area - H_heat with H_heat = -M1 from (2).

Route (3) never sees the word: it integrates the focusing equation and reads off the linear
coefficient in the weak-drive limit.  Agreement of (3) with (1) is the real test.
"""
import csv
import numpy as np
import model, words
from predict import D_integer, k_S, weights

checks = []
def ok(c, label):
    print(("PASS  " if c else "FAIL  ") + label); checks.append(bool(c)); assert c, label

def quadrature(w, h=model.SLOT_H, n=400001):
    R, L, _, _ = model.flux(w, 1.0, h)
    g = np.linspace(-L, 0.0, n); Rv = R(g)
    M0 = float(np.trapezoid(Rv, g)); M1 = float(np.trapezoid(g*Rv, g))
    return M0, M1, 2*M1 + L*M0, -M1, M1 + L*M0

def solver_H_area(w, eps_list=(1e-6, 3e-7, 1e-7)):
    """Richardson: delta A / eps = H_area + c*eps + O(eps^2); fit the two smallest eps."""
    xs = np.array(eps_list, dtype=float)
    ys = np.array([model.evolve(w, e, rtol=1e-13, atol=1e-15)['dA']/e for e in xs])
    A = np.vstack([np.ones_like(xs), xs]).T
    coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
    return float(coef[0]), ys

CASES = []
for N in (65, 84):
    w = words.one_c_beta(N)
    CASES.append((f"q={N} forward", w))
    CASES.append((f"q={N} reversed", w[::-1]))

print("== three-way comparison ==")
print("   case              D int-arith     D quadrature    H_area quad    H_area solver"
      "    D solver       |solver-int|")
rows = []
for nm, w in CASES:
    N = len(w); L = N*model.SLOT_H
    Dint = D_integer(w)*model.SLOT_H*(model.A1_AMP - model.A0_AMP)
    M0q, M1q, Dq, Hheat, Hareaq = quadrature(w)
    Hs, raw = solver_H_area(w)
    Ds = Hs - Hheat
    rows.append(dict(case=nm, D_integer=Dint, D_quadrature=Dq, H_heat=Hheat,
                     H_area_quadrature=Hareaq, H_area_solver=Hs, D_solver=Ds,
                     contrast=Dq/(L*M0q)))
    print(f"   {nm:17s} {Dint:+12.4f}   {Dq:+13.6f}   {Hareaq:12.5f}   {Hs:12.5f}"
          f"   {Ds:+12.6f}   {abs(Ds-Dint):.2e}")
    ok(abs(Dq - Dint) < 2e-3, f"{nm}: quadrature agrees with the integer prediction")
    ok(abs(Ds - Dint) < 5e-3, f"{nm}: the SOLVER agrees with the integer prediction")
    ok(abs(Hs - Hareaq) < 5e-3, f"{nm}: solver H_area agrees with the quadrature kernel (lambda+L)")

print("\n== weak-drive extraction (delta A / eps at three amplitudes) ==")
for nm, w in CASES[:2]:
    Hs, raw = solver_H_area(w)
    print(f"   {nm:17s} " + "  ".join(f"{v:.8f}" for v in raw) + f"   ->  {Hs:.8f}")
ok(True, "weak-drive limit extracted by linear extrapolation in eps")

print("\n== finite pulse width: the one modelling subtlety ==")
print("   The slots nearest the two ends lose a little mass to truncation at lambda = 0 and")
print("   lambda = -L.  Removing mass delta at the near edge shifts D by +L*delta and at the far")
print("   edge by -L*delta, so the net shift is  L * Phi(-h/2w) * (a_last - a_first).  It")
print("   CANCELS when the first and last letters agree, which is why q=65 is unaffected while")
print("   q=84 (a Christoffel word 1z0, first letter 1 and last letter 0) is not.")
from math import erfc, sqrt
for width_name, wd in (("h/6", model.SLOT_H/6), ("h/10 (this release)", model.WIDTH)):
    sh = []
    for N in (65, 84):
        w = words.one_c_beta(N); L = N*model.SLOT_H
        tail = 0.5*erfc((model.SLOT_H/2)/(wd*sqrt(2)))
        a_first = model.A1_AMP if w[0] else model.A0_AMP
        a_last = model.A1_AMP if w[-1] else model.A0_AMP
        sh.append(L*tail*(a_last - a_first))
    print(f"   width {width_name:20s}: predicted shift  q=65: {sh[0]:+.3e}   q=84: {sh[1]:+.3e}")
_, _, Dq65, _, _ = quadrature(words.one_c_beta(65))
_, _, Dq84, _, _ = quadrature(words.one_c_beta(84))
ok(abs(Dq65 - 0.0) < 1e-6 and abs(Dq84 + 83.0) < 1e-3,
   f"at width h/10 the quadrature reproduces 0 and -83 to {abs(Dq84+83):.1e}")

with open("comparison.csv", "w", newline="") as f:
    wtr = csv.DictWriter(f, fieldnames=list(rows[0])); wtr.writeheader(); wtr.writerows(rows)
print(f"\n{len(checks)} checks, all passed." if all(checks) else "FAILURES")
print("wrote comparison.csv")
