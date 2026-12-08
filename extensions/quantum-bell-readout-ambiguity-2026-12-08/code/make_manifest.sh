#!/usr/bin/env bash
# Generate MANIFEST.sha256 AFTER the final build, so it covers the shipped PDF.
# MANIFEST.sha256 cannot list itself (a file cannot contain its own digest), and the
# .venv symlink is excluded because it points outside the package.
set -u
cd "$(dirname "$0")/.." || exit 1
find . -type f \
  ! -name 'MANIFEST.sha256' \
  ! -path './.venv/*' \
  ! -path './out/pass*/.*' \
  ! -name '*.aux' ! -name '*.log.bak' ! -name '*.out' ! -name '*.toc' \
  ! -name '*.pyc' ! -path '*/__pycache__/*' \
  -print0 | sort -z | xargs -0 sha256sum > MANIFEST.sha256
echo "MANIFEST.sha256: $(grep -c . MANIFEST.sha256) files"
sha256sum -c MANIFEST.sha256 2>&1 | grep -v ': OK$' | sed 's/^/  MISMATCH: /'
echo "verify: $(sha256sum -c MANIFEST.sha256 2>/dev/null | grep -c ': OK$') OK"
