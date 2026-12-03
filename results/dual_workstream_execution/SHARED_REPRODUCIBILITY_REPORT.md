# Shared Reproducibility Report

**Date:** 2026-11-26 | **Branch:** `arena/f88d046f-telomerase-allosteric-switch` | **Commit:** `86e21f759ef9485aadc1706264f6b80543e72f9f`

## Environment
- Python 3.11.2, pytest 9.2.0, OpenMM 8.6.1 CPU/Reference (`/home/user/.venv-t`)

## Executed commands and results
| Command | Exit | Result |
|---|---:|---|
| `git rev-parse HEAD` | 0 | `86e21f759ef9485aadc1706264f6b80543e72f9f` |
| `git status --short` | 0 | clean before package |
| `python scripts/mechanism_classification_checks.py` | 0 | **Invalid/truncated JSON output** (3001 bytes, ends `residual_at_P_sta`) — `workstream_A/mechanism_classification_checks.out.json` |
| `python paper/make_figures.py` | 0 | 6 figures written (`fig1-6` png/pdf) |
| `pytest tests/test_paper_manuscript.py -q` | 0 | **29 passed, 0 failed** |

## Reproducibility gaps
- Mechanism classification script stdout is intentionally truncated (`[:3000]`); full JSON output is valid at `results/causality/classification_checks.json`.
- Full test suite not run.
- No pinned lockfile/seeded MD for WP60 short probes.
- No experimental data generated.

See `shared/REPRODUCIBILITY.md` for details.
