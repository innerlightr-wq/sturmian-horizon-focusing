#!/usr/bin/env python3
"""Step 1: the prediction, from word arithmetic alone.  No differential equation is solved.

SETUP (all conventions explicit).
  Window      lambda in [-L, 0], the point P at lambda = 0, the past at lambda = -L.
  Slots       N equally spaced slots of width h, L = N h, slot n centred at
              lambda_n = -L + (n + 1/2) h,  n = 0 .. N-1.
  Pulses      one identical pulse shape per slot, symmetric about its centre, unit mass;
              amplitude a0 on letter 0 and a1 on letter 1, both >= 0; Delta a = a1 - a0 >= 0.
  Flux        R_kk(lambda) = eps * sum_n a_{s_n} g(lambda - lambda_n).  Units 8 pi G = 1, so
              R_kk = T_kk; eps is the (weak) drive amplitude.
  Moments     M0 = int R_kk dlambda,  M1 = int lambda R_kk dlambda  (both per unit eps).
              Pulses are symmetric, so M0 = sum a_n and M1 = sum a_n lambda_n exactly.
  Terminal    theta(0) = 0: the horizon is instantaneously stationary at P (Jacobson 1995).

THE TWO FIRST-ORDER WEIGHTINGS, normalised to the same units.
  Boost heat   delta Q / kappa  =  - int lambda T_kk dlambda dA          ->  H_heat = -M1
  Area         delta A          =  int (lambda + L) R_kk dlambda dA      ->  H_area = M1 + L M0
The area kernel carries the boundary term L*M0 that Jacobson's local approximation drops.

  DIFFERENCE   H_area - H_heat = 2 M1 + L M0  =: D
  SUM          H_area + H_heat = L M0                                    (exactly)
  CENTROID     with lambda_bar = M1/M0,  D = M0 (2 lambda_bar + L), so D vanishes precisely
               when the energy centroid sits at the window midpoint -L/2, and sign(D) is the
               sign of (lambda_bar + L/2): positive if the energy arrives late (towards P).
  CONTRAST     C = (H_area - H_heat)/(H_area + H_heat) = (2 lambda_bar + L)/L, dimensionless
               and independent of h.

EXACT INTEGER FORM.  Writing a_n = a0 + Delta a * s_n, the uniform part cancels identically
(sum_n lambda_n = -N^2 h/2 gives 2M1 + L M0 = 0 for a constant train), leaving
        D = h * Delta a * [ 2 S - k (N - 1) ],
with k = #{n : s_n = 1} and S = sum of the indices n carrying a one.  D is h*Delta a times an
INTEGER determined by the word alone.

REVERSAL.  Reversing the train sends n -> N-1-n, hence S -> k(N-1) - S and D -> -D; equivalently
lambda -> -L-lambda sends M1 -> -L M0 - M1, so H_heat -> H_area and H_area -> H_heat.  Reversal
EXCHANGES the two weightings.  It preserves M0 (total energy) but changes M1 (boost heat) unless
D = 0.  This is a different comparison from the 1001 <-> 0110 controls, which preserve both
moments and therefore leave both weightings untouched.

THEOREM (parity rule).  Let q_n be the n-th convergent denominator of beta = log_3 2 in the
indexing p_0/q_0 = 0/1, and take N = q_n slots driven by the first q_n letters of the upper
mechanical word 1c_beta.  Then
        D / (h Delta a)  =  0           if n is even   (p_n/q_n < beta),
                         =  -(q_n - 1)  if n is odd    (p_n/q_n > beta).
PROOF.  The Christoffel word w_{p,q} has the form 1 z 0 with z a palindrome of length q-2
carrying p-1 ones (Lopez-Stoll 2009, Definition 10; Lothaire 2002, ch. 2).  Palindromy makes
the one-positions of z symmetric about (q-3)/2, so sum = (p-1)(q-3)/2, and in w the ones sit at
0 and at those positions shifted by one:
        S(w) = (p-1)(q-3)/2 + (p-1) = (p-1)(q-1)/2 ,      k(w) = p ,
        D/(h Delta a) = 2S - k(q-1) = (p-1)(q-1) - p(q-1) = -(q-1).
For ODD n the prefix 1c_beta[0:q_n] IS w_{p_n,q_n}, so this is the answer.  For EVEN n the
two-sided first-mismatch law (De Jesus v3, Lemma 5.2(2)) places the first and only difference
at the LAST position q_n - 1, where w carries 0 and 1c_beta carries 1; so the prefix is 1 z 1,
k = p+1 and S = (p-1)(q-1)/2 + (q-1), giving
        D/(h Delta a) = (p-1)(q-1) + 2(q-1) - (p+1)(q-1) = 0 .                              []

WHAT THE ARITHMETIC DOES AND DOES NOT BUY.  D depends on the word only through (M0, M1), i.e.
through (k, S).  EVERY train with the same total energy and the same centroid has the same D,
Sturmian or not -- verified below with a non-Sturmian control.  What the Sturmian construction
supplies is that D is predictable from the CONVERGENT INDEX ALONE, without building the word.
"""
import csv, math, random
import numpy as np
import model, words

