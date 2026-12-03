from pathlib import Path
from openmm import app, unit, openmm
from pdbfixer import PDBFixer
MODELS=Path('/home/user/telomerase-allosteric-switch/results/solve/wp58_models')
pdb_in = MODELS/'C8_base_2i46_161-218.pdb'
fixer = PDBFixer(filename=str(pdb_in))
# conservative, non-epitope surface mutations based on actual 2I46 residues
mutations = ['THR-164-LYS','GLN-205-LYS']  # keep others as-is; 176 GLY risky, 175 ARG already charged, 201 GLU already charged
fixer.applyMutations(mutations, chain_id='A')
fixer.findMissingResidues()
fixer.findMissingAtoms()
fixer.addMissingAtoms()
fixer.addMissingHydrogens(7.4)
ff = app.ForceField('amber14-all.xml','implicit/obc2.xml')
system = ff.createSystem(fixer.topology, nonbondedMethod=app.NoCutoff, constraints=app.HBonds)
integrator = openmm.LangevinMiddleIntegrator(300*unit.kelvin, 1/unit.picosecond, 0.002*unit.picoseconds)
platform = openmm.Platform.getPlatformByName('CPU')
sim = app.Simulation(fixer.topology, system, integrator, platform)
sim.context.setPositions(fixer.positions)
e0 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilocalories_per_mole)
sim.minimizeEnergy(maxIterations=800)
e1 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilocalories_per_mole)
state = sim.context.getState(getPositions=True)
with open(MODELS/'C8_fixed_min.pdb','w') as f:
    app.PDBFile.writeFile(fixer.topology, state.getPositions(), f)
print('ok', e0, e1)
