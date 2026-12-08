#!/bin/sh
# Run the verification suite and the Lean axiom audit for this extension.
#
# The strict driver code/run_all.py invokes ../.venv/bin/python relative to code/ BY DESIGN
# -- see the note at the top of that file; resolving the path with realpath lands on a
# prefix whose site-packages lacks sympy and SILENTLY reduces the suite.  So a virtual
# environment must exist at this directory's root.  This script refuses to run without one
# rather than fall back to an interpreter the recorded logs were not produced with.
set -e
D=$(cd "$(dirname "$0")" && pwd)

if [ ! -x "$D/.venv/bin/python" ]; then
  echo "No interpreter at $D/.venv/bin/python"
  echo
  echo "Create it first:"
  echo "  python3 -m venv '$D/.venv'"
  echo "  '$D/.venv/bin/pip' install sympy mpmath"
  exit 2
fi

echo "=== suite ==="
( cd "$D/code" && ../.venv/bin/python run_all.py )

echo "=== lean ==="
if command -v lean >/dev/null 2>&1; then
  lean "$D/lean/BellReadout.lean"
else
  echo "(lean not on PATH; skipping)"
fi
