# Exact Boundary Observational Blindness in General Relativity

**Campaign:** `relativistic-boundary-observational-blindness-2026-12-07`
**Author:** Elias De Jesús (ORCID 0009-0007-0190-9143)
**Date:** 7 December 2026
**Status:** complete; 94/94 assertions pass; 8 Lean theorems, 0 `sorry`, no `sorryAx`.

---

## 1. The question

The published horizon-focusing work (`10.5281/zenodo.24909194` and the
`sturmian-horizon-focusing` v1.0.0 release) proves exact observational blindness for a
shortcut Raychaudhuri equation `ψ'' = −(ε/2) f ψ` on `[0,L]` with `ψ(L)=1`, `ψ'(L)=0`:
two distinct stress profiles can produce the *same* endpoint area response
`ΔA_f(ε) = 1 − ψ_f(0;ε)²` at **every** amplitude `ε`, not merely to some perturbative
order.

That is a statement about an ODE. This campaign asks whether it is a statement about
**general relativity**: are the two profiles realised by genuine, exact solutions of the
Einstein field equations, are the resulting spacetimes physically inequivalent rather
than related by a coordinate change, and what exactly does the blindness cost an
observer?

The answers are yes, yes, and *one entry of a unimodular 2×2 matrix*.

## 2. What was established

**(A) The model is an exact solution of Einstein's equations, twice over.**
The Rosen metric `ds² = −2dudv + ψ²(dx²+dy²)` has a single nonzero Ricci component
`R_uu = −2ψ''/ψ`, vanishing scalar curvature, and **vanishing Weyl tensor**. With
`ψ'' = −(ε/2)fψ` the field equations give `R_uu = εf`, so the source is null radiation
`T = (εf/8πG) du⊗du`. Conservation is automatic, and NEC, WEC, SEC and DEC all hold
**if and only if `εf ≥ 0`** — precisely the nonnegativity the published source class
already assumed. The equivalent Brinkmann form is `H = −(ε/2)f(X²+Y²)`, with the
explicit transformation `X = ψx`, `Y = ψy`, `V = v + ½ψψ'(x²+y²)` verified
symbolically. A second, genuinely **vacuum** realisation uses the anisotropic profile
`H = −(ε/2)f(X²−Y²)`, for which `R_μν = 0` identically while the Weyl tensor is
nonzero.

These are two different physical systems and must not be conflated: the isotropic case
is **conformally flat pure radiation, not a vacuum gravitational wave**.

**(B) The blindness is not a coordinate artefact.** This was the publication gate, and
it is cleared by an argument derived here rather than quoted. Two independent symbolic
routes show that the space of covariantly constant vector fields is exactly `ℝ·∂_v`,
so the parallel null direction is an invariant. Lowering gives `k = −du`, so the affine
parameter `u` is canonical up to `u ↦ αu + β`. The frame-free closing step is that the
**entire Ricci tensor is `ρ(u) k⊗k` with `ρ = εf`**, so `ρ` is an invariantly defined
scalar function and any isometry must act by
`ρ_B(αu+β) = α^{−2} ρ_A(u)`.

That pins the residual action on profiles to the two-parameter affine group. Applied to
smooth compactly supported witnesses it gives:

> **Theorem B.** Let `f_A, f_B` be continuous, nonnegative, not identically zero, with
> support exactly `[0,L]`, with `f_A` a palindrome (`f_A(u) = f_A(L−u)`) and
> `f_A ≠ f_B`. Then the plane waves with profiles `f_A` and `f_B` are **not isometric**.

The proof is a counting argument: matching supports forces `|α| = 1`, leaving only the
identity and the reflection about `L/2`; the reflection fixes a palindrome; so the orbit
of `f_A` is the single point `{f_A}`. In the vacuum class the residual group is larger —
a transverse rotation by `π/2` sends `f ↦ −f` — and nonnegativity handles the extra
element. For a sign-indefinite profile class it would not, and that is stated as a
limitation.

**(C) Smooth sandwich witnesses exist and are exactly degenerate.** With an asymmetric
unit-peak generator `g` of compact support on `[0,L/2]`, the half-shift pair
`f_A = g·g^rev` and `f_B = g^rev·g` gives two genuine sandwich waves — flat before and
after the burst — that are distinct (`max|f_A − f_B| = 0.177`) yet share the endpoint
area response to `7×10⁻¹³` at amplitudes up to `ε = 60`, while the complementary
boundary datum `ψ'(0)` separates them by `0.47` at that amplitude. Both are
palindromes, both have total integrated curvature `0.296261892565` and the same first
moment, and they differ in the second moment by `2.34×10⁻³`.

**(D) The blindness is exactly one matrix entry.** The transverse Jacobi transfer matrix
`Φ(L,0) = [[c₁₁,c₁₂],[c₂₁,c₂₂]]` is unimodular, and the published area response is
`ΔA = 1 − c₂₂²`. So the observable is the final transverse velocity of a geodesic
launched from the axis with unit transverse velocity — *one* memory component. Because
both witnesses are palindromes, the reflection involution fixes each transfer matrix and
swaps its diagonal, forcing `c₁₁ = c₂₂` separately for each; the **displacement memory
is therefore shared too**, and `det Φ = 1` then forces the off-diagonal **product** to
be shared. What is not shared is either off-diagonal entry alone: the velocity memory of
an initially static geodesic, `c₂₁`, differs by up to `9.6×10⁻²`. Complete memory
separates the pair. **Endpoint-area equivalence does not imply equality of complete
gravitational memory**, and no such claim is made.

