# Workstream A — Final Baseline Report

**Status:** `IN_PROGRESS` (computational baseline only)  
**Date:** 2026-11-26

## Decision
**INCONCLUSIVE / BLOCKED FOR EXPERIMENTAL MECHANISM CLAIM.** Existing computational checks are partially reproducible, but available in-repo data are insufficient to distinguish H1–H4. No mechanism is experimentally validated.

## What was reproduced
- `pytest tests/test_paper_manuscript.py -q`: **29 passed**.
- `python paper/make_figures.py`: **6 figures generated**.
- `python scripts/mechanism_classification_checks.py`: exit 0; full valid JSON in `results/causality/classification_checks.json` (stdout preview intentionally truncated).

## Data audit
- `data/external/tesmer2023/` contains transcribed/derived CSVs and manifest, **not confirmed raw gel images/per-band densitometry**. Raw-gel quantitative reanalysis: `BLOCKED_NO_RAW_DATA`.

## Mechanism identifiability
Competing models H1–H4 remain unresolved. Product-length distributions alone cannot uniquely establish microscopic mechanism under the stated model; independent kinetic/retention measurements are required.

## Next steps
1. Obtain/confirm raw gel images, lane maps, band assignments, replicates for Tesmer 2023 or equivalent dataset.
2. Fix/validate `mechanism_classification_checks.py` structured output.
3. Predeclare H1–H4 distinguishing predictions before any new experiment.
4. Seek telomerase biochemistry collaborator for independent kinetic/chase measurements.
