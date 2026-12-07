/-
  The arithmetic core of the relativistic boundary-blindness campaign.

  Lean 4, CORE ONLY: no imports, no Mathlib.  Everything below is stated for 2x2
  integer matrices, which is where the campaign's algebra actually lives: the
  transverse Jacobi transfer matrix of a plane wave is a unimodular 2x2 matrix, and
  every exact statement about what boundary data can and cannot see is a polynomial
  identity in its four entries.

  What is formalised:
    tau_det          the reflection involution preserves the determinant
    tau_involutive   it is an involution
    tau_offdiag      it FIXES the off-diagonal entries (the heart of the blindness)
    tau_antihom      it is an anti-homomorphism -- UNCONDITIONALLY, no det hypothesis
    exchange         the exchange criterion: the (2,2) entries of QP and PQ differ by
                     exactly P12 Q21 - P21 Q12
    palindrome_diag  a tau-fixed matrix has equal diagonal entries
    offdiag_product  unimodularity plus a shared diagonal forces a shared off-diagonal
                     product, so the two off-diagonal entries cannot vary independently

  The last two are the Lean form of assertions E1c and E1e.
-/

structure M2 where
  a : Int    -- (1,1)
  b : Int    -- (1,2)
  c : Int    -- (2,1)
  d : Int    -- (2,2)
deriving DecidableEq

namespace M2

def det (M : M2) : Int := M.a * M.d - M.b * M.c

def mul (M N : M2) : M2 :=
  { a := M.a * N.a + M.b * N.c
  , b := M.a * N.b + M.b * N.d
  , c := M.c * N.a + M.d * N.c
  , d := M.c * N.b + M.d * N.d }

/-- The reflection involution: swap the diagonal, fix the off-diagonal.
    For a unimodular `M` this is `S M⁻¹ S` with `S = diag(1,-1)`. -/
def tau (M : M2) : M2 := { a := M.d, b := M.b, c := M.c, d := M.a }

theorem tau_det (M : M2) : (tau M).det = M.det := by
  simp [tau, det]; grind

theorem tau_involutive (M : M2) : tau (tau M) = M := by
  cases M; rfl

/-- The off-diagonal entries are FIXED by the involution.  This single fact is what
    makes a time-reversed profile share a boundary observable with the original. -/
theorem tau_offdiag (M : M2) : (tau M).b = M.b ∧ (tau M).c = M.c := by
  cases M; exact ⟨rfl, rfl⟩

/-- `tau` is an anti-homomorphism.  No determinant hypothesis is needed: this is a
    polynomial identity in the eight entries. -/
theorem tau_antihom (M N : M2) : tau (mul M N) = mul (tau N) (tau M) := by
  simp [tau, mul]; grind

/-- The exchange criterion.  Reading the word `p` then `s` composes as `mul Q P`, and
    the reversed order as `mul P Q`; their (2,2) entries differ by exactly
    `P.b * Q.c - P.c * Q.b`.  The boundary observable is blind to the exchange
    precisely when this vanishes. -/
theorem exchange (P Q : M2) :
    (mul Q P).d - (mul P Q).d = P.b * Q.c - P.c * Q.b := by
  simp [mul]; grind

/-- A palindrome -- a profile fixed by reflection -- has a transfer matrix fixed by
    `tau`, hence equal diagonal entries.  This is assertion E1c: displacement memory
    and the endpoint area observable coincide for such a profile. -/
theorem palindrome_diag {M : M2} (h : tau M = M) : M.a = M.d := by
  have h1 : (tau M).a = M.a := by rw [h]
  simp [tau] at h1
  exact h1.symm

/-- Assertion E1e.  If two unimodular matrices share both diagonal entries, their
    off-diagonal PRODUCTS agree.  So the two off-diagonal entries are exchanged in a
    correlated way; they are not independent degrees of freedom. -/
theorem offdiag_product {M N : M2}
    (hM : M.det = 1) (hN : N.det = 1) (ha : M.a = N.a) (hd : M.d = N.d) :
    M.b * M.c = N.b * N.c := by
  simp [det] at hM hN
  grind

/-- Consequence, in the form used in the report: for a palindromic unimodular transfer
    matrix the off-diagonal product is determined by the single diagonal value. -/
theorem palindrome_offdiag_product {M : M2} (h : tau M = M) (hM : M.det = 1) :
    M.b * M.c = M.a * M.a - 1 := by
  have hd := palindrome_diag h
  simp [det] at hM
  grind


/-- **Theorem F's algebraic heart.**  Two nonnegative quantities summing to zero must
    both vanish.  In the rigidity proof these are `2k^2 \int psi^{-2} r` (nonnegative by
    the transfer constraint together with `e^{-2r} >= 1-2r`) and `\int (r')^2`. -/
