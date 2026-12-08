# Sturmian convergent parity and the two first-order horizon weightings

A finite-window Raychaudhuri calculation. For a pulse train crossing a local Rindler horizon,
the first-order **area** response and the first-order **boost-heat** flux are weighted integrals
of the same stress profile with *different* kernels. This repository identifies exactly when
those two weightings agree, exactly how they differ when they do not, and shows that for
mechanical (Sturmian) trains the answer is fixed by the parity of a continued-fraction index.

## The result in three lines

Write `M₀ = ∫R_kk dλ`, `M₁ = ∫λ R_kk dλ` over the window `λ ∈ [−L, 0]`, and `λ̄ = M₁/M₀` for the
energy centroid. With Jacobson's endpoint condition `θ(0) = 0`,

```
H_heat = −M₁                 H_area = M₁ + L·M₀                 D := H_area − H_heat = 2M₁ + L·M₀
```

1. **Centroid criterion.** `H_area + H_heat = L·M₀` exactly, so `D = M₀·(2λ̄ + L)`.
   The two weightings agree **precisely when the energy centroid sits at the window midpoint
   `−L/2`**, and `sign D = sign(λ̄ + L/2)`: positive if the energy arrives late, towards `P`.
2. **Reversal identity.** Reversing the train (`λ ↦ −L−λ`) sends `H_heat ↔ H_area`, hence
   `D ↦ −D`. **Time reversal exchanges the two weightings.** It preserves the total energy `M₀`
   but changes the boost heat `M₁` whenever `D ≠ 0`.
3. **The 65/84 example.** Drive `q` equally spaced slots with the first `q` letters of the upper
   mechanical word `1c_β`, `β = log₃2`. At `q = 65` (even convergent index) the centroid lands
   on the midpoint and `D = 0`, forward and reversed. At `q = 84` (odd index)
   `D = −83` forward and `+83` reversed — **and the normalized contrast is only
   `C = D/(H_area+H_heat) = −0.00721`**, i.e. a 0.7% difference between the two weightings.
   The raw integer and the fraction tell different stories; both are reported throughout.

In general, for `N = q_n` slots of the mechanical word,
**`D/(hΔa) = 0` if `n` is even and `−(q_n − 1)` if `n` is odd** — a theorem, proved below from
the Christoffel form `1z0`, and predictable from the convergent index with no need to build the
word.

## Quick start

```bash
PY=/path/to/python ./run_all.sh
```

About two minutes. Ends with `HORIZON CLOCK (release candidate): 65 / 65 checks passed` and
writes `predictions.csv`, `comparison.csv` and `figure.png`.

**Dependencies:** Python 3.10+, `numpy`, `scipy`, `matplotlib`. No network access, no external
checkout, no data files.

## Scope and assumptions

This is a **finite-window Raychaudhuri calculation**, not a new gravitational result and not a
test of the validity of `δQ = T δS`. Everything below holds under these stated assumptions:

- **Shear-free.** The perturbation is weak null dust with no Weyl source, so `σ` starts at zero
  and stays there; the `σ²` term in Raychaudhuri drops identically rather than by approximation.
- **Endpoint condition.** `θ(0) = 0`: the horizon is instantaneously stationary at the point `P`
  at `λ = 0`, Jacobson's condition. The window is the finite interval `λ ∈ [−L, 0]`.
- **Two transverse dimensions**, so with `A = ψ²` and `θ = 2ψ'/ψ` the Raychaudhuri equation is
  *exactly* `ψ'' = −½ R_kk ψ`, a Hill equation. The solver integrates that, not a series.
- **Weak drive.** First-order statements are statements about the coefficient of `ε` in the
  drive amplitude; they are extracted here as `lim_{ε→0} δA/ε`.
- **Ideal model.** No claim about experimental detectability is made anywhere.

**Where Einstein's equation enters: once.** Raychaudhuri is pure geometry and `δQ` is pure
matter. The bridge is `R_ab k^a k^b = 8πG T_ab k^a k^b`, the double null contraction in which
the trace terms drop. Jacobson *derives* that bridge by requiring `δQ = TδS` on every local
Rindler horizon; here it is *assumed*, and we ask only what each side weights.

