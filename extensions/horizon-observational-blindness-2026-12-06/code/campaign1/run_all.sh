#!/bin/sh
# Campaign I suite.  Run from anywhere.
#   sh run_all.sh [exact-python] [numeric-python]
# The EXACT layer needs only the Python standard library.  cpC3 (continuous
# finite-width profiles) additionally needs numpy + scipy; pass such an interpreter
# as the second argument.  If it is unavailable, cpC3 is SKIPPED and reported.
set -e
cd "$(dirname "$0")"
PYX="${1:-python3}"
PYN="${2:-$PYX}"
R=$(date +%Y%m%d-%H%M%S); OUT="../../out/campaign1-$R"; mkdir -p "$OUT"
for f in cpAB cpC cpDEF cpE cpG; do
  echo "--- $f  (exact)"
  "$PYX" -u "$f.py" > "$OUT/$f.log" 2>&1
  grep -E "\[(PASS|FAIL)\]" "$OUT/$f.log" | sed 's/^/  /'
done
if "$PYN" -c "import numpy, scipy" 2>/dev/null; then
  echo "--- cpC3 (numeric)"
  "$PYN" -u cpC3.py > "$OUT/cpC3.log" 2>&1
  grep -E "\[(PASS|FAIL)\]" "$OUT/cpC3.log" | sed 's/^/  /'
else
  echo "--- cpC3 SKIPPED: no numpy/scipy in the interpreter given as \$2"
fi
echo
echo "PASS: $(grep -h '\[PASS\]' $OUT/*.log | wc -l)   FAIL: $(grep -h '\[FAIL\]' $OUT/*.log | wc -l)"
