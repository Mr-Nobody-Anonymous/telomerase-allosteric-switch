# Rigorous Candidate Evaluation (Computational/Reference Only)

> **WARNING:** "PASS_SIMULATED" = synthetic WP61 dry-run only. "PASS_COMPUTATIONAL" = geometry/model checks only. No real experimental evidence.

## Internal candidates

### C6_TPP1_mini_7TRE_160_220 (COMPUTATIONAL_ONLY)
- **P6:** PASS_COMPUTATIONAL — bound-frame reference geometry; 10ps MD probe; AF job ready | *no physical material/binding*
- **P12:** PASS_SIMULATED — kd_sim=2.5uM; orth_sim=3.1uM; K78E_fold_sim=8.0 | *SYNTHETIC DATA - no real binding*
- **P11:** PASS_SIMULATED — stim_inhib_sim=53.55%; basal_sim=4.38% | *SYNTHETIC DATA - no real function*
- **P13:** PASS_SIMULATED — A1=pass; A2=pass; two_chase=pass | *SYNTHETIC DATA - no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** PASS_SIMULATED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

### C9_bound_edited (COMPUTATIONAL_ONLY)
- **P6:** PASS_COMPUTATIONAL — epitope RMSD 0.346A vs 7TRE; clearance 2.4A; 1 clash <2.5A; 20ps MD probe; AF job ready | *no physical material/binding*
- **P12:** PASS_SIMULATED — kd_sim=1.8uM; orth_sim=2.2uM; K78E_fold_sim=7.2 | *SYNTHETIC DATA - no real binding*
- **P11:** PASS_SIMULATED — stim_inhib_sim=53.42%; basal_sim=4.01% | *SYNTHETIC DATA - no real function*
- **P13:** PASS_SIMULATED — A1=pass; A2=pass; two_chase=pass | *SYNTHETIC DATA - no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** PASS_SIMULATED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

### C1_graft_GGGGG (COMPUTATIONAL_ONLY)
- **P6:** WEAK_COMPUTATIONAL — graft model; 30ps MD drift 9.66A last | *ordering/holding risk; no binding*
- **P12:** FAIL_SIMULATED — kd_sim=25.0uM; orth_sim=30.0uM; K78E_fold_sim=1.5 | *SYNTHETIC DATA - no real binding*
- **P11:** FAIL_SIMULATED — stim_inhib_sim=4.73%; basal_sim=3.72% | *SYNTHETIC DATA - no real function*
- **P13:** FAIL_SIMULATED — A1=fail; A2=fail; two_chase=fail | *SYNTHETIC DATA - no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** PASS_SIMULATED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

### C5_cyc_disulfide_GGGGG (CHEMISTRY_UNVALIDATED)
- **P6:** FAIL_UNVALIDATED_CHEMISTRY — RDKit embed only | *CYX/Amber templating failed; no validated cyclic model*
- **P12:** NOT_TESTED —  | *no simulated row; no real binding*
- **P11:** NOT_TESTED —  | *no simulated row; no real function*
- **P13:** NOT_TESTED —  | *no simulated row; no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** NOT_TESTED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

### NATIVE_TEL_positive_control (CONTROL_NOT_TESTED)
- **P6:** N/A_CONTROL — control sequence | *not a P6 scaffold candidate*
- **P12:** PASS_SIMULATED — kd_sim=0.8uM; orth_sim=0.9uM; K78E_fold_sim=10.0 | *SYNTHETIC DATA - no real binding*
- **P11:** PASS_SIMULATED — stim_inhib_sim=60.0%; basal_sim=3.0% | *SYNTHETIC DATA - no real function*
- **P13:** PASS_SIMULATED — A1=pass; A2=pass; two_chase=pass | *SYNTHETIC DATA - no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** PASS_SIMULATED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

### SCRAMBLE_negative_control (CONTROL_NOT_TESTED)
- **P6:** N/A_CONTROL — control sequence | *not a P6 scaffold candidate*
- **P12:** FAIL_SIMULATED — kd_sim=200.0uM; orth_sim=250.0uM; K78E_fold_sim=1.0 | *SYNTHETIC DATA - no real binding*
- **P11:** FAIL_SIMULATED — stim_inhib_sim=2.0%; basal_sim=1.0% | *SYNTHETIC DATA - no real function*
- **P13:** FAIL_SIMULATED — A1=fail; A2=fail; two_chase=fail | *SYNTHETIC DATA - no real mechanism*
- **P15:** NOT_SOLVED — no validated therapeutic evidence | *screening candidate only; no drug/cure claim*
- **G1:** PASS_SIMULATED — NATIVE_TEL/SCRAMBLE controls defined | *control execution not done in lab*
- **G2:** PROTOCOL_READY — A1/A2 predeclared in WP57 | *not executed*
- **G4:** PARTIAL_COMPUTATIONAL — sequence defined; checksum frozen; AF job ready | *no physical material/QC/SAR*
- **G5:** PARTIAL_PROCESS — prereg template; CI dry-run workflow | *no signed prereg, no replication, no deposition*
- **Real experimental:** NOT_TESTED

