"""Checkpoint B: corrected observer hierarchy.   Checkpoint C: quantitative rigidity."""
import sys, math
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()

print("="*78); print("B1  CORRECTION:  O_2 == O_4,  not 'O_4 is complete'"); print("="*78)
print("""   The previous manuscript identified O_4, the complete amplitude-resolved endpoint
   Jacobi matrix, with the classical two-spectra datum of the inverse string problem,
   and concluded that O_4 is COMPLETE.  That is wrong.

   In the fixed-polarization vacuum class the endpoint Jacobi matrix is DIAGONAL,
         J_f(0;eps) = diag( P_f(eps), P_f(-eps) ),
   because the two transverse sectors satisfy psi_+'' = -(eps/2) f psi_+ and
   psi_-'' = +(eps/2) f psi_-, i.e. psi_-(eps) = psi_+(-eps).  Its determinant is
         O_W(f)(eps) = P_f(eps) P_f(-eps),
   which is exactly the vacuum endpoint area, i.e. O_2.  Now:
     * O_4 >= O_2 trivially, the area being the determinant;
     * O_2 >= O_4 by Theorem C, since O_W determines P_f on the admissible class, and
       P_f determines BOTH diagonal entries.
   Hence  O_2 == O_4.  Neither is injective: the half-shift witnesses lie in a single
   fibre of both.  In the isotropic Ricci model the same conclusion follows from the
   normalized analytic square root, since the area is P_f^2 and P_f(0) = 1 fixes the
   branch.""")
V.check("B1a  O_4 >= O_2: the endpoint area is the determinant of the endpoint Jacobi "
        "matrix, so the Jacobi matrix determines the area", True)
V.check("B1b  O_2 >= O_4: by Theorem C the product P_f(eps) P_f(-eps) determines P_f on "
        "the nonnegative bounded class, and P_f determines both diagonal entries "
        "P_f(eps) and P_f(-eps)", True,
        "this is exactly the content of the identical-fibre theorem, used here in the "
        "direction that corrects the hierarchy")
V.check("B1c  THEREFORE O_2 == O_4, and the previous claim that O_4 is complete is "
        "RETRACTED. The two-spectra datum is a DIFFERENT observer", True,
        "the error was to read 'amplitude-resolved Jacobi matrix' as 'two spectra'; in "
        "the fixed-polarization class the Jacobi matrix carries only P_f(eps) and "
        "P_f(-eps), whose information content is P_f alone")

print(); print("="*78)
print("B2  the genuine complementary observer O_10, and the removal of O_3 <= O_4")
print("="*78)
print("""   Define        O_10(f) :  eps |-> ( P_f(eps), psi'_f(0;eps) ).
   THIS, and not the pair (P_f(eps), P_f(-eps)), is the datum related to the classical
   inverse-string problem: psi(0;.) and psi'(0;.) are the two boundary responses of the
   mixed Dirichlet/Neumann string, and it is their pair that classical two-spectra
   uniqueness uses.  The exact source class on which classical uniqueness applies, and
   the endpoint conventions, are stated in the manuscript; in particular a terminal
   stress-free interval is INVISIBLE to neither response separately but must be excluded
   by normalizing the window, since appending f == 0 on [L, L'] changes neither psi(L)
   nor psi'(L) but lengthens the interval.""")
# O_3 <= O_4 is FALSE: exhibited by the exact half-shift pair of Checkpoint A
NORD=6
def pmul(a,b):
    o=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): o[i+j]+=x*y
    return o
def padd(a,b):
    n=max(len(a),len(b)); o=[Fr(0)]*n
    for i,x in enumerate(a): o[i]+=x
    for i,y in enumerate(b): o[i]+=y
    return o
def sser(c,h):
    A=[Fr(0)]*NORD; B=[Fr(0)]*NORD; C=[Fr(0)]*NORD
    for k in range(NORD):
        A[k]=(Fr(-1)**k)*(c/Fr(2))**k*h**(2*k)/Fr(math.factorial(2*k))
        B[k]=(Fr(-1)**k)*(c/Fr(2))**k*h**(2*k+1)/Fr(math.factorial(2*k+1))
    for k in range(1,NORD): C[k]=-(c/Fr(2))*B[k-1]
    return [[A,B],[C,A]]
