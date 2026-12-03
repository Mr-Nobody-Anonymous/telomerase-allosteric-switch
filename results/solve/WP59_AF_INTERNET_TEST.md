# WP59 - Unsolved gaps: internet + AlphaFold DB + structural tests

> **Boundary:** This is a computational/protocol pass. I searched the internet and used AlphaFold DB released proteins/structures. I ran local OpenMM/gemmi tests. I did **not** synthesize, bind, assay, or clinically validate anything. No "solved/curative/perfect" claim is made.

## 1) Internet / literature / structure search (targeted)

| Question | Finding | Source (web search) | Status impact |
|---|---|---|---|
| Validated small-molecule binder at TPP1 TEL patch? | **No validated TEL-patch small molecule found.** BIBR1532 targets TERT catalytic site, not TPP1-TEN interface; imetelstat is oligonucleotide. "TPP-1" (MedChemExpress) is PD-L1 inhibitor - name collision. | MedChemExpress TPP-1 page; Nat Commun 2026 telomerase structures/BIBR1532 context; general search | P15 remains **SOLVED-negative for orthosteric peptide-as-is / no validated small-molecule TEL-patch hit found**. |
| Validated stapled peptide for exact TPP1 E168/E169/E171/E215 - TERT K78/R132 interface? | **No exact-interface validated stapled peptide found.** Stapled peptides are established for other PPIs, but not this exact interface in searched literature. | General stapled-peptide PPI search; no direct hit | C1/C5 remain computational hypotheses requiring synthesis+binding. |
| TPP1 OB dominant-negative / recruitment blocker prior art? | **Yes.** TPP1 OB-fold dominant-negative sequestration blocks telomerase recruitment/telomere maintenance in cells. | Zhong et al. Cell 2012; Nandakumar et al. Nature 2012; Grill et al. Life Sci Alliance 2023; Zhu et al. J Cancer Res Clin Oncol 2019; patent WO2014022823A2 | Supports C6 modality class; does **not** provide a new validated binder with Kd for our exact candidates. |
| Newer cryo-EM structures with TPP1? | **Yes.** 9SHZ/9SI0/9SHY (2026, Balch et al., *Nat Commun* 17:1847; PDB 9SHZ/EMD-54921) are catalytic-core telomerase structures; 9SHZ entity list includes TPP1 (Adrenocortical dysplasia protein homolog). 7QXA/7QXB (2022, Sekne et al., Science) already in use. | RCSB/PDB header fetch, Nat Commun 2026 refs | Use 9SHZ/7QXA as next design/validation references; full 9SHZ coordinates not downloaded in sandbox due TLS/network constraints. |
| AlphaFold DB released proteins for TPP1/TERT? | **Yes.** AFDB v6 has TPP1 (Q96AP0, ACD_HUMAN) and TERT (O14746, TERT_HUMAN) monomer predictions. | AlphaFold DB API | Used below for confidence/structural test. |
| De novo binder design tools? | BindCraft/RFdiffusion/ProteinMPNN/AlphaFold-Multimer workflows are relevant for de novo/miniprotein binders. | BindCraft Nature 2025; RFdiffusion; AF-Multimer papers | Not executable here (no model weights/GPU). Job/package path remains external compute. |

## 2) AlphaFold DB released proteins tested

### TPP1 (UniProt Q96AP0, AF-Q96AP0-F1-model_v6)
- Global pLDDT: **62.34** (low/medium overall; disordered regions expected)
- pLDDT fractions: very low 0.389, low 0.179, confident 0.225, very high 0.207
- Key region mean pLDDT (from AFDB confidence JSON):
  - **NOB 92-105:** 93.57 (very high)
  - **OB 90-250:** 74.36 (mixed/confident on core)
  - **TEL patch 166-172:** 69.69 (moderate)
  - **TEL patch 210-215:** 59.37 (low-moderate)
  - **Residue-level:** E166 56.88, L167 69.06, S168 71.94, L169 73.00, S170 73.25, Q171 71.25, L172 72.44; R210 63.31, C211 56.31, K212 60.31, A213 64.38, T214 58.12, G215 53.81

**Interpretation:** AFDB TPP1 monomer has confident OB core but **moderate/low confidence at TEL-patch loops**, consistent with interface/loop flexibility and the apo-vs-bound conformational issue. This supports P6: loop conformation is not reliably "binding-ready" in monomer prediction.

### TERT (UniProt O14746, AF-O14746-F1-model_v6)
- Global pLDDT: **80.19** (high overall, with lower-confidence flexible regions)
- Relevant as TEN-domain binding partner context; full TERT-TEN/TPP1 interface still requires complex structure (7QXA/9SHZ) rather than isolated AF monomers.

## 3) Structural tests run locally

