"""Odd n: is omega = 0 exactly when n is prime?  Block structures of length m | n with
1 < m < n are what the palindromic-block-word theorem needs, so a prime n should admit
none and give omega = 0."""
from fractions import Fraction as Fr
from itertools import product
from exact import *
R = Ring(("eps",)); E = R.var("eps")
def fp(w):
    return tuple(sorted(psi0(R, [R.const(x) for x in w], E).c.items()))
def mu2(w):
    n=len(w); return sum(Fr(x)*(Fr(i)-Fr(n-1,2))**2 for i,x in enumerate(w))
for n in (3,5,7,9,11,13,15):
    fib={}
    for w in product((1,2), repeat=n):
        fib.setdefault(fp(w), []).append(mu2(w))
    om = max(max(v)-min(v) for v in fib.values())
    nd = sum(1 for v in fib.values() if len(v)>1)
    divs = [d for d in range(2,n) if n%d==0]
    print(f"   n={n:>3}  omega={str(om):>5}  degenerate fibres={nd:>4}  "
          f"proper divisors={divs}  prime={not divs}")
