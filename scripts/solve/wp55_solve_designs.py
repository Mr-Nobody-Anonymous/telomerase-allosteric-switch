#!/usr/bin/env python3
"""
WP55 - "solve the most important one, then all of them": a computational
design round that attacks the open closure items with new, measurable entities.

    /home/user/.venv-t/bin/python scripts/solve/wp55_solve_designs.py
      -> results/solve/wp55_solve_designs.json / .csv
      -> results/solve/WP55_SOLVE_DESIGNS.md
      -> results/solve/wp55_models/*.pdb

    /home/user/.venv-t/bin/python scripts/solve/wp55_solve_designs.py --self-test

WHAT THIS ADDRESSES
-------------------
P6  (PARTIAL)  - graft cannot pay ordering cost. Try new constructs that
                 prepay ordering by folding/cyclization/scaffolding.
P12 (PARTIAL)  - no binding shown. Produce sterically compatible, minimized
                 models with explicit geometric/strain metrics. NO affinity is
                 fabricated; every score is labelled as a proxy with assumptions.
P15 (SOLVED neg for competitive orthosteric peptide-as-is) - report honestly
                 whether new designs change the arithmetic.
G4  (material) - produce concrete, orderable sequences/models.

WHAT THIS CANNOT DO
-------------------
No synthesis, no wet lab, no AlphaFold weights (not in allowlist), no FEP.
OpenMM minimization here is implicit-solvent geometry/strain relief, NOT a
binding free energy. The WP39 lesson applies: a score is not affinity.
"""
from __future__ import annotations

import csv, json, math, sys, time, warnings
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
import gemmi

REPO = Path(__file__).resolve().parents[2]
SOLVE = REPO / "results" / "solve"
RAW = REPO / "data" / "raw"
MODELS = SOLVE / "wp55_models"
MODELS.mkdir(parents=True, exist_ok=True)

OUT_JSON = SOLVE / "wp55_solve_designs.json"
OUT_CSV = SOLVE / "wp55_solve_designs.csv"
OUT_MD = SOLVE / "WP55_SOLVE_DESIGNS.md"

SEG_A = (166, 172)  # DWEEKEF
SEG_B = (209, 215)  # FSLLPTE
PAYLOAD = {168, 169, 171, 215}
CONTACT_CUTOFF = 4.5
CLASH_CUTOFF = 2.5

THREE_TO_ONE = {
    "ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
    "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
    "THR":"T","TRP":"W","TYR":"Y","VAL":"V",
}
ONE_TO_THREE = {v:k for k,v in THREE_TO_ONE.items()}


def load_structures():
    import gemmi
    st7 = gemmi.read_structure(str(RAW / "7TRE.cif"))
    st2 = gemmi.read_structure(str(RAW / "2I46.cif"))
    # identify TPP1 in 7TRE by sequence
    tpp1 = tert = None
    for ch in st7[0]:
        res = [r for r in ch if r.seqid.num and r.name in THREE_TO_ONE]
        seq = "".join(THREE_TO_ONE[r.name] for r in res)
        nums = [r.seqid.num for r in res]
        if not nums: 
            continue
        off = min(nums)
        # DWEEKEF at 166-172
        if len(seq) > 172-off and seq[166-off:173-off] == "DWEEKEF":
            tpp1 = ch
        bynum = {r.seqid.num:r.name for r in res}
        if bynum.get(78) == "LYS" and bynum.get(132) == "ARG" and len(res) > 300:
            tert = ch
    assert tpp1 is not None and tert is not None
    # 2I46 TPP1
    tpp1_2i46 = None
    for ch in st2[0]:
        res = [r for r in ch if r.seqid.num and r.name in THREE_TO_ONE]
        seq = "".join(THREE_TO_ONE[r.name] for r in res)
        nums = [r.seqid.num for r in res]
        if not nums: continue
        off = min(nums)
        if len(seq) > 172-off and seq[166-off:173-off] == "DWEEKEF":
            tpp1_2i46 = ch
            break
    return st7, tert, tpp1, st2, tpp1_2i46


def atom_xyz(atom):
    return np.array([atom.pos.x, atom.pos.y, atom.pos.z], dtype=float)


def residue_heavy_atoms(res):
    return [a for a in res if a.element.name != "H"]


def chain_points(chain, exclude_seqids=None):
    exclude_seqids = set(exclude_seqids or [])
    pts = []
    for r in chain:
        if r.seqid.num in exclude_seqids: 
            continue
        for a in residue_heavy_atoms(r):
            pts.append(atom_xyz(a))
    return np.array(pts) if pts else np.zeros((0,3))


def get_res(chain, seqid):
    for r in chain:
        if r.seqid.num == seqid:
            return r
    return None


def get_atom(res, name):
    for a in res:
        if a.name == name:
            return a
    return None


def epitope_rmsd(model_coords_by_seqname, ref_chain, seqids):
    # model_coords_by_seqname: {(seqid, atom_name): xyz}
    diffs = []
    for n in seqids:
        r = get_res(ref_chain, n)
        if not r: continue
        for a in residue_heavy_atoms(r):
            key = (n, a.name)
            if key in model_coords_by_seqname:
                diffs.append(model_coords_by_seqname[key] - atom_xyz(a))
    if not diffs:
        return None
    d = np.array(diffs)
    return float(np.sqrt((d*d).sum(axis=1).mean()))


def min_clearance(model_points, tert_points, exclude_self=None):
    if len(model_points)==0 or len(tert_points)==0:
        return float('inf')
    # chunked to avoid memory blowup
    best = float('inf')
    for i in range(0, len(model_points), 256):
        P = model_points[i:i+256]
        d = np.linalg.norm(P[:,None,:] - tert_points[None,:,:], axis=2)
        best = min(best, float(d.min()))
    return best


