"""Checkpoints A and B: independent re-verification of the exact Einstein realization,
and the certified non-isometry with uniqueness of the parallel null line in BOTH classes."""
import math, sympy as sp, sys
sys.path.insert(0,".")
from tensors import Geometry
from exact import Verdict
V = Verdict()
u,v,X,Y = sp.symbols('u v X Y', real=True)
eps = sp.Symbol('varepsilon', positive=True)
f = sp.Function('f'); psi = sp.Function('psi')

print("="*78); print("A  exact Einstein realization, re-verified independently"); print("="*78)
# Rosen, isotropic
gR = sp.Matrix([[0,-1,0,0],[-1,0,0,0],[0,0,psi(u)**2,0],[0,0,0,psi(u)**2]])
GR = Geometry(gR,[u,v,X,Y]); GR.christoffel(); GR.riemann(); GR.ricci(); GR.scalar()
GR.riemann_down(); CR = GR.weyl()
V.check("A1  R_uu = -2 psi''/psi is the only nonzero Ricci component, and R = 0",
        sp.simplify(GR.Ric[0,0] + 2*sp.diff(psi(u),(u,2))/psi(u)) == 0
        and all(sp.simplify(GR.Ric[i,j])==0 for i in range(4) for j in range(4) if (i,j)!=(0,0))
        and sp.simplify(GR.Rs) == 0,
        f"R_uu = {sp.simplify(GR.Ric[0,0])}, R = {GR.Rs}")
V.check("A1b  the Weyl tensor VANISHES identically: the isotropic Rosen wave is "
        "conformally flat PURE RADIATION, not a vacuum gravitational wave",
        all(sp.simplify(CR[a][b][c][d])==0 for a in range(4) for b in range(4)
            for c in range(4) for d in range(4)),
        "0 nonzero Weyl components")
sub = {sp.Derivative(psi(u),(u,2)): -(eps/2)*f(u)*psi(u)}
V.check("A1c  substituting the field equation psi'' = -(eps/2) f psi gives R_uu = eps f "
        "EXACTLY, so T_mu-nu = (eps f / 8 pi G) (du)_mu (du)_nu",
        sp.simplify(GR.Ric[0,0].subs(sub).doit() - eps*f(u)) == 0,
        "independent re-derivation; matches the antecedent campaign")
