#!/usr/bin/env python3
"""Three-pose matched orbital figures. Preserve the accepted Flat pilot."""
import argparse
import csv
import json
import os
import platform
import subprocess
from pathlib import Path
from collections import Counter

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
import skimage
import ase
from ase.units import Bohr
from analyze_orbital_cubes import read_cube
from render_flat_fmo_pilot import BASE, ISO, PHASE, sha, extract, bonds

PILOT = BASE.parent / "visualizations" / "VIS-ERL-FLAT-FMO-PILOT-001"
POSES = {"flat":"CUBEGEN-ERLOTINIB-FLAT-FMO-PILOT-001",
         "slipped":"CUBEGEN-ERLOTINIB-SLIPPED-FMO-001",
         "edge":"CUBEGEN-ERLOTINIB-EDGE-FMO-001"}
ORIGINAL_PNG = "a54bc1169433ae4365c4b61b977baf880beacd6bc1701497bc1de41337f49f6f"
PILOT_HASHES = {
 "flat_fmo_pilot.png": ORIGINAL_PNG,
 "geometry_and_frame.npz":"a3ac8e482dbdab6b2277d044e760ad9c12e4bc17b1f11d9815cd8eb2cc232c49",
 "homo_negative.npz":"190065de06b9c21936b6c34e3927cae3ca6be69042e13f0fee04a96995aff339",
 "homo_positive.npz":"73bf1a493c4b3dbfc558e3b91ec23a0577b5c7d619da81aa4e8bae59837a53b2",
 "lumo_negative.npz":"cb93c55c9c8a69618c9b3ef65f648cbff4e1d0bfe9ae1ecd6a97790c1d86899b",
 "lumo_positive.npz":"2492840ee61ebe2e75da5dc2a1648900d389301aac95881200291456122b7244"}
COLORS = {1:"#C8CDD0",6:"#525A60",7:"#3164A0",8:"#C23B39"}
VIEWS = {"face_on":(75,-90), "side_oblique":(12,-75)}

def fit(mobile, target):
    """Row-vector, proper rotation, no reflection, atom-index correspondence."""
    c = mobile.mean(axis=0)
    t = target.mean(axis=0)
    u, _, vt = np.linalg.svd((mobile-c).T @ (target-t))
    s = np.eye(3)
    s[-1,-1] = np.sign(np.linalg.det(u @ vt))
    rot = u @ s @ vt
    rms = np.sqrt(np.mean(np.sum(((mobile-c)@rot+t-target)**2,axis=1)))
    if not np.isclose(np.linalg.det(rot),1,atol=1e-10):
        raise ValueError("Improper rotation")
    # Return center compatible with the pilot's extract(data, sign, center, rot).
    return c-t@rot.T, rot, float(rms)

def self_test():
    a=np.array([[0.,0.,0.],[1.,0.,0.],[0.,2.,0.],[0.,0.,3.]])
    q=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
    b=a@q+np.array([3.,4.,5.])
    c,r,rms=fit(a,b)
    assert rms<1e-10 and np.allclose((a-c)@r,b)

