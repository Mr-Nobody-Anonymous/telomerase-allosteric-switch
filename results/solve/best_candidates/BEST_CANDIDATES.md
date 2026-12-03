# Best Candidates by Gap (Computational/Procedural Package)

> **Boundary:** Computational designs/models/protocols only. No synthesis, no binding, no function, no mechanism, no in vivo, no clinical, no cure evidence. 

## Best candidates

| ID | Rank | Class | Len | Best for | Model | Status |
|---|---:|---|---:|---|---|---|
| C6_TPP1_mini_7TRE_160_220 | 1 | TPP1 minidomain (bound frame) | 61 | P6, P12, P11, G4 | `models/C6_TPP1_mini_7TRE_160_220_min.pdb` | COMPUTATIONAL_ONLY |
| C9_bound_edited | 1 | TPP1 minidomain (bound-frame edit) | 61 | P6, P12, P11, G4 | `models/C9_bound_edited_min.pdb` | COMPUTATIONAL_ONLY |
| C1_graft_GGGGG | 2 | Linear graft peptide | 19 | P6, P12, P11 | `models/C1_graft_GGGGG_min.pdb` | COMPUTATIONAL_ONLY |
| C5_cyc_disulfide_GGGGG | 3 | Cyclic graft hypothesis | 21 | P6 | `models/C5_cyc_disulfide_GGGGG_min.pdb` | CHEMISTRY_UNVALIDATED |
| NATIVE_TEL_positive_control | control | Positive control peptide | 58 | G1, P12, P11, P13 | `-` | CONTROL_NOT_TESTED |
| SCRAMBLE_negative_control | control | Negative control peptide | 19 | G1, P12, P11 | `-` | CONTROL_NOT_TESTED |

## Per-gap mapping

- **P6:** C6_TPP1_mini_7TRE_160_220, C9_bound_edited, C1_graft_GGGGG, C5_cyc_disulfide_GGGGG (chemistry unvalidated)
- **P11:** C6_TPP1_mini_7TRE_160_220, C9_bound_edited, C1_graft_GGGGG, NATIVE_TEL, SCRAMBLE
- **P12:** C6_TPP1_mini_7TRE_160_220, C9_bound_edited, C1_graft_GGGGG, NATIVE_TEL, SCRAMBLE, K78E/R132E specificity panel (assay-specific)
- **P13:** NATIVE_TEL, SCRAMBLE, assay-specific mechanism controls; A1/A2/two-chase protocol
- **P15:** No validated TEL-patch orthosteric small molecule found; modality-open. C6/C9/C1 are unvalidated screening candidates only.
- **G1:** NATIVE_TEL, SCRAMBLE, vehicle/buffer/assay controls
- **G2:** A1/A2 preregistered falsification tests
- **G4:** C1, C2, C3, C4, C5(unvalidated), C6, C7, C8(deprioritized), C9, NATIVE_TEL, SCRAMBLE
- **G5:** Signed prereg, blinded execution, independent replication, raw data deposition

## Candidate details

### C6_TPP1_mini_7TRE_160_220
- **Class:** TPP1 minidomain (bound frame)
- **Length:** 61 aa
- **Sequence:** `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR`
- **SHA256-16:** `d7df4a285a9c4858`
- **Model:** `models/C6_TPP1_mini_7TRE_160_220_min.pdb`
- **Best for:** P6, P12, P11, G4
- **Rationale:** Bound-frame minidomain; epitope geometry preserved relative to bound reference frame (0.0 Å in bound-frame comparison); strongest geometric P6 candidate.
- **Caveats:** 61-aa fragment; no expression/QC; no binding/function data; short MD is non-production probe only.
- **Status:** COMPUTATIONAL_ONLY

### C9_bound_edited
- **Class:** TPP1 minidomain (bound-frame edit)
- **Length:** 61 aa
- **Sequence:** `EALDKSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLKVDRFSLLPTEQPRLR`
- **SHA256-16:** `be7d5bc2167caab8`
- **Model:** `models/C9_bound_edited_min.pdb`
- **Best for:** P6, P12, P11, G4
- **Rationale:** Fixes C8 apo epitope mismatch (0.346 Å vs 7TRE, n=13); 2.4 Å clearance, 1 clash <2.5 Å; in AF job package; 20 ps MD mean/max 3.607/4.670 Å (caveated).
- **Caveats:** Edits unvalidated; no expression/QC; no binding/function data; may compete with endogenous TPP1.
- **Status:** COMPUTATIONAL_ONLY

