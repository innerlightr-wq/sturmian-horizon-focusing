# Prior Art and Originality — Final Audit

Checkpoint J. Searches and full-text checks conducted 7 December 2026. Bibliographic
metadata was verified against the sources themselves, not taken from earlier prompts.
**No exhaustive priority is claimed**; the operative phrase is *not located in the
literature reviewed*.

---

## THE DECISIVE FINDING, and a correction to an earlier draft

**Holland, J. and Sparling, G.** *Sachs equations and plane waves II: Isometries and
conformal isometries.* arXiv:2405.12748 [math-ph], 21 May 2024.

This paper was listed in the brief for review. Reading it changes two claims.

**(i) Theorem 7 is the residual-group classification.** Verbatim: the Brinkmann metrics
`G, Ḡ` are isometric *if and only if* `Ū` is an image of `U` under an affine
transformation `ū = a(u−u₀)`, `a` a nonzero real constant, and there exists a constant
`γ ∈ O(n)` with `a² γᵀ p̄(ū) γ = p(u)`; the isometry is then `x̄ = γx`, `v̄ = v/a`.

This is **exactly** the action `f ↦ α^{−2}f((·−β)/α)` plus a constant rotation, for
general `n` and general matrix profiles — *more general* than the two classes treated in
this campaign. An earlier draft of Checkpoint B presented this as "derived rather than
cited", on the grounds that Blau's lecture notes state only that a plane wave is
"specified **almost** uniquely by `A_ab(u)`". That justification does not survive contact
with Holland–Sparling. **The symbolic derivation in `code/fpAB.py` is retained as an
independent, machine-checked re-derivation specialised to the two classes; no priority is
claimed for it.**

**(ii) Theorem 8 is a stronger non-classifiability result than anything here.** There is
**no Borel measurable** `f : P → X` into a Polish space with `p ≅ p′ ⟺ f(p) = f(p′)`:
plane-wave isometry admits **no complete Borel invariant at all**. The witnesses are a
family of vacuum spacetimes encoding the **Bernoulli shift**, following

**Panagiotopoulos, A., Sparling, G. and Christodoulou, M.** *Incompleteness theorems for
observables in general relativity.* Phys. Rev. Lett. **131**, 171402 (October 2023).

**Consequence for this campaign:** the qualitative claim "plane waves are not classifiable
by observables" belongs to that line of work and **must not be claimed here**. What
remains is the quantitative and constructive complement, set out below.

**A further refinement of this framing, made in the final review round.** An earlier draft
described Theorem 8 as "strictly stronger than anything in this campaign". That overstates
the logical relationship. A Borel non-classifiability theorem about the isometry
*relation* does not by itself say *which* explicitly specified observable fails on *which*
explicit pair, by how much, which memory components survive, or what observation geometry
suffices instead. Theorem 8 is therefore a **separate and broader classification result**,
complementary to rather than subsuming the observer-specific statements here. It is
described that way in the manuscript.

Full-text check: Holland–Sparling contains **no** occurrence of area, focusing,
Raychaudhuri, reconstruction, memory, transfer matrix or rigidity. The division of labour
is therefore clean — they classify the isometry relation; this campaign measures specific
observables.

---

## Established results used and attributed

| result | source | role here |
|---|---|---|
| residual Brinkmann isometry group | Holland–Sparling, arXiv:2405.12748, Thm 7 | underpins Theorem B |
| no complete Borel invariant for plane-wave isometry | Holland–Sparling, Thm 8; Panagiotopoulos–Sparling–Christodoulou, PRL **131**, 171402 (2023) | strictly stronger than, and prior to, any non-classifiability reading of this work |
| Cartan/Karlhede solution of the vacuum pp-wave equivalence problem; ≤ 4th covariant derivative, bound sharp | Milson, R., McNutt, D. and Coley, A., *Invariant classification of vacuum PP-waves*, arXiv:1209.5081 | the equivalence problem is solved in principle |
| VSI: all polynomial scalar curvature invariants of a pp-wave vanish | standard VSI literature | makes `O₀` trivial |
| non-polynomial local scalar invariants need NOT vanish in VSI spacetimes | Coley, A., Hervik, S. and Pelavas, N., Class. Quantum Grav. **26**, 055016 (2009), arXiv:0806.2144 | scopes every scalar claim to *polynomial* invariants |
| Krein string: characteristic function entire of order ≤ 1/2, real positive zeros, genus-zero product; Krein's correspondence is a bijection up to reparametrisation | M. G. Krein; **Y. Tourigny**, *Continued fraction solution of Krein's inverse problem*, Inverse Problems **27** (2011) 085008, arXiv:1101.2989 (**corrected**: an earlier draft attributed this paper to Eckhardt and Kostenko); Kac–Krein two-spectra results | **Steps 1–3 of Theorem C** |
| two spectra determine the string (Borg-type) | classical inverse-spectral theory | makes `O₄` complete |
| optical scalars, Sachs and Raychaudhuri equations | classical | Checkpoint H machinery |
| Penrose limits; wavelike spacetimes with parallel rays; conjugate points | Roche, C., Aazami, A. B. and Cederbaum, C., *Exact Parallel Waves in General Relativity*, Gen. Relativ. Gravit. **55** (2023), arXiv:2207.03591; Blau, *Plane Waves and Penrose Limits* | framing |
| persistent gravitational-wave observables in nonlinear plane waves; the Wronskian relation | Flanagan, É. É., Grant, A. M., Harte, A. I. and Nichols, D. A., Phys. Rev. D **101**, 104033 (2020), arXiv:1912.13449 | the `det Φ = 1` constraint behind the memory decomposition |
| velocity memory in pp-waves | same, and the memory literature | identification of `c₂₁` |
| fixed-energy inverse scattering is non-unique in general | standard inverse-scattering literature | context for Checkpoint F |
| Clausius relation for local Rindler horizons | Jacobson, T., *Thermodynamics of spacetime*, gr-qc/9504004; Eling–Guedens–Jacobson, gr-qc/0602001; Jacobson, 1505.04753 | Checkpoint H scope |