CONV = {1: (1, 1), 2: (1, 2), 3: (2, 3), 4: (5, 8), 5: (12, 19), 6: (41, 65),
        7: (53, 84), 8: (306, 485), 9: (665, 1054)}
A0, A1 = model.A0_AMP, model.A1_AMP
DA = A1 - A0

checks = []
def ok(c, label):
    print(("PASS  " if c else "FAIL  ") + label); checks.append(bool(c)); assert c, label

def k_S(w):
    return sum(w), sum(i for i, s in enumerate(w) if s)

def D_integer(w):
    k, S = k_S(w)
    return 2*S - k*(len(w) - 1)

def weights(w, h=model.SLOT_H):
    """(H_heat, H_area, D, contrast) from the moments, per unit eps."""
    M0, M1 = model.moments(w, h)
    L = len(w)*h
    return -M1, M1 + L*M0, 2*M1 + L*M0, (2*M1 + L*M0)/(L*M0)

def main():
    print("== A. the parity rule at every convergent ==")
    rows = []
    for n, (p, q) in CONV.items():
        w = words.one_c_beta(q)
        chris = words.mech(p, q)
        k, S = k_S(w)
        Dint = D_integer(w)
        pred = 0 if n % 2 == 0 else -(q - 1)
        hh, ha, D, C = weights(w)
        ok(Dint == pred, f"A n={n}, q={q}: D/(h*Delta a) = {Dint} = predicted {pred}")
        ok((w == chris) == (n % 2 == 1),
           f"A n={n}: prefix {'IS' if n%2 else 'is NOT'} the Christoffel word w_({p},{q})")
        if n % 2 == 0:
            ok(w[:q-1] == chris[:q-1] and w[q-1] == 1 and chris[q-1] == 0,
               f"A n={n}: the only difference is the last letter (1 against 0), as Lemma 5.2(2) says")
        ok(abs(D - model.SLOT_H*DA*Dint) < 1e-9, f"A n={n}: 2M1 + L M0 = h*Delta a*[2S - k(N-1)]")
        rows.append(dict(n=n, parity="odd" if n % 2 else "even", p=p, q=q, k=k, S=S,
                         D_int=Dint, H_heat=hh, H_area=ha, D=D, contrast=C,
                         prefix_is_christoffel=(w == chris)))
    print("\n    n  par   q     p    k      S     D/(h*da)   H_heat     H_area        D      contrast")
    for r in rows:
        print(f"   {r['n']:2d} {r['parity']:5s}{r['q']:5d} {r['p']:5d} {r['k']:4d} {r['S']:7d} "
              f"{r['D_int']:9d} {r['H_heat']:10.1f} {r['H_area']:10.1f} {r['D']:8.1f} {r['contrast']:+.6f}")

    print("\n== B. reversal exchanges the two weightings ==")
    for q in (65, 84):
        w = words.one_c_beta(q); r = w[::-1]
        hh, ha, D, _ = weights(w); hh2, ha2, D2, _ = weights(r)
        ok(abs(hh2 - ha) < 1e-9 and abs(ha2 - hh) < 1e-9,
           f"B q={q}: reversal sends (H_heat, H_area) = ({hh:.1f}, {ha:.1f}) to ({hh2:.1f}, {ha2:.1f})")
        ok(abs(D2 + D) < 1e-9, f"B q={q}: D(reversed) = {D2:+.1f} = -D = {-D:+.1f}")
        ok(abs(model.moments(w)[0] - model.moments(r)[0]) < 1e-12,
           f"B q={q}: reversal preserves the total energy M0")
        if q == 84:
            ok(abs(model.moments(w)[1] - model.moments(r)[1]) > 1,
               "B q=84: reversal CHANGES the boost heat M1 (unlike the 1001<->0110 controls)")

    print("\n== C. every train with the same energy and centroid has the same D ==")
    rng = random.Random(20261128)
    w84 = words.one_c_beta(84)
    alt = w84
    for _ in range(60):
        alt = words.matched_moves(alt, rng)
    ok(alt != w84, "C the control word is not the Sturmian one")
    ok(k_S(alt) == k_S(w84), f"C the control has the same (k, S) = {k_S(alt)}")
    ok(D_integer(alt) == D_integer(w84), f"C and therefore the same D/(h*da) = {D_integer(alt)}")
    hhA, haA, DA_, CA = weights(alt); hhS, haS, DS, CS = weights(w84)
    ok(abs(DA_ - DS) < 1e-9 and abs(CA - CS) < 1e-12,
       f"C identical weightings: D = {DA_:.1f}, contrast = {CA:+.6f}")
    print("      Sturmian  :", "".join(map(str, w84[:48])), "...")
    print("      control   :", "".join(map(str, alt[:48])), "...")

    print("\n== D. scaling of the contrast ==")
    print("   C = (H_area - H_heat)/(H_area + H_heat) = (2*lambda_bar + L)/L, independent of h.")
    print("   At N = q_n with n ODD, C = -(q-1) * Delta a / (q * M0), M0 = q*a0 + p*Delta a, so")
    print("   |C| ~ 1/(q (a0 + beta*Delta a)) -> 0 like 1/q.  The RAW integer grows like q while the")
    print("   FRACTIONAL effect shrinks like 1/q.")
    beta = math.log(2)/math.log(3)
    for n, (p, q) in CONV.items():
        if n % 2 == 0:
            continue
        M0 = q*A0 + p*DA
        C = -(q-1)*DA/(q*M0)
        w = words.one_c_beta(q)
        ok(abs(C - weights(w)[3]) < 1e-12, f"D n={n}: closed form contrast {C:+.8f} matches")
        print(f"      q={q:5d}:  raw D/(h da) = {-(q-1):7d},  contrast = {C:+.8f},  "
              f"q*|C| = {q*abs(C):.6f}  (-> 1/(1+beta) = {1/(1+beta):.6f})")

    print("\n== E. two different limits, both sending the contrast to zero ==")
    print("   (i) WEAK DRIVE AT FIXED WINDOW: eps -> 0 with N, h, L fixed.  The first-order terms")
    print("       dominate, D is a FIXED number and C a FIXED fraction; the two kernels genuinely")
    print("       differ.  At q = 84 the contrast is -0.0072125, whatever eps is.")
    print("   (ii) JACOBSON'S LOCAL LIMIT: L -> 0 around P with a fixed smooth profile R(lambda).")
    print("       Then M0 = R(0)L + O(L^2), M1 = -R(0)L^2/2 + O(L^3), so D = O(L^3) while")
    print("       H_area + H_heat = R(0)L^2 + O(L^3): the contrast vanishes LINEARLY in L.")
    for L in (1.0, 0.5, 0.25, 0.125, 0.0625):
        g = np.linspace(-L, 0.0, 200001)
        R = 1.0 + 0.7*g + 0.3*g**2                      # a fixed smooth profile
        M0 = np.trapezoid(R, g); M1 = np.trapezoid(g*R, g)
        C = (2*M1 + L*M0)/(L*M0)
        print(f"      L = {L:7.4f}:  contrast = {C:+.8f},  C/L = {C/L:+.6f}")
    print("       Expanding R(lambda) = R(0) + R'(0) lambda + ... gives, exactly,")
    print("           D = R'(0) L^3/6 + O(L^4),   H_area + H_heat = R(0) L^2 + O(L^3),")
    print("           C = [R'(0)/(6 R(0))] L + O(L^2).")
    print("       So the contrast is controlled by the GRADIENT of the stress profile -- precisely")
    print("       what Jacobson's 'sufficiently small lambda' assumption sets aside.")
    LIM = 0.7/6.0
    for L in (0.25, 0.125, 0.0625, 0.03125):
        g = np.linspace(-L, 0.0, 200001); R = 1.0 + 0.7*g + 0.3*g**2
        M0 = np.trapezoid(R, g); M1 = np.trapezoid(g*R, g)
        r = (2*M1 + L*M0)/(L*M0)/L
        ok(abs(r - LIM) < 0.9*L, f"E L={L:7.5f}: C/L = {r:.6f} -> R'(0)/(6R(0)) = {LIM:.6f} "
                                 f"(error {abs(r-LIM):.2e}, O(L) as predicted)")

    with open("predictions.csv", "w", newline="") as f:
        wtr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wtr.writeheader(); wtr.writerows(rows)
    print(f"\n{len(checks)} checks, all passed." if all(checks) else "FAILURES")
    print("wrote predictions.csv")


if __name__ == "__main__":
    main()
