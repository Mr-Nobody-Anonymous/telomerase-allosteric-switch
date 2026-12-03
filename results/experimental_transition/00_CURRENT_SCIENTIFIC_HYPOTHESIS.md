# 00 — Current Scientific Hypothesis

**Status:** `IN_PROGRESS` (audit/reconciliation)  
**Date:** 2026-11-26  
**Branch:** `arena/f88d046f-telomerase-allosteric-switch` @ `69f17c8`

## Purpose

Reconcile the active scientific hypotheses before any experimental spend. This repository contains **two related but distinct workstreams**. Their evidence must not be combined.

## Workstream A — TPP1–TERT affinity/processivity mechanism (README/main programme)

**Hypothesis family (current, per README/WP22+):** TPP1 stimulation of human telomerase repeat-addition processivity is investigated through primer-retention/affinity/processivity models; the original mechanical allosteric-switch framing has been retracted/refined.

**Claim status (from repo ledgers):**

| Claim | Status | Evidence |
|---|---|---|
| Original TEN–TPP1–TRAP clamp hypothesis | `REFUTED` / retracted | README, `results/solve/RETRACTIONS.md` |
| Proposed K757A breakthrough | `REFUTED` / superseded | README |
| ANM coupling result | `INCONCLUSIVE` | README |
| Any molecular mechanism experimentally demonstrated | `NOT_TESTED` | README states no molecular mechanism experimentally demonstrated |
| M5 as stated mechanism | `REFUTED` | `results/solve/STATUS_LEDGER.md`, WP45/WP46 |
| P(any of M1–M6) outcome framing | `SUPPORTED` as computed framing only | WP46; not experimental evidence |

**Next useful step (per README):** measure actual per-band densitometry from an existing gel, rather than running another simulation.

## Workstream B — C6/C9/C1 peptide-scaffold/competitor program (WP55–WP60 solve track)

**Hypothesis (computational, unvalidated):** Designed TPP1-derived/TEL-patch competitor candidates (C6 bound-frame minidomain, C9 bound-frame edit, C1 graft, others) may hold geometry and bind the TERT TEN/TEL-patch interface, potentially disrupting recruitment/processivity.

**Claim status:**

| Claim | Status | Evidence |
|---|---|---|
| C6/C9/C1 are computationally plausible candidates | `SUPPORTED` (computational screening only) | `results/solve/WP55_SOLVE_DESIGNS.md`, `WP60_FIX_PARTIALS.md`; not binding evidence |
| C9 fixes C8 apo epitope mismatch in bound frame | `SUPPORTED` (geometry computation) | C9 epitope RMSD 0.346 Å vs 7TRE; 2.4 Å clearance; 1 clash <2.5 Å |
| C6/C9/C1 bind telomerase | `NOT_TESTED` | No MST/SPR/ITC/Kd/IC50/ΔG |
| Any candidate inhibits telomerase function | `NOT_TESTED` | No TRAP/direct extension |
| Any candidate acts by proposed mechanism | `NOT_TESTED` | No A1/A2/two-chase |
| Any candidate is a drug/therapeutic lead | `REFUTED` as claim; `NOT_TESTED` as therapeutic hypothesis | No evidence chain; P15 no validated TEL-patch orthosteric small molecule found |

## Decision rule

- **Do not synthesize/order candidates for Workstream B** until the active hypothesis is explicitly selected and G1 control validation is feasible.
- **Do not combine** Workstream A mechanism evidence with Workstream B candidate evidence.
- **Do not promote** any claim from `SUPPORTED (computational)` to `SUPPORTED (experimental)` without measured experimental evidence.
- Any therapeutic claim is out of scope until Milestones 1–5 have evidence.

## Recommendation

Maintain two separate, explicitly labeled evidence tracks. If resources are limited, prioritize Workstream A's existing-data audit (per-band densitometry / existing gel) before new Workstream B synthesis spend, because it may resolve mechanism ambiguity with lower cost.