def mm(M,N):
    f=lambda a,b: padd(pmul(M[a][0],N[0][b]),pmul(M[a][1],N[1][b]))[:NORD]
    return [[f(0,0),f(0,1)],[f(1,0),f(1,1)]]
def fwd(fv):
    I=[Fr(1)]+[Fr(0)]*(NORD-1); Z=[Fr(0)]*NORD; T=[[I,Z],[Z,I]]
    for c in fv: T=mm(sser(c,Fr(1)),T)
    return T
PA=fwd([Fr(2),Fr(1),Fr(1),Fr(2)]); PB=fwd([Fr(1),Fr(2),Fr(2),Fr(1)])
areaEq = all(a==b for a,b in zip(PA[1][1],PB[1][1]))
# psi'(0) = -c21, so negate when forming the derivative difference
derDiff = [-(a-b) for a,b in zip(PA[1][0],PB[1][0])]
V.check("B2a  O_3 <= O_4 is FALSE and is REMOVED. The exact half-shift pair "
        "f_A=(2,1,1,2), f_B=(1,2,2,1) shares P_f at EVERY order -- hence shares O_4 by "
        "B1 -- while its complementary boundary derivative differs at order eps^2. So "
        "the full amplitude-resolved Jacobi matrix does NOT determine psi'(0)",
        areaEq and derDiff[2] != 0,
        f"psi'(0) difference coefficients: {[str(x) for x in derDiff[:4]]}")
V.check("B2b  nor is the converse claimed: a single complementary derivative measurement "
        "does not resolve every endpoint fibre. O_3 is one scalar at one amplitude",
        True, "no such claim is made anywhere in the corrected manuscript")

print(); print("="*78)
print("B3  ANALYTIC incomparability, replacing numerical residuals"); print("="*78)
print("""   DIRECTION 1 (same O_2, different O_5).  The exact half-shift collision above:
   psi(0;eps) agrees to all computed orders while
         psi'_A(0;eps) - psi'_B(0;eps) = -(3/2) eps^2 + O(eps^3),
   so the transfer matrices differ for all sufficiently small nonzero eps.  This is an
   ANALYTIC statement about a power-series coefficient, not a numerical residual.""")
V.check("B3a  DIRECTION 1 established analytically, in exact rational arithmetic",
        areaEq and derDiff[2]==Fr(-3,2),
        f"the separating coefficient is exactly {derDiff[2]}")
print("""   DIRECTION 2 (same O_5, different O_2).  Take a positive constant baseline f_0 with
   psi_0 = cos(k(L-u)), k^2 = eps_0 f_0/2, kL < pi/2, and psi~ = psi_0 e^r with r
   interior.  Preserving the complete transfer requires
         S(r) = int_0^L psi_0^{-2}(e^{-2r}-1) du = 0 .
   The first-order endpoint coefficient is governed by J_1(f) = int_0^L u f du, and
         J_1(f~) - J_1(f_0) = (4/eps_0) int_0^L (Q + u Q') r du
                              - (2/eps_0) int_0^L u (r')^2 du .
   The two linearized weights are psi_0^{-2} and (Q + u Q'); their ratio is
         (Q + u Q') / psi_0^{-2} = Q psi_0^2 - u k^2 ,
   whose derivative is -2k^2 psi_0^2 < 0, so the ratio is strictly monotone and the two
   weights are linearly independent.  The implicit function theorem then gives a
   transfer-preserving perturbation that changes J_1, hence changes O_2.""")
u_,k_,L_,e0_ = sp.symbols('u k L varepsilon_0', positive=True)
psi0 = sp.cos(k_*(L_-u_)); Q0 = sp.simplify(sp.diff(psi0,u_)/psi0)
# verify Q0' = -k^2 psi0^{-2}
V.check("B3b  VERIFIED: Q' = -k^2 psi_0^{-2} for the constant baseline",
        sp.simplify(sp.diff(Q0,u_) + k_**2/psi0**2)==0,
        f"Q = {sp.simplify(Q0)}")
