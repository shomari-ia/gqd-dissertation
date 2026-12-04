#!/usr/bin/env python3
"""Three-pose NCI comparison from accepted sources; no quantum reruns."""
import argparse
import csv
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
import scipy
from scipy.ndimage import map_coordinates
import skimage
from skimage.measure import marching_cubes
from ase.units import Bohr
from render_flat_nci_pilot import SRC, ROOT, HASHES, FMO, FMO_HASH, ISO, LIMIT, COLORS
from render_flat_fmo_pilot import bonds, sha
from render_erlotinib_fmo_comparison import BASE, fit, self_test, load_pair, VIEWS
from analyze_critic2_nci import read_dat

NCI = SRC.parent
PILOT = NCI.parent / "visualizations" / "VIS-ERL-FLAT-NCI-PILOT-001"
PILOT_MANIFEST = "d6738df5e71e510422b556c194f8155f089cc763e1273d983dddc289e7711f05"
PILOT_HASHES = {
    "flat_geometry.npz": "72cee5f837ee18b882e2837bb1f77310b738942787e481dcace9b5338cca1a83",
    "flat_nci_mesh.npz": "611fcbb92751220ed40a1fc298da7297f0d2e3b96bb5fca6f3ebc769c0b4d348",
    "flat_nci_pilot.png": "b6b472f1af334361fffd44687844497d7f77a990c935073a40774fce4b97691a"}
SUFFIXES = (".dat", "-dens.cube", "-grad.cube", "-pdens.cube", ".vmd")
POSES = {
    "flat": (SRC, ROOT, (206,181,101), HASHES, 119493, 10831),
    "slipped": (NCI/"CRITIC2-ERLOTINIB-SLIPPED-NCI-001", "erlotinib_slipped_nci_v01",
        (224,179,103), dict(zip(SUFFIXES, (
        "88d217988bd56c061f489f1969ed7b8a8824568f7ba704ecb7321347fdaba26f",
        "4fd4ee075adbff2a3ae7a142286d4b8c1025ac89e9fc9677a2a090cbcad0a278",
        "9a9328ad6a76ccebcad01f07a289f2419c3887b53ebdfdf74a7fe603e6cad30e",
        "48d72d853950808852f5cc2e12dc321701dad4e7ee07a427b37a3f38675521ea",
        "0fd1fec6b9510830c0ef9530c48eb1749f3c1beeee791e2993bdc8debfccac1c"))), 121321, 11397),
    "edge": (NCI/"CRITIC2-ERLOTINIB-EDGE-NCI-001", "erlotinib_edge_nci_v01",
        (297,170,162), dict(zip(SUFFIXES, (
        "ade651b0f733990a033602d289d0019dfa5258823b1c13935ba911e090e34539",
        "3ece3623d756b0abc087e8573018007d9fe74e5ee856628285cc8fccded3e6d5",
        "a67d4825e034110a25120a01db032a8bdb763c0d4159fb6a565dabfd9a1ad35e",
        "30b15df193e7e5f01e028af5cce4ef17af54d6d6f9d9af70d7f0b338a0705e57",
        "e68860d61cb8d69533c71ed8139d68a95930eab1325acbe147385c9d834311ad"))), 11599, 200)
}

def cube(path, dims, values=True):
    with path.open() as f:
        f.readline(); f.readline()
        h=f.readline().split()
        nat=int(h[0])
        origin=np.array(h[1:4],float)
        axes=[f.readline().split() for _ in range(3)]
        actual=tuple(int(a[0]) for a in axes)
        vec=np.array([a[1:4] for a in axes],float)
        if nat!=127 or actual!=dims or not np.isfinite(origin).all() or not np.allclose(vec,np.eye(3)*.188973,rtol=0,atol=1e-9):
            raise ValueError(f"Unexpected cube grid: {path}")
        atoms=np.array([f.readline().split()[:5] for _ in range(nat)],float)
        if atoms.shape!=(127,5) or not np.isfinite(atoms).all():
            raise ValueError(f"Invalid cube atoms: {path}")
        field=None
        if values:
            raw=f.read()
            field=np.fromstring(raw.replace("D","E").replace("d","e"),sep=" ",dtype=np.float64)
            if field.size!=np.prod(dims) or not np.isfinite(field).all():
                raise ValueError(f"Invalid field length or values: {path}")
            field=field.reshape(dims,order="C")
        return origin,vec,atoms,field

