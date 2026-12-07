from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from exact import *
getcontext().prec = 400
def one_c_beta(N):
    b = Decimal(2).ln()/Decimal(3).ln()
    cl = [-((-j*int(b*10**300))//10**300) for j in range(N+1)]
    return [cl[j+1]-cl[j] for j in range(N)]
def balanced(w):
    n=len(w)
    for l in range(1,n):
        s=[sum(w[i:i+l]) for i in range(n-l+1)]
        if max(s)-min(s)>1: return False
    return True
R = Ring(("eps",)); E = R.var("eps")
amps = lambda w: [R.const(2 if s else 1) for s in w]
W = one_c_beta(200)
print(" ALL even-length palindromic prefixes of 1c_beta up to length 60, and their half-shift twins")
print(f" {'len':>4} {'prefix':>4} {'twin distinct':>14} {'degenerate':>11} {'twin balanced':>14} {'twin = prefix rev?':>18}")
rows=[]
for n in range(2,61,2):
    w = W[:n]
    if list(w)!=list(reversed(w)): continue
    m=n//2; tw = list(w[m:])+list(w[:m])
    dist = list(w)!=tw
    deg = psi0(R,amps(w),E)==psi0(R,amps(tw),E)
    bal = balanced(tw)
    rows.append((n,dist,deg,bal))
    print(f" {n:>4} {''.join(map(str,w)):>4} {str(dist):>14} {str(deg):>11} {str(bal):>14}")
print()
print(" how many even-length palindromic prefixes have a DISTINCT, DEGENERATE twin:",
      sum(1 for r in rows if r[1] and r[2]), "of", len(rows))
print(" of those, twin still balanced:", sum(1 for r in rows if r[1] and r[2] and r[3]))
print()
print(" SAME SURVEY over all balanced (Sturmian-factor) binary words of even length n<=14:")
from itertools import product
tot=0; degpairs=0; bothbal=0; ex=[]
for n in range(2,15,2):
    for w in product((0,1),repeat=n):
        if not balanced(w): continue
        if list(w)!=list(reversed(w)): continue
        tot+=1
        m=n//2; tw=list(w[m:])+list(w[:m])
        if list(w)==tw: continue
        if psi0(R,amps(w),E)==psi0(R,amps(tw),E):
            degpairs+=1
            if balanced(tw):
                bothbal+=1
                if len(ex)<6: ex.append((n,''.join(map(str,w)),''.join(map(str,tw))))
print(f"   balanced palindromes of even length <= 14: {tot}")
print(f"   with a distinct degenerate half-shift twin: {degpairs};  twin also balanced: {bothbal}")
for n,a,b in ex: print(f"      n={n}: {a}  ==  {b}   (both balanced, exact all-orders twins)")