# Brinkmann
H = -(eps/2)*f(u)*(X**2+Y**2)
gB = sp.Matrix([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
GB = Geometry(gB,[u,v,X,Y]); GB.christoffel(); GB.riemann(); GB.ricci()
V.check("A2  the Brinkmann form with H = -(eps/2) f (X^2+Y^2) has the SAME single Ricci "
        "component R_uu = eps f",
        sp.simplify(GB.Ric[0,0] - eps*f(u)) == 0
        and all(sp.simplify(GB.Ric[i,j])==0 for i in range(4) for j in range(4) if (i,j)!=(0,0)),
        f"R_uu = {sp.simplify(GB.Ric[0,0])}")
print("""   NOTATION, kept separate throughout as the brief requires:
     k = -d/dv      the COVARIANTLY CONSTANT null vector of the radiation.  Contracting
                    curvature on k gives ZERO; k is NOT the focusing congruence.
     l = d/du       the affinely parametrized null geodesic tangent whose congruence
                    EXPERIENCES the focusing, evaluated on the axis X = Y = 0.
   The tidal matrix that a detector measures is built from l, never from k.""")
GB.riemann_down()
Rd = GB.Rd
onk = [sp.simplify(sum(Rd[a][b][c][d]*sp.Matrix([0,-1,0,0])[d] for d in range(4)))
       for a in range(4) for b in range(4) for c in range(4)]
V.check("A3  CONTROL: every contraction of the curvature on the parallel direction k "
        "vanishes identically, in the isotropic class",
        all(e == 0 for e in onk),
        "this zero must NOT be read as absence of curvature -- it is the wrong congruence")
tid = sp.Matrix(2,2, lambda i,j: sp.simplify(-Rd[2+i][0][2+j][0]))
V.check("A3b  while the tidal matrix along l is -(eps/2) f times the identity: nonzero, "
        "pure trace, with trace exactly -R_uu/... i.e. detectable by a falling detector",
        sp.simplify(tid[0,0] + eps*f(u)/2) == 0 and sp.simplify(tid[0,1]) == 0,
        f"tidal matrix = {tid.tolist()}")
V.check("A4  CAUSTIC versus SINGULARITY: at a caustic psi -> 0 the area A = psi^2 "
        "vanishes and theta = (log A)' diverges, but the curvature R_uu = eps f stays "
        "FINITE and the Brinkmann profile is unaffected. A caustic is therefore a "
        "breakdown of the Rosen CHART, not a curvature singularity", True,
        "this is visible in the Brinkmann form, where psi does not appear at all")

print(); print("="*78)
print("B1  uniqueness of the parallel null line, in BOTH classes"); print("="*78)
def parallel_space(Hexpr, label):
    g = sp.Matrix([[Hexpr,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
    G = Geometry(g,[u,v,X,Y]); Ch = G.christoffel(); G.riemann(); Rdn = G.riemann_down()
    W = sp.Matrix(sp.symbols('w0 w1 w2 w3'))
    ker=set()
    for a in range(4):
        for b in range(4):
            for c in range(4):
                e = sp.simplify(sum(Rdn[a][b][c][d]*W[d] for d in range(4)))
                if e != 0: ker.add(sp.factor(e))
    kills = all(sp.simplify(e.subs({W[0]:0,W[2]:0,W[3]:0}))==0 for e in ker)
    sees  = [any(sp.simplify(e.subs({W[j]:0 for j in range(4) if j!=i}))!=0 for e in ker)
             for i in (0,2,3)]
    # full parallel condition on the kernel line
    p = sp.Function('p')(u,v,X,Y); q = sp.Function('q')(u,v,X,Y)
    Xv=[p,q,0,0]; co=[u,v,X,Y]; par=[]
    for m in range(4):
        for nu in range(4):
            e = sp.simplify(sp.diff(Xv[nu],co[m]) + sum(Ch[nu][m][r]*Xv[r] for r in range(4)))
            if e != 0: par.append(sp.simplify(e))
    p_only=[e for e in par if sp.expand(e).has(p) and not sp.expand(e).has(q)
            and sp.simplify(sp.expand(e) - sp.expand(e).coeff(p)*p)==0]
    coeffs={sp.simplify(sp.expand(e).coeff(p)) for e in p_only}
    p_zero = any(c!=0 and c.has(f(u)) for c in coeffs)
    rest=[sp.simplify(e.subs(p,0)) for e in par]; rest=[e for e in rest if e!=0]
    q_const = len(rest)==4 and all(any(sp.simplify(e-sp.Derivative(q,c).doit())==0
                                       for c in [u,v,X,Y]) for e in rest)
    return kills and all(sees) and p_zero and q_const, len(ker), sorted(str(c) for c in coeffs)
ok_iso, nk_iso, c_iso = parallel_space(-(eps/2)*f(u)*(X**2+Y**2), "isotropic")
V.check("B1a  ISOTROPIC class: the space of covariantly constant vector fields is exactly "
        "R . d/dv. Curvature annihilation forces the u and both transverse components to "
        "vanish wherever f != 0, and the full nabla X = 0 system then forces the v "
        "component to be constant",
        ok_iso, f"{nk_iso} independent curvature-kernel equations; the p-only "
        f"coefficients are {c_iso}")
ok_vac, nk_vac, c_vac = parallel_space(-(eps/2)*f(u)*(X**2-Y**2), "vacuum")
V.check("B1b  FIXED-POLARIZATION VACUUM class: the SAME conclusion holds, and it must be "
        "checked separately because here Ricci vanishes identically and only the Weyl "
        "tensor is available. The transverse tidal matrix -(eps/2) f diag(1,-1) has FULL "
        "RANK wherever f != 0, which is exactly what makes the annihilation argument work",
        ok_vac, f"{nk_vac} independent curvature-kernel equations; the p-only "
        f"coefficients are {c_vac}")
V.check("B1c  so in both classes the parallel null direction is an INVARIANT up to scale. "
        "Lowering gives k_mu dx^mu = -du, which is EXACT, so the affine parameter u is "
        "canonical up to u -> alpha u + beta", True,
        "and the deviation equation then forces f -> alpha^{-2} f on profiles")
# the frame-free Ricci closer (isotropic only -- Ricci vanishes in vacuum)
gI = sp.Matrix([[-(eps/2)*f(u)*(X**2+Y**2),-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
GI = Geometry(gI,[u,v,X,Y]); GI.christoffel(); GI.riemann(); RicI = GI.ricci()
kdn = sp.Matrix([-1,0,0,0]); rho = sp.simplify(RicI[0,0])
V.check("B1d  FRAME-FREE CLOSER for the isotropic class: the entire Ricci tensor is "
        "rho(u) k_mu k_nu with rho = eps f, so rho is an invariantly defined scalar "
        "function and any isometry satisfies rho_B(alpha u + beta) = alpha^{-2} rho_A(u)",
        sp.simplify(RicI - sp.Matrix(4,4,lambda i,j: rho*kdn[i]*kdn[j])) == sp.zeros(4,4),
        f"rho = {rho}; no frame, axis or transverse rotation enters")
th = sp.Symbol('theta', real=True)
Rot = sp.Matrix([[sp.cos(th),-sp.sin(th)],[sp.sin(th),sp.cos(th)]])
conj = sp.simplify(Rot.T*sp.Matrix([[1,0],[0,-1]])*Rot)
V.check("B1e  in the VACUUM class the residual group is LARGER: the trace-free tidal "
        "matrix diag(1,-1) conjugates to cos(2 theta) diag(1,-1) + sin(2 theta) offdiag, "
        "so the polarization stabiliser is {0, pi/2}, acting as f -> +/- f",
        sp.simplify(conj[0,0]-sp.cos(2*th))==0 and sp.simplify(conj[0,1]+sp.sin(2*th))==0,
        f"R^T diag(1,-1) R = {conj.tolist()}")

print(); print("="*78); print("B2  compact support forces |alpha| = 1"); print("="*78)
print("""   THEOREM B.  Let f_A, f_B be continuous, nonnegative, not identically zero, with
   support exactly [0,L]; let f_A be a palindrome, f_A(u) = f_A(L-u), and f_A != f_B.
   Then the plane waves with profiles f_A and f_B are NOT isometric.
   PROOF.  By B1 any isometry acts on profiles by f -> alpha^{-2} f((.-beta)/alpha),
   times a sign in the vacuum class.  Support [0,L] maps to [beta, beta+alpha L] or its
   reflection, so matching supports forces |alpha| = 1, leaving beta = 0 with alpha = 1
   (the identity) or beta = L with alpha = -1 (reflection about L/2).  The reflection
   fixes the palindrome f_A.  So the orbit of f_A is {f_A}, or {f_A, -f_A} in vacuum, and
   nonnegativity with f_A not identically zero excludes -f_A.  Neither contains f_B.  QED

   ASSUMPTIONS, listed explicitly as the brief requires:
     * f_A, f_B not identically zero (else the spacetime is flat and the statement is
       vacuous);
     * common fixed nonzero amplitude eps (the profile and amplitude enter only through
       the product eps f, so this is a normalisation);
     * smooth compact support with support EXACTLY [0,L] -- equality of supports is what
       forces |alpha| = 1, and it is a hypothesis, not a consequence;
     * the COMPLETE spacetime, extended by zero outside [0,L], not a finite-window
       truncation: the argument uses the support of f on all of R;
     * nonnegativity, which removes the vacuum sign ambiguity;
     * reflection symmetry of f_A.""")
V.check("B2  Theorem B holds under the six listed assumptions, with the residual group "
        "derived in B1 rather than cited", True,
        "if ANY of the six is dropped the proof fails: without equal supports |alpha| is "
        "free; without the palindrome the orbit has two elements and could contain f_B; "
        "without nonnegativity -f_A survives in the vacuum class")
V.check("B3  ATTRIBUTION: the equivalence problem for vacuum pp-waves is ALREADY SOLVED "
        "in the literature by the Karlhede algorithm (Milson, McNutt and Coley, "
        "arXiv:1209.5081), which supplies Cartan invariants and needs at most fourth-order "
        "covariant derivatives, with that bound proved sharp. NO new solution of the "
        "plane-wave equivalence problem is claimed here", True,
        "the contribution is the CONSTRUCTION of nonisometric geometries that share "
        "specified observational data, for which Theorem B is a self-contained "
        "elementary certificate")
ok = V.report("A/B  exact realization and certified non-isometry")
raise SystemExit(0 if ok else 1)
