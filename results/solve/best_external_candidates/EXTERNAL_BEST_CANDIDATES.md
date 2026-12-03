# Best External Candidates/References by Gap (deep-search addendum)

> **Boundary:** External literature references; not experimentally validated by this repo. Computational/simulated tests only.

## Candidates

### EXT_IMETELSTAT_GRN163L
- **Best for:** P15, P11_benchmark, G1_assay_benchmark
- **Class/modality:** Oligonucleotide telomerase inhibitor (hTR template antagonist) / 13-mer N3'-P5' thio-phosphoramidate oligonucleotide, 5' palmitoyl
- **Sequence/SMILES/ref:** `TAGGGTTAGACAA (nucleobase sequence; chemical backbone/modification required for activity)`
- **Provenance:**
  - Lennox et al. Clin Transl Sci 2024 (mechanism/review)
  - FDA approval for LR-MDS with transfusion-dependent anemia (2024)
- **Rationale:** Best validated clinical telomerase-targeting therapeutic; directly inhibits telomerase by binding hTR template. Different target/site than TEL-patch recruitment interface.
- **Caveats:** Not a TEL-patch/TEN recruitment inhibitor; hematologic toxicity; disease-specific indication; not a cure; sequence alone is not the active drug product.
- **Status:** EXTERNAL_CLINICAL_REFERENCE
- **`sha256_16`:** `cf6f69bd11c34beb` (of the sequence/reference string)

### EXT_BIBR1532
- **Best for:** P15_benchmark, P11_benchmark
- **Class/modality:** Small-molecule telomerase inhibitor (hTERT catalytic site, FVYL pocket) / Small molecule
- **Sequence/SMILES/ref:** `CC(/C=C(\C(=O)Nc1ccccc1C(=O)O)c2ccc3ccccc3c2)C`
- **Provenance:**
  - Pascolo et al./Damm et al. early reports; Guterres & Villanueva 2020; Sekaran et al. Nat Chem Biol 2026 cryo-EM structures (BIBR1532 binding)
- **Rationale:** Best-characterized direct small-molecule telomerase enzymatic inhibitor; useful negative/orthogonal benchmark for TEL-patch recruitment hypothesis (wrong site).
- **Caveats:** Binds hTERT FVYL pocket, not TPP1 TEL-patch/TEN recruitment interface; poor drug-like/solubility properties noted historically; not a TEL-patch recruitment solution.
- **Status:** EXTERNAL_PRECLINICAL_REFERENCE
- **`sha256_16`:** `14dcf77817c94545` (of the sequence/reference string)

### EXT_TPP1_TEL_PATCH_NATIVE
- **Best for:** P6_reference, P12_reference, G1_reference
- **Class/modality:** Native TPP1 TEL-patch interface (biological reference) / Protein-protein interface
- **Sequence/SMILES/ref:** `TPP1 OB/TEL-patch (E168/E169/E171/E215/L210 region) interacting with TERT TEN (K78/R132 etc.)`
- **Provenance:**
  - Nandakumar et al. Nature 2012; Zhong et al. Cell 2012; Schmidt et al. Genes Dev 2014; Grill et al. 2018; Sekne et al. Science 2022 7TRE context
- **Rationale:** Best-validated external biological reference for recruitment interface; defines the target C6/C9 aim to engage/compete with.
- **Caveats:** Not a therapeutic candidate; interface is PPI; direct small-molecule targeting challenging.
- **Status:** EXTERNAL_BIOLOGICAL_REFERENCE
- **`sha256_16`:** `fed8a75bb6635e11` (of the sequence/reference string)

### EXT_TPP1_OB_DOMINANT_NEGATIVE
- **Best for:** P11_reference, P12_reference, P13_reference
- **Class/modality:** Dominant-negative/competition TPP1 OB-fold construct (literature precedent) / Protein construct / genetic dominant negative
- **Sequence/SMILES/ref:** `TPP1 OB-fold domain construct (literature; exact construct varies by study)`
- **Provenance:**
  - Zhong et al. Cell 2012; Zhu et al. 2019 (TPP1 OB inhibits recruitment in lung cancer cells); Bisht et al. Nat Commun 2026 (TPP1 required for telomerase recruitment in vivo)
- **Rationale:** Best external precedent that disrupting TPP1 recruitment interface can reduce telomerase recruitment/activity in cellular models.
- **Caveats:** Construct-level precedent, not an optimized drug; delivery/therapeutic translation unresolved; not the same as C6/C9.
- **Status:** EXTERNAL_LITERATURE_PRECEDENT
- **`sha256_16`:** `235dca80b0bab077` (of the sequence/reference string)

### EXT_LATRICK_CECH_TWO_CHASE
- **Best for:** P13, G2
- **Class/modality:** Mechanism assay reference (pulse-chase/two-chase processivity) / Experimental protocol reference
- **Sequence/SMILES/ref:** `N/A (protocol reference)`
- **Provenance:**
  - Latrick & Cech EMBO J 2010; Zaug et al.; repo WP57 protocol package
- **Rationale:** Best external reference for distinguishing processivity/recruitment/retention effects; informs corrected two-chase +/- DNA trap design.
- **Caveats:** Protocol reference only; must be adapted and preregistered with independent stalled-population readout.
- **Status:** EXTERNAL_PROTOCOL_REFERENCE
- **`sha256_16`:** `87ab9b4f4605d856` (of the sequence/reference string)

