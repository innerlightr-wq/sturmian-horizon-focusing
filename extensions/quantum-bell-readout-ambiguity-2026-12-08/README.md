# Exact Pulse-History Identifiability and Bell-Readout Ambiguity in a Two-Qubit Model

**Preprint — not peer reviewed.**

Elias De Jesús · ORCID [0009-0007-0190-9143](https://orcid.org/0009-0007-0190-9143)
8 December 2026

Manuscript: [`manuscript/main.pdf`](manuscript/main.pdf) (26 pages).
Archived at [doi:10.5281/zenodo.24988947](https://doi.org/10.5281/zenodo.24988947)
(concept DOI [10.5281/zenodo.24988946](https://doi.org/10.5281/zenodo.24988946), as recorded
by Zenodo for this deposit). Licence CC BY 4.0 for the manuscript; MIT for the code.

Zenodo records the creator as "De Jesus, Elias"; the manuscript and this repository spell it
"De Jesús" (same ORCID). Both refer to the same author.

The PDF in this directory is **byte-identical to the deposited file**: 425378 bytes,
`sha256 d251e2d2a93d402b75cd97e3ca28e0e67c48567f26fc4e7e672f45623aee5d48`,
`md5 a317b3fe83f8d529cec8cf9a3e367b65` — the md5 Zenodo reports for the record. It has not
been rebuilt to insert the DOI.

This extension is **additive**. It does not modify the repository's original model or the
`horizon-observational-blindness-2026-12-06` and
`relativistic-observational-blindness-2026-12-07` extensions, and nothing in any of them is
retracted. Its subject is the same question those ask of a geometric observable — what an
observer provably cannot recover — asked here of a scalar quantum readout.

## What is in the paper

An exactly solvable two-qubit model. A binary pulse schedule — an isotropic exchange pulse
and a local `z`-rotation — drives a single-excitation sector, is encoded by a Laurent
polynomial vector over `Q`, and is read out through an optimized CHSH functional. The paper
separates what that readout identifies from how stably it does so.

**Low-order response: two statistics, and no others.** The second-order coefficient of the
Bell deficit returns the number of exchange pulses,

```
sum_e e^2 c_e = -49 n_0(w)^2 ,
```

and the fourth-order coefficient returns in addition a dispersion statistic of their
positions,

```
sum_e e^4 c_e = -2401 n_0(w)^4 - 71148 G(w) ,
```

where `G(w)` is the sum of squared differences of the local-pulse counts accumulated at the
exchange locations. Both are exact and unconditional, for arbitrary finite words.

**Exact decoding from prefix scores.** The sequence of optimized CHSH scores at successive
prefixes determines the schedule exactly: appending a local pulse leaves the score unchanged
and appending an exchange pulse always changes it, so the word is read off by testing
consecutive equality. A sufficient finite-horizon guarantee `eta < delta_N/4` and a separate
gate-calibration tolerance `|eps| < delta_N/(176 p^2 N)` are proved.

**No uniform robustness margin.** Along the all-exchange family `0^n` the consecutive score
differences are nonzero for every `n` yet have infimum zero, while the full two-qubit state
moves by the fixed positive amount `sqrt(p(2-p))·|sin(theta_0/2)|` at every step. Exact
identifiability at every finite horizon therefore coexists with the absence of any
all-length noise margin.

**What the terminal score alone cannot see.** It is invariant under leading and trailing runs
of local pulses and under reversal of the pulse order. A degree argument nevertheless proves
that deleting an *internal* local pulse always changes the response.

## The classification is conditional — read this before citing it

> **The full terminal-fibre classification is NOT a theorem of this paper.** The statement
> `S_w = S_v <=> core(v) in {core(w), core(w)^rev}` has an **unconditional** `<=` direction;
> its `=>` direction is proved only **conditionally on two explicitly stated open
> hypotheses**, (H-RSF) and (H-SCI), stated verbatim in §8.2 of the manuscript. **Both halves
> of (H-RSF) are open**: an earlier claim to have proved the palindromic half is withdrawn
> (`docs/CORRECTION_LEDGER.md`, entries F2 and I1), and the anti-self-reciprocity lemma that
> any proof will need is shown by counterexample not to suffice. The palindromic half is
> verified only for palindromic cores of length at most 14, which is a census, not a proof.

Everything else in the paper — the moment identities, the degree law, the decoder, the error
guarantee, the calibration bound, the instability witness, the equality lattice and the
completeness statement — is unconditional and independent of both hypotheses. §8.4 of the
manuscript gives the dependency map row by row.

## What this is not

* **Not peer reviewed.** A preprint.
* **Not an experiment**, and no experimental realization is claimed or proposed. Every score
  in the paper is computed from a state vector, not measured.
* **Not fully formalized.** The Lean file covers an arithmetic core only; §11.4 of the
  manuscript lists what is *not* formalized, which includes the whole of the classification
  section, the moment identities themselves, and every analytic and measurement step.
* **Not a device-independent Bell test**, and not nondisturbing monitoring of one unknown
  system. The protocol recovers the control schedule of a *reproducible* preparation whose
  model is known (§10).
* **No claim about Tsirelson's bound.** The model ceiling `S_* = 2 sqrt(1+p^2)` is a feature
  of the chosen excitation weight; at the stipulated `p = 1/2` it is `sqrt 5`, strictly below
  `2 sqrt 2`.

## Contents

| path | what it is |
|---|---|
| [`manuscript/main.pdf`](manuscript/main.pdf) | the deposited manuscript, 26 pages, byte-identical to the Zenodo file |
| [`manuscript/main.tex`](manuscript/main.tex) | its LaTeX source, which builds that PDF |
| [`code/`](code/) | 12 verification scripts, the shared exact Laurent machinery (`qlib.py`), the strict driver (`run_all.py`), the manifest generator and the clean-extraction test |
| [`lean/BellReadout.lean`](lean/BellReadout.lean) | 36 machine-checked theorems with an inline `#print axioms` audit |
| [`docs/`](docs/) | theorem status, claim–evidence–attribution tables, prior art, precision audit, the full correction history and the final revision report |
| [`out/`](out/) | completed verification logs, the two-pass determinism record, the Lean axiom audit and the clean-extraction report |
| [`inputs/INITIAL_STATE.txt`](inputs/INITIAL_STATE.txt) | read-only provenance: the pre-pass state, with every baseline fact re-verified |
| [`MANIFEST.sha256`](MANIFEST.sha256) | digests of every file in this directory |
| [`CITATION.cff`](CITATION.cff) | citation metadata for **this paper** (the repository-wide citation is unchanged) |

Read the documentation in this order: [`docs/REPORT.md`](docs/REPORT.md) and
[`docs/REVISION_REPORT.md`](docs/REVISION_REPORT.md) for what was done,
[`docs/CLAIM_EVIDENCE_ATTRIBUTION.md`](docs/CLAIM_EVIDENCE_ATTRIBUTION.md) for the status of
each claim, [`docs/ATTRIBUTION.md`](docs/ATTRIBUTION.md) and
[`docs/CLASSIFICATION_STATUS.md`](docs/CLASSIFICATION_STATUS.md) before citing anything as
new, and [`docs/CORRECTION_LEDGER.md`](docs/CORRECTION_LEDGER.md) for everything corrected or
withdrawn across the campaign — including defects in the author's own tests and prose.

`docs/REPORT.md`, `docs/RELEASE_DECISION.md` and `docs/CLAIM_EVIDENCE_MAP.md` open with an
explicit **BASELINE DOCUMENT** banner and describe the earlier 14-page / 84-assertion /
16-theorem state. Their figures are correct for what they describe and are deliberately not
renumbered; the superseding figures are in `docs/REVISION_REPORT.md` and
`docs/RECOMMENDATION.md`. Those two baseline documents also reference an `INPUT_STATE.txt`
belonging to the earlier audit workspace, which is not part of this extension.

## Reproduction

Full instructions, including the ordering constraints that matter, are in
[`docs/REPRODUCTION.md`](docs/REPRODUCTION.md) and
[`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md). In brief, from this directory:

```sh
# Python 3 with sympy and mpmath; no numpy, no scipy anywhere.
# The strict driver invokes ../.venv/bin/python relative to code/ by design, so create
# the virtual environment HERE, at the extension root:
python3 -m venv .venv
.venv/bin/pip install sympy mpmath
cd code && ../.venv/bin/python run_all.py      # ~24 min
```

Expected: `SUITE: ALL PASS (163/163 expected assertions, 12/12 scripts)`. The driver fails
loudly on a missing script, a nonzero exit, a per-script count differing from its recorded
expectation, or a total differing from the expected total, so a reduced suite cannot present
itself as a smaller success. Do **not** rewrite the interpreter path with `realpath`: see the
note at the top of `run_all.py`.

```sh
cd lean && lean BellReadout.lean          # lean 4.36.0, core only, no mathlib, no imports
```

Expected: no errors, one pre-existing unused-variable warning, and 36 `#print axioms` lines,
each reporting a subset of `[propext, Classical.choice, Quot.sound]`. **Any occurrence of
`sorryAx` in that output invalidates the theorem on that line** — `lean` exits 0 regardless,
which is why the audit block is part of the source.

```sh
cd manuscript && pdflatex main.tex        # repeat until main.toc is byte-stable (pass 2)
sha256sum -c MANIFEST.sha256
```

The manuscript rebuild is **not** expected to reproduce the deposited PDF byte for byte:
`pdflatex` embeds a timestamp. Byte-identical *logs* and a byte-identical *PDF* are separate
claims, and only the first is made.

## Verification status

Two kinds of record are kept apart here. The following were completed in the campaign
workspace against **these** code and Lean sources, which were not modified afterwards:

| check | result | evidence |
|---|---|---|
| suite, two full passes | `163/163` assertions, `12/12` scripts, both passes | [`out/runF1.log`](out/runF1.log), [`out/runF2.log`](out/runF2.log) |
| two-pass determinism | 12 per-script logs compared byte for byte, **12 identical, 0 differing** | [`out/determinism.txt`](out/determinism.txt) |
| Lean | exit 0, **36 theorems, 36 axiom reports, 0 `sorryAx`** | [`out/lean.log`](out/lean.log) |
| clean extraction | manifest verified on a pristine snapshot, then Lean and LaTeX rebuilt: 26 pages, 0 undefined references, 0 `sorryAx` | [`out/extraction_check.txt`](out/extraction_check.txt) |

`out/run1.log` and `out/run2.log` are superseded intermediate driver logs from the earlier
124-assertion / 9-script stage, and `out/run3.log` is an interrupted run carrying no result.
They are kept because this project records its history rather than erasing it; the final
passes are `runF1` and `runF2`. The paths and file counts quoted inside
`out/extraction_check.txt` are those of the campaign workspace, not of this repository
directory.

Arithmetic is kept separate by kind, and the manuscript says so where it matters: the
polynomial identities, moments, degrees and leading coefficients are computed in **exact
rational arithmetic**, while the scores, deficits, `delta_N` and trace distances are
**fixed-precision `mpmath`** estimates. In particular `delta_13 = 5.5163534e-7` is a
high-precision estimate, not a certified bound.

## Licence

Source code in `code/` and `lean/` — **MIT** (`../../LICENSE`).
Manuscript, documentation, figures and author-owned research data in `manuscript/`, `docs/`,
`out/`, `inputs/`, this `README.md` and `MANIFEST.sha256` — **CC BY 4.0**
(`../../LICENSE-CC-BY-4.0.txt`), matching the licence of the Zenodo deposit.
