# Workstream B — Experimental Requirements

**Status:** `NOT_TESTED`

## Minimal external package
1. **Independent computational screen:** run `results/solve/wp57_af_jobs/` through AF-Multimer/ColabFold; record ipTM/pTM/PAE/pLDDT; treat as screening only.
2. **Material:** synthesize/express C6,C9,C1,NATIVE_TEL,SCRAMBLE; C5 only after cyclization chemistry validated. QC: MS, HPLC/UPLC, SEC/DLS, concentration.
3. **Binding:** G1-validated MST/SPR primary; orthogonal ITC/BLI; K78E/R132E specificity; independent replicate/lot.
4. **Function:** TRAP/direct extension +/- POT1-TPP1 only after binding evidence.
5. **Mechanism:** A1/A2 + corrected two-chase +/- DNA trap with independent stalled-population readout.

## Stop rules
- Invalid G1 controls => no candidate interpretation.
- No binding with valid controls => candidate stopped.
- Nonspecific binding/inhibition => candidate stopped.
