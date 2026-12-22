#!/bin/bash
# Reference solution for the PRS-2609 September partner redemption settlement at Larkspur Rewards.
# solve.py (beside this file) works the run end to end; the expected figures and the stage timeline are in TRUTH.md.
set -euo pipefail
exec python3 "$(dirname "$0")/solve.py"