On Flanagan–Grant–Harte–Nichols, the distinction verified in their full text (§I): their
"degeneracy" is a set of relations **among different observables within a single
spacetime** — the observables reduce to three functions at linear order, and at higher
order the relations become nonlinear, the example given being the Wronskian
`W = a(u)ḃ(u) − ȧ(u)b(u)`. That Wronskian **is** the `det Φ = 1` used here. The notion in
this campaign is different: **two non-isometric spacetimes sharing one observable.**

---

## The six priority questions, answered

**1. Is the identical-fibre theorem for the Ricci and vacuum endpoint observers already
known?** *Not located in the literature reviewed.* Its ingredients are classical: the
order-`≤1/2`, positive-zero, genus-zero structure of the Krein-string characteristic
function is standard, and Krein's correspondence is a classical bijection. The step that
was not located is the observation that the **even** product `P_f(z)P_f(−z)` — what a
fixed-polarization vacuum observer measures — determines `P_f`, so that two physically
different observers have *identical fibres*. Classified: **new application/specialisation
of classical theory**, with the exhaustive discrete verification (20182 words) as a
computational finding.

**2. Have the sharp curvature-moment ambiguity constants appeared in the plane-wave
literature?** *Not located.* The constants `(a−b)h²n⌊n²/16⌋`, `2(a−b)h²mjkℓ(m−ℓ)`,
`(a−b)p(1−p)/(4[b+(a−b)p])` and the geometric-mean deficit originate in the author's
published antecedent, cited as the mathematical foundation **by its GitHub release
`v1.0.0`, commit `51c0f021…`** — see the DOI correction below. Their *transfer to the vacuum observer* is a consequence of question 1.
Classified: **antecedent result, transferred**.

**3. Is vacuum curvature reconstruction from a complete scalar area trajectory under fixed
polarization and nonnegativity already established?** *Not located.* The optical
identities `θ' = −½(θ²+δ²)`, `δ' = −εf − θδ` and `(Aδ)' = −εAf` are classical Sachs-type
relations; the packaging into
`f = −(Aδ)'/(εA)` with `δ = +√(−2θ'−θ²)`, the observation that the `(Aδ)'` form avoids
dividing by `δ` so terminal null intervals cause no breakdown, and the sign being fixed by
nonnegativity, were not located as a stated uniqueness theorem. Classified: **direct
consequence of classical identities, assembled into a theorem not located in the
literature reviewed**.

**4. Are fixed-amplitude, fixed-total-curvature, full-transfer degeneracy families
known?** Fixed-energy non-uniqueness is a **well-known general phenomenon** in inverse
scattering, and that general fact is attributed. The *specific* construction here —
preserving the complete transfer matrix **and** the total integrated curvature, within the
nonnegative admissible class, with the independence of the two constraints proved by the
identity `(ψ''ψ−(ψ')²)' = −(ε₀/2)f'ψ²` — was not located. Classified: **new
specialisation**.

**5. Is the constant-curvature rigidity result known?** *Not located.* Classified:
**potentially original sharp theorem.** It is the strongest candidate in the campaign: a
clean dichotomy (constant ⟹ rigid, nonconstant ⟹ families of arbitrarily large finite
dimension) with a one-sided corollary (total curvature can only *decrease*) verified
adversarially over 24 constructed perturbations.

