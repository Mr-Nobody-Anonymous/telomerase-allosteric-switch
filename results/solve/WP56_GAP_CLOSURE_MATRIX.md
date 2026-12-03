# WP56 - Gap Closure Matrix (computational pass, 2026-11-25)

> **Honest boundary:** This matrix separates what was *closed computationally in this session* from what *requires wet lab / external compute / human decisions*. No cure claim is made. No compound was synthesized, no binding was measured, no activity was measured.

## Scope of this pass

- Ran in sandbox on branch `arena/f88d046f-telomerase-allosteric-switch`.
- Used installed tools: Python 3.11, gemmi, RDKit, OpenMM 8.6.1 (CPU), numpy/scipy/pandas/sympy.
- No AlphaFold/ESMFold weights available (allowlist blocks model-weight hosts). No FEP/MM-GBSA. No Rosetta/MODELLER/Multigraft.
- New artefacts: `scripts/solve/wp55_solve_designs.py`, `results/solve/WP55_SOLVE_DESIGNS.md`, `results/solve/wp55_solve_designs.json/.csv`, `results/solve/wp55_models/*.pdb`.

## A. Closure-ledger gaps (P6/P11/P12/P13/P15 from CLOSURE.md)

| Gap | Prior status | What I did this pass | New status | What still blocks closure |
|---|---|---|---|---|
| **P6** - graft cannot pay ordering cost | PARTIAL | Built/measured 8 candidates in WP55. Confirmed grafts (C1-C5) preserve epitope geometry (RMSD ~0.3-0.5 A after restrained minimization) with 1 minor clash at 2.04-2.10 A. Built scaffolded TPP1 minidomain C6 (7TRE 160-220, 61 aa) which pre-pays ordering cost by folded OB scaffold while preserving bound epitope (0.0 A). Built C7/C8 from 2I46 apo/edit - they fail bound-epitope RMSD (4.15 A) and lose E171/E215-R132 contacts, consistent with known DE-loop rearrangement; this confirms scaffold must be in bound-compatible conformation. | **PARTIAL (advanced computationally)** | Synthesis/expression + binding assay. Scaffolded minidomain needs experimental Kd and specificity (K78E). True de novo scaffold search still needs Multigraft/Rosetta/MODELLER or AF-Multimer with weights. |
| **P11** - experimental success rate | PARTIAL | Decomposed in WP54; WP55 adds concrete candidates with geometry gates passing. No new experimental data. | **PARTIAL (unchanged in evidence)** | Make candidates, run binding screen. f2>0 only after scaffold/ordering is paid experimentally. |
| **P12** - do designs bind telomerase? | PARTIAL | WP55 produced minimized 3D models, clash/clearance metrics, and key-contact checks against 7TRE TERT (K78, R132, R774). All grafts preserve E168-R774/E215-K78/E215-R132 distances. No affinity computed. | **PARTIAL (advanced computationally)** | MST/SPR/ITC with TERT TEN domain; K78E/E215K specificity; competition with TPP1. |
| **P13** - what does TPP1 change mechanically? | PARTIAL | No new kinetic data possible. Existing WP53 structural result stands: apo-vs-bound TERT 0.356 A < 0.585 A duplication floor. | **PARTIAL (unchanged)** | Two-chase +/- DNA trap with independent stalled-population readout; cycling-complex kinetics. |
| **P15** - is there a drug? | SOLVED (negative, orthosteric peptide arithmetic) | WP55 does not overturn WP54 arithmetic. Grafts still ordering-limited; minidomains are protein scaffolds, not drug-like small molecules. | **SOLVED (negative, unchanged)** | Different modality (covalent/glue/PROTAC/allosteric) would require new evidence. |

## B. THE_PLAN G1-G5 gaps

| Gap | Kind | What I did | Status | Blocker |
|---|---|---|---|---|
| **G1** Reference standard / positive control | Bench | Documented in matrix; no bench work possible. | **OPEN** | Known-answer ligand on same assay plate (SPR/MST/TRAP control). |
| **G2** Measurement (A1, A2) | Bench | No new experiments possible. A1/A2 remain top VOI per THE_PLAN. | **OPEN** | Pre-registered A1 (`s_true==phi`) and A2 (memoryless retry) experiments. |
| **G3** Formal label collision | Repo/process | Already closed in WP46; unchanged. | **CLOSED (WP46)** | None. |
| **G4** Material / compound series | Material | WP55 produced 8 concrete candidates with sequences, PDBs, metrics, and ranking. This is a computational series, not a synthesized SAR series. | **PARTIAL (computational material only)** | Synthesis/expression, purification, QC, binding/activity data. |
| **G5** Process / prereg/stop rules | Process | Existing prereg docs referenced in THE_PLAN; no new prereg authored in this pass. | **PARTIAL** | Finalize prereg for A1/A2/P2; define stopping rules and replication slots before wet lab. |

## C. Mechanism/evidence gaps

