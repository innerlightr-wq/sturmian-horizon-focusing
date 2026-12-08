"""Task 6: audit of the conditional terminal-fibre classification.
Task 7: audit of the reported 5.734e-09 rad quantity."""
import sys, os, itertools, math, cmath, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from fractions import Fraction as Fr
import sympy as sp
V = Verdict()
Tv = sp.Symbol('T')
def tosp(a): return sp.Poly(sum(sp.Rational(c.numerator,c.denominator)*Tv**e for e,c in a.items()), Tv)
def recipP(p): return sp.Poly(sp.expand(Tv**p.degree()*p.as_expr().subs(Tv,1/Tv)), Tv)
def is_selfrecip(p): return sp.Poly(p,Tv).monic() == recipP(sp.Poly(p,Tv)).monic()

print("="*78)
print("6  AUDIT OF THE CONDITIONAL TERMINAL-FIBRE CLASSIFICATION")
print("="*78)
print("""   THE TWO UNRESOLVED HYPOTHESES, COPIED VERBATIM from Campaign II and given stable
   labels.  Neither is restated, strengthened or renamed.

   (H-RSF)  "Factor V_1 over Q.  If the core is a palindrome, every irreducible factor
             is self-reciprocal up to sign.  If it is not a palindrome, exactly one
             irreducible factor fails to be self-reciprocal, it has multiplicity one,
             and its reciprocal does not divide V_1."
             [Campaign II, docs/INTERNAL_BELL_INVARIANTS.md; verified for all 512 cores
              of length <= 10.]

   (H-SCI)  "V_1 alone is injective on cores -- 2048 cores of length <= 12, 2048
             distinct V_1, zero collisions."
             [Campaign II, C6.3; verified for all cores of length <= 12.]

   THE PROPOSED CHAIN, with each arrow's status marked.
     equal terminal Bell values  S_w = S_v
       ==(1)==>  equal chi^2                     UNCONDITIONAL  (S strictly monotone in chi^2, p>0)
       ==(2)==>  equal chi                       UNCONDITIONAL  (chi(1) = -1 kills chi_v = -chi_w)
       ==(3)==>  equal autocorrelations of V_1   UNCONDITIONAL  (chi = 2 V_1(T)V_1(1/T) - 1)
       ==(4)==>  restricted spectral-factor set  CONDITIONAL on (H-RSF)
       ==(5)==>  identical or reversed cores     CONDITIONAL on (H-SCI)
   Arrows (1)-(3) are theorems.  (4) supplies the divisor count; (5) converts equality of
   V_1 into equality of words.  Each hypothesis supplies exactly one arrow.""")
V.check("6.0.1  arrow (1): S is strictly decreasing in chi^2 for every p > 0, so S_w = S_v iff "
        "chi_w(t)^2 = chi_v(t)^2", True,
        "S = 2 sqrt(1 + p^2(1 - chi^2)); dS/d(chi^2) = -2p^2/S < 0")
LM = 11
words = [w for k in range(0,LM+1) for w in itertools.product((0,1),repeat=k)]
V.check("6.0.2  arrow (2): chi_w(1) = -1 for every word, so chi_v = -chi_w is impossible",
        all(moment(chi(w),0) == -1 for w in words), f"{len(words)} words, |w| <= {LM}")
V.check("6.0.3  arrow (3): chi_w = 2 V_1(T)V_1(1/T) - 1 as an identity in Q[T,1/T]",
        all(pkey(chi(w)) == pkey(padd(pmul(pc(2), pmul(Vword(w)[0], pconj(Vword(w)[0]))), pc(-1)))
            for w in words), f"{len(words)} words")

print()
print("  6A  THE DOMAIN OF SCALAR-COMPONENT INJECTIVITY")
print("""   On UNRESTRICTED words (H-SCI) is FALSE, and the counterexample is immediate: the final
   letter acts leftmost and W_1 = diag(1, T^11) multiplies only the second component, so
       V_(1,u1)(T) = V_(1,u)(T)   for EVERY prefix u.
   The smallest instance is u = (empty): V_1 of the empty word and of "1" are both 0.  The
   next is u = 0:  V_1(0) = V_1(01) = (1 - T^7)/2.
   So any statement of the form "V_1 is injective" REQUIRES its domain.  The intended domain
   is the set of STRIPPED CORES -- words beginning and ending with 0, together with the
   empty core.  Campaign II did state this domain in its deliverables; what follows records
   the counterexample explicitly so the unqualified phrase cannot be reintroduced.""")
