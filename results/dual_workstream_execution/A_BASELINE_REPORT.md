# A Baseline Report — Workstream A (TPP1–TERT affinity/processivity)

**Date:** 2026-11-26 | **Commit:** `86e21f7` | **Status:** `IN_PROGRESS / BLOCKED_NO_RAW_DATA`

## Actual baseline results
- `pytest tests/test_paper_manuscript.py -q`: **29 passed** (1.57s).
- `python paper/make_figures.py`: **exit 0**, 6 figures written.
- `python scripts/mechanism_classification_checks.py`: **exit 0** but captured output is **invalid/truncated JSON** (3001 bytes, ends mid-field `residual_at_P_sta`). See `workstream_A/mechanism_classification_checks.out.json`.

## Data audit
- `data/external/tesmer2023/` contains transcribed/derived CSVs (`fig3b/3c/3e`) + manifest/README; **no confirmed raw gel images/per-band densitometry**. Raw-gel quantitative reanalysis: `BLOCKED_NO_RAW_DATA`.

## Mechanism status
H1–H4 (activity, retention, RAP, mixed) remain **NOT_TESTED**. Product-length distributions alone are not identifying under the stated model; independent kinetic/retention measurements required.

## Detailed artifacts
- `workstream_A/00_hypothesis.md` through `07_experimental_requirements.md`, `FINAL_REPORT.md`
- `shared/CLAIM_LEDGER.md`, `shared/REPRODUCIBILITY.md`
