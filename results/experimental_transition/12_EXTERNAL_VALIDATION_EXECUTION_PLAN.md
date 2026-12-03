# 12 — External Validation Execution Plan

**Status:** `IN_PROGRESS` (planning/execution handoff; no experimental evidence)  
**Date:** 2026-11-26  
**Branch:** `arena/f88d046f-telomerase-allosteric-switch`  
**Baseline commits:** `86e21f759ef9485aadc1706264f6b80543e72f9f` (transition package), `7c2a246` (dual-workstream baseline), `56d653f` (A baseline artifact fix), current HEAD at time of execution.

## 1. Purpose and boundary

This document freezes the computational baseline and defines the external validation program required to close remaining gaps. It is an execution handoff, **not** evidence of binding, function, mechanism, or therapeutic effect.

**Hard boundary:** computational predictions/models/MD/AF jobs are screening inputs only. No claim may be promoted to `SUPPORTED (experimental)` without measured experimental evidence meeting predeclared criteria.

## 2. Frozen computational baseline

| Item | Reference | Freeze rule |
|---|---|---|
| Current branch/HEAD | `arena/f88d046f-telomerase-allosteric-switch` @ current HEAD | Record commit hash in every external run/report |
| Workstream separation | `00_CURRENT_SCIENTIFIC_HYPOTHESIS.md` | Do not mix Workstream A and B evidence |
| Candidate inventory | `02_CANDIDATE_INVENTORY.md`, `results/dual_workstream_execution/workstream_B/01_candidate_inventory.md` | No sequence change without new version ID + checksum + justification |
| AF-Multimer job package | `results/solve/wp57_af_jobs/candidates.fasta`, `af_multimer_jobs.json`, `README.md` | Frozen input; any change creates new package version |
| Evidence requirements | `03_EVIDENCE_REQUIREMENTS.md` | Do not weaken gates post hoc |
| Decision matrix | `04_EXPERIMENTAL_DECISION_MATRIX.md` | Pre-register before confirmatory runs |
| Claim ledger | `results/dual_workstream_execution/shared/CLAIM_LEDGER.md` | Every claim traceable to evidence |

## 3. Frozen candidate inventory (Workstream B)

| Candidate | Role | Sequence/checksum ref | Current status | Allowed next action |
|---|---|---|---|---|
| C6_TPP1_mini_7TRE_160_220 | Priority 1 | `.../01_candidate_inventory.md` SHA256-16 `d7df4a285a9c4858` | `NOT_TESTED` | External AF screen; material feasibility/QC planning |
| C9_bound_edited_7TRE160-220_T164K_Q205K | Priority 1 | SHA256-16 `be7d5bc2167caab8` | `NOT_TESTED` | External AF screen; material feasibility/QC planning |
| C1_graft_GGGGG | Comparison | SHA256-16 `9b33f90209be3bf8` | `NOT_TESTED` | Optional small-panel comparison after G1/material plan |
| NATIVE_TEL | Positive control | SHA256-16 `34fd461356f4e282` | `NOT_TESTED` | Required control; assay-specific validation |
| SCRAMBLE | Negative control | SHA256-16 `7034e8dab6617746` | `NOT_TESTED` | Required control; assay-specific validation |
| C5_cyc_disulfide_GGGGG | Hold | SHA256-16 `cb05a5f48d1252d5` | `CHEMISTRY_UNVALIDATED` | No cyclic claim; validate chemistry/QC first |
| C8_TPP1_mini_edited | Deprioritized | SHA256-16 `86caa12f402de881` | `DISFAVORED` | Do not prioritize over C9 |

**Inventory controls:** resolve C6/C7 identical-sequence/different-context labeling before any synthesis order. Record lot, vendor/lab, QC, date, preparer, and storage for any physical material.

## 4. External AF-Multimer / structure screening

**Input:** `results/solve/wp57_af_jobs/` (frozen).  
**Purpose:** computational prioritization/risk reduction only.  
**Not proof of:** folding in solution, binding, specificity, function, mechanism.

| Evaluation criterion | Record | Interpretation rule |
|---|---|---|
| Prediction confidence | pLDDT/ipTM/pTM/model confidence | Low confidence = risk flag, not disproof |
| Interface consistency | interface residues, PAE, cross-seed/model consistency | Inconsistent interfaces reduce priority |
| Structural plausibility | clashes, chain breaks, geometry, target compatibility | Implausible models deprioritized |
| Reproducibility | multiple seeds/models/runs | Single lucky prediction is insufficient |
| Control behavior | NATIVE_TEL vs SCRAMBLE/negative where applicable | Controls must behave plausibly; do not overinterpret |

**Deliverable:** versioned report with raw outputs, seeds, software versions, parameters, and claim status `COMPUTATIONAL_SCREEN_ONLY`.

## 5. Material quality acceptance criteria (predeclare before testing)