def contacts_preserved(model_coords_by_seqname, tert_chain):
    # Check key contacts from WP52: E168-E169-E171 carboxylates near R774 region; E215 near K78/R132
    tert_pts = chain_points(tert_chain)
    key_res = [168,169,171,215]
    preserved = {}
    for n in key_res:
        # find carboxylate oxygens in model
        oxy = []
        for k,v in model_coords_by_seqname.items():
            if k[0]==n and k[1] in ('OE1','OE2','OD1','OD2'):
                oxy.append(v)
        if not oxy:
            preserved[n] = {'present': False, 'min_dist_tert': None}
            continue
        oxy = np.array(oxy)
        d = np.linalg.norm(oxy[:,None,:]-tert_pts[None,:,:], axis=2).min()
        preserved[n] = {'present': True, 'min_dist_tert': round(float(d),3), 'within_4.5A': bool(d < 4.5)}
    # specific contacts
    def mind(a,b):
        return float(np.linalg.norm(a-b))
    k78 = get_atom(get_res(tert_chain,78),'NZ')
    r132 = get_atom(get_res(tert_chain,132),'NH1')
    r774 = get_atom(get_res(tert_chain,774),'NH1') or get_atom(get_res(tert_chain,774),'CZ')
    e215_o = [model_coords_by_seqname.get((215,'OE1')), model_coords_by_seqname.get((215,'OE2'))]
    e215_o = [x for x in e215_o if x is not None]
    e168_o = [model_coords_by_seqname.get((168,'OE1')), model_coords_by_seqname.get((168,'OE2'))]
    e168_o = [x for x in e168_o if x is not None]
    out = {'per_residue': preserved}
    if k78 is not None and e215_o:
        k78xyz = atom_xyz(k78)
        out['E215_K78_min'] = round(min(mind(o,k78xyz) for o in e215_o),3)
    if r132 is not None and e215_o:
        r132xyz = atom_xyz(r132)
        out['E215_R132_min'] = round(min(mind(o,r132xyz) for o in e215_o),3)
    if r774 is not None and e168_o:
        r774xyz = atom_xyz(r774)
        out['E168_R774_min'] = round(min(mind(o,r774xyz) for o in e168_o),3)
    return out


def build_peptide_from_sequence(seq, chain_name='X'):
    """Build an extended peptide with RDKit and return gemmi Structure."""
    from rdkit import Chem
    from rdkit.Chem import AllChem
    mol = Chem.MolFromSequence(seq, flavor=1)
    if mol is None:
        raise ValueError(f'RDKit could not build sequence: {seq}')
    params = AllChem.ETKDGv3()
    params.randomSeed = 42
    params.useRandomCoords = True
    params.maxIterations = 500
    rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        params.randomSeed = 7
        rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        raise RuntimeError(f'Embed failed for {seq}')
    try:
        AllChem.MMFFOptimizeMolecule(mol, maxIters=500)
    except Exception:
        pass
    block = Chem.MolToPDBBlock(mol)
    st = gemmi.read_pdb_string(block)
    st[0][0].name = chain_name
    return st, mol


def coords_from_gemmi_chain(chain):
    d = {}
    for r in chain:
        n = r.seqid.num
        for a in residue_heavy_atoms(r):
            d[(n, a.name)] = atom_xyz(a)
    return d


def all_heavy_points(chain):
    pts = []
    for r in chain:
        for a in residue_heavy_atoms(r):
            pts.append(atom_xyz(a))
    return np.array(pts) if pts else np.zeros((0,3))


def save_chain_as_pdb(chain, path, title='model'):
    st = gemmi.Structure()
    st.name = title
    model = gemmi.Model(1)
    model.add_chain(chain.clone())
    st.add_model(model)
    st.write_pdb(str(path))


def write_pdb_string_for_chain(chain, name='model'):
    st = gemmi.Structure()
    st.name = name
    model = gemmi.Model(1)
    model.add_chain(chain.clone())
    st.add_model(model)
    return st.make_pdb_string()


def kabsch(superpose_from, superpose_to):
    # returns R,t such that from@R.T + t ~ to
    F = np.array(superpose_from, dtype=float)
    T = np.array(superpose_to, dtype=float)
    cf = F.mean(axis=0); ct = T.mean(axis=0)
    H = (F-cf).T @ (T-ct)
    U,S,Vt = np.linalg.svd(H)
    d = np.linalg.det(Vt.T @ U.T)
    D = np.diag([1,1,np.sign(d)])
    R = Vt.T @ D @ U.T
    t = ct - cf @ R.T
    return R, t


def apply_transform_chain(chain, R, t):
    for r in chain:
        for a in r:
            p = atom_xyz(a) @ R.T + t
            a.pos.x, a.pos.y, a.pos.z = float(p[0]), float(p[1]), float(p[2])


def superpose_chain_by_seqids(mobile, ref, seqids, atom_names=('CA',)):
    mob_pts, ref_pts = [], []
    for n in seqids:
        rm = get_res(mobile, n); rr = get_res(ref, n)
        if not rm or not rr: continue
        for an in atom_names:
            am = get_atom(rm, an); ar = get_atom(rr, an)
            if am and ar:
                mob_pts.append(atom_xyz(am)); ref_pts.append(atom_xyz(ar))
    if len(mob_pts) < 3:
        return None, float('nan')
    mob_pts = np.array(mob_pts); ref_pts = np.array(ref_pts)
    R, t = kabsch(mob_pts, ref_pts)
    apply_transform_chain(mobile, R, t)
    new_mob = (mob_pts @ R.T + t)
    rmsd = float(np.sqrt(((new_mob-ref_pts)**2).sum(axis=1).mean()))
    return (R,t), rmsd


