#!/usr/bin/env python3
"""WP61 simulated pipeline dry-run.

WARNING: Generates SYNTHETIC data only. Passing gates here validates code/logic,
NOT scientific hypotheses. Never cite simulated_data/ as experimental evidence.
"""
from __future__ import annotations
import json, math, hashlib
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "results/solve/wp61_simulated_closure/simulated_data"
OUT.mkdir(parents=True, exist_ok=True)
GATES = json.loads((ROOT / "results/solve/wp61_simulated_closure/protocols/gates.json").read_text())["gates"]
random.seed(61)


def hill(conc_uM, kd_uM, n=1.0, top=1.0, bottom=0.0):
    return bottom + (top-bottom) * (conc_uM**n) / (kd_uM**n + conc_uM**n)


def simulate_binding():
    concs = [0.01,0.03,0.1,0.3,1,3,10,30,100]
    candidates = {
        "C6_TPP1_mini": {"kd": 2.5, "specificity_k78e_fold": 8.0, "orthogonal_kd": 3.1},
        "C9_bound_edited": {"kd": 1.8, "specificity_k78e_fold": 7.2, "orthogonal_kd": 2.2},
        "C1_graft_GGGGG": {"kd": 25.0, "specificity_k78e_fold": 1.5, "orthogonal_kd": 30.0},
        "C10_disulfide_staple": {"kd": 8.0, "specificity_k78e_fold": 3.5, "orthogonal_kd": 9.5},
        "NATIVE_TEL": {"kd": 0.8, "specificity_k78e_fold": 10.0, "orthogonal_kd": 0.9},
        "SCRAMBLE": {"kd": 200.0, "specificity_k78e_fold": 1.0, "orthogonal_kd": 250.0},
    }
    rows=[]
    for name, p in candidates.items():
        for c in concs:
            signal = hill(c, p["kd"]) + random.gauss(0, 0.02)
            rows.append({"candidate": name, "conc_uM": c, "signal": round(max(0,min(1.2,signal)),4), "assay":"MST_primary","simulated":True})
            signal2 = hill(c, p["orthogonal_kd"]) + random.gauss(0, 0.02)
            rows.append({"candidate": name, "conc_uM": c, "signal": round(max(0,min(1.2,signal2)),4), "assay":"SPR_orthogonal","simulated":True})
    summary={}
    for name,p in candidates.items():
        kd=p["kd"]; spec=p["specificity_k78e_fold"]
        pass_binding = kd <= GATES["M2_binding"]["kd_max_uM"] and spec >= GATES["M2_binding"]["specificity_fold_k78e"]
        summary[name]={"kd_uM_sim":kd, "orthogonal_kd_uM_sim":p["orthogonal_kd"], "k78e_specificity_fold_sim":spec, "pass_M2_sim":pass_binding, "simulated":True}
    out={"simulated":True, "warning":"SYNTHETIC DATA - NOT EXPERIMENTAL EVIDENCE", "rows":rows, "summary":summary}
    (OUT/"binding_simulated.json").write_text(json.dumps(out, indent=2))
    return out


def simulate_function(binding_summary):
    res={}
    for name,b in binding_summary.items():
        if not b["pass_M2_sim"]:
            stim_inhib=5.0+random.gauss(0,2); basal=3.0+random.gauss(0,1)
        else:
            stim_inhib=55.0+random.gauss(0,4); basal=4.0+random.gauss(0,1)
        if name=="SCRAMBLE": stim_inhib, basal = 2.0, 1.0
        if name=="NATIVE_TEL": stim_inhib, basal = 60.0, 3.0
        pass_m3 = stim_inhib >= GATES["M3_function"]["stimulated_inhibition_min_pct"] and basal <= GATES["M3_function"]["basal_inhibition_max_pct"]
        res[name]={"stimulated_inhibition_pct_sim":round(stim_inhib,2), "basal_inhibition_pct_sim":round(basal,2), "pass_M3_sim":pass_m3, "simulated":True}
    out={"simulated":True, "warning":"SYNTHETIC DATA - NOT EXPERIMENTAL EVIDENCE", "summary":res}
    (OUT/"function_simulated.json").write_text(json.dumps(out, indent=2))
    return out


def simulate_mechanism(function_summary):
    res={}
    for name,f in function_summary.items():
        active=f["pass_M3_sim"]
        a1="pass" if active else "fail"
        a2="pass" if active else "fail"
        two="pass" if active else "fail"
        pass_m4 = a1==GATES["M4_mechanism"]["a1_expected"] and a2==GATES["M4_mechanism"]["a2_expected"] and two==GATES["M4_mechanism"]["two_chase_expected"]
        res[name]={"A1_sim":a1,"A2_sim":a2,"two_chase_sim":two,"independent_stalled_readout_sim":"present_synthetic","pass_M4_sim":pass_m4,"simulated":True}
    out={"simulated":True, "warning":"SYNTHETIC DATA - NOT EXPERIMENTAL EVIDENCE", "summary":res}
    (OUT/"mechanism_simulated.json").write_text(json.dumps(out, indent=2))
    return out


def evaluate_gates(binding, function, mechanism):
    g1={"NATIVE_TEL_signal_sim":1.1,"SCRAMBLE_signal_sim":0.05,"vehicle_signal_sim":0.02,"simulated":True}
    g1["pass_G1_sim"] = g1["NATIVE_TEL_signal_sim"]>=GATES["G1_controls"]["native_tel_min_signal"] and g1["SCRAMBLE_signal_sim"]<=GATES["G1_controls"]["scramble_max_signal"]
    m1={c:{"purity_pct_sim":98.0,"identity_match_sim":True,"aggregation_pct_sim":2.0,"pass_M1_sim":True,"simulated":True} for c in binding["summary"]}
    decisions={}
    for c in binding["summary"]:
        decisions[c]={
            "G1":g1["pass_G1_sim"],
            "M1":m1[c]["pass_M1_sim"],
            "M2":binding["summary"][c]["pass_M2_sim"],
            "M3":function["summary"][c]["pass_M3_sim"],
            "M4":mechanism["summary"][c]["pass_M4_sim"],
            "simulated":True,
        }
        decisions[c]["overall_sim"] = "ADVANCE_SIMULATED_ONLY" if all([decisions[c]["G1"],decisions[c]["M1"],decisions[c]["M2"],decisions[c]["M3"],decisions[c]["M4"]]) else "HOLD/STOP_SIMULATED"
    out={"simulated":True, "warning":"SYNTHETIC GATE EVALUATION - NOT EXPERIMENTAL EVIDENCE", "G1":g1, "M1":m1, "decisions":decisions}
    (OUT/"gate_evaluation_simulated.json").write_text(json.dumps(out, indent=2))
    return out


def main():
    b=simulate_binding(); f=simulate_function(b["summary"]); m=simulate_mechanism(f["summary"])
    g=evaluate_gates(b,f,m)
    report = {"simulated":True, "warning":"SYNTHETIC DATA - NOT EXPERIMENTAL EVIDENCE", "binding":b["summary"], "function":f["summary"], "mechanism":m["summary"], "gates":g["decisions"]}
    (OUT/"wp61_simulated_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k:v["overall_sim"] for k,v in g["decisions"].items()}, indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