theorem rigidity_core {x y : Int} (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x + y = 0) :
    x = 0 ∧ y = 0 := by
  grind

/-- The ONE-SIDED corollary: if the second quantity is strictly positive the sum cannot
    vanish, so the total integrated curvature strictly decreases. -/
theorem rigidity_sign {x y : Int} (hx : 0 ≤ x) (hy : 0 < y) : x + y ≠ 0 := by
  grind

/-- **Theorem C's algebraic heart (C4).**  The vacuum observer sees
    `prod (1 - z^2/r_k^2)`, so it determines each `r_k^2`; positivity then recovers
    `r_k` itself.  This is that recovery step. -/
theorem sq_inj_pos {r s : Int} (hr : 0 < r) (hs : 0 < s) (h : r * r = s * s) : r = s := by
  have e1 : (r - s) * (r + s) = r * r - s * s := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm s r]; omega
  have hz : (r - s) * (r + s) = 0 := by rw [e1, h, Int.sub_self]
  rcases Int.mul_eq_zero.mp hz with h1 | h2
  · omega
  · omega

/-- **Theorem B's algebraic heart.**  An affine map of the null coordinate carries the
    support `[0,L]` onto `[0,L]` only if its scale factor has modulus one; the two
    survivors are the identity and the reflection. -/
theorem support_forces_unit {a L : Int} (hL : 0 < L) (h : a * L = L ∨ a * L = -L) :
    a = 1 ∨ a = -1 := by
  have hL0 : L ≠ 0 := Int.ne_of_gt hL
  rcases h with h | h
  · left
    have hz : (a - 1) * L = 0 := by rw [Int.sub_mul, h, Int.one_mul, Int.sub_self]
    rcases Int.mul_eq_zero.mp hz with h1 | h2
    · omega
    · exact absurd h2 hL0
  · right
    have hz : (a + 1) * L = 0 := by rw [Int.add_mul, h, Int.one_mul]; omega
    rcases Int.mul_eq_zero.mp hz with h1 | h2
    · omega
    · exact absurd h2 hL0

/-- The orbit step that finishes Theorem B: a palindromic profile is fixed by the
    reflection, so its orbit under `{identity, reflection}` is a single point, and a
    distinct profile cannot lie in it.  Stated abstractly for an involution `t`. -/
theorem orbit_singleton {α : Type} [DecidableEq α] (t : α → α) (x y : α)
    (hfix : t x = x) (hne : y ≠ x) : y ≠ x ∧ y ≠ t x := by
  refine ⟨hne, ?_⟩
  rw [hfix]; exact hne

/-- **The cyclic-exchange trace identity.**  For words `p.s` and `s.p` the transfer
    matrices are `Q P` and `P Q`, and their traces agree UNCONDITIONALLY -- no
    palindromicity and no determinant hypothesis.  Combined with `det = 1`, equality of
    one diagonal entry then forces equality of the other, and hence of the off-diagonal
    product.  This is the algebraic core of the extension of the memory decomposition
    beyond palindromes. -/
theorem trace_cyclic (M N : M2) :
    (mul M N).a + (mul M N).d = (mul N M).a + (mul N M).d := by
  simp [mul]; grind

/-- Consequence used in the memory section: under cyclic exchange, equality of the
    (2,2) entries forces equality of the (1,1) entries. -/
theorem cyclic_diag_transfer {M N : M2}
    (h : (mul M N).d = (mul N M).d) : (mul M N).a = (mul N M).a := by
  have ht := trace_cyclic M N
  grind

end M2

/-
  Axiom audit, run on every compile.  A failed tactic can silently insert `sorryAx` into a
  theorem that compiles without error -- this happened in an earlier campaign and was
  caught only here.  None of the theorems below may depend on `sorryAx`.

  SCOPE: these are SELECTED ELEMENTARY ALGEBRAIC CORES.  Formalising them does NOT
  verify the differential geometry, the entire-function arguments, the quadrature, or
  the manuscript.  Each is the finite algebraic step on which a larger analytic proof
  turns, and nothing more is claimed.
-/
#print axioms M2.tau_det
#print axioms M2.tau_involutive
#print axioms M2.tau_offdiag
#print axioms M2.tau_antihom
#print axioms M2.exchange
#print axioms M2.palindrome_diag
#print axioms M2.offdiag_product
#print axioms M2.palindrome_offdiag_product
#print axioms M2.rigidity_core
#print axioms M2.rigidity_sign
#print axioms M2.sq_inj_pos
#print axioms M2.support_forces_unit
#print axioms M2.orbit_singleton
#print axioms M2.trace_cyclic
#print axioms M2.cyclic_diag_transfer