### C1_graft_GGGGG
- **Class:** Linear graft peptide
- **Length:** 19 aa
- **Sequence:** `DWEEKEFGGGGGFSLLPTE`
- **SHA256-16:** `9b33f90209be3bf8`
- **Model:** `models/C1_graft_GGGGG_min.pdb`
- **Best for:** P6, P12, P11
- **Rationale:** Simple, cheap synthesis candidate; best measured ordering graft among simple grafts in prior WPs; useful comparison/control-like graft.
- **Caveats:** 30 ps implicit-solvent MD shows large drift (9.66 Å last) - ordering/holding risk; no binding data.
- **Status:** COMPUTATIONAL_ONLY

### C5_cyc_disulfide_GGGGG
- **Class:** Cyclic graft hypothesis
- **Length:** 21 aa
- **Sequence:** `CDWEEKEFGGGGGFSLLPTEC`
- **SHA256-16:** `cb05a5f48d1252d5`
- **Model:** `models/C5_cyc_disulfide_GGGGG_min.pdb`
- **Best for:** P6
- **Rationale:** Cyclization hypothesis to reduce ordering cost; retained as design hypothesis.
- **Caveats:** Disulfide/CYX chemistry NOT validated (Amber templating failed; RDKit embed only). Do not treat as validated cyclic candidate.
- **Status:** CHEMISTRY_UNVALIDATED

### NATIVE_TEL_positive_control
- **Class:** Positive control peptide
- **Length:** 58 aa
- **Sequence:** `DWEEKEFGTLGGRGKEATPTWAKLLVQQHGVSRQVAEGAGAPAEFYLQVDRFSLLPTE`
- **SHA256-16:** `34fd461356f4e282`
- **Model:** `none (control/sequence only)`
- **Best for:** G1, P12, P11, P13
- **Rationale:** Required positive control; assay invalid if it fails predeclared criterion.
- **Caveats:** Not a therapeutic candidate; control identity/QC required.
- **Status:** CONTROL_NOT_TESTED

### SCRAMBLE_negative_control
- **Class:** Negative control peptide
- **Length:** 19 aa
- **Sequence:** `EEWDFKEGGGGGFSLPTEL`
- **SHA256-16:** `7034e8dab6617746`
- **Model:** `none (control/sequence only)`
- **Best for:** G1, P12, P11
- **Rationale:** Required negative/specificity control.
- **Caveats:** Not a therapeutic candidate; control identity/QC required.
- **Status:** CONTROL_NOT_TESTED

### C10_disulfide_staple
- **Class:** Disulfide-stapled graft (i,i+4)
- **Length:** 19 aa
- **Sequence:** `DWEEKEFCGGCGFSLLPTE`
- **SHA256-16:** `8725b7b0cf2b3883`
- **Model:** `models/C10_disulfide_staple_min.pdb`
- **Best for:** P6, P12, P11
- **Rationale:** Designed to improve C1 holding/ordering by i,i+4 disulfide staple (G301C/G305C on C1 frame) on non-interface linker; 20ps MD mean/max/last 5.005/6.029/6.029 A (better than C1 9.66 A last at 30ps, but still drifts).
- **Caveats:** Computational model only; disulfide stability/redox sensitivity untested; WP61 simulated gate: P12 FAIL (kd 8.0 uM, K78E fold 3.5 < 5.0 threshold), P11 FAIL, P13 FAIL, overall HOLD/STOP_SIMULATED (synthetic). No binding/function data.
- **Status:** COMPUTATIONAL_ONLY

## Required lab tests (not done here)

- **G1:** NATIVE_TEL/SCRAMBLE/vehicle controls in same run; invalidate run if controls fail.
- **Material/QC:** identity MS, purity HPLC/UPLC, SEC/DLS aggregation, concentration, folding/stability as appropriate.
- **P12 binding:** MST/SPR primary + orthogonal ITC/BLI; K78E/R132E specificity; independent replicate/lot.
- **P11 function:** TRAP/direct extension +/- POT1-TPP1; predeclared thresholds; basal selectivity.
- **P13 mechanism:** A1/A2 + corrected two-chase +/- DNA trap with independent stalled-population readout.
- **G5:** signed prereg, blinding, independent replication, raw data deposition.

## Files

- `manifest.json` — machine-readable manifest and gap mapping.
- `best_candidates.fasta` — sequences for prioritized candidates/controls.
- `models/` — computational PDB models (C1,C5,C6,C8_fixed,C9).
