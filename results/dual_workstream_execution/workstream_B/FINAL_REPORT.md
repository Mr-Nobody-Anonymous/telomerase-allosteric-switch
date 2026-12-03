# Workstream B — Final Baseline Report

**Status:** `IN_PROGRESS` (computational baseline only)  
**Date:** 2026-11-26

## Decision
**No candidate experimentally validated.** Computational prioritization only: **C6, C9 prioritized; C1 inconclusive but cheap to test; C5 blocked by chemistry; C8 deprioritized.**

## Inventory
11 FASTA entries in `results/solve/wp57_af_jobs/candidates.fasta` with SHA256-16 checksums recorded in `01_candidate_inventory.md`. C6 and C7 have identical sequences (different structural contexts).

## Structural/model audit
- C9 fixes C8 apo epitope mismatch (0.346 Å vs 7TRE) but remains computational.
- C6/C9 10–20 ps implicit-solvent MD probes show 3.8–5.3 Å last CA RMSD (caveated, not stability proof).
- C1 30 ps MD drift 9.66 Å (caveated, ordering-risk signal).
- C5 cyclization chemistry unvalidated (Amber CYX templating failed; RDKit embed only).

## What cannot be concluded
No binding, no function, no mechanism, no therapeutic relevance. AF-Multimer/ESMFold not run here.

## Next steps
1. Run AF-Multimer/ColabFold externally on frozen job package.
2. Preregister G1/M1-M3 decision criteria.
3. Obtain material/QC quotes for C6/C9/C1/NATIVE_TEL/SCRAMBLE.
4. Do not synthesize large libraries; do not promote computational scores to experimental claims.
