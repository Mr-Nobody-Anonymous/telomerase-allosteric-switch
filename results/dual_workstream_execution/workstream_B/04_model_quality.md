# Workstream B — Model Quality

**Status:** `IN_PROGRESS`

| Candidate | Completeness | Minimization | Short MD | Major uncertainty | Classification |
|---|---|---|---|---|---|
| C6 | Fragment model present | Yes (OpenMM) | 10 ps: mean/max/last 3.984/5.265/5.265 Å | Implicit solvent, fragment, no complex simulation | `COMPUTATIONALLY_PRIORITIZED` |
| C9 | Fragment model present | Yes | 20 ps: 3.607/4.670/4.670 Å; 10 ps: 3.554/3.822/3.822 Å | Same caveats; mutation unvalidated | `COMPUTATIONALLY_PRIORITIZED` |
| C1 | Model present | Yes | 30 ps: 7.836/10.423/9.663 Å | Large drift; ordering cost/holding unresolved | `COMPUTATIONALLY_INCONCLUSIVE` |
| C5 | RDKit embed only | No validated Amber CYX minimization | None | Cyclization chemistry unresolved | `BLOCKED_BY_MISSING_DATA` |

## Caveats
- All MD runs: implicit OBC2, CPU, short, non-production, no fixed seed, no complex partner. Not binding/affinity/stability proof.
- 30 ps C6/C9 runs timed out before end-of-run write (script wrote only at completion). Checkpointed logging needed for longer runs.