**The boundary term.** Jacobson's eq. (5) gives the area response with kernel `−λ`. Integrating
`θ(λ) = ∫_λ^0 R_kk` by parts over a finite window gives kernel `λ + L`; the difference is the
boundary term `L·M₀`, the area the pencil accrues by coasting over the window at its initial
expansion. The two kernels coincide when `R_kk` is sensibly constant over the window — exactly
his local approximation. This repository restores the boundary term and asks what it costs.

## Conventions

| | |
|---|---|
| window | `λ ∈ [−L, 0]`, `P` at `λ = 0`, the past at `λ = −L` |
| slots | `N` equal slots of width `h`, `L = Nh`, slot `n` centred at `λ_n = −L + (n+½)h` |
| pulses | one identical symmetric unit-mass pulse per slot; amplitude `a₀ = 1` on letter `0`, `a₁ = 2` on letter `1`; `Δa = a₁ − a₀` |
| drive | `R_kk(λ) = ε Σ_n a_{s_n} g(λ − λ_n)`; units `8πG = 1`, so `R_kk = T_kk` |
| words | `1c_β(j) = ⌈(j+1)β⌉ − ⌈jβ⌉`, `β = log₃2`; convergents indexed from `p₀/q₀ = 0/1` |

## The exact identity, and the theorem

**Exact (ideal centred pulses).** For pulses that are symmetric about their slot centres and
fully contained in the window, `M₀ = Σ a_n` and `M₁ = Σ a_n λ_n` exactly. Writing
`a_n = a₀ + Δa·s_n`, the uniform part cancels identically and

```
D = h · Δa · [ 2S − k(N−1) ]          k = #ones,   S = sum of the indices carrying a one,
```

`h·Δa` times an **integer fixed by the word**. This is an algebraic identity, not an
approximation.

**Theorem (convergent parity).** With `N = q_n` slots driven by `1c_β[0:q_n]`,

```
D / (h Δa) =  0            if n is even   (p_n/q_n < β)
           = −(q_n − 1)    if n is odd    (p_n/q_n > β)
```

*Proof.* The Christoffel word `w_{p,q}` has the form `1 z 0` with `z` a palindrome of length
`q−2` carrying `p−1` ones (López–Stoll 2009, Def. 10; Lothaire 2002, ch. 2). Palindromy makes
the one-positions of `z` symmetric about `(q−3)/2`, so they sum to `(p−1)(q−3)/2`; in `w` the
ones sit at `0` and at those positions shifted by one, giving `S = (p−1)(q−1)/2`, `k = p`, hence
`2S − k(q−1) = (p−1)(q−1) − p(q−1) = −(q−1)`. For **odd** `n` the prefix `1c_β[0:q_n]` *is*
`w_{p_n,q_n}`. For **even** `n` the direct mismatch lemma (De Jesús v3, Lemma 5.2(2)) places the
single difference at the *last* position `q_n−1`, where `w` carries `0` and `1c_β` carries `1`;
the prefix is `1 z 1`, so `k = p+1` and `S = (p−1)(q−1)/2 + (q−1)`, giving
`2S − k(q−1) = (p−1)(q−1) + 2(q−1) − (p+1)(q−1) = 0`. ∎

## Prediction table

Exact integers from the identity above; reproduced in `predictions.csv`.

| n | parity | q | p | k | S | D/(hΔa) | H_heat | H_area | contrast C |
|---|---|---|---|---|---|---|---|---|---|
| 1 | odd | 1 | 1 | 1 | 0 | 0 | 1.0 | 1.0 | 0 |
| 2 | even | 2 | 1 | 2 | 1 | 0 | 4.0 | 4.0 | 0 |
| 3 | odd | 3 | 2 | 2 | 1 | **−2** | 8.5 | 6.5 | −0.133333 |
| 4 | even | 8 | 5 | 6 | 21 | 0 | 56.0 | 56.0 | 0 |
| 5 | odd | 19 | 12 | 12 | 99 | **−18** | 303.5 | 285.5 | −0.030560 |
| 6 | even | **65** | 41 | 42 | 1344 | **0** | 3477.5 | 3477.5 | **0** |
| 7 | odd | **84** | 53 | 53 | 2158 | **−83** | 5795.5 | 5712.5 | **−0.007212** |
| 8 | even | 485 | 306 | 307 | 74294 | 0 | 192060.0 | 192060.0 | 0 |
| 9 | odd | 1054 | 665 | 665 | 349596 | **−1053** | 906439.5 | 905386.5 | −0.000581 |

