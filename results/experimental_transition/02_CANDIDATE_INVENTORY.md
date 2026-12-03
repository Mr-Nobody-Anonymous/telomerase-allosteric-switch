# 02 — Candidate Inventory

**Status:** `IN_PROGRESS` (computational inventory only; no physical materials)  
**Date:** 2026-11-26

## Scope

Workstream B candidate panel (WP55-WP60). All entries are **computational designs/models** unless explicitly marked as physical material. No candidate has been synthesized, expressed, purified, QC'd, or experimentally tested.

## Prioritized panel

| ID | Class | Sequence / source | Rationale | Computational status | Material status | Binding | Function | Mechanism |
|---|---|---|---|---|---|---|---|---|
| **C6_TPP1_mini_7TRE_160-220** | TPP1 minidomain (bound frame) | 7TRE chain C residues 160-220, 61 aa; `results/solve/wp55_models/C6_TPP1_mini_7TRE_160_220_min.pdb` | Bound-frame epitope geometry preserved (RMSD 0.0 Å to bound reference frame) | `SUPPORTED` (geometry/minimization/short MD probe) | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| **C9_bound_edited** | TPP1 minidomain (bound frame, edited) | 7TRE 160-220 with T164K/Q205K: `EALDKSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLKVDRFSLLPTEQPRLR`; `results/solve/wp60_fix_partials/C9_bound_edited_min.pdb` | Fixes C8 apo mismatch (0.346 Å vs 7TRE); conservative surface edits; in AF job package | `SUPPORTED` (geometry; short MD probe only) | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| **C1_graft_GGGGG** | Grafted peptide | `DWEEKEFGGGGGFSLLPTE` / WP55 model; see WP55 designs | Best measured ordering graft among simple grafts in prior WPs; small/cheap to test | `SUPPORTED` (design-level; 30 ps MD shows large drift 9.66 Å) | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| **C5_cyc_disulfide_GGGGG** | Cyclic graft (hypothesis) | WP55/WP60; `results/solve/wp60_fix_partials/C5_cyclic_rdkit.pdb` (RDKit embed only) | Cyclization hypothesis to reduce ordering cost | `IN_PROGRESS` / unvalidated chemistry | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |

## Required controls

| ID | Role | Status |
|---|---|---|
| **NATIVE_TEL** | Positive control (TPP1 166-215 / native TEL-patch peptide as appropriate for assay) | `NOT_TESTED` (sequence/spec in protocols; no material) |
| **SCRAMBLE** | Negative/specificity control (same composition shuffled) | `NOT_TESTED` |
| **K78E / R132E TERT specificity panel** | Specificity/epitope mapping control | `NOT_TESTED` |
| **Buffer/vehicle/assay controls** | Run validity | `NOT_TESTED` |

## Other WP55 candidates (lower priority / not primary panel)

| ID | Notes | Status |
|---|---|---|
| C2_graft_PAPAP | PAPAP linker; WP51 measured higher ordering cost than GGGGG in prior context | `SUPPORTED` computational model only |
| C3_graft_GGSGG | Linker variant | `SUPPORTED` computational model only |
| C4_graft_GSGSG | Linker variant | `SUPPORTED` computational model only |
| C7_TPP1_mini_2I46_160_220 | Apo-frame minidomain; lower confidence for bound epitope | `SUPPORTED` computational model only |
| C8_TPP1_mini_edited | Apo-frame edited; epitope mismatch to 7TRE bound frame (2.574 Å) | `REFUTED` as bound-geometry fix; superseded by C9 |

## Inventory rules

- No candidate advances without identity/QC record (sequence, mass, purity, endotoxin/aggregation as relevant, lot, date, preparer).
- Independent material preparation required before confirmatory claims.
- C5 must not be treated as a validated cyclic candidate until proper CYX/capped chemistry and QC are complete.
- C8 should not be prioritized over C9 for bound-interface testing.
