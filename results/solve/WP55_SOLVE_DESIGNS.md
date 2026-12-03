# WP55 - Computational solve round: new protein/peptide candidates

Generated: 2026-11-25 17:28:00 UTC

## Honest verdict

- **No cure claim.** No compound synthesized, no binding measured, no activity measured.
- **P6**: scaffolded minidomains prepay ordering cost by being folded proteins; linear grafts remain ordering-limited per WP51.
- **P12**: geometric compatibility and strain proxies computed; affinity not computed.
- **P15**: not overturned by computation; needs experimental binding.

## Ranking (geometry + epitope gates, then clearance)

| rank | name | category | res | epi RMSD (A) | CA RMSD (A) | clearance (A) | clashes <2.5A | geom | epi |
|---:|---|---|---:|---:|---:|---:|---:|:---:|:---:|
| 1 | C6_TPP1_mini_7TRE_160_220 | scaffolded_minidomain | 61 | 0.0 | 0.0 | 2.32 | 1 | PASS | PASS |
| 2 | C3_graft_GGSGG | linear_graft | 19 | 0.434 | 0.133 | 2.101 | 1 | PASS | PASS |
| 3 | C4_graft_GSGSG | linear_graft | 19 | 0.314 | 0.134 | 2.096 | 1 | PASS | PASS |
| 4 | C5_cyc_disulfide_GGGGG | cyclic_graft | 21 | 0.388 | 0.121 | 2.053 | 1 | PASS | PASS |
| 5 | C2_graft_PAPAP | linear_graft | 19 | 0.443 | 0.16 | 2.043 | 1 | PASS | PASS |
| 6 | C1_graft_GGGGG | linear_graft | 19 | 0.422 | 0.113 | 2.037 | 1 | PASS | PASS |
| 7 | C7_TPP1_mini_2I46_160_220 | scaffolded_minidomain | 61 | 4.149 | 2.409 | 2.641 | 0 | PASS | FAIL |
| 8 | C8_TPP1_mini_edited | edited_discovered_protein | 58 | 4.149 | 2.409 | 2.641 | 0 | PASS | FAIL |

## Candidates

### C6_TPP1_mini_7TRE_160_220

- Category: scaffolded_minidomain
- Sequence: `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR`
- Rationale: Trim TPP1 to the TEL-patch-presenting minidomain; folded scaffold pays ordering cost.
- Ordering: Folded OB-fold fragment; ordering cost prepaid by protein fold (much larger scaffold).
- Minimization: {'minimized': False, 'error': 'addHydrogens failed: No template found for residue 60 (ARG).  The atoms and bonds in the residue match ARG, but the set of externally bonded atoms is missing 1 C atom.  Is the chain missing a terminal capping group?  For more information, see https://github.com/openmm/openmm/wiki/Frequently-Asked-Questions#template'}
- Model files: `results/solve/wp55_models/C6_TPP1_mini_7TRE_160_220_pre.pdb`, `results/solve/wp55_models/C6_TPP1_mini_7TRE_160_220_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.32, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.351, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 3.445, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.584, "within_4.5A": true}}, "E215_K78_min": 3.584, "E215_R132_min": 4.069, "E168_R774_min": 2.32}

### C3_graft_GGSGG

- Category: linear_graft
- Sequence: `DWEEKEFGGSGGFSLLPTE`
- Rationale: Gly-rich linker with central Ser for possible H-bond; tests whether small polar insertion helps.
- Ordering: Not measured by WP51; Ser adds H-bond/rotamer cost vs Gly - expected between GGGGG and PAPAP. Must be measured.
- Minimization: {'minimized': True, 'E0_kcal': -42.38, 'E1_kcal': -494.52, 'dE_kcal': -452.14, 'max_iterations': 400, 'restrained_backbone': True}
- Model files: `results/solve/wp55_models/C3_graft_GGSGG_pre.pdb`, `results/solve/wp55_models/C3_graft_GGSGG_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.101, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.682, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 3.163, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.241, "within_4.5A": true}}, "E215_K78_min": 3.241, "E215_R132_min": 4.595, "E168_R774_min": 2.101}

### C4_graft_GSGSG

- Category: linear_graft
- Sequence: `DWEEKEFGSGSGFSLLPTE`
- Rationale: Alternating Gly/Ser - balance flexibility and interaction potential.
- Ordering: Not measured; alternating G/S likely more ordered than GGGGG but less than PAPAP.
- Minimization: {'minimized': True, 'E0_kcal': -161.82, 'E1_kcal': -495.38, 'dE_kcal': -333.56, 'max_iterations': 400, 'restrained_backbone': True}
- Model files: `results/solve/wp55_models/C4_graft_GSGSG_pre.pdb`, `results/solve/wp55_models/C4_graft_GSGSG_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.096, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.375, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 3.14, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.225, "within_4.5A": true}}, "E215_K78_min": 3.225, "E215_R132_min": 4.507, "E168_R774_min": 2.096}

### C5_cyc_disulfide_GGGGG

- Category: cyclic_graft
- Sequence: `CDWEEKEFGGGGGFSLLPTEC`
- Rationale: Terminal disulfide cyclization to reduce conformational entropy of the graft.
- Ordering: Cyclization can prepay ordering entropy; SS distance reported. Actual cyclized energy not measured here.
- Minimization: {'minimized': True, 'E0_kcal': -121.16, 'E1_kcal': -492.24, 'dE_kcal': -371.08, 'max_iterations': 400, 'restrained_backbone': True}
- Model files: `results/solve/wp55_models/C5_cyc_disulfide_GGGGG_pre.pdb`, `results/solve/wp55_models/C5_cyc_disulfide_GGGGG_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.053, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.326, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 3.306, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.189, "within_4.5A": true}}, "E215_K78_min": 3.189, "E215_R132_min": 4.498, "E168_R774_min": 2.053}