**6. Is the longitudinal geodesic endpoint equivalence an immediate classical consequence
of plane-wave scattering theory?** **Yes — and it is classified as such.** The identity
`v(L)−v(0) = ½[X·X']₀^L − κL/2` follows in two lines from the constancy of the tangent
norm. No originality is claimed; its value is that it upgrades a statement about a matrix
to a statement about the physical endpoint scattering map.

---

## Classification of every result in the campaign

**Classical identities (attributed, re-verified):** the exact Einstein realisation; VSI;
Rosen–Brinkmann equivalence; the optical/Sachs identities; the integrated Raychaudhuri
form; the Krein-string growth, zero-positivity and genus-zero factorisation; two-spectra
completeness.

**Direct consequences of established mathematics:** Theorem B (from Holland–Sparling
Thm 7); Theorem G (from the longitudinal identity); `O₅ ≡ O₆`; `O₇ ≡ O₈ ≡ O₉` in the
isotropic class.

**New applications or specialisations:** Theorem C, Step 4 — identical fibres of the two
endpoint observers; Theorem D — vacuum interior reconstruction as a stated uniqueness
theorem with the `(Aδ)'` form; the fixed-amplitude fixed-total-curvature family; the
entry-by-entry memory decomposition with the `ξ` asymmetry coordinate.

**Potentially original sharp theorems:** **Theorem F** (constant-curvature rigidity) and
its one-sided corollary; the F1d criterion `(ψ''ψ−(ψ')²)' = −(ε₀/2)f'ψ²` identifying
exactly when the two constraints are independent.

**Computational findings:** the exhaustive discrete fibre equality (21 cases, 20182 words,
identical partitions); the sharp vacuum constants `4,12,32,60,108`; the adversarial
rigidity check (24 perturbations, zero violations); the **incomparability of `O₂` and
`O₅`** with witnesses on both sides; the vacuum optical-split **tautology**; the stencil
trade-off in Theorem D's conditioning.

**Open problems:** exhaustiveness of the palindromic classification beyond `n = 9`;
non-palindromic degenerate pairs; whether Theorem F extends to perturbations that move the
endpoint jet; stable recovery (as opposed to identifiability) in Theorem D.


---

## Additions from the final review round

### The antecedent DOI was wrong

An earlier draft cited `10.5281/zenodo.24909194` for the horizon-focusing antecedent.
Queried directly through the Zenodo API, that record is:

```
title    Exact Observational Blind Spots and the Limits of Constraint-Based
         Predictability in Boolean Solution Spaces
type     Technical note
date     2026-12-07
creator  De Jesus, Elias
version  (empty)
```

— the author's **Boolean satisfiability** manuscript, not the horizon-focusing one. The
citation was to the wrong paper and is **withdrawn**. No Zenodo record for the
horizon-focusing antecedent could be located, so it is cited by its **verified GitHub
release**: `v1.0.0`, commit `51c0f0212512d645a498cea5c253d1531c8d114f`, published
2026-12-07T05:19:42Z. **No DOI is invented or substituted.**

### Attribution for the new results of this round

**The optical compensation theorem.** The integrated Raychaudhuri identity is classical.
The observation that *endpoint equivalence does not fix the individual weighted shear and
expansion contributions*, with an exact rational counterexample, was **not located in the
literature reviewed**. Classified: **new specialisation**, resting on classical
identities.

**Quantitative curvature rigidity.** Searched again against fixed-energy inverse-string
problems, transfer-matrix extremal problems, Sturm–Liouville variational inequalities,
Riccati and optical-scalar equations, extremal integrated-potential problems and
ground-state transformations. Every ingredient is classical — the Riccati substitution,
the ground-state transformation `ψ = ψ₀e^r`, `e^{−x} ≥ 1−x`, Poincaré–Wirtinger, and
reduction of order completing the transfer matrix. Fixed-energy non-uniqueness in inverse
scattering is a well-known general phenomenon and is attributed as such. **The specific
combination — an exact deficit identity on a fixed-transfer fibre, the constant profile as
unique maximizer of integrated curvature, and a Poincaré coercivity bound on the
log-ratio — was not located.** Classified: **potentially original sharp theorem**, and the
strongest such candidate in the work.

**The corrected hierarchy.** That `O₂ ≡ O₄` is a consequence of the identical-fibre
theorem rather than an independent result. The identification of `O₁₀` with the classical
two-spectra datum, and the terminal-padding caveat, are standard inverse-spectral
considerations and are attributed as such.

**Cyclic trace equality.** `tr(AB) = tr(BA)` is elementary. Its use to extend the memory
decomposition beyond palindromes is a direct consequence, classified as such.
