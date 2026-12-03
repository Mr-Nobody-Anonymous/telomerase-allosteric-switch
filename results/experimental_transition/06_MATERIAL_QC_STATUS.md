# 06 — Material QC Status

**Status:** `NOT_TESTED` (no physical materials)  
**Date:** 2026-11-26

## Summary

No candidate or control material has been synthesized, expressed, purified, or QC'd in this repository. All candidate entries below are computational designs only.

## Candidate QC table

| Candidate | Intended form | Sequence/model ref | Lot | Identity (MS) | Purity (HPLC) | Aggregation (DLS/SEC) | Folding/stability | Concentration verified | Status |
|---|---|---|---|---|---|---|---|---|---|
| C6_TPP1_mini_7TRE_160-220 | Recombinant peptide/protein or synthetic fragment (TBD) | `results/solve/wp55_models/C6_TPP1_mini_7TRE_160_220_min.pdb` | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| C9_bound_edited | Recombinant peptide/protein or synthetic fragment (TBD) | `results/solve/wp60_fix_partials/C9_bound_edited_min.pdb` | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| C1_graft_GGGGG | Synthetic peptide | `DWEEKEFGGGGGFSLLPTE` | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| C5_cyc_disulfide_GGGGG | Synthetic cyclic peptide (chemistry TBD) | `results/solve/wp60_fix_partials/C5_cyclic_rdkit.pdb` (unvalidated) | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` (chemistry unvalidated) |
| NATIVE_TEL | Control peptide/protein | WP57 protocol package | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| SCRAMBLE | Control peptide | WP57 protocol package | - | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |

## QC release criteria (predeclare before ordering)

- **Identity:** observed mass within predeclared tolerance of theoretical mass; modifications confirmed.
- **Purity:** >= predeclared % by HPLC/UPLC at specified wavelength(s); major impurities characterized if above threshold.
- **Aggregation:** monodisperse/acceptable profile by DLS/SEC per predeclared criterion.
- **Endotoxin/bioburden:** as required for cell-based assays.
- **Storage/handling:** buffer, concentration, aliquot, freeze-thaw limits, date, chain of custody documented.

## Blockers

- No synthesis/vendor order placed.
- No QC lab/SOP selected.
- C5 requires validated cyclic/disulfide chemistry before ordering.
- C6/C9 are 61-aa TPP1 fragments; expression/purification strategy and folding QC must be defined.