| Criterion | Minimum evidence | No-go |
|---|---|---|
| Identity | MS/intact mass matches expected; sequence/modification confirmed | Identity mismatch |
| Purity | Predeclared HPLC/UPLC threshold; chromatograms archived | Below threshold / unexplained impurities |
| Aggregation/solubility | SEC/DLS/profile acceptable; assay-buffer compatible | Aggregation/nonspecific behavior |
| Folding/stability (as applicable) | CD/thermal melt/appropriate method for construct class | Misfolded/unstable under assay conditions |
| Concentration | Documented quantitation method | Unknown/inaccurate concentration |
| Reproducibility | Lot/prep metadata; independent prep for confirmatory claims | Single untracked lot |

No binding/function claim is interpretable without passing material QC for the exact lot used.

## 6. Experimental evidence gates

| Gate | Question | Minimum evidence | Status |
|---|---|---|---|
| G0 | Active hypothesis/workstream selected? | Documented decision; no evidence mixing | `IN_PROGRESS` |
| G1 | Controls/assay valid? | NATIVE_TEL/SCRAMBLE/vehicle/specificity controls pass predeclared criteria in same run context | `NOT_TESTED` |
| M1/P6/G4 | Material suitable? | Identity/purity/aggregation/stability QC pass | `NOT_TESTED` |
| M2/P12 | Specific binding? | Quantitative primary assay + controls + specificity + orthogonal/replication | `NOT_TESTED` |
| M3/P11 | Functional effect? | Predeclared TRAP/direct extension effect with valid controls and selectivity | `NOT_TESTED` |
| M4/P13/G2 | Mechanism supported? | A1/A2 + corrected two-chase +/- DNA trap, independent stalled-population readout, alternatives excluded | `NOT_TESTED` |
| G5 | Reproducible? | Prereg, raw data, blinding, independent replication, deposition | `NOT_TESTED` |
| M5/P15 | Therapeutic relevance? | Cellular selectivity/toxicity, in vivo efficacy/safety, clinical as applicable | `NOT_TESTED` |

## 7. Preregistered success/failure criteria (template)

Finalize and sign/date before confirmatory runs:

- **Primary endpoint(s):** assay, metric, threshold, direction, CI/statistical plan.
- **Controls:** positive/negative/specificity acceptance criteria; run invalidation rules.
- **Binding success:** quantitative dose-response + valid controls + specificity + orthogonal/replication.
- **Function success:** predeclared effect size; basal activity/selectivity preserved; valid controls.
- **Mechanism success:** predeclared A1/A2/two-chase outcomes distinguish competing hypotheses; independent readout present.
- **Failure/refutation:** predeclared negative/contradictory outcomes recorded as `REFUTED` or `NOT_SUPPORTED`, not discarded.
- **Exclusions:** defined before observing candidate outcomes; all exclusions logged.

## 8. Required raw-data formats / records

| Record | Required contents |
|---|---|
| Material QC | Lot ID, sequence/construct, vendor/lab, MS/HPLC/SEC/DLS files, concentration, storage, dates |
| Assay raw data | Instrument raw files, plate maps, conditions, timestamps, operator, software versions |
| Analysis | Scripts/notebooks, environment, parameters, input/output hashes, decision log |
| Controls | Same-run control results, acceptance/pass-fail, invalidation notes |
| Replication | Independent lot/run/date/operator/lab metadata |
| Deviations | Protocol deviations, exclusions, adverse events/assay failures |

## 9. Explicit no-go conditions

Stop/deprioritize/escalate as follows:

- **No-go (claim):** any claim of experimental binding/function/mechanism/therapeutic effect without required evidence.
- **No-go (run):** G1 controls fail; data uninterpretable.
- **No-go (candidate):** cannot be made/QC’d; no specific binding at predeclared max concentration; nonspecific/artifact signal; no functional effect after valid binding; mechanism refuted.
- **No-go (program):** evidence mixing across workstreams; post hoc gate weakening; selective reporting of positive runs.
- **No-go (therapeutic):** any “drug/cure/treats aging/treats cancer” claim before supported preclinical/clinical evidence.

## 10. Unresolved claims register

| Claim | Status | Owner | Next action |
|---|---|---|---|
| C6/C9/C1 bind telomerase/TEN | `NOT_TESTED` | Experimental collaborator | Material QC + G1 + binding campaign |
| Any candidate changes telomerase function | `NOT_TESTED` | Experimental collaborator | Post-binding functional assay |
| H1-H4 mechanism resolved | `NOT_TESTED` | A/B mechanism team | Independent kinetic/chase/retention measurements |
| C5 validated cyclic candidate | `BLOCKED` | Chemistry/materials | Proper cyclization chemistry + QC |
| AF-Multimer screening informative | `NOT_TESTED` | External compute | Run frozen job package; record as screen only |
| Therapeutic relevance | `NOT_TESTED` | Preclinical/clinical team | Only after M1-M4 + G5 |

## 11. Immediate next milestone

**The first meaningful milestone is an independently reproducible experimental result:** either (a) a validated G1/material package with quantitative specific binding evidence for a prioritized candidate, or (b) a clean, predeclared negative/refutation that stops that candidate. No further computational redesign is the default until that milestone is attempted or explicitly blocked.
