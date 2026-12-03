# 10 — Reproducibility

**Status:** `NOT_TESTED`  
**Date:** 2026-11-26

## Summary

No experimental reproducibility package exists because no experiments have been executed. This document defines the minimum reproducibility standard before any claim is promoted.

## Checklist

| Item | Requirement | Status |
|---|---|---|
| Preregistration | Protocol, hypotheses, decision criteria, primary endpoints, exclusion rules signed/dated before confirmatory runs | `NOT_TESTED` |
| Candidate identity freeze | Exact sequences, modifications, structures, lot IDs, QC reports | `NOT_TESTED` |
| Raw data preservation | Raw instrument files, plate maps, metadata, analysis inputs preserved read-only | `NOT_TESTED` |
| Analysis code | Versioned scripts/notebooks; environment/versions recorded; deterministic where possible | `IN_PROGRESS` (computational scripts exist; no experimental analysis pipeline) |
| Blinding | Confirmatory assays blinded where feasible; unblinding log preserved | `NOT_TESTED` |
| Independent replication | Separate run/day/lot/operator/lab as appropriate | `NOT_TESTED` |
| Negative results | Report all failed candidates/runs; no selective reporting | `NOT_TESTED` |
| Decision log | Record deviations, exclusions, invalid runs, and rationale | `NOT_TESTED` |
| Data deposition | Public deposition or controlled access plan with metadata | `NOT_TESTED` |

## Computational reproducibility (current)

| Item | Status | Artifact |
|---|---|---|
| WP55 design script | Present | `scripts/solve/wp55_solve_designs.py` |
| WP57 ordering quick script | Present (toy/non-quotable) | `scripts/solve/wp57_ordering_quick.py` |
| WP60 short MD script | Present | `results/solve/wp60_fix_partials/run_short_md.py` |
| Environment | Recreated ad hoc in `/home/user/.venv-t` during session; not pinned in repo manifest here | `NOT_TESTED` as pinned reproducible env |
| Random seeds / full provenance | Partial; MD scripts use velocities from temperature, not fixed seed | `IN_PROGRESS` / improve |

## Required before confirmatory experiments

- Freeze and version the experimental protocol package.
- Create a run manifest template (date, operator, lot, instrument, settings, raw file paths, deviations).
- Define data repository and access policy.
- Establish independent replication plan.