### C2_graft_PAPAP

- Category: linear_graft
- Sequence: `DWEEKEFPAPAPFSLLPTE`
- Rationale: WP48 structured linker; WP51 showed it is MORE expensive to order than GGGGG.
- Ordering: WP51 measured: >=3.378 kcal/mol at 1A window (upper bound; worse than GGGGG)
- Minimization: {'minimized': True, 'E0_kcal': -78.05, 'E1_kcal': -374.95, 'dE_kcal': -296.9, 'max_iterations': 400, 'restrained_backbone': True}
- Model files: `results/solve/wp55_models/C2_graft_PAPAP_pre.pdb`, `results/solve/wp55_models/C2_graft_PAPAP_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.043, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.961, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 2.969, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.252, "within_4.5A": true}}, "E215_K78_min": 3.252, "E215_R132_min": 4.664, "E168_R774_min": 2.043}

### C1_graft_GGGGG

- Category: linear_graft
- Sequence: `DWEEKEFGGGGGFSLLPTE`
- Rationale: WP45 baseline graft. Glycine linker is entropically cheapest measured by WP51.
- Ordering: WP51 measured: 1.404 kcal/mol at 1A window (cheapest of measured linkers)
- Minimization: {'minimized': True, 'E0_kcal': -204.59, 'E1_kcal': -496.57, 'dE_kcal': -291.98, 'max_iterations': 400, 'restrained_backbone': True}
- Model files: `results/solve/wp55_models/C1_graft_GGGGG_pre.pdb`, `results/solve/wp55_models/C1_graft_GGGGG_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 2.037, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 3.18, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 3.381, "within_4.5A": true}, "215": {"present": true, "min_dist_tert": 3.287, "within_4.5A": true}}, "E215_K78_min": 3.287, "E215_R132_min": 4.752, "E168_R774_min": 2.037}

### C7_TPP1_mini_2I46_160_220

- Category: scaffolded_minidomain
- Sequence: `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR`
- Rationale: Edit/trim discovered TPP1 OB fold (2I46) to minimal TEL-patch scaffold, placed at interface.
- Ordering: Folded OB-fold fragment; ordering prepaid. Apo conformation superposed onto bound interface.
- Minimization: {'minimized': False, 'error': 'addHydrogens failed: No template found for residue 60 (ARG).  The atoms and bonds in the residue match ARG, but the set of externally bonded atoms is missing 1 C atom.  Is the chain missing a terminal capping group?  For more information, see https://github.com/openmm/openmm/wiki/Frequently-Asked-Questions#template'}
- Model files: `results/solve/wp55_models/C7_TPP1_mini_2I46_160_220_pre.pdb`, `results/solve/wp55_models/C7_TPP1_mini_2I46_160_220_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 3.268, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 2.641, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 8.193, "within_4.5A": false}, "215": {"present": true, "min_dist_tert": 4.105, "within_4.5A": true}}, "E215_K78_min": 4.134, "E215_R132_min": 6.752, "E168_R774_min": 3.268}

### C8_TPP1_mini_edited

- Category: edited_discovered_protein
- Sequence: `ALDKSDWEEKEFGFEKTEGRLLLLQDCGVHVQVAEGGAPADFYLKVDRFSLLPTEQPA`
- Rationale: Edit discovered TPP1 OB fold: trim to 161-218 and apply rational surface mutations for solubility/stability while preserving epitope.
- Ordering: Folded scaffold; ordering prepaid. Mutations are sequence hypotheses, not repacked.
- Minimization: {'minimized': False, 'error': 'addHydrogens failed: No template found for residue 3 (LYS).  The set of heavy atoms matches THR, but the residue is missing 3 H atoms.  You may be able to add them with Modeller.addHydrogens().  For more information, see https://github.com/openmm/openmm/wiki/Frequently-Asked-Questions#template'}
- Model files: `results/solve/wp55_models/C8_TPP1_mini_edited_pre.pdb`, `results/solve/wp55_models/C8_TPP1_mini_edited_min.pdb`
- Key contacts: {"per_residue": {"168": {"present": true, "min_dist_tert": 3.268, "within_4.5A": true}, "169": {"present": true, "min_dist_tert": 2.641, "within_4.5A": true}, "171": {"present": true, "min_dist_tert": 8.193, "within_4.5A": false}, "215": {"present": true, "min_dist_tert": 4.105, "within_4.5A": true}}, "E215_K78_min": 4.134, "E215_R132_min": 6.752, "E168_R774_min": 3.268}

## Limitations

- No AlphaFold/ESMFold weights available in this sandbox (allowlist blocks HF/GCS).
- No binding free energy (FEP/MM-GBSA) computed; WP39 showed rigid-body scores are not affinity.
- TERT receptor treated as rigid 7TRE structure.
- Minimization is strain relief only.
- Scaffolded minidomains use native TPP1 fold - they are competitive binders by hypothesis, not proven inhibitors.

## Next steps (requires wet lab / external compute)
1. Synthesize/order C6/C8 (minidomain) and C1 (baseline graft) and NATIVE-TEL control.
2. MST/SPR binding against TERT TEN domain; K78E specificity mutant.
3. TRAP/direct extension +/- POT1-TPP1.
4. Run AlphaFold-Multimer/ESMFold on candidates when weights are available.
5. Scaffold search (Multigraft/Rosetta/MODELLER) - not available in this sandbox.
