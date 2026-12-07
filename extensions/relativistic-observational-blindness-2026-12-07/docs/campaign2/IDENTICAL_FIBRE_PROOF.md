# The Identical-Fibre Theorem

Scripts: `code/fpC.py` (11/11, continuous), `code/fpCd.py` (6/6, discrete, exhaustive).
Lean: `M2.sq_inj_pos`.

## Statement

For `0 ≤ f ≤ a` continuous on `[0,L]`, `f` not identically zero, let `P_f(z) = ψ_f(0;z)`
where

```
ψ'' = −(z/2) f ψ ,      ψ(L) = 1 ,   ψ'(L) = 0 .
```

Define the two observers

```
O_R(f)(z) = P_f(z)²            (isotropic Ricci endpoint area)
O_W(f)(z) = P_f(z) P_f(−z)     (fixed-polarization vacuum endpoint area)
```

> **Theorem C.** `O_R(f) = O_R(g)  ⟺  P_f = P_g  ⟺  O_W(f) = O_W(g)`.

Both observers have the **same complete invariant**: the zero multiset of `P_f`. They
therefore induce the *same* equivalence relation on admissible profiles.

## Attribution of the proof steps

**Steps 1–3 below are essentially classical Krein-string theory and are attributed.** For
the Krein–Stieltjes string, the characteristic function is known to be entire of order
`≤ 1/2` with real positive zeros and a genus-zero product representation, and Krein's
correspondence makes the characteristic function a complete invariant of the string up to
reparametrisation. See M. G. Krein's work on the inverse string problem and, for a modern
treatment with the continued-fraction solution, Eckhardt–Kostenko / "Continued fraction
solution of Krein's inverse problem" (arXiv:1101.2989), and Kac–Krein's two-spectra
results.

**Step 4 is the new observation**: that the *even* product `P_f(z)P_f(−z)` — which is what
a fixed-polarization vacuum observer actually measures — determines `P_f` itself, so the
vacuum observer and the Ricci observer have the *same* fibres. The three classical steps
are reproduced here, with machine checks, only because Step 4 depends on all of them and
the conclusion would be unsafe if any were misapplied.

## Proof

**Step 1 — growth. The constant profile is extremal, exactly.**

The Volterra series for the terminal-value problem is `ψ = 1 − (z/2)Kψ` with

```
(Kg)(u) = ∫_u^L (t−u) f(t) g(t) dt ,     P_f(z) = Σ_m (−z/2)^m J_m ,   J_m = (K^m 1)(0).
```

For `f ≡ a` the problem solves in closed form, `ψ = cos(√(za/2)(L−u))`, so

```
P_a(z) = cos(L√(za/2)) = Σ_m (−1)^m (a L² z/2)^m/(2m)!    ⟹    J_m(a) = a^m L^{2m}/(2m)!
```

**exactly**. The claimed coefficient bound is therefore not an estimate at all — it is
the *value* of `J_m` on the constant profile. Since the kernel `(t−u)f(t)` is nonnegative
and every `J_m` is an iterated integral of nonnegative quantities, monotonicity gives

```
0 ≤ J_m(f) ≤ J_m(a) = a^m L^{2m}/(2m)!      for every 0 ≤ f ≤ a.
```

Verified over 5 profiles × 15 coefficients (75 checks, 0 violations), with the constant
case matching the closed form to a maximum relative defect of `5.1×10⁻⁵`. Hence

```
|P_f(z)| ≤ Σ_m (|z|/2)^m J_m(f) ≤ cosh( L √(a|z|/2) ) ,
```

so `P_f` is entire of **order at most 1/2**, and this is sharp: the constant profile
attains it, with zeros `z_k = (2k+1)²π²/(2aL²)`.

**Step 2 — every zero is real and positive.**

Let `P_f(z) = 0`, i.e. `ψ(0) = 0`. Multiplying the equation by `conj(ψ)` and integrating,
the boundary term `[ψ' conj(ψ)]_0^L` vanishes at `u = L` because `ψ'(L) = 0` and at
`u = 0` because `ψ(0) = 0`. So

```
∫_0^L |ψ'|²  =  (z/2) ∫_0^L f |ψ|² .                          (*)
```

Both integrals are real and nonnegative. If `∫f|ψ|² = 0` then `∫|ψ'|² = 0`, so `ψ` is
constant, so `ψ ≡ ψ(L) = 1`, contradicting `ψ(0) = 0`. Hence `∫f|ψ|² > 0` and `z` is a
ratio of two positive reals.

