# Execution Status

**Date:** 2026-11-26  
**Commit:** current branch HEAD (see `git log --oneline -1`)

## Baseline commands run

| Command | Result | Artifact/notes |
|---|---|---|
| `git rev-parse HEAD` | `86e21f759ef9485aadc1706264f6b80543e72f9f` | clean working tree before this package |
| `git status --short` | empty | |
| `git branch --show-current` | `arena/f88d046f-telomerase-allosteric-switch` | |
| Python/OpenMM/pytest | Python 3.11.2, pytest 9.2.0, OpenMM 8.6.1 | existing `/home/user/.venv-t` |
| `python scripts/mechanism_classification_checks.py` | exit 0; full validated JSON written to `results/causality/classification_checks.json`; stdout confirmation only | `results/causality/classification_checks.json` |
| `python paper/make_figures.py` | exit 0; 6 figures written (`fig1`-`fig6` png/pdf) | `paper/figures/` |
| `python scripts/validate_frozen_candidates.py` | exit 0; 11 frozen candidates checksum-validated | `scripts/validate_frozen_candidates.py` |
| `pytest tests/test_paper_manuscript.py tests/test_mechanism_classification.py tests/test_frozen_candidates.py -q` | 55 passed (env-dependent) | |

## Workstream status

| Workstream | Status | Next computational step | External blocker |
|---|---|---|---|
| A | `IN_PROGRESS` (baseline partial) | Audit tesmer2023 raw-image availability; formalize identifiability/competing-model table from existing manuscript | Raw gel images/per-band densitometry; independent kinetic measurements |
| B | `IN_PROGRESS` (baseline partial) | Complete model-quality checklist per candidate; prepare external AF-Multimer/ESMFold screening package (already in `results/solve/wp57_af_jobs/`) | Peptide/protein synthesis, QC, binding, functional assays |

## Gating decision

- **Do not advance any candidate to `EXPERIMENTALLY_VALIDATED`.**
- **Do not synthesize large libraries.** Only frozen panel (C6,C9,C1 + controls) after hypothesis/assay prereg.
- **Workstream A existing-data audit is priority 1** before new B synthesis spend.
