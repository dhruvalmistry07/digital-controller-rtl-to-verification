#!/usr/bin/env bash
# Rebuild every generated file from the untouched original input.
# Usage: bash run_all.sh   (needs Python 3.8 or newer, no extra packages)
set -euo pipefail
cd "$(dirname "$0")"

echo "== 1/3  Build working truth table"
python3 src/build_truth_table.py

echo "== 2/3  Run validation cases"
python3 src/run_validation.py

echo "== 3/3  Regenerate README graphics"
python3 src/make_assets.py

echo "Done."
