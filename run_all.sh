#!/usr/bin/env bash
# Sturmian convergent parity and the two first-order horizon weightings.
#   PY=/path/to/python ./run_all.sh
# Requires numpy, scipy, matplotlib.  No network, no external checkout.  About three minutes.
set -u
cd "$(dirname "$0")"
PY="${PY:-python3}"
tot=0; pas=0
for f in predict.py verify.py balance.py; do
  echo "################ $f"
  out=$(timeout 3600 "$PY" -u "$f" 2>&1) || { echo "$out"; echo "RUNNER: $f failed"; exit 1; }
  echo "$out"
  p=$(printf '%s\n' "$out" | grep -c '^PASS  '); fl=$(printf '%s\n' "$out" | grep -c '^FAIL  ')
  tot=$((tot+p+fl)); pas=$((pas+p))
  [ "$fl" -ne 0 ] && { echo "RUNNER: $fl failing checks in $f"; exit 1; }
  echo
done
echo "################ figure.py"
timeout 1200 "$PY" -u figure.py || exit 1
echo "################ balance_figure.py"
timeout 1200 "$PY" -u balance_figure.py || exit 1
echo
echo "========================================================================"
echo "HORIZON CLOCK (release candidate): $pas / $tot checks passed"
echo "========================================================================"