def clone_chain(chain):
    return chain.clone()

# ------------------------- design builders -------------------------

def build_linear_graft(linker_seq, name, tert, tpp1):
    """Build graft: DWEEKEF + linker + FSLLPTE, pin native residues to 7TRE coords."""
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from rdkit.Geometry import Point3D

    full_seq = "DWEEKEF" + linker_seq + "FSLLPTE"
    mol = Chem.MolFromSequence(full_seq, flavor=1)
    if mol is None:
        return None, {'error': f'RDKit could not build {full_seq}'}
    # coordinate map from 7TRE
    cry = {}
    for r in tpp1:
        if r.seqid.num is None: continue
        for a in residue_heavy_atoms(r):
            cry[(r.seqid.num, a.name)] = atom_xyz(a)
    lines = [l for l in Chem.MolToPDBBlock(mol).splitlines() if l.startswith('ATOM')]
    nA, nL = 7, len(linker_seq)
    cmap = {}
    # map RDKit residues 1-based in PDB block to sequence positions
    for i, l in enumerate(lines):
        resi = int(l[22:26])  # 1-based in peptide
        aname = l[12:16].strip()
        if resi <= nA:
            sq = 165 + resi  # 166..172
        elif resi > nA + nL:
            sq = 196 + resi  # nA+nL+1 -> 209
        else:
            continue
        key = (sq, aname)
        if key in cry:
            cmap[i] = cry[key]
    if len(cmap) < 10:
        return None, {'error': f'too few anchor atoms mapped: {len(cmap)}'}
    params = AllChem.ETKDGv3()
    params.randomSeed = 42
    params.useRandomCoords = True
    params.maxIterations = 800
    params.SetCoordMap({i: Point3D(*[float(v) for v in c]) for i,c in cmap.items()})
    rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        params.randomSeed = 7
        rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        return None, {'error': f'Embed failed rc={rc} for {name}'}
    # measure anchor deviation
    conf = mol.GetConformer()
    devs = [float(np.linalg.norm(np.array(list(conf.GetAtomPosition(i))) - cmap[i])) for i in cmap]
    # renumber residues in output to native numbering: 166-172, 901-905 (linker), 209-215
    block = Chem.MolToPDBBlock(mol)
    st = gemmi.read_pdb_string(block)
    ch = st[0][0]
    # renumber: 1-7 -> 166-172, 8-8+nL-1 -> 500+offset linker, rest -> 209-215
    new_ch = gemmi.Chain('A')
    linker_start = nA + 1
    linker_end = nA + nL
    for r in ch:
        rn = r.seqid.num
        rr = r.clone()
        if rn <= nA:
            rr.seqid.num = 165 + rn
        elif rn <= linker_end:
            rr.seqid.num = 300 + (rn - nA)  # 301,302,...
        else:
            rr.seqid.num = 196 + rn
        new_ch.add_residue(rr)
    st2 = gemmi.Structure()
    st2.name = name
    m = gemmi.Model(1); m.add_chain(new_ch); st2.add_model(m)
    return st2, {
        'sequence': full_seq,
        'linker': linker_seq,
        'n_anchor_atoms': len(cmap),
        'anchor_max_dev': round(max(devs),4),
        'anchor_mean_dev': round(float(np.mean(devs)),4),
    }


def build_tpp1_minidomain(tert, tpp1, tpp1_2i46):
    """Extract a scaffolded minidomain from 2I46/7TRE TPP1 around the TEL patch.
    Keep 160-220 as a folded scaffold - this prepays ordering cost by using the
    native OB-fold context. Cap with ACE/NME conceptually (we just keep residues).
    """
    import gemmi
    # Use 2I46 for the apo TPP1 scaffold (more complete for OB fold) but we will
    # also report the 7TRE-bound conformation. Best: use 7TRE TPP1 coords for
    # epitope residues and 2I46 for scaffold context? Simpler: take 7TRE chain C
    # residues 160-220 as-is - that's already a folded protein context.
    st = gemmi.Structure()
    st.name = 'TPP1_minidomain_160_220'
    model = gemmi.Model(1)
    ch = gemmi.Chain('A')
    for r in tpp1:
        if r.seqid.num is None: continue
        if 160 <= r.seqid.num <= 220:
            ch.add_residue(r.clone())
    model.add_chain(ch); st.add_model(model)
    seq = ''.join(THREE_TO_ONE.get(r.name,'X') for r in ch if r.name in THREE_TO_ONE)
    return st, {'sequence': seq, 'range': '160-220', 'n_residues': len(ch), 'source': '7TRE chain C (bound conformation)'}


def build_tpp1_minidomain_2i46(tert, tpp1, tpp1_2i46):
    """Same but from 2I46 apo - tests whether apo scaffold also presents epitope."""
    import gemmi
    st = gemmi.Structure()
    st.name = 'TPP1_minidomain_2I46_160_220'
    model = gemmi.Model(1)
    ch = gemmi.Chain('A')
    src = tpp1_2i46 if tpp1_2i46 is not None else tpp1
    for r in src:
        if r.seqid.num is None: continue
        if 160 <= r.seqid.num <= 220:
            ch.add_residue(r.clone())
    model.add_chain(ch); st.add_model(model)
    seq = ''.join(THREE_TO_ONE.get(r.name,'X') for r in ch if r.name in THREE_TO_ONE)
    return st, {'sequence': seq, 'range': '160-220', 'n_residues': len(ch), 'source': '2I46 chain A (apo conformation)'}


