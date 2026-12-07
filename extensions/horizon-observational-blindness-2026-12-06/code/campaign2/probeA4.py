"""THEOREM (palindromic block words).  Let X be a block, R = X^rev, N = MM(X) with
off-diagonal vector (beta, gamma).  Put D(N) = { M : M_12 gamma = M_21 beta }.

LEMMA.  If K has off-diagonal vector (beta, gamma) and M is in D(N), then K M K is in D(N).
  Proof.  K = [[k1,beta],[gamma,k4]], M = [[m1, lam beta],[lam gamma, m4]].
  (KMK)_12 = beta[ (k1 m1 + lam beta gamma) + k4(k1 lam + m4) ],
  (KMK)_21 = gamma[ k1(m1 + k4 lam) + (lam beta gamma + k4 m4) ],
  and the two bracketed scalars are equal term by term.  QED

THEOREM.  Every block word B over {X, R} that is a PALINDROME IN THE BLOCKS has
MM(B) in D(N).  Induction: B empty gives I; B a single letter gives N or tau(N), both
in D(N) since tau preserves off-diagonals; otherwise a palindrome has equal first and
last blocks, B = c B' c with B' palindromic, and MM(B) = M_c MM(B') M_c, so the lemma
applies.

COROLLARY.  For ANY two palindromic block words B1, B2 over {X, R}, the trains
w = B1.B2 and v = B2.B1 have identical complete endpoint responses.
"""
from itertools import product
from exact import *
R_ = Ring(("eps","a","b","c")); E = R_.var("eps")
L1,L2,L3 = R_.var("a"), R_.var("b"), R_.var("c")
LET = {1:L1, 2:L2, 3:L3}
sym = lambda w: [LET[t] for t in w]
def blockword(B, X, Xr): return [t for blk in B for t in (X if blk=='X' else Xr)]
def pal(s): return s == s[::-1]

print("TEST 1: the lemma / theorem -- MM(B) in D(N) for palindromic block words B")
bad=0; tot=0
for m in (1,2,3):
    for X in product((1,2,3), repeat=m):
        Xr = tuple(reversed(X)); N = MM(R_, sym(X), E)
        for ln in range(1,6):
            for B in product("XR", repeat=ln):
                B="".join(B)
                if not pal(B): continue
                M = MM(R_, sym(blockword(B,X,Xr)), E); tot+=1
                if not (M.b*N.c - M.c*N.b).is_zero(): bad+=1
print(f"   {tot} palindromic block words tested, {bad} failures -> theorem {'HOLDS' if bad==0 else 'FAILS'}")

print()
print("TEST 2: the corollary -- w = B1.B2 vs v = B2.B1 for palindromic B1, B2")
bad=0; tot=0; distinct=0; nonpal=0; oddlen=0
for m in (1,2,3):
    for X in product((1,2), repeat=m):
        Xr = tuple(reversed(X))
        pals = [ "".join(B) for ln in range(1,5) for B in product("XR",repeat=ln) if pal("".join(B)) ]
        for B1 in pals:
            for B2 in pals:
                w = blockword(B1,X,Xr)+blockword(B2,X,Xr)
                v = blockword(B2,X,Xr)+blockword(B1,X,Xr)
                if w==v: continue
                tot+=1; distinct+=1
                if list(w)!=list(reversed(w)): nonpal+=1
                if len(w)%2: oddlen+=1
                if psi0(R_,sym(w),E) != psi0(R_,sym(v),E): bad+=1
print(f"   {tot} distinct pairs, {bad} failures -> corollary {'HOLDS' if bad==0 else 'FAILS'}")
print(f"   of these: {nonpal} NOT palindromic as words, {oddlen} of odd total length")

print()
print("TEST 3: is the theorem EXHAUSTIVE for binary cyclic-exchange degeneracies, n <= 9?")
def in_pal_block_family(w, v):
    n = len(w)
    for k in range(1, n):
        if tuple(w[k:])+tuple(w[:k]) != tuple(v): continue
        p, s = w[:k], w[k:]
        for m in range(1, n+1):
            for X in (tuple(p[:m]), tuple(s[:m])):
                if len(X)!=m: continue
                Xr = tuple(reversed(X))
                def blocks(t):
                    out=""; i=0
                    while i < len(t):
                        if tuple(t[i:i+m])==X: out+="X"; i+=m
                        elif tuple(t[i:i+m])==Xr: out+="R"; i+=m
                        else: return None
                    return out
                bp, bs = blocks(p), blocks(s)
                if bp and bs and pal(bp) and pal(bs): return True
    return False
Rb = Ring(("eps","a","b")); Eb = Rb.var("eps"); A_,B_ = Rb.var("a"), Rb.var("b")
symb = lambda w: [A_ if t==1 else B_ for t in w]
tot=0; deg=0; expl=0; unexpl=[]
for n in range(2,10):
    seen=set()
    for w in product((1,2), repeat=n):
        for k in range(1,n):
            v = tuple(w[k:])+tuple(w[:k])
            if list(v)==list(w): continue
            key=(min(w,v),max(w,v))
            if key in seen: continue
            seen.add(key); tot+=1
            if psi0(Rb,symb(w),Eb)==psi0(Rb,symb(v),Eb):
                deg+=1
                if in_pal_block_family(list(w),list(v)) or in_pal_block_family(list(v),list(w)):
                    expl+=1
                else: unexpl.append((n,w,v))
print(f"   {deg} degenerate conjugate pairs among {tot} (n = 2..9, binary, symbolic amplitudes)")
print(f"   explained by the palindromic-block-word theorem: {expl};  UNEXPLAINED: {len(unexpl)}")
for n,w,v in unexpl[:8]: print(f"      UNEXPLAINED n={n}: {w} vs {v}")