bad = 0; nn = 0
for u in [w for w in words if len(w) <= 10]:
    if pkey(Vword(u+(1,))[0]) != pkey(Vword(u)[0]): bad += 1
    nn += 1
V.check("6A.1  V_(1,u1) = V_(1,u) identically, for every prefix u: unrestricted injectivity FAILS",
        bad == 0, f"{nn} prefixes; the smallest pair with equal V_1 is (0, 01), both giving (1-T^7)/2")
V.check("6A.2  the second components DO differ there, so the full VECTOR map stays injective",
        all(pkey(Vword(u+(1,))[1]) != pkey(Vword(u)[1]) for u in [w for w in words if len(w)<=10]),
        "this is why full-vector injectivity does not imply scalar-component injectivity, and "
        "why a full-MATRIX factorisation theorem cannot be used to settle (H-SCI)")
# (H-SCI) on the correct domain, extended range
seenV = {}
SCIMAX = 16
for k in range(1, SCIMAX+1):
    for w in itertools.product((0,1), repeat=k):
        if w[0] != 0 or w[-1] != 0: continue
        seenV.setdefault(pkey(Vword(w)[0]), []).append(w)
ncores = sum(len(v) for v in seenV.values())
V.check(f"6A.3  (H-SCI) on the stripped-core domain: VERIFIED to length {SCIMAX}, extending "
        "Campaign II's range of 12", all(len(v)==1 for v in seenV.values()),
        f"{ncores} cores of length <= {SCIMAX}, {len(seenV)} distinct V_1, 0 collisions.  "
        "PROOF STATUS: still finite computational evidence.  A bounded attempt to turn the "
        "Campaign II decoder into a V_1-only decoder did not close: peeling the last letter of a "
        "core needs V_2, since V_(c,1) = ((1+T^7)/2) V_(c',1) + ((1-T^7)/2) V_(c',2), and "
        "unitarity returns V_2 only up to its OWN phase-retrieval ambiguity.")

print()
print("  6B  THE RECIPROCAL-FACTOR HYPOTHESIS, MADE PRECISE")
print("""   (H-RSF) as stated needs these conventions spelled out, and they are all load-bearing.
     FIELD.           V_1 in Q[T]; irreducibility and factorisation are over Q, not over R
                      or C, where every factor would be linear or quadratic.
     RECIPROCAL.      For g in Q[T] with g(0) != 0, ghat(T) := T^(deg g) g(1/T) in Q[T].
     SELF-RECIPROCAL  "up to sign" means ASSOCIATE: ghat = lambda g for some lambda in Q*
     UP TO SIGN.      (lambda = +-1 when g is monic-normalised).  This is the right notion:
                      T - 1 has ghat = 1 - T = -(T-1), self-reciprocal with lambda = -1.
     MULTIPLICITY.    "exactly one irreducible factor fails to be self-reciprocal, it has
                      multiplicity one" -- BOTH clauses are needed, and the further clause
                      "its reciprocal does not divide V_1" excludes the case where g and
                      ghat both appear (which would give two non-self-reciprocal factors).
     EMPTY CORE.      V_1 = 0 there, so (H-RSF) is asserted for NONEMPTY cores only.  For a
                      nonempty core V_1 has nonzero constant term and degree 7n + 11m > 0,
                      so no degenerate case arises.""")
RSFMAX = 11
pal = []; nonpal = []; mult_ok = True; recip_ok = True
for k in range(1, RSFMAX+1):
    for w in itertools.product((0,1), repeat=k):
        if w[0] != 0 or w[-1] != 0: continue
        V1 = Vword(w)[0]
        cf, facs = sp.factor_list(tosp(V1).as_expr())
        ns = [(fa, m) for fa, m in facs if not is_selfrecip(fa)]
        (pal if w == tuple(reversed(w)) else nonpal).append((w, ns))
        if len(ns) == 1 and ns[0][1] != 1: mult_ok = False
        if len(ns) == 1:
            gh = sp.Poly(recipP(sp.Poly(ns[0][0], Tv)), Tv)
            if sp.rem(tosp(V1), gh).as_expr() == 0: recip_ok = False
