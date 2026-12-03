# 05 — Control Validation

**Status:** `NOT_TESTED` (template/checklist; no experimental runs)  
**Date:** 2026-11-26

## Purpose

Define the control system required before any candidate claim is interpretable. G1 control validation is the first experimental quality gate.

## Required controls

| Control | Role | Expected behavior (predeclare exact criterion before run) | Status |
|---|---|---|---|
| **NATIVE_TEL** | Positive binding/control peptide | Detectable specific signal/binding in same assay; criterion TBD by assay owners | `NOT_TESTED` |
| **SCRAMBLE** | Negative/specificity control | No specific binding/inhibition above predeclared threshold | `NOT_TESTED` |
| **Vehicle/buffer** | Baseline/background | Within predeclared background range | `NOT_TESTED` |
| **K78E / R132E specificity mutant** (assay-dependent) | Epitope/specificity control | Candidate binding/function changes as predicted if TEL-patch specific | `NOT_TESTED` |
| **Assay positive control** (assay-specific) | Run validity | Known positive behaves within historical/predeclared bounds | `NOT_TESTED` |
| **Assay negative/toxicity control** | Artifact detection | No nonspecific inhibition/aggregation signal | `NOT_TESTED` |

## Run validity rules

1. A run is **INVALID** if positive control fails predeclared criterion.
2. A run is **INVALID** if negative/scramble/vehicle shows unexplained specific signal.
3. Invalid runs are recorded and excluded from candidate efficacy interpretation; they may be used for assay troubleshooting.
4. Controls must be on the same plate/run/batch context where feasible; deviations documented.

## Pre-run checklist

- [ ] Positive/negative control identities and lots documented
- [ ] Acceptance criteria predeclared and signed/dated
- [ ] Concentration ranges and plate layout fixed
- [ ] Data capture/raw file paths defined
- [ ] Blinding plan defined (if confirmatory)
- [ ] Exclusion criteria defined before observing outcomes

## Current blockers

- No physical control materials produced/QC'd in this repo.
- No assay owner/lab SOP selected.
- No predeclared numeric acceptance thresholds.
