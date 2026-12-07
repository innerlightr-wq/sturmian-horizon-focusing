from fractions import Fraction as Fr
from itertools import product
from exact import *

# GENERAL CRITERION.  Split w = p.s, and let v = s.p be the cyclic shift.
# MM(w) = Q P and MM(v) = P Q with P = MM(p), Q = MM(s).  Then
#     (QP)_22 = q3 p2 + q4 p4 ,   (PQ)_22 = p3 q2 + p4 q4 ,
# so   psi_w(0) = psi_v(0)  <=>  P_12 Q_21 = P_21 Q_12 .
# The palindromic half-shift is the case Q = S P^{-1} S, where q2 = p2 and q3 = p3.
R = Ring(("eps",)); eps = R.var("eps")
Rs = Ring(("eps","a","b")); epss, A_, B_ = Rs.var("eps"), Rs.var("a"), Rs.var("b")
amps = lambda RR, w: [RR.const(x) for x in w]
sym  = lambda w: [A_ if x == 1 else B_ for x in w]

def split(RR, w, k, ee):
    P = MM(RR, w[:k], ee); Q = MM(RR, w[k:], ee); return P, Q

print("CRITERION CHECK on the four 'unexplained' agreements")
cases = [((1,2,1,2,2,1),4), ((1,2,2,1,2,1),2), ((2,1,1,2,1,2),2), ((2,1,2,1,1,2),4)]
allsym = True
for w,k in cases:
    P,Q = split(R, amps(R,w), k, eps)
    crit = (P.b*Q.c == P.c*Q.b)
    Ps,Qs = split(Rs, sym(w), k, epss)
    crits = (Ps.b*Qs.c == Ps.c*Qs.b)
    v = tuple(w[k:])+tuple(w[:k])
    eqs = psi0(Rs, sym(w), epss) == psi0(Rs, sym(v), epss)
    allsym &= eqs
    print(f"   w={w} k={k} -> v={v}:  criterion P12*Q21 == P21*Q12 : {crit};  "
          f"SYMBOLIC in (a,b): criterion {crits}, psi0 equal {eqs}")
print(f"   => the four extras survive symbolically: {allsym}")

print()
print("ARE THEY A KNOWN FAMILY?  structure of the four extras")
for w,k in cases[:2]:
    v = tuple(w[k:])+tuple(w[:k])
    print(f"   w={w}  v={v}")
    print(f"      rev(w)={tuple(reversed(w))}   rev(v)={tuple(reversed(v))}")
    print(f"      v == rev(w)? {list(v)==list(reversed(w))}    "
          f"v is a cyclic shift of rev(w)? "
          f"{any(tuple(list(reversed(w))[j:]+list(reversed(w))[:j])==v for j in range(len(w)))}")
    p, s = w[:k], w[k:]
    print(f"      prefix={p} suffix={s}:  rev(prefix)={tuple(reversed(p))}, "
          f"prefix palindromic={list(p)==list(p)[::-1]}, suffix palindromic={list(s)==list(s)[::-1]}")

print()
print("EXHAUSTIVE SYMBOLIC CENSUS: which conjugate pairs are degenerate for ALL (a,b)?")
tot=0; deg=0; halfpal=0; other=[]
for n in range(2,9):
    seen=set()
    for w in product((1,2), repeat=n):
        for k in range(1,n):
            v = tuple(w[k:])+tuple(w[:k])
            if list(v)==list(w): continue
            key = (min(w,v), max(w,v))
            if key in seen: continue
            seen.add(key); tot += 1
            if psi0(Rs, sym(w), epss) == psi0(Rs, sym(v), epss):
                deg += 1
                wp=list(w)==list(w)[::-1]; vp=list(v)==list(v)[::-1]
                if wp and vp: halfpal += 1
                else: other.append((n,k,w,v))
print(f"   {deg} degenerate conjugate pairs out of {tot} (n = 2..8, binary alphabet, SYMBOLIC)")
print(f"   of which both-palindromic (the theorem): {halfpal};  other: {len(other)}")
for n,k,w,v in other[:12]: print(f"      other: n={n} w={w} v={v}")
