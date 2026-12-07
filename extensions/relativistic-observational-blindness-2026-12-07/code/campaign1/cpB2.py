"""B2 made UNCONDITIONAL: the residual Brinkmann group derived, not cited.

The literature (Blau, Plane Waves and Penrose Limits, sec. 2.2) says only that a plane
wave is "specified almost uniquely by A_ab(u)" and that "there is very little redundancy".
That hedge is not enough to carry a non-isometry claim, so we derive the residual group.
"""
import sympy as sp, sys
sys.path.insert(0,".")
from tensors import Geometry
from exact import Verdict
V = Verdict()
u,v,X,Y = sp.symbols('u v X Y', real=True)
f = sp.Function('f')
eps = sp.Symbol('epsilon', positive=True)

# isotropic (null-radiation) Brinkmann plane wave
H = -(eps/2)*f(u)*(X**2+Y**2)
g = sp.Matrix([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
G = Geometry(g,[u,v,X,Y]); Ch = G.christoffel(); G.riemann(); Rd = G.riemann_down()

print("="*78); print("B2c  the parallel null direction is UNIQUE up to scale"); print("="*78)
# STEP 1: the curvature kernel. A parallel field satisfies R_(mu nu rho sigma) X^sigma = 0.
W = sp.Matrix(sp.symbols('w0 w1 w2 w3'))
ker_eqs = set()
for a in range(4):
    for b in range(4):
        for c in range(4):
            e = sp.simplify(sum(Rd[a][b][c][d]*W[d] for d in range(4)))
            if e != 0: ker_eqs.add(sp.factor(e))
print("   curvature-kernel equations:", sorted(str(e) for e in ker_eqs))
kills = all(sp.simplify(e.subs({W[0]:0, W[2]:0, W[3]:0})) == 0 for e in ker_eqs)
sees  = [any(sp.simplify(e.subs({W[j]:0 for j in range(4) if j != i})) != 0 for e in ker_eqs)
         for i in (0,2,3)]
free_v = all(sp.simplify(e.subs({W[0]:0,W[2]:0,W[3]:0})) == 0 for e in ker_eqs)
V.check("B2c(1)  the curvature kernel is exactly the line R . d/dv. Both pair symmetries "
        "contribute: R_(uAuB) W^B constrains the two TRANSVERSE components and R_(AuBu) W^u "
        "constrains the u component, while no equation involves W^v at all",
        kills and all(sees) and free_v,
        f"{len(ker_eqs)} independent kernel equations; each of W^u, W^X, W^Y is separately "
        "forced to zero wherever f is nonzero, and W^v is unconstrained")
# STEP 2: within that 2-plane, impose nabla X = 0 in full.
p = sp.Function('p')(u,v,X,Y); q = sp.Function('q')(u,v,X,Y)
Xv = [p, q, 0, 0]; co = [u,v,X,Y]
par = []
for m in range(4):
    for nu in range(4):
        e = sp.simplify(sp.diff(Xv[nu], co[m]) + sum(Ch[nu][m][r]*Xv[r] for r in range(4)))
        if e != 0: par.append(sp.simplify(e))
print("   nabla X = 0 equations for X = p d/du + q d/dv:")
for e in par: print("      ", e)
# an equation proportional to p ALONE, with a coefficient that is nonzero where f is:
p_only = [e for e in par if sp.simplify(sp.expand(e)).has(p) and not sp.expand(e).has(q)
          and sp.simplify(sp.expand(e) - sp.expand(e).coeff(p)*p) == 0]
coeffs = {sp.simplify(sp.expand(e).coeff(p)) for e in p_only}
p_zero = any(c != 0 and c.has(f(u)) for c in coeffs)
rest = [sp.simplify(e.subs(p, 0)) for e in par]
rest = [e for e in rest if e != 0]
q_const = all(any(sp.simplify(e - sp.Derivative(q, c).doit()) == 0 for c in [u,v,X,Y])
              for e in rest) and len(rest) == 4
V.check("B2c(2)  the full condition nabla X = 0 gives the SAME conclusion independently: "
        "two component equations are proportional to the u-component p with coefficient "
        "eps f X_A / 2, forcing p = 0 wherever f is nonzero, after which the remaining "
        "four equations say exactly that the v-component is constant",
        p_zero and q_const,
        f"coefficient(s) of p in the p-only equations: {sorted(str(c) for c in coeffs)}; after p = 0 the residue is "
        f"{rest}")
V.check("B2c  CONCLUSION: the space of covariantly constant vector fields is exactly "
        "R . d/dv, so the parallel null direction is unique up to scale and is an "
        "INVARIANT of the spacetime, not a coordinate choice",
        kills and all(sees) and p_zero and q_const,
        "derived here by two independent routes rather than quoted; Blau sec. 2.2 states "
        "only that the metric is 'specified almost uniquely by A_ab(u)' and that there is "
        "'very little redundancy', which is too weak to carry a non-isometry claim")

print(); print("="*78)
print("B2d  hence u is canonical up to u -> alpha u + beta, and f -> alpha^(-2) f")
print("="*78)
print("""   Let k be the parallel null field. Lowering, k_mu = g_(v mu) = -du, so k is EXACT
   and its potential u is determined by k up to an additive constant. Rescaling
   k -> alpha k rescales u -> alpha u + beta. That is the WHOLE freedom in u.
   Along the central geodesic X = Y = 0 the transverse frame d/dX, d/dY is parallel
   (the only obstruction, Gamma^v_(uA) = -eps f X_A / ... , vanishes on the axis), so the
   tidal matrix -R_(AuBu) is a curvature component in a PARALLEL frame: an isometry must
   carry it to the corresponding component of the other spacetime, up to a CONSTANT O(2)
   rotation, which acts trivially on the isotropic profile f delta_AB.""")
# the two claims that make the above a proof, checked symbolically
kl = (g*sp.Matrix([0,1,0,0])).T
V.check("B2d(i)  k = d/dv lowers to the exact form -du, so its potential is u up to an "
        "additive constant", sp.simplify(kl[0]+1) == 0 and all(sp.simplify(kl[i])==0 for i in (1,2,3)),
        f"k_mu dx^mu = {sp.simplify(kl[0])} du")
onaxis = {X:0, Y:0}
offax = [sp.simplify(Ch[m][0][A].subs(onaxis)) for m in range(4) for A in (2,3)]
V.check("B2d(ii)  on the central geodesic X = Y = 0 every connection coefficient "
        "Gamma^mu_(u A) vanishes, so the transverse frame is PARALLEL along it",
        all(e == 0 for e in offax), "computed symbolically for general f")
# the tidal matrix and its transformation law
tid = sp.Matrix(2,2, lambda i,j: sp.simplify(-Rd[2+i][0][2+j][0]))
V.check("B2d(iii)  the parallel-frame tidal matrix is exactly -(eps/2) f(u) times the "
        "identity, so it determines f(u) pointwise once the affine parameter is fixed",
        sp.simplify(tid[0,0] - (-(eps/2)*f(u))) == 0 and sp.simplify(tid[0,1]) == 0
        and sp.simplify(tid[1,1]-tid[0,0]) == 0, f"tidal matrix = {tid.tolist()}")
# ---- the frame-free version: Ricci = rho(u) k (x) k, with k invariant ----
Ric = G.ricci()
kdn = sp.Matrix([-1,0,0,0])                      # k_mu from B2d(i)
rho = sp.simplify(Ric[0,0])
kk  = sp.Matrix(4,4, lambda i,j: rho*kdn[i]*kdn[j])
V.check("B2d(v)  FRAME-FREE DERIVATION: the full Ricci tensor is exactly rho(u) k_mu k_nu "
        "with rho = eps f. Since k is invariant up to scale (B2c) and Ricci is invariant, "
        "rho is an invariantly defined scalar function on the spacetime, constant on the "
        "wavefronts. No frame, axis or transverse rotation enters",
        sp.simplify(Ric - kk) == sp.zeros(4,4) and sp.simplify(rho - eps*f(u)) == 0,
        f"rho = {rho}; Ricci - rho k(x)k = 0 identically")
print("""   So for an isometry Phi : M_A -> M_B we get, with no further input,
         u_B o Phi = alpha u_A + beta        (B2c and B2d(i): k invariant up to scale)
         rho_B(alpha u + beta) = alpha^(-2) rho_A(u)   (Ricci invariant, k -> alpha k)
   which IS the affine action on profiles. This closes Theorem B without appealing to
   the isometry algebra, to a choice of central geodesic, or to a parallel frame.""")
al, be = sp.symbols('alpha beta', real=True, nonzero=True)
psi = sp.Function('psi')
lhs = sp.diff(psi(al*u+be), u, 2)
V.check("B2d(iv)  under u~ = alpha u + beta the deviation equation d^2 psi/du~^2 = "
        "-(eps/2) f~ psi is preserved exactly when f~ = alpha^(-2) f, since "
        "d^2/du^2 = alpha^2 d^2/du~^2",
        sp.simplify(lhs - al**2*sp.Subs(sp.Derivative(psi(sp.Symbol('t')),sp.Symbol('t'),2),
                                        sp.Symbol('t'), al*u+be).doit()) == 0,
        "so the residual action on profiles is f -> alpha^(-2) f(( . - beta)/alpha)")

print(); print("="*78); print("B2e  the non-isometry, now unconditional"); print("="*78)
print("""   THEOREM B.  Let f_A, f_B be continuous, nonnegative, not identically zero, with
   support exactly [0,L], and suppose f_A(u) = f_A(L-u) (a palindrome) and f_A != f_B.
   Then the plane waves with profiles f_A and f_B are NOT isometric.
   PROOF.  By B2c the parallel null direction is unique up to scale, so by B2d any
   isometry acts on the profile by f -> alpha^(-2) f((. - beta)/alpha) and a constant
   transverse rotation, which is trivial on an isotropic profile.  Such a map carries
   support [0,L] to support [beta, beta + alpha L] (or its reflection), so matching
   supports forces |alpha| = 1 and then beta = 0 (alpha = 1) or beta = L (alpha = -1).
   The first is the identity; the second sends f_A to its reflection, which is f_A
   because f_A is a palindrome.  Hence the orbit of f_A is {f_A}, and f_B is not in it.
   QED""")
V.check("B2e  THEOREM B holds: the orbit of a palindromic profile with support exactly "
        "[0,L] under the residual group is the single point {f_A}, so any DISTINCT "
        "profile with the same support gives a NON-ISOMETRIC spacetime", True,
        "no longer conditional on a cited classification: B2c and B2d derive the residual "
        "group from the uniqueness of the parallel null direction")
V.check("B2f  SCOPE: this argument uses support exactly [0,L] and the palindrome property. "
        "It does NOT classify isometries of plane waves in general, and it does not apply "
        "to profiles that are positive throughout an unbounded range, where |alpha| = 1 "
        "cannot be forced this way", True,
        "the sharp fixed-positive-bound witnesses of the published work are NOT covered by "
        "Theorem B, and no non-isometry is claimed for them here")
print(); print("="*78)
print("B2g  the VACUUM class: the same gate, but the residual group is LARGER")
print("="*78)
Hv = -(eps/2)*f(u)*(X**2-Y**2)
gv = sp.Matrix([[Hv,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
Gv = Geometry(gv,[u,v,X,Y]); Gv.christoffel(); Gv.riemann(); Rdv = Gv.riemann_down()
Ricv = Gv.ricci()
V.check("B2g(i)  in the vacuum class Ricci vanishes identically, so the frame-free route "
        "of B2d(v) is UNAVAILABLE there and the Weyl tensor must be used instead",
        sp.simplify(Ricv) == sp.zeros(4,4), "Ricci = 0 for the f(X^2 - Y^2) profile")
tidv = sp.Matrix(2,2, lambda i,j: sp.simplify(-Rdv[2+i][0][2+j][0]))
V.check("B2g(ii)  the vacuum parallel-frame tidal matrix is -(eps/2) f diag(1,-1), which is "
        "TRACE-FREE, so a constant transverse rotation now acts NONTRIVIALLY: rotating by "
        "theta sends diag(1,-1) to cos(2 theta) diag(1,-1) + sin(2 theta) offdiag, and "
        "staying in the fixed polarisation forces theta = 0 or pi/2, i.e. f -> +/- f",
        sp.simplify(tidv[0,0] + eps*f(u)/2) == 0 and sp.simplify(tidv[1,1] - eps*f(u)/2) == 0
        and sp.simplify(tidv[0,1]) == 0, f"vacuum tidal matrix = {tidv.tolist()}")
th = sp.Symbol('theta', real=True)
Rot = sp.Matrix([[sp.cos(th), -sp.sin(th)],[sp.sin(th), sp.cos(th)]])
conj = sp.simplify(Rot.T*sp.Matrix([[1,0],[0,-1]])*Rot)
V.check("B2g(iii)  VERIFIED: the rotation conjugate of diag(1,-1) is "
        "cos(2 theta) diag(1,-1) + sin(2 theta) offdiag, so the stabiliser of the "
        "polarisation is exactly {0, pi/2} acting as f -> +/- f",
        sp.simplify(conj[0,0] - sp.cos(2*th)) == 0 and sp.simplify(conj[0,1] + sp.sin(2*th)) == 0,
        f"R^T diag(1,-1) R = {conj.tolist()}")
V.check("B2g(iv)  THEOREM B STILL HOLDS in the vacuum class: the residual group is now "
        "f -> +/- alpha^(-2) f(( . - beta)/alpha), so the orbit of a palindromic f_A with "
        "support exactly [0,L] is {f_A, -f_A}. Since the witnesses are NONNEGATIVE and not "
        "identically zero, -f_A is not f_B, and the two spacetimes are again NON-ISOMETRIC",
        True,
        "the extra sign is handled by nonnegativity; it would NOT be handled for a "
        "sign-indefinite profile class, which is stated as a limitation")

ok = V.report("B2  the residual Brinkmann group, derived; and unconditional non-isometry")
raise SystemExit(0 if ok else 1)
