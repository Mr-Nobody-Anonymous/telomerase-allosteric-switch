# Shared Data Provenance

**Date:** 2026-11-26

## Rule

Every scientific claim in dual-workstream reports must be traceable to a source file, script, or external reference. Computed outputs are not experimental measurements.

## Key inputs

| Asset | Path | Type | Workstream | Notes |
|---|---|---|---|---|
| Tesmer 2023 extracted CSVs | `data/external/tesmer2023/fig3b_processivity_plusPT.csv`, `fig3c_activity_plusPT.csv`, `fig3e_motif3n_activity.csv` | Extracted/derived tabular data | A | Not raw gel images; provenance per `data/external/tesmer2023/README.md` and `SOURCE_MANIFEST.csv` |
| Tesmer source manifest | `data/external/tesmer2023/SOURCE_MANIFEST.csv` | Metadata | A | Audit for raw-image availability |
| Raw structures | `data/raw/7TRE.cif`, `7TRD.cif`, `7TRC.cif`, `7TRF.cif`, `2I46.cif` (+ validation files) | Experimental structures/models as deposited | A,B | Use deposit resolution/validation; do not treat proximity as binding proof |
| Candidate FASTA | `results/solve/wp57_af_jobs/candidates.fasta` | Computational design sequences | B | Frozen inventory; checksums in `workstream_B/01_candidate_inventory.md` |
| AF job package | `results/solve/wp57_af_jobs/af_multimer_jobs.json`, FASTAs | Computational job spec | B | Not run in sandbox |
| WP55-WP60 models/summaries | `results/solve/wp55_models/`, `wp60_fix_partials/`, `WP55_*.md/json/csv`, `WP60_*.md` | Computational outputs | B | Screening only |
| Mechanism checks script | `scripts/mechanism_classification_checks.py` | Code | A | Reproduced; output file truncated/invalid JSON (see reproducibility) |
| Manuscript tests | `tests/test_paper_manuscript.py` | Code | A | 29 passed |

## Provenance gaps

- No raw gel images/per-band densitometry confirmed in `data/external/tesmer2023/` (CSVs present; raw images not present).
- No physical material QC, binding, or functional raw data.
- AF-Multimer/ESMFold predictions not generated.
