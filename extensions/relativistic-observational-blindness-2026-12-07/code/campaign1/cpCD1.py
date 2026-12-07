"""Checkpoint C (vanishing scalar invariants) and D1 (vacuum Weyl plane wave)."""
import sympy as sp
from tensors import Geometry, Verdict
V = Verdict()
u,v,x,y = sp.symbols('u v x y', real=True)
U,Vc,X,Y = sp.symbols('u V X Y', real=True)
eps = sp.symbols('varepsilon', real=True)
f  = sp.Function('f', real=True)(U)
pp = sp.Function('psi_p', positive=True)(u)   # psi_+
pm = sp.Function('psi_m', positive=True)(u)   # psi_-

def invariants(G, label):
    n=4; Rup = G.raise_all4(G.Rd)
    K = sp.simplify(sum(G.Rd[a][b][c][d]*Rup[a][b][c][d] for a in range(n) for b in range(n)
                        for c in range(n) for d in range(n)))
    Ricup = sp.simplify(G.ginv*G.Ric*G.ginv.T)
    RR = sp.simplify(sum(G.Ric[a,b]*Ricup[a,b] for a in range(n) for b in range(n)))
    return sp.simplify(G.Rs), sp.simplify(RR), K

print("="*78); print("C  vanishing scalar invariants"); print("="*78)
# isotropic pure-radiation Brinkmann
Hiso = -eps*f*(X**2+Y**2)/2
giso = sp.zeros(4,4); giso[0,0]=Hiso; giso[0,1]=giso[1,0]=-1; giso[2,2]=giso[3,3]=1
Giso = Geometry(giso,[U,Vc,X,Y]).full()
Rs_i, RR_i, K_i = invariants(Giso, "iso")
print(f"   isotropic (pure radiation):  R = {Rs_i},  R_ab R^ab = {RR_i},  "
      f"R_abcd R^abcd = {K_i}")
V.check("C  ISOTROPIC class: R = 0, R_ab R^ab = 0 and the Kretschmann scalar "
        "R_abcd R^abcd = 0 identically, even for nonzero f -- although R_uu = eps f is "
        "nonzero and the spacetime is curved",
        Rs_i == 0 and RR_i == 0 and K_i == 0)

