# Workstream B — Structure Audit

**Status:** `IN_PROGRESS`

| Candidate | Model artifact | Structural basis | Key audit note | Status |
|---|---|---|---|---|
| C6 | `results/solve/wp55_models/C6_TPP1_mini_7TRE_160_220_min.pdb` | Bound-frame 7TRE 160-220 fragment | Geometry preserved to bound frame; fragment only; not a validated binder | `COMPUTATIONALLY_PRIORITIZED` (geometry) |
| C9 | `results/solve/wp60_fix_partials/C9_bound_edited_min.pdb` | 7TRE 160-220 T164K/Q205K, minimized | Fixes C8 apo mismatch (0.346 Å vs 7TRE); 2.4 Å clearance, 1 clash <2.5 Å; no experimental structure | `COMPUTATIONALLY_PRIORITIZED` (geometry) |
| C1 | `results/solve/wp55_models/C1_graft_GGGGG_min.pdb` | Grafted peptide model | 30 ps MD drift 9.66 Å last (implicit solvent) — ordering/holding risk | `COMPUTATIONALLY_INCONCLUSIVE` |
| C5 | `results/solve/wp60_fix_partials/C5_cyclic_rdkit.pdb` | RDKit S-S embed; Amber CYX templating failed | Chemistry unvalidated; not a reliable structural model | `BLOCKED_BY_MISSING_DATA` (chemistry) |
| C8 | `results/solve/wp55_models/C8_TPP1_mini_edited_min.pdb` | Apo-frame edited | Apo epitope mismatch 2.574 Å vs 7TRE; superseded by C9 | `COMPUTATIONALLY_DISFAVORED` |

## Audit limits
- No experimental structures for candidates.
- No AF-Multimer/ESMFold predictions run.
- Minimization/short MD are screening signals only.
