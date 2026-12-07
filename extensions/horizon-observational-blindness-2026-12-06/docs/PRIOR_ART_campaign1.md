# Prior art and originality audit

Conducted before manuscript preparation, as the brief requires. Classification scheme:
**(1)** classical theorem, **(2)** direct consequence, **(3)** new application of
established mathematics, **(4)** potentially original quantitative result,
**(5)** numerical observation, **(6)** refuted hypothesis.

## Searches performed

Targeted English-language web queries on: Floquet discriminants and cyclic invariance of
monodromy; reflection-symmetric transfer matrices; reversal of layered media and Stokes
relations; Hill equations and isospectral potentials; inverse Sturm–Liouville theory;
Krein strings; Borg–Marchenko uniqueness and norming constants; trace maps for Sturmian
Schrödinger operators; conjugate words and transfer-matrix traces; homogenisation of
rapidly oscillating ODEs.

**This was not an exhaustive search.** No systematic database querying, no
citation-graph traversal, no examination of the Sturm–Liouville or transfer-matrix
monograph literature. Exhaustive priority is **not** claimed.

## Findings

| # | item | class | note |
|---|---|---|---|
| 1 | `tr(AB) = tr(BA)`; conjugate words have equal transfer-matrix traces | **(1)** | Explicitly standard in the Sturmian/quasicrystal Schrödinger literature, where "two words are conjugate if `w1 = uv`, `w2 = vu`" and trace invariance under cyclic permutation is the basis of the trace map. Damanik and collaborators; see the trace-map literature. **No originality claimed.** |
| 2 | Floquet discriminant of a periodic layered medium is independent of the choice of unit-cell origin | **(1)** | Immediate from #1 and used routinely in band-structure analysis. **No originality claimed.** |
| 3 | Reversal identity `M_{f_rev} = S M_f^{-1} S` | **(1)/(2)** | The Raychaudhuri instance of the standard reversal/reciprocity relation for 1-D layered media (transmission unchanged under reversal of the stack, reflection not; generalised Stokes relations). The two-line ODE proof is elementary. **No originality claimed.** |
| 4 | Symmetric profile ⟹ equal diagonal entries ⟹ `psi(0) = (1/2) tr M` | **(2)** | Direct consequence of #3 in this model's boundary conditions. |
| 5 | Volterra iteration and the ordered-integral hierarchy `J_m` | **(1)** | Classical. The explicit `J_1, J_2` forms and the point-pulse truncation are elementary. |
| 6 | Borg–Marchenko: one spectrum does not determine the potential; two spectra do; norming constants supply the missing half | **(1)** | Borg 1952, Marchenko 1950/1952, and the modern local versions. Directly relevant to Checkpoint D2 and **not** reproved here. |
| 7 | **The cyclic-conjugate criterion** `P_12 Q_21 = P_21 Q_12` as a necessary and sufficient condition for equality of the *endpoint boundary value* (not the trace) of two conjugate trains | **(3)/(4)** | The ingredients are classical, but the criterion is a statement about a boundary-value response rather than a spectral discriminant, and I did not locate it in the material reviewed. |
| 8 | **The palindromic half-shift theorem**: `U U^rev` and `U^rev U` have identical endpoint-area responses at all amplitudes | **(3)** | A direct consequence of #1 + #4. The combination — conjugacy *and* palindromicity, yielding an exact all-orders degeneracy of a horizon response — is the new application. |
| 9 | **The non-palindromic family** `X^j X^rev` vs `X^rev X^j` | **(4)** | Follows from #7 via Cayley–Hamilton. Not located in the material reviewed; shows the half-shift theorem is not the complete criterion. |
| 10 | Complementary recovery: `psi'(0)` separates exactly when `MM(U)_21 (d-a) != 0` | **(2)/(4)** | The block algebra is trivial; the *observational* reading — an exactly blind target with an explicitly identified complementary boundary observable — is the contribution, and parallels the author's SAT result. |
| 11 | Exact finite-window minimax ambiguity moduli for named source targets | **(4)** | The optimal-recovery/Chebyshev-centre identity is classical (information-based complexity, functional observability). Its application to this model with exact rational moduli is new here. |
| 12 | Grönwall/Volterra homogenisation bound | **(1)** | Textbook. The discrepancy-based form and the balanced-vs-clumped separation are **(5)** numerical observations supporting it. |
| 13 | Sturmian higher-order coefficients have no convergent-parity formula | **(6)** | A **negative** result: `J_2` is not a function of `(k, S)`, so the first-order arithmetic cannot control second order. |
| 14 | The odd-length analogue `U c U^rev` vs `U^rev c U` | **(6)** | **Refuted.** 0 of 72 tested pairs agree. |
| 15 | Exact degeneracy for overlapping/truncated Gaussians | **(6)** | **Refuted as an exact statement**; quantified as an approximation instead. |

## What is and is not claimed

**Claimed as potentially original**, modulo the non-exhaustive search: items 7, 9, 10,
11 — that is, the *criterion*, the *non-palindromic family*, the identification of the
complementary observable, and the exact minimax moduli, all as statements about
finite-window horizon-area response.

**Not claimed**: cyclic trace invariance, reflection symmetry of transfer matrices,
Volterra iteration, Floquet theory, inverse Sturm–Liouville uniqueness, Krein strings,
or the optimal-recovery identity. These are classical and are used as such.

**The potential contribution is the application**: exact horizon-response ambiguity,
complementary geometric observables, and Sturmian-controlled refinement — not the
underlying matrix algebra.
