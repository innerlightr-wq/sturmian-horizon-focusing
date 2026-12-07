# Reproducibility — final release

## Environment

* **Exact layer** (`cpB`, `cpCD`): Python 3 **standard library only** (`fractions`,
  `itertools`). All polynomial algebra is exact rational arithmetic; **no floating
  point enters any assertion.** `code/exact.py` implements the ring `Q[eps,...]`, 2x2
  matrices, transfer matrices and the Volterra moments from scratch. `sympy` is not
  installed on this machine and is not used.
* **Mixed layer** (`cpI`): standard library, using closed-form piecewise-constant
  transfer matrices `[[cos kl, sin(kl)/k], [-k sin kl, cos kl]]`, `k = sqrt(eps c/2)`,
  and a seeded `random.Random(20261206)`. Every claim is an inequality against the
  arithmetic floor, never an identity. **No ODE solver is used anywhere.**
* **Lean 4.36.0**, no imports, no mathlib.
* **LaTeX**: `latexmk` + `pdflatex`.
* Campaign I's `cpC3` alone needs `numpy`/`scipy`, in its own venv.

## Commands

    sh run_all.sh                                   # final suite -> out/<timestamp>/
    lean lean/SharpAmbiguity.lean                   # prints the axiom profile
    cd manuscript && latexmk -pdf main.tex          # 12 pages, zero unresolved refs

    # prior campaigns, each self-contained
    cd ~/scratch/horizon-observational-blindness-2026-12-06        && sh run_all.sh
    cd ~/scratch/horizon-sharp-observational-ambiguity-2026-12-06  && sh run_all.sh

    # repository under study, read-only in its own clone
    cd ~/GitHub/sturmian-horizon-focusing && PY=<python-with-numpy-scipy> ./run_all.sh

## Expected baseline

    final suite   : 35 assertions, 0 failures  (33 + 2 from probeC)
                    cpB, cpCD logs byte-identical across two runs
                    cpI assertion lines byte-identical
    Campaign I    : 69 assertions, 0 failures
    Campaign II   : 62 assertions, 0 failures
    repository    : 65 / 65, unmodified
    Lean          : 16 theorems, 0 sorry, axioms [propext, Classical.choice, Quot.sound]
    manuscript    : 12 pages, 0 errors, 0 undefined, 0 overfull

    TOTAL: 166 assertions across the three campaigns, 0 failures.
    (The host repository's 65 checks are SEPARATE, earlier work, reproduced unmodified.)

Every printed assertion is a **computed boolean**. The only randomness is seeded, so
runs are deterministic. The final suite takes roughly three minutes; Campaign II about
ten, dominated by exhaustive `2^n` censuses.

## Scripts

| script | content |
|---|---|
| `code/exact.py` | polynomial ring, 2x2 matrices, transfer matrices, Volterra moments, `Verdict` (unchanged from Campaign I) |
| `code/cpB.py` | composite-length gap formula, the lower bound and the proposed table, agreement with every census, the three prime/composite claims |
| `code/cpCD.py` | the three equivalent forms of `F`, the geometric-mean deficit in exact arithmetic, square-root normalisation, periodic mollification, two-window recovery and full reconstruction from two area responses |
| `code/cpI.py` | the caustic-free sufficient condition, the corrected homogenisation statement, the midpoint/centroid target distinction |
| `code/probeC.py` | the corrected reconstruction leading-coefficient argument: the half-gap factor applies only to the original observation, later steps have full gaps |

## Lean coverage — exact scope

**Formalised**: `lean/HalfShift.lean` 12 theorems, `lean/SharpAmbiguity.lean` 16 theorems: `tau_offdiag`, `tau_anti`,
`conj_diff`, `conj_iff`, `D_conj`, `D_tau`, `sum_odd_squares_gap`, `even_count_range`,
`odd_count_range`, `sq_nonneg`, `product_le_quarter_square`, `block_partial_sum`,
`block_pair_sum`, `block_first_moment`, `geometric_mean_deficit`,
`half_shift_derivative`.

That is: the block-exchange identity and criterion; the off-diagonal-ray lemma; the
even and odd range identities and `4l(m-l) <= m*m`; the composite-length block-sum
identities and the block first moment; and the geometric-mean deficit in cleared
polynomial form.

**NOT formalised**: that `M.d` is `psi(0)` for the Raychaudhuri problem; the Volterra
hierarchy; Step 1 of the sharp theorem; the rearrangement argument; the floor
comparison; the bathtub principle; the continuous extremisers; the mollification
argument; the reconstruction and two-window theorems; the minimax identity; the
homogenisation bound; and anything about horizons, Jacobson, inverse-string theory or
Sturmian words.

> **Lean verification of 2x2 matrix identities and four polynomial identities is not
> formal verification of general relativity, of inverse-string theory, or of the
> manuscript.**

Axiom profile: `[propext, Classical.choice, Quot.sound]`, the standard classical trio;
`Classical.choice` enters through `grind`. There is **no `sorryAx`** — an earlier draft
introduced one through a failed `nlinarith`, caught by the axiom print.

## Preservation

The repository `innerlightr-wq/sturmian-horizon-focusing` at `c7a05a2` and both prior
campaign workspaces are **unmodified**. Nothing was pushed, tagged, released or
deposited.
