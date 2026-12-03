# Shared Reproducibility

**Date:** 2026-11-26

## Environment

| Component | Value |
|---|---|
| Branch | `arena/f88d046f-telomerase-allosteric-switch` |
| Baseline commit | `86e21f759ef9485aadc1706264f6b80543e72f9f` |
| Python | 3.11.2 (`/home/user/.venv-t/bin/python`) |
| pytest | 9.2.0 |
| OpenMM | 8.6.1 CPU/Reference |

## Commands executed

```bash
git rev-parse HEAD
git status --short
git branch --show-current
/home/user/.venv-t/bin/python --version
/home/user/.venv-t/bin/python -m pytest --version
/home/user/.venv-t/bin/python -c "import openmm; print(openmm.__version__)"
/home/user/.venv-t/bin/python scripts/mechanism_classification_checks.py > results/dual_workstream_execution/workstream_A/mechanism_classification_checks.out.json 2>&1; echo EXIT:$?
/home/user/.venv-t/bin/python paper/make_figures.py
/home/user/.venv-t/bin/python -m pytest tests/test_paper_manuscript.py -q
```

## Results

- `mechanism_classification_checks.py`: **exit 0**. Full valid JSON written to `results/causality/classification_checks.json` (11622 bytes); stdout preview intentionally truncated by script (`[:3000]`). Canonical artifact: `results/causality/classification_checks.json`.
- `paper/make_figures.py`: **exit 0**, wrote 6 PNG/PDF figures.
- `tests/test_paper_manuscript.py`: **29 passed, 0 failed** (1.57s).

## Gaps

- Full `pytest -q` not run (time/resource scope); only manuscript tests run.
- No pinned environment lockfile added in this pass.
- MD scripts in WP60 do not fix random seeds for velocities; short MD is non-deterministic.