| Test | Result | Meaning |
|---|---:|---|
| 2I46 (apo TPP1 OB) vs 7TRE (bound) epitope CA RMSD (166-172,210-215) | **2.481 Å** (n=13) | Apo/bound TEL-patch conformation differs materially. |
| 2I46 vs 7TRE OB 90-220 CA RMSD | **2.042 Å** (n=131) | Whole OB moves/rearranges; DE-loop/TEL-patch region contributes. |
| C8_fixed (AF/apo-frame edited minidomain) epitope CA RMSD vs 7TRE | **2.574 Å** (n=13) | C8 edit did not fix bound-epitope conformation; it remains apo-like. |

Files: `results/solve/wp59_af_test/wp59_structure_compare.json`.

## 4) Candidate handling after AF/internet/test pass

| Candidate | Action | Test result | Verdict |
|---|---|---|---|
| **C6 TPP1_mini_7TRE_160_220** | Keep as best P6 scaffold hypothesis (bound frame). | Prior WP55: epitope RMSD 0.000 Å to bound frame, clearance 2.32 Å; WP58 short MD 10ps mean 3.41 Å (non-production). | **Best computational scaffold hypothesis; untested binder.** |
| **C8_fixed** (2I46 161-218, THR164K/GLN205K, minimized) | Built and compared to 7TRE. | Epitope RMSD 2.574 Å vs 7TRE; apo conformation problem remains. | **Not binding-ready; needs bound-state/AF-Multimer/repacking.** |
| **C5 disulfide** | Attempted proper CYX disulfide formation in OpenMM. | Failed due terminal CYX template handling; proxy harmonic restraint attempt also hit CYS/HG template mismatch. | **Cyclization chemistry/conformation not validated here; requires proper capped CYX modeling or synthesis.** |
| **C1 GGGGG graft** | Prior best ordering-measured graft. | WP58 short MD 20ps mean 1.991 Å; still ordering-limited per WP51. | **Baseline graft hypothesis.** |

## 5) Unsolved gaps - honest status

| Gap | Internet/AF/test gain | Status | What would actually solve it |
|---|---|---|---|
| **P6 ordering/scaffold** | Confirmed apo/bound epitope RMSD 2.48 Å; AFDB TEL patch low-moderate pLDDT; C6 remains best bound-frame scaffold. | **PARTIAL** | AF-Multimer/ESMFold/Boltz complex prediction + binder design (BindCraft/RFdiffusion/ProteinMPNN) on external compute, then expression/purification/binding. |
| **P12 binding** | No public validated TEL-patch binder with Kd found; AFDB/9SHZ structures provide better targets. | **PARTIAL** | Real binding assay (MST/SPR/ITC) with NATIVE_TEL positive control and K78E specificity. |
| **P15 drug** | No validated small-molecule TEL-patch binder found; BIBR1532 wrong site. | **SOLVED negative for orthosteric small-molecule-as-is** | Different modality or new validated pocket/chemotype with full preclinical/clinical evidence. |
| **P11 success rate** | Prior art shows dominant-negative works in cells but not our candidate series. | **PARTIAL** | Synthesize/test candidate panel; measure hit rate with controls. |
| **P13 mechanism** | Latrick & Cech 2010 gives chase/processivity prior art; repo A1/A2/two-chase design remains. | **PARTIAL** | A1/A2 and corrected two-chase +/- DNA trap with independent stalled-population readout. |
| **G1 positive control** | Native TPP1/TEL controls are established in literature. | **OPEN (execution)** | Run NATIVE_TEL + SCRAMBLE in same assay plate. |
| **G2 A1/A2** | Predeclared in WP57 protocol; no new execution. | **OPEN (execution)** | Run preregistered A1/A2. |
| **G3 formal** | Already closed. | **CLOSED** | None. |
| **G4 material/SAR** | C8_fixed adds cleaner edited model but not made material. | **PARTIAL** | Synthesize/express/purify/QC and measure SAR. |
| **G5 prereg/process** | Protocol package exists. | **PARTIAL** | Sign prereg, blind, deposit data, independent replication. |

## 6) Next external-compute commands (not run here)

```bash
# ColabFold/AF-Multimer (external GPU)
colabfold_batch --model-type alphafold2_multimer_v3 \
  results/solve/wp57_af_jobs/candidates.fasta \
  results/solve/wp59_af_test/af_multimer_out
```

Use 9SHZ/7QXA as structural references; prioritize C6 + C1 + NATIVE_TEL + SCRAMBLE. Do not treat AF ipTM/pLDDT as binding evidence.

**Bottom line:** I used internet search and AlphaFold DB released proteins (Q96AP0, O14746) and tested structures locally. The key unsolved gaps remain experimentally blocked: no validated TEL-patch small molecule, no synthesized/tested binder, no kinetics, no clinical evidence. The best computational path is C6 (bound-frame minidomain) + AF-Multimer external screening + G1-controlled binding assays.
