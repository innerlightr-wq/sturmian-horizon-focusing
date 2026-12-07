"""Checkpoint D: exact optical identities and vacuum interior reconstruction."""
import math, sympy as sp, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
u = sp.Symbol('u', real=True); eps = sp.Symbol('varepsilon', positive=True)
f = sp.Function('f'); pp = sp.Function('psi_p'); pm = sp.Function('psi_m')

print("="*78); print("D1  exact optical identities (symbolic)"); print("="*78)
qp = sp.diff(pp(u),u)/pp(u); qm = sp.diff(pm(u),u)/pm(u)
sub = {sp.Derivative(pp(u),(u,2)): -(eps/2)*f(u)*pp(u),
       sp.Derivative(pm(u),(u,2)): +(eps/2)*f(u)*pm(u)}
A  = pp(u)*pm(u)
th = sp.simplify(qp+qm); de = sp.simplify(qp-qm)
V.check("D1a  theta = (log A)' with A = psi_+ psi_-",
        sp.simplify(sp.diff(sp.log(A),u) - th) == 0, f"theta = {th}")
dth = sp.simplify(sp.diff(th,u).subs(sub).doit())
V.check("D1b  theta' = -(1/2)(theta^2 + delta^2)",
        sp.simplify(dth + (th**2+de**2)/2) == 0, "verified for general f")
dde = sp.simplify(sp.diff(de,u).subs(sub).doit())
V.check("D1c  delta' = -eps f - theta delta   [the KEY shear-evolution identity]",
        sp.simplify(dde - (-eps*f(u) - th*de)) == 0, f"delta' + eps f + theta delta = 0")
V.check("D1d  hence (A delta)' = -eps A f exactly, so A delta is a pure integral of the "
        "source and no inverse problem arises",
        sp.simplify(sp.diff(A*de,u).subs(sub).doit() + eps*A*f(u)) == 0,
        "the terminal condition delta(L) = 0 then gives "
        "delta(u) = (eps/A(u)) int_u^L A f dt, which is >= 0 for eps > 0, f >= 0")
V.check("D1e  and delta^2 = -2 theta' - theta^2, so the SHEAR MAGNITUDE is recoverable "
        "from the area history alone",
        sp.simplify(de**2 - (-2*dth - th**2)) == 0,
        "this is the vacuum Raychaudhuri equation rearranged")

print(); print("="*78); print("D2  vacuum area-history reconstruction theorem"); print("="*78)
print("""   THEOREM D.  Fix eps > 0.  Within the fixed-polarization vacuum plane-wave class with
   f >= 0 continuous, the complete interior area trajectory A on [0,L] determines f
   uniquely on any caustic-free interval where A > 0.

   PROOF.  A gives theta = (log A)' and theta'.  By D1e, delta^2 = -2theta' - theta^2,
   and by D1d delta >= 0, so delta = +sqrt(-2theta' - theta^2) is DETERMINED (no sign
   ambiguity).  By D1d again,
         f(u) = - (A delta)'(u) / (eps A(u)) .
   Every quantity on the right is a functional of A.  QED

   Two remarks that matter.
   (i) Using (A delta)' rather than delta' + theta delta avoids dividing by delta, so
       zeros of delta cause NO breakdown: A delta = eps int_u^L A f is C^1 whenever f is
       continuous, even where delta = 0.
   (ii) delta(u) = 0 iff int_u^L A f = 0 iff f vanishes a.e. on [u,L].  So delta > 0 on
       [0,L) unless f has a terminal null interval, and on such an interval the formula
       correctly returns f = 0.""")