def surface(d,g,dims,center,rot):
    field=g[3]
    if field.min()<0 or not field.min()<ISO<field.max():
        raise ValueError("Invalid RDG range")
    boundary=[float(np.min(np.take(field,i,axis=a))) for a in range(3) for i in (0,-1)]
    if min(boundary)<=ISO:
        raise ValueError("RDG sublevel touches cube boundary")
    v,f,_,_=marching_cubes(field,level=ISO,allow_degenerate=False)
    cart=((d[0]+v@d[1])*Bohr-center)@rot
    sd=map_coordinates(d[3],v.T,order=1,mode="nearest",prefilter=False)/100.
    low=np.floor(v).astype(int)
    high=np.minimum(low+1,np.array(dims)-1)
    sv=np.zeros(len(v),bool)
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):
                idx=np.column_stack((high[:,0] if a else low[:,0],high[:,1] if b else low[:,1],high[:,2] if c else low[:,2]))
                sv |= field[tuple(idx.T)]>=99.999
    sf=np.any(sv[f],axis=1)
    return cart,f,sd,sv,sf,boundary

def check_mesh(v,f,sd,sv,sf):
    if v.ndim!=2 or v.shape[1]!=3 or not len(v) or not np.isfinite(v).all():
        raise ValueError("Invalid vertices")
    if f.ndim!=2 or f.shape[1]!=3 or not len(f) or not np.issubdtype(f.dtype,np.integer) or f.min()<0 or f.max()>=len(v):
        raise ValueError("Invalid faces")
    if sd.shape!=(len(v),) or not np.isfinite(sd).all() or sv.shape!=(len(v),) or sf.shape!=(len(f),) or not np.array_equal(sf,np.any(sv[f],axis=1)):
        raise ValueError("Invalid density or sentinel arrays")

