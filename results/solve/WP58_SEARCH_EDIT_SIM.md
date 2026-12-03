# WP58 - Deep-search / edit / simulation pass

> **Boundary:** Internet search performed via web search; simulations run locally with OpenMM 8.6.1 CPU implicit solvent (OBC2). No wet-lab validation. No "perfect" claim - edits are computational hypotheses.

## 1) Deep search findings (per gap/candidate)

| Gap / topic | Existing solution found? | Evidence from search | Implication for this repo |
|---|---|---|---|
| TPP1-TEN recruitment inhibition (P6/P12) | **Yes, conceptually/experimentally in cells** | TPP1 OB-fold dominant-negative sequestration inhibits telomerase recruitment/telomere maintenance (Zhong et al. 2012 Cell; Nandakumar 2012 Nature; Grill 2018 Life Sci Alliance; TPP1-OB lung cancer 2019 J Cancer Res Clin Oncol; patent WO2014022823A2). No public high-affinity engineered miniprotein Kd series found. | C6 is in the same modality class (trimmed OB-fold competitor). Needs binding Kd + specificity. |
| Small-molecule TEL-patch binder (P15) | **No validated TEL-patch small molecule with reported Kd found** | BIBR1532 targets TERT catalytic site (not TPP1 interface). Imetelstat is oligo. "TPP-1" in MedChemExpress is a PD-L1 inhibitor - name collision, irrelevant. | P15 negative for orthosteric small-molecule remains supported. |
| Stapled peptide for TPP1-TEN E168/E169/E171/E215 | **No validated published stapled peptide for this exact interface found** | Stapled peptides are established for other PPIs (general literature), but no direct TPP1-TEN validated stapled binder found in search. | C1/C5 remain computational hypotheses; synthesis+binding required. |
| Mechanism A1/A2 / two-chase (P13/G2) | **Partial prior art** | Latrick & Cech 2010 EMBO J establishes POT1-TPP1 slows primer dissociation / aids translocation with pulse-chase. Our repo's A1 (`s_true==phi`), A2 (memoryless retry), R10 vacuity correction, and WP45 refutation are repo-specific formalizations. | Protocol package is needed; not already "solved" by literature. |
| G1 positive control | **Yes** | Native TPP1/TEL patch constructs used as positive controls in recruitment literature. | NATIVE_TEL is appropriate positive control. |

## 2) Best-candidate edits

| Candidate | Edit | Rationale | Caveat |
|---|---|---|---|
| C8 (edited TPP1 OB) | Rebuilt as `C8_fixed_min.pdb` via PDBFixer: trimmed 2I46 161-218, applied real-residue mutations `THR164->LYS`, `GLN205->LYS` (conservative, non-epitope), added missing atoms/hydrogens, OpenMM OBC2 minimization (E0 17.86 -> E1 -2230.36 kcal/mol). | Fixes WP55 stale-sidechain mutation issue; keeps epitope intact. | Only 2 mutations; no repacking/AF validation; apo conformation still differs from bound epitope (known DE-loop). |
| C6 (TPP1 minidomain 7TRE 160-220) | No sequence edit; kept as bound-frame trimmed scaffold. | Already preserves bound epitope; best P6 scaffold hypothesis. | Native segment, not a novel binder; may compete with endogenous TPP1. |
| C1/C5 (grafts) | No new sequence edit this pass; simulated as-is. | C1 is best WP51-measured ordering graft; C5 tests cyclization hypothesis. | Ordering/cyclization energetics not fully measured. |

## 3) Simulations (local, OpenMM 8.6.1 CPU, Amber14+OBC2)

Short implicit-solvent stability probes. **Not production MD** (very short trajectories, no explicit solvent, no TERT complex dynamics, no binding free energy).

| Candidate | ps | frames | CA RMSD mean Å | CA RMSD max Å | CA RMSD last Å | Final E kcal/mol | Wall s |
|---|---:|---:|---:|---:|---:|---:|---:|
| C1_graft_GGGGG | 20 | 4 | 1.991 | 2.162 | 2.162 | -345.09 | 92.0 |
| C5_cyc_disulfide | 20 | 4 | 2.988 | 4.128 | 3.585 | -318.08 | 105.7 |
| C6_TPP1_mini_7TRE | 10 | 2 | 3.410 | 3.551 | 3.551 | -1860.78 | 709.0 |
| C8_edited_fixed | 10 | 2 | 2.837 | 3.045 | 3.045 | -1527.54 | 541.0 |

**Interpretation:** C1 is most stable in this short probe; C5 shows larger fluctuation (disulfide not chemically formed in model). C6/C8 are larger folded fragments and show moderate RMSD over 10 ps but need much longer explicit-solvent/equilibrated MD before any stability claim. No simulation here constitutes binding evidence.

## 4) "Solve all" status after WP58

| Gap | Status | Why not fully solved |
|---|---|---|
| P6 | PARTIAL | C6 best scaffold hypothesis; no made/tested binder; no AF-Multimer in-sandbox. |
| P12 | PARTIAL | No Kd/IC50/ΔG/binding assay. |
| P15 | SOLVED negative for orthosteric small molecule; modality-open | No validated small-molecule TEL-patch binder found; alternative modalities unproven. |
| P11 | PARTIAL | No experimental hit-rate data. |
| P13 | PARTIAL | A1/A2/two-chase need bench kinetics. |
| G1 | OPEN | Positive control not run in assay. |
| G2 | OPEN | A1/A2 unexecuted. |
| G3 | CLOSED | Formal. |
| G4 | PARTIAL | Computational series + order spec only. |
| G5 | PARTIAL | Protocols drafted, not executed/signed. |

**Bottom line:** I searched, edited, and simulated what is feasible here. The remaining blockers are physical: AF weights/external compute, synthesis, binding, kinetics, cells, in vivo, clinical. I cannot honestly mark those solved without fabricated data.
