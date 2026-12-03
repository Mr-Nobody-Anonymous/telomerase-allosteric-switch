# Workstream A — Data Inventory

**Status:** `IN_PROGRESS`

## External/bench data

| Path | Format | Origin | Condition/contents | Replicates | Raw? | Supports quantitative conclusion? |
|---|---|---|---:|---|---|---|
| `data/external/tesmer2023/README.md` | MD | Transcribed source-data notes | Fig 3 source data context | n/a | No | Context only |
| `data/external/tesmer2023/SOURCE_MANIFEST.csv` | CSV | Local manifest | file hashes, upstream retrievability, replicate semantics | see rows | Metadata | Provenance only |
| `data/external/tesmer2023/fig3b_processivity_plusPT.csv` | CSV | Transcribed from Tesmer 2023 Fig 3B/PT (per header) | Processivity of IFD-TRAP mutants +POT1-TPP1 | n=3 independent experiments (per manifest) | No (transcribed derived values) | Limited: extracted numeric values; not raw gel image/per-band densitometry |
| `data/external/tesmer2023/fig3c_activity_plusPT.csv` | CSV | Transcribed from Fig 3C/PT | Activity ratio normalized to WT within each experiment | n=3 | No | Limited; derived/normalized |
| `data/external/tesmer2023/fig3e_motif3n_activity.csv` | CSV | Transcribed from Fig 3E | Motif3N activity | per file | No | Limited |

## Structural data

| Path | Format | Origin | Notes | Raw/experimental? |
|---|---|---|---|---|
| `data/raw/7TRE.cif` | mmCIF | RCSB deposit | TERT+TPP1 context used in repo | Deposited structure; treat per resolution/validation |
| `data/raw/7TRD.cif` | mmCIF | RCSB deposit | TPP1-free/apo comparison used in repo | Deposited structure |
| `data/raw/7TRC.cif`, `7TRF.cif` | mmCIF | RCSB deposits | Related structures | Deposited structures |
| `data/raw/2I46.cif` | mmCIF | RCSB deposit | TPP1 OB domain | Deposited structure |

## Existing analysis outputs

| Path | Type | Status |
|---|---|---|
| `scripts/mechanism_classification_checks.py` | Script | Runs; exit 0; output captured as invalid/truncated JSON (3001 bytes) — reproducibility issue |
| `paper/make_figures.py` | Script | Runs; generated 6 figures |
| `tests/test_paper_manuscript.py` | Tests | 29 passed |

## Blocking gap
No raw gel images/per-band lane quantitation files confirmed. Workstream A quantitative reanalysis of raw gels is `BLOCKED_NO_RAW_DATA` until original images/lanes/band assignments/replicates are obtained.
