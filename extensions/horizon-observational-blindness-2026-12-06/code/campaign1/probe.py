from fractions import Fraction as Fr
from itertools import product
from exact import *
R = Ring(("eps",)); eps = R.var("eps")
amps = lambda w: [R.const(x) for x in w]

# (1) ODD-LENGTH ANALOGUE  w_A = U c U^rev  vs  w_B = U^rev c U : both palindromes. Equal?
print("ODD-LENGTH ANALOGUE  U c U^rev  vs  U^rev c U  (both palindromic):")
tot = eq = 0
for m in (1,2,3):
    for U in product((1,2,3), repeat=m):
        for c in (1,2,3):
            wA = list(U)+[c]+list(reversed(U)); wB = list(reversed(U))+[c]+list(U)
            if wA == wB: continue
            tot += 1
            if psi0(R, amps(wA), eps) == psi0(R, amps(wB), eps): eq += 1
print(f"   {eq} of {tot} distinct pairs agree  ->  the odd-length analogue is {'TRUE' if eq==tot else 'FALSE in general'}")
for U,c in [((2,1),3)]:
    wA=list(U)+[c]+list(reversed(U)); wB=list(reversed(U))+[c]+list(U)
    print(f"   witness U={U}, c={c}:  {wA} vs {wB}")
    print(f"      psi_A(0) = {psi0(R,amps(wA),eps)}")
    print(f"      psi_B(0) = {psi0(R,amps(wB),eps)}")

# (2) which cyclic shifts DO agree?  characterise the 10 found earlier
print()
print("WHICH CYCLIC SHIFTS AGREE (binary alphabet {1,2}, n = 3..7):")
expl = unexpl = 0
for n in range(3,8):
    for w in product((1,2), repeat=n):
        for k in range(1,n):
            v = tuple(w[k:])+tuple(w[:k])
            if list(v)==list(w): continue
            if psi0(R,amps(w),eps) == psi0(R,amps(v),eps):
                wp = list(w)==list(w)[::-1]; vp = list(v)==list(v)[::-1]
                half = (n%2==0 and k==n//2)
                if wp and vp and half: expl += 1
                else:
                    unexpl += 1; print(f"   UNEXPLAINED: n={n} k={k} w={w} v={v} pal(w)={wp} pal(v)={vp}")
print(f"   explained by the half-shift theorem: {expl};  unexplained: {unexpl}")