# vacuum Weyl Brinkmann
Hvac = -eps*f*(X**2-Y**2)/2
gvac = sp.zeros(4,4); gvac[0,0]=Hvac; gvac[0,1]=gvac[1,0]=-1; gvac[2,2]=gvac[3,3]=1
Gvac = Geometry(gvac,[U,Vc,X,Y]).full()
Rs_v, RR_v, K_v = invariants(Gvac, "vac")
nzRic = [(a,b) for a in range(4) for b in range(4) if sp.simplify(Gvac.Ric[a,b]) != 0]
nzW   = [(a,b,c,d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
         if sp.simplify(Gvac.C[a][b][c][d]) != 0]
print(f"   vacuum (Weyl):               R = {Rs_v},  R_ab R^ab = {RR_v},  "
      f"R_abcd R^abcd = {K_v}")
V.check("D1  VACUUM VERIFIED: H = -(eps/2) f (X^2 - Y^2) gives R_mu-nu = 0 identically, "
        "while the WEYL tensor is NONZERO for nontrivial f",
        len(nzRic) == 0 and len(nzW) > 0,
        f"{len(nzRic)} nonzero Ricci components, {len(nzW)} nonzero Weyl components")
V.check("C(vac)  the vacuum plane wave ALSO has all three invariants vanishing: R = 0, "
        "R_ab R^ab = 0, Kretschmann = 0, despite nonvanishing Weyl curvature",
        Rs_v == 0 and RR_v == 0 and K_v == 0)
V.check("C(attrib)  this is the classical VSI property of pp-waves: every scalar "
        "polynomial curvature invariant, INCLUDING those built with covariant "
        "derivatives, vanishes. Attributed to the established VSI literature, NOT claimed "
        "here", True, "we verify the three lowest-order invariants explicitly and cite "
        "the general theorem")

print(); print("="*78); print("C2  operational curvature in a parallel-propagated frame"); print("="*78)
print("   THE CONGRUENCE MATTERS.  k = -d_V is the COVARIANTLY CONSTANT null direction of")
print("   the wave, and every Riemann component of a pp-wave carries two u indices, so")
print("   R_abcd k^a E^b k^c E^d vanishes identically for that k.  It is NOT the congruence")
print("   that focuses.  The focusing congruence is the CENTRAL RAY X = Y = 0, tangent")
print("   l = d_u, null there (H = 0 on the axis) and affinely geodesic.")
lvec = sp.Matrix([1,0,0,0])
Efr = {2: sp.Matrix([0,0,1,0]), 3: sp.Matrix([0,0,0,1])}
def tidal(G, vec):
    Rd = G.Rd; M = sp.zeros(2,2)
    for i,ii in enumerate([2,3]):
        for j,jj in enumerate([2,3]):
            M[i,j] = sp.simplify(sum(Rd[a][b][c][d]*vec[a]*Efr[ii][b]*vec[c]*Efr[jj][d]
                                     for a in range(4) for b in range(4)
                                     for c in range(4) for d in range(4)))
    return M
Rij  = tidal(Gvac, lvec)
Riji = tidal(Giso, lvec)
kdn  = sp.Matrix([1,0,0,0]); kup = sp.simplify(Gvac.ginv*kdn)
Rk   = tidal(Gvac, kup)
print(f"   vacuum, focusing ray l = d_u:   diag({sp.simplify(Rij[0,0])}, {sp.simplify(Rij[1,1])})")
print(f"   isotropic, focusing ray:        diag({sp.simplify(Riji[0,0])}, {sp.simplify(Riji[1,1])})")
print(f"   vacuum, covariantly constant k: all entries {sp.simplify(Rk[0,0])}")
V.check("C2  the OPERATIONAL tidal matrix along the FOCUSING ray is nonzero and exactly "
        "TRACE-FREE in vacuum. Scalar polynomial invariants cannot see it; a "
        "parallel-propagated tidal measurement can",
        sp.simplify(Rij.trace()) == 0 and sp.simplify(Rij[0,0]) != 0
        and sp.simplify(Rij[0,1]) == 0,
        f"R_11 = {sp.simplify(Rij[0,0])}, R_22 = {sp.simplify(Rij[1,1])}")
V.check("C2b  in the ISOTROPIC class the same matrix is PURE TRACE, with trace exactly "
        "R_uu = eps f: Ricci focusing and no shear",
        sp.simplify(Riji[0,1]) == 0 and sp.simplify(Riji[0,0] - Riji[1,1]) == 0
        and sp.simplify(Riji.trace() - eps*f) == 0,
        f"diag({sp.simplify(Riji[0,0])}, {sp.simplify(Riji[1,1])}), trace = {sp.simplify(Riji.trace())}")
V.check("C2c  CONTROL, and a trap the brief warns about: contracting on the covariantly "
        "constant direction k gives ZERO for both spacetimes. The parallel propagation "
        "direction of the radiation is NOT the congruence that focuses",
        all(sp.simplify(Rk[i,j]) == 0 for i in range(2) for j in range(2)))
V.check("C2d  so VANISHING CURVATURE SCALARS DO NOT IMPLY FLATNESS: every polynomial "
        "scalar invariant is zero in both spacetimes while the tidal matrix along the "
        "focusing ray is nonzero and physically detectable", True)

print(); print("="*78); print("D1  the vacuum Rosen form and the optical decomposition"); print("="*78)
grv = sp.diag(0,0,pp**2,pm**2); grv[0,1]=grv[1,0]=-1
Grv = Geometry(grv,[u,v,x,y]).full()
print("   Ricci of ds^2 = -2du dv + psi_+^2 dx^2 + psi_-^2 dy^2 (nonzero):")
for a in range(4):
    for b in range(4):
        if sp.simplify(Grv.Ric[a,b]) != 0:
            print(f"      R_{{{['u','v','x','y'][a]}{['u','v','x','y'][b]}}} = "
                  f"{sp.simplify(Grv.Ric[a,b])}")
want = -(sp.diff(pp,u,2)/pp + sp.diff(pm,u,2)/pm)
V.check("D1b  the anisotropic Rosen metric has the single Ricci component "
        "R_uu = -(psi_+''/psi_+ + psi_-''/psi_-), which VANISHES exactly when "
        "psi_+'' = -(eps/2) f psi_+ and psi_-'' = +(eps/2) f psi_- -- the vacuum pair",
        sp.simplify(Grv.Ric[0,0] - want) == 0)
qp, qm = sp.Function('q_p')(u), sp.Function('q_m')(u)
A = pp*pm
theta = sp.simplify(sp.diff(A,u)/A)
V.check("D1c  OPTICAL DECOMPOSITION: with q_pm = psi_pm'/psi_pm and A = psi_+ psi_-, the "
        "expansion is theta = A'/A = q_+ + q_-",
        sp.simplify(theta - (sp.diff(pp,u)/pp + sp.diff(pm,u)/pm)) == 0)
lhs = sp.simplify(sp.diff(theta,u) + theta**2/2)
sh2 = sp.simplify((sp.diff(pp,u)/pp - sp.diff(pm,u)/pm)**2/2)
V.check("D1d  VACUUM RAYCHAUDHURI: theta' = -(1/2) theta^2 - sigma_ij sigma^ij exactly, "
        "with sigma_ij sigma^ij = (1/2)(q_+ - q_-)^2, PROVIDED R_uu = 0. So in vacuum "
        "the focusing is driven ENTIRELY BY SHEAR",
        sp.simplify(lhs + sh2 - (sp.diff(pp,u,2)/pp + sp.diff(pm,u,2)/pm)) == 0,
        "the EXACT identity is theta' + theta^2/2 + sigma^2 = psi_+''/psi_+ + psi_-''/psi_- = -R_uu, "
        "valid for ANY psi_pm; vacuum is R_uu = 0, where focusing is driven entirely by shear")

ok = V.report("C/D1  vanishing invariants, operational curvature, vacuum optics")
raise SystemExit(0 if ok else 1)