**Raw versus physical scale.** The raw integer grows like `q`; the fraction does not. At odd
index `C = −(q−1)Δa / (q M₀)` with `M₀ = q a₀ + p Δa`, so `|C| → 1/(q(a₀ + βΔa))` — the
**fractional** effect decays like `1/q`. Measured `q·|C| = 0.400, 0.581, 0.606, 0.613` at
`q = 3, 19, 84, 1054`, against `1/(1+β) = 0.613147`. A reader comparing `−83` at `q = 84` with
`−1053` at `q = 1054` should note that the second is the *smaller* physical effect:
`0.0581%` against `0.721%`.

**Two limits, both sending `C → 0`, for different reasons.**
*Weak drive at fixed window* (`ε → 0`, `N, h, L` fixed): `D` is a fixed number and `C` a fixed
fraction — `−0.0072125` at `q = 84`, whatever `ε` is. The kernels genuinely differ.
*Jacobson's local limit* (`L → 0` around `P` with a fixed smooth profile): expanding
`R(λ) = R(0) + R'(0)λ + …` gives `D = R'(0)L³/6 + O(L⁴)` against
`H_area + H_heat = R(0)L² + O(L³)`, so `C = [R'(0)/(6R(0))]·L + O(L²)`, vanishing **linearly in
`L`** with a coefficient set by the *gradient* of the stress profile — precisely what
"sufficiently small `λ`" sets aside.

## Numerical verification

The identity above is exact for ideal centred pulses. The repository additionally checks it
**numerically**, with finite-width Gaussian pulses (`w = h/10`), three independent ways:

1. exact word arithmetic — integers only, no floating point;
2. direct quadrature of the physical `R_kk(λ)` on a 4·10⁵-point grid;
3. the Raychaudhuri solver, which **never sees the word**: it integrates `ψ'' = −½R_kk ψ` and
   reads off `lim_{ε→0} δA/ε` by extrapolation from `ε = 10⁻⁶, 3·10⁻⁷, 10⁻⁷`.

| case | D, word arithmetic (exact) | D, quadrature | H_area, quadrature | H_area, solver | D, solver |
|---|---|---|---|---|---|
| q=65 forward | 0 | +1.8e−12 | 3477.49996 | 3477.49964 | −3.2e−04 |
| q=65 reversed | 0 | +1.8e−12 | 3477.49996 | 3477.49964 | −3.2e−04 |
| q=84 forward | −83 | −82.999976 | 5712.49998 | 5712.49856 | −83.00139 |
| q=84 reversed | +83 | +82.999976 | 5795.49995 | 5795.49847 | +82.99850 |

Solver residual `≈ 1.4·10⁻³` against `H_area ≈ 5712`, a relative `2.5·10⁻⁷`, set by the
weak-drive extrapolation rather than by the model.

**Documented edge correction.** A finite-width pulse in the first or last slot loses a little
mass to truncation at the window boundary, so the numerical `D` is not the ideal integer.
Removing mass `δ` at the near edge shifts `D` by `+Lδ` and at the far edge by `−Lδ`, giving

```
ΔD = L · Φ(−h/2w) · (a_last − a_first) .
```

This **cancels whenever the first and last letters agree**, which is why `q = 65` is unaffected
at any width while `q = 84` — a Christoffel word `1z0`, first letter `1`, last letter `0` — is
not. At the released width `w = h/10` the shift is `2.4·10⁻⁵`; at `w = h/6` it would be
`0.113`, a visible `0.14%`. `verify.py` prints the predicted shift beside the measured one.

## What the arithmetic contributes, stated narrowly

`D` depends on the word only through `(M₀, M₁)`, i.e. through `(k, S)`. **Every train with the
same total energy and the same energy centroid has the same `D`, Sturmian or not** — `predict.py`
exhibits a non-Sturmian word of length 84 with the same `(k, S) = (53, 2158)` and verifies that
`D` and `C` agree to the last digit. The Sturmian construction does not make `D` special. What
it supplies is that `D` is **predictable from the convergent index alone**, without building the
word, counting its ones, or summing their positions.

