# Workstream A — Processivity / Existing-Data Analysis

**Status:** `BLOCKED_NO_RAW_DATA` for raw-gel reanalysis; `IN_PROGRESS` for computational reproducibility checks.

## What was run
- `python scripts/mechanism_classification_checks.py` — exit 0. Full valid JSON at `results/causality/classification_checks.json` (copied to `workstream_A/mechanism_classification_checks.out.json`); script stdout preview is intentionally truncated to 3000 chars.
- `python paper/make_figures.py` — exit 0, 6 figures generated.
- `pytest tests/test_paper_manuscript.py -q` — 29 passed.

## What can be concluded now
- Existing manuscript/test harness for mechanism classification is partially reproducible in this environment (tests pass; figure generation works).
- Mechanism-classification full JSON output verified valid; stdout truncation is script formatting, not data loss.

## What cannot be concluded
- No raw per-band gel densitometry reanalysis performed (raw images not confirmed in repo).
- No mechanism (H1-H4) can be established or rejected from current in-sandbox evidence.
