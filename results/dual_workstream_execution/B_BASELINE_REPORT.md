# B Baseline Report — Workstream B (C6/C9/C1 peptide-scaffold)

**Date:** 2026-11-26 | **Commit:** `86e21f7` | **Status:** `IN_PROGRESS / BLOCKED_LAB + BLOCKED_EXTERNAL_COMPUTE`

## Actual baseline results
- Frozen candidate inventory from `results/solve/wp57_af_jobs/candidates.fasta` (11 entries, SHA256-16 checksums in `workstream_B/01_candidate_inventory.md`).
- C6==C7 sequence identical by checksum; different structural contexts — handle explicitly.
- C9 bound-frame edit fixes C8 apo mismatch (0.346 Å epitope RMSD vs 7TRE); **geometry only, not binding evidence**.
- Short MD (implicit solvent, caveated): C1 30 ps last 9.66 Å; C9 20 ps last 4.67 Å; C6 10 ps last 5.27 Å. 30 ps C6/C9 runs timed out before end-write.
- C5 cyclization chemistry **unvalidated** (Amber CYX templating failed; RDKit embed only).

## Decision
No candidate experimentally validated. Computational prioritization: **C6,C9 prioritized; C1 inconclusive; C5 blocked by chemistry; C8 deprioritized**. Controls: NATIVE_TEL, SCRAMBLE.

## Detailed artifacts
- `workstream_B/00_hypothesis.md` through `07_experimental_requirements.md`, `FINAL_REPORT.md`
- `results/solve/wp57_af_jobs/` (AF-Multimer job package, not run)
