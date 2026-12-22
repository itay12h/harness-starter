#!/usr/bin/env bash
# The gate. The Stop hook runs this; Claude can't finish while it fails.
set -e
cd "$(dirname "$0")/.."
if ! python3 -c "import pytest" 2>/dev/null; then
  echo "pytest is not installed, skipping tests (pip install pytest to turn the gate on)"
  exit 0
fi
python3 -m pytest -q tests
