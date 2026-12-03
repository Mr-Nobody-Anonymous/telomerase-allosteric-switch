# WP61 — Simulated Closure Package (DESIGN/CODE/SIMULATION ONLY)

> **WARNING: ALL DATA IN `simulated_data/` IS SYNTHETIC.**  
> This package contains code, protocols, and **simulated example outputs** to exercise the analysis/decision pipeline.  
> It does **NOT** constitute experimental evidence. No synthesis, no binding, no functional assay, no mechanism experiment, no in vivo, no clinical data was produced.  
> Any file with `"simulated": true` or in `simulated_data/` must never be cited as experimental support.

## Purpose
Design and code the full validation pipeline so external labs/compute can run it, and simulate synthetic runs to verify analysis/decision logic.

## Contents
- `af_scripts/` — external ColabFold/AF-Multimer run commands (not executed here).
- `protocols/` — machine-readable assay/protocol templates.
- `analysis/` — analysis scripts for binding, function, mechanism, and gate evaluation.
- `simulated_data/` — **SYNTHETIC** example datasets for pipeline dry-run only.
- `WP61_REPORT.md` — summary and boundaries.

## Boundary
Passing a simulated gate means the **code/decision logic** worked on synthetic data. It does **not** mean the scientific hypothesis is solved.
