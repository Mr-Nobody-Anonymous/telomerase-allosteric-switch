# Dual Workstream Execution

**Branch:** `arena/f88d046f-telomerase-allosteric-switch`  
**Baseline commit:** `86e21f7` (this package added on top)  
**Date:** 2026-11-26  
**Operating boundary:** computational only — no wet-lab evidence generated.

## Workstreams (independently managed)

| Workstream | Question | Computational status | Experimental status |
|---|---|---|---|
| **A — TPP1–TERT affinity/processivity mechanism** | Does TPP1 influence telomerase primarily through affinity, primer retention, repeat-addition processivity, or a combination? | Baseline reproduced/audited (partial) | `NOT_TESTED` / blocked by raw data & lab |
| **B — C6/C9/C1 peptide-scaffold validation** | Which candidate, if any, has strongest defensible computational case for physical validation? | Baseline inventoried/audited | `NOT_TESTED` / blocked by synthesis & lab |

**Rule:** No evidence is borrowed across workstreams. Computational support != experimental validation.

## Contents

- `EXECUTION_STATUS.md` — current status and blockers
- `workstream_A/` — hypothesis, data inventory, competing models, uncertainty, experimental requirements, final report
- `workstream_B/` — hypothesis, candidate inventory, structure/model audit, comparison, uncertainty, experimental requirements, final report
- `shared/` — claim ledger, data provenance, reproducibility, external dependencies
