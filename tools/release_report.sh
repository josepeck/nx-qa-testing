#!/usr/bin/env bash
set -euo pipefail
REL=${1:-Release_0.1.0}
REPORT="test-results/${REL}/report.md"
echo "## Summary for ${REL}"
grep -E '^- \[[ x\]]' "$REPORT" | sed 's/^/- /'
