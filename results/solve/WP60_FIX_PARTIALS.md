# WP60 - Fix-the-partials pass (research + edit + test)

> **Boundary:** Computational edits/tests only. No synthesis, no binding/activity, no in vivo/clinical evidence. "Solved" is not claimed for experimentally blocked gaps.

## Targeted failure-mode fixes

| Partial | Failure mode (evidence) | Fix attempted | Test result | New status |
|---|---|---|---|---|
| **P6 / C8** | Apo-frame epitope mismatch: C8_fixed vs 7TRE epitope RMSD **2.574 Å** (WP59); 2I46 apo vs 7TRE bound 2.481 Å. AFDB Q96AP0 TEL patch pLDDT moderate/low (166-172 mean 69.7, 210-215 mean 59.4). | **C9_bound_edited**: applied C8 edits (THR164K, GLN205K) onto **bound 7TRE 160-220 frame** instead of apo 2I46; added H, minimized (Amber14/OBC2). Added to `wp57_af_jobs/candidates.fasta` and `af_multimer_jobs.json`; ran 20 ps OpenMM short MD. | Epitope CA RMSD vs 7TRE: **0.346 Å** (n=13). Interface clearance: **2.4 Å** min, **1** clash <2.5Å, epi min **2.4 Å**. Min energy -630.46 -> -2478.99 kcal/mol. Short MD (20 ps, 4 frames, CPU): CA RMSD mean **3.607 Å**, max **4.670 Å**, last **4.670 Å**, final E **-1806.27 kcal/mol** (`wp60_fix_partials/c9_md_summary.json`). Non-production probe, not binding evidence. | **P6 still PARTIAL** (no made/tested binder), but C8 apo-conformation failure is computationally fixed by C9 bound-frame edit; C9 is AF-job ready. |
| **P6 / C5 cyclization** | C5 disulfide was not chemically formed in prior models; WP60 tried proper CYX build. | RDKit intramolecular S-S bond formation + embed + MMFF + OpenMM. | RDKit cyclization/embedding succeeded, but OpenMM Amber14 templating failed on disulfide CYS/CYX (`CYM`/template mismatch) in this workflow; capped-peptide CYX parameterization not completed. | **Still PARTIAL/unvalidated cyclization.** Needs capped CYX Amber params or GAFF/chemical synthesis. |
| **P12 binding** | No Kd/IC50/ΔG. | Prepared AF-Multimer job package (WP57); prioritized C6/C9/C1 + NATIVE_TEL + SCRAMBLE; added G1/K78E decision rules. | No binding measured (cannot be done in sandbox). | **PARTIAL**. Computationally ready for external prediction + wet-lab assay. |
| **P11 success rate** | No screened candidates. | Ranked test order by evidence: C6 (bound scaffold) -> C9 (bound edited) -> C1 (best measured ordering graft) -> C5 (cyclization hypothesis, after proper chemistry). | No experimental hits. | **PARTIAL**. Protocol-ready, execution-blocked. |
| **P13 mechanism** | A1/A2/two-chase not executed. | WP57 protocol includes A1, A2, corrected two-chase +/- DNA trap with independent stalled-population readout; Latrick & Cech 2010 prior art supports chase design. | No bench kinetics. | **PARTIAL**. Execution-blocked. |
| **G1 positive control** | Not run. | NATIVE_TEL and SCRAMBLE included in all packages/protocols; run-invalidity rule defined. | Not run. | **OPEN (execution)**. |
| **G2 A1/A2** | Not run. | Predeclared A1/A2 in WP57 protocol. | Not run. | **OPEN (execution)**. |
| **G4 material/SAR** | No physical material. | C9 added as bound-frame edited computational design; FASTA/order specs in WP57. | No synthesized/QC material. | **PARTIAL**. |
| **G5 prereg/process** | Not executed/signed. | WP57 experimental closure package contains prereg/stop/blinding/data deposition rules. | Not executed. | **PARTIAL**. |

