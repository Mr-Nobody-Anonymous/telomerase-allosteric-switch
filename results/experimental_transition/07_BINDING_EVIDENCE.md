# 07 — Binding Evidence

**Status:** `NOT_TESTED`  
**Date:** 2026-11-26

## Summary

No binding evidence exists. No Kd, IC50, ΔG, SPR sensorgram, MST trace, BLI response, or ITC thermogram has been collected for C6, C9, C1, C5, or controls.

## Evidence table

| Candidate | Primary assay | Result | Orthogonal assay | Result | Controls valid | Specificity (K78E/R132E) | Replication | Status |
|---|---|---|---|---|---|---|---|---|
| C6_TPP1_mini | - | - | - | - | - | - | - | `NOT_TESTED` |
| C9_bound_edited | - | - | - | - | - | - | - | `NOT_TESTED` |
| C1_graft_GGGGG | - | - | - | - | - | - | - | `NOT_TESTED` |
| C5_cyc_disulfide | - | - | - | - | - | - | - | `NOT_TESTED` |
| NATIVE_TEL | - | - | - | - | - | - | - | `NOT_TESTED` |
| SCRAMBLE | - | - | - | - | - | - | - | `NOT_TESTED` |

## Minimum evidence to claim "binding supported"

1. Predeclared primary quantitative assay with dose-response and fit quality.
2. Positive control (NATIVE_TEL or assay-appropriate) passes in same run.
3. Negative/scramble/vehicle behaves as predeclared.
4. Specificity panel shows predicted sensitivity (e.g., K78E/R132E) or an alternative predeclared specificity test passes.
5. Orthogonal assay or independent replicate confirms.
6. Exact lot/QC records linked.

## Computational signals (not binding evidence)

- C9 epitope RMSD 0.346 Å vs 7TRE; clearance 2.4 Å; 1 clash <2.5 Å — **geometry only**.
- C6 bound-frame epitope RMSD 0.0 Å to bound frame — **geometry only**.
- Short MD probes (10-30 ps implicit solvent) — **stability probe only, not binding/affinity**.
- AF-Multimer job package prepared (`results/solve/wp57_af_jobs/`) — **not run**.

## Next action

Execute G1 control validation and material QC before any candidate binding campaign.