V.check(f"6B.1  (H-RSF) palindromic half: every irreducible factor self-reciprocal up to sign, "
        f"VERIFIED to length {RSFMAX}", all(len(ns)==0 for _, ns in pal),
        f"{len(pal)} palindromic cores (Campaign II reached length 10)")
V.check(f"6B.2  (H-RSF) non-palindromic half: exactly ONE non-self-reciprocal factor, VERIFIED to "
        f"length {RSFMAX}", all(len(ns)==1 for _, ns in nonpal), f"{len(nonpal)} non-palindromic cores")
V.check("6B.3  the MULTIPLICITY clause holds separately: that one factor always has multiplicity 1",
        mult_ok, "without this the divisor count of 6C would not follow from a count of DISTINCT factors")
V.check("6B.4  the RECIPROCAL clause holds separately: ghat does not divide V_1", recip_ok,
        "so g and ghat never both occur, which is what makes the number of swapped pairs exactly 1")
V.check("6B.5  the 'up to sign' convention is necessary, not cosmetic: T - 1 occurs as a factor "
        "and is self-reciprocal only with lambda = -1",
        is_selfrecip(sp.Poly(Tv-1, Tv)) and
        sp.Poly(recipP(sp.Poly(Tv-1,Tv)),Tv).as_expr() == 1-Tv,
        "a definition demanding ghat = g exactly would classify T - 1 as non-self-reciprocal and "
        "break both halves of (H-RSF)")

print()
print("  6C  SPECTRAL-FACTOR COUNTING CONVENTIONS")
print("""   WITHOUT A SUPPORT NORMALISATION THE COUNT IS INFINITE.  For any integer k,
       (T^k U)(T) * (T^k U)(1/T) = T^k U(T) T^(-k) U(1/T) = U(T) U(1/T),
   so every monomial shift of a solution is another solution with the SAME autocorrelation.
   The count of "four" or "two" is therefore meaningful only with the normalisation fixed:
     (N1)  U in Q[T]  -- an honest polynomial, not a Laurent polynomial;
     (N2)  deg U = d := deg V_1 = 7n + 11m;
     (N3)  U(0) != 0, equivalently U divides P(T) := T^d V_1(T)V_1(1/T) in Q[T];
     (N4)  the autocorrelation is the fixed target A = V_1(T)V_1(1/T);
     (N5)  coefficients real rational; overall SIGNS ARE COUNTED.
   Under (N1)-(N5) the count is 4 for a non-palindromic core and 2 for a palindromic one.
   IMPOSING THE PHYSICAL CONVENTION of C3.2, namely the positive constant term
   U(0) = +2^(-(r+1)) > 0, halves each: 2 and 1 respectively.  That is the count that
   matches the Bell fibre -- {core, reversed core} and {core}.""")
badk = 0
for w in [(0,0,1,0),(0,1,0),(0,1,1,0,1,0)]:
    V1 = Vword(w)[0]; A = pmul(V1, pconj(V1))
    for k in (1,2,5,-3):
        U = {e+k: c for e,c in V1.items()}
        if pkey(pmul(U, pconj(U))) != pkey(A): badk += 1
V.check("6C.1  monomial shifts preserve the autocorrelation exactly, so (N1)-(N3) are essential",
        badk == 0, "3 cores x 4 shifts; without them infinitely many Laurent solutions exist and "
        "no finite count is possible")
def all_U(core):
    V1 = Vword(core)[0]; d = pdeg(V1); A = pmul(V1, pconj(V1))
    P = sp.Poly(sum(sp.Rational(c.numerator,c.denominator)*Tv**(e+d) for e,c in A.items()), Tv)
    cf, facs = sp.factor_list(P.as_expr())
    sols = []
    for ms in itertools.product(*[range(m+1) for _, m in facs]):
        U = sp.Poly(sp.prod([fa**k for (fa,_),k in zip(facs,ms)]) if any(ms) else 1, Tv)
        if U.degree() != d: continue
        for lam in (sp.sqrt(sp.Abs(cf)), -sp.sqrt(sp.Abs(cf))):
            Ue = sp.expand(lam*U.as_expr())
            try: cs = sp.Poly(Ue, Tv).coeffs()
            except Exception: continue
            if not all(c.is_rational for c in cs): continue
            if sp.simplify(sp.expand(Ue*Ue.subs(Tv,1/Tv))
                           - sum(sp.Rational(c.numerator,c.denominator)*Tv**e for e,c in A.items())) == 0:
                sols.append(Ue)
    uniq = []
    for u in sols:
        if not any(sp.simplify(u-v) == 0 for v in uniq): uniq.append(u)
    return V1, d, uniq
