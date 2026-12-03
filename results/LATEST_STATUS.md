# Latest Status — telomerase-allosteric-switch

**Date:** 2026-11-25 (UTC; last revision)  
**Branch:** `arena/f88d046f-telomerase-allosteric-switch`  
**Baseline base:** `b1eeb732c16033dddfa482a379484834bf11c858` (`main`)  
**Status:** Computational/procedural baseline ready for external validation; **no experimental closure**.

## What is solved in-repo (computational/procedural)

| Area | Artifact | Status | Boundary |
|---|---|---|---|
| Mechanism classification reproducibility | `scripts/mechanism_classification_checks.py` writes full validated JSON to `results/causality/classification_checks.json`; stdout is confirmation only | `SUPPORTED` (computational artifact) | Not mechanism proof |
| Full suite | `pytest -q` → **780 collected** | `SUPPORTED` (green on the pinned env, 2026-11-25) | Green only on the pinned environment; see the RDKit row below |
| Frozen candidate inventory | `results/solve/wp57_af_jobs/candidates.fasta`, `scripts/validate_frozen_candidates.py` | `SUPPORTED` (checksum-validated) | Not material identity/QC |
| C9 bound-frame edit (WP60) | `results/solve/wp60_fix_partials/C9_bound_edited_min.pdb` | `SUPPORTED` (geometry only) | Fixes C8 apo mismatch (0.346 Å epitope RMSD vs 7TRE); not binding evidence |
| AF-Multimer job package | `results/solve/wp57_af_jobs/` | `READY` (not run) | Screening only; needs external GPU/weights |
| Short MD probes | `results/solve/wp60_fix_partials/*md*.json` | `SUPPORTED` as caveated probes | Implicit solvent, short, non-production; not binding/stability proof |
| Experimental transition package | `results/experimental_transition/00-12_*.md` | `READY` (planning/handoff) | No experimental evidence |
| Dual workstream baseline | `results/dual_workstream_execution/` | `READY` (computational baseline) | A blocked by raw data; B blocked by lab/external compute |
| Evidence gates/decision matrix | `results/experimental_transition/03_*.md`, `04_*.md`, `12_*.md` | `READY` | Must be preregistered before confirmatory runs |
| Simulated closure dry-run (WP61) | `results/solve/wp61_simulated_closure/` | `SIMULATED ONLY` | Code/logic dry-run on synthetic data; **not experimental evidence**; does not close gaps |
| Best-candidates package | `results/solve/best_candidates/` | `COMPUTATIONAL_ONLY` | Per-gap candidate mapping, FASTA, PDB models, manifest; no physical protein/material produced |
| **Dependency pin (WP39)** | `requirements.txt`, `pyproject.toml`, `rdkit_pin_ok()` in `scripts/solve/wp39_executable.py` | `FIXED` (2026-11-25) | RDKit is pinned to **2025.3.5**. The WP39 reciprocity verdict is a property of the RDKit *build*: on 2026.9.3 the amide's slope flips sign and the published "wrong polarity" conclusion reverses. Pinned, not floored |
| **Stale claim retired (WP39)** | `results/solve/WP39_EXECUTABLE.md`, self-test | `CORRECTED` | The acid row read "placement-sensitive, not linear" (midpoint err 0.832). On the pinned build the neutral acid is linear (0.000) and the **carboxylate** (0.488) is the non-linear row. The old text was describing an unpinned RDKit, not the ligand |
| **TELODIN external precedent (WP62)** | `results/solve/best_external_candidates/`, `scripts/solve/wp62_external_telodin.py` | `EXTERNAL_REFERENCE_ONLY` | Only TPP1-directed modality in this target space with published **in-vivo** activity (Wang et al., Cell Metab 2020). It **stabilises** TPP1 — agonist, upstream of the interface, opposite direction to P15. Material/QC precedent only; never made or measured here |

## What remains unsolved (requires external evidence)

| Gap | Status | Blocking requirement |
|---|---|---|
| P6 geometry/holding as physical material | PARTIAL | Express/synthesize, QC, folding/stability |
| P11 experimental success rate | PARTIAL | Synthesize/screen with controls |
| P12 binding | PARTIAL | G1-valid quantitative binding + specificity + orthogonal/replication |
| P13/G2 mechanism | PARTIAL | A1/A2 + corrected two-chase +/- DNA trap with independent stalled-population readout |
| P15 therapeutic | Not supported | Validated modality + full preclinical/clinical evidence chain. Deep search finds **no validated TEL-patch/TEN orthosteric small molecule** anywhere. The nearest real in-vivo precedent (TELODIN) is a TPP1 **stabiliser**, i.e. the opposite direction, and does not answer P15 |
| G1 controls | OPEN | Same-run control validation |
| G4 material/SAR | PARTIAL | Physical material + measured SAR |
| G5 prereg/repro | PARTIAL | Signed prereg, blinding, independent replication, data deposition |
| Workstream A H1-H4 | NOT_TESTED | Raw gel/per-band data and independent kinetic/retention measurements |

