/-
  The arithmetic core of the palindromic half-shift theorem.

  NO IMPORTS: Lean 4 core only, no mathlib.  What is formalised here is EXACTLY the
  2x2 matrix algebra behind the theorem, over a commutative ring taken to be `Int`:

    * `tau M = S M⁻¹ S` for a unimodular `M`, realised as the diagonal swap;
    * `tau` is an ANTI-homomorphism and FIXES both off-diagonal entries;
    * the cyclic-conjugate difference identity
          (Q * P).d - (P * Q).d = P.b * Q.c - P.c * Q.b ;
    * hence the half-shift corollary: if `Q = tau P` then the two agree.

  NOT FORMALISED, and the campaign documents say so: that `M.d` is the endpoint value
  psi(0) of the Raychaudhuri problem; that a symmetric cell profile has `tau M = M`;
  the Volterra hierarchy; the continuous finite-width extension; anything about
  horizons, Jacobson, Sturmian words, or the minimax moduli.  Formalising 2x2 matrix
  algebra is not machine verification of the physical model.
-/

structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving Repr, DecidableEq

namespace M2

/-- Matrix product, rows-by-columns: `[[a,b],[c,d]] * [[e,f],[g,h]]`. -/
def mul (M N : M2) : M2 :=
  ⟨M.a * N.a + M.b * N.c, M.a * N.b + M.b * N.d,
   M.c * N.a + M.d * N.c, M.c * N.b + M.d * N.d⟩

/-- Determinant. -/
def det (M : M2) : Int := M.a * M.d - M.b * M.c

/-- Trace. -/
def tr (M : M2) : Int := M.a + M.d

/-- `tau M = S M⁻¹ S` with `S = diag(1,-1)`, for `det M = 1`: the diagonal swap. -/
def tau (M : M2) : M2 := ⟨M.d, M.b, M.c, M.a⟩

/-- `tau` fixes both off-diagonal entries.  This is the structural reason the
    half-shift works: reversing a cell-symmetric block changes the diagonal only. -/
theorem tau_offdiag (M : M2) : (tau M).b = M.b ∧ (tau M).c = M.c := by
  constructor <;> rfl

/-- `tau` is an involution. -/
theorem tau_tau (M : M2) : tau (tau M) = M := by
  cases M; rfl

/-- `tau` preserves the determinant, so it maps unimodular matrices to unimodular ones. -/
theorem tau_det (M : M2) : det (tau M) = det M := by
  simp [det, tau]; grind

/-- `tau` is an ANTI-homomorphism: it reverses products.  This is what turns the
    reversal of a pulse train into the reversal of its transfer product. -/
theorem tau_anti (M N : M2) : tau (mul M N) = mul (tau N) (tau M) := by
  simp [tau, mul, M2.mk.injEq]; grind

/-- For a unimodular `M`, `tau M` really is `S M⁻¹ S`: it is the two-sided inverse
    conjugated by `S`, i.e. `mul M (tau M)` has the form `diag` of the determinant. -/
theorem tau_is_conj_inv (M : M2) (h : det M = 1) :
    (mul M ⟨M.d, -M.b, -M.c, M.a⟩) = ⟨1, 0, 0, 1⟩ := by
  simp [det] at h
  simp [mul, M2.mk.injEq]
  grind

/-- Trace is a cyclic invariant. -/
theorem tr_comm (M N : M2) : tr (mul M N) = tr (mul N M) := by
  simp [tr, mul]; grind

/-- THE KEY IDENTITY.  Splitting a train as `w = p.s` gives `MM(w) = Q * P` and
    `MM(s.p) = P * Q` with `P = MM(p)`, `Q = MM(s)`.  The endpoint value is the
    `(2,2)` entry, and the two differ by exactly the off-diagonal cross-product. -/
theorem conj_diff (P Q : M2) :
    (mul Q P).d - (mul P Q).d = P.b * Q.c - P.c * Q.b := by
  simp [mul]; grind

/-- CRITERION.  The two cyclic conjugates have the same endpoint value exactly when
    the off-diagonal vectors of the two blocks are proportional. -/
theorem conj_iff (P Q : M2) :
    (mul Q P).d = (mul P Q).d ↔ P.b * Q.c = P.c * Q.b := by
  constructor
  · intro h
    have := conj_diff P Q
    grind
  · intro h
    have := conj_diff P Q
    grind

/-- PALINDROMIC HALF-SHIFT, arithmetic core.  If the second block is the reversal of
    the first (`Q = tau P`), the endpoint values coincide. -/
theorem half_shift (P : M2) : (mul (tau P) P).d = (mul P (tau P)).d := by
  simp [mul, tau]; grind

/-- And the two products have equal traces, as `tr_comm` already gives. -/
theorem half_shift_tr (P : M2) : tr (mul (tau P) P) = tr (mul P (tau P)) :=
  tr_comm (tau P) P

/-- Both products are `tau`-symmetric, i.e. have equal diagonal entries -- the
    matrix form of "the train is a palindrome". -/
theorem half_shift_symmetric (P : M2) :
    (mul (tau P) P).a = (mul (tau P) P).d ∧ (mul P (tau P)).a = (mul P (tau P)).d := by
  simp [mul, tau]; grind

/-- SEPARATION.  The other boundary datum, `psi'(0) = -M.c`, differs by `2c(d-a)`,
    so it separates the pair exactly when `P.c ≠ 0` and `P.a ≠ P.d`. -/
theorem half_shift_derivative (P : M2) :
    (mul (tau P) P).c - (mul P (tau P)).c = P.c * (P.a - P.d) * 2 := by
  simp [mul, tau]; grind

end M2

-- Axiom profile: these must print `[propext, Quot.sound]` or a subset, and no `sorryAx`.
#print axioms M2.tau_offdiag
#print axioms M2.tau_anti
#print axioms M2.tr_comm
#print axioms M2.conj_diff
#print axioms M2.conj_iff
#print axioms M2.half_shift
#print axioms M2.half_shift_derivative
#print axioms M2.half_shift_symmetric
