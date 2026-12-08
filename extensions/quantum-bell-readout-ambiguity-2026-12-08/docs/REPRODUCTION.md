# Reproduction instructions

## Prerequisites

* Python 3 with `sympy` and `mpmath`. **No `numpy`, no `scipy`** is used anywhere.
* `pdflatex` (TeX Live 2026 was used).
* `lean` 4.36.0, **core only** — no mathlib, no imports.

## The `.venv` symlink

`.venv` in the workspace root is a **symlink**. The runner invokes
`os.path.join(HERE, '..', '.venv', 'bin', 'python')` deliberately and must not be "fixed" to
use `os.path.realpath()`: resolving the symlink lands on a prefix whose `site-packages`
lacks `sympy`, which silently reduces the suite rather than failing it. The cosmetic
`RuntimeWarning: Unexpected value in sys.prefix` on the parent process is expected and is
the price of invoking through the symlink.

## Computation

    cd code && ../.venv/bin/python run_all.py

The runner is strict: it fails loudly on a nonzero exit, a missing script, a per-script
assertion count differing from the recorded expectation, a title mismatch, or a total
differing from `EXPECTED_TOTAL`. A reduced suite therefore cannot masquerade as a smaller
"ALL PASS". Expected result:

    SUITE: ALL PASS (163/163 expected assertions, 12/12 scripts)

Per-script logs are written to `out/ck*.log`. Determinism was checked by running the whole
suite twice over the final sources: the first pass's logs were kept in `out/passA/` (driver
log `out/runF1.log`) and the second pass overwrote `out/ck*.log` (driver log
`out/runF2.log`); the twelve per-script logs were then compared byte for byte. Both passes
completed with `163/163` and all twelve logs are identical — see `out/determinism.txt`, which
quotes the two completed `SUITE:` lines rather than an expectation. Determinism is claimed
only because those two completed passes were compared; a pass still running is not evidence.

**Byte-identical logs are not the same claim as a byte-identical PDF.** The logs are
reproducible because every quantity is computed in exact rational arithmetic or in `mpmath`
at a fixed precision, with no RNG anywhere. The PDF is not asserted to be byte-reproducible:
`pdflatex` embeds a timestamp. These two are kept separate on purpose.

## Formalization

    cd lean && lean BellReadout.lean

Expected: no errors, one pre-existing unused-variable warning, and 36 `#print axioms` lines,
each reporting a subset of `[propext, Classical.choice, Quot.sound]`. **Any occurrence of
`sorryAx` in that output invalidates the theorem on that line.** The audit block is inline
and part of the artefact, because `lean` exits 0 on a file whose theorems depend on
`sorryAx` — a trap this project has hit repeatedly, since `ring`, `positivity`, `nlinarith`
and `Int.mul_self_nonneg` do not exist in a core-only build.

What is formalized is the **arithmetic core** only, and the file's header lists explicitly
what is not: no analytic step, no statement about Laurent polynomials, states, trace
distances or measurement, no transcendence, no Hoeffding, and no general-`n` Lagrange
identity. The instances are labelled as instances.

## Manuscript

    cd manuscript && pdflatex main.tex && pdflatex main.tex

**Run `pdflatex` until `main.toc` is byte-stable across consecutive passes** — for the final
version it stabilises at the **second** pass, checked by running five consecutive passes and
comparing `main.toc` and `main.aux` each time — and do **not** delete `main.aux`/`main.toc`
before checking, or the shipped table of contents can predate the final pagination. That
happened once in this project and is recorded as entry F11 in `CORRECTION_LEDGER.md`.

Expected for the final version: **26 pages**, no undefined, multiply-defined or missing
references, one overfull `\hbox` of 2.07pt and five underfull boxes (all harmless; no
redesign was undertaken for them), and a table of contents whose 32 entries each match the
page its heading actually appears on. The TOC check is not optional: compare the extracted
PDF text against `main.toc` rather than assuming two passes suffice.

## Verifying the package

    sha256sum -c MANIFEST.sha256

The manifest is generated **after** the final build, so it covers the PDF that is shipped.

## Ordering of the final package steps

The clean-extraction test verifies `MANIFEST.sha256` on a pristine snapshot **before**
rebuilding anything inside the extraction, and it writes its own report into
`out/extraction_check.txt`. A manifest therefore cannot cover that report at the moment the
test reads it: the shell truncates the report before the snapshot is taken, so a manifest
listing it makes the test's own step [2] fail on a file the test itself is writing. This is
the same self-reference the manifest already handles for itself (`make_manifest.sh` excludes
`MANIFEST.sha256`), and it is resolved by ordering rather than by weakening any check. The
final package was produced in exactly this order:

1. the last `pdflatex` build, run to `main.toc`/`main.aux` stability;
2. every documentation update;
3. `out/determinism.txt`, written only after **both** suite passes had completed and their
   twelve logs had been compared;
4. `rm -f out/extraction_check.txt` and `code/make_manifest.sh` — a 74-file manifest of the
   shipped sources, PDF, logs and docs, not listing the report the next step writes;
5. `code/extraction_test.sh > out/extraction_check.txt` — its step [2] verifies the 74-file
   manifest from step 4 and reports **0 mismatches**;
6. `code/make_manifest.sh` again — the shipped 75-file manifest, which additionally covers
   the report written in step 5 and verifies `75 OK`.

The one file whose digest is not re-checked by the extraction test is therefore the test's own
report; re-running the test against the final manifest would be circular and is deliberately
not attempted. A reproducer who wants the shipped report verified can run
`sha256sum -c MANIFEST.sha256`, which covers it.