### EXT_TELODIN_FBW7_PEPTIDE
- **Best for:** P15_in_vivo_precedent, G4_material_precedent, P6_in_vivo_precedent
- **Class/modality:** Peptidomimetic TPP1 stabiliser - FBW7 WD40 beta-strand-7 mimetic (TELODIN); blocks stress-induced TPP1 ubiquitination/degradation / Synthetic peptide; cell-penetrating TAT47-57 fusion; retro-inverso (all-D) versions reported
- **Sequence/SMILES/ref:** `SRNGTEET (ST8, minimal 8-mer); YGRKKRRQRRRGSRNGTEETK (YK21, TAT-fused 21-mer)`
- **Provenance:**
  - Wang L, Chen R, Li G, Wang Z, Liu J, Liang Y, Liu J-P. FBW7 mediates senescence and pulmonary fibrosis through telomere uncapping. Cell Metab 2020;32(5):860-877.e9. doi:10.1016/j.cmet.2020.10.004
  - STAR Protoc 2021;2(3):100620 - TIF-assay screen that identified TELODIN; ST8 named as the 8-mer active truncation
  - WO2019134574A1 - peptide family, YK21/DYK21/DKY21/ST8 designations
  - 2026 extensions: hepatic fibrosis (PMID 42873809); hair regeneration (PMID 42663085)
- **Rationale:** The only TPP1-directed modality in this programme's target space with published in-vivo activity, and therefore the material/QC bar a TPP1-directed peptide is actually held to. It acts UPSTREAM of the TEL-patch/TEN interface and in the AGONIST direction (it stabilises TPP1, increasing telomerase recruitment), so it informs P15/G4 without answering the interface question.
- **Caveats:** NOT a TEL-patch/TEN interface ligand and NOT a test of the interface hypothesis in this repository. Mechanism is TPP1 stabilisation, not interface blockade; direction is pro-recruitment, i.e. opposite to the anti-telomerase goal of P15. In-vivo evidence is mouse and preclinical; there is no oncology indication and it is not a cure. The sequence alone is not the active product (TAT fusion and/or retro-inverso chemistry is part of it). Not in this repo's frozen inventory; never made or measured here.
- **Status:** EXTERNAL_PRECLINICAL_INVIVO_PRECEDENT
- **`sha256_16`:** `f32c32acab6cf188` (of the sequence/reference string)

## Per-gap assessment matrix

| id | P6 | P11 | P12 | P13 | P15 | G1 | G2 | G4 | G5 |
|---|---|---|---|---|---|---|---|---|---|
| EXT_IMETELSTAT_GRN163L | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | EXTERNAL_CLINICAL_BENCHMARK (hTR target; FDA-approved for LR-MDS; not TEL-patch; not cure) | BENCHMARK_REFERENCE (assay-dependent; not G1 control for TEL-patch recruitment assay) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED |
| EXT_BIBR1532 | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | EXTERNAL_PRECLINICAL_BENCHMARK (hTERT FVYL pocket; wrong site for TEL-patch) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED |
| EXT_TPP1_TEL_PATCH_NATIVE | REFERENCE_PASS (biological target definition; not a tested candidate) | NOT_APPLICABLE/NOT_TESTED | REFERENCE_PASS (biological target definition; not a tested candidate) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED |
| EXT_TPP1_OB_DOMINANT_NEGATIVE | NOT_APPLICABLE/NOT_TESTED | EXTERNAL_PRECEDENT_SUPPORT (literature; not this repo experimental result) | EXTERNAL_PRECEDENT_SUPPORT (literature; not this repo experimental result) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED |
| EXT_LATRICK_CECH_TWO_CHASE | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | PROTOCOL_REFERENCE_PASS (design reference; no execution) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | PROTOCOL_REFERENCE_PASS (design reference; no execution) | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED |
| EXT_TELODIN_FBW7_PEPTIDE | EXTERNAL_INVIVO_REFERENCE (TPP1 protein is stabilised in vivo; does not measure TEL-patch geometry and cannot) | EXTERNAL_INVIVO_PRECEDENT (functional TPP1 stabilisation and recruitment in mice - the AGONIST direction) | NOT_APPLICABLE/NOT_TESTED (no direct TEL-patch binding measurement; peptide acts via FBW7, not at the interface) | NOT_APPLICABLE/NOT_TESTED (no processivity/two-chase readout) | EXTERNAL_PRECLINICAL_INVIVO_PRECEDENT - mouse pulmonary fibrosis and hair regeneration via TPP1 stabilisation; pro-recruitment, not an inhibitor; not anti-cancer; not a cure | NOT_APPLICABLE/NOT_TESTED | NOT_APPLICABLE/NOT_TESTED | MATERIAL_PRECEDENT (synthesised at 95% purity, dosed in vivo - the reachable QC bar for any TPP1-directed peptide here) | NOT_APPLICABLE/NOT_TESTED |

_Rows: 6. Every `real_experimental_status` in this file is `EXTERNAL_REFERENCE_ONLY`: no experiment in this table was run by this repository._
