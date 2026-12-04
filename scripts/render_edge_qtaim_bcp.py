#!/usr/bin/env python3
"""Coordinate-accurate Edge QTAIM BCP figure; no sampled gradient path implied."""
import argparse
import csv
import json
import os
import re
import subprocess
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from render_flat_nci_pilot import FMO,FMO_HASH,COLORS
from render_flat_fmo_pilot import bonds,sha
from render_erlotinib_fmo_comparison import BASE,fit,self_test,load_pair

QBASE=Path("calculations/phase1_dft/descriptors/critic2/qtaim")
SOURCE=QBASE/"outputs/CRITIC2-ERLOTINIB-EDGE-QTAIM-OHN-PILOT-001.cro"
SOURCE_HASH="3608e665b79f9da76eaed2bf640ac39dcf6535ce6d6d25778f9573b7d57fad2d"
INPUT=QBASE/"inputs/edge_oh_n_target_v01.cri"
INPUT_HASH="9a4ef343272df92cabb4fe40ef10997dc084b09a431fda89f032067e8e03657a"
TABLE=QBASE/"results/edge_oh_n_target_v04.tsv"

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--outdir",type=Path,required=True)
    args=ap.parse_args()
    if args.outdir.exists(): raise SystemExit("Refusing existing directory")
    self_test()
    for path,digest in ((SOURCE,SOURCE_HASH),(INPUT,INPUT_HASH),(FMO,FMO_HASH)):
        if sha(path)!=digest: raise ValueError(f"Hash mismatch: {path}")
    text=SOURCE.read_text()
    head="+ List of atoms in Cartesian coordinates (ang_):"
    if text.count(head)!=1: raise ValueError("Missing/ambiguous Cartesian atom table")
    rows=[]
    for line in text.split(head,1)[1].splitlines():
        p=line.split()
        if len(p)==6 and p[0].isdigit() and p[-1].isdigit():
            idx=int(p[0])
            if idx!=len(rows)+1: raise ValueError("Atom indices not sequential")
            z=int(p[-1])
            if p[-2] != {1:"H",6:"C",7:"N",8:"O"}[z]+str(idx): raise ValueError("Atom label mismatch")
            rows.append((z,*map(float,p[1:4])))
            if len(rows)==127: break
    if len(rows)!=127: raise ValueError("Incomplete atom table")
    a=np.asarray(rows)
    z=a[:,0].astype(int); raw=a[:,1:]
    report=text.split("* Critical point list, final report (non-equivalent cps)",1)[1].split("* Analysis of system bonds",1)[0]
    if "position (ang_)" not in report: raise ValueError("CP unit header missing")
    matches=[l.split() for l in report.splitlines() if re.match(r"^\s*275\s+\(3,-1\)\s+bond\s+",l)]
    if len(matches)!=1: raise ValueError("Missing/ambiguous CP275")
    p=matches[0]; cp=np.array(p[3:6],float)
    rho=float(p[7]); lap=float(p[9])
    if not np.allclose(cp,[-9.38634765,.68719577,-.42434534],rtol=0,atol=1e-8) or not np.isclose(rho,.0740003548,rtol=0,atol=1e-10) or not np.isclose(lap,.0855291841,rtol=0,atol=1e-10):
        raise ValueError("BCP reference mismatch")
    bondrows=re.findall(r"^\s*275\s+H75\s+\(75\)\s+N81\s+\(81\)\s+(.+)$",text,re.M)
    if len(bondrows)!=1: raise ValueError("CP275 endpoint mismatch")
    bn=np.array(bondrows[0].split()[:6],float)
    if not np.allclose(bn,[.4610,1.1080,.4161,179.79,.4610,1.1080],rtol=0,atol=1e-7):
        raise ValueError("Connectivity values mismatch")
    with TABLE.open() as f: tab=list(csv.DictReader(f,delimiter="\t"))
    if len(tab)!=1 or tab[0]["qc_status"]!="PASS_TARGET_BCP_FOUND" or tab[0]["cp_id"]!="275" or tab[0]["end1"]!="H75" or tab[0]["end2"]!="N81":
        raise ValueError("Accepted target table mismatch")
    ellipticity=float(tab[0]["ellipticity"])
    if not np.isclose(ellipticity,.04420193622,rtol=0,atol=1e-10): raise ValueError("Ellipticity mismatch")
    if not np.array_equal(z[[73,74,80]],[8,1,7]): raise ValueError("Target atom identities")
    with np.load(FMO,allow_pickle=False) as p:
        ref,zref=p["xyz_aligned_angstrom"],p["atomic_numbers"]
    with (BASE/"erlotinib_fmo_cube_qc_comparison.tsv").open() as f:
        qc={(r["pose"],r["orbital"]):r for r in csv.DictReader(f,delimiter="\t")}
    pair,src,zedge,edge_raw=load_pair("edge",qc)
    del pair
    if not np.array_equal(z,zedge) or not np.array_equal(z,zref) or not np.all(z[:54]==6):
        raise ValueError("Atom order mismatch")
    mask=np.arange(54)
    c0,r0,cross=fit(edge_raw[mask],ref[mask])
    target=(edge_raw-c0)@r0
    c,r,rms=fit(raw[mask],target[mask])
    xyz=(raw-c)@r; point=(cp-c)@r
    dev=float(np.linalg.norm(xyz-target,axis=1).max())
    if cross>.5 or dev>.01: raise ValueError("Registration QC")
    o,h,n=xyz[[73,74,80]]
    distances=[float(np.linalg.norm(o-h)),float(np.linalg.norm(n-h)),
               float(np.linalg.norm(point-h)),float(np.linalg.norm(point-n))]
    if not np.allclose(distances,[1.0440,1.5689,.4610,1.1080],rtol=0,atol=.001):
        raise ValueError("BCP distance QC")
    edges=bonds(raw,z)
    args.outdir.mkdir(parents=True,exist_ok=False)
    np.savez_compressed(args.outdir/"edge_qtaim_geometry.npz",xyz_aligned_angstrom=xyz,
                        atomic_numbers=z,bcp275_aligned_angstrom=point,center_angstrom=c,rotation_columns=r)
    fig=plt.figure(figsize=(13,6),facecolor="white")
    ax=fig.add_subplot(121,projection="3d")
    ax.add_collection3d(Line3DCollection([[xyz[i],xyz[j]] for i,j in edges],colors="#596167",linewidths=.8))
    ax.scatter(*xyz.T,s=[8 if k==1 else 19 for k in z],c=[COLORS[k] for k in z],depthshade=False)
    ax.plot(*np.array([h,point,n]).T,color="#A46418",linestyle="--",linewidth=1.7)
    ax.scatter(*point,s=52,c="#D97706",edgecolor="black",depthshade=False)
    ax.text(*point,"  BCP 275",fontsize=10)
    lo=xyz.min(axis=0)-.7;hi=xyz.max(axis=0)+.7
    ax.set(xlim=(lo[0],hi[0]),ylim=(lo[1],hi[1]),zlim=(lo[2],hi[2]))
    ax.set_box_aspect(hi-lo,zoom=1.05);ax.set_proj_type("ortho");ax.view_init(elev=75,azim=-90);ax.set_axis_off()
    ax.set_title("Edge complex — registered molecular overview")
    # Local orthographic projection in the actual O-H-N plane.
    ex=(n-h)/np.linalg.norm(n-h)
    ey=o-h-np.dot(o-h,ex)*ex
    ey/=np.linalg.norm(ey)
    local=np.array([o,h,point,n])-h
    xy=np.column_stack((local@ex,local@ey))
    ax=fig.add_subplot(122)
    ax.plot(xy[:2,0],xy[:2,1],color="#596167",linewidth=2)
    ax.plot(xy[1:,0],xy[1:,1],color="#A46418",linestyle="--",linewidth=1.5)
    for i,(name,color) in enumerate((("O74",COLORS[8]),("H75",COLORS[1]),("BCP 275","#D97706"),("N81",COLORS[7]))):
        ax.scatter(*xy[i],s=95 if i!=2 else 50,c=color,edgecolor="#444444",zorder=3)
        ax.annotate(name,xy[i],xytext=(0,18 if i!=2 else -30),textcoords="offset points",ha="center",fontsize=11,
                    arrowprops={"arrowstyle":"-","color":"#888888"} if i==2 else None)
    ax.set_aspect("equal");ax.set_xlim(xy[:,0].min()-.4,xy[:,0].max()+.4);ax.set_ylim(-.65,.85)
    ax.set_xlabel("Local projected distance (angstrom)");ax.set_ylabel("Local projected distance (angstrom)")
    ax.set_title("O74–H75···N81 — local projection")
    ax.text(.03,.06,f"H···N = {distances[1]:.4f} A\nH···BCP = {distances[2]:.4f} A\nBCP···N = {distances[3]:.4f} A",transform=ax.transAxes,fontsize=10)
    fig.suptitle("Erlotinib / COOH-GQD — targeted Edge QTAIM critical point",fontsize=17)
    fig.text(.5,.055,"BCP 275 (3,-1) | rho = 0.07400035 a.u. | Laplacian = +0.08552918 a.u. | Ellipticity = 0.044202",ha="center",fontsize=10)
    fig.text(.5,.022,"Dashed segments show endpoint connectivity, not sampled electron-density gradient paths.",ha="center",fontsize=10)
    fig.subplots_adjust(left=.035,right=.97,top=.87,bottom=.16,wspace=.16)
    fig.savefig(args.outdir/"edge_qtaim_bcp275.png",dpi=220);plt.close(fig)
    meta={"analysis_id":args.outdir.name,"source_sha256":SOURCE_HASH,"input_sha256":INPUT_HASH,
          "target_table_sha256":sha(TABLE),"fmo_frame_sha256":FMO_HASH,"edge_fmo_sources":src,
          "raw_bcp_angstrom":cp.tolist(),"aligned_bcp_angstrom":point.tolist(),
          "rho_bcp_au":rho,"laplacian_bcp_au":lap,"ellipticity":ellipticity,
          "distances_angstrom":dict(zip(("O_H","H_N","H_BCP","BCP_N"),distances)),
          "same_geometry_max_atom_deviation_angstrom":dev,"registration_rmsd_angstrom":rms,
          "carrier_rmsd_angstrom":cross,"rotation_determinant":float(np.linalg.det(r)),
          "path_note":"Straight endpoint connectors only; sampled gradient-path coordinates not available",
          "git_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
          "slurm_job_id":os.getenv("SLURM_JOB_ID","NA")}
    meta["outputs"]={p.name:sha(p) for p in sorted(args.outdir.iterdir()) if p.is_file()}
    (args.outdir/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print(f"QTAIM_GEOMETRY_MAX_DEVIATION_A={dev:.10g}")
    print("QTAIM_BCP_RENDER_EXECUTION=PASS")
    print("SCIENTIFIC_VISUAL_REVIEW=PENDING")

if __name__=="__main__":
    main()
