#!/bin/bash
# Reference solution for the Brannock Ground Services SC-2610 October airline SLA delay-credit run.
# solve.py (beside this file) works the run end to end; the expected figures and the stage timeline are in TRUTH.md.
set -euo pipefail
exec python3 "$(dirname "$0")/solve.py"
