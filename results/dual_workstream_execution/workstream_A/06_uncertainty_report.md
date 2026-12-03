# Workstream A — Uncertainty Report

**Status:** `IN_PROGRESS`

| Uncertainty | Impact | Current handling | Resolution |
|---|---|---|---|
| No raw gel images/per-band densitometry | Cannot independently reanalyze processivity distributions | Marked `BLOCKED_NO_RAW_DATA` | Obtain original images/metadata/replicates |
| Mechanism identifiability (H1-H4) | Different mechanisms can yield similar observables | Explicit competing-model table; no mechanism promoted | Independent kinetic/chase/retention measurements |
| Mechanism-classification stdout truncation | Minor audit confusion if stdout captured instead of file | Full JSON verified at `results/causality/classification_checks.json` | Use file output as canonical artifact |
| Transcribed Tesmer CSVs are derived | Limited evidentiary value | Treated as extracted data, not raw measurements | Trace to upstream source data/raw images |
| Structural models != binding/mechanism | Overinterpretation risk | Strict claim-status labels | Experimental validation |
