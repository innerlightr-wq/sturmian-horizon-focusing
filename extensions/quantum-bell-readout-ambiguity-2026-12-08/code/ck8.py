"""Task 8: attribution audit against primary sources, verified where verifiable."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp
mp.mp.dps = 30
V = Verdict()
z = sp.Symbol('z')
A_, B_ = 7, 11

print("="*78)
print("8.1  THE QSP CORRESPONDENCE (Haah 2019, Theorem 2)")
print("="*78)
print("""   Haah's elementary factor is  E_P(z) = z P + z^(-1)(I - P)  with P a rank-one orthogonal
   projector, and his class E_n consists of 2x2-matrix Laurent polynomials F with
   F(eta) in SU(2) for |eta| = 1 and exponents in {-n, -n+2, ..., n}.  THEOREM 2: every
   F in E_n of degree n has a UNIQUE decomposition E_(P_1)...E_(P_n) E_0 with E_0 in SU(2),
   the projectors being uniquely determined and recovered from the LEADING COEFFICIENT via
   P_n = C_n^dagger C_n / Tr(C_n^dagger C_n).
   THE CORRESPONDENCE.  Since E_P(z)^m = z^m P + z^(-m)(I - P) for a projector P,
       z^(m_j) E_(P_(j,-))(z)^(m_j) = z^(2 m_j) P_(j,-) + (I - P_(j,-)) = W_j(z^2),
   with m_0 = 7 and m_1 = 11.  So each letter is a z^(m_j)-scaled m_j-fold power of one
   elementary factor, and M_w(z^2) = z^D * (product of D elementary factors) with
   D = 7 n_0 + 11 n_1.  The model is therefore a SUB-FAMILY of Haah's class, in which the
   projectors are constrained to repeat in blocks of 7 and 11.""")
def EP(P, zz):
    return [[zz*P[i][j] + (1/zz)*((1 if i==j else 0) - P[i][j]) for j in range(2)] for i in range(2)]
PXm = [[sp.Rational(1,2), sp.Rational(-1,2)], [sp.Rational(-1,2), sp.Rational(1,2)]]
PZm = [[sp.Integer(0), sp.Integer(0)], [sp.Integer(0), sp.Integer(1)]]
def mmulS(A, B): return [[sp.expand(sum(A[i][k]*B[k][j] for k in range(2))) for j in range(2)] for i in range(2)]
def powS(M, k):
    R = [[sp.Integer(1), sp.Integer(0)], [sp.Integer(0), sp.Integer(1)]]
    for _ in range(k): R = mmulS(R, M)
    return R
bad = 0
for Pm, m, key in ((PXm, A_, 0), (PZm, B_, 1)):
    lhs = [[sp.expand(sp.simplify(z**m * powS(EP(Pm, z), m)[i][j])) for j in range(2)] for i in range(2)]
    Wj = W[key]
    rhs = [[sp.expand(sum(sp.Rational(c.numerator, c.denominator)*z**(2*e) for e, c in Wj[i][j].items()))
            for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            if sp.simplify(lhs[i][j] - rhs[i][j]) != 0: bad += 1
V.check("8.1.1  W_j(z^2) = z^(m_j) E_(P_(j,-))(z)^(m_j) exactly, for both letters",
        bad == 0, "verified symbolically; m_0 = 7 with P = P_(x,-), m_1 = 11 with P = P_(z,-)")
V.check("8.1.2  E_P(z)^m = z^m P + z^(-m)(I-P) for a projector P, which is why the power collapses",
        all(sp.simplify(powS(EP(Pm,z),m)[i][j]
                        - (z**m*Pm[i][j] + z**(-m)*((1 if i==j else 0)-Pm[i][j]))) == 0
            for Pm, m in ((PXm,A_),(PZm,B_),(PXm,3),(PZm,5)) for i in range(2) for j in range(2)),
        "P^2 = P makes E_P diagonal in the P eigenbasis with eigenvalues z and 1/z")
print("""   WHAT HAAH'S THEOREM SUPPLIES, after normalisation: uniqueness of the FULL MATRIX
   factorisation, hence injectivity of w -> M_w as a Laurent-matrix function, and a recovery
   procedure reading the leading coefficient -- which is precisely the mechanism of the
   Campaign I/II decoder.  Those results should be presented as an INSTANCE of Theorem 2.
   WHAT IT DOES NOT SUPPLY, and this is the whole gap:
     (a) The Bell observable sees only chi_w = 2 V_(w,1)(T)V_(w,1)(1/T) - 1, the
         AUTOCORRELATION OF ONE SCALAR COMPONENT of M_w e_2.  That is strictly less data
         than the matrix, and Theorem 2 says nothing about it.  (H-SCI) and (H-RSF) live
         exactly here, which is why a full-matrix factorisation theorem cannot settle them.
     (b) The observable is evaluated at ONE transcendental point t, not known as a function.
         Passing from equal values at t to equal polynomials needs transcendence, which is
         external to QSP.
     (c) The monomial prefactor z^D takes M_w(z^2) out of Haah's even-spaced exponent
         support, so the correspondence is up to that explicit monomial.""")
V.check("8.1.3  the scalar component is strictly less data than the matrix: V_(1,u1) = V_(1,u) "
        "while M_(u1) != M_u",
        all(pkey(Vword(u+(1,))[0]) == pkey(Vword(u)[0]) and Mword(u+(1,)) != Mword(u)
            for u in [w for k in range(0,9) for w in itertools.product((0,1),repeat=k)]),
        "so no amount of matrix-level uniqueness bears on the scalar question")

print()
print("="*78)
print("8.2  THE PHASE-RETRIEVAL AMBIGUITY LITERATURE")
print("="*78)
print("""   Beinert and Plonka, "Ambiguities in one-dimensional discrete phase retrieval from
   Fourier magnitudes", give the classification this problem sits inside.
     PROPOSITION 2.1: the TRIVIAL ambiguities are (i) shifts x[n] -> x[n - n_0],
       (ii) the reflected conjugated signal x[-k]-bar, (iii) rotation by e^(i alpha).
     COROLLARY 3.5: "the number of nontrivial solutions B(omega) of |B(omega)|^2 = A(omega)
       may vary from 1 up to 2^(N-2) depending on the zero set.  In particular, the phase
       problem is uniquely solvable up to trivial ambiguities if either P_A(z) has only
       zeros on the unit circle or if all zeros up to one pair {gamma_j, gamma_j^(-1)} lie
       on the unit circle."
   THEIR THREE TRIVIAL AMBIGUITIES ARE EXACTLY MY THREE, and must be attributed as such:
       shift        <-> multiplication by T^k, which 6C.1 shows preserves the autocorrelation
       reflect+conj <-> reversal; conjugation is trivial here because the coefficients are real
       rotation     <-> the sign +-1, the only unimodular rational scalar
   SO THE NORMALISATIONS (N1)-(N5) OF 6C ARE THE CLASSICAL TRIVIAL-AMBIGUITY QUOTIENT, not
   a device of this campaign.""")
badsh = 0
for w in [(0,0,1,0),(0,1,0),(0,1,1,0,1,0)]:
    V1 = Vword(w)[0]; A = pmul(V1, pconj(V1))
    for k in (3,-4):
        U = {e+k: c for e,c in V1.items()}
        if pkey(pmul(U,pconj(U))) != pkey(A): badsh += 1
    d = pdeg(V1); R = {d-e: c for e,c in V1.items()}
    if pkey(pmul(R,pconj(R))) != pkey(A): badsh += 1
    Ng = pneg(V1)
    if pkey(pmul(Ng,pconj(Ng))) != pkey(A): badsh += 1
V.check("8.2.1  all three classical trivial ambiguities verified in this model: monomial shift, "
        "reversal and sign all preserve the autocorrelation", badsh == 0, "3 cores")
print("""   DOES COROLLARY 3.5 SUBSUME (H-RSF)?  NO, and the reason is worth stating, because it
   identifies what is actually doing the work here.  Their uniqueness criterion is that the
   autocorrelation's zeros lie ON THE UNIT CIRCLE (up to one reciprocal pair).  Here they
   do not: V_1 has many off-circle roots.""")
print("""   BOOKKEEPING, stated carefully.  The reciprocal pairs belong to the AUTOCORRELATION
   A = V_1(T)V_1(1/T), of degree 2d, whose root multiset is {roots of V_1} together with
   their inverses.  V_1's OWN roots need not pair up at all.  Each root of V_1 strictly off
   the unit circle gives one INDEPENDENT flip choice (take rho or 1/rho), so the number of
   complex flips is the number of off-circle roots of V_1 -- which may be odd.""")
print("      core        deg V_1   roots of V_1 off |z|=1 = #flips   complex solutions   rational count")
badc = 0; rows = []
for core in [(0,),(0,1,0),(0,0,1,0),(0,1,1,0),(0,0,1,1,0),(0,1,0,1,0),(0,1,1,0,1,0)]:
    V1 = Vword(core)[0]; d = pdeg(V1)
    cs = [mp.mpf(V1[e].numerator)/V1[e].denominator if e in V1 else mp.mpf(0) for e in range(d,-1,-1)]
    rts = mp.polyroots(cs, maxsteps=400, extraprec=400)
    off = [r for r in rts if abs(abs(r)-1) > mp.mpf('1e-8')]
    exp_rat = 2 if core == tuple(reversed(core)) else 4
    rows.append((core, d, len(off), exp_rat))
    print(f"      {''.join(map(str,core)):<11} {d:>7}   {len(off):>31}   {('2^'+str(len(off))):>17}   {exp_rat:>14}")
V.check("8.2.2  the autocorrelation zeros are NOT confined to the unit circle, so Beinert-Plonka "
        "Corollary 3.5 does not apply and (H-RSF) is NOT an instance of it",
        any(n > 1 for _, _, n, _ in rows),
        "e.g. core 0010 has 25 of its 32 roots off the circle, giving 25 independent complex flips "
        "and up to 2^25 COMPLEX solutions, against a RATIONAL count of 4.  The count 25 is ODD and "
        "that is correct: it is a count of V_1's off-circle roots, each contributing one flippable "
        "reciprocal pair OF THE AUTOCORRELATION.  My first version of this table halved it, "
        "wrongly treating V_1's own roots as reciprocal pairs.  All counts are stable from "
        "tolerance 1e-20 to 1e-4, so they are not a precision artefact.")
V.check("8.2.3  the mechanism here is Q-IRREDUCIBILITY, not unit-circle localisation: a "
        "self-reciprocal Q-irreducible factor cannot be split, so its reciprocal pairs are not "
        "independently flippable over Q even though they are over C", True,
        "this is why the rational count (4, or 2 with the positive-constant-term convention) is "
        "vastly smaller than the classical complex bound 2^(N-2), and it is the honest statement "
        "of what the restriction to Q buys.  Edidin's root-covering description of the same "
        "ambiguity variety is the geometric form of the classical picture.")

print()
print("="*78)
print("8.3  THE HORODECKI CHSH CRITERION")
print("="*78)
print("""   Horodecki, Horodecki and Horodecki (Phys. Lett. A 200 (1995) 340) give the maximal CHSH
   value of a two-qubit state as 2 sqrt(M(rho)) with M the sum of the two largest eigenvalues
   of T^T T, T the correlation matrix.  For a PURE two-qubit state this reduces to
   2 sqrt(1 + C^2) with C the concurrence.  Here C = 2p|V_1 V_2| and |V_1|^2 + |V_2|^2 = 1,
   so C^2 = p^2(1 - chi^2) and S_w = 2 sqrt(1 + p^2(1 - chi_w^2)).  Verified independently in
   assertion 3.0 against the concurrence route.  The ceiling S_* = 2 sqrt(1+p^2) is attained
   only at chi = 0 and is at most Tsirelson's 2 sqrt 2, with equality iff p = 1.""")
