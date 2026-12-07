# Campaign Questions, Answered

Organised by checkpoint. Each answer is stated as a verdict first, then its evidence.

## A — Is the shortcut Raychaudhuri model an exact solution of Einstein's equations?

**Yes, in two inequivalent ways.** The isotropic Rosen metric is **conformally flat pure
radiation** with `T = (εf/8πG)du⊗du`; the anisotropic one is a genuine **vacuum** wave
with `R_μν = 0` and nonzero Weyl curvature. Both reproduce the same scalar focusing
equation.

## A — Are the energy conditions satisfiable, and at what cost?

**At no cost.** NEC, WEC, SEC and DEC all hold **iff `εf ≥ 0`** — exactly the
nonnegativity the published source class already assumed. The physically admissible class
is the same class.

## A — Is the Brinkmann sign in the brief correct?

**Yes.** `H = −(ε/2)f(u)(X²+Y²)`, confirmed symbolically, with the explicit
transformation `X = ψx`, `Y = ψy`, `V = v + ½ψψ'(x²+y²)`.

## B — Is the observational blindness a coordinate artefact?

**No.** This was the publication gate. The space of covariantly constant fields is
exactly `ℝ·∂_v`, so `u` is canonical up to `u ↦ αu + β`; the Ricci tensor is `ρ(u)k⊗k`
with `ρ = εf`, so `ρ` is an invariant scalar function; hence any isometry acts on
profiles by `ρ_B(αu+β) = α^{−2}ρ_A(u)`. **Theorem B** then shows palindromic witnesses
with support exactly `[0,L]` are **non-isometric**.

## B — Do smooth compactly supported witnesses exist?

**Yes.** `f_A = g·g^rev`, `f_B = g^rev·g` from an asymmetric unit-peak generator give
genuine sandwich waves — flat before and after — distinct by `0.177` in sup norm, sharing
the endpoint area to `7×10⁻¹³` at amplitudes up to `ε = 60`.

## B — Does the sharp fixed-positive-bound theorem transfer to that class?

**No, and this is stated rather than finessed.** A smooth compactly supported profile
vanishes at the endpoints, so `b > 0` is impossible (`min f_A = 0`). What transfers is the
exact endpoint equivalence and the non-isometry. Approximation is kept distinct from
attainment.

## C — Does the scalar blindness compose with the endpoint blindness?

**Yes, and the two are independent in origin.** Scalar blindness is the VSI property of
the whole pp-wave class; endpoint blindness is the reflection symmetry of the transfer
matrix. Neither implies the other. An observer restricted to polynomial scalar invariants
plus the endpoint area cannot distinguish the witnesses.

## C — Does vanishing curvature imply flatness?

**No, and nothing here suggests it.** The curvature tensor is nonzero, the tidal matrix
along the focusing ray is nonzero and detectable, and the Jacobi matrix separates the
pair. Only the **polynomial** scalar invariants vanish; non-polynomial invariants need
not (Coley–Hervik–Pelavas 2009), and Cartan invariants in fact solve the equivalence
problem.

## D — Do the published sharp results survive in vacuum?

**Entirely.** Sharp constants `4, 12, 32, 60, 108` unchanged (exhaustive `n = 2..12`),
every composite-length construction transfers, and the vacuum area deficit equals
`−2∫₀^L tM(t)²dt`, the integrated square of the optical shear.

## D — Is the vacuum observer strictly coarser than the Ricci observer?

**No — I expected yes and was wrong.** It has exactly the same degenerate fibres, because
`ψ(0;·)` has no nonpositive root for nonnegative sources, so the even part determines the
roots. The refutation is what licenses the verbatim transfer above.

## E — Does the complete fixed-amplitude transfer matrix determine the source?

**No.** A perturbation leaves the full transfer matrix unchanged to `0.00×10⁰` while
moving the profile by `0.136` in sup norm with `f̃ > 0` throughout. `dI/dt ≠ 0` gives an
infinite-dimensional family by the implicit function theorem. The degeneracy is
**single-amplitude**: separation returns at `ε = 0.25` and `ε = 1.4`.

