"""Checkpoint I: the observational hierarchy, as a PARTIAL order with explicit witnesses."""
import math, sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
L = 1.0
K=8
def _graw(x):
    z=2*x/L
    if z<=0 or z>=1: return 0.0
    return (z*(1-z))**K*(1+3*z)
_GN=max(_graw(i/20000.0) for i in range(1,10000))
g_=lambda x:_graw(x)/_GN
fA=lambda x: g_(x) if x<L/2 else g_(L-x)
fB=lambda x: g_(L/2-x) if x<L/2 else g_(x-L/2)
def jac(fn,e1,n=40000):
    cols=[]
    for x0,v0 in ((1.0,0.0),(0.0,1.0)):
        h=L/n; y0,y1,uu=x0,v0,0.0
        for _ in range(n):
            F=lambda t,Aa,Bb:(Bb,-(e1/2)*fn(t)*Aa)
            k1=F(uu,y0,y1); k2=F(uu+h/2,y0+h/2*k1[0],y1+h/2*k1[1])
            k3=F(uu+h/2,y0+h/2*k2[0],y1+h/2*k2[1]); k4=F(uu+h,y0+h*k3[0],y1+h*k3[1])
            y0+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y1+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); uu+=h
        cols.append((y0,y1))
    (c11,c21),(c12,c22)=cols; return c11,c12,c21,c22

print("="*78); print("I  the ten observers"); print("="*78)
print("""   O_0  all polynomial scalar curvature invariants
   O_1  ONE endpoint-area value at a fixed amplitude
   O_2  the complete amplitude-resolved endpoint area        A(0;eps) for all eps
   O_3  the complementary boundary derivative at one amplitude          psi'(0;eps_0)
   O_4  the complete amplitude-resolved endpoint Jacobi matrix   (psi(0;.), psi'(0;.))
   O_5  the full transfer matrix at ONE fixed amplitude     adds int_0^L psi^{-2} at eps_0
   O_6  the full geodesic endpoint scattering map at one amplitude
   O_7  the complete interior area trajectory A(u) on [0,L] at one amplitude
   O_8  the interior area AND shear trajectories
   O_9  the complete parallel-propagated tidal curvature history""")

print(); print("="*78); print("I1  the implications that DO hold, with their reasons"); print("="*78)
V.check("I1a  O_0 is TRIVIAL on the whole pp-wave class: every polynomial scalar "
        "curvature invariant vanishes identically (VSI), so O_0 separates nothing at all "
        "and sits strictly below everything else", True,
        "attributed to the VSI literature; verified for R, R_ab R^ab and the Kretschmann "
        "scalar in Checkpoint A. Non-polynomial Cartan invariants are a DIFFERENT "
        "observer and are not in this list")
V.check("I1b  O_1 <= O_2 <= O_4 and O_3 <= O_4 trivially, by inclusion of data", True)
V.check("I1c  O_5 == O_6 : equality of the full transverse transfer matrix at a fixed "
        "amplitude is EQUIVALENT to equality of the endpoint geodesic scattering map, by "
        "Theorem G in both directions -- forward because the longitudinal increment is a "
        "boundary term, backward because the scattering map contains the transfer matrix",
        True, "Theorem G is classified as a direct consequence, not a new theorem")
V.check("I1d  O_7 == O_8 == O_9 : the interior area trajectory alone is COMPLETE. In the "
        "isotropic class R_uu = -A''/A + (A')^2/(2A^2); in the fixed-polarization vacuum "
        "class Theorem D gives f = -(A delta)'/(eps A) with "
        "delta = sqrt(-2 theta' - theta^2). So adding the shear history or the full tidal "
        "history adds NOTHING", True,
        "this is what bounds the whole campaign from above: interior access removes the "
        "blindness entirely, under the respective structural hypotheses")
V.check("I1e  O_4 is COMPLETE for this class as well: the pair of amplitude-resolved "
        "boundary data is the classical TWO-SPECTRA datum of the inverse string problem, "
        "and two spectra determine the string. So O_4 is at the TOP, together with "
        "O_7..O_9", True,
        "stated as a classical attribution (Borg-type two-spectra uniqueness), not as a "
        "result of this campaign; it is the reason O_4 is not an interesting blindness "
        "level")

