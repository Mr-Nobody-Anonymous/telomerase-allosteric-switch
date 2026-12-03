#!/usr/bin/env python3
"""Rigorous COMPUTATIONAL/REFERENCE evaluation only. No experimental evidence."""
import json, hashlib, os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def load(p): return json.loads((ROOT/p).read_text())

best=load('results/solve/best_candidates/manifest.json')
ext=load('results/solve/best_external_candidates/external_candidates.json')
sim=load('results/solve/wp61_simulated_closure/simulated_data/gate_evaluation_simulated.json')
bind=load('results/solve/wp61_simulated_closure/simulated_data/binding_simulated.json')
func=load('results/solve/wp61_simulated_closure/simulated_data/function_simulated.json')
mech=load('results/solve/wp61_simulated_closure/simulated_data/mechanism_simulated.json')

# rigorous criteria
criteria={
 'P6': ['geometry_preserved','md_probe_present','af_job_ready','no_unvalidated_chemistry','not_experimental'],
 'P12':['g1_control_logic','sim_binding_pass','specificity_signal_sim','orthogonal_sim','not_experimental'],
 'P11':['sim_function_pass','basal_selectivity_sim','not_experimental'],
 'P13':['protocol_defined','sim_mechanism_pass','independent_readout_declared','not_experimental'],
 'P15':['clinical_or_preclinical_reference','right_target_for_gap','not_cure_claim'],
 'G1':['positive_control_defined','negative_control_defined','run_invalidation_defined'],
 'G2':['a1_a2_predeclared','falsification_logic'],
 'G4':['sequence_defined','checksum_frozen','material_qc_defined'],
 'G5':['prereg_defined','replication_defined','deposition_defined'],
}

# internal candidates
internal=[]
for c in best['candidates']:
    cid=c['id']
    sim_name={'C6_TPP1_mini_7TRE_160_220':'C6_TPP1_mini','C9_bound_edited':'C9_bound_edited','C1_graft_GGGGG':'C1_graft_GGGGG','NATIVE_TEL_positive_control':'NATIVE_TEL','SCRAMBLE_negative_control':'SCRAMBLE'}.get(cid)
    b=bind['summary'].get(sim_name) if sim_name else None
    f=func['summary'].get(sim_name) if sim_name else None
    m=mech['summary'].get(sim_name) if sim_name else None
    g=sim['decisions'].get(sim_name,{}) if sim_name else {}
    row={'id':cid,'type':'internal','status':c['status']}
    # P6
    if cid=='C9_bound_edited':
        row['P6']={'score':'PASS_COMPUTATIONAL','evidence':['epitope RMSD 0.346A vs 7TRE','clearance 2.4A','1 clash <2.5A','20ps MD probe','AF job ready'],'caveat':'no physical material/binding'}
    elif cid=='C6_TPP1_mini_7TRE_160_220':
        row['P6']={'score':'PASS_COMPUTATIONAL','evidence':['bound-frame reference geometry','10ps MD probe','AF job ready'],'caveat':'no physical material/binding'}
    elif cid=='C1_graft_GGGGG':
        row['P6']={'score':'WEAK_COMPUTATIONAL','evidence':['graft model','30ps MD drift 9.66A last'],'caveat':'ordering/holding risk; no binding'}
    elif cid=='C5_cyc_disulfide_GGGGG':
        row['P6']={'score':'FAIL_UNVALIDATED_CHEMISTRY','evidence':['RDKit embed only'],'caveat':'CYX/Amber templating failed; no validated cyclic model'}
    else:
        row['P6']={'score':'N/A_CONTROL','evidence':['control sequence'],'caveat':'not a P6 scaffold candidate'}
    # P12
    if b:
        row['P12']={'score':'PASS_SIMULATED' if b['pass_M2_sim'] else 'FAIL_SIMULATED','evidence':[f"kd_sim={b['kd_uM_sim']}uM",f"orth_sim={b['orthogonal_kd_uM_sim']}uM",f"K78E_fold_sim={b['k78e_specificity_fold_sim']}"],'caveat':'SYNTHETIC DATA - no real binding'}
    else:
        row['P12']={'score':'NOT_TESTED','evidence':[],'caveat':'no simulated row; no real binding'}
    # P11
    if f:
        row['P11']={'score':'PASS_SIMULATED' if f['pass_M3_sim'] else 'FAIL_SIMULATED','evidence':[f"stim_inhib_sim={f['stimulated_inhibition_pct_sim']}%",f"basal_sim={f['basal_inhibition_pct_sim']}%"],'caveat':'SYNTHETIC DATA - no real function'}
    else:
        row['P11']={'score':'NOT_TESTED','evidence':[],'caveat':'no simulated row; no real function'}
    # P13
    if m:
        row['P13']={'score':'PASS_SIMULATED' if m['pass_M4_sim'] else 'FAIL_SIMULATED','evidence':[f"A1={m['A1_sim']}",f"A2={m['A2_sim']}",f"two_chase={m['two_chase_sim']}"],'caveat':'SYNTHETIC DATA - no real mechanism'}
    else:
        row['P13']={'score':'NOT_TESTED','evidence':[],'caveat':'no simulated row; no real mechanism'}
    # P15
    row['P15']={'score':'NOT_SOLVED','evidence':['no validated therapeutic evidence'],'caveat':'screening candidate only; no drug/cure claim'}
    # G1
    row['G1']={'score':'PASS_SIMULATED' if g.get('G1') else 'NOT_TESTED','evidence':['NATIVE_TEL/SCRAMBLE controls defined'],'caveat':'control execution not done in lab'}
    # G2
    row['G2']={'score':'PROTOCOL_READY','evidence':['A1/A2 predeclared in WP57'],'caveat':'not executed'}
    # G4
    row['G4']={'score':'PARTIAL_COMPUTATIONAL','evidence':['sequence defined','checksum frozen','AF job ready'],'caveat':'no physical material/QC/SAR'}
    # G5
    row['G5']={'score':'PARTIAL_PROCESS','evidence':['prereg template','CI dry-run workflow'],'caveat':'no signed prereg, no replication, no deposition'}
    row['real_experimental']='NOT_TESTED'
    internal.append(row)

