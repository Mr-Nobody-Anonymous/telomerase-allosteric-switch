# Shared External Dependencies

**Date:** 2026-11-26

## Computational (can be obtained externally, not in this sandbox)

| Dependency | Workstream | Purpose | Status |
|---|---|---|---|
| AF-Multimer / ColabFold GPU | B | Screen C6/C9/C1 + controls vs TEN; interface plausibility only | `BLOCKED_EXTERNAL_COMPUTE` |
| ESMFold / structure prediction | B | Independent structural plausibility | `BLOCKED_EXTERNAL_COMPUTE` |
| ProteinMPNN/RFdiffusion | B | Design exploration only if needed | `BLOCKED_EXTERNAL_COMPUTE` |
| Longer/checkpointed explicit-solvent MD | B | Stability screening (still not binding evidence) | `BLOCKED_EXTERNAL_COMPUTE` |

## Experimental (requires laboratory/collaborators)

| Dependency | Workstream | Purpose | Status |
|---|---|---|---|
| Raw gel images/per-band densitometry | A | Distinguish initial extension / primer retention / RAP / activity | `BLOCKED_NO_RAW_DATA` (not confirmed in repo) |
| Independent kinetic measurements | A | Resolve mechanism identifiability | `BLOCKED_LAB` |
| Peptide synthesis / protein expression & QC | B | Physical C6/C9/C1/NATIVE_TEL/SCRAMBLE | `BLOCKED_LAB` |
| Quantitative binding (MST/SPR/ITC/BLI) | B | P12 binding evidence | `BLOCKED_LAB` |
| Functional telomerase assays (TRAP/direct extension) | A,B | Functional/mechanism evidence | `BLOCKED_LAB` |
| Independent scientific review | A,B | Hypothesis/control/interpretation audit | `BLOCKED_EXTERNAL_REVIEW` |