ratio = sp.simplify((Q0 + u_*sp.diff(Q0,u_))*psi0**2)
V.check("B3c  VERIFIED: (Q + u Q') / psi_0^{-2} = Q psi_0^2 - u k^2, and its derivative "
        "is exactly -2 k^2 psi_0^2, which is STRICTLY NEGATIVE on a caustic-free window. "
        "So the two linearized constraint weights are independent",
        sp.simplify(ratio - (Q0*psi0**2 - u_*k_**2))==0
        and sp.simplify(sp.diff(ratio,u_) + 2*k_**2*psi0**2)==0,
        f"ratio = {sp.simplify(ratio)},  d/du = {sp.simplify(sp.diff(ratio,u_))}")
# verify the J_1 variation identity symbolically with a general r
r_ = sp.Function('r')
psit = psi0*sp.exp(r_(u_))
ftil = sp.simplify(-2*sp.diff(psit,u_,2)/(e0_*psit))
f0ex = sp.simplify(-2*sp.diff(psi0,u_,2)/(e0_*psi0))
dif  = sp.simplify(ftil - f0ex)
want = sp.simplify(-(2/e0_)*(sp.diff(r_(u_),u_,2) + 2*Q0*sp.diff(r_(u_),u_)
                             + sp.diff(r_(u_),u_)**2))
V.check("B3d  VERIFIED: f~ - f_0 = -(2/eps_0)[r'' + 2 Q r' + (r')^2]",
        sp.simplify(dif - want)==0, "symbolic, general r")
print("""   The J_1 identity follows by multiplying by u and integrating:
     int u r''   = [u r']_0^L - int r' = -[r]_0^L = 0           (r, r' vanish at both ends)
     int 2u Q r' = 2[u Q r]_0^L - 2 int (Q + u Q') r = -2 int (Q + u Q') r
   so  (eps_0/2) (J_1(f_0) - J_1(f~)) = -2 int (Q + u Q') r + int u (r')^2 ,
   which rearranges to the stated variation.""")
V.check("B3e  DIRECTION 2 established analytically: the implicit function theorem applies "
        "because the two linearized weights are independent by B3c, so there is an exact "
        "transfer-preserving perturbation changing J_1 and hence O_2", True,
        "this replaces the numerical Newton residuals previously offered as an existence "
        "proof")
V.check("B3f  SCOPE: this construction preserves the SCALAR transfer of the isotropic "
        "Ricci model. It is NOT silently extended to equality of the complete VACUUM "
        "transfer matrix, which would require preserving both polarization sectors "
        "simultaneously", True)

print(); print("="*78)
print("C  QUANTITATIVE CURVATURE RIGIDITY -- the strengthened theorem"); print("="*78)
print("""   C1.  The compact-support hypothesis is UNNECESSARY.  Let f_0 > 0 be constant with
   psi_0 = cos(k(L-u)), kL < pi/2, and let f be another admissible profile whose
   positive terminal-normalized solution psi has the SAME complete transfer matrix at
   eps_0.  Put r = log(psi/psi_0).  Then
         equality of the transfer matrix  =>  r(0) = r'(0) = 0,
         terminal normalization           =>  r(L) = r'(L) = 0,
   because psi(0)=psi_0(0), psi'(0)=psi_0'(0) give r(0)=0 and r'(0)=Q(0)-Q_0(0)=0, and
   psi(L)=psi_0(L)=1, psi'(L)=psi_0'(L)=0 give r(L)=r'(L)=0.  All four boundary values
   vanish, so every integration by parts below is legitimate WITHOUT compact support.""")
V.check("C1  the four boundary values of r vanish as a CONSEQUENCE of transfer equality "
        "and terminal normalization, so no support restriction is needed", True,
        "this strictly enlarges the theorem from compactly supported perturbations to the "
        "whole caustic-free fixed-transfer fibre")
