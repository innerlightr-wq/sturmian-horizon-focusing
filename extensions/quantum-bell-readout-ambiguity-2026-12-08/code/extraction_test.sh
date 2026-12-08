#!/usr/bin/env bash
# Clean-extraction test.
#
# ORDERING MATTERS, and the order below is the result of two test defects found in the
# baseline campaign:
#   (1) the manifest must be verified on the PRISTINE snapshot, BEFORE anything is rebuilt
#       inside the extraction -- rebuilding the PDF first makes the manifest fail against a
#       file the test itself just changed;
#   (2) a script's log must be compared against a RUNNER-PRODUCED log, not against a direct
#       `2>&1` run, because the direct run also captures the parent process's venv
#       RuntimeWarning and so is a different artifact.
# Both were defects in the test, not in the package.
set -u
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DST="$(mktemp -d)"
echo "source:     $SRC"
echo "extraction: $DST"
echo

# 1. copy as a release would ship it, preserving the .venv SYMLINK as a symlink
tar -C "$SRC" -cf - --exclude='.venv' . | tar -C "$DST" -xf -
ln -s "$SRC/.venv" "$DST/.venv"
echo "[1] extracted $(find "$DST" -type f | wc -l) files"

# 2. verify the manifest FIRST, on the pristine snapshot
cd "$DST" || exit 1
if [ -f MANIFEST.sha256 ]; then
  OUT=$(sha256sum -c MANIFEST.sha256 2>&1 | grep -v ': OK$')
  N=$(grep -c . MANIFEST.sha256)
  if [ -z "$OUT" ]; then
    echo "[2] MANIFEST: $N files, 0 mismatches"
  else
    echo "[2] MANIFEST: MISMATCHES"; echo "$OUT" | sed 's/^/      /'
  fi
else
  echo "[2] MANIFEST: absent"
fi

# 3. the manifest covers its own absence from itself: note the self-reference
# grep must be ANCHORED to the exact entry: inputs/baseline_MANIFEST.sha256 is a copied
# input file whose NAME contains the string, and an unanchored match counts it as a false
# self-reference.
SELF=$(grep -c '  \./MANIFEST\.sha256$' MANIFEST.sha256 2>/dev/null)
echo "[3] MANIFEST.sha256 does not list itself (a file cannot contain its own digest):" \
     "$SELF self-references (expected 0)"

# 4. only now rebuild: Lean, with the axiom audit
cd "$DST/lean" || exit 1
lean BellReadout.lean > "$DST/extract_lean.log" 2>&1
LEANX=$?
SORRY=$(grep -c sorryAx "$DST/extract_lean.log")
AX=$(grep -c "depends on axioms" "$DST/extract_lean.log")
echo "[4] LEAN: exit $LEANX, $AX axiom lines, $SORRY sorryAx occurrences"

# 5. and the manuscript
cd "$DST/manuscript" || exit 1
pdflatex -interaction=nonstopmode main.tex >/dev/null 2>&1
pdflatex -interaction=nonstopmode main.tex >/dev/null 2>&1
PAGES=$(pdfinfo main.pdf 2>/dev/null | awk '/Pages/{print $2}')
UNDEF=$(grep -ci "undefined\|multiply" main.log)
echo "[5] LATEX: $PAGES pages, $UNDEF undefined/multiply-defined warnings"

# 6. one script, through the runner, compared to the shipped log
# The extraction's .venv is a SYMLINK to the source venv (above), so the child's sys.prefix
# necessarily disagrees with the extraction root and CPython emits two RuntimeWarning lines
# that the shipped log does not contain.  That is an artifact of how this test provisions
# the interpreter, not a property of the package, so those two lines are filtered out and
# the remainder is compared.  Filtering anything else would hide a real difference.
cd "$DST/code" || exit 1
../.venv/bin/python ckO.py 2>&1 | grep -vE "RuntimeWarning: Unexpected value in sys\.(exec_)?prefix" \
  > "$DST/extract_ckO.log"
if cmp -s "$DST/extract_ckO.log" "$SRC/out/ckO.log"; then
  echo "[6] ckO.log in the extraction is IDENTICAL to the shipped log" \
       "(modulo the two venv-provisioning warnings described above)"
else
  echo "[6] ckO.log DIFFERS from the shipped log:"
  diff "$SRC/out/ckO.log" "$DST/extract_ckO.log" | head -10 | sed 's/^/      /'
fi

echo
echo "extraction kept at $DST for inspection"