**(E) A much deeper degeneracy exists at fixed amplitude.** Adding the integral
`I = ∫₀^L ψ⁻²` to the boundary jet gives the full transfer matrix of the fixed-amplitude
problem. A two-bump perturbation can be tuned so that the **complete** transfer matrix
is unchanged to `0.00×10⁰` while the profile moves by `0.136` in sup norm and stays
strictly positive, so NEC still holds. The construction has an instructive obstruction:
for a **constant-curvature** base the first-order constraints are exactly degenerate —
the kernel ratio is identically `ω² = 1.0` with spread `2.2×10⁻¹⁶`, because
`((ln ψ₀)')' = −ω²ψ₀⁻²` — and a non-constant base is required. The implicit function
theorem then gives an infinite-dimensional family.

**(F) The interior is fully reconstructible, and this is the central structural point.**
With `A = ψ²`,
```
−A''/A + (A')²/(2A²)  =  −2ψ''/ψ  =  R_uu
```
exactly. An observer with the area at **every** intermediate `u` recovers the stress
profile pointwise, with no quadrature and no inverse problem. **The blindness is a
property of endpoint data alone**, not a limit on curvature reconstruction from
complete histories. Any reading of this work as "general relativity cannot determine
curvature" is wrong.

**(G) The thermodynamic bookkeeping is blind too.** Jacobson's Clausius relation uses
the heat flux with the *affine* weight, `δQ ∝ ∫λ T_ab k^a k^b`. Both witnesses are
palindromes about `L/2`, so they share the total mass **and** the first moment: the
affine-weighted flux agrees to `2.5×10⁻¹⁵` (`0.148130946282` for both). Separation
appears only at the second affine moment, which the Clausius relation does not use. This
says two non-isometric solutions can share the entropy change, the heat flux and the
endpoint area. It says **nothing** about the validity of the Einstein equation — which
holds exactly in both spacetimes and generated them — and nothing about any microscopic
origin of gravity.

## 3. The hierarchy

| level | observable | witness 1 | witness 2 |
|---|---|---|---|
| `O₀` | all polynomial scalar curvature invariants | agree (all vanish) | agree |
| `O₁` | endpoint area at one amplitude | agree | agree |
| `O₂` | endpoint area at **all** amplitudes | agree, `1.6×10⁻¹³` | agree |
| `O₃` | endpoint area **and** normal derivative | **separate**, `9.6×10⁻²` | agree |
| `O₄` | full transverse Jacobi matrix | separate | agree |
| `O₅` | fixed-amplitude full transfer matrix | separate | agree, `0.00×10⁰` |
| `O₆` | area history `A(u)` on `[0,L]` | separate | **separate** |

Witness 1 is the half-shift sandwich pair; witness 2 is the fixed-amplitude pair of (E).
The two place their first strict step at different levels, so every inclusion shown is
strict with an explicit certificate. `O₆` is complete by (F), so the hierarchy
terminates.

## 4. Originality

The equivalence problem for vacuum pp-waves is **solved in the literature** by the
Karlhede algorithm (Milson, McNutt, Coley, arXiv:1209.5081), which supplies Cartan
invariants and needs at most fourth-order covariant derivatives. Theorem B is an
explicit elementary instance of a classification that already exists in principle; **no
new classification result is claimed**. That the pp-wave family contains mutually
non-isometric subfamilies parametrised by free functions is also standard.

The closest adjacent work is Flanagan, Grant, Harte and Nichols, *Persistent
gravitational wave observables: Nonlinear plane wave spacetimes*, Phys. Rev. D **101**,
104033 (2020). Their "degeneracy" is a set of relations **among different observables
within a single spacetime**, and the nonlinear relation they highlight is the Wronskian
`a ḃ − ȧ b` — which is exactly the `det Φ = 1` that forces result (D) above. The notion
here is different: **two non-isometric spacetimes sharing one observable**. The
combination — an exact, all-amplitude, non-perturbative coincidence of a boundary
observable between two certified non-isometric exact solutions, with the shared and
unshared memory components identified entry by entry — **was not located in the
literature reviewed**. No claim of exhaustive originality is made.

See `PRIOR_ART.md` for the full audit.

## 5. Scope and what is *not* claimed

- Vanishing scalar invariants **do not** imply flatness or the absence of physically
  observable gravity. The tidal matrix along the focusing ray is nonzero and
  detectable; only the *polynomial* scalar invariants vanish, and non-polynomial
  (Cartan) invariants need not — see Coley, Hervik, Pelavas, CQG **26**, 055016 (2009).
- The parallel propagation direction of the radiation is **not** the congruence that
  focuses. Contracting on `k` gives zero in both classes; this was an actual error
  caught mid-campaign.
- Different perturbative orders of different observables are **not** different rates of
  physical time.
- The sharp fixed-positive-bound theorem of the published work is **not** transferred to
  the compact-support sandwich class: a smooth compactly supported profile cannot have a
  strictly positive lower bound on `[0,L]`. Approximation is kept distinct from
  attainment.
- Nothing here establishes a microscopic origin of gravity, bears on quantum gravity, or
  constitutes a theory of Bell inequalities or emergent spacetime.
- The isotropic realisation is pure radiation, not a vacuum gravitational wave.

## 6. Manuscript recommendation

**Write one.** The §15 test was whether the campaign goes substantively beyond
re-expressing the published equation in plane-wave coordinates. It does, on four counts:
the certified non-isometry via an invariantly derived residual group (Theorem B); the
entry-by-entry identification of which memory components are shared and which are not;
the fixed-amplitude full-transfer degeneracy together with its constant-curvature
obstruction; and the exact interior-reconstruction identity that bounds the result's
scope from above. A manuscript should lead with the hierarchy of §3 and the scope
statement of §5, and must carry the Karlhede attribution of §4 up front.

Recommended framing: *what two cross-sections of a null-radiation spacetime can and
cannot carry* — a limitative result about boundary data, not about general relativity.
