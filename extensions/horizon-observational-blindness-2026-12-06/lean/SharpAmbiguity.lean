/-
  Arithmetic cores for Campaign II.  Lean 4 core only, NO imports, no mathlib.

  FORMALISED here:
    * the 2x2 block-exchange identity and criterion (carried over, re-proved);
    * the D(N) lemma behind the palindromic-block-word theorem:
        if K and M have PROPORTIONAL off-diagonal vectors in the sense
        K.b * g = K.c * f and M.b * g = M.c * f, then K*M*K does too;
    * the rearrangement/second-moment identity
        S(m) - S(m-l) - S(l) = 4 * m * l * (m-l),   S(r) = r*(4r^2-1)/3,
      which is STEP 3 of the sharp discrete theorem, in the cleared form
        m*(4m^2-1) - (m-l)*(4(m-l)^2-1) - l*(4l^2-1) = 12*m*l*(m-l);
    * the odd-count comparison  2l(m-l) + m - 2l - 1 <= 2*floor(m^2/4)  is NOT
      formalised (it needs a floor case split); see below.

  NOT FORMALISED, and this matters: that M.d is psi(0) for the Raychaudhuri problem;
  the Volterra hierarchy; the bathtub principle; the continuous extremisers; the
  inverse-string reconstruction; the minimax identity; anything about horizons.
  Formalising 2x2 matrix algebra and one polynomial identity is NOT machine
  verification of the physical model.
-/

structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving Repr, DecidableEq

namespace M2

def mul (M N : M2) : M2 :=
  ⟨M.a * N.a + M.b * N.c, M.a * N.b + M.b * N.d,
   M.c * N.a + M.d * N.c, M.c * N.b + M.d * N.d⟩

def tau (M : M2) : M2 := ⟨M.d, M.b, M.c, M.a⟩

/-- `tau` exchanges the diagonal and FIXES both off-diagonal entries. -/
theorem tau_offdiag (M : M2) : (tau M).b = M.b ∧ (tau M).c = M.c := by
  constructor <;> rfl

/-- `tau` is an anti-homomorphism. -/
theorem tau_anti (M N : M2) : tau (mul M N) = mul (tau N) (tau M) := by
  simp [tau, mul, M2.mk.injEq]; grind

/-- THE BLOCK-EXCHANGE IDENTITY.  `w = p.s` gives `Q*P`, `v = s.p` gives `P*Q`, and the
    endpoint entries differ by exactly the off-diagonal cross-product. -/
theorem conj_diff (P Q : M2) :
    (mul Q P).d - (mul P Q).d = P.b * Q.c - P.c * Q.b := by
  simp [mul]; grind

/-- THE CRITERION, as a determinant condition. -/
theorem conj_iff (P Q : M2) :
    (mul Q P).d = (mul P Q).d ↔ P.b * Q.c - P.c * Q.b = 0 := by
  have h := conj_diff P Q
  constructor
  · intro hh; grind
  · intro hh; grind

/-- THE D(N) LEMMA, the engine of the palindromic-block-word theorem.  If `K` and `M`
    both have off-diagonal vector proportional to `(f, g)`, then so does `K*M*K`. -/
theorem D_conj (K M : M2) (f g : Int)
    (hK : K.b * g = K.c * f) (hM : M.b * g = M.c * f) :
    (mul (mul K M) K).b * g = (mul (mul K M) K).c * f := by
  simp [mul]
  grind

/-- Specialised to the generator itself: `tau N` lies in `D(N)`, since `tau` fixes the
    off-diagonals.  This is the base case of the induction. -/
theorem D_tau (N : M2) : (tau N).b * N.c = (tau N).c * N.b := by
  simp [tau]; grind

/-- STEP 3 of the sharp discrete theorem, in cleared form.  With
    `S(r) = r(4r^2-1)/3`, this is `S(m) - S(m-l) - S(l) = 4 m l (m-l)`. -/
theorem sum_odd_squares_gap (m l : Int) :
    m * (4*m*m - 1) - (m - l) * (4*(m - l)*(m - l) - 1) - l * (4*l*l - 1)
      = 12 * m * l * (m - l) := by
  grind

