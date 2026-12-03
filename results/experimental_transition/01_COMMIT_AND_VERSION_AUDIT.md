# 01 — Commit and Version Audit

**Status:** `IN_PROGRESS`  
**Date:** 2026-11-26

## Current workspace state

| Field | Value |
|---|---|
| Branch | `arena/f88d046f-telomerase-allosteric-switch` (active) |
| HEAD | `69f17c8` WP60: additional short MD probes (C1/C6/C9) with caveats |
| Parent | `8d2c482` WP55-WP60: partial-gap fixes, C9 bound-frame edit, AF jobs, MD probe |
| Base (grafted) | `b1eeb73` / branched from `b1eeb732c16033dddfa482a379484834bf11c858` on `main` |
| Repo root | `/home/user/telomerase-allosteric-switch` |

## Audit findings

### 1. Version/status reconciliation required

- The session memory referenced intermediate commits (`dab0bb1`, `dee730e`, `5cfcfc2`, `df66bda`) from a prior session context; in the current checkout these appear consolidated into `8d2c482`/`69f17c8` on top of grafted `b1eeb73`. **Action:** treat git history in this checkout as authoritative; do not cite intermediate hashes absent from `git log`.
- `results/solve/CLOSURE.md`, `STATUS_LEDGER.md`, `MASTER_RECORD.md`, `OPEN_GAPS.md` contain historical/program-wide ledger text with generated/manual sections. **Action:** before experimental spend, produce a single dated "active candidate/hypothesis inventory" (this directory) and mark older ledger claims by status.

### 2. Two workstreams present

- **Workstream A:** TPP1–TERT affinity/processivity mechanism (README, WP22-WP54, retractions, M5 refuted, no mechanism experimentally demonstrated).
- **Workstream B:** C6/C9/C1 peptide-scaffold candidate design/AF-job/MD/simulation track (WP55-WP60). Computational only.

**Risk:** combining evidence across workstreams would create false confidence. **Control:** separate evidence files and decision matrices (this directory).

### 3. Data/external assets present

- `data/external/tesmer2023/` — Fig 3B/3C/3E CSVs, manifest, README (potentially relevant to Workstream A audit).
- `data/benchmarks/rap_independent_benchmark.csv`, `spr_independent_benchmark.csv`.
- Raw structures: `7TRE/7TRD/7TRC/7TRF/2I46` CIFs + validation files.
- Ligand/complex PDBs including `telin1_repaired.pdb/sdf`.

**Action:** audit `data/external/tesmer2023/` for per-band densitometry availability before new experiments (README states this may be the next useful step).

### 4. Generated vs hand-maintained artifacts

- Some solve ledgers are generated (`STATUS_LEDGER.md`, `NEXT_STEPS.md` header indicates generated). WP55-WP60 files were manually written in this session. **Action:** do not hand-edit generated ledgers without rerunning their generators; add experimental-transition docs as manually maintained, dated, claim-statused.

## Required reconciliation actions

| Action | Owner | Status |
|---|---|---|
| Confirm active hypothesis/workstream for next spend | PI/lead | `NOT_TESTED` |
| Audit `data/external/tesmer2023/` for usable per-band densitometry | Computational/data | `NOT_TESTED` |
| Freeze candidate inventory (C6/C9/C1 + controls) with checksums/IDs | Computational | `IN_PROGRESS` (see 02) |
| Create claim-statused evidence matrix | Project | `IN_PROGRESS` (this directory) |
| Pre-register decision criteria before any assay | PI/experimental lead | `NOT_TESTED` |
