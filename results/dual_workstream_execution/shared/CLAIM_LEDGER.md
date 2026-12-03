# Shared Claim Ledger

| claim_id | workstream | claim | evidence_type | source_file | analysis_script | result | uncertainty | status | independent_review |
|---|---|---|---|---|---|---|---|---|---|
| A-001 | A | Manuscript tests pass in current env | computational test | `tests/test_paper_manuscript.py` | `pytest tests/test_paper_manuscript.py -q` | 29 passed | env-specific | `SUPPORTED` (computational) | `NOT_TESTED` |
| A-002 | A | Mechanism classification script produces full valid JSON output | computational repro | `scripts/mechanism_classification_checks.py`, `results/causality/classification_checks.json` | same | exit 0; full valid JSON (11622 bytes); stdout preview truncated by design | minor stdout formatting | `SUPPORTED` (computational artifact) | `NOT_TESTED` |
| A-003 | A | Raw gel per-band densitometry available in repo | data audit | `data/external/tesmer2023/` | manual audit | CSVs present; raw gels not confirmed | may exist externally | `REFUTED` (in-repo raw gels) | `NOT_TESTED` |
| A-004 | A | H1-H4 mechanism identified | mechanism | - | - | no | identifiability + no independent kinetics | `NOT_TESTED` | `NOT_TESTED` |
| B-001 | B | C9 fixes C8 apo epitope mismatch in bound frame | computational geometry | `results/solve/WP60_FIX_PARTIALS.md` | WP60 scripts | 0.346 Å epitope RMSD vs 7TRE | no binding evidence | `SUPPORTED` (geometry only) | `NOT_TESTED` |
| B-002 | B | C6/C9/C1 bind telomerase | binding | - | - | no data | high | `NOT_TESTED` | `NOT_TESTED` |
| B-003 | B | C5 is a validated cyclic candidate | chemistry/model | `results/solve/wp60_fix_partials/C5_cyclic_rdkit.pdb` | WP60 | Amber CYX templating failed | chemistry unvalidated | `REFUTED` (as validated) | `NOT_TESTED` |
| B-004 | B | Any candidate is therapeutically validated | therapeutic | - | - | no data | maximal | `REFUTED` (as claim) | `NOT_TESTED` |
