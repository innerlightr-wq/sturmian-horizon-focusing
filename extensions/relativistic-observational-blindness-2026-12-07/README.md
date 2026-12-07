# Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves

**Ricci Focusing, Weyl Curvature, and Gravitational Memory**

Elias De Jesús · ORCID [0009-0007-0190-9143](https://orcid.org/0009-0007-0190-9143)
7 December 2026

Manuscript: [`manuscript/main.pdf`](manuscript/main.pdf) (27 pages).
Archived at [doi:10.5281/zenodo.24950033](https://doi.org/10.5281/zenodo.24950033)
(concept DOI [10.5281/zenodo.24950032](https://doi.org/10.5281/zenodo.24950032)).

This extension is **additive**. It does not modify the repository's original model or the
`horizon-observational-blindness-2026-12-06` extension, and nothing in either is
retracted.

## What is in the paper

The published antecedent established exact observational blindness for the shortcut
Raychaudhuri equation `ψ'' = −(ε/2)fψ` with `ψ(L)=1`, `ψ'(L)=0`. This work asks what that
becomes in general relativity. Two results are central.

**Optical compensation.** Distinct nonnegative curvature profiles can share the complete
endpoint-area response while their weighted integrated shear and expansion contributions
*differ*, compensating exactly. For `f_A=(2,1,1,2)` and `f_B=(1,2,2,1)` on four unit
intervals, `[ε⁴]E_A = 5909/70`, `[ε⁴]E_B = 36217/420` and
`S_A − S_B = −(E_A−E_B) = +(109/60)ε⁴ + O(ε⁶)`, in exact rational arithmetic. The
phenomenon survives smoothing, giving smooth non-isometric vacuum sandwich waves with
identical amplitude-resolved endpoint areas and individually different optical
contributions.

**Quantitative curvature rigidity.** With no support restriction on the perturbation,
```
(ε₀/2)∫(f₀−f) = ∫(r')² + k²∫(e^{−2r}−1+2r)/ψ₀² ,      r = log(ψ/ψ₀)
```
with both terms nonnegative. So the positive constant affine curvature **profile**
uniquely maximizes the total integrated curvature on its caustic-free fixed-amplitude
transfer fibre, and `∫(f₀−f) ≥ (2π²/ε₀L²)∫(log(ψ/ψ₀))²`.

Also: the isotropic Ricci and fixed-polarization vacuum endpoint observers have
**identical fibres** on bounded measurable nonnegative profiles; the amplitude-resolved
endpoint Jacobi matrix is **equivalent** to the scalar area, not complete; the interior
area trajectory determines the vacuum profile as a **third-order** functional; and the
observational hierarchy is a **partial**, not total, order.

## Layout

```
manuscript/     main.tex, main.pdf
code/
  campaign1/    exact Einstein realization, non-isometry        94 assertions
  campaign2/    fibres, reconstruction, rigidity, hierarchy    102 assertions
  release-audit/ corrections: compensation, O2=O4, rigidity     73 assertions
docs/           deliverables for this round
  campaign1/    deliverables for the first campaign
  campaign2/    deliverables for the second campaign
lean/           BoundaryBlindness.lean — 15 theorems, core only, 0 sorry
certificates/   exact coefficient and rigidity certificates
out/            per-script logs for all three campaigns
```

## Reproducing

```sh
python3 code/campaign1/run_all.py        # 94/94
python3 code/campaign2/run_all.py        # 102/102
python3 code/release-audit/run_all.py    # 73/73
./run_all.sh                             # all three
lean lean/BoundaryBlindness.lean         # 15 theorems; axiom audit runs on every compile
```

`sympy` is the only third-party dependency; there is no numpy or scipy. Each runner
resolves paths against its own location, so it works from any working directory.

**269 assertions in total**, reported per campaign rather than merged, and separate from
the repository's own original verification. Every printed assertion is a computed boolean.

## Evidence types, kept distinct

Analytical proofs (in the manuscript); symbolic identity checks (`sympy`); exact rational
verification over ℚ; numerical evidence, used only for witness construction and
conditioning measurement; and Lean formalization of **selected algebraic components**.
Formalizing those components is **not** formal verification of the manuscript, the
differential geometry, or the Einstein equations.

## Attribution

The residual Brinkmann isometry group is due to **Holland and Sparling**
([arXiv:2405.12748](https://arxiv.org/abs/2405.12748), Thm 7). The same paper's Thm 8,
with **Panagiotopoulos, Sparling and Christodoulou** (Phys. Rev. Lett. **131**, 171402),
is a separate and broader obstruction to Borel classification of plane waves; it is not
asserted to subsume the observer-specific results here. The growth, zero-positivity and
genus-zero factorization used in the fibre theorem are classical **Krein-string** theory
(Krein; **Tourigny**, Inverse Problems **27**, 085008). The Cartan/Karlhede solution of
the vacuum pp-wave equivalence problem is due to **Milson, McNutt and Coley**
([arXiv:1209.5081](https://arxiv.org/abs/1209.5081)). No non-classifiability priority and
no new solution of the equivalence problem are claimed.

## Corrections carried in the manuscript body

Four claims from earlier drafts of this work are retracted in place, not in a changelog:
the optical-split uniqueness conclusion (a non sequitur); `O₄` completeness; the
implication `O₃ ≤ O₄`; and the assertion that a constant profile's fixed-transfer fibre is
a singleton — which contradicted this paper's own Theorem 12.2. See
[`docs/CORRECTION_LEDGER.md`](docs/CORRECTION_LEDGER.md) and
[`docs/FAILED_HYPOTHESES.md`](docs/FAILED_HYPOTHESES.md).

A bibliographic correction: an earlier draft cited `10.5281/zenodo.24909194` for the
antecedent. That record is the author's *Boolean solution-space* manuscript; the citation
is withdrawn and the antecedent is cited by its GitHub release `v1.0.0`.

## Licensing

Source code and Lean files under `code/` and `lean/`: **MIT**.
Manuscript, documentation, figures and author-owned research data: **CC BY 4.0**.