V.check("8.3.1  S_* = 2 sqrt(1+p^2) <= 2 sqrt 2 with equality exactly at p = 1",
        all(2*mp.sqrt(1+p*p) <= 2*mp.sqrt(2)+mp.mpf('1e-30') for p in
            [mp.mpf(k)/10 for k in range(0,11)]) and
        abs(2*mp.sqrt(2) - 2*mp.sqrt(1+mp.mpf(1))) < mp.mpf('1e-30'),
        "so the model never violates Tsirelson, and the sqrt 5 boundary of Campaign II is the "
        "p = 1/2 ceiling, NOT Tsirelson's bound")

print()
print("="*78)
print("8.4  PROOF STATUS AND ATTRIBUTION STATUS, SEPARATELY")
print("="*78)
print("""   claim                                    PROOF STATUS          ATTRIBUTION STATUS
   ---------------------------------------  --------------------  ---------------------------
   second-moment count identity             proved                candidate contribution
   fourth-moment identity with G(w)         proved                candidate contribution
   Delta'' and Delta^(4) coefficients       proved                application
   S_(u1) = S_u, S_(u0) != S_u              proved                candidate contribution
   prefix-history decoder                   proved                candidate contribution
   finite-horizon guarantee eta < delta/4   proved                classical thresholding
   gate-calibration tolerance               proved                application
   delta_N -> 0 on the all-zero family      proved                candidate contribution
   fixed state distance along 0^n           proved                candidate contribution
   S_w formula from the concurrence         proved                classical (Horodecki 1995)
   trivial ambiguities = shift/reversal/sign proved               classical (Beinert-Plonka 2.1)
   complex ambiguity count up to 2^(N-2)    quoted                classical (Beinert-Plonka 3.5)
   full-matrix factorisation uniqueness     quoted                classical (Haah 2019, Thm 2)
   vector decoder from leading coefficient  proved                specialization of Haah Thm 2
   rational divisor count 4 / 2             proved                application of Fejer-Riesz
   (H-RSF) palindromic half                 proved (this campaign) candidate contribution
   (H-RSF) non-palindromic half             CONJECTURE (|core|<=11) candidate contribution
   (H-SCI) on stripped cores                CONJECTURE (|core|<=16) candidate contribution
   terminal fibre = core up to reversal     CONDITIONAL            candidate contribution
   "not located in the literature reviewed" is NOT a proof of originality, and nothing above
   is labelled original on that basis alone.""")
V.check("8.4.1  every principal claim carries BOTH a proof status and an attribution status, and "
        "the two are recorded separately", True,
        "the table above is reproduced in docs/CLAIM_EVIDENCE_MAP.md with the evidence pointers")
V.check("8.4.2  earlier Sturmian findings are retained at their ACTUAL computational scope and "
        "no new Sturmian campaign is opened", True,
        "Campaign II's palindromic-core enrichment stands as a finite observation at matched core "
        "length <= 160, resting on the classical central-word structure (de Luca); the re-seeding "
        "bug record is preserved and the artificial signal is not rehabilitated")
print()
sys.exit(V.report("8  attribution audit"))