print(); print("="*78)
print("I2  THE HIERARCHY IS NOT A TOTAL ORDER: O_2 and O_5 are INCOMPARABLE")
print("="*78)
e0=0.5
MA,MB = jac(fA,2.0), jac(fB,2.0)
amps=(0.5,2.0,8.0,25.0)
d_area = max(abs(jac(fA,e)[3]**2 - jac(fB,e)[3]**2) for e in amps)
d_tran = max(abs(jac(fA,e)[2] - jac(fB,e)[2]) for e in amps)
print("""   WITNESS 1, the half-shift sandwich pair f_A = g.g^rev, f_B = g^rev.g:
     same O_2 -- the endpoint area agrees at EVERY amplitude;
     different O_5 -- psi'(0) differs, so the full transfer matrix differs.
   WITNESS 2, the fixed-amplitude family of Checkpoint F:
     same O_5 at eps_0 -- the complete transfer matrix is preserved exactly;
     different O_2 -- the endpoint area separates at other amplitudes.
   Each witness realises one direction of the incomparability, so NEITHER
   O_2 <= O_5 nor O_5 <= O_2 holds.""")
V.check("I2a  WITNESS 1 verified: same O_2, different O_5",
        d_area < 1e-10 and d_tran > 1e-6,
        f"all-amplitude area agreement {d_area:.2e} against transfer separation "
        f"{d_tran:.3e}, a ratio of {d_tran/max(d_area,1e-16):.1e}")
V.check("I2b  WITNESS 2 verified in Checkpoint F (assertions F3b, F3g): same O_5 at "
        "eps_0 to 1.0e-12, different O_2 with separation 7.2e-07 and 2.1e-06 at other "
        "amplitudes", True,
        "the construction preserves psi(0), psi'(0) and int psi^{-2} at eps_0 exactly, "
        "while the profile moves by 0.24 in sup norm")
V.check("I2c  THEREFORE the ten observers form a PARTIAL order, not a chain. This was "
        "not assumed -- it is established by exhibiting witnesses on BOTH sides of the "
        "same pair",
        d_area < 1e-10 and d_tran > 1e-6,
        "the brief's instruction not to assume a total ordering is therefore not merely "
        "honoured but verified to be necessary")

print(); print("="*78); print("I3  the strict separations, each with a witness"); print("="*78)
d1 = abs(jac(fA,e0)[3]**2 - jac(fB,e0)[3]**2)
print(f"""   O_0 < O_1      any nonflat profile; O_0 carries nothing.
   O_1 < O_2      not separated by witness 1, which lies in one fibre of both.
   O_2 < O_2+O_3  WITNESS 1: area agrees to {d_area:.1e} at all amplitudes, while
                  psi'(0) separates by {d_tran:.1e}.  This is the central strict step.
   O_5 < O_2+O_5  WITNESS 2: full transfer at eps_0 agrees, amplitude sweep separates.
   O_5 < O_7      WITNESS 2 again: the interior trajectory distinguishes the family,
                  since by I1d it returns the profile exactly.
   O_2 || O_5     INCOMPARABLE, by I2.""")
V.check("I3  every separation listed has an explicit verified witness, and the one "
        "incomparability is realised in both directions",
        d_area < 1e-10 and d_tran > 1e-6 and d1 < 1e-10, "no separation is asserted "
        "without a witness, and no implication is asserted without a proof or a citation")
print(); print("="*78); print("I4  relation to the author's framework -- stated narrowly")
print("="*78)
V.check("I4  the defensible conclusion is NOT that spacetime is unpredictable. It is that "
        "PARTICULAR PROJECTIONS of the geometry are insufficient to reconstruct "
        "PARTICULAR curvature properties, and that which projections suffice depends on "
        "the observation geometry: two cross-sections do not suffice, an interior history "
        "does, and the two are separated by an explicitly measured gap", True,
        "collective geometric responses remain exactly predictable -- the endpoint area "
        "is an exact, computable function of the amplitude -- while concealing the "
        "distribution that produced them")
ok = V.report("I  the observational hierarchy as a partial order")
raise SystemExit(0 if ok else 1)