# external
external=[]
for c in ext['candidates']:
    cid=c['id']
    row={'id':cid,'type':'external','status':c['status']}
    row['P6']={'score':'REFERENCE_PASS' if 'TEL_PATCH' in cid else 'N/A','evidence':[c['rationale']],'caveat':c['caveats']}
    row['P12']={'score':'REFERENCE_SUPPORT' if 'TEL_PATCH' in cid or 'DOMINANT_NEGATIVE' in cid else 'N/A','evidence':[c['rationale']],'caveat':c['caveats']}
    row['P11']={'score':'REFERENCE_SUPPORT' if 'DOMINANT_NEGATIVE' in cid else ('BENCHMARK_ONLY' if 'IMETELSTAT' in cid or 'BIBR1532' in cid else 'N/A'),'evidence':[c['rationale']],'caveat':c['caveats']}
    row['P13']={'score':'PROTOCOL_REFERENCE' if 'LATRICK' in cid else 'N/A','evidence':[c['rationale']],'caveat':c['caveats']}
    row['P15']={'score':'CLINICAL_BENCHMARK' if 'IMETELSTAT' in cid else ('PRECLINICAL_BENCHMARK_WRONG_SITE' if 'BIBR1532' in cid else 'N/A'),'evidence':[c['rationale']],'caveat':c['caveats']}
    row['G1']={'score':'REFERENCE' if 'TEL_PATCH' in cid else 'N/A','evidence':[c['rationale']],'caveat':c['caveats']}
    row['G2']={'score':'PROTOCOL_REFERENCE' if 'LATRICK' in cid else 'N/A','evidence':[c['rationale']],'caveat':c['caveats']}
    row['G4']={'score':'N/A','evidence':[],'caveat':'external reference'}
    row['G5']={'score':'N/A','evidence':[],'caveat':'external reference'}
    row['real_experimental']='EXTERNAL_REFERENCE_ONLY'
    external.append(row)

report={'warning':'COMPUTATIONAL/REFERENCE ONLY. SIMULATED scores are synthetic. No experimental evidence.', 'internal':internal, 'external':external}
(OUT/'rigorous_eval.json').write_text(json.dumps(report, indent=2))

# markdown
lines=['# Rigorous Candidate Evaluation (Computational/Reference Only)','','> **WARNING:** "PASS_SIMULATED" = synthetic WP61 dry-run only. "PASS_COMPUTATIONAL" = geometry/model checks only. No real experimental evidence.','','## Internal candidates','']
for r in internal:
    lines.append(f"### {r['id']} ({r['status']})")
    for gap in ['P6','P12','P11','P13','P15','G1','G2','G4','G5']:
        g=r[gap]
        lines.append(f"- **{gap}:** {g['score']} — {'; '.join(g['evidence']) if g['evidence'] else ''} | *{g['caveat']}*")
    lines.append(f"- **Real experimental:** {r['real_experimental']}")
    lines.append('')
lines.append('## External references')
lines.append('')
for r in external:
    lines.append(f"### {r['id']} ({r['status']})")
    for gap in ['P6','P12','P11','P13','P15','G1','G2','G4','G5']:
        g=r[gap]
        lines.append(f"- **{gap}:** {g['score']} — {'; '.join(g['evidence']) if g['evidence'] else ''} | *{g['caveat']}*")
    lines.append(f"- **Real experimental:** {r['real_experimental']}")
    lines.append('')

# best-per-gap
best_per_gap={
 'P6':['C9_bound_edited','C6_TPP1_mini_7TRE_160_220','EXT_TPP1_TEL_PATCH_NATIVE (reference)'],
 'P12':['C9_bound_edited','C6_TPP1_mini_7TRE_160_220','EXT_TPP1_OB_DOMINANT_NEGATIVE (precedent)'],
 'P11':['C9_bound_edited','C6_TPP1_mini_7TRE_160_220','EXT_TPP1_OB_DOMINANT_NEGATIVE (precedent)'],
 'P13':['EXT_LATRICK_CECH_TWO_CHASE (protocol reference)','WP57 A1/A2/two-chase protocol'],
 'P15':['EXT_IMETELSTAT_GRN163L (clinical benchmark, wrong target for TEL-patch)','EXT_BIBR1532 (wrong-site benchmark)','C6/C9 (unvalidated screening only)'],
 'G1':['NATIVE_TEL_positive_control','SCRAMBLE_negative_control'],
 'G2':['WP57 A1/A2 protocol','EXT_LATRICK_CECH_TWO_CHASE (reference)'],
 'G4':['C6/C9/C1 panel + controls (computational inventory)'],
 'G5':['WP57 prereg/replication template + CI dry-run'],
}
lines.append('## Best candidate/reference per gap (rigorous, caveated)')
lines.append('')
for k,v in best_per_gap.items():
    lines.append(f"- **{k}:** {', '.join(v)}")
(OUT/'RIGOROUS_EVAL.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in best_per_gap.items()}))
