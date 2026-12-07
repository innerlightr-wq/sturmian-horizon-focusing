from itertools import product
from exact import *
R = Ring(("eps","a","b")); E = R.var("eps"); A_,B_ = R.var("a"), R.var("b")
sym = lambda w: [A_ if t==1 else B_ for t in w]
tau = lambda M: M.inv().conj_S()
cases = [((1,2,1,2,2,1,1,2),(1,2,2,1,1,2,1,2)),
         ((1,2,2,1,1,2,2,1),(2,1,1,2,2,1,1,2)),
         ((2,1,1,2,2,1,2,1),(2,1,2,1,1,2,2,1))]
print("THE THREE PAIRS NOT IN THE ARBITRARY-POWER FAMILY (n = 8, binary)")
for w,v in cases:
    k = next(k for k in range(1,8) if tuple(w[k:])+tuple(w[:k]) == v)
    p, s = w[:k], w[k:]
    print(f"\n   w={w}  v={v}   split k={k}:  p={p}  s={s}")
    # try to express p and s as block words over {X, X^rev}
    found=None
    for m in range(1, len(w)):
        X = tuple(w[:m]); Xr = tuple(reversed(X))
        def asblocks(t):
            out=[]; i=0
            while i < len(t):
                if tuple(t[i:i+m])==X: out.append("X"); i+=m
                elif tuple(t[i:i+m])==Xr: out.append("R"); i+=m
                else: return None
            return "".join(out)
        bp, bs = asblocks(p), asblocks(s)
        if bp and bs: found=(m,X,bp,bs); break
    if found:
        m,X,bp,bs = found
        print(f"      block decomposition with X={X}:  p = {bp},  s = {bs}   (R = X^rev)")
    P = MM(R, sym(p), E); Q = MM(R, sym(s), E)
    N = MM(R, sym(X), E)
    # is Q's off-diagonal vector proportional to N's?
    print(f"      P_12 Q_21 - P_21 Q_12 = {P.b*Q.c - P.c*Q.b}")
    print(f"      off-diag(Q) prop to off-diag(N)? {(Q.b*N.c - Q.c*N.b).is_zero()}")
    print(f"      off-diag(P) prop to off-diag(N)? {(P.b*N.c - P.c*N.b).is_zero()}")

print()
print("TEST the natural over-generalisation: p, s ANY block words over {X, X^rev}?")
bad=0; tot=0; fails=[]
for m in (1,2):
    for X in product((1,2), repeat=m):
        Xr = tuple(reversed(X))
        for lp in range(1,4):
            for ls in range(1,4):
                for bp in product((X,Xr), repeat=lp):
                    for bs in product((X,Xr), repeat=ls):
                        p=[t for blk in bp for t in blk]; s=[t for blk in bs for t in blk]
                        w=p+s; v=s+p
                        if w==v: continue
                        tot+=1
                        if psi0(R,sym(w),E) != psi0(R,sym(v),E):
                            bad+=1
                            if len(fails)<3: fails.append((X,bp,bs,w,v))
print(f"   {bad} FAILURES out of {tot} block-word pairs  ->  the over-generalisation is "
      f"{'TRUE' if bad==0 else 'FALSE'}")
for X,bp,bs,w,v in fails:
    bl=lambda B:"".join("X" if t==X else "R" for t in B)
    print(f"      counterexample X={X}: p={bl(bp)} s={bl(bs)}  ->  {w} vs {v}")