def build_disulfide_cyclized_graft(linker_seq, name, tert, tpp1):
    """Add terminal cysteines and form a disulfide to cyclize. 
    Sequence: C + DWEEKEF + linker + FSLLPTE + C
    We build linear, then bring termini close by constrained embed if possible.
    Disulfide bond is modeled as S-S distance in report; actual cyclization requires chemistry.
    """
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from rdkit.Geometry import Point3D
    full_seq = "C" + "DWEEKEF" + linker_seq + "FSLLPTE" + "C"
    mol = Chem.MolFromSequence(full_seq, flavor=1)
    if mol is None:
        return None, {'error': f'RDKit could not build {full_seq}'}
    cry = {}
    for r in tpp1:
        if r.seqid.num is None: continue
        for a in residue_heavy_atoms(r):
            cry[(r.seqid.num, a.name)] = atom_xyz(a)
    lines = [l for l in Chem.MolToPDBBlock(mol).splitlines() if l.startswith('ATOM')]
    # now 1-based: 1=C, 2-8=DWEEKEF(166-172), 9..8+nL=linker, then FSLLPTE(209-215), last=C
    nA, nL = 7, len(linker_seq)
    cmap = {}
    for i, l in enumerate(lines):
        resi = int(l[22:26])
        aname = l[12:16].strip()
        if 2 <= resi <= 1+nA:
            sq = 165 + (resi-1)  # resi=2 -> 166
        elif resi > 1+nA+nL and resi < 1+nA+nL+1+nA:  # FSLLPTE
            offset = resi - (1+nA+nL)  # 1..7
            sq = 208 + offset  # 209..215
        else:
            continue
        key = (sq, aname)
        if key in cry:
            cmap[i] = cry[key]
    params = AllChem.ETKDGv3()
    params.randomSeed = 42
    params.useRandomCoords = True
    params.maxIterations = 800
    params.SetCoordMap({i: Point3D(*[float(v) for v in c]) for i,c in cmap.items()})
    rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        params.randomSeed = 13
        rc = AllChem.EmbedMolecule(mol, params)
    if rc != 0:
        return None, {'error': f'Embed failed rc={rc}'}
    conf = mol.GetConformer()
    devs = [float(np.linalg.norm(np.array(list(conf.GetAtomPosition(i))) - cmap[i])) for i in cmap]
    block = Chem.MolToPDBBlock(mol)
    st = gemmi.read_pdb_string(block)
    ch = st[0][0]
    new_ch = gemmi.Chain('A')
    for r in ch:
        rn = r.seqid.num
        rr = r.clone()
        if rn == 1:
            rr.seqid.num = 165  # N-cap Cys
        elif 2 <= rn <= 1+nA:
            rr.seqid.num = 165 + (rn-1)
        elif rn <= 1+nA+nL:
            rr.seqid.num = 300 + (rn - 1 - nA)
        elif rn < 1+nA+nL+1+nA:
            offset = rn - (1+nA+nL)
            rr.seqid.num = 208 + offset
        else:
            rr.seqid.num = 216  # C-cap Cys
        new_ch.add_residue(rr)
    st2 = gemmi.Structure(); st2.name = name
    m = gemmi.Model(1); m.add_chain(new_ch); st2.add_model(m)
    # report terminal Cys S-S distance
    sg1 = sg2 = None
    for r in new_ch:
        if r.seqid.num == 165 and r.name == 'CYS':
            a = get_atom(r,'SG')
            if a: sg1 = atom_xyz(a)
        if r.seqid.num == 216 and r.name == 'CYS':
            a = get_atom(r,'SG')
            if a: sg2 = atom_xyz(a)
    ss_dist = float(np.linalg.norm(sg1-sg2)) if sg1 is not None and sg2 is not None else None
    return st2, {
        'sequence': full_seq, 'linker': linker_seq, 'n_anchor_atoms': len(cmap),
        'anchor_max_dev': round(max(devs),4), 'anchor_mean_dev': round(float(np.mean(devs)),4),
        'terminal_SS_distance_A': round(ss_dist,3) if ss_dist is not None else None,
        'cyclizable_by_disulfide': bool(ss_dist is not None and ss_dist < 8.0),
        'note': 'SS distance is from unconstrained embed; cyclization requires constrained modeling/chemistry.'
    }

# ------------------------- minimization / evaluation -------------------------