`figure.png` shows the `q = 65` and `q = 84` cases, forward and reversed, with the energy
centroid marked against the window midpoint.

## Extension: horizon observational blindness (2026-12-06)

## Extension: relativistic observational ambiguity (v1.1.0)

`extensions/relativistic-observational-blindness-2026-12-07/` carries
*Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves: Ricci
Focusing, Weyl Curvature, and Gravitational Memory* (27 pages), archived at
[doi:10.5281/zenodo.24950033](https://doi.org/10.5281/zenodo.24950033).

It takes the finite-window focusing model into general relativity: the shortcut
Raychaudhuri equation is realized as an exact Einstein spacetime twice over — as
conformally flat null radiation and as a Ricci-flat vacuum wave — and the blindness is
then measured against that geometry. The two headline results are an **optical
compensation theorem** (distinct profiles sharing the complete endpoint-area response
while their weighted shear and expansion contributions differ and compensate exactly, with
`S_A − S_B = +(109/60)ε⁴ + O(ε⁶)` for an explicit pair) and a **quantitative curvature
rigidity theorem** (the positive constant affine curvature profile uniquely maximizes
total integrated curvature on its caustic-free fixed-transfer fibre, with an exact
nonnegative deficit identity and a Poincaré bound on `log(ψ/ψ₀)`).

Start at
[`extensions/relativistic-observational-blindness-2026-12-07/README.md`](extensions/relativistic-observational-blindness-2026-12-07/README.md),
or go straight to
[`manuscript/main.pdf`](extensions/relativistic-observational-blindness-2026-12-07/manuscript/main.pdf).

This extension is additive. It does not modify the original model or the
`horizon-observational-blindness-2026-12-06` extension, and nothing in either is
retracted.

`extensions/horizon-observational-blindness-2026-12-06/` is **additive**: the
first-order results above, their scripts, `figure.png` and `run.log` are unchanged, and
nothing in the extension revises a published claim.

The theorem above says the two first-order weightings see only `(M_0, M_1)`. The
extension asks what the **complete amplitude-resolved** response
`eps -> dA_f(eps) = 1 - psi_f(0;eps)^2` determines, and answers it sharply:

* an **exchange criterion** — `psi_{p.s}(0) - psi_{s.p}(0) = P_12 Q_21 - P_21 Q_12`, so
  two cyclic exchanges share the whole response exactly when an off-diagonal determinant
  vanishes identically;
* a **palindromic-block-word theorem** generating the degenerate families;
* **sharp** ambiguity moduli: `(a-b) h^2 n floor(n^2/16)` for `n = 2m` point pulses, and
  `(a-b)p(1-p)/(4[b+(a-b)p])` for bounded continuous profiles at fixed total stress,
  both with matching extremisers;
* **every composite length** admits exact collisions, with gap
  `2(a-b)h^2 m j k l(m-l)`; prime-length injectivity is an **open conjecture**;
* the **geometric-mean deficit** `F_max - F(fbar) = (fbar-sqrt(ab))^2/(4(a-b)fbar)`,
  so the worst normalised ambiguity sits exactly at `fbar = sqrt(ab)`;
* **recovery** of the source from one further boundary datum, or from a second area
  response across a known stress-free offset;
* **non-compositionality**: an exact obstruction for when the blindness survives
  embedding.

Paper: *Exact Observational Blindness in Horizon Focusing* (version 1.0),
[`manuscript/main.pdf`](extensions/horizon-observational-blindness-2026-12-06/manuscript/main.pdf).
**164 assertions across three verification campaigns, 0 failures**; Lean 4 files with
28 theorems in total, no imports, 0 `sorry`.

The transfer-matrix, rearrangement and inverse-spectral machinery is **classical** and is
attributed as such. No new result of gravitational physics is claimed, and no
contradiction of Jacobson.

## Extension: quantum Bell-readout ambiguity (2026-12-08)

`extensions/quantum-bell-readout-ambiguity-2026-12-08/` carries
*Exact Pulse-History Identifiability and Bell-Readout Ambiguity in a Two-Qubit Model*
(26 pages), archived at
[doi:10.5281/zenodo.24988947](https://doi.org/10.5281/zenodo.24988947).
**Preprint — not peer reviewed.**

It asks the repository's question — what an observer provably cannot recover — of a scalar
*quantum* readout rather than a geometric one. A binary pulse schedule, one isotropic
exchange pulse and one local `z`-rotation, drives a two-qubit single-excitation sector; the
schedule is encoded by a Laurent polynomial vector over `Q` and read out through an optimized
CHSH functional. Three unconditional results separate identification from stability: the
second-order response returns the exchange-pulse count `sum_e e^2 c_e = -49 n_0(w)^2` and the
fourth order returns in addition a dispersion statistic of their positions
`sum_e e^4 c_e = -2401 n_0(w)^4 - 71148 G(w)`; the sequence of optimized scores at successive
prefixes determines the schedule *exactly* in exact arithmetic, with a finite-horizon error
guarantee and a gate-calibration tolerance; and along the all-exchange family the consecutive
score differences are nonzero at every finite length yet have infimum zero, while the state
moves by a fixed positive trace distance at every step — so exact identifiability coexists
with the absence of any all-length noise margin.

**The complete classification of the terminal score's fibre remains conditional** on two
explicitly stated open hypotheses, (H-RSF) and (H-SCI); only the `<=` direction is
unconditional, and *both* halves of (H-RSF) are open. Nothing in the paper is experimentally
validated, and the Lean file covers an arithmetic core only, not the whole manuscript.

Start at
[`extensions/quantum-bell-readout-ambiguity-2026-12-08/README.md`](extensions/quantum-bell-readout-ambiguity-2026-12-08/README.md),
or go straight to
[`manuscript/main.pdf`](extensions/quantum-bell-readout-ambiguity-2026-12-08/manuscript/main.pdf).
Citation metadata for this paper is in
[`extensions/quantum-bell-readout-ambiguity-2026-12-08/CITATION.cff`](extensions/quantum-bell-readout-ambiguity-2026-12-08/CITATION.cff);
the repository-wide citation below is unchanged.

This extension is additive. It does not modify the original model or the
`horizon-observational-blindness-2026-12-06` and
`relativistic-observational-blindness-2026-12-07` extensions, and nothing in any of them is
retracted.

## License and citation

This notice covers only material owned by the author of this repository.

| material | licence |
|---|---|
| source code and scripts — `predict.py`, `verify.py`, `figure.py`, `model.py`, `words.py`, `run_all.sh`, `.gitignore`, `CITATION.cff` | **MIT** (`LICENSE`) |
| documentation, figures and tables — `README.md`, `figure.png`, `predictions.csv`, `comparison.csv`, `run.log` | **CC BY 4.0** (`LICENSE-CC-BY-4.0.txt`) |
| extension **source code** — everything under `extensions/horizon-observational-blindness-2026-12-06/code/` and `lean/`, under `extensions/relativistic-observational-blindness-2026-12-07/code/` and `lean/`, and under `extensions/quantum-bell-readout-ambiguity-2026-12-08/code/` and `lean/` (including its `run_all.sh`) | **MIT** (`LICENSE`) |
| extension **manuscript, documentation and author-owned research data** — `manuscript/`, `docs/`, `certificates/`, `out/`, `inputs/`, `README.md`, `REPRODUCIBILITY.md`, `SHA256SUMS.txt`, `MANIFEST.sha256` | **CC BY 4.0** (`LICENSE-CC-BY-4.0.txt`) |

Copyright © 2026 Elias De Jesús.

**Third-party works retain their own terms.** Nothing here relicenses any cited paper,
including Jacobson (1995), López–Stoll (2009), Lothaire (2002) and Morse–Hedlund (1940).
The author's **separately deposited Zenodo papers keep the terms of their own deposits** and are
not covered by this notice; this applies in particular to
[doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370) and
[doi:10.5281/zenodo.23167068](https://doi.org/10.5281/zenodo.23167068), which are cited here as
sources, not redistributed.

### Preferred citation

> Elias De Jesús. *Sturmian convergent parity and the two first-order horizon weightings.*
> Software and documentation, 2026. GitHub repository
> `innerlightr-wq/sturmian-horizon-focusing`.
> <https://github.com/innerlightr-wq/sturmian-horizon-focusing>

```bibtex
@software{DeJesus2026SturmianHorizon,
  author  = {De Jes{\'u}s, Elias},
  title   = {Sturmian convergent parity and the two first-order horizon weightings},
  year    = {2026},
  url     = {https://github.com/innerlightr-wq/sturmian-horizon-focusing},
  note    = {Software and documentation. ORCID 0009-0007-0190-9143}
}
```

If you cite the convergent-parity theorem specifically, please also cite the two sources it
rests on: López–Stoll (2009) for the Christoffel form `1z0`, and De Jesús v3,
[doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370), for the direct mismatch
lemma.

If you cite one of the **extension papers**, cite that paper by its own DOI rather than this
repository: the relativistic extension at
[doi:10.5281/zenodo.24950033](https://doi.org/10.5281/zenodo.24950033), and the quantum
Bell-readout preprint at
[doi:10.5281/zenodo.24988947](https://doi.org/10.5281/zenodo.24988947) (citation metadata in
that extension's own `CITATION.cff`). The author's separately deposited papers keep the terms
of their own deposits, as stated above.

## Sources

- **T. Jacobson**, *Thermodynamics of Spacetime: The Einstein Equation of State*,
  Phys. Rev. Lett. **75** (1995) 1260–1263,
  [doi:10.1103/PhysRevLett.75.1260](https://doi.org/10.1103/PhysRevLett.75.1260) —
  the **local thermodynamic argument**: the local Rindler construction,
  `δQ = −κ∫λT_kk` (eq. 2), `δA = ∫θ dλ` (eq. 3), Raychaudhuri (eq. 4), the endpoint condition
  `θ = σ = 0` at `P`, and the local approximation `θ = −λR_kk` whose boundary term is restored
  here.
- **E. De Jesús**, *The 3x+1 conjugacy map sends every Sturmian word to an irrational 2-adic
  integer*, v3, Zenodo, 2 October 2026,
  [doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370) —
  the **direct mismatch lemma**, Lemma 5.2(2), which places the single even-index difference at
  the last position and is what makes the even case exactly zero. (An attribution correction to
  that record's §1 and abstract is pending; it does not touch Lemma 5.2 or anything used here.)
- **J. López and P. Stoll**, *The 3x+1 conjugacy map over a Sturmian word*,
  Integers **9** (2009) #A13, 141–162,
  [doi:10.1515/INTEG.2009.014](https://doi.org/10.1515/INTEG.2009.014) —
  the **inherited arithmetic**: Definition 10, the Christoffel form `1z0` with palindromic
  centre `z`, `|z| = q−2`, `h(z) = p−1`, which is the load-bearing input to the theorem.
- **E. De Jesús**, *From Sturmian Capacity to Entropy-Deficit Survival*, v2, Zenodo,
  5 October 2026, [doi:10.5281/zenodo.23167068](https://doi.org/10.5281/zenodo.23167068) —
  **methodological background**: Appendix A.1, "the Sturmian structure belongs to the capacity
  boundary, not to each admissible valuation word". No mathematics from it is used here.
- **M. Lothaire**, *Algebraic Combinatorics on Words*, Cambridge University Press, 2002,
  [doi:10.1017/CBO9781107326019](https://doi.org/10.1017/CBO9781107326019), ch. 2 — standard
  reference for Christoffel and standard words.
- **M. Morse and G. A. Hedlund**, *Symbolic dynamics II. Sturmian trajectories*,
  Amer. J. Math. **62** (1940) 1–42, [doi:10.2307/2371431](https://doi.org/10.2307/2371431) —
  balanced ⟺ Sturmian; cited only where the uniqueness of the mechanical family is asserted.

## Files

| file | content |
|---|---|
| `predict.py` | conventions, the exact identity, the theorem and its proof, the parity check at nine convergents, reversal, the non-Sturmian control, the contrast scaling, the two limits (51 checks) |
| `verify.py` | the three-way numerical comparison and the edge-correction analysis (14 checks) |
| `figure.py` | produces `figure.png` |
| `model.py` | the null congruence and the exact `ψ'' = −½R_kk ψ` solver |
| `words.py` | `1c_β`, Christoffel words, moment-preserving moves |
| `predictions.csv` | the prediction table |
| `comparison.csv` | the three-way verification |
| `run.log` | the archived run |
| `LICENSE`, `LICENSE-CC-BY-4.0.txt`, `CITATION.cff` | licensing and citation metadata |
