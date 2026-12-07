"""Minimal symbolic tensor toolkit on top of sympy: Christoffel, Riemann, Ricci,
scalar, Einstein, Weyl, and curvature invariants, for a coordinate metric."""
import sympy as sp

class Verdict:
    def __init__(self): self.rows=[]
    def check(self, label, cond, detail=""):
        self.rows.append((label, bool(cond), detail)); return bool(cond)
    def report(self, title):
        print("="*78); print(title); print("="*78); ok=True
        for l,c,d in self.rows:
            print(("   [PASS] " if c else "   [FAIL] ")+l+(("   "+d) if d else "")); ok&=c
        print("   -> all assertions in this block: "+("PASS" if ok else "FAIL")); return ok

class Geometry:
    def __init__(self, g, coords, simp=sp.simplify):
        self.x = list(coords); self.n = len(self.x)
        self.g = sp.Matrix(g); self.simp = simp
        self.ginv = self.simp(self.g.inv())
    def christoffel(self):
        n,x,g,gi = self.n, self.x, self.g, self.ginv
        G = [[[0]*n for _ in range(n)] for _ in range(n)]
        for l in range(n):
            for m in range(n):
                for nu in range(m, n):
                    s = 0
                    for si in range(n):
                        if gi[l,si] == 0: continue
                        s += gi[l,si]*(sp.diff(g[si,nu],x[m]) + sp.diff(g[si,m],x[nu])
                                       - sp.diff(g[m,nu],x[si]))
                    v = self.simp(s/2); G[l][m][nu] = v; G[l][nu][m] = v
        self.G = G; return G
    def riemann(self):
        """R^rho_{sigma mu nu}"""
        n,x,G = self.n, self.x, self.G
        R = [[[[0]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
        for r in range(n):
            for s in range(n):
                for m in range(n):
                    for nu in range(m+1, n):
                        t = sp.diff(G[r][nu][s], x[m]) - sp.diff(G[r][m][s], x[nu])
                        for l in range(n):
                            t += G[r][m][l]*G[l][nu][s] - G[r][nu][l]*G[l][m][s]
                        t = self.simp(t); R[r][s][m][nu] = t; R[r][s][nu][m] = -t
        self.R = R; return R
    def ricci(self):
        n,R = self.n, self.R
        Ric = sp.zeros(n,n)
        for s in range(n):
            for nu in range(n):
                Ric[s,nu] = self.simp(sum(R[m][s][m][nu] for m in range(n)))
        self.Ric = Ric; return Ric
    def scalar(self):
        self.Rs = self.simp(sum(self.ginv[m,nu]*self.Ric[m,nu]
                                for m in range(self.n) for nu in range(self.n)))
        return self.Rs
    def einstein(self):
        self.G_ein = self.simp(self.Ric - self.Rs*self.g/2); return self.G_ein
    def riemann_down(self):
        n,g,R = self.n, self.g, self.R
        Rd = [[[[0]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    for d in range(n):
                        Rd[a][b][c][d] = self.simp(sum(g[a,r]*R[r][b][c][d] for r in range(n)))
        self.Rd = Rd; return Rd
    def weyl(self):
        """C_{abcd} in 4 dimensions."""
        n,g,Rd,Ric,Rs = self.n, self.g, self.Rd, self.Ric, self.Rs
        assert n == 4
        C = [[[[0]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    for d in range(n):
                        t = (Rd[a][b][c][d]
                             - (g[a,c]*Ric[d,b] - g[a,d]*Ric[c,b]
                                - g[b,c]*Ric[d,a] + g[b,d]*Ric[c,a])/2
                             + Rs*(g[a,c]*g[d,b] - g[a,d]*g[c,b])/6)
                        C[a][b][c][d] = self.simp(t)
        self.C = C; return C
    def raise_all4(self, T):
        n, gi = self.n, self.ginv
        out = [[[[0]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    for d in range(n):
                        s = 0
                        for p in range(n):
                            if gi[a,p]==0: continue
                            for q in range(n):
                                if gi[b,q]==0: continue
                                for r in range(n):
                                    if gi[c,r]==0: continue
                                    for s2 in range(n):
                                        if gi[d,s2]==0: continue
                                        s += gi[a,p]*gi[b,q]*gi[c,r]*gi[d,s2]*T[p][q][r][s2]
                        out[a][b][c][d] = self.simp(s)
        return out
    def full(self):
        self.christoffel(); self.riemann(); self.ricci(); self.scalar()
        self.einstein(); self.riemann_down(); self.weyl(); return self