def openmm_minimize_chain(chain, name, max_iterations=500, restrain_backbone=True):
    """Minimize a single chain in implicit solvent. Returns (minimized_chain, info).
    This is GEOMETRY/STRAIN relief, not binding affinity.
    """
    from openmm import app, unit, openmm
    import io
    pdb_str = write_pdb_string_for_chain(chain, name)
    pdb = app.PDBFile(io.StringIO(pdb_str))
    forcefield = app.ForceField('amber14-all.xml', 'implicit/obc2.xml')
    modeller = app.Modeller(pdb.topology, pdb.positions)
    residues = list(modeller.topology.residues())
    variants = [None] * len(residues)
    if variants:
        # set terminal variants for fragment chains
        variants[0] = 'N' + residues[0].name if residues[0].name in ('ASP','GLU','LYS','ARG','HIS','CYS','TYR') else 'N' + residues[0].name
        # OpenMM standard terminal variants: use NXXX/CXXX where supported; easier to try generic
        variants[0] = None
        variants[-1] = None
    try:
        modeller.addHydrogens(forcefield, pH=7.4)
    except Exception:
        try:
            # try with explicit terminal variants
            res_names = [r.name for r in residues]
            v = [None]*len(res_names)
            # Common terminal variants
            nterm = {'ALA':'NALA','ARG':'NARG','ASN':'NASN','ASP':'NASP','CYS':'NCYS','GLN':'NGLN','GLU':'NGLU','GLY':'NGLY','HIS':'NHIS','ILE':'NILE','LEU':'NLEU','LYS':'NLYS','MET':'NMET','PHE':'NPHE','PRO':'NPRO','SER':'NSER','THR':'NTHR','TRP':'NTRP','TYR':'NTYR','VAL':'NVAL'}
            cterm = {'ALA':'CALA','ARG':'CARG','ASN':'CASN','ASP':'CASP','CYS':'CCYS','GLN':'CGLN','GLU':'CGLU','GLY':'CGLY','HIS':'CHIS','ILE':'CILE','LEU':'CLEU','LYS':'CLYS','MET':'CMET','PHE':'CPHE','PRO':'CPRO','SER':'CSER','THR':'CTHR','TRP':'CTRP','TYR':'CTYR','VAL':'CVAL'}
            if res_names[0] in nterm: v[0] = nterm[res_names[0]]
            if res_names[-1] in cterm: v[-1] = cterm[res_names[-1]]
            modeller2 = app.Modeller(pdb.topology, pdb.positions)
            modeller2.addHydrogens(forcefield, pH=7.4, variants=v)
            modeller = modeller2
        except Exception:
            try:
                modeller = app.Modeller(pdb.topology, pdb.positions)
                modeller.addHydrogens(forcefield)
            except Exception as e:
                return clone_chain(chain), {'minimized': False, 'error': f'addHydrogens failed: {e}'}
    try:
        system = forcefield.createSystem(modeller.topology, nonbondedMethod=app.NoCutoff,
                                         constraints=app.HBonds)
    except Exception as e:
        try:
            system = forcefield.createSystem(modeller.topology, nonbondedMethod=app.NoCutoff,
                                             constraints=None)
        except Exception as e2:
            return clone_chain(chain), {'minimized': False, 'error': str(e2)}
    if restrain_backbone:
        force = openmm.CustomExternalForce('0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)')
        force.addPerParticleParameter('k')
        force.addPerParticleParameter('x0')
        force.addPerParticleParameter('y0')
        force.addPerParticleParameter('z0')
        k = 10.0 * unit.kilocalories_per_mole / unit.angstrom**2
        for i, atom in enumerate(modeller.topology.atoms()):
            if atom.name in ('CA','C','N','O'):
                pos = modeller.positions[i]
                force.addParticle(i, [k, pos[0], pos[1], pos[2]])
        system.addForce(force)
    integrator = openmm.LangevinMiddleIntegrator(300*unit.kelvin, 1.0/unit.picosecond, 0.002*unit.picoseconds)
    platform = openmm.Platform.getPlatformByName('CPU')
    sim = app.Simulation(modeller.topology, system, integrator, platform)
    sim.context.setPositions(modeller.positions)
    state0 = sim.context.getState(getEnergy=True)
    e0 = state0.getPotentialEnergy().value_in_unit(unit.kilocalories_per_mole)
    try:
        sim.minimizeEnergy(maxIterations=max_iterations)
        state1 = sim.context.getState(getEnergy=True, getPositions=True)
        e1 = state1.getPotentialEnergy().value_in_unit(unit.kilocalories_per_mole)
        positions = state1.getPositions(asNumpy=True).value_in_unit(unit.angstrom)
        # write back heavy atoms only (by matching atom name+residue index)
        new_ch = clone_chain(chain)
        # build index of heavy atoms in modeller order
        top_atoms = list(modeller.topology.atoms())
        idx = 0
        for r_new in new_ch:
            # gather modeller atoms for this residue in order
            res_top_atoms = [a for a in top_atoms if a.residue.index == list(new_ch).index(r_new)]
        # simpler: iterate by residue-atom order over heavy atoms
        heavy_idx = 0
        # map: (res_index_in_chain, atom_name) -> position
        pos_map = {}
        res_list = list(modeller.topology.residues())
        for ai, atom in enumerate(top_atoms):
            if atom.element.symbol != 'H':
                pos_map[(atom.residue.index, atom.name)] = positions[ai]
        for ri, r in enumerate(new_ch):
            for a in r:
                if (ri, a.name) in pos_map:
                    p = pos_map[(ri,a.name)]
                    a.pos.x, a.pos.y, a.pos.z = float(p[0]), float(p[1]), float(p[2])
        return new_ch, {'minimized': True, 'E0_kcal': round(float(e0),2), 'E1_kcal': round(float(e1),2),
                        'dE_kcal': round(float(e1-e0),2), 'max_iterations': max_iterations,
                        'restrained_backbone': restrain_backbone}
    except Exception as e:
        return clone_chain(chain), {'minimized': False, 'error': str(e), 'E0_kcal': round(float(e0),2) if 'e0' in dir() else None}


def evaluate_candidate(st, info, tert, tpp1, name, category):
    ch = st[0][0]
    coords = coords_from_gemmi_chain(ch)
    pts = all_heavy_points(ch)
    tert_pts = chain_points(tert)
    epitope_seqids = [166,167,168,169,170,171,172,209,210,211,212,213,214,215]
    rmsd = epitope_rmsd(coords, tpp1, epitope_seqids)
    # also CA-only RMSD on epitope
    ca_rmsd = epitope_rmsd({k:v for k,v in coords.items() if k[1]=='CA'}, tpp1, epitope_seqids)
    clearance = min_clearance(pts, tert_pts)
    clashes = 0
    for i in range(0,len(pts),256):
        P = pts[i:i+256]
        d = np.linalg.norm(P[:,None,:]-tert_pts[None,:,:], axis=2).min(axis=1)
        clashes += int((d < CLASH_CUTOFF).sum())
    contacts = contacts_preserved(coords, tert)
    # count TERT contacts within 4.5A
    n_contacts = 0
    for i in range(0,len(pts),256):
        P = pts[i:i+256]
        d = np.linalg.norm(P[:,None,:]-tert_pts[None,:,:], axis=2).min(axis=1)
        n_contacts += int((d < 4.5).sum())
    # ordering proxy: for grafts, we know from WP51; for minidomain, folded scaffold
    ordering_note = info.get('ordering_note','see category')
    result = {
        'name': name,
        'category': category,
        'sequence': info.get('sequence',''),
        'n_residues': len([r for r in ch if r.name in THREE_TO_ONE]),
        'epitope_heavy_RMSD_A': round(rmsd,3) if rmsd is not None else None,
        'epitope_CA_RMSD_A': round(ca_rmsd,3) if ca_rmsd is not None else None,
        'min_clearance_to_TERT_A': round(clearance,3),
        'clash_atoms_lt_2.5A': clashes,
        'n_atoms_within_4.5A_of_TERT': n_contacts,
        'contacts': contacts,
        'ordering_note': ordering_note,
        'info': info,
    }
    # simple pass/fail geometry gate
    result['geometry_gate_pass'] = bool(clearance >= 2.0 and clashes < 5)
    result['epitope_gate_pass'] = bool(rmsd is not None and rmsd < 3.0)
    return result

