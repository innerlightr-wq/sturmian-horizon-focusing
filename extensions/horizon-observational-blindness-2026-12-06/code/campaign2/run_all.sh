#!/bin/sh
# Campaign II suite.  Standard library only.  Run from anywhere.  About ten minutes.
set -e
cd "$(dirname "$0")"
PY="${1:-python3}"
R=$(date +%Y%m%d-%H%M%S); OUT="../../out/campaign2-$R"; mkdir -p "$OUT"
for f in cpA cpB cpC cpDE cpFG; do
  echo "--- $f"
  "$PY" -u "$f.py" > "$OUT/$f.log" 2>&1
  grep -E "\[(PASS|FAIL)\]" "$OUT/$f.log" | sed 's/^/  /'
done
echo
echo "PASS: $(grep -h '\[PASS\]' $OUT/*.log | wc -l)   FAIL: $(grep -h '\[FAIL\]' $OUT/*.log | wc -l)"
