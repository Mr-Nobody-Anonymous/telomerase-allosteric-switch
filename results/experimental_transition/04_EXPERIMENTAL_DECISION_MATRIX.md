# 04 — Experimental Decision Matrix

**Status:** `IN_PROGRESS` (predeclared template; not signed/preregistered)  
**Date:** 2026-11-26

## Global rules

- Pre-register decision criteria before observing candidate outcomes.
- Separate exploratory from confirmatory analyses.
- A failed positive control invalidates the run; do not interpret candidate data from an invalid run.
- Report all candidates, all runs, all exclusions, and all negative results.
- No claim promotion without measured evidence meeting `03_EVIDENCE_REQUIREMENTS.md`.

## Milestone gates

### G0 — Hypothesis/workstream reconciliation

| Outcome | Decision |
|---|---|
| Active workstream selected and documented | Proceed to G1 |
| Workstreams conflated or hypothesis ambiguous | **STOP**; reconcile before spend |

### G1 — Control validation (first experimental quality gate)

| Outcome | Interpretation | Next move |
|---|---|---|
| Positive control signal meets predeclared criterion; negative control clean | Assay interpretable | Proceed to material/binding |
| Positive control fails | Assay invalid | **STOP**; troubleshoot assay, not candidates |
| Negative control shows nonspecific signal | Assay invalid/specificity poor | **STOP**; redesign controls/assay |

### M1 — Material validation (P6/G4)

| Outcome | Interpretation | Next move |
|---|---|---|
| Identity, purity, solubility/aggregation pass; folding/stability acceptable for class | Material suitable for testing | Proceed to P12 binding |
| Identity/purity fail | Material not the intended candidate | **DISCARD LOT**; re-make/QC; do not test |
| Aggregation/nonspecific behavior | High artifact risk | **HOLD**; reformulate/characterize before binding |
| C5 cyclization unverified | C5 not a valid cyclic test article | **EXCLUDE C5** from cyclic claims |

### M2 — Binding (P12)

| Outcome | Interpretation | Next move |
|---|---|---|
| Quantitative binding, controls valid, specificity panel behaves as predicted, orthogonal/replicated | Specific binding supported | Proceed to P11 function |
| Binding detected but K78E/R132E does not affect it as predicted | Likely off-target/nonspecific binding | **DO NOT ADVANCE** as TEL-patch binder; investigate |
| No detectable binding at predeclared max concentration | No binding evidence | **STOP for that candidate**; record negative result |
| Binding but assay artifacts suspected | Uninterpretable | Repeat with orthogonal method and artifact controls |

### M3 — Function (P11)

| Outcome | Interpretation | Next move |
|---|---|---|
| Dose-dependent functional effect, controls valid, basal activity preserved per criterion | Functional hit | Proceed to P13 mechanism |
| Function changes without binding evidence | Artifact or wrong mechanism | **HOLD**; reassess assay/target engagement |
| Binding but no functional effect | Binder, not functional modulator | Record; may still inform SAR but not advance as inhibitor |
| Nonspecific inhibition/basal toxicity | Not a selective functional hit | **STOP for that candidate** |

### M4 — Mechanism (P13, G2)

| Outcome | Interpretation | Next move |
|---|---|---|
| A1/A2/two-chase outcomes match one predeclared mechanism and exclude alternatives per criteria | Mechanism supported | Proceed to reproducibility/cellular relevance |
| Outcomes contradict proposed mechanism | Mechanism refuted | **RECORD REFUTATION**; do not rescue by post hoc reinterpretation |
| Outcomes ambiguous / predicted by multiple hypotheses | Experiment non-identifying | **REDESIGN** measurement; add independent readout |
| Control/identifiability failure | Uninterpretable | **INVALID RUN**; fix design |

### M5 — Therapeutic relevance (P15)

| Outcome | Interpretation | Next move |
|---|---|---|
| Selective cellular target engagement + acceptable window in relevant models | Preclinical lead hypothesis supported | Formal preclinical program |
| Cellular toxicity/nonselectivity | Not therapeutically viable as-is | **STOP/REDESIGN** |
| No in vivo efficacy or unacceptable safety | Not a therapeutic candidate | **STOP**; report negative |

## Candidate-level decision summary

| Candidate | Current decision | Rationale |
|---|---|---|
| C6 | `HOLD - NOT_TESTED` | Best bound-frame geometry; no material/binding data |
| C9 | `HOLD - NOT_TESTED` | Fixes C8 apo mismatch computationally; no material/binding data |
| C1 | `HOLD - NOT_TESTED` | Simple graft; MD drift red flag; no material/binding data |
| C5 | `HOLD - CHEMISTRY UNVALIDATED` | Cyclization not validated; exclude from cyclic claims |
| C8 | `DEPRIORITIZED` | Apo-frame epitope mismatch; superseded by C9 |