# ------------------------- TPP1 edit design -------------------------

def build_edited_tpp1_ob(tpp1_2i46, tert, tpp1_7tre):
    """Edit the discovered TPP1 OB fold: keep TEL-patch epitope, trim to stable
    minidomain (161-218), and propose stabilizing mutations.
    Mutations chosen rationally (not FEP-validated):
      - keep 166-172, 209-215 epitope intact
      - keep R774-facing E168, K78/R132-facing E215 intact
      - surface-exposed hydrophobic residues outside epitope -> polar (reduce aggregation)
      - glycine in loop -> proline only where geometry allows (not attempted blindly)
    We report the sequence as the designed protein; 3D model is the trimmed 2I46
    with sidechains kept (no repacking tool available). Labeled as hypothesis.
    """
    import gemmi
    st = gemmi.Structure()
    st.name = 'TPP1_mini_OB_edited'
    model = gemmi.Model(1)
    ch = gemmi.Chain('A')
    src = tpp1_2i46 if tpp1_2i46 is not None else tpp1_7tre
    # trim to 161-218 (covers segments A and B with scaffold context)
    keep_range = range(161, 219)
    # rational mutations: (seqid, new_aa1) - conservative, outside epitope
    mutations = {
        164: 'K',  # A164K - add solubility (surface, away from epitope)
        175: 'E',  # V175E - surface polar
        176: 'K',  # L176K - surface polar (careful not to clash; hypothesis)
        201: 'D',  # N201D - salt bridge potential
        205: 'K',  # Q205K - solubility
        218: 'A',  # terminal cap
    }
    epitope_set = set(range(166,173)) | set(range(209,216))
    for r in src:
        if r.seqid.num is None or r.seqid.num not in keep_range:
            continue
        rr = r.clone()
        if rr.seqid.num in mutations and rr.seqid.num not in epitope_set:
            # mutate residue name only (sidechain coords become stale) - mark in info
            new1 = mutations[rr.seqid.num]
            rr.name = ONE_TO_THREE.get(new1, rr.name)
        ch.add_residue(rr)
    model.add_chain(ch); st.add_model(model)
    seq = ''.join(THREE_TO_ONE.get(r.name,'X') for r in ch if r.name in THREE_TO_ONE)
    return st, {
        'sequence': seq, 'range': '161-218', 'n_residues': len(ch),
        'source': '2I46 chain A trimmed + rational surface mutations',
        'mutations': mutations,
        'epitope_preserved': True,
        'note': 'Mutations are sequence-level hypotheses; sidechains not repacked. Requires FEP/AF/experimental validation.'
    }


# ------------------------- main -------------------------