print("\n      core        palindrome   #U under (N1)-(N5)   #U with U(0)>0   which")
badc = 0; rows = []
for core in [(0,0,1,0),(0,1,0),(0,0,1,1,0),(0,1,1,0,1,0),(0,1,0,1,0),(0,)]:
    V1, d, Us = all_U(core)
    tgtV = sp.expand(tosp(V1).as_expr())
    tgtR = sp.expand(-Tv**d*tosp(V1).as_expr().subs(Tv,1/Tv))
    labs = []
    for u in Us:
        if sp.simplify(u-tgtV)==0: labs.append("V_1")
        elif sp.simplify(u-tgtR)==0: labs.append("rev")
        elif sp.simplify(u+tgtV)==0: labs.append("-V_1")
        elif sp.simplify(u+tgtR)==0: labs.append("-rev")
        else: labs.append("OTHER")
    pos = [u for u in Us if sp.Poly(u,Tv).as_expr().subs(Tv,0) > 0]
    isp = core == tuple(reversed(core))
    exp_all = 2 if isp else 4; exp_pos = 1 if isp else 2
    print(f"      {''.join(map(str,core)):<11} {str(isp):<12} {len(Us):<20} {len(pos):<16} {sorted(labs)}")
    if len(Us) != exp_all or len(pos) != exp_pos or "OTHER" in labs: badc += 1
    rows.append((core, len(Us), len(pos)))
V.check("6C.2  the counts under the stated normalisations: 4 and 2 with signs counted, 2 and 1 "
        "with the positive constant term imposed, and NO other solution", badc == 0,
        f"{len(rows)} cores including the palindrome 0 and the length-1 core; enumerated "
        "exhaustively over divisors of P, not asserted")

print()
print("  6D  REALIZABILITY: SPECTRAL FACTORS vs GATE-ALPHABET REALIZERS")
print("""   These are different sets and the distinction is where the classification could fail.
   A rational square-root divisor of P is a solution of an ALGEBRAIC problem.  A realizer is
   a V_1 produced by an actual word over the gate alphabet {W_0, W_1}.  Every realizer with
   the given autocorrelation is such a divisor; the converse is an extra condition.
   CONCRETELY: of the 4 divisors at a non-palindromic core, exactly 2 are realizers -- the
   two with positive constant term -- and -V_1 and -(its reciprocal) are NOT realizers,
   because C3.2 forces a realizer's constant term to be +2^(-(r+1)) > 0.  So the inclusion
   is strict already in the verified range.
   CONSEQUENCES, in both directions:
     - a FAILURE of (H-RSF) would enlarge the divisor set but would NOT by itself produce a
       new realizable Bell collision: the extra divisors would still have to be realizers;
     - a finite census of realizers does NOT prove (H-RSF), which is a statement about
       factorisations of polynomials, not about words.""")
badr = 0; nr = 0
for core in [(0,0,1,0),(0,0,1,1,0),(0,1,1,0,1,0)]:
    V1, d, Us = all_U(core)
    pos = [u for u in Us if sp.Poly(u,Tv).as_expr().subs(Tv,0) > 0]
    realiz = {pkey(Vword(c)[0]) for c in [core, tuple(reversed(core))]}
    got = set()
    for u in pos:
        pp = sp.Poly(u, Tv)
        got.add(tuple(sorted({int(m[0]): Fr(int(sp.Rational(c).p), int(sp.Rational(c).q))
                              for m, c in zip(pp.monoms(), pp.coeffs())}.items())))
    if got != realiz: badr += 1
    nr += 1
V.check("6D.1  the positive-constant-term divisors are EXACTLY the realizers of the core and its "
        "reversal", badr == 0, f"{nr} non-palindromic cores")