## New candidate: C9_bound_edited

- **Source:** 7TRE TPP1 160-220 (bound frame) + edits THR164K, GLN205K (same conservative surface edits as C8, but on bound conformation).
- **File:** `results/solve/wp60_fix_partials/C9_bound_edited_min.pdb`
- **Metrics:** epitope RMSD 0.346 Å vs 7TRE; min clearance 2.4 Å; 1 clash <2.5 Å; epi min clearance 2.4 Å; OpenMM minimized.
- **Why better than C8:** fixes the apo-conformation failure (2.574 Å -> 0.346 Å) while preserving the intended edits.
- **Short MD (non-production):** 20 ps, 4 frames, CPU, OpenMM 8.6.1 Reference; CA RMSD mean 3.607 Å / max 4.670 Å / last 4.670 Å; final E -1806.27 kcal/mol. This is a short stability probe only - not production MD, not binding/affinity evidence.
- **AF job package:** added to `results/solve/wp57_af_jobs/candidates.fasta` and `af_multimer_jobs.json` as `C9_bound_edited` / `afm_C9_bound_edited_vs_TEN1_200`.
- **Caveats:** 61-aa TPP1 fragment; may compete with endogenous TPP1; no binding measured; no expression/purification/QC; mutations not experimentally validated.

## Recommended execution order (if wet-lab/external compute available)

1. **External AF-Multimer/ESMFold** on `results/solve/wp57_af_jobs/candidates.fasta` plus C9 sequence; compare ipTM/pLDDT/PAE (screening only, not binding evidence).
2. **Synthesize/express** C6, C9, C1, NATIVE_TEL, SCRAMBLE; QC by MS/HPLC/SEC.
3. **G1-controlled binding** (MST/SPR primary, ITC orthogonal) with K78E/R132E specificity and predeclared invalidation if NATIVE_TEL fails.
4. **Function** (TRAP/direct extension +/- POT1-TPP1) only for binders passing G1/specificity.
5. **Mechanism** A1/A2/corrected two-chase with independent stalled-population readout.

## Honest bottom line

The identified **C8 apo-conformation failure** is computationally fixed by **C9** (bound-frame edit). The remaining partials are **not closable without experiments or external model weights/GPU**: no binding, no kinetics, no material, no prereg execution, no clinical evidence. I cannot honestly call them solved.

## Additional short-MD probes (2026-11-26, implicit solvent, CPU, non-production)

| Candidate | ps | frames | CA RMSD mean Å | CA RMSD max Å | CA RMSD last Å | Final E kcal/mol | wall s | Artifact |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| C1_graft_GGGGG | 30 | 6 | 7.836 | 10.423 | 9.663 | -342.42 | 224.9 | `wp60_fix_partials/c1_md_30ps.json` |
| C9_bound_edited | 10 | 2 | 3.554 | 3.822 | 3.822 | -1794.62 | 618.2 | `wp60_fix_partials/c9_md_10ps.json` |
| C9_bound_edited | 20 | 4 | 3.607 | 4.670 | 4.670 | -1806.27 | 704.7 | `wp60_fix_partials/c9_md_summary.json` |
| C6_TPP1_mini_7TRE_160-220 | 10 | 2 | 3.984 | 5.265 | 5.265 | -1861.87 | 588.9 | `wp60_fix_partials/c6_md_10ps.json` |

**Interpretation (cautious):** These are short implicit-solvent probes, not production MD and not binding/affinity evidence. C1 (19-aa graft) shows large drift (9.66 Å last at 30 ps), consistent with the known ordering/holding problem for short grafts but not conclusive. C9/C6 (61-aa bound-frame fragments) drift 3.8-5.3 Å over 10-20 ps; fragment drift in implicit solvent is expected and cannot be interpreted as binding competence. C9 30 ps and C6 30 ps runs timed out at 1800 s before writing end-of-run summaries (script writes on completion); reruns should use checkpointed/incremental output. All simulation claims remain computational screening only.
