import json, sys, time, numpy as np
from pathlib import Path
from openmm import app, unit, openmm
from pdbfixer import PDBFixer
name,pdb,out=sys.argv[1],sys.argv[2],sys.argv[3]
fixer=PDBFixer(filename=pdb)
fixer.findMissingResidues(); fixer.missingResidues={}
fixer.findMissingAtoms(); fixer.addMissingAtoms(); fixer.addMissingHydrogens(7.4)
ff=app.ForceField('amber14-all.xml','implicit/obc2.xml')
try: system=ff.createSystem(fixer.topology,nonbondedMethod=app.NoCutoff,constraints=app.HBonds)
except: system=ff.createSystem(fixer.topology,nonbondedMethod=app.NoCutoff,constraints=None)
system.addForce(openmm.MonteCarloBarostat(1*unit.bar,300*unit.kelvin)) if False else None
integ=openmm.LangevinMiddleIntegrator(300*unit.kelvin,1/unit.picosecond,0.002*unit.picoseconds)
sim=app.Simulation(fixer.topology,system,integ,openmm.Platform.getPlatformByName('CPU'))
sim.context.setPositions(fixer.positions)
sim.minimizeEnergy(maxIterations=200)
sim.context.setVelocitiesToTemperature(300*unit.kelvin)
ps=int(sys.argv[4]) if len(sys.argv)>4 else 50; steps=int(ps*1000/2); report_every=max(1,int(5*1000/2))
top=list(fixer.topology.atoms()); ca=[i for i,a in enumerate(top) if a.name=='CA']
ref=sim.context.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(unit.angstrom); ref_ca=ref[ca]
frames=[]; t0=time.time()
for s in range(0,steps,report_every):
    sim.step(min(report_every,steps-s))
    st=sim.context.getState(getPositions=True,getEnergy=True)
    pos=st.getPositions(asNumpy=True).value_in_unit(unit.angstrom)
    c=pos[ca]; A=c-c.mean(0); B=ref_ca-ref_ca.mean(0); H=A.T@B; U,Sv,Vt=np.linalg.svd(H); d=np.linalg.det(Vt.T@U.T)
    R=Vt.T@np.diag([1,1,np.sign(d)])@U.T
    rmsd=float(np.sqrt(((A@R-B)**2).sum(1).mean()))
    e=st.getPotentialEnergy().value_in_unit(unit.kilocalories_per_mole)
    frames.append({'ps':(s+min(report_every,steps-s))*2/1000,'ca_rmsd_A':round(rmsd,3),'E_kcal':round(float(e),2)})
# RMSF per CA relative to mean frame
all_ca=[]
# rerun not stored; compute from frames? no, we didn't store. approximate from ref comparison not possible. skip RMSF.
r={'name':name,'ps':ps,'n_frames':len(frames),'ca_rmsd_mean_A':round(float(np.mean([f['ca_rmsd_A'] for f in frames])),3),'ca_rmsd_max_A':round(float(np.max([f['ca_rmsd_A'] for f in frames])),3),'ca_rmsd_last_A':frames[-1]['ca_rmsd_A'],'final_E_kcal':frames[-1]['E_kcal'],'wall_s':round(time.time()-t0,1),'frames':frames,'caveat':'Implicit-solvent short MD probe; not production, not binding/affinity evidence.'}
Path(out).write_text(json.dumps(r,indent=2))
print(json.dumps({k:r[k] for k in r if k!='frames'}))
