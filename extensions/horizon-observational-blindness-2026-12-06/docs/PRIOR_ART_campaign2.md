# Prior art and originality audit

Conducted **before** drafting publication claims, as the brief requires.
Classification: **(1)** classical, **(2)** direct consequence, **(3)** new application
of established mathematics, **(4)** potentially original quantitative result,
**(5)** numerical observation, **(6)** refuted.

## Search terms used

Floquet discriminants and cyclic invariance of monodromy; reflection-symmetric transfer
matrices; layered-media reversal, reciprocity and Stokes relations; Hill equations and
isospectral potentials; inverse Sturm–Liouville theory; Krein strings; Stieltjes
continued fractions; Borg–Marchenko uniqueness and norming constants; isospectral mass
densities; mixed Dirichlet–Neumann boundary conditions; Sturmian transfer matrices and
trace maps; palindromic matrix products; rearrangement inequalities and the bathtub
principle; optimal recovery and moduli of continuity; Raychaudhuri focusing inverse
problems; homogenisation of rapidly varying coefficients; second-moment sharp bounds for
vibrating strings.

**Limitations.** Targeted English-language web queries plus two abstract-level reads
(Jacobson 1995, Tourigny arXiv:1101.2989). **No systematic database querying, no
citation-graph traversal, no monograph consultation, and no full-text reading of the
inverse-spectral literature.** The phrase used throughout is **"not located in the
literature reviewed"**, never "original".

## Findings

| # | item | class | note |
|---|---|---|---|
| 1 | `tr(AB) = tr(BA)`; conjugate words have equal transfer-matrix traces | **(1)** | Standard in the Sturmian/quasicrystal trace-map literature, where conjugacy of words (`w1 = uv`, `w2 = vu`) and cyclic trace invariance are the basic tools. |
| 2 | **"any word is isospectral to its cyclic permutations"**; **"every word is isospectral to its mirror image"** | **(1)** | Surfaced explicitly in the search. **Directly adjacent to this work and the most important attribution point.** See the separation below. |
| 3 | Floquet discriminant independent of the unit-cell origin | **(1)** | Immediate from #1. |
| 4 | Reversal identity `M_{f_rev} = S M_f^{-1} S` | **(1)/(2)** | The Raychaudhuri instance of layered-media reversal / Stokes relations. |
| 5 | Cayley–Hamilton for `SL(2)`, `N^j = u_j N + v_j I` | **(1)** | Textbook. |
| 6 | Volterra iteration, the `J_m` hierarchy | **(1)** | Classical. |
| 7 | Borg–Marchenko: one spectrum insufficient, two sufficient | **(1)** | Borg 1952; Marchenko 1950, 1952. Cited as the reason no general uniqueness is claimed. |
| 8 | Krein's inverse string problem; **Stieltjes' continued fraction solves the purely discrete case** | **(1)** | Tourigny, arXiv:1101.2989, which adapts it beyond the discrete case. **Our reconstruction algorithm is this machinery; no originality claimed.** |
| 9 | Bathtub principle; rearrangement extremisers for a weighted integral under box and mass constraints | **(1)** | Classical. |
| 10 | Chebyshev-centre / optimal-recovery identity, moduli of continuity | **(1)** | Information-based complexity; functional observability. |
| 11 | **The block-exchange criterion** `P_12 Q_21 = P_21 Q_12` for equality of the **boundary value** `(MM)_22` | **(3)/(4)** | Not located in the literature reviewed. See the separation below. |
| 12 | **The palindromic-block-word theorem** and its `D(N)` lemma | **(4)** | Not located. Contains #11's two previously known families and the `n = 8` exceptions, and is exhaustive on the binary alphabet to `n = 9`. |
| 13 | **Sharp discrete modulus** `(a-b)h^2 n floor(n^2/16)` | **(4)** | The ingredients (#1, #8, #9, #10) are all classical; the **combination** into a sharp observational-ambiguity modulus for a horizon endpoint response was not located. |
| 14 | **Sharp normalised continuous modulus** and the geometric-mean optimum | **(4)** | Not located. |
| 15 | **Odd-prime dichotomy** (zero modulus at odd prime pulse counts) | **(4)/(5)** | Not located; stated with its proof gap (Theorem 3's exhaustiveness is verified only to `n = 9`). |
| 16 | **Embedding obstruction** `P_21 Delta_12 Q_22 + P_22 Delta_21 Q_12` | **(2)/(4)** | Elementary algebra; the *observational* reading is the contribution. |
| 17 | "`p` and `s` arbitrary block words over `{X, X^rev}`" | **(6)** | **Refuted**: 244 of 340 fail. |
| 18 | `J_2` determined by convergent parity | **(6)** | **Refuted** in Campaign I; not resurrected. |

## The separation that must be stated clearly

Item #2 is the closest prior art and it is **not** what we prove.

> Cyclic permutation preserves the **trace**, hence the spectrum. It does **not** in
> general preserve the **endpoint boundary value** `(MM)_22`, which is what the
> complete endpoint observer measures. Only **20 of 3 487** binary conjugate pairs up
> to `n = 9` are degenerate for the boundary value.

Our criterion is therefore **strictly finer than isospectrality**, and the sharp moduli
are statements about a mixed Dirichlet–Neumann boundary response, not about a spectrum.
Any manuscript must make this distinction in the introduction, cite the isospectrality
literature for #2, and claim only the boundary-value specialisation.

## The principal originality question, answered

> *Has the exact sharp ambiguity of a source's second moment under complete
> mixed-boundary endpoint observation already been derived for binary point-mass
> strings or bounded continuous densities?*

**Not located in the literature reviewed.** The four ingredients — the transfer-matrix
identities, the existence of isospectral sources, complementary inverse-spectral
recovery, and rearrangement extremisers — are each classical and are attributed above.
The **precise combination**, producing a sharp modulus with an explicit constant and
matching extremisers for this observer, was not found. That combination is the
candidate contribution, and it must be described as a **sharp specialisation to horizon
endpoint observation**, not as a new general theorem.

**Given the limitations of this audit, a reviewer with access to the inverse-spectral
monograph literature could plausibly locate a closer antecedent, particularly for the
discrete case.** That risk is recorded in `RELEASE_DECISION.md`.
