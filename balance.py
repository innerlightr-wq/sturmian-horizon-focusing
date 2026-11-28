#!/usr/bin/env python3
"""Exact balance-contrast bound, and the schedules that attain it.

QUESTION.  If the delivered energy must stay within B pulses of an even schedule at every
step, how large a forward-reverse focusing signal can a train produce, and which schedule
achieves it?

SETUP.  N slots, k high pulses, gcd(k, N) = 1, rho = k/N.  C_n is the number of high pulses
among the first n slots, C_0 = 0, C_N = k, increments C_{n+1} - C_n in {0, 1}.  The two-sided
prefix budget is

        |C_n - n rho| <= B      for every 0 <= n <= N.                                  (BUD)

Feasibility is decided in exact integers: with B = u/v, (BUD) reads v|C_n N - n k| <= u N.

CONTRAST.  In the repository's convention Delta = H_forward - H_reverse with
H = int (lambda + L) R_kk dlambda = h sum_n a_n (n + 1/2), amplitudes a0 on a low letter and
a1 on a high letter, Delta a = a1 - a0.  Delta is measured in units of h*Delta a throughout,
and in those units it is an integer.

THEOREM.  For coprime 0 < k < N and every feasible B < 1,
    (i)   B_min = floor(N/2)/N;
    (ii)  max |Delta|/(h Delta a) = 2 floor(N B) - (N - 1);
    (iii) C_n = floor(n rho + B) is the most front-loaded admissible schedule, it is admissible,
          its increments are the rational mechanical word of slope rho and phase B, and it
          uniquely MINIMISES signed Delta; its reversal uniquely MAXIMISES signed Delta.
          When the maximum in (ii) is positive the two are the two optimisers of |Delta|.
          When it is zero -- N odd and (N-1)/(2N) <= B < (N+1)/(2N) -- there is EXACTLY ONE
          admissible schedule: N|C_n - n rho| <= NB < (N+1)/2 forces every prefix count to its
          unique nearest integer, and the admissible set does not move inside the interval
          because N|C_n - n rho| is an integer.  Reversal preserves feasibility, so that sole
          word is its own reversal and has Delta = 0, and it uniquely optimises both signed
          objectives and |Delta|.

PROOF.
  Contrast identity.  H = h sum_{n=0}^{N-1} a_n (n + 1/2) weights a pulse by how late it falls,
  and reversal sends n -> N-1-n.  Writing a_n = a0 + Delta a s_n and summing by parts,
        Delta / (h Delta a) = -2 sum_{n=1}^{N} (C_n - n rho) .                            (ID)
  Every unit of prefix surplus is one high pulse delivered one slot early: it costs the forward
  train one unit of late-weighting and makes the reversal one unit later, hence the factor 2.
  So maximising |Delta| is maximising |sum_n D_n| with D_n = C_n - n rho.

  (i)  C_n is an integer, so |C_n - n rho| >= dist(n rho, Z).  Since gcd(k,N) = 1, kn mod N
  runs over {0,...,N-1}, so max_n dist(n rho, Z) = floor(N/2)/N.  Nearest-integer rounding
  C_n = round(n rho) has increments in {0,1} (because 0 < rho < 1), ends at C_N = k, and
  attains that value; hence B_min = floor(N/2)/N.

  (ii)+(iii)  Sum_n D_n is maximised by maximising every C_n, and the pointwise-largest integer
  meeting the upper half of (BUD) is C_n = floor(n rho + B).
  ADMISSIBILITY.  Let B < 1 be feasible and let C^0 be ANY admissible schedule.  Since C^0_n is
  an integer bounded above by n rho + B,
        n rho - B  <=  C^0_n  <=  floor(n rho + B)  <=  n rho + B ,                       (FEAS)
  so floor(n rho + B) satisfies BOTH budget inequalities: the upper one by the floor, the lower
  one because it dominates C^0_n, which already satisfies it.  (An earlier draft argued the
  lower bound from 2B >= 1.  That is sound only for B >= 1/2 and misses the feasible odd-N
  budgets below 1/2, so it is replaced by (FEAS), which assumes nothing beyond the existence of
  one admissible schedule.)  Endpoints: C_0 = floor(B) = 0 and C_N = floor(k + B) = k, both
  because 0 <= B < 1.  Increments: 0 < rho < 1 makes floor((n+1) rho + B) - floor(n rho + B)
  lie in {0, 1}, so the increments form a binary word, and the caps C_n <= min(n, k) never bind
  for B < 1.
  UNIQUENESS.  (FEAS) says every admissible schedule is pointwise <= this one.  A different
  admissible schedule must therefore be STRICTLY smaller at some prefix, and it cannot
  compensate by being larger at any other, so its sum_n C_n is strictly smaller, its sum_n D_n
  is strictly smaller, and by (ID) its signed Delta is strictly larger.  Hence
  C_n = floor(n rho + B) is the UNIQUE minimiser of signed Delta; reversal negates (ID), so its
  reversal is the unique maximiser.
  VALUE.  Writing r_n = kn mod N, floor(n rho + B) = floor(n rho) + [r_n >= N - floor(NB)], and
  that indicator fires exactly floor(NB) times as n runs over 1..N.  With
  sum_n (floor(n rho) - n rho) = -(N-1)/2 this gives sum_n D_n = floor(NB) - (N-1)/2 and, by
  (ID), Delta = -(2 floor(NB) - (N-1)), its reversal +(2 floor(NB) - (N-1)).                []

RANGE.  The argument needs B < 1 twice: for C_N = k and for the caps.  Outside that range the
formula is only an upper bound, and the script reports the dynamic program instead.

MECHANICAL WORDS.  The increments of floor(n rho + B) are the RATIONAL mechanical word of
slope rho = k/N with phase B -- a periodic word, one per phase.  That family is not the same
object as the prefix of the IRRATIONAL word 1c_beta, beta = log_3 2, used in the original
horizon experiment: the two coincide at N = 84, where 1c_beta[0:84] is the Christoffel word
w_{53,84} = the phase-83/84 member, and they differ at N = 65, where 1c_beta[0:65] carries 42
ones rather than the 41 of w_{41,65}.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import gcd, floor

import model                                   # the repository's own pulse model
import words                                   # the repository's own word constructions

checks = []
def ok(c, label):
    print(("PASS  " if c else "FAIL  ") + label); checks.append(bool(c)); assert c, label


# --------------------------------------------------------------------- exact integer tools
def admissible(C, n, N, k, B):
    """Exact test of |C - n k/N| <= B for B = u/v, in integers only."""
    return B.denominator*abs(C*N - n*k) <= B.numerator*N


def word_prefix_counts(w):
    C, out = 0, [0]
    for s in w:
        C += s; out.append(C)
    return out


def signed_delta(w, N=None, k=None):
    """Delta/(h*Delta a) from the identity, in exact arithmetic."""
    N = len(w) if N is None else N
    k = sum(w) if k is None else k
    C = word_prefix_counts(w)
    S = sum(F(C[n]) - F(n*k, N) for n in range(1, N+1))
    return -2*S


def dp_signed_extrema(N, k, B):
    """INDEPENDENT integer dynamic program.  No closed form is used anywhere inside.

    States (n, C_n) with C_{n+1} - C_n in {0,1}, the budget tested exactly, and the running
    objective sum_{n=1}^{N} C_n.  Returns (Delta_min, word_min, Delta_max, word_max) with
    Delta_min attained by the front-loaded extreme (largest sum) by the identity (ID).
    """
    def solve(maximise):
        layer = {0: (0, None)}
        back = [dict() for _ in range(N+1)]
        back[0][0] = None
        for n in range(N):
            nxt = {}
            for C, (val, _) in layer.items():
                for step in (0, 1):
                    C2 = C + step
                    if C2 > k or (k - C2) > (N - n - 1):
                        continue
                    if not admissible(C2, n+1, N, k, B):
                        continue
                    v2 = val + C2
                    cur = nxt.get(C2)
                    if cur is None or (v2 > cur[0] if maximise else v2 < cur[0]):
                        nxt[C2] = (v2, C)
            layer = nxt
            for C2, (_, prev) in layer.items():
                back[n+1][C2] = prev
        if k not in layer:
            return None, None
        seq, C = [k], k
        for n in range(N, 0, -1):
            C = back[n][C]; seq.append(C)
        seq.reverse()
        return layer[k][0], [seq[i+1]-seq[i] for i in range(N)]

    tot_hi, w_hi = solve(True)                   # largest sum C_n  ->  most negative Delta
    tot_lo, w_lo = solve(False)
    if tot_hi is None:
        return None
    d_min = -2*(F(tot_hi) - F(k*(N+1), 2))
    d_max = -2*(F(tot_lo) - F(k*(N+1), 2))
    return d_min, w_hi, d_max, w_lo


def front_loaded(N, k, B):
    """C_n = floor(n rho + B); returned as the binary word of increments."""
    C = [int((F(n*k, N) + B).__floor__()) for n in range(N+1)]
    return [C[i+1]-C[i] for i in range(N)]


def mechanical_phase(N, k, B):
    """Rational mechanical word of slope k/N and phase B: s_n = floor((n+1)rho+B)-floor(n rho+B)."""
    f = lambda n: (F(n*k, N) + B).__floor__()
    return [int(f(n+1) - f(n)) for n in range(N)]


def count_admissible(N, k, B, cap=None):
    """Number of admissible schedules, counted by layered DP (no words materialised)."""
    layer = {0: 1}
    for n in range(N):
        nxt = {}
        for C, cnt in layer.items():
            for step in (0, 1):
                C2 = C + step
                if C2 > k or (k - C2) > (N - n - 1):
                    continue
                if not admissible(C2, n+1, N, k, B):
                    continue
                nxt[C2] = nxt.get(C2, 0) + cnt
                if cap is not None and nxt[C2] > cap:
                    nxt[C2] = cap + 1
        layer = nxt
    return layer.get(k, 0)


def closed_form(N, B):
    return 2*int(B*N) - (N - 1)


def B_min(N):
    return F(N//2, N)


# --------------------------------------------------------------------- 1. the theorem
N, K = 84, 53
RHO = F(K, N)
PUBLISHED = words.one_c_beta(N)

def main():
    print("== 1. the theorem, at k = 53, N = 84 ==")
    ok(gcd(K, N) == 1, "1 gcd(53, 84) = 1")
    ok(B_min(N) == F(1, 2), f"1 B_min = floor(N/2)/N = {B_min(N)}")
    rounded = [round(n*K/N + 1e-12) for n in range(N+1)]
    ok(all(rounded[n+1]-rounded[n] in (0, 1) for n in range(N)) and rounded[N] == K,
       "1 nearest-integer rounding is a legal schedule")
    ok(max(abs(F(rounded[n]) - n*RHO) for n in range(N+1)) == B_min(N),
       "1 and attains B_min exactly, so the bound is tight")
    ok(42*RHO == F(53, 2), "1 the bound is forced at n = N/2, where n*rho = 53/2 is a half-integer")

    print("\n   the repository's H, and the contrast identity")
    Hf = model.moments(PUBLISHED)[1] + N*model.SLOT_H*model.moments(PUBLISHED)[0]
    Hr = model.moments(PUBLISHED[::-1])[1] + N*model.SLOT_H*model.moments(PUBLISHED[::-1])[0]
    ok((Hf, Hr) == (5712.5, 5795.5), f"1 H_forward = {Hf}, H_reverse = {Hr}, as published")
    ok(F(Hf - Hr) == signed_delta(PUBLISHED),
       f"1 Delta = H_fwd - H_rev = {Hf-Hr:+.0f} = -2 sum_n (C_n - n rho), sign NEGATIVE")

    # --------------------------------------------------------------------- 2. the DP
    print("\n== 2. independent dynamic program: all 44 effective levels, 42/84 .. 85/84 ==")
    rows, headline = [], {}
    for t in range(N//2, 86):                        # B = t/84, t = 42 .. 85  ->  44 levels
        B = F(t, N)
        res = dp_signed_extrema(N, K, B)
        ok(res is not None, f"2 B = {t}/84 is feasible")
        d_min, w_min, d_max, w_max = res
        cf = closed_form(N, B)
        proved = B < 1
        ok(w_max == w_min[::-1], f"2 B = {t:2d}/84: the two witnesses are reversals of each other")
        if proved:
            ok(int(d_min) == -cf and int(d_max) == +cf,
               f"2 B = {t:2d}/84: DP signed extrema {int(d_min):+5d}, {int(d_max):+5d} = -+({cf})")
            fl = front_loaded(N, K, B)
            ok(w_min == fl, f"2 B = {t:2d}/84: the DP witness IS floor(n rho + B)")
            ok(fl == mechanical_phase(N, K, B),
               f"2 B = {t:2d}/84: its increments are the rational mechanical word of phase B")
        else:
            ok(int(d_max) <= cf,
               f"2 B = {t:2d}/84 (beyond the proved range): DP {int(d_max):+5d} <= formula {cf}")
        rows.append(dict(k=K, N=N, B=f"{t}/84", B_float=float(B), floor_NB=t,
                         delta_min=int(d_min), delta_max=int(d_max), closed_form=cf,
                         within_proved_range=proved,
                         witness_is_published=(w_min == PUBLISHED)))
        if t in (42, 63, 83):
            headline[t] = (int(d_min), int(d_max), cf)
    ok(len(rows) == 44 and len({r["B"] for r in rows}) == 44,
       "2 the table carries exactly one row per (k, N, B) over all 44 levels")
    ok(all(rows[i]["B_float"] < rows[i+1]["B_float"] for i in range(len(rows)-1)),
       "2 and the rows are sorted by increasing budget")
    print("\n   representative levels")
    for t, (dmn, dmx, cf) in headline.items():
        print(f"      B = {t}/84 = {F(t,84)}   signed extrema {dmn:+d}, {dmx:+d}   "
              f"formula {cf}")
    ok(headline[42][:2] == (-1, +1), "2 B = 1/2 gives signed extrema -1, +1")
    ok(headline[63][:2] == (-43, +43), "2 B = 3/4 gives signed extrema -43, +43")
    ok(headline[83][:2] == (-83, +83), "2 B = 83/84 gives signed extrema -83, +83")

    print("\n== 2b. the boundary, OUTSIDE the proved range B < 1 ==")
    for t in (82, 83, 84, 85):
        B = F(t, N)
        d_min, w_min, d_max, w_max = dp_signed_extrema(N, K, B)
        feas_pub = all(admissible(c, n, N, K, B) for n, c in enumerate(word_prefix_counts(PUBLISHED)))
        pub_opt = feas_pub and signed_delta(PUBLISHED) == d_min
        inrange = B < 1
        print(f"      B = {t:2d}/84 = {float(B):.4f}  DP {int(d_min):+5d}/{int(d_max):+5d}   "
              f"formula {closed_form(N,B):+5d}   proved range: {str(inrange):5s}   "
              f"published feasible {str(feas_pub):5s}  published optimal {pub_opt}")
    ok(not all(admissible(c, n, N, K, F(82, 84))
               for n, c in enumerate(word_prefix_counts(PUBLISHED))),
       "2b the published 84-slot word is NOT feasible at B = 82/84")
    ok(all(admissible(c, n, N, K, F(83, 84)) for n, c in enumerate(word_prefix_counts(PUBLISHED))),
       "2b it first becomes feasible at B = 83/84")
    for t in (83, 84):
        d_min, _, _, _ = dp_signed_extrema(N, K, F(t, N))
        ok(signed_delta(PUBLISHED) == d_min,
           f"2b and attains the signed minimum {int(d_min)} at B = {t}/84")
    ok(int(dp_signed_extrema(N, K, F(84, N))[0]) == -83,
       "2b at B = 1 the maximum absolute contrast is still 83, where the formula would say 85")
    ok(int(dp_signed_extrema(N, K, F(85, N))[0]) == -85,
       "2b at B = 85/84 it becomes 85, and the published word is no longer optimal")
    print("      So the published word is optimal exactly on [83/84, 85/84), which straddles the")
    print("      boundary B = 1 of the proved formula; the rows at 84/84 and 85/84 are NUMERICAL")
    print("      results of the dynamic program, not consequences of the theorem.  This section")
    print("      re-checks the two boundary levels explicitly and appends no table rows: every")
    print("      level already has exactly one row from section 2.")

    # --------------------------------------------------------------------- 3. uniqueness
    print("\n== 3. uniqueness, including the degenerate case ==")
    B = F(83, 84)
    d_min, w_min, d_max, w_max = dp_signed_extrema(N, K, B)
    ok(w_min == PUBLISHED, "3 at B = 83/84 the unique signed minimiser is the published word")
    ok(w_max == PUBLISHED[::-1], "3 and the unique signed maximiser is its reversal")
    ok(abs(int(d_min)) > 0, "3 the maximum absolute contrast is positive, so both optimise |Delta|")
    print("\n   odd N: on [(N-1)/2N, (N+1)/2N) EXACTLY ONE schedule is admissible")
    for (kk, nn) in ((3, 7), (2, 5), (41, 65), (12, 19)):
        lo, hi = F(nn-1, 2*nn), F(nn+1, 2*nn)
        probes = [lo] + ([F(1, 2)] if lo < F(1, 2) < hi else [])
        for Bq in probes:
            r = dp_signed_extrema(nn, kk, Bq)
            ok(int(r[0]) == 0 and int(r[2]) == 0,
               f"3 (k,N)=({kk},{nn}) at B={Bq}: signed extrema are both 0")
            ok(r[1] == r[3] and r[1] == r[1][::-1],
               f"3 (k,N)=({kk},{nn}) at B={Bq}: both witnesses are the SAME word, and it is its "
               f"own reversal")
            ok(count_admissible(nn, kk, Bq, cap=4) == 1,
               f"3 (k,N)=({kk},{nn}) at B={Bq}: exactly one admissible schedule exists")
        rhi = dp_signed_extrema(nn, kk, hi)
        ok(int(rhi[2]) > 0,
           f"3 (k,N)=({kk},{nn}) at the OPEN upper endpoint B={hi} the contrast opens to "
           f"{int(rhi[2])}, so the interval is half-open")
        wd = "".join(map(str, dp_signed_extrema(nn, kk, lo)[1]))
        print(f"      (k,N) = ({kk:2d},{nn:3d}):  sole word on [{str(lo):7s}, {str(hi):7s}) = "
              f"{wd[:22]}{'...' if nn > 22 else '':3s}  at B = {hi} extrema open to "
              f"{int(rhi[0]):+d}, {int(rhi[2]):+d}")
    print("      So the degenerate case is not 'every schedule ties' -- there is nothing to tie")
    print("      with.  The single admissible word uniquely optimises both signed objectives")
    print("      and |Delta|.")

    print("\n== 3b. independent exhaustive check, k = 3, N = 7 ==")
    allw = []
    for pos in combinations(range(7), 3):
        w = [0]*7
        for p in pos:
            w[p] = 1
        allw.append(w)
    ok(len(allw) == 35, "3b enumerated all 35 words with three high pulses in seven slots")
    for Bq in (F(3, 7), F(1, 2), F(4, 7)):
        adm = [w for w in allw
               if all(admissible(c, n, 7, 3, Bq) for n, c in enumerate(word_prefix_counts(w)))]
        ds = sorted(int(signed_delta(w, 7, 3)) for w in adm)
        r = dp_signed_extrema(7, 3, Bq)
        if Bq < F(4, 7):
            ok(len(adm) == 1 and adm[0] == [0, 1, 0, 1, 0, 1, 0],
               f"3b B = {Bq}: the only admissible word is 0101010")
            ok(ds == [0] and adm[0] == adm[0][::-1],
               f"3b B = {Bq}: its signed contrast is 0 and it is its own reversal")
        else:
            ok((ds[0], ds[-1]) == (-2, +2),
               f"3b B = {Bq}: at the open upper endpoint the signed extrema become -2 and +2")
        ok((ds[0], ds[-1]) == (int(r[0]), int(r[2])),
           f"3b B = {Bq}: brute force over 35 words agrees with the dynamic program")
        print(f"      B = {str(Bq):4s}: {len(adm):2d} of 35 admissible, signed extrema "
              f"{ds[0]:+d}, {ds[-1]:+d}")

    # --------------------------------------------------------------------- 4. general (k, N)
    print("\n== 4. the general statement, odd and even N ==")
    for (kk, nn) in ((12, 19), (41, 65), (5, 8), (3, 7), (2, 5), (7, 12), (9, 16)):
        if gcd(kk, nn) != 1:
            continue
        Bm = B_min(nn)
        r0 = dp_signed_extrema(nn, kk, Bm)
        r1 = dp_signed_extrema(nn, kk, F(nn-1, nn))
        ok(int(r0[2]) == max(0, closed_form(nn, Bm)),
           f"4 (k,N)=({kk},{nn}): at B_min = {Bm} the maximum is {int(r0[2])}")
        ok(int(r1[2]) == nn-1, f"4 (k,N)=({kk},{nn}): at B = (N-1)/N the maximum is N-1 = {nn-1}")
        ok(r1[1] == front_loaded(nn, kk, F(nn-1, nn)),
           f"4 (k,N)=({kk},{nn}): the witness is floor(n rho + B)")
        print(f"      (k,N) = ({kk:2d},{nn:3d})  N {'even' if nn%2==0 else 'odd '}  "
              f"B_min = {str(Bm):7s}  max|Delta| at B_min = {int(r0[2]):2d}   at (N-1)/N = {int(r1[2]):3d}")
    print("      N even -> B_min = 1/2 and the maximum there is 1; N odd -> B_min = (N-1)/(2N)")
    print("      and the maximum there is 0.")

    # --------------------------------------------------------------------- 5. the two families
    print("\n== 5. rational mechanical words versus the irrational prefix ==")
    ok(front_loaded(84, 53, F(83, 84)) == words.mech(53, 84) == PUBLISHED,
       "5 at N = 84 the phase-83/84 rational word, the Christoffel word w_{53,84} and the")
    ok(True, "   prefix 1c_beta[0:84] of the irrational word all coincide")
    p65 = words.one_c_beta(65)
    ok(sum(p65) == 42 and sum(words.mech(41, 65)) == 41 and p65 != words.mech(41, 65),
       "5 at N = 65 they do NOT: 1c_beta[0:65] carries 42 ones against the 41 of w_{41,65}")
    print("      The theorem is about the rational family, one word per phase B.  The original")
    print("      horizon experiment used prefixes of the irrational word 1c_beta; the two agree")
    print("      at odd convergent index and part company at even index.")

    with open("balance_table.csv", "w", newline="") as f:
        wtr = csv.DictWriter(f, fieldnames=list(rows[0])); wtr.writeheader(); wtr.writerows(rows)
    print(f"\n{len(checks)} checks, all passed." if all(checks) else "FAILURES")
    print("wrote balance_table.csv")


if __name__ == "__main__":
    main()
