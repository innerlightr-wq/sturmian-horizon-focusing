# Horizon observational blindness (2026-12-06)

Extension to *Sturmian convergent parity and the two first-order horizon weightings*.
**Additive**: the original first-order results, their scripts, figure and `run.log` are
unchanged, and nothing here revises a published claim.

**Paper:** *Exact Observational Blindness in Horizon Focusing: Transfer-Matrix Symmetry
and Sharp Limits on Source Reconstruction*, version 1.0 —
[`manuscript/main.pdf`](manuscript/main.pdf), source
[`manuscript/main.tex`](manuscript/main.tex).

## What this adds

The repository's first-order theorem says the area and boost-heat weightings see only
the zeroth and first moments of the stress profile. This extension asks what the
**complete amplitude-resolved** endpoint area response
`eps -> dA_f(eps) = 1 - psi_f(0;eps)^2` determines — and answers it sharply.

| result | statement |
|---|---|
| **exchange criterion** | for cyclic exchanges `w = p.s`, `v = s.p`: `psi_w(0) - psi_v(0) = P_12 Q_21 - P_21 Q_12`, so equality holds iff an off-diagonal determinant vanishes identically |
| **palindromic block words** | every block word over `{X, X^rev}` that is a palindrome in the blocks has its transfer matrix in the ray class `D(N)`; any two such can exchange order freely. Contains the reflection and arbitrary-power families |
| **sharp discrete modulus** | for `n = 2m` point pulses with masses in `{a,b}`: `omega = (a-b) h^2 n floor(n^2/16)`, with matching extremisers |
| **composite lengths** | every composite `n = dm` admits exact collisions with second-moment gap `2(a-b)h^2 m j k l(m-l)`; `d = 2` recovers the sharp even-length constant |
| **sharp continuous modulus** | at fixed window and fixed total stress, `omega = (a-b)p(1-p)/(4[b+(a-b)p])`, sharp by the bathtub principle; `= (a-b)/(8(a+b))` at `p = 1/2` |
| **geometric-mean deficit** | `F_max - F(fbar) = (fbar - sqrt(ab))^2 / (4(a-b) fbar)`, so the maximum is at the geometric mean, with value `(1/4) tanh((1/4) ln(a/b))` |
| **recovery** | `(psi(0;.), psi'(0;.))` determines count, spacing and ordered masses; so do two area responses across a known stress-free offset |
| **non-compositionality** | an exact obstruction says when an invisible local difference becomes visible after embedding |

## Scope, stated plainly

Shear-free, twist-free congruence; two transverse dimensions; a **prescribed** curvature
profile, not a coupled Einstein–matter system; the null-contracted Einstein equation
**assumed**, not derived; caustic-free interpretation wherever `theta` is used (a
sufficient condition is `|eps| L M_0 < 1`).

**No** new result of gravitational physics, **no** derivation of Einstein's equations,
**no** contradiction of Jacobson, **no** universal hierarchy in which geometry is slower
than matter, **no** equality of spacetime geometries, and **no** claim of experimental
detectability. Prime-length injectivity is an **open conjecture**, not a theorem.

The transfer-matrix, rearrangement and inverse-spectral machinery is **classical** and
is attributed as such in `docs/PRIOR_ART_FINAL.md`.

## Reproduction

    sh code/final/run_all.sh        # 33 assertions
    sh code/campaign1/run_all.sh    # 69 assertions (cpC3 needs numpy+scipy)
    sh code/campaign2/run_all.sh    # 62 assertions
    lean lean/SharpAmbiguity.lean   # 16 theorems, 0 sorry
    lean lean/HalfShift.lean        # 12 theorems, 0 sorry

**164 assertions across the three campaigns, 0 failures**, deterministic.
`REPRODUCIBILITY.md` has the full instructions and the exact Lean coverage.

## Layout

    manuscript/     the paper, LaTeX + PDF
    code/{campaign1,campaign2,final}/   verification suites, with their own runners
    lean/           HalfShift.lean (12 theorems), SharpAmbiguity.lean (16 theorems)
    docs/           theorems, proof audit, prior art, correction ledger, claim map
    certificates/   machine-readable exact certificates
    out/            verification logs from all three campaigns
