"""The schedules, and the exact moment-preserving reorderings."""
import math, random
import numpy as np
import model

def one_c_beta(N):
    """Upper mechanical word 1c_beta(j) = ceil((j+1)b) - ceil(j b), b = log_3 2, j = 0..N-1."""
    from fractions import Fraction
    from decimal import Decimal, getcontext
    getcontext().prec = 120
    b = Decimal(2).ln()/Decimal(3).ln()
    cl = [-((-j*int(b*10**100))//10**100) for j in range(N+1)]
    return [cl[j+1]-cl[j] for j in range(N)]

def mech(p, q):
    w = [0]*q
    for j in range(p):
        w[(j*q)//p] = 1
    return w

def signature(word):
    """(number of ones, sum of the indices carrying a one) -- the two conserved integers."""
    ones = [i for i, s in enumerate(word) if s]
    return len(ones), sum(ones)

def swap_0110(word, k=1):
    """Apply k disjoint local replacements 0110 -> 1001 (count- and index-sum-preserving)."""
    w = list(word); i, done = 0, 0
    while i < len(w)-3 and done < k:
        if w[i:i+4] == [0, 1, 1, 0]:
            w[i:i+4] = [1, 0, 0, 1]; i += 4; done += 1
        else:
            i += 1
    return w, done

def matched_moves(word, rng, tries=400):
    """One random exchange preserving both conserved integers: pick ones at i,k and zeros at
    j,l with i+k = j+l and swap the two pairs."""
    w = list(word)
    ones = [i for i, s in enumerate(w) if s]
    zeros = [i for i, s in enumerate(w) if not s]
    for _ in range(tries):
        i, k = rng.sample(ones, 2)
        s = i + k
        cand = [(j, s-j) for j in zeros if s-j in set(zeros) and s-j != j]
        if not cand:
            continue
        j, l = rng.choice(cand)
        w[i] = w[k] = 0; w[j] = w[l] = 1
        return w
    return w

def maximise_discrepancy(word, rng, steps=4000):
    """Random walk through the matched family, maximising sup|D_n|."""
    best = list(word); bestv = float(np.max(np.abs(model.cumulative_counts(best))))
    cur = list(word)
    for _ in range(steps):
        nxt = matched_moves(cur, rng)
        v = float(np.max(np.abs(model.cumulative_counts(nxt))))
        if v >= bestv - 1e-12:
            cur = nxt
            if v > bestv:
                best, bestv = list(nxt), v
    return best, bestv