## E — Why did the construction initially fail?

**A real structural obstruction, not a solver bug.** For a constant-curvature base the
first-order constraints are exactly degenerate, `δM₀ ∝ δI`, because
`((ln ψ₀)')' = −ω²ψ₀⁻²`; the kernel ratio is `1.000000000000 = ω²` with spread
`2.2×10⁻¹⁶`. A non-constant base is required.

## E1 — Does endpoint-area equivalence imply equality of complete gravitational memory?

**No.** The area response is exactly `1 − c₂₂²`, one entry of a unimodular matrix. For
these palindromic witnesses `c₁₁` and the product `c₁₂c₂₁` are shared too, but **each
off-diagonal entry alone differs** — velocity memory for an initially static geodesic by
up to `9.6×10⁻²`. Complete memory separates the pair.

## F — What does this say about Jacobson's thermodynamic derivation?

**That the bookkeeping is blind to the pair as well, and nothing more.** The
affine-weighted heat flux agrees to `2.5×10⁻¹⁵` because both profiles share the first
moment; separation appears only at the second affine moment, which the Clausius relation
does not use. The Einstein equation **holds exactly** in both spacetimes and generated
them. No claim is made about a microscopic origin of gravity or about quantum gravity.

## G — Is there a limit on curvature reconstruction in general relativity?

**No, and this is the most important scope statement in the campaign.** Exactly
`−A''/A + (A')²/(2A²) = R_uu`, so an observer with the area at **every** intermediate `u`
recovers the source pointwise. The blindness is a property of **endpoint data alone**.

## G — Is the observational hierarchy strict?

**Yes, with explicit certificates.** Two witnesses place their first strict step at
different levels: the half-shift pair survives the entire all-amplitude area response
(`1.6×10⁻¹³`) and breaks at `O₃` (`9.6×10⁻²`, ratio `6.1×10¹¹`); the fixed-amplitude pair
survives through `O₅` and breaks only at `O₆`. `O₆` is complete, so the hierarchy
terminates.

## H — Does the Penrose limit extend the result to other spacetimes?

**No.** The witnesses are realisable as Penrose limits, but the transfer runs one way
only: the limit discards all finite-scale transverse data, so blindness in the limit does
not imply blindness in the original spacetime. No such claim is made.

## I — Is any of this new?

**Partly, and the boundaries are drawn explicitly.** The equivalence problem for vacuum
pp-waves is **already solved** by the Karlhede algorithm (Milson–McNutt–Coley,
arXiv:1209.5081); Theorem B claims no classification priority. The VSI property, the
Rosen/Brinkmann correspondence, the Penrose construction and the Wronskian constraint are
all standard. The closest adjacent work is Flanagan–Grant–Harte–Nichols (PRD **101**,
104033), whose "degeneracy" concerns relations **among observables within one
spacetime** — a different notion from two non-isometric spacetimes sharing an observable.
The specific combination claimed here **was not located in the literature reviewed**. No
exhaustive originality is claimed.

## J — Is the work verified?

**Yes.** 94/94 assertions across 8 scripts, every printed assertion a computed boolean;
two runs byte-identical; clean-extraction test passes from two working directories;
8 Lean theorems, core-only, 0 `sorry`, **no `sorryAx`** (audited on every compile);
41-file SHA-256 manifest verifying with no volatile entries. Every exact identity is
symbolic or exact-rational — **numerical agreement is never used to establish an exact
identity**.

## The manuscript question (§15)

**A manuscript is warranted.** The campaign goes substantively beyond re-expressing the
published equation in plane-wave coordinates on four counts: the certified non-isometry
via an invariantly derived residual group; the entry-by-entry memory decomposition; the
fixed-amplitude full-transfer degeneracy with its constant-curvature obstruction; and the
interior-reconstruction identity that bounds the result from above. It should be framed
as a limitative result about **what two cross-sections can and cannot carry**, with the
Karlhede attribution up front.