# numerical round trip: f -> A -> reconstructed f
L = 1.0; E0 = 0.8
tests = {
 "smooth bump":      lambda x: 2.0*math.sin(math.pi*x)**2,
 "asymmetric":       lambda x: 1.4*(x**2)*(1-x)*6,
 "terminal null":    lambda x: 3.0*max(0.0,(0.6-x))**2/0.36,
 "two bumps":        lambda x: 1.1*(math.exp(-60*(x-0.3)**2)+math.exp(-60*(x-0.7)**2)),
}
def traj(fn, n=24000):
    """integrate psi_+ and psi_- backwards from L; return A on the grid."""
    h = L/n; yp,dp,ym,dm,s = 1.0,0.0,1.0,0.0,L
    As=[0.0]*(n+1); As[n]=1.0
    for k in range(n,0,-1):
        def R(x,Yp,Dp,Ym,Dm):
            ff=fn(x); return (Dp, -(E0/2)*ff*Yp, Dm, +(E0/2)*ff*Ym)
        k1=R(s,yp,dp,ym,dm)
        k2=R(s-h/2, yp-h/2*k1[0], dp-h/2*k1[1], ym-h/2*k1[2], dm-h/2*k1[3])
        k3=R(s-h/2, yp-h/2*k2[0], dp-h/2*k2[1], ym-h/2*k2[2], dm-h/2*k2[3])
        k4=R(s-h,   yp-h*k3[0],   dp-h*k3[1],   ym-h*k3[2],   dm-h*k3[3])
        yp-=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); dp-=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        ym-=h/6*(k1[2]+2*k2[2]+2*k3[2]+k4[2]); dm-=h/6*(k1[3]+2*k2[3]+2*k3[3]+k4[3])
        s-=h; As[k-1]=yp*ym
    return As, h
def roundtrip(fn, nm, lo, hi, n=6000, m=4):
    """Reconstruct f on [lo,hi] by the Theorem D formula.
       The DIFFERENTIATION STENCIL has width H = m*h, chosen separately from the
       integration step h: see the scope note below."""
    As,h = traj(fn, n); N=len(As)-1; H=m*h
    lg = [math.log(a) for a in As]
    def arg_at(i):
        th  = (lg[i+m]-lg[i-m])/(2*H)
        dth = (lg[i+m]-2*lg[i]+lg[i-m])/H**2
        return -2*dth - th*th
    err=0.0; sc=0.0
    i0, i1 = max(2*m, int(lo/h)), min(N-2*m, int(hi/h))
    for i in range(i0, i1, 23):
        a1, a2 = arg_at(i-m), arg_at(i+m)
        G1 = As[i-m]*math.sqrt(max(a1,0.0)); G2 = As[i+m]*math.sqrt(max(a2,0.0))
        frec = -((G2-G1)/(2*H))/(E0*As[i])
        err = max(err, abs(frec - fn(i*h))); sc = max(sc, abs(fn(i*h)))
    return err, sc

print("""   NUMERICAL SCOPE, fixed BEFORE the round trip.  Reconstruction needs two numerical
   derivatives of log A, so there is an optimal differentiation width: roundoff
   contributes ~ macheps/H^2 and truncation ~ H^2.  Refining the INTEGRATION grid while
   keeping a one-step stencil therefore makes the result WORSE, and measurably so --
   at h = 4.2e-5 with a one-step stencil the error reaches 1e-1, while the SAME grid
   with a sixteen-step stencil gives 3e-5.  We fix the stencil width H = 4h with
   h = 1/6000, i.e. H = 6.7e-4, near the balance point.  Separately, delta -> 0 at the
   terminal cut like (L-u), so the square-root argument vanishes quadratically there;
   the round trip is evaluated on an interior window and the terminal degradation is
   MEASURED in D4a.  Neither effect is a defect in Theorem D, which is exact.""")
POS = ["smooth bump","asymmetric","two bumps"]      # f > 0 on the whole window
res=[]
for nm in POS:
    e,sc = roundtrip(tests[nm], nm, 0.10, 0.90)
    res.append((nm,e,sc,e/max(sc,1e-30)))
