# Workstream B — Sequence Audit

**Status:** `IN_PROGRESS`

## Checks performed
- Extracted sequences from `results/solve/wp57_af_jobs/candidates.fasta`.
- Computed lengths and SHA256-16 checksums (see `01_candidate_inventory.md`).

## Findings
| Finding | Detail | Risk | Action |
|---|---|---|---|
| C6 and C7 identical sequences | same SHA256-16 `d7df4a285a9c4858`, len 61 | Label confusion if structures/conformations differ | Treat as different structural contexts, not different sequences; verify before ordering |
| C9 differs from C6/C7 by intended edits | T164K/Q205K in 7TRE 160-220 frame | Mutation effects unvalidated | Requires expression/QC/binding test |
| C5 has terminal cysteines for cyclization hypothesis | len 21, `CDWEEKEFGGGGGFSLLPTEC` | Disulfide chemistry unvalidated in OpenMM Amber params | Do not claim cyclic candidate until QC confirms |
| NATIVE_TEL/SCRAMBLE are controls | controls present | Control validity must be assay-specific | Predeclare control acceptance criteria |

## Not done
- No deep homology/off-target/aggregation-propensity computational screen in this pass.
- No synthesis feasibility/vendor QC review.