## External references

### EXT_IMETELSTAT_GRN163L (EXTERNAL_CLINICAL_REFERENCE)
- **P6:** N/A — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **P12:** N/A — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **P11:** BENCHMARK_ONLY — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **P13:** N/A — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **P15:** CLINICAL_BENCHMARK — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **G1:** N/A — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **G2:** N/A — Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface. | *Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.*
- **G4:** N/A —  | *external reference*
- **G5:** N/A —  | *external reference*
- **Real experimental:** EXTERNAL_REFERENCE_ONLY

### EXT_BIBR1532 (EXTERNAL_PRECLINICAL_REFERENCE)
- **P6:** N/A — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **P12:** N/A — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **P11:** BENCHMARK_ONLY — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **P13:** N/A — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **P15:** PRECLINICAL_BENCHMARK_WRONG_SITE — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **G1:** N/A — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **G2:** N/A — Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site). | *Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.*
- **G4:** N/A —  | *external reference*
- **G5:** N/A —  | *external reference*
- **Real experimental:** EXTERNAL_REFERENCE_ONLY

### EXT_TPP1_TEL_PATCH_NATIVE (EXTERNAL_BIOLOGICAL_REFERENCE)
- **P6:** REFERENCE_PASS — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **P12:** REFERENCE_SUPPORT — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **P11:** N/A — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **P13:** N/A — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **P15:** N/A — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **G1:** REFERENCE — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **G2:** N/A — Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with. | *Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.*
- **G4:** N/A —  | *external reference*
- **G5:** N/A —  | *external reference*
- **Real experimental:** EXTERNAL_REFERENCE_ONLY

### EXT_TPP1_OB_DOMINANT_NEGATIVE (EXTERNAL_LITERATURE_PRECEDENT)
- **P6:** N/A — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **P12:** REFERENCE_SUPPORT — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **P11:** REFERENCE_SUPPORT — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **P13:** N/A — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **P15:** N/A — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **G1:** N/A — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **G2:** N/A — Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models. | *Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.*
- **G4:** N/A —  | *external reference*
- **G5:** N/A —  | *external reference*
- **Real experimental:** EXTERNAL_REFERENCE_ONLY

### EXT_LATRICK_CECH_TWO_CHASE (EXTERNAL_PROTOCOL_REFERENCE)
- **P6:** N/A — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **P12:** N/A — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **P11:** N/A — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **P13:** PROTOCOL_REFERENCE — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **P15:** N/A — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **G1:** N/A — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **G2:** PROTOCOL_REFERENCE — Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design. | *Protocol reference only; must be adapted and preregistered with independent stalled-population readout.*
- **G4:** N/A —  | *external reference*
- **G5:** N/A —  | *external reference*
- **Real experimental:** EXTERNAL_REFERENCE_ONLY

## Best candidate/reference per gap (rigorous, caveated)

- **P6:** C9_bound_edited, C6_TPP1_mini_7TRE_160_220, EXT_TPP1_TEL_PATCH_NATIVE (reference)
- **P12:** C9_bound_edited, C6_TPP1_mini_7TRE_160_220, EXT_TPP1_OB_DOMINANT_NEGATIVE (precedent)
- **P11:** C9_bound_edited, C6_TPP1_mini_7TRE_160_220, EXT_TPP1_OB_DOMINANT_NEGATIVE (precedent)
- **P13:** EXT_LATRICK_CECH_TWO_CHASE (protocol reference), WP57 A1/A2/two-chase protocol
- **P15:** EXT_IMETELSTAT_GRN163L (clinical benchmark, wrong target for TEL-patch), EXT_BIBR1532 (wrong-site benchmark), C6/C9 (unvalidated screening only)
- **G1:** NATIVE_TEL_positive_control, SCRAMBLE_negative_control
- **G2:** WP57 A1/A2 protocol, EXT_LATRICK_CECH_TWO_CHASE (reference)
- **G4:** C6/C9/C1 panel + controls (computational inventory)
- **G5:** WP57 prereg/replication template + CI dry-run