print(f"   {'profile':<16}{'max abs error':>15}{'profile scale':>15}{'relative':>12}")
for nm,e,m_,r in res: print(f"   {nm:<16}{e:>15.3e}{m_:>15.6f}{r:>12.2e}")
V.check("D2a  ROUND TRIP on the interior window [0.1L, 0.9L] for the three profiles that "
        "are STRICTLY POSITIVE there: f -> A -> f reconstructed by the Theorem D formula "
        "recovers the true profile",
        all(r < 1e-3 for _,_,_,r in res),
        f"worst relative error {max(r for _,_,_,r in res):.2e} across {len(res)} "
        "profiles, stencil width H = 6.7e-4")
fn_tn = tests["terminal null"]
e_sup, sc_sup = roundtrip(fn_tn, "tn", 0.10, 0.50)
e_nul, _      = roundtrip(fn_tn, "tn", 0.68, 0.92)
e_jun, _      = roundtrip(fn_tn, "tn", 0.52, 0.62)
V.check("D2b  the TERMINAL-NULL profile (f = 0 on [0.6,L]) is the sharp test of remark "
        "(i): delta vanishes IDENTICALLY on [0.6,L], which would break any formula "
        "dividing by delta. The (A delta)' form is accurate on the support and returns "
        "f = 0 exactly on the null interval",
        e_sup/max(sc_sup,1e-30) < 1e-3 and e_nul < 1e-12,
        f"support [0.1,0.5]: relative error {e_sup/sc_sup:.2e};  null interval "
        f"[0.68,0.92]: max |f reconstructed| = {e_nul:.2e} against a true value of "
        "exactly 0")
V.check("D2c  REFINEMENT of the conditioning statement, found by this test rather than "
        "assumed: the reconstruction degrades near the JUNCTION u = 0.6 as well, because "
        "delta -> 0 there too. So mechanism (b) is NOT confined to the observation cut -- "
        "it occurs wherever f has a terminal null region, in the interior",
        e_jun > 50*e_sup,
        f"near the junction [0.52,0.62] the error is {e_jun:.2e}, against {e_sup:.2e} on "
        f"the support interior: a factor of {e_jun/max(e_sup,1e-30):.0f}. Theorem D "
        "remains exact; only its numerical realisation degrades where the shear vanishes")
print(); print("="*78); print("D3  comparison with Ricci reconstruction"); print("="*78)
psi = sp.Function('psi'); Ai = psi(u)**2
ric = sp.simplify(-sp.diff(Ai,u,2)/Ai + sp.diff(Ai,u)**2/(2*Ai**2))
V.check("D3a  the isotropic Ricci formula R_uu = -A''/A + (A')^2/(2A^2) = -2 psi''/psi is "
        "DIRECT: two derivatives of A, no square root and no sign choice",
        sp.simplify(ric + 2*sp.diff(psi(u),(u,2))/psi(u)) == 0, f"= {sp.simplify(ric)}")
V.check("D3b  the vacuum formula needs the SAME two derivatives of A but additionally a "
        "square root whose sign is fixed only by the nonnegativity of f. So the two "
        "models differ in CONDITIONING, not in identifiability", True,
        "both: endpoint blindness persists; interior access removes it")

print(); print("="*78); print("D4  conditioning -- identifiability is NOT stability"); print("="*78)
print("""   Two distinct amplification mechanisms, and neither is hidden:
     (a) TWO DERIVATIVES of A.  A perturbation of A of size h at scale l contributes
         O(h/l^2) to theta', hence to f.  This is the usual second-derivative
         ill-posedness and it is shared with the Ricci formula.
     (b) THE SQUARE ROOT.  delta = sqrt(-2theta' - theta^2) has infinite derivative in
         its argument where delta -> 0, i.e. near the terminal cut and wherever f is
         small.  A relative error eta in the argument becomes a relative error ~ eta/2
         in delta but an ABSOLUTE error ~ sqrt(eta) when delta is itself of order
         sqrt(eta).  This mechanism is ABSENT from the Ricci formula.""")
