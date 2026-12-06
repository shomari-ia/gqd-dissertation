#!/usr/bin/env python3
"""Independent audit of archived Erlotinib screening; no embeddings or optimization."""
import argparse
import base64
import gzip
import hashlib
import json
import itertools
from pathlib import Path
import subprocess
import numpy as np
from rdkit import Chem, rdBase
from rdkit.Chem import AllChem, rdMolAlign, rdMolTransforms, Lipinski

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,required=True)
    ap.add_argument("--package",type=Path,required=True)
    args=ap.parse_args()
    p=args.package
    expected={
        "atom_map.tsv":"36a01a005bb6414c3899dedbf853f6696a59904224d369e614bad9e730fe7e0a",
        "candidate_038.xyz":"5020f7b6b1180ef315feebee49d86825e5d1ac0449f3a79913f9f8a92288afa6",
        "candidate_040.xyz":"77597fda8037e07b98ac6d4c3e12495efb2943f5eea484b0ce610bd44df1830f",
        "candidate_046.xyz":"d1da04e3583ce9c65a237c4507d7d63ea5f5112c1c5fd6a34b15d7eaf19857f1",
        "embedded_and_screened.sdf":"d7e388bfa75b55bfb802fd99b5971aa60f4305070ab8adf7a1e09006cdff0089",
        "manifest.json":"651ba3e9c28a5f7c3df6fd4bf91db5299b8a18a4df1e29f7db7ff01cdee84e7b",
        "reference.xyz":"d203adfb4d245f8ef5e9a33248612e348e64ad49f5b1673711fec87cc68c939a",
        "screening.json":"e912cb1d35d556ef96a663f55208037a5340e2a794cc65db67ac9dfe25818920",
    }
    require({f.name for f in p.iterdir()}==set(expected),"Package inventory")
    for n,h in expected.items():
        require((p/n).is_file() and digest(p/n)==h,"Package hash: "+n)
    m=json.loads((p/"manifest.json").read_text())
    s=json.loads((p/"screening.json").read_text())
    require(set(m["files"])==set(expected)-{"manifest.json"},"Manifest inventory")
    for n,v in m["files"].items():
        require(v["sha256"]==expected[n] and v["bytes"]==(p/n).stat().st_size,"Manifest file: "+n)
    require(m["source_git_blobs"]=={
        "structures/raw/erlotinib_pubchem_cid176870_3d.sdf":"a46925eb85ef3dd161a8be18b91ba82aaa6e742c",
        "structures/prepared/erlotinib_mmff94_prep_v01.mol":"b78e0d9a779d26c6e6f5f784fa71f93fbacce0c3",
        "structures/accepted/erlotinib_b3lyp_accepted.xyz":"7a376d9c51cfd8457abdd938e24eaeefc3d57a2f"},"Manifest sources")
    for n,h in m["source_git_blobs"].items():
        require(subprocess.check_output(["git","hash-object",str(args.root/n)],text=True,cwd=args.root).strip()==h,"Source blob: "+n)
        require(digest(args.root/n)==m["source_sha256"][n],"Source SHA: "+n)
    require(m["seed"]==20261206 and m["rdkit_version"]==rdBase.rdkitVersion,"Seed/version")
    require((p/"reference.xyz").read_bytes()==(args.root/"structures/accepted/erlotinib_b3lyp_accepted.xyz").read_bytes(),"Reference byte identity")
    raw=Chem.SDMolSupplier(str(args.root/"structures/raw/erlotinib_pubchem_cid176870_3d.sdf"),removeHs=False)[0]
    require(raw is not None,"Raw molecule")
    def signature(mol):
        return ([(a.GetAtomicNum(),a.GetFormalCharge(),a.GetIsotope(),a.GetNumRadicalElectrons(),str(a.GetChiralTag())) for a in mol.GetAtoms()],
            sorted((min(b.GetBeginAtomIdx(),b.GetEndAtomIdx()),max(b.GetBeginAtomIdx(),b.GetEndAtomIdx()),str(b.GetBondType())) for b in mol.GetBonds()))
    sig=signature(raw)
    elements=[a.GetSymbol() for a in raw.GetAtoms()]
    def from_xyz(path):
        lines=path.read_text().splitlines()
        rows=[l.split() for l in lines[2:]]
        require(lines[0]=="52" and len(rows)==52 and [r[0] for r in rows]==elements,"XYZ identity "+path.name)
        x=np.array([[float(v) for v in r[1:]] for r in rows])
        require(x.shape==(52,3) and np.isfinite(x).all(),"XYZ finite "+path.name)
        mol=Chem.Mol(raw);mol.RemoveAllConformers();c=Chem.Conformer(52);c.Set3D(True)
        for i,v in enumerate(x): c.SetAtomPosition(i,tuple(map(float,v)))
        mol.AddConformer(c,assignId=True)
        return mol
    ref=from_xyz(p/"reference.xyz")
    def connectivity(mol):
        x=mol.GetConformer().GetPositions()
        r=np.array([{"C":.76,"H":.31,"N":.71,"O":.66}[e] for e in elements])
        d=np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)
        pairs=set(map(tuple,np.argwhere(np.triu((d>.4)&(d<=r[:,None]+r[None,:]+.45),1))))
        return np.isfinite(x).all() and pairs=={(i,j) for i,j,_ in sig[1]}
    require(connectivity(ref),"Reference graph")
    records={r["id"]:r for r in s["records"]}
    require(len(records)==50 and s["requested"]==s["embedded"]==50 and s["embedding_shortfall"]==0,"Record count")
    mols={}
    energy_error=0.
    for mol in Chem.SDMolSupplier(str(p/"embedded_and_screened.sdf"),removeHs=False):
        require(mol is not None and signature(mol)==sig and connectivity(mol),"SDF molecule identity")
        cid=int(mol.GetProp("candidate_id"))
        require(cid in records and cid not in mols,"Candidate ID")
        rec=records[cid]
        require(json.loads(mol.GetProp("screening_record"))==rec and rec["mmff_status"]==0 and rec["eligible"] and rec["geometry_ok"],"Screen record")
        props=AllChem.MMFFGetMoleculeProperties(mol,mmffVariant="MMFF94")
        ff=AllChem.MMFFGetMoleculeForceField(mol,props)
        e=float(ff.CalcEnergy())
        require(np.isfinite(e),"MMFF energy")
        energy_error=max(energy_error,abs(e-rec["energy_kcal_mol"]))
        mols[cid]=mol
    require(set(mols)==set(records),"Complete SDF")
    # V2000 SDF coordinates are rounded to four decimals; re-evaluation is not exact.
    require(energy_error<=.05,"Rounded SDF energy discrepancy")
    heavy=Chem.RemoveHs(raw)
    maps=heavy.GetSubstructMatches(heavy,uniquify=False,useChirality=True,maxMatches=10001)
    require(len(maps)==1 and tuple(maps[0])==tuple(range(29)) and m["symmetry_map_count"]==1,"Heavy graph mapping")
    heavy_idx=[i for i,e in enumerate(elements) if e!="H"]
    require([i+1 for i in heavy_idx]==m["heavy_atom_mapping_1based"],"Heavy mapping")
    rot=sorted(set(tuple(sorted(q)) for q in heavy.GetSubstructMatches(Lipinski.RotatableBondSmarts)))
    tors=[]
    for j,k in rot:
        tors.extend((a.GetIdx(),j,k,b.GetIdx()) for a in heavy.GetAtomWithIdx(j).GetNeighbors() if a.GetIdx()!=k for b in heavy.GetAtomWithIdx(k).GetNeighbors() if b.GetIdx()!=j)
    full_tors=[tuple(heavy_idx[i] for i in q) for q in tors]
    require(sorted(tuple(i+1 for i in q) for q in full_tors)==sorted(map(tuple,m["torsions_1based"])) and len(tors)==14,"Torsion set")
    def compare(a,b):
        aa=Chem.RemoveHs(a);bb=Chem.RemoveHs(b)
        rms=float(rdMolAlign.AlignMol(aa,bb,atomMap=[(i,i) for i in range(29)],reflect=False))
        delta=max(abs((rdMolTransforms.GetDihedralDeg(a.GetConformer(),*q)-rdMolTransforms.GetDihedralDeg(b.GetConformer(),*q)+180)%360-180) for q in full_tors)
        return [rms,delta]
    refs={i:compare(mol,ref) for i,mol in mols.items()}
    pairs={}
    max_r=0.;max_t=0.
    def compare_recorded(actual,recorded):
        nonlocal max_r,max_t
        require(len(recorded)==1,"Recorded symmetry count")
        max_r=max(max_r,abs(actual[0]-recorded[0][0]))
        max_t=max(max_t,abs(actual[1]-recorded[0][1]))
    for i,v in refs.items(): compare_recorded(v,s["reference_comparisons"][str(i)])
    for i,j in itertools.combinations(sorted(mols),2): pairs[i,j]=compare(mols[i],mols[j])
    for k,v in s["pair_comparisons"].items():
        i,j=map(int,k.split(":"));compare_recorded(pairs[tuple(sorted((i,j)))],v)
    require(max_r<=.001 and max_t<=.1,"Independent comparison discrepancies")
    ranked=sorted(records,key=lambda i:(records[i]["energy_kcal_mol"],i))
    sensitivity=[]; excluded=[]
    for r,t in [(.35,20),(.50,30),(.75,45)]:
        reps=[];other=[]
        def dup(v):return v[0]<=r and v[1]<=t
        for i in ranked:
            if dup(refs[i]): other.append({"id":i,"classification":"reference_equivalent"});continue
            match=next((j for j in reps if dup(pairs[tuple(sorted((i,j)))])),None)
            if match is None: reps.append(i)
            else: other.append({"id":i,"classification":f"duplicate_of_{match}"})
        sensitivity.append({"rmsd_A":r,"torsion_deg":t,"representatives":len(reps),"top3":reps[:3]})
        if r==.50: excluded=other
    require(sensitivity==s["threshold_sensitivity"],"Independent selection changed")
    require(excluded==[r for r in s["classification"] if r["classification"]!="distinct_representative"],"Exclusion discrepancy")
    selected=s["selected"];require(selected==[46,40,38],"Selected IDs")
    exact={i:from_xyz(p/f"candidate_{i:03d}.xyz") for i in selected}
    exact_ref={str(i):compare(mol,ref) for i,mol in exact.items()}
    exact_pairs={f"{i}:{j}":compare(exact[i],exact[j]) for i,j in itertools.combinations(selected,2)}
    for i,mol in exact.items():
        require(connectivity(mol),"Selected graph")
        require(np.max(np.abs(mol.GetConformer().GetPositions()-mols[i].GetConformer().GetPositions()))<=.000051,"Selected XYZ/SDF coordinate identity")
        v=exact_ref[str(i)];require(abs(v[0]-s["reference_comparisons"][str(i)][0][0])<1e-6 and abs(v[1]-s["reference_comparisons"][str(i)][0][1])<1e-4,"Exact reference comparison")
    require(all(v[0]>.75 or v[1]>45 for v in list(exact_ref.values())+list(exact_pairs.values())),"Selected structures not distinct at broadest tested thresholds")
    report={"archive_sha256":expected,"rdkit_version":rdBase.rdkitVersion,"audit_script_sha256":digest(Path(__file__)),"count":len(mols),"sdf_energy_max_error_kcal_mol":energy_error,"rounded_sdf_rmsd_max_error_A":max_r,"rounded_sdf_torsion_max_error_deg":max_t,"threshold_sensitivity":sensitivity,"excluded_primary":excluded,"selected":selected,"exact_reference_comparisons":exact_ref,"exact_mutual_comparisons":exact_pairs,"status":"INDEPENDENT_SCREENING_QC_PASS_VISUAL_REVIEW_PENDING"}
    print(json.dumps(report,indent=2))
    # Compact transfer: exact selected XYZs, original manifest and atom map.
    # Full ensemble and screening JSON stay on Magnolia with verified hashes.
    packet={}
    for n in ["candidate_046.xyz","candidate_040.xyz","candidate_038.xyz","manifest.json","atom_map.tsv"]:
        b=(p/n).read_bytes();packet[n]={"sha256":expected[n],"bytes":len(b),"content_base64":base64.b64encode(b).decode()}
    b=(json.dumps(report,indent=2,sort_keys=True)+"\n").encode()
    packet["independent_audit.json"]={"sha256":hashlib.sha256(b).hexdigest(),"bytes":len(b),"content_base64":base64.b64encode(b).decode()}
    enc=base64.b64encode(gzip.compress(json.dumps(packet,sort_keys=True).encode(),mtime=0)).decode()
    print("=== ERL CANDIDATE REVIEW PACKAGE BEGIN ===")
    for i in range(0,len(enc),76):print(enc[i:i+76])
    print("=== ERL CANDIDATE REVIEW PACKAGE END ===")
    print("ERLOTINIB_INDEPENDENT_SCREENING_QC=PASS")
    print("NO_GAUSSIAN_SUBMISSION")

if __name__=="__main__":
    main()