This uses only `f ≥ 0` and `f` not a.e. zero — **profiles vanishing on subintervals are
covered**, and nothing is assumed about `z` in advance. Verified: 15 located zeros across
5 profiles, all positive, with `(*)` holding to a maximum relative defect of
`3.23×10⁻⁷`.

**Step 3 — Hadamard, with no exponential factor.**

`P_f` is entire of order `≤ 1/2 < 1` and `P_f(0) = J_0 = 1`, so `0` is not a zero.
Hadamard's factorization gives `P_f(z) = z^q e^{g(z)} ∏(1 − z/z_k)` with `deg g ≤ order`;
here `q = 0` and `deg g ≤ 1/2` forces `g` **constant**, and `P_f(0) = 1` forces
`e^g = 1`. The genus-zero product converges because `Σ 1/|z_k| < ∞` for order `< 1`.
Therefore

```
P_f(z) = ∏_k (1 − z/r_k) ,      every r_k > 0 .
```

**This is the step that closes the gap.** Mere separation of positive from negative zeros
would leave a nonvanishing entire factor possible; the order bound is what excludes it.
Verified numerically: the genus-zero product over 4000 zeros reproduces direct
integration to `1.4×10⁻⁵`, `6.0×10⁻⁵` and `2.5×10⁻⁴` at `z = 0.7, 3, 11`.

**Step 4 — the even product determines the multiset.**

```
O_W(f)(z) = ∏_k (1 − z/r_k)(1 + z/r_k) = ∏_k (1 − z²/r_k²)
```

determines `{r_k²}`, and positivity (Step 2) recovers `{r_k}`, hence `P_f` by Step 3.
Likewise `O_R = P_f²` determines `{r_k}`. The sign in `P_f = ±P_g` is fixed by
`P_f(0) = P_g(0) = 1`. ∎

The recovery step `r² = s² ∧ r,s > 0 ⟹ r = s` is formalised in Lean as
`M2.sq_inj_pos`.

## The discrete case: no Hadamard needed, and exhaustively verified

For positive point-pulse trains `P_f` is a **polynomial**, so the product is finite and
Step 3 is automatic. Verified with exact rational arithmetic:

- `P_f(0) = 1` for all binary words of length 1..6;
- every coefficient of `P_f` alternates in sign — exhaustive over all words of length
  1..7 on `{1,2,3}` (3279 words);
- `P_f(ε) > 0` for `ε = −1, −3, −10`, exactly, over all binary words of length 1..6.

Then the two observers' fibres were compared **exhaustively**:

| alphabet | `n` | words | `O_R` classes | `O_W` classes | partitions equal |
|---|---|---|---|---|---|
| {1,2} | 4 | 16 | 15 | 15 | yes |
| {1,2} | 6 | 64 | 60 | 60 | yes |
| {1,2} | 8 | 256 | 245 | 245 | yes |
| {1,2,3} | 6 | 729 | 714 | 714 | yes |
| {1,2,3} | 8 | 6561 | 6510 | 6510 | yes |
| {1,3,7} | 8 | 6561 | 6510 | 6510 | yes |

21 (alphabet, length) cases, **20182 words**, identical set partitions in every case. The
test is not vacuous: 9 of the 21 cases exhibit genuine collisions for *both* observers
simultaneously.

## What fails for sign-indefinite profiles

For **any** `f`, `P_{−f}(z) = P_f(−z)` directly from the equation, hence

```
O_W(−f)(z) = P_f(−z) P_f(z) = O_W(f)(z)      IDENTICALLY.
```

The vacuum observer can therefore **never** distinguish `f` from `−f`. Verified to
`0.00×10⁰` — exactly, not approximately — while `O_R(f) ≠ O_R(−f)` with a difference of
`0.4465`. A sign-indefinite profile also acquires negative zeros (located near
`z = −13.7` and `z = −26.9`), breaking Step 2.

So on a sign-indefinite class the vacuum observer is **strictly coarser** and Theorem C is
**false**. Nonnegativity is not a cosmetic hypothesis.

## Scope

Theorem C says two different **observation maps**, defined on a common admissible profile
class, induce the **same equivalence relation**. It does **not** say that a Ricci
spacetime and a vacuum spacetime are physically equivalent — they are not: one is
conformally flat pure radiation, the other is Ricci-flat with nonzero Weyl curvature.

It is also an exact statement about the entire function `P_f`. It is **not** a claim of
stable recovery from noisy finite-amplitude data: the recovery runs through the zero
multiset, and truncating the amplitude range or adding noise is a separate, harder
question that is not addressed.
