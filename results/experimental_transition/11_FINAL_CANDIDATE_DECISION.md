# 11 — Final Candidate Decision

**Status:** `NOT_TESTED` (no candidates eligible for advancement)  
**Date:** 2026-11-26

## Decision

**No candidate is advanced.** All Workstream B candidates remain `HOLD - NOT_TESTED` pending material QC, G1 control validation, binding, function, and mechanism evidence.

## Candidate decisions

| Candidate | Decision | Confidence | Why | Next required evidence |
|---|---|---|---|---|
| **C6_TPP1_mini_7TRE_160-220** | `HOLD` | Low (computational only) | Best bound-frame geometry; no material/binding/function data | Material QC, G1, quantitative binding + specificity + orthogonal |
| **C9_bound_edited** | `HOLD` | Low (computational only) | Fixes C8 apo mismatch; in AF job package; no material/binding/function data | Material QC, G1, quantitative binding + specificity + orthogonal |
| **C1_graft_GGGGG** | `HOLD` | Low (computational only) | Simple graft, easy to make; 30 ps MD shows large drift | Material QC, G1, binding; interpret with ordering-cost caution |
| **C5_cyc_disulfide_GGGGG** | `HOLD - CHEMISTRY UNVALIDATED` | Very low | Cyclization chemistry not validated (Amber CYX templating failed) | Proper cyclic chemistry/QC before any test |
| **C8_TPP1_mini_edited** | `DEPRIORITIZED` | Low | Apo-frame epitope mismatch vs 7TRE (2.574 Å); superseded by C9 | Only revisit if bound-frame rationale changes |

## Portfolio decision

| Question | Decision | Status |
|---|---|---|
| Any candidate ready for synthesis-only pilot? | Possibly C6/C9/C1/NATIVE_TEL/SCRAMBLE after hypothesis reconciliation and prereg | `NOT_TESTED` |
| Any candidate ready for binding claims? | No | `NOT_TESTED` |
| Any candidate ready for functional/mechanism claims? | No | `NOT_TESTED` |
| Any candidate ready for therapeutic/preclinical claims? | No | `NOT_TESTED` |
| Any cure claim supported? | **No** | `REFUTED` as unsupported claim |

## Kill/advance criteria for next review

Advance a candidate only if all are true:
1. Exact lot passes material QC.
2. G1 controls pass in the same assay context.
3. Primary quantitative binding is positive with predeclared threshold.
4. Specificity/negative controls behave as predeclared.
5. Orthogonal assay or independent replication confirms.
6. Raw data and decision log archived.

Kill/deprioritize a candidate if any are true:
- Cannot be made/QC'd reproducibly.
- No binding at predeclared max concentration with valid controls.
- Nonspecific binding/inhibition/artifact explains signal.
- Functional effect absent or nonspecific after valid binding.
- Mechanism test refutes proposed explanation.

## Final note

The correct objective remains: **first establish a reproducible, specific molecular interaction; then establish biological function; then establish therapeutic potential.** This repository currently provides computational hypotheses and protocols, not experimental evidence.