def synthetic_test():
    self_test()
    x,y,z=np.indices((9,9,9),dtype=float)
    grad=((x-4)**2+(y-4)**2+(z-4)**2)/9
    d=(np.zeros(3),np.eye(3),None,np.full(grad.shape,-1.))
    g=(None,None,None,grad)
    v,f,sd,sv,sf,b=surface(d,g,grad.shape,np.zeros(3),np.eye(3))
    check_mesh(v,f,sd,sv,sf)
    if not np.allclose(sd,-.01) or min(b)<=ISO or sf.any():
        raise ValueError("Synthetic contour/scaling test failed")
    print("SYNTHETIC_NCI_TEST=PASS",flush=True)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--outdir",type=Path)
    ap.add_argument("--self-test",action="store_true")
    args=ap.parse_args()
    synthetic_test()
    if args.self_test: return
    if args.outdir is None or args.outdir.exists():
        raise SystemExit("New --outdir required; refusing existing directory")
    if sha(PILOT/"manifest.json")!=PILOT_MANIFEST or sha(FMO)!=FMO_HASH:
        raise ValueError("Flat reference manifest/frame mismatch")
    pm=json.loads((PILOT/"manifest.json").read_text())
    if pm["outputs"]!=PILOT_HASHES or pm["rdg_isovalue"]!=ISO or pm["density_cube_divisor"]!=100:
        raise ValueError("Flat manifest mismatch")
    for name,digest in PILOT_HASHES.items():
        if sha(PILOT/name)!=digest: raise ValueError(f"Flat pilot artifact mismatch: {name}")
    with np.load(FMO,allow_pickle=False) as p:
        ref,zref=p["xyz_aligned_angstrom"],p["atomic_numbers"]
    mask=np.arange(54)
    if len(zref)!=127 or not np.all(zref[mask]==6):
        raise ValueError("Carrier reference indices")
    qcpath=BASE/"erlotinib_fmo_cube_qc_comparison.tsv"
    with qcpath.open() as f:
        qc={(r["pose"],r["orbital"]):r for r in csv.DictReader(f,delimiter="\t")}
    scenes={}; scatter={}; allcoords=[]
    meta={"analysis_id":args.outdir.name,"flat_manifest_sha256":PILOT_MANIFEST,
          "flat_outputs":PILOT_HASHES,"fmo_frame_sha256":FMO_HASH,
          "fmo_qc_table_sha256":sha(qcpath),"rdg_isovalue":ISO,"density_cube_divisor":100,
          "signed_density_color_limits_au":[-LIMIT,LIMIT],"camera":VIEWS,
          "alignment":"Proper 54 basal-carbon fit to Flat frame; within-pose comparison to accepted FMO geometry, max deviation 0.01 A; cross-pose carrier RMSD review limit 0.5 A.",
          "masking_note":"Same >=99.999 adjacency diagnostic as Flat pilot; no faces dropped. Counts are diagnostics, not energy or grid convergence.",
          "scatter_note":"Original unscaled .dat columns; no density divisor applied to .dat. Common full-range axes plus shared near-zero detail; zoom exclusions recorded.",
          "python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,
          "skimage":skimage.__version__,"matplotlib":matplotlib.__version__,
          "git_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
          "slurm_job_id":os.getenv("SLURM_JOB_ID","NA"),"poses":{}}
    for pose,(src,root,dims,hashes,nrows,nlow) in POSES.items():
        sources={}
        for suffix,digest in hashes.items():
            p=src/(root+suffix)
            if sha(p)!=digest: raise ValueError(f"Source mismatch: {p}")
            sources[str(p)]=digest
        data=read_dat(src/(root+".dat"))
        if data.shape!=(nrows,2) or not np.isfinite(data).all() or np.count_nonzero(data[:,1]<=ISO)!=nlow:
            raise ValueError(f"{pose}: .dat QC mismatch")
        scatter[pose]=data
        details={"source_hashes":sources,"grid":dims,"dat_rows":nrows,"low_rdg_points":nlow,
                 "dat_signed_density_range_au":[float(data[:,0].min()),float(data[:,0].max())],
                 "zoom_excluded_rows":int(np.count_nonzero(np.abs(data[:,0])>LIMIT))}
        if pose=="flat":
            with np.load(PILOT/"flat_geometry.npz",allow_pickle=False) as p:
                xyz,z,edges=p["xyz_aligned_angstrom"],p["atomic_numbers"],p["bonds_display"]
            with np.load(PILOT/"flat_nci_mesh.npz",allow_pickle=False) as p:
                v,f,sd,sv,sf=(p[k] for k in ("vertices_angstrom_aligned","faces","signed_density_au","sentinel_adjacent_vertices","sentinel_adjacent_faces"))
            maxdev=float(np.linalg.norm(xyz-ref,axis=1).max())
            rms=pm["registration_rmsd_angstrom"]
            cross=float(np.sqrt(np.mean(np.sum((xyz[mask]-ref[mask])**2,axis=1))))
            boundary=pm["boundary_rdg_min"]
            details.update({"center_angstrom":pm["center_angstrom"],"rotation_columns":pm["rotation_columns"],"reused_flat_mesh":True})
        else:
            pair,fmo_sources,z,raw=load_pair(pose,qc)
            if not np.array_equal(z,zref): raise ValueError(f"{pose}: FMO atom order")
            del pair
            c0,r0,cross=fit(raw[mask],ref[mask])
            target=(raw-c0)@r0
            if cross>.5: raise ValueError(f"{pose}: carrier registration review limit")
            d=cube(src/(root+"-dens.cube"),dims)
            g=cube(src/(root+"-grad.cube"),dims)
            p=cube(src/(root+"-pdens.cube"),dims,False)
            for other in (g,p):
                if any(not np.allclose(d[i],other[i],rtol=0,atol=1e-8) for i in (0,1,2)):
                    raise ValueError(f"{pose}: cube header mismatch")
            if not np.array_equal(d[2][:,0],z): raise ValueError(f"{pose}: NCI atom order")
            nci_raw=d[2][:,2:5]*Bohr
            center,rot,rms=fit(nci_raw[mask],target[mask])
            xyz=(nci_raw-center)@rot
            maxdev=float(np.linalg.norm(xyz-target,axis=1).max())
            edges=np.asarray(bonds(nci_raw,z))
            v,f,sd,sv,sf,boundary=surface(d,g,dims,center,rot)
            del d,g,p
            details.update({"center_angstrom":center.tolist(),"rotation_columns":rot.tolist(),
                            "fmo_sources":fmo_sources,"reused_flat_mesh":False})
        if not np.array_equal(z,zref) or xyz.shape!=(127,3) or not np.isfinite(xyz).all() or maxdev>.01 or min(boundary)<=ISO:
            raise ValueError(f"{pose}: geometry/boundary QC")
        check_mesh(v,f,sd,sv,sf)
        if pose=="flat" and (len(v),len(f))!=(pm["vertices"],pm["faces"]):
            raise ValueError("Flat mesh count mismatch")
        details.update({"same_geometry_max_atom_deviation_angstrom":maxdev,
                        "same_geometry_registration_rmsd_angstrom":rms,
                        "cross_pose_carrier_rmsd_angstrom":cross,"boundary_rdg_min":boundary,
                        "vertices":len(v),"faces":len(f),"signed_density_vertex_range_au":[float(sd.min()),float(sd.max())],
                        "vertices_below_color_range":int(np.count_nonzero(sd<-LIMIT)),
                        "vertices_above_color_range":int(np.count_nonzero(sd>LIMIT)),
                        "sentinel_adjacent_vertices":int(sv.sum()),"sentinel_adjacent_faces":int(sf.sum())})
        meta["poses"][pose]=details
        scenes[pose]=(xyz,z,edges,v,f,sd,sv,sf)
        allcoords.extend((xyz,v))
        print(f"PASS {pose}: vertices={len(v)} faces={len(f)} max_geom_error={maxdev:.8g} A sentinel_faces={sf.sum()}",flush=True)
    lo=np.concatenate(allcoords).min(axis=0)-.65
    hi=np.concatenate(allcoords).max(axis=0)+.65
    meta["shared_bounds_angstrom"]=[lo.tolist(),hi.tolist()]
    args.outdir.mkdir(parents=True,exist_ok=False)
    for pose,(xyz,z,edges,v,f,sd,sv,sf) in scenes.items():
        if pose=="flat":
            for name in ("flat_geometry.npz","flat_nci_mesh.npz"):
                shutil.copyfile(PILOT/name,args.outdir/name)
                if sha(args.outdir/name)!=PILOT_HASHES[name]: raise ValueError("Flat copy mismatch")
        else:
            np.savez_compressed(args.outdir/f"{pose}_geometry.npz",xyz_aligned_angstrom=xyz,atomic_numbers=z,bonds_display=edges)
            np.savez_compressed(args.outdir/f"{pose}_nci_mesh.npz",vertices_angstrom_aligned=v,faces=f,signed_density_au=sd,sentinel_adjacent_vertices=sv,sentinel_adjacent_faces=sf)
    cmap=LinearSegmentedColormap.from_list("nci_bgr",["#164CC9","#22B34B","#D72D30"])
    norm=Normalize(-LIMIT,LIMIT,clip=True)
    for view,(elev,azim) in VIEWS.items():
        fig=plt.figure(figsize=(15,6),facecolor="white")
        for i,(pose,(xyz,z,edges,v,f,sd,sv,sf)) in enumerate(scenes.items()):
            ax=fig.add_subplot(1,3,i+1,projection="3d")
            ax.add_collection3d(Poly3DCollection(v[f],facecolors=cmap(norm(sd[f].mean(axis=1))),edgecolor="none",alpha=.85))
            for start,end,color in ((0,75,"#596167"),(75,127,"#92734F")):
                lines=[[xyz[a],xyz[b]] for a,b in edges if start<=a<end and start<=b<end]
                ax.add_collection3d(Line3DCollection(lines,colors=color,linewidths=.85))
                ax.scatter(*xyz[start:end].T,s=[8 if a==1 else 20 for a in z[start:end]],c=[COLORS[a] for a in z[start:end]],depthshade=False)
            ax.set(xlim=(lo[0],hi[0]),ylim=(lo[1],hi[1]),zlim=(lo[2],hi[2]))
            ax.set_box_aspect(hi-lo,zoom=1.16)
            ax.set_proj_type("ortho"); ax.view_init(elev=elev,azim=azim)
            ax.set_axis_off(); ax.set_title(pose.capitalize(),fontsize=15)
        fig.suptitle(f"Erlotinib / COOH-GQD — NCI | {view.replace('_',' ')}",fontsize=20,y=.97)
        cb=fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm,cmap=cmap),cax=fig.add_axes([.29,.145,.42,.035]),orientation="horizontal",ticks=[-LIMIT,0,LIMIT],extend="both")
        cb.set_label("sign(lambda2) rho (a.u.)",labelpad=4)
        fig.legend(handles=[Line2D([0],[0],color="#596167",label="GQD display bonds"),Line2D([0],[0],color="#92734F",label="Erlotinib display bonds")],loc="lower center",bbox_to_anchor=(.5,.044),ncol=2,frameon=False)
        fig.text(.5,.018,"RDG = 0.50 | Shared carrier frame and scale | Colors are not interaction energies",ha="center",fontsize=10)
        fig.subplots_adjust(left=.01,right=.99,top=.90,bottom=.25,wspace=.01)
        fig.savefig(args.outdir/f"erlotinib_nci_{view}.png",dpi=220)
        plt.close(fig)
    xmin=min(a[:,0].min() for a in scatter.values()); xmax=max(a[:,0].max() for a in scatter.values())
    ymax=max(a[:,1].max() for a in scatter.values())
    pad=.03*(xmax-xmin)
    for key,xlim in (("full",(xmin-pad,xmax+pad)),("near_zero",(-LIMIT,LIMIT))):
        fig,axes=plt.subplots(1,3,figsize=(13,4.7),sharex=True,sharey=True)
        for ax,(pose,data) in zip(axes,scatter.items()):
            ax.scatter(data[:,0],data[:,1],s=1,c="#355C77",alpha=.32,rasterized=True,edgecolors="none")
            ax.axhline(ISO,color="#555555",linestyle="--",linewidth=.9)
            ax.axvline(0,color="#999999",linewidth=.7)
            ax.set(xlim=xlim,ylim=(0,ymax*1.03),title=f"{pose.capitalize()} (n={len(data):,})",xlabel="sign(lambda2) rho (a.u.)")
            if key=="near_zero":
                ax.text(.03,.97,f"Outside window: {meta['poses'][pose]['zoom_excluded_rows']:,}",transform=ax.transAxes,va="top",fontsize=8)
        axes[0].set_ylabel("Reduced density gradient")
        fig.suptitle("Fragment-restricted NCI/RDG — "+("full data range" if key=="full" else "near-zero detail"))
        fig.text(.5,.015,"All original .dat samples plotted; common axes. Dashed line: RDG = 0.50. Point counts are not interaction energies.",ha="center",fontsize=9)
        fig.tight_layout(rect=(0,.06,1,.92))
        fig.savefig(args.outdir/f"erlotinib_rdg_{key}.png",dpi=220)
        plt.close(fig)
    meta["outputs"]={p.name:sha(p) for p in sorted(args.outdir.iterdir()) if p.is_file()}
    (args.outdir/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print("THREE_POSE_NCI_RENDER_EXECUTION=PASS")
    print("SCIENTIFIC_VISUAL_REVIEW=PENDING")

if __name__=="__main__":
    main()