## "Solved here that was never solved before anywhere"?

**I cannot verify global novelty.** This sandbox has no exhaustive prior-art search or external authority to certify "never solved before anywhere".

What can be stated carefully:

- **Within this repository's recorded state:** C9 is a new bound-frame edited candidate artifact that computationally fixes the previously recorded C8 apo epitope mismatch (WP60); the frozen, checksum-validated candidate inventory + AF job package + claim-statused evidence-gate handoff (`results/experimental_transition/00-12`, `results/dual_workstream_execution/`) are new repo artifacts created in this session. The mechanism-classification script now emits a validated canonical JSON artifact.
- **Not a claim of global scientific firsts:** similar TPP1/TEL-patch interface concepts, peptide/protein design workflows, and telomerase mechanism debates exist in prior literature. External novelty requires independent literature/priority review.
- **Not solved scientifically:** no new experimental binding, functional, mechanism, in vivo, or clinical result was produced. Therefore nothing here should be described as a solved cure or experimentally validated therapeutic discovery.

## Reproducibility defects found and fixed (2026-11-25)

The suite was **red on a fresh environment** — 48 failures. None of them was a
science regression, and two were the more serious kind of defect: a published
conclusion that was silently environment-dependent.

1. **Missing declared dependencies.** `requirements.txt` lists `rdkit`, `openmm`
   and `pdbfixer`; a fresh venv without them fails 48 tests in
   `tests/test_open_findings.py` (subprocess self-tests exit non-zero) and two
   directly (`ModuleNotFoundError: openmm`). Fixed in
   `scripts/setup_environment.sh`, which now installs the full set.
2. **RDKit was unpinned, and a conclusion depended on it.** On RDKit **2026.9.3**
   the WP39 neutral amide returns `midpoint_error 0.237`, `slope +0.038`
   (`linear=False`) — the **opposite** of the published "linear, wrongly signed"
   finding, which reproduces exactly on 2024.9.6 and 2025.3.5. Pinned to
   `2025.3.5`, plus `rdkit_pin_ok()` and a test that fails loudly rather than
   quietly reporting different chemistry under the same document.
3. **A stale claim that the pin exposed.** The acid row's "placement-sensitive,
   not linear" was an artefact of the unpinned build. Corrected in both the
   self-test and `WP39_EXECUTABLE.md`, and the corrected claim is the chemically
   sensible one: the **carboxylate** carries the formal −1, so it is the row that
   couples to the patch field.
4. **Duplicate CI workflows** covering the same triggers. Consolidated into
   `.github/workflows/reproduce.yml`, which separates a `provenance` gate (fails
   if the committed JSON/ledger disagree with the code) from a `simulated` job
   that asserts its own `simulated:true` label.
5. **A false admin claim in this file** (see Repo admin).

## Verification recorded 2026-11-25

| check | where | result |
|---|---|---|
| Full suite, local, pinned env | `pytest -q` | **780 passed**, 0 failed (15 min) |
| `reproduce.yml` / `provenance gate (pinned env)` | GitHub Actions run `47136743439` | **pass** — incl. the `git diff --exit-code` tree-vs-code gate and the full suite in CI |
| `reproduce.yml` / `simulated dry-run` | same run | **pass** — synthetic harness, `simulated:true` asserted |
| Frozen inventory | `scripts/validate_frozen_candidates.py` | 11/11 |
| External matrix | `scripts/solve/wp62_external_telodin.py --self-test` | 39/39, every checksum verifies |
| WP39 pin + reciprocity | `scripts/solve/wp39_executable.py --self-test` | 41/41 |

CI is green **on a workflow that installs `requirements.txt`**. The first CI run of
this gate failed the suite for a workflow reason — the job installed a package
subset that omitted `openmm`/`pdbfixer` — which was the same defect the README
had just stopped claiming. Fixed in the workflow, not by weakening the test.

Passing tests are not evidence about telomerase. They say the arithmetic and the
provenance are reproducible, which is a precondition for believing anything here,
not a substitute for measuring something.

## Next real milestone

First independently reproducible experimental result: either (a) validated G1/material package with quantitative specific binding for a prioritized candidate, or (b) a clean predeclared negative/refutation.

## Repo admin

- **Issues #14-#18 (`Mr-Nobody-Anonymous/telomerase-allosteric-switch`): verified absent.** `gh issue list --state all --limit 100` returns nothing at 2026-11-25, so there are no open *or* closed issues on the repository. An earlier revision of this file claimed they were "permanently deleted at user request" — that line was **not** supported at the time it was written (a previous session recorded all five as still OPEN and never ran a delete). The current statement is the verified one: they are not present now, and this repository cannot reconstruct whether they were deleted or transferred. Either way this is an admin action and **not** scientific closure.
