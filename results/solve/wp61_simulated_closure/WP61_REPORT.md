# WP61 — Simulated Closure Package (Design/Code/Simulation)

> **SYNTHETIC ONLY.** All outputs in `simulated_data/` are generated with fixed random seed for code/logic dry-run. **No experimental evidence.** Passing a simulated gate does **not** solve P6/P11/P12/P13/G1/G2/G4/G5/P15.

## What was built

| Component | Path | Purpose | Real evidence? |
|---|---|---|---|
| External AF script template | `af_scripts/run_colabfold_external.sh` | Run AF-Multimer/ColabFold externally on frozen job package | No - not run |
| Gate thresholds template | `protocols/gates.json` | Predeclared decision thresholds for analysis code | No - template |
| Simulation+analysis code | `analysis/simulate_and_evaluate.py` | Generates synthetic binding/function/mechanism data and evaluates gates | No - synthetic |
| Synthetic binding data | `simulated_data/binding_simulated.json` | Dry-run MST/SPR-shaped data | **NO - SIMULATED** |
| Synthetic function data | `simulated_data/function_simulated.json` | Dry-run TRAP/function data | **NO - SIMULATED** |
| Synthetic mechanism data | `simulated_data/mechanism_simulated.json` | Dry-run A1/A2/two-chase data | **NO - SIMULATED** |
| Synthetic gate evaluation | `simulated_data/gate_evaluation_simulated.json` | Dry-run decision logic | **NO - SIMULATED** |

## Simulated dry-run result (NOT REAL)

The synthetic run produced `ADVANCE_SIMULATED_ONLY` for C6/C9/NATIVE_TEL and `HOLD/STOP_SIMULATED` for C1/SCRAMBLE. **This only validates that the code can apply the gate logic to data.** It does not indicate real binding, function, mechanism, or therapeutic value.

## Still unsolved in reality

- AF-Multimer not run (no GPU/weights).
- No synthesized/expressed/QC'd material.
- No measured binding/function/mechanism.
- No preregistered experimental execution.
- No in vivo/clinical/cure evidence.

## Honest conclusion

WP61 delivers **code and simulated dry-runs** for the validation pipeline. It does **not** close experimental gaps.