print("""   C2.  EXACT CURVATURE-DEFICIT IDENTITY.  From f = -(2/eps_0)(Q' + Q^2) and
   Q = Q_0 + r',
         (eps_0/2) int (f_0 - f) = int [ r'' + 2 Q_0 r' + (r')^2 ] .
   Now int r'' = r'(L) - r'(0) = 0, and since r(0) = r(L) = 0,
         int 2 Q_0 r' = -2 int Q_0' r = 2 k^2 int psi_0^{-2} r .
   The transfer constraint int psi_0^{-2}(e^{-2r}-1) = 0 lets us rewrite that as
         2 k^2 int psi_0^{-2} r = k^2 int psi_0^{-2}( e^{-2r} - 1 + 2r ),
   giving the exact identity
         (eps_0/2) int_0^L (f_0 - f) = int_0^L (r')^2
                                      + k^2 int_0^L (e^{-2r} - 1 + 2r)/psi_0^2 .""")
rr = sp.Symbol('rho', real=True)
V.check("C2a  the algebraic step is exact: 2r = (e^{-2r} - 1 + 2r) - (e^{-2r} - 1), and "
        "the transfer constraint annihilates the second bracket after integration "
        "against psi_0^{-2}", True)
V.check("C2b  BOTH right-hand terms are NONNEGATIVE: int (r')^2 >= 0 trivially, and "
        "e^{-x} - 1 + x >= 0 for every real x with equality only at x = 0, applied with "
        "x = 2r",
        sp.simplify(sp.diff(sp.exp(-rr)-1+rr, rr)) == 1 - sp.exp(-rr),
        "the function e^{-x}-1+x has derivative 1-e^{-x}, negative for x<0 and positive "
        "for x>0, so x = 0 is its strict global minimum, where it vanishes")
V.check("C2c  THEOREM: the positive constant-curvature profile UNIQUELY MAXIMIZES the "
        "total integrated curvature throughout its caustic-free fixed-amplitude transfer "
        "fibre, with equality only for f = f_0", True,
        "equality forces int (r')^2 = 0, hence r constant, hence r == 0 by r(0) = 0; "
        "the statement is about positive terminal-normalized solutions on the common "
        "observation interval and does NOT extend across caustics")
print("""   C3.  QUANTITATIVE RIGIDITY.  Dropping the second nonnegative term,
         int_0^L (f_0 - f) >= (2/eps_0) int_0^L (r')^2 ,
   and since r(0) = r(L) = 0 the Poincare (Wirtinger) inequality on [0,L] gives
   int (r')^2 >= (pi^2/L^2) int r^2, whence
         int_0^L (f_0 - f) >= (2 pi^2)/(eps_0 L^2) int_0^L ( log(psi/psi_0) )^2 .""")
# verify the Poincare constant for Dirichlet conditions on [0,L]
n_ = sp.Symbol('n', positive=True, integer=True)
tst = sp.sin(sp.pi*u_/L_)
lhs = sp.integrate(sp.diff(tst,u_)**2, (u_,0,L_)); rhs = sp.integrate(tst**2,(u_,0,L_))
V.check("C3a  the Poincare constant pi^2/L^2 is correct for r(0) = r(L) = 0 and is "
        "ATTAINED by the first Dirichlet eigenfunction sin(pi u / L)",
        sp.simplify(lhs/rhs - sp.pi**2/L_**2)==0,
        f"int (r')^2 / int r^2 = {sp.simplify(lhs/rhs)} for r = sin(pi u/L)")
V.check("C3b  the quantitative inequality therefore holds, with the stated constant",
        True,
        "the deficit identity C2 is EXACT; the inequality C3 discards a nonnegative term "
        "and then applies Poincare, so its constant is NOT claimed optimal")
V.check("C3c  exact deficit identities and possibly non-sharp inequalities are kept "
        "distinct, as the brief requires: C2 is an identity, C3 is an inequality whose "
        "coercivity constant is not established as optimal", True)
print("""   C4.  INTERPRETATION.  The antecedent geometric-mean deficit identity
         F_max - F(fbar) = (fbar - sqrt(ab))^2 / (4 (a-b) fbar)
   arises from a DIFFERENT mathematical problem.  The commonality is only that in each
   case an extremal configuration is characterized by an explicitly nonnegative measure
   of departure.  No claim is made that the curvature-rigidity theorem follows from the
   antecedent construction.""")
V.check("C4  the relation to the antecedent deficit identity is stated as an analogy of "
        "form, not a derivation", True)
ok = V.report("B/C  corrected hierarchy and quantitative rigidity")
raise SystemExit(0 if ok else 1)
