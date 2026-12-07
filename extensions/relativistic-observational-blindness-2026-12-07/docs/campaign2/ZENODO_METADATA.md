# Zenodo Metadata Draft

**Do not create a deposit from this file. The author uploads manually. No integration is
to be activated; the repository has no webhook and must keep none.**

---

**Resource type:** Preprint

**Title:**
> Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves: Ricci
> Focusing, Weyl Curvature, and Gravitational Memory

**Creator:** De Jesús, Elias — Independent Researcher — ORCID 0009-0007-0190-9143

**Publication date:** (date of deposit)

**Version:** 1.0 (of this record). *Note: the antecedent record
`10.5281/zenodo.24909194` has an empty version field; that is one of four outstanding
metadata discrepancies on it, and should be fixed separately.*

**License:** Creative Commons Attribution 4.0 International (CC BY 4.0) for the
manuscript, documentation, figures and author-owned research data. Software in the
accompanying repository is MIT.

**Related identifiers:**
- `isSupplementTo` → `10.5281/zenodo.24909194` (*Exact Observational Blindness in Horizon
  Focusing: Transfer-Matrix Symmetry and Sharp Limits on Source Reconstruction*)
- `isSupplementedBy` → the GitHub release URL (once tagged)

**Keywords:** general relativity; plane wave spacetimes; pp-waves; Raychaudhuri equation;
optical scalars; gravitational memory; inverse problems; Krein string; observational
ambiguity; exact solutions

---

## Description

Within exact plane-wave solutions of Einstein's field equations we quantify the gap
between what two cross-sections of a null-radiation spacetime can carry and what an
interior history can.

Two non-isometric exact solutions are exhibited that agree on the endpoint area response
at **every** amplitude, on the affine-weighted Clausius heat flux, on the horizon entropy
change, and on the fixed-cut displacement memory, while differing in velocity memory. We
prove that the isotropic Ricci endpoint observer and the fixed-polarization vacuum
endpoint observer have **identical fibres** on the nonnegative bounded profile class — so
every sharp ambiguity modulus of the antecedent work transfers to the vacuum setting — and
we identify the exact failure mode on sign-indefinite profiles, where the vacuum observer
becomes strictly coarser.

We show that the complete interior area trajectory determines the fixed-polarization Weyl
profile uniquely on a caustic-free interval, via `f = −(Aδ)'/(εA)` with
`δ = +√(−2θ'−θ²)`, and we quantify the two mechanisms by which that exact
identifiability fails to be numerically stable.

The sharpest new result is a **rigidity dichotomy**: a constant-curvature baseline admits
no interior perturbation preserving both the complete fixed-amplitude transfer matrix and
the total integrated curvature, with the total curvature able only to *decrease*; every
nonconstant baseline admits such families of arbitrarily large finite dimension. The
criterion separating the two cases is the identity
`(ψ''ψ − (ψ')²)' = −(ε₀/2) f' ψ²`.

Finally we show the resulting observational hierarchy is **not a total order**: the
all-amplitude endpoint area and the single-amplitude full transfer matrix are
incomparable, with explicit witnesses on both sides.

**Attribution.** The residual Brinkmann isometry group is due to Holland and Sparling
(arXiv:2405.12748, Theorem 7), and the same paper's Theorem 8 — with
Panagiotopoulos, Sparling and Christodoulou (Phys. Rev. Lett. **131**, 171402) — proves a
strictly stronger non-classifiability result than anything claimed here. The growth,
zero-positivity and genus-zero factorisation used in the identical-fibre theorem are
classical Krein-string theory. The Cartan/Karlhede solution of the vacuum pp-wave
equivalence problem is due to Milson, McNutt and Coley (arXiv:1209.5081). No
non-classifiability priority and no new solution of the equivalence problem are claimed.

**Reproducibility.** 102 machine-checked assertions, every printed assertion a computed
boolean; two byte-identical runs; clean-extraction tests from two working directories; 13
Lean 4 theorems (core only, no Mathlib, zero `sorry`, axiom-audited for `sorryAx`); SHA-256
manifest.

**AI-assistance disclosure.** Research direction and all decisions by the author; several
candidate theorems and proof strategies proposed by ChatGPT; independent verification,
corrections, additional results and manuscript preparation by Claude (Anthropic). The
author is responsible for the content.
