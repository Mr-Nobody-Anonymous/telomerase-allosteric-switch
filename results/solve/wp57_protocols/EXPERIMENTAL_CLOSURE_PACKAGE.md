# WP57 Experimental Closure Package (G1/G2/G4/G5, P11/P12/P13)

> **Status:** Protocol/prereg package generated computationally. **No experiments run.** This document makes wet-lab gaps executable; it does not close them.

## 0. Global rules (G5)

1. **Positive control required (G1):** every assay plate/run includes NATIVE_TEL (TPP1 166-215 or validated TPP1 construct) as positive control and SCRAMBLE/buffer as negative. A run without positive-control signal is invalid, not "negative".
2. **Predeclare decision rule** before data collection. No post-hoc threshold tuning.
3. **Replicates:** minimum n=3 independent biological/experimental replicates for binding; n as powered in P2/P11 sections below for kinetics.
4. **Blinding:** analysts blinded to condition labels where feasible.
5. **Stop rule:** if positive control fails twice, stop and troubleshoot assay before testing candidates.
6. **Data deposition:** raw data, analysis script, and decision log deposited together.

## 1. Candidate material (G4, P6/P12)

| ID | Sequence | Role | Priority |
|---|---|---|---|
| C1_graft_GGGGG | `DWEEKEFGGGGGFSLLPTE` | Baseline graft | High |
| C6_TPP1_mini_7TRE_160_220 | `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR` | Folded minidomain scaffold | High |
| NATIVE_TEL | `DWEEKEFGTLGGRGKEATPTWAKLLVQQHGVSRQVAEGAGAPAEFYLQVDRFSLLPTE` | Positive control | Required |
| SCRAMBLE | `EEWDFKEGGGGGFSLPTEL` | Negative control | Required |
| C5_cyc_disulfide_GGGGG | `CDWEEKEFGGGGGFSLLPTEC` | Cyclized graft (optional) | Medium |
| C8_TPP1_mini_edited | `ALDKSDWEEKEFGFEKTEGRLLLLQDCGVHVQVAEGGAPADFYLKVDRFSLLPTEQPA` | Sequence hypothesis, needs repacking/AF before ordering | Low until modeled |

QC: identity by LC-MS, purity >=95% (HPLC), correct disulfide state for C5, concentration by A280/AAA.

## 2. Binding closure (P12)

### 2.1 Primary: MST or SPR (TERT TEN domain)
- Target: human TERT TEN domain construct containing K78/R132/R774 interface (validate construct).
- Conditions: matched buffer, DMSO <=0.5% if used, temperature controlled.
- Positive control: NATIVE_TEL binds.
- Specificity mutants: **K78E** TERT (should reduce/abolish binding for on-site candidates), optional **R132E**.

### 2.2 Orthogonal: ITC
- Run only for hits with measurable Kd in primary assay.
- Report Kd, ΔH, ΔS, N (stoichiometry).

### 2.3 Decision rule (predeclared)
| Outcome | Interpretation | Next action |
|---|---|---|
| NATIVE_TEL binds; candidate Kd measurable; K78E weakens >=5x | On-site binding evidence | Proceed to functional assay |
| NATIVE_TEL binds; candidate Kd measurable; K78E unchanged | Off-site/non-specific | Do not advance as interface binder |
| NATIVE_TEL binds; candidate no binding up to max tested concentration | No detectable binding under conditions | Redesign scaffold/ordering; do not claim affinity |
| NATIVE_TEL fails | Assay invalid | Troubleshoot; no candidate conclusion |

## 3. Functional closure (P11)

- Assay: TRAP and/or direct primer extension +/- POT1-TPP1.
- Readout: processivity/RAP metrics predeclared; per-band quantitation retained.
- Arms: buffer, NATIVE_TEL, C1, C6, SCRAMBLE; +/- POT1-TPP1.
- Specificity: effect should require POT1-TPP1-stimulated context for recruitment competitors as predeclared.
- Power: n=93/arm for 20% effect, 388/arm for 10% effect (from WP47/NEXT_STEPS) - adjust by pilot variance.

Decision rule: hit only if POT1-TPP1-stimulated processivity reduced >30% and basal activity reduced <10%, with valid positive/negative controls.

## 4. Mechanism closure (P13, G2)

### 4.1 A1 - `s_true == phi`?
- Test: separate translocation efficiency from extension efficiency (competitor titration / diffusive-access design per THE_PLAN/PREREG_A1).
- Predeclare model, pass/fail, stopping rule.

### 4.2 A2 - memoryless retry
- Test: stall-inducing lesion chase; compare renewal vs saturation.
- Predeclare model and decision boundary.

### 4.3 Corrected two-chase +/- DNA trap
- R10: old inversion was algebraically vacuous; do **not** use m/c alone as proof.
- Require independent stalled-population readout (e.g., single-molecule or trap-resolved intermediate count).
- Keep per-band densitometry (Gate 3).

## 5. Computational closure completed in-sandbox

- WP55: 8 candidates modeled, restrained-minimized, geometry/contact checked.
- WP56: gap closure matrix.
- WP57 AF job package: FASTA + TEN sequence + AF-Multimer job manifest.
- Remaining computational but external: AF-Multimer/ESMFold with weights, Multigraft/Rosetta/MODELLER scaffold search, FEP/MM-GBSA after validated pose.

## 6. What cannot be honestly marked SOLVED here

P11, P12, P13 kinetic half, G1, G2, G4 material, G5 full experimental execution, and any cure claim. This package makes them executable; execution requires wet lab.
