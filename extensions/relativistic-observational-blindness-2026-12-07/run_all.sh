#!/bin/sh
# Run all three relativistic campaigns. Paths resolve against this script's location.
set -e
D=$(cd "$(dirname "$0")" && pwd)
PY=${PYTHON:-python3}
for c in campaign1 campaign2 release-audit; do
  echo "=== $c ==="
  "$PY" "$D/code/$c/run_all.py"
done
echo "=== lean ==="
if command -v lean >/dev/null 2>&1; then lean "$D/lean/BoundaryBlindness.lean"; else
  echo "(lean not on PATH; skipping)"; fi
