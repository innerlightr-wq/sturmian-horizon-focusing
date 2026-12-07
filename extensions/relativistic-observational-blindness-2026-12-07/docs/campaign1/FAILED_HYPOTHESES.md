# Failed Hypotheses, Errors Made, and Refutations

Recorded in full, including errors I made and caught myself. A campaign that reports only
its successes is not auditable.

## Errors I made during this campaign

### 1. Wrong congruence — exactly the trap the brief warned about

I contracted the Riemann tensor on the **covariantly constant** null direction
`k = −∂_V` and got zero, and briefly treated that as meaningful. It is not: the focusing
ray is `ℓ = ∂_u` on the axis `X = Y = 0`. The brief had warned that "the parallel
propagation direction of the radiation is not necessarily the congruence experiencing
focusing", and I walked into it anyway. The zero result is now retained deliberately as
assertion **C2c**, a control.

### 2. Raychaudhuri sign

I wrote `θ' + θ²/2 + σ² = −(ψ₊''/ψ₊ + ψ₋''/ψ₋)`. The correct identity has `+` on the
right: `θ' + θ²/2 + σ² = ψ₊''/ψ₊ + ψ₋''/ψ₋ = −R_uu`. Fixed and verified symbolically
(D1d).

### 3. The curvature kernel is not what I first said when revising

Initially I claimed the curvature kernel is `ℝ·∂_v`; while revising I "corrected" this
to a 2-plane spanned by `∂_u` and `∂_v`, reasoning that nothing constrains `W^u`. That
revision was wrong: the pair symmetry `R_AuBu` **does** constrain `W^u`. The original
claim was right. Both the kernel route and the independent `∇X = 0` route are now
verified (B2c(1), B2c(2)).

### 4. Numerically miscalibrated thresholds

The first Checkpoint B run reported four FAILs. The cause was not mathematical: the
generator `(z(1−z))⁸(1+3z)` has peak `3.9×10⁻⁵`, so every profile was numerically tiny
and every distinctness test fell below its absolute cutoff. Fixed by normalising the
generator to unit peak. **The failing assertions were my thresholds, not the
mathematics** — but they had to fail loudly to be found, which is the point of the
harness.

### 5. Checkpoint E: three successive construction failures

- **mpmath too slow** — numerical second derivatives inside quadrature. Replaced with
  analytic polynomial bumps and fixed 20-point Gauss–Legendre on 400 panels.
- **Base not NEC-positive** — `f` ranged over `[−4.24, 4.06]`. Replaced with the concave
  base `ψ₀ = cos(ω(u−L))`, giving constant `f = 2ω²/ε₀ > 0`.
- **Perturbation too large in C²** — `f̃` went negative. Reduced to `s = 6×10⁻⁵` with
  wider bumps.

### 6. The Newton solve that would not converge — and was not a bug

The 2-D Newton iteration failed to converge, and I initially looked for a solver defect.
There was none. For a **constant-curvature** base the first-order constraints are
*exactly* degenerate: `δM₀ ∝ δI` identically, because `((ln ψ₀)')' = −ω²ψ₀⁻²`. The
kernel ratio is `1.000000000000 = ω²` with spread `2.22×10⁻¹⁶`. This is now one of the
more interesting findings of the campaign (E2g2), and it was found only by refusing to
blame the solver.

## Hypotheses of mine that were refuted

### D3b — the vacuum observer is NOT strictly coarser

I expected the vacuum endpoint observer, which reads only the even part of `ψ(0;·)`, to
be strictly coarser than the Ricci endpoint observer. **False.** It has exactly the same
degenerate fibres at every `n` tested. Proof of why: all roots of `ψ(0;·)` are positive
for nonnegative sources (D3c), so `A = ∏(1 − ε²/r_i²)` determines them. Discarding the
odd part loses nothing.

This refutation *strengthened* the campaign — it is what licenses D3d, that every sharp
modulus transfers verbatim to vacuum.

### Annihilation-style strengthening of the memory claim

I considered whether the degenerate pairs might share the **complete** Jacobi matrix.
**D2b refutes this**: the transverse derivatives `ψ'_±(0;ε)` differ in all 16 cases. Only
the position block coincides. This refutation is what makes `GEODESIC_MEMORY.md` an
honest document rather than an overclaim, and it is why the brief's caution about
"complete gravitational memory" is honoured quantitatively.

## Readings of the brief that I refuted rather than adopted

- The brief's stronger reading of degenerate pairs sharing complete Jacobi matrices —
  refuted (D2b above).
- Silent transfer of the fixed-positive-bound sharp theorem to the smooth compact-support
  sandwich class — **declined**, with the reason stated: a compactly supported smooth
  profile vanishes at the endpoints, so `b > 0` is impossible (B3g). The brief had asked
  for this to be stated explicitly if it arose, and it arose.

## Inherited items from prior campaigns, unresolved

- **A3 exhaustiveness** (Campaign II): the arbitrary-power family is not exhaustive;
  3 exceptions at `n = 8`. This produced the palindromic-block-word theorem, which is
  exhaustive to `n = 9` — but exhaustiveness beyond `n = 9` remains unverified.
- **Over-generalisation to arbitrary block words: refuted**, 244/340 fail.
- **Campaign I manifest** includes the volatile `out/RUNID`; documented, not fixed,
  because the release is published and the brief required preserving it.
- The **odd-prime injectivity conjecture** remains open and was deliberately **not**
  pursued, per the brief.