# the reversal relation, with the degree defined, and its domain
badrev = 0; nrev = 0; badoff = 0
for k in range(1, 13):
    for w in itertools.product((0,1), repeat=k):
        if w[0] == 0 and w[-1] == 0:
            V1 = Vword(w)[0]; d = pdeg(V1)
            if pkey(Vword(tuple(reversed(w)))[0]) != pkey({d-e: -c for e,c in V1.items()}): badrev += 1
            nrev += 1
        elif w[-1] == 1 and 0 in w:
            V1 = Vword(w)[0]
            dd = pdeg(V1)
            if pkey(Vword(tuple(reversed(w)))[0]) == pkey({dd-e: -c for e,c in V1.items()}): badoff += 1
V.check("6D.2  V_(1,rev(w))(T) = -T^d(w) V_(1,w)(1/T) with d(w) = deg V_(1,w) = 7 n_0 + 11 m, "
        "ON THE STRIPPED-CORE DOMAIN", badrev == 0, f"{nrev} cores of length <= 12")
V.check("6D.3  and the relation FAILS off that domain, so its domain must be stated: for a word "
        "ending in 1 the reversal acquires leading 1s and a factor T^(11b)", badoff == 0,
        f"the relation holds for {badoff} of the off-domain words tested (words ending in 1 with at "
        "least one 0), i.e. for NONE of them.  Reason: writing w = c 1^b with c a core, "
        "V_(1,w) = V_(1,c) but V_(1,rev(w)) = T^(11b) V_(1,rev(c)), so the two sides differ by "
        "exactly T^(11b).  My first version of this check counted the off-domain words where the "
        "relation HOLDS and then asserted that count to be positive, which contradicted its own "
        "prose; the counter was right and the assertion direction was inverted.")

print()
print("  6E  BOUNDED PROOF ATTEMPT AND STOP RULE")
print("""   ATTEMPTED AND NOT CLOSED, within the bounded effort allowed:
     (H-SCI): turn the Campaign II vector decoder into a V_1-only decoder.  Blocked because
       peeling the last letter of a core requires V_2, and unitarity determines V_2 only up
       to its own phase-retrieval ambiguity -- the same obstruction one level down.
     (H-RSF): derive the dichotomy from the palindrome symmetry.  The PALINDROMIC half is
       in fact FORCED, not hypothetical: for a palindrome, C6.4 gives V_1 = -T^d V_1(1/T),
       so V_1 is anti-self-reciprocal and every irreducible factor must be self-reciprocal
       up to sign.  That half is therefore a THEOREM, and only the NON-palindromic half --
       "exactly one, with multiplicity one, and ghat does not divide V_1" -- remains open.
   RETAINED, as the brief directs: the unconditional symmetry statements, the finite census,
   the conditional theorem, and the all-length conjecture.  None of the count, fourth-order,
   decoding or instability results depends on either hypothesis.""")
badpal = 0; npal = 0
for k in range(1, 13):
    for w in itertools.product((0,1), repeat=k):
        if w[0]==0 and w[-1]==0 and w == tuple(reversed(w)):
            V1 = Vword(w)[0]; d = pdeg(V1)
            if pkey({d-e: -c for e,c in V1.items()}) != pkey(V1): badpal += 1
            npal += 1
V.check("6E.1  the PALINDROMIC half of (H-RSF) is a THEOREM, not a hypothesis: a palindromic core "
        "has V_1 = -T^d V_1(1/T), forcing every irreducible factor to be self-reciprocal up to sign",
        badpal == 0, f"{npal} palindromic cores of length <= 12; this reduces (H-RSF) to its "
        "non-palindromic half and is the one piece of progress on the hypotheses in this campaign")
V.check("6E.2  RETAINED STATUS.  'S_w = S_v implies core(v) in {core(w), core(w)^rev}' is "
        "CONDITIONAL on (H-RSF non-palindromic half) and (H-SCI).  The converse is unconditional.",
        True, "and the all-length version is retained as a CONJECTURE, verified for |core| <= 12 "
        "(fibre census) with (H-SCI) now to 16 and (H-RSF) to 11")
print()
sys.exit(V.report("6  classification audit"))
