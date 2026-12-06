#!/usr/bin/env python3
"""Bounded isolated Erlotinib conformer screening, not quantum acceptance."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from rdkit import Chem, rdBase
from rdkit.Chem import AllChem, rdMolDescriptors, rdMolTransforms, Lipinski

SOURCES = {
    "structures/raw/erlotinib_pubchem_cid176870_3d.sdf": "a46925eb85ef3dd161a8be18b91ba82aaa6e742c",
    "structures/prepared/erlotinib_mmff94_prep_v01.mol": "b78e0d9a779d26c6e6f5f784fa71f93fbacce0c3",
    "structures/accepted/erlotinib_b3lyp_accepted.xyz": "7a376d9c51cfd8457abdd938e24eaeefc3d57a2f",
}
SEED = 20261206
N = 50
RADII = {"C": .76, "H": .31, "N": .71, "O": .66}

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def graph(m):
    return sorted((min(b.GetBeginAtomIdx(), b.GetEndAtomIdx()),
                   max(b.GetBeginAtomIdx(), b.GetEndAtomIdx()), str(b.GetBondType()))
                  for b in m.GetBonds())

def atom_identity(m):
    return [(a.GetSymbol(), a.GetFormalCharge(), a.GetIsotope(),
             a.GetNumRadicalElectrons(), str(a.GetChiralTag())) for a in m.GetAtoms()]

def rms(a, b):
    a = a - a.mean(axis=0)
    b = b - b.mean(axis=0)
    u, _, vt = np.linalg.svd(a.T @ b)
    fix = np.eye(3)
    fix[-1, -1] = np.linalg.det(u @ vt)
    return float(np.sqrt(np.mean(np.sum((a @ u @ fix @ vt - b)**2, axis=1))))

def xyz_text(elements, x, header):
    return str(len(elements))+"\n"+header+"\n"+"".join(
        f"{e:<3s} {v[0]:15.8f} {v[1]:15.8f} {v[2]:15.8f}\n"
        for e, v in zip(elements, x))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    root = args.root.resolve()
    out = args.out.resolve()
    require(not out.exists(), "Output already exists; preserve and reconcile")
    require(not out.is_relative_to(root), "Output must be outside production checkout")
    paths = [root / s for s in SOURCES]
    for p, h in zip(paths, SOURCES.values()):
        actual = subprocess.check_output(["git", "hash-object", str(p)], cwd=root, text=True).strip()
        require(actual == h, "Source blob mismatch: "+str(p))
    raw = Chem.SDMolSupplier(str(paths[0]), removeHs=False)[0]
    prep = Chem.MolFromMolFile(str(paths[1]), removeHs=False)
    require(raw is not None and prep is not None, "Chemical parse failed")
    require(raw.GetNumAtoms() == prep.GetNumAtoms() == 52, "Atom count")
    require(raw.GetNumBonds() == prep.GetNumBonds() == 54, "Bond count")
    require(graph(raw) == graph(prep) and atom_identity(raw) == atom_identity(prep), "Indexed chemical identity")
    require(rdMolDescriptors.CalcMolFormula(raw) == "C22H23N3O4", "Formula")
    require(Chem.GetFormalCharge(raw) == 0 and all(a.GetNumRadicalElectrons()==0 for a in raw.GetAtoms()), "Charge/radicals")
    require(AllChem.MMFFHasAllMoleculeParams(raw), "MMFF parameters")
    lines = paths[2].read_text().splitlines()
    rows = [l.split() for l in lines[2:]]
    elements = [a.GetSymbol() for a in raw.GetAtoms()]
    require(lines[0] == "52" and len(rows)==52 and all(len(r)==4 for r in rows), "XYZ shape")
    require([r[0] for r in rows] == elements, "XYZ order")
    ref = np.array([[float(v) for v in r[1:]] for r in rows])
    require(np.isfinite(ref).all(), "Reference finite")
    expected = {(i,j) for i,j,_ in graph(raw)}
    rad = np.array([RADII[e] for e in elements])
    def geom_ok(x):
        ds = np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)
        actual = set(map(tuple,np.argwhere(np.triu((ds>.4)&(ds<=rad[:,None]+rad[None,:]+.45),1))))
        return actual == expected
    require(geom_ok(ref), "Reference connectivity")
    # Use indexed chemical graph and retain all original atom labels.
    refmol = Chem.Mol(raw)
    refmol.RemoveAllConformers()
    rc = Chem.Conformer(52)
    rc.Set3D(True)
    for i,v in enumerate(ref):
        rc.SetAtomPosition(i,tuple(map(float,v)))
    refmol.AddConformer(rc, assignId=True)
    heavy = Chem.RemoveHs(raw)
    heavy_idx = [i for i,e in enumerate(elements) if e!="H"]
    require(heavy.GetNumAtoms()==29 and [a.GetSymbol() for a in heavy.GetAtoms()]==[elements[i] for i in heavy_idx], "Heavy order")
    maps = heavy.GetSubstructMatches(heavy, uniquify=False, useChirality=True, maxMatches=10001)
    require(0<len(maps)<10001,"Symmetry mapping limit")
    maps = [np.array(m,dtype=int) for m in maps]
    # All heavy-neighbor torsions around nonterminal nonring single bonds
    # matching RDKit's rotatable-bond SMARTS. Multiple endpoint choices
    # prevent a selected endpoint from hiding a distinct substituent orientation.
    rot = sorted(set(tuple(sorted(p)) for p in heavy.GetSubstructMatches(Lipinski.RotatableBondSmarts)))
    tors = []
    for j,k in rot:
        left = sorted(a.GetIdx() for a in heavy.GetAtomWithIdx(j).GetNeighbors() if a.GetIdx()!=k)
        right = sorted(a.GetIdx() for a in heavy.GetAtomWithIdx(k).GetNeighbors() if a.GetIdx()!=j)
        tors.extend((i,j,k,l) for i in left for l in right)
    require(len(tors)>0,"No torsions")
    def angles(x):
        a,b,c,d = (x[np.array(tors)[:,j]] for j in range(4))
        u = c-b
        u /= np.linalg.norm(u,axis=1)[:,None]
        v = a-b
        w = d-c
        v -= np.sum(v*u,axis=1)[:,None]*u
        w -= np.sum(w*u,axis=1)[:,None]*u
        require(np.all(np.linalg.norm(v,axis=1)>1e-8) and np.all(np.linalg.norm(w,axis=1)>1e-8),"Undefined torsion")
        return np.degrees(np.arctan2(np.sum(np.cross(u,v)*w,axis=1),np.sum(v*w,axis=1)))
    def compare(a,b):
        a=a[heavy_idx]; b=b[heavy_idx]
        aa=angles(a)
        pairs=[]
        for m in maps:
            bb=b[m]
            delta=np.abs((aa-angles(bb)+180)%360-180)
            pairs.append((rms(a,bb),float(delta.max())))
        return pairs
    def duplicate(pairs,r,t):
        return any(x<=r and y<=t for x,y in pairs)
    ensemble=Chem.Mol(raw)
    ensemble.RemoveAllConformers()
    prm=AllChem.ETKDGv3()
    prm.randomSeed=SEED
    prm.numThreads=1
    prm.pruneRmsThresh=-1.0
    ids=list(AllChem.EmbedMultipleConfs(ensemble,numConfs=N,params=prm))
    require(len(ids)<=N,"Embedding cap")
    out.mkdir(parents=True,exist_ok=False)
    (out/"reference.xyz").write_bytes(paths[2].read_bytes())
    (out/"atom_map.tsv").write_text("raw_index_1based\tprepared_index_1based\taccepted_xyz_index_1based\telement\n"+"".join(f"{i}\t{i}\t{i}\t{e}\n" for i,e in enumerate(elements,1)))
    props=AllChem.MMFFGetMoleculeProperties(ensemble,mmffVariant="MMFF94")
    require(props is not None,"MMFF properties")
    records=[]; coords={}
    writer=Chem.SDWriter(str(out/"embedded_and_screened.sdf"))
    for cid in ids:
        cid=int(cid)
        record={"id":cid,"mmff_status":"ERROR","energy_kcal_mol":None,"geometry_ok":False,"eligible":False,"error":""}
        try:
            ff=AllChem.MMFFGetMoleculeForceField(ensemble,props,confId=cid)
            require(ff is not None,"MMFF force field")
            status=int(ff.Minimize(maxIts=1000))
            e=float(ff.CalcEnergy())
            x=np.array(ensemble.GetConformer(cid).GetPositions())
            record.update(mmff_status=status,energy_kcal_mol=e if np.isfinite(e) else None,geometry_ok=bool(np.isfinite(x).all() and geom_ok(x)))
            record["eligible"]=bool(status==0 and np.isfinite(e) and record["geometry_ok"])
            if record["eligible"]:
                coords[cid]=x
        except Exception as exc:
            record["error"]=str(exc)
        records.append(record)
        ensemble.SetProp("candidate_id",str(cid))
        ensemble.SetProp("screening_record",json.dumps(record,sort_keys=True))
        writer.write(ensemble,confId=cid)
    writer.close()
    ranked=sorted((r for r in records if r["eligible"]),key=lambda r:(r["energy_kcal_mol"],r["id"]))
    ref_pairs={r["id"]:compare(coords[r["id"]],ref) for r in ranked}
    cache={}
    def pairs(i,j):
        if (i,j) not in cache:
            cache[i,j]=compare(coords[i],coords[j])
        return cache[i,j]
    def select(r,t):
        reps=[]; details=[]
        for rec in ranked:
            i=rec["id"]
            if duplicate(ref_pairs[i],r,t):
                reason="reference_equivalent"
            else:
                match=next((j for j in reps if duplicate(pairs(i,j),r,t)),None)
                if match is None:
                    reps.append(i);reason="distinct_representative"
                else:
                    reason=f"duplicate_of_{match}"
            details.append({"id":i,"classification":reason})
        return reps,details
    reps,details=select(.50,30)
    chosen=reps[:3]
    for i in chosen:
        (out/f"candidate_{i:03d}.xyz").write_text(xyz_text(elements,coords[i],f"ETKDGv3 seed={SEED}; MMFF94 screened candidate {i}; NOT_DFT_ACCEPTED"))
    sensitivity=[]
    for r,t in [(.35,20),(.50,30),(.75,45)]:
        rr,_=select(r,t)
        sensitivity.append({"rmsd_A":r,"torsion_deg":t,"representatives":len(rr),"top3":rr[:3]})
    (out/"screening.json").write_text(json.dumps({"requested":N,"embedded":len(ids),"embedding_shortfall":N-len(ids),"records":records,"reference_comparisons":ref_pairs,"pair_comparisons":{f"{i}:{j}":p for (i,j),p in cache.items()},"classification":details,"selected":chosen,"threshold_sensitivity":sensitivity},indent=2,allow_nan=False)+"\n")
    manifest={"rdkit_version":rdBase.rdkitVersion,"numpy_version":np.__version__,"python_version":sys.version,"seed":SEED,"source_sha256":{s:sha(p) for s,p in zip(SOURCES,paths)},"source_git_blobs":SOURCES,"script_sha256":sha(Path(__file__)),"source_checkout":subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip(),"symmetry_map_count":len(maps),"heavy_atom_mapping_1based":[i+1 for i in heavy_idx],"rotatable_smarts_bonds_1based":[[heavy_idx[j]+1,heavy_idx[k]+1] for j,k in rot],"torsions_1based":[[heavy_idx[i]+1 for i in t] for t in tors],"files":{p.name:{"bytes":p.stat().st_size,"sha256":sha(p)} for p in sorted(out.iterdir())}}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    print("REQUESTED=",N,"EMBEDDED=",len(ids),"ELIGIBLE=",len(ranked))
    print("SYMMETRY_MAPS=",len(maps),"TORSIONS=",len(tors))
    print("THRESHOLD_SENSITIVITY=",json.dumps(sensitivity))
    for i in chosen:
        rec=next(r for r in ranked if r["id"]==i)
        print("SELECTED",i,"MMFF94_kcal_mol",rec["energy_kcal_mol"],"REFERENCE_MAP_COMPARISONS",ref_pairs[i])
    print("PACKAGE=",out)
    print("MANIFEST_SHA256=",sha(out/"manifest.json"))
    print("SCREENING_COMPLETE_CANDIDATE_REVIEW_PENDING")
    print("NO_GAUSSIAN_SUBMISSION")

if __name__=="__main__":
    main()
