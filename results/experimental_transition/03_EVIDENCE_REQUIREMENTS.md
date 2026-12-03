# 03 — Evidence Requirements

**Status:** `IN_PROGRESS` (requirements defined; no experimental evidence collected)  
**Date:** 2026-11-26

## Claim-status vocabulary

| Status | Meaning | Promotion rule |
|---|---|---|
| `NOT_TESTED` | No relevant evidence collected | Default for experimental claims |
| `IN_PROGRESS` | Experiment/data collection underway; not interpretable yet | Requires preregistered protocol and QC |
| `SUPPORTED` | Evidence meets predeclared criteria | Only with measured data, controls, replication as specified |
| `REFUTED` | Evidence meets predeclared refutation/failure criteria | Must be recorded, not hidden |

## Milestone 1 — Material validation (P6/G4 prerequisite)

| Requirement | Evidence needed | Status |
|---|---|---|
| Identity | MS (intact mass) matches expected sequence/modification; sequence confirmation where applicable | `NOT_TESTED` |
| Purity | HPLC/UPLC purity threshold predeclared; chromatograms archived | `NOT_TESTED` |
| Solubility/aggregation | DLS/SEC or equivalent; aggregation criteria predeclared | `NOT_TESTED` |
| Folding/stability (as applicable) | CD/thermal melt/NMR/HDX or appropriate method for candidate class | `NOT_TESTED` |
| Concentration accuracy | Quantitation method documented (A280/extinction, amino acid analysis, etc.) | `NOT_TESTED` |
| C5 cyclization | Verified disulfide/cyclic bond chemistry, mass shift, redox behavior | `NOT_TESTED` |

**Gate:** No binding/functional claim without passing material QC for the exact lot used.

## Milestone 2 — Binding (P12, G1)

| Requirement | Evidence needed | Status |
|---|---|---|
| Primary binding assay | Quantitative MST/SPR/BLI/ITC with dose-response; Kd/IC50/ΔG as applicable; fit quality and replicates reported | `NOT_TESTED` |
| Orthogonal binding assay | Independent method confirms binding for hits | `NOT_TESTED` |
| Positive control | NATIVE_TEL (or appropriate positive) shows expected signal in same run | `NOT_TESTED` |
| Negative control | SCRAMBLE/vehicle shows no specific binding per predeclared criterion | `NOT_TESTED` |
| Specificity | K78E/R132E (or predeclared specificity panel) alters binding as predicted; non-target binding assessed | `NOT_TESTED` |
| Replication | Independent material lot and/or independent run | `NOT_TESTED` |

**Gate:** Binding claim requires primary + control validity + specificity + at least orthogonal confirmation or independent replication.

## Milestone 3 — Functional activity (P11)

| Requirement | Evidence needed | Status |
|---|---|---|
| Functional assay | TRAP/direct primer extension +/- POT1-TPP1 as predeclared; effect size, CI, n | `NOT_TESTED` |
| Assay validity | Positive/negative controls behave as predeclared | `NOT_TESTED` |
| Selectivity of effect | Candidate reduces POT1-TPP1-stimulated processivity/activity by predeclared threshold without unacceptable basal inhibition | `NOT_TESTED` |
| Dose-response | Concentration dependence; toxicity/artifact checks | `NOT_TESTED` |
| Replication | Independent runs/lots | `NOT_TESTED` |

## Milestone 4 — Mechanism (P13, G2)

| Requirement | Evidence needed | Status |
|---|---|---|
| A1/A2 falsification | Predeclared predictions and outcomes; distinguishes competing hypotheses | `NOT_TESTED` |
| Two-chase +/- DNA trap | Corrected design with independent stalled-population readout | `NOT_TESTED` |
| Alternative explanations | Rules out assay artifact, aggregation, nonspecific inhibition, denaturation | `NOT_TESTED` |
| Independent measurement | Processivity distribution/densitometry not sole basis where identifiability is limited | `NOT_TESTED` |

## Milestone 5 — Therapeutic relevance (P15 long-tail)

| Requirement | Evidence needed | Status |
|---|---|---|
| Cellular target engagement | Demonstrated in relevant cells | `NOT_TESTED` |
| Cellular selectivity/toxicity | Therapeutic window, normal cell effects | `NOT_TESTED` |
| PK/PD/chemical stability | As relevant to modality | `NOT_TESTED` |
| In vivo efficacy | Appropriate model, controls, ethics, statistics | `NOT_TESTED` |
| Safety | Preclinical tox/safety pharmacology | `NOT_TESTED` |
| Clinical evidence | Regulated trials | `NOT_TESTED` |

**Rule:** No "drug", "cure", "treats aging", or "treats cancer" claim at any stage below supported preclinical/clinical evidence.