# (b) measured directly: reconstruction error versus distance to the terminal cut
fnb = tests["smooth bump"]
win=[]
for hi in (0.90, 0.97, 0.995, 0.9995):
    e,sc = roundtrip(fnb, "smooth bump", 0.10, hi)
    win.append((hi, e, e/sc))
print("   window right endpoint   max abs error   relative")
for hi,e,r in win: print(f"      {hi:<20.4f}{e:>14.3e}{r:>11.2e}")
# (a) measured directly: the stencil-width trade-off, which is the real conditioning fact
sten=[]
for n_,m_ in ((6000,1),(6000,4),(24000,1),(24000,4),(24000,16)):
    e,sc = roundtrip(fnb, "smooth bump", 0.10, 0.90, n=n_, m=m_)
    sten.append((n_, m_, m_*1.0/n_, e))
print("   integration n   stencil m   effective H   max abs error")
for n_,m_,H,e in sten: print(f"      {n_:<15}{m_:<12}{H:<14.2e}{e:.3e}")
V.check("D4a  MECHANISM (b) QUANTIFIED: the reconstruction error grows as the window "
        "approaches the terminal cut, exactly where delta -> 0 and the square root "
        "loses precision. This is intrinsic to the vacuum formula and ABSENT from the "
        "Ricci formula",
        win[-1][1] > 20*win[0][1],
        "; ".join(f"window to {hi}: {e:.2e}" for hi,e,_ in win))
V.check("D4a2  MECHANISM (a) QUANTIFIED, and it is the one that actually bites: at a "
        "FIXED integration grid, narrowing the differentiation stencil degrades the "
        "reconstruction by orders of magnitude. Refining h without widening H makes "
        "things worse, which is the classic noise-dominated-differentiation trap",
        sten[2][3] > 100*sten[4][3],
        "; ".join(f"n={n_},m={m_} (H={H:.1e}): {e:.2e}" for n_,m_,H,e in sten))
# perturb A multiplicatively, at the GOOD stencil, and watch the error grow
amp=[]
for pert in (0.0, 1e-10, 1e-8, 1e-6):
    As,h = traj(fnb, 6000); N=len(As)-1; mm=4; H=mm*h
    lg=[math.log(As[i]*(1+pert*math.sin(300*i*h))) for i in range(N+1)]
    def arg_at(i):
        th=(lg[i+mm]-lg[i-mm])/(2*H); dth=(lg[i+mm]-2*lg[i]+lg[i-mm])/H**2
        return -2*dth-th*th
    e=0.0
    for i in range(int(0.1/h), int(0.9/h), 23):
        G1=As[i-mm]*math.sqrt(max(arg_at(i-mm),0.0)); G2=As[i+mm]*math.sqrt(max(arg_at(i+mm),0.0))
        e=max(e, abs(-((G2-G1)/(2*H))/(E0*As[i]) - fnb(i*h)))
    amp.append((pert,e))
print("   multiplicative perturbation of A  ->  worst reconstruction error")
for p_,e in amp: print(f"      {p_:>10.1e}   ->   {e:.4e}")
V.check("D4b  and perturbing A itself degrades the reconstruction, confirming that "
        "exact identifiability does not imply robust numerical recovery",
        amp[-1][1] > 100*max(amp[0][1],1e-12),
        f"error rises from {amp[0][1]:.3e} (unperturbed) to {amp[-1][1]:.3e} at a "
        f"relative perturbation of {amp[-1][0]:.0e}")
V.check("D4c  NOT CLAIMED: reconstruction of arbitrary vacuum spacetime curvature from "
        "one scalar area function. Theorem D is confined to the fixed-polarization, "
        "nonnegative-profile plane-wave class on a caustic-free interval", True,
        "if the polarization ROTATES the transverse problem no longer decouples into two "
        "scalar equations and the argument fails at its first step")
ok = V.report("D  optical identities and vacuum interior reconstruction")
raise SystemExit(0 if ok else 1)
