#!/usr/bin/env bash
# EXTERNAL COMPUTE ONLY - NOT RUN IN SANDBOX
# Requires ColabFold/AlphaFold-Multimer GPU environment.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
JOBS="$ROOT/results/solve/wp57_af_jobs"
OUT="$ROOT/results/solve/wp61_simulated_closure/af_scripts/colabfold_outputs"
mkdir -p "$OUT"
echo "This script is a template for external execution. Do not treat outputs as binding evidence."
# Example (adjust for your ColabFold install):
# colabfold_batch --num-recycle 3 --num-models 5 "$JOBS/candidates.fasta" "$OUT"
# For multimer complexes, prepare paired FASTAs per af_multimer_jobs.json.