| Gap | What I did | Status | Blocker |
|---|---|---|---|
| A1 `s_true == phi` | None (bench). | OPEN | Competitor titration / diffusive-access experiment. |
| A2 memoryless retry | None (bench). | OPEN | Stall-inducing lesion chase. |
| Two-chase +/- DNA trap (R10 corrected) | None (bench). | OPEN | Independent stalled-population readout + per-band quantitation. |
| Per-band densitometry (Gate 3) | None; no raw gels in repo. | BLOCKED | External per-band gel data / new experiment. |
| Positive control (G1) | None. | OPEN | Known binder/assay control. |
| n identifiability | WP54 already closed as misposed. | CLOSED (reframed) | tau is real free parameter. |

## D. "Create a new protein / edit discovered one" deliverable

| Candidate | Type | Sequence | Result | Caveat |
|---|---|---|---:|---|
| C1_graft_GGGGG | Linear graft | `DWEEKEFGGGGGFSLLPTE` | PASS geom/epi, 1 clash, 0.42 A epi RMSD after restrained min | Ordering-limited (WP51 1.40 kcal/mol) |
| C2_graft_PAPAP | Linear graft | `DWEEKEFPAPAPFSLLPTE` | PASS, worse ordering (WP51 >=3.38) | Not preferred |
| C3_graft_GGSGG | Linear graft | `DWEEKEFGGSGGFSLLPTE` | PASS | Ordering not measured |
| C4_graft_GSGSG | Linear graft | `DWEEKEFGSGSGFSLLPTE` | PASS | Ordering not measured |
| C5_cyc_disulfide_GGGGG | Cyclic graft | `CDWEEKEFGGGGGFSLLPTEC` | PASS, SS distance reported | Cyclization chemistry/energy not measured |
| C6_TPP1_mini_7TRE_160_220 | Trimmed discovered protein | `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR` | PASS geom/epi, preserves key contacts | Native TPP1 segment; competitor hypothesis only |
| C7_TPP1_mini_2I46_160_220 | Apo trimmed scaffold | same sequence, apo conf. | PASS geom, FAIL epi (4.15 A) | DE-loop rearrangement breaks bound epitope presentation |
| C8_TPP1_mini_edited | Edited discovered protein (sequence hypothesis) | `ALDKSDWEEKEFGFEKTEGRLLLLQDCGVHVQVAEGGAPADFYLKVDRFSLLPTEQPA` | PASS geom, FAIL epi in apo conf; mutations not repacked | Sequence-level hypothesis; needs AF/repacking/FEP/wet lab |

**Best computational candidate for P6:** C6 (folded scaffold, ordering prepaid, epitope preserved). **Best graft baseline:** C1 (GGGGG, cheapest measured ordering). **C8** is an "edited discovered protein" in sequence intent, but its 3D model is not physically repacked - it should be treated as a design hypothesis, not a validated structure.

## E. What "solve all" would actually require

| Layer | Can close in sandbox? | Minimum to close |
|---|---:|---|
| Computational geometry/strain | Yes, partially | Done for 8 candidates (WP55). Still needs AF-Multimer/ESMFold, proper scaffold search. |
| Binding evidence | No | Synthesize/express; MST/SPR/ITC; K78E/E215K specificity; NATIVE-TEL positive control. |
| Functional evidence | No | TRAP/direct extension +/- POT1-TPP1; predeclared decision rule. |
| Mechanism identity | No | A1/A2, two-chase with independent stalled-population readout, cycling-complex kinetics. |
| Selectivity/safety | No | Cancer vs stem-cell models, hematopoietic tox, telomere-length dynamics. |
| In vivo/preclinical/clinical | No | PK/PD, tox, efficacy, resistance (ALT), biomarkers, trials. |

## F. Recommended next command sequence (for a human/compute lab)

```bash
# 1) Run/inspect WP55
/home/user/.venv-t/bin/python scripts/solve/wp55_solve_designs.py

# 2) Reproduce existing ledgers
/home/user/.venv-t/bin/python scripts/solve/wp46_closure.py --self-test
/home/user/.venv-t/bin/python scripts/solve/wp49_master_record.py

# 3) External compute (not in sandbox)
# - AF-Multimer/ESMFold for C1-C8 against TERT TEN domain
# - Multigraft/Rosetta scaffold search for P6
# - FEP/MM-GBSA only after validated binding pose

# 4) Wet lab (pre-registered)
# - Order C1, C6, C8, NATIVE-TEL, SCRAMBLE
# - MST/SPR + ITC; K78E/E215K specificity
# - TRAP/direct extension +/- POT1-TPP1
# - A1/A2 and two-chase per THE_PLAN/PREREGs
```

**Bottom line:** I advanced the computational design frontier (WP55) and made the gap map explicit. I did **not** solve cure-level gaps that require synthesis, binding, kinetics, cells, animals, or clinical trials. The most defensible "most important next step" remains: **get a real binding datum with a positive control (G1/B1) on a scaffolded epitope-presenting candidate (C6/C1) while running A1/A2 to resolve mechanism identity.**