def load_pair(pose, qc):
    pair={}
    source={}
    for orb,idx in (("HOMO",286),("LUMO",287)):
        path=BASE/POSES[pose]/f"erlotinib_{pose}_m062x_{orb.lower()}.cube"
        digest=sha(path)
        if digest!=qc[(pose,orb)]["cube_sha256"] or qc[(pose,orb)]["qc_status"]!="PASS":
            raise ValueError(f"{pose} {orb}: canonical hash mismatch")
        data=read_cube(path)
        if data["nat"]!=127 or data["mo_index"]!=idx or abs(data["norm2"]-1)>.01:
            raise ValueError(f"{pose} {orb}: cube QC")
        pair[orb]=data
        source[orb]={"path":str(path),"sha256":digest,"mo_index":idx,
                     "grid":data["dims"],"norm":data["norm2"]}
    a,b=pair.values()
    if a["dims"]!=b["dims"] or any(not np.allclose(a[k],b[k],rtol=0,atol=1e-10) for k in ("atoms","origin","vecs")):
        raise ValueError(f"{pose}: inconsistent pair")
    z=a["atoms"][:,0].astype(int)
    if Counter(z[:75])!=Counter({6:55,1:18,8:2}) or Counter(z[75:])!=Counter({6:22,1:23,7:3,8:4}):
        raise ValueError(f"{pose}: fragment formula")
    return pair, source, z, a["atoms"][:,2:5]*Bohr

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--outdir",type=Path,required=True)
    args=ap.parse_args()
    if args.outdir.exists(): raise SystemExit("Refusing existing output directory")
    self_test()
    pm=json.loads((PILOT/"manifest.json").read_text())
    if pm["analysis_id"]!=PILOT.name or pm["isovalue_au"]!=ISO or pm["outputs"]!=PILOT_HASHES:
        raise ValueError("Unexpected Flat pilot manifest")
    for name,digest in PILOT_HASHES.items():
        if sha(PILOT/name)!=digest: raise ValueError(f"Flat pilot hash mismatch: {name}")
    with (BASE/"erlotinib_fmo_cube_qc_comparison.tsv").open() as f:
        qc={(r["pose"],r["orbital"]):r for r in csv.DictReader(f,delimiter="\t")}
    with np.load(PILOT/"geometry_and_frame.npz",allow_pickle=False) as g:
        zref=g["atomic_numbers"]
        ref=g["xyz_aligned_angstrom"]
        rawref=g["xyz_angstrom"]
        cref=g["center_angstrom"]
        rref=g["rotation_columns"]
    mask=np.flatnonzero((np.arange(len(zref))<75)&(zref==6)&(np.arange(len(zref))!=71))
    if len(mask)!=54 or zref[71]!=6: raise ValueError("Carrier index mask")
    if not np.allclose((rawref-cref)@rref,ref,atol=1e-9) or not np.allclose(rref.T@rref,np.eye(3),atol=1e-9) or not np.isclose(np.linalg.det(rref),1):
        raise ValueError("Flat frame inconsistency")
    scenes={}
    allcoords=[]
    meta={"analysis_id":args.outdir.name,"reference_pilot":PILOT.name,
          "pilot_manifest_sha256":sha(PILOT/"manifest.json"),"pilot_outputs":PILOT_HASHES,
          "isovalue_au":ISO,"alignment":"Proper rigid least squares on matching 54 basal carbon indices to Flat pilot frame; no scaling/reflection",
          "alignment_review_limit_angstrom":0.5,"camera":VIEWS,"phase_colors":PHASE,
          "phase_note":"Overall sign of each MO is arbitrary; not charge.",
          "bond_rule":"Within-fragment distance <=1.20 times ASE covalent radii sum; display only",
          "python":platform.python_version(),"numpy":np.__version__,"matplotlib":matplotlib.__version__,
          "skimage":skimage.__version__,"ase":ase.__version__,
          "git_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
          "slurm_job_id":os.getenv("SLURM_JOB_ID","NA"),"poses":{}}
    for pose in POSES:
        pair,source,z,raw=load_pair(pose,qc)
        if not np.array_equal(z,zref): raise ValueError(f"{pose}: atom sequence mismatch")
        if pose=="flat":
            if not np.allclose(raw,rawref,atol=1e-9,rtol=0): raise ValueError("Flat geometry differs")
            c,rot,rms=cref,rref,0.
        else:
            c,rot,rms=fit(raw[mask],ref[mask])
        if rms>.5: raise ValueError(f"{pose}: carrier registration RMSD={rms:.6f} A exceeds review limit")
        xyz=(raw-c)@rot
        edges=bonds(raw,z)
        meshes={}
        details={"source":source,"registration_rmsd_angstrom":rms,
                 "center_angstrom":c.tolist(),"rotation_columns":rot.tolist(),"meshes":{}}
        for orb in ("HOMO","LUMO"):
            for phase,sign in (("positive",1),("negative",-1)):
                key=f"{orb.lower()}_{phase}"
                if pose=="flat":
                    with np.load(PILOT/f"{key}.npz",allow_pickle=False) as f:
                        v,faces=f["vertices_angstrom_aligned"],f["faces"]
                    b=pm["mesh"][key]["boundary_abs_max"]
                    if (len(v),len(faces))!=(pm["mesh"][key]["vertices"],pm["mesh"][key]["faces"]):
                        raise ValueError("Flat mesh count mismatch")
                else:
                    v,faces,b=extract(pair[orb],sign,c,rot)
                if v.ndim!=2 or v.shape[1]!=3 or not np.isfinite(v).all() or faces.ndim!=2 or faces.shape[1]!=3 or not np.issubdtype(faces.dtype,np.integer) or not len(faces) or faces.min()<0 or faces.max()>=len(v) or b>=ISO:
                    raise ValueError(f"{pose} {key}: invalid mesh")
                meshes[(orb,phase)]=(v,faces)
                allcoords.append(v)
                details["meshes"][key]={"vertices":len(v),"faces":len(faces),"boundary_abs_max":b}
                print(f"PASS {pose} {key}: vertices={len(v)} faces={len(faces)} boundary={b:.6g}",flush=True)
        allcoords.append(xyz)
        scenes[pose]=(xyz,z,edges,meshes)
        meta["poses"][pose]=details
        print(f"PASS {pose} carrier registration RMSD={rms:.6f} A",flush=True)
    lo=np.concatenate(allcoords).min(axis=0)-.65
    hi=np.concatenate(allcoords).max(axis=0)+.65
    meta["shared_bounds_angstrom"]=[lo.tolist(),hi.tolist()]
    args.outdir.mkdir(parents=True,exist_ok=False)
    for pose,(xyz,z,edges,meshes) in scenes.items():
        np.savez_compressed(args.outdir/f"{pose}_geometry.npz",xyz_aligned_angstrom=xyz,
                            atomic_numbers=z,bonds_display=np.asarray(edges))
        if pose!="flat":
            for (orb,phase),(v,f) in meshes.items():
                np.savez_compressed(args.outdir/f"{pose}_{orb.lower()}_{phase}.npz",vertices_angstrom_aligned=v,faces=f)
    for view,(elev,azim) in VIEWS.items():
        fig=plt.figure(figsize=(15,9),facecolor="white")
        for ri,orb in enumerate(("HOMO","LUMO")):
            for ci,(pose,(xyz,z,edges,meshes)) in enumerate(scenes.items()):
                ax=fig.add_subplot(2,3,ri*3+ci+1,projection="3d",computed_zorder=False)
                # One collection for both phases allows a joint face-depth sort.
                tris=[]; rgba=[]
                for phase in ("positive","negative"):
                    v,f=meshes[(orb,phase)]
                    tris.append(v[f])
                    rgba.extend([matplotlib.colors.to_rgba(PHASE[phase],.46)]*len(f))
                ax.add_collection3d(Poly3DCollection(np.concatenate(tris),facecolors=rgba,edgecolor="none",zorder=2))
                ax.add_collection3d(Line3DCollection([[xyz[a],xyz[b]] for a,b in edges],colors="#596167",linewidths=.8,zorder=1))
                ax.scatter(*xyz.T,s=[7 if a==1 else 17 for a in z],c=[COLORS[a] for a in z],depthshade=False,zorder=3)
                ax.set(xlim=(lo[0],hi[0]),ylim=(lo[1],hi[1]),zlim=(lo[2],hi[2]))
                ax.set_box_aspect(hi-lo,zoom=1.18)
                ax.set_proj_type("ortho")
                ax.view_init(elev=elev,azim=azim)
                ax.set_axis_off()
                ax.set_title(f"{pose.capitalize()} | {orb} {286 if ri==0 else 287}",fontsize=14,pad=0)
        fig.suptitle(f"Erlotinib / COOH-GQD — {view.replace('_',' ')}",fontsize=22,y=.975)
        handles=[Patch(color=PHASE["positive"],label="+0.020 a.u."),Patch(color=PHASE["negative"],label="-0.020 a.u.")]
        handles += [Line2D([0],[0],marker="o",color="none",markerfacecolor=COLORS[z],label=name) for z,name in ((6,"C"),(7,"N"),(8,"O"),(1,"H"))]
        fig.legend(handles=handles,loc="lower center",ncol=6,bbox_to_anchor=(.5,.06),frameon=False)
        fig.text(.5,.025,"M06-2X/6-311+G(d,p), SMD water | Shared carrier frame and scale | Orbital phase is not charge.",ha="center",fontsize=11)
        fig.subplots_adjust(left=.015,right=.985,top=.92,bottom=.12,wspace=.02,hspace=.03)
        fig.savefig(args.outdir/f"erlotinib_fmo_{view}.png",dpi=220)
        plt.close(fig)
    meta["outputs"]={p.name:sha(p) for p in sorted(args.outdir.iterdir()) if p.is_file()}
    (args.outdir/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print("THREE_POSE_FMO_RENDER_EXECUTION=PASS")
    print("VISUAL_REVIEW=PENDING")

if __name__=="__main__":
    main()
