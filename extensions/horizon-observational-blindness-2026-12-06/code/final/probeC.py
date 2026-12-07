"""Correction C: what IS the leading coefficient at each reconstruction step?

The original observation sits at x = 0, a HALF-gap h/2 before the first pulse, so its
top Volterra moment is J_n = (h/2) * h^(n-1) * prod a_i = (h^n/2) prod a_i.

After peeling, step i evaluates psi AT the location of pulse i.  The pulse sitting at
that very point has zero lever arm, so it contributes nothing at top order: only the
n-i pulses STRICTLY to the right matter, and they sit at distances h, 2h, ..., (n-i)h.
Hence the predicted leading coefficient is

    [eps^(n-i)] psi(x_i) = (-1/2)^(n-i) * h^(n-i) * prod_{m > i} a_m ,

with NO factor of 1/2.  Tested below.
"""
from fractions import Fraction as Fr
from itertools import product
from exact import *
V = Verdict()
R = Ring(("eps",)); E = R.var("eps")
psi  = lambda w,h=1: psi0(R,[R.const(x) for x in w],E,h=h)
dpsi = lambda w,h=1: dpsi0(R,[R.const(x) for x in w],E,h=h)

bad_orig = 0; bad_step = 0; n_ = 0; steps = 0
for hh in (Fr(1), Fr(3,2), Fr(1,2)):
    for n in range(1, 7):
        for w in product((1,2,3), repeat=n):
            P_, D_ = psi(w,hh), dpsi(w,hh)
            n_ += 1
            # original observation: (h^n / 2) prod a_i  up to (-1/2)^n
            pr = Fr(1)
            for t in w: pr *= Fr(t)
            if P_.coeff(eps=n).rational() != Fr((-1)**n, 2**n) * (hh**n/2) * pr:
                bad_orig += 1
            for i in range(n):
                gap = hh/2 if i == 0 else hh
                P_ = P_ + R.const(gap)*D_
                k = n - 1 - i                       # pulses strictly to the right
                prr = Fr(1)
                for t in w[i+1:]: prr *= Fr(t)
                want = Fr((-1)**k, 2**k) * (hh**k) * prr
                steps += 1
                if P_.deg("eps") != k or P_.coeff(eps=k).rational() != want:
                    bad_step += 1
                a_i = 2*D_.coeff(eps=n-i).rational()/P_.coeff(eps=k).rational()
                if a_i != Fr(w[i]): bad_step += 1
                D_ = D_ - R.const(Fr(a_i,2))*E*P_
V.check("C(orig)  the ORIGINAL observation has top coefficient (-1/2)^n (h^n/2) prod a_i, "
        "the factor 1/2 coming from the initial HALF-gap h/2", bad_orig == 0,
        f"{n_} words, h = 1, 3/2, 1/2")
V.check("C(step)  at reconstruction step i the leading coefficient is "
        "(-1/2)^(n-i) h^(n-i) prod_{m>i} a_m -- NO factor of 1/2, because the pulse at "
        "that point has zero lever arm and the remaining gaps are FULL gaps h. It is "
        "nonzero by strict positivity, so no denominator vanishes",
        bad_step == 0, f"{steps} peel steps checked, and each recovered mass is correct")
ok = V.report("C  the corrected leading-coefficient argument")
raise SystemExit(0 if ok else 1)