/-- Hence the even-count range: `D(2l) = 2 m l (m-l) = n l (m-l)` with `n = 2m`,
    after dividing the cleared identity by 6. -/
theorem even_count_range (m l : Int) :
    m * (4*m*m - 1) - (m - l) * (4*(m - l)*(m - l) - 1) - l * (4*l*l - 1)
      = 6 * (2 * m * l * (m - l)) := by
  grind

/-- The odd-count range, as an identity (its COMPARISON with the even maximum involves
    a floor and is left to the paper). -/
theorem odd_count_range (m l : Int) :
    2 * m * l * (m - l) + m * (m - 2*l - 1)
      = m * (2*l*(m - l) + m - 2*l - 1) := by
  grind

/-- `l (m-l) <= m^2/4` in cleared integer form: `4 l (m-l) <= m^2`. -/
theorem sq_nonneg (k : Int) : 0 ≤ k * k := by
  rcases Int.le_total 0 k with h | h
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -k := by omega
    have := Int.mul_nonneg h2 h2
    grind

/-- `l (m-l) <= m^2/4` in cleared integer form: `4 l (m-l) <= m*m`. -/
theorem product_le_quarter_square (m l : Int) : 4 * l * (m - l) ≤ m * m := by
  have h : 0 ≤ (m - 2*l) * (m - 2*l) := sq_nonneg (m - 2*l)
  grind

/-- COMPOSITE LENGTHS, block-sum identity.  With `C_t = m(t - (d-1)/2)` the partial
    sums `A_r = sum_{t<r} C_t` satisfy `2 A_r = -m r (d - r)` in cleared form. -/
theorem block_partial_sum (m d r : Int) :
    m * r * (r - 1) - m * r * (d - 1) = -(m * r * (d - r)) := by
  grind

/-- With `j + k = d`, the two partial sums combine to `A_j + A_k = -m j k`,
    cleared of the factor one half. -/
theorem block_pair_sum (m j k : Int) :
    -(m * j * ((j + k) - j)) - (m * k * ((j + k) - k)) = -(2 * (m * j * k)) := by
  grind

/-- The local first moment of `X = a^l b^(m-l)`, cleared: `2 m_1 = -(a-b) l (m-l)`. -/
theorem block_first_moment (a b m l : Int) :
    2 * ((a - b) * (l * (l - 1) - l * (m - 1))) / 2 = -((a - b) * (l * (m - l))) := by
  grind

/-- GEOMETRIC-MEAN DEFICIT, cleared form.  With `g` a square root of `ab`,
    `(a + b - 2g) * f - ((a+b) f - f^2 - ab) = (f - g)^2`, so the deficit
    `F_max - F(f)` is a square over a positive quantity and vanishes exactly at
    `f = g = sqrt(ab)`.  (The division by `4(a-b) f` is omitted; it is positive.) -/
theorem geometric_mean_deficit (a b f g : Int) (hg : g * g = a * b) :
    (a + b - 2*g) * f - ((a + b) * f - f * f - a * b) = (f - g) * (f - g) := by
  grind

/-- SEPARATION.  The complementary boundary entry differs by `2 c (a - d)`. -/
theorem half_shift_derivative (P : M2) :
    (mul (tau P) P).c - (mul P (tau P)).c = P.c * (P.a - P.d) * 2 := by
  simp [mul, tau]; grind

end M2

#print axioms M2.tau_offdiag
#print axioms M2.tau_anti
#print axioms M2.conj_diff
#print axioms M2.conj_iff
#print axioms M2.D_conj
#print axioms M2.D_tau
#print axioms M2.sum_odd_squares_gap
#print axioms M2.even_count_range
#print axioms M2.odd_count_range
#print axioms M2.sq_nonneg
#print axioms M2.product_le_quarter_square
#print axioms M2.block_partial_sum
#print axioms M2.block_pair_sum
#print axioms M2.block_first_moment
#print axioms M2.geometric_mean_deficit
#print axioms M2.half_shift_derivative