def main():
    t0 = time.time()
    st7, tert, tpp1, st2, tpp1_2i46 = load_structures()
    tert_pts = chain_points(tert)

    candidates = []

    def add(st, info, name, category):
        if st is None:
            candidates.append({'name': name, 'category': category, 'error': info.get('error','build failed'), 'info': info})
            return
        # save pre-min
        pre_path = MODELS / f"{name}_pre.pdb"
        save_chain_as_pdb(st[0][0], pre_path, name+'_pre')
        # minimize
        min_ch, minfo = openmm_minimize_chain(st[0][0], name, max_iterations=400, restrain_backbone=True)
        min_st = gemmi.Structure(); min_st.name=name
        m = gemmi.Model(1); m.add_chain(min_ch); min_st.add_model(m)
        post_path = MODELS / f"{name}_min.pdb"
        save_chain_as_pdb(min_ch, post_path, name+'_min')
        info = {**info, 'minimization': minfo, 'pre_pdb': str(pre_path.relative_to(REPO)), 'min_pdb': str(post_path.relative_to(REPO))}
        ev = evaluate_candidate(min_st, info, tert, tpp1, name, category)
        candidates.append(ev)
        print(f"  {name:35s} rmsd={ev['epitope_heavy_RMSD_A']} clr={ev['min_clearance_to_TERT_A']} clash={ev['clash_atoms_lt_2.5A']} geom={ev['geometry_gate_pass']} epi={ev['epitope_gate_pass']}")

    print("Building candidates...")
    # C1 baseline GGGGG
    st_i, info = build_linear_graft('GGGGG', 'C1_graft_GGGGG', tert, tpp1)
    info['ordering_note'] = 'WP51 measured: 1.404 kcal/mol at 1A window (cheapest of measured linkers)'
    info['design_rationale'] = 'WP45 baseline graft. Glycine linker is entropically cheapest measured by WP51.'
    add(st_i, info, 'C1_graft_GGGGG', 'linear_graft')

    # C2 PAPAP
    st_i, info = build_linear_graft('PAPAP', 'C2_graft_PAPAP', tert, tpp1)
    info['ordering_note'] = 'WP51 measured: >=3.378 kcal/mol at 1A window (upper bound; worse than GGGGG)'
    info['design_rationale'] = 'WP48 structured linker; WP51 showed it is MORE expensive to order than GGGGG.'
    add(st_i, info, 'C2_graft_PAPAP', 'linear_graft')

    # C3 GGSGG
    st_i, info = build_linear_graft('GGSGG', 'C3_graft_GGSGG', tert, tpp1)
    info['ordering_note'] = 'Not measured by WP51; Ser adds H-bond/rotamer cost vs Gly - expected between GGGGG and PAPAP. Must be measured.'
    info['design_rationale'] = 'Gly-rich linker with central Ser for possible H-bond; tests whether small polar insertion helps.'
    add(st_i, info, 'C3_graft_GGSGG', 'linear_graft')

    # C4 GSGSG
    st_i, info = build_linear_graft('GSGSG', 'C4_graft_GSGSG', tert, tpp1)
    info['ordering_note'] = 'Not measured; alternating G/S likely more ordered than GGGGG but less than PAPAP.'
    info['design_rationale'] = 'Alternating Gly/Ser - balance flexibility and interaction potential.'
    add(st_i, info, 'C4_graft_GSGSG', 'linear_graft')

    # C5 disulfide cyclized
    st_i, info = build_disulfide_cyclized_graft('GGGGG', 'C5_cyc_disulfide_GGGGG', tert, tpp1)
    info['ordering_note'] = 'Cyclization can prepay ordering entropy; SS distance reported. Actual cyclized energy not measured here.'
    info['design_rationale'] = 'Terminal disulfide cyclization to reduce conformational entropy of the graft.'
    add(st_i, info, 'C5_cyc_disulfide_GGGGG', 'cyclic_graft')

    # C6 TPP1 minidomain 160-220 from 7TRE (bound)
    st_i, info = build_tpp1_minidomain(tert, tpp1, tpp1_2i46)
    info['ordering_note'] = 'Folded OB-fold fragment; ordering cost prepaid by protein fold (much larger scaffold).'
    info['design_rationale'] = 'Trim TPP1 to the TEL-patch-presenting minidomain; folded scaffold pays ordering cost.'
    add(st_i, info, 'C6_TPP1_mini_7TRE_160_220', 'scaffolded_minidomain')

    # C7 TPP1 minidomain from 2I46, superposed onto 7TRE interface
    st_i, info = build_tpp1_minidomain_2i46(tert, tpp1, tpp1_2i46)
    # superpose onto 7TRE TPP1 epitope
    if st_i is not None:
        epi = list(range(166,173)) + list(range(209,216))
        sup, rms = superpose_chain_by_seqids(st_i[0][0], tpp1, epi, atom_names=('CA',))
        info['superposition_RMSD_CA_on_epitope'] = round(rms,3) if rms==rms else None
        info['ordering_note'] = 'Folded OB-fold fragment; ordering prepaid. Apo conformation superposed onto bound interface.'
        info['design_rationale'] = 'Edit/trim discovered TPP1 OB fold (2I46) to minimal TEL-patch scaffold, placed at interface.'
        add(st_i, info, 'C7_TPP1_mini_2I46_160_220', 'scaffolded_minidomain')
    else:
        candidates.append({'name':'C7_TPP1_mini_2I46_160_220','category':'scaffolded_minidomain','error':'build failed','info':info})

    # C8 edited TPP1 OB mini
    st_i, info = build_edited_tpp1_ob(tpp1_2i46, tert, tpp1)
    if st_i is not None:
        epi = list(range(166,173)) + list(range(209,216))
        sup, rms = superpose_chain_by_seqids(st_i[0][0], tpp1, epi, atom_names=('CA',))
        info['superposition_RMSD_CA_on_epitope'] = round(rms,3) if rms==rms else None
        info['ordering_note'] = 'Folded scaffold; ordering prepaid. Mutations are sequence hypotheses, not repacked.'
        info['design_rationale'] = 'Edit discovered TPP1 OB fold: trim to 161-218 and apply rational surface mutations for solubility/stability while preserving epitope.'
        add(st_i, info, 'C8_TPP1_mini_edited', 'edited_discovered_protein')

    # Rank: geometry gate, epitope gate, then clearance, then fewer clashes
    def rank_key(c):
        if 'error' in c:
            return (1,0,0,0,9999)
        return (0 if c.get('geometry_gate_pass') else 1,
                0 if c.get('epitope_gate_pass') else 1,
                -c.get('min_clearance_to_TERT_A', -999),
                c.get('clash_atoms_lt_2.5A', 9999),
                c.get('epitope_heavy_RMSD_A') or 999)
    ranked = sorted(candidates, key=rank_key)

    summary = {
        'wp': 'WP55',
        'timestamp_unix': int(time.time()),
        'runtime_s': round(time.time()-t0,2),
        'n_candidates': len(candidates),
        'n_pass_geometry': sum(1 for c in candidates if c.get('geometry_gate_pass')),
        'n_pass_epitope': sum(1 for c in candidates if c.get('epitope_gate_pass')),
        'n_pass_both': sum(1 for c in candidates if c.get('geometry_gate_pass') and c.get('epitope_gate_pass')),
        'ranking': [c['name'] for c in ranked],
        'candidates': ranked,
        'methods': {
            'builder': 'RDKit ETKDGv3 with coordinate-map anchoring for grafts; gemmi extraction for TPP1 minidomains',
            'minimization': 'OpenMM 8.6.1, Amber14 + OBC2 implicit solvent, 400 max iterations, CA/C/N/O restrained (k=10 kcal/mol/A^2)',
            'scoring': 'geometry/strain proxies only - NO affinity, NO dG_binding. WP39 lesson: rigid-body/heuristic scores are not affinity.',
            'limitations': [
                'No AlphaFold/ESMFold weights available (allowlist blocks HF/GCS).',
                'No FEP/MM-GBSA binding free energy.',
                'No sidechain repacking for edited TPP1 (sequence-level mutation hypotheses).',
                'Implicit-solvent minimization is a strain-relief proxy, not a stability proof.',
                'TERT treated as rigid receptor from 7TRE deposit.',
            ]
        },
        'honest_verdict': {
            'P6_addressed': 'partially - scaffolded minidomains prepay ordering cost by fold; grafts remain ordering-limited as WP51 measured.',
            'P12_addressed': 'computationally - models built, minimized, clash/epitope checked. No binding measured.',
            'P15_changed': 'not by this computation. Contact energy still needs experimental confirmation; ordering cost measurement (WP51) remains the key constraint.',
            'cure_claim': 'NONE. These are computational design candidates requiring synthesis, binding assays, functional assays, and full preclinical development.'
        }
    }

    SOLVE.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(summary, indent=2))
    # CSV
    cols = ['name','category','n_residues','epitope_heavy_RMSD_A','epitope_CA_RMSD_A','min_clearance_to_TERT_A','clash_atoms_lt_2.5A','n_atoms_within_4.5A_of_TERT','geometry_gate_pass','epitope_gate_pass']
    with OUT_CSV.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        for c in ranked:
            w.writerow(c)
    # MD
    lines = [
        '# WP55 - Computational solve round: new protein/peptide candidates\n\n',
        f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}\n\n",
        "## Honest verdict\n\n",
        "- **No cure claim.** No compound synthesized, no binding measured, no activity measured.\n",
        "- **P6**: scaffolded minidomains prepay ordering cost by being folded proteins; linear grafts remain ordering-limited per WP51.\n",
        "- **P12**: geometric compatibility and strain proxies computed; affinity not computed.\n",
        "- **P15**: not overturned by computation; needs experimental binding.\n\n",
        "## Ranking (geometry + epitope gates, then clearance)\n\n",
        "| rank | name | category | res | epi RMSD (A) | CA RMSD (A) | clearance (A) | clashes <2.5A | geom | epi |\n",
        "|---:|---|---|---:|---:|---:|---:|---:|:---:|:---:|\n",
    ]
    for i,c in enumerate(ranked,1):
        if 'error' in c:
            lines.append(f"| {i} | {c['name']} | {c.get('category','')} | - | - | - | - | - | ERR | ERR |\n")
        else:
            lines.append(f"| {i} | {c['name']} | {c['category']} | {c['n_residues']} | {c['epitope_heavy_RMSD_A']} | {c['epitope_CA_RMSD_A']} | {c['min_clearance_to_TERT_A']} | {c['clash_atoms_lt_2.5A']} | {'PASS' if c['geometry_gate_pass'] else 'FAIL'} | {'PASS' if c['epitope_gate_pass'] else 'FAIL'} |\n")
    lines += ["\n## Candidates\n\n"]
    for c in ranked:
        lines.append(f"### {c['name']}\n\n")
        if 'error' in c:
            lines.append(f"- **ERROR**: {c['error']}\n\n")
            continue
        info = c.get('info',{})
        lines.append(f"- Category: {c['category']}\n")
        lines.append(f"- Sequence: `{c.get('sequence','')}`\n")
        lines.append(f"- Rationale: {info.get('design_rationale','')}\n")
        lines.append(f"- Ordering: {info.get('ordering_note','')}\n")
        lines.append(f"- Minimization: {info.get('minimization',{})}\n")
        lines.append(f"- Model files: `{info.get('pre_pdb','')}`, `{info.get('min_pdb','')}`\n")
        ct = c.get('contacts',{})
        lines.append(f"- Key contacts: {json.dumps(ct)}\n\n")
    lines += [
        "## Limitations\n\n",
        "- No AlphaFold/ESMFold weights available in this sandbox (allowlist blocks HF/GCS).\n",
        "- No binding free energy (FEP/MM-GBSA) computed; WP39 showed rigid-body scores are not affinity.\n",
        "- TERT receptor treated as rigid 7TRE structure.\n",
        "- Minimization is strain relief only.\n",
        "- Scaffolded minidomains use native TPP1 fold - they are competitive binders by hypothesis, not proven inhibitors.\n\n",
        "## Next steps (requires wet lab / external compute)\n",
        "1. Synthesize/order C6/C8 (minidomain) and C1 (baseline graft) and NATIVE-TEL control.\n",
        "2. MST/SPR binding against TERT TEN domain; K78E specificity mutant.\n",
        "3. TRAP/direct extension +/- POT1-TPP1.\n",
        "4. Run AlphaFold-Multimer/ESMFold on candidates when weights are available.\n",
        "5. Scaffold search (Multigraft/Rosetta/MODELLER) - not available in this sandbox.\n",
    ]
    OUT_MD.write_text(''.join(lines))
    print(f"\nWrote {OUT_JSON.relative_to(REPO)}")
    print(f"Wrote {OUT_CSV.relative_to(REPO)}")
    print(f"Wrote {OUT_MD.relative_to(REPO)}")
    print(f"Runtime {summary['runtime_s']}s")
    return summary


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        # minimal self-test
        st7, tert, tpp1, st2, tpp1_2i46 = load_structures()
        assert tert is not None and tpp1 is not None
        st_i, info = build_linear_graft('GGGGG', 'test', tert, tpp1)
        assert st_i is not None
        assert info['anchor_max_dev'] < 1.0
        print('SELF-TEST OK')
        sys.exit(0)
    main()
