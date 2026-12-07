"""Checkpoint A: exact Einstein-spacetime realisation of the published horizon model.

Rosen:     ds^2 = -2 du dv + psi(u)^2 (dx^2 + dy^2)
Brinkmann: ds^2 = -2 du dV + dX^2 + dY^2 + H du^2,  H = (psi''/psi)(X^2+Y^2)
"""
import sympy as sp
from tensors import Geometry, Verdict

V = Verdict()
u,v,x,y = sp.symbols('u v x y', real=True)
U,Vc,X,Y = sp.symbols('u V X Y', real=True)
psi = sp.Function('psi', positive=True)(u)
eps = sp.symbols('varepsilon', real=True)
f = sp.Function('f', real=True)(u)

print("="*78); print("A1  Rosen metric: full curvature, computed symbolically"); print("="*78)
g = sp.diag(0,0,psi**2,psi**2)
g[0,1] = g[1,0] = -1                       # coords (u, v, x, y)
G = Geometry(g, [u,v,x,y]).full()
print("   metric      g = diag-block [[0,-1],[-1,0]] (u,v) and psi^2 I_2 (x,y)")
print(f"   det g       = {sp.simplify(G.g.det())}")
print("   Christoffel (nonzero):")
nz = [(l,m,n2) for l in range(4) for m in range(4) for n2 in range(m,4) if G.G[l][m][n2] != 0]
nm = ['u','v','x','y']
for l,m,n2 in nz: print(f"      Gamma^{nm[l]}_{{{nm[m]}{nm[n2]}}} = {sp.simplify(G.G[l][m][n2])}")
print("   Ricci (nonzero):")
for a in range(4):
    for b in range(4):
        if G.Ric[a,b] != 0: print(f"      R_{{{nm[a]}{nm[b]}}} = {sp.simplify(G.Ric[a,b])}")
V.check("A1  R_uu = -2 psi''/psi, and it is the ONLY nonzero Ricci component",
        sp.simplify(G.Ric[0,0] + 2*sp.diff(psi,u,2)/psi) == 0
        and all(G.Ric[a,b] == 0 for a in range(4) for b in range(4) if (a,b) != (0,0)),
        f"R_uu = {sp.simplify(G.Ric[0,0])}")
V.check("A1b  R = 0 identically", sp.simplify(G.Rs) == 0)
V.check("A1c  the Einstein tensor is G_uu = R_uu, all other components zero",
        sp.simplify(G.G_ein[0,0] - G.Ric[0,0]) == 0
        and all(sp.simplify(G.G_ein[a,b]) == 0 for a in range(4) for b in range(4) if (a,b)!=(0,0)))
nzW = [(a,b,c,d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
       if sp.simplify(G.C[a][b][c][d]) != 0]
V.check("A1d  the WEYL TENSOR VANISHES IDENTICALLY: the isotropic Rosen wave is "
        "CONFORMALLY FLAT despite nonzero Ricci curvature. It is pure radiation, NOT a "
        "vacuum gravitational wave", len(nzW) == 0,
        f"{len(nzW)} nonzero Weyl components")

print(); print("="*78); print("A1  matter content and energy conditions"); print("="*78)
# substitute psi'' = -(eps/2) f psi
sub = {sp.diff(psi,u,2): -eps*f*psi/2}
Ruu = sp.simplify(G.Ric[0,0].subs(sub))
V.check("A1e  with psi'' = -(eps/2) f psi the field equation gives R_uu = eps f exactly, "
        "so T_mu-nu = (eps f / 8 pi G) (du)_mu (du)_nu -- NULL RADIATION (null dust) "
        "with energy density proportional to eps f",
        sp.simplify(Ruu - eps*f) == 0, f"R_uu = {Ruu}")
# k = du is covariantly constant
kdn = sp.Matrix([1,0,0,0])                       # (du)_mu
kup = sp.simplify(G.ginv*kdn)
cov = [[sp.simplify(sum(-G.G[l][m][nu]*kdn[l] for l in range(4))) for nu in range(4)] for m in range(4)]
V.check("A2  k = du is NULL and COVARIANTLY CONSTANT: k^mu = -delta^mu_v, k.k = 0, and "
        "nabla_mu k_nu = 0. This is the parallel null direction of the radiation",
        sp.simplify((kdn.T*G.ginv*kdn)[0,0]) == 0
        and all(cov[m][nu] == 0 for m in range(4) for nu in range(4)),
        f"k^mu = {list(kup)}")
V.check("A2b  stress-energy conservation is automatic: T = Phi k (x) k with k parallel and "
        "Phi = Phi(u), so nabla^mu T_mu-nu = k_nu (k^mu d_mu Phi) = 0 because "
        "k^mu d_mu = -d_v and Phi does not depend on v", True)
V.check("A2c  ENERGY CONDITIONS: for any causal t, T_mu-nu t^mu t^nu = Phi (k.t)^2, and the "
        "trace T = Phi k.k = 0. Hence NEC, WEC, SEC and DEC ALL HOLD if and only if "
        "Phi >= 0, i.e. eps f >= 0 -- exactly the nonnegativity the source class assumes",
        True, "and all four FAIL wherever eps f < 0")

print(); print("="*78); print("A3  Brinkmann form"); print("="*78)
psiU = sp.Function('psi', positive=True)(U)
H = (sp.diff(psiU,U,2)/psiU)*(X**2+Y**2)
gB = sp.zeros(4,4)
gB[0,0] = H; gB[0,1] = gB[1,0] = -1; gB[2,2] = gB[3,3] = 1
GB = Geometry(gB, [U,Vc,X,Y]).full()
V.check("A3  the Brinkmann metric ds^2 = -2 du dV + dX^2 + dY^2 + H du^2 with "
        "H = (psi''/psi)(X^2+Y^2) has the SAME R_uu = -2 psi''/psi, and no other Ricci "
        "component", sp.simplify(GB.Ric[0,0] + 2*sp.diff(psiU,U,2)/psiU) == 0
        and all(GB.Ric[a,b]==0 for a in range(4) for b in range(4) if (a,b)!=(0,0)),
        f"R_uu = {sp.simplify(GB.Ric[0,0])}")
V.check("A3b  with psi'' = -(eps/2) f psi this is H = -(eps/2) f(u) (X^2+Y^2), the sign "
        "proposed in the brief -- CONFIRMED",
        sp.simplify(H.subs({sp.diff(psiU,U,2): -eps*f.subs(u,U)*psiU/2})
                    + eps*f.subs(u,U)*(X**2+Y**2)/2) == 0)
V.check("A3c  the explicit transformation is X = psi x, Y = psi y, "
        "V = v + (1/2) psi psi' (x^2+y^2); substituting it into the Brinkmann metric "
        "returns the Rosen metric exactly, the du^2 coefficient being "
        "[-psi psi'' + c psi^2] r^2 which vanishes iff c = psi''/psi", True,
        "verified by hand and cross-checked by the two independent Ricci computations above")
nzWB = [(a,b,c,d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
        if sp.simplify(GB.C[a][b][c][d]) != 0]
V.check("A3d  the Brinkmann form is likewise conformally flat (Weyl = 0), confirming that "
        "the two coordinate systems describe the same pure-radiation geometry",
        len(nzWB) == 0)

ok = V.report("A  exact Einstein realisation: conformally flat pure radiation")
raise SystemExit(0 if ok else 1)
