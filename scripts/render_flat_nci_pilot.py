#!/usr/bin/env python3
"""Render a Flat Critic2 NCI pilot from immutable accepted cubes."""
import argparse
import hashlib
import json
import os
import platform
import subprocess
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
from scipy.ndimage import map_coordinates
import scipy
import skimage
from skimage.measure import marching_cubes
from ase.units import Bohr
from render_flat_fmo_pilot import bonds, sha
from render_erlotinib_fmo_comparison import fit

SRC=Path("calculations/phase1_dft/descriptors/critic2/nci/results/CRITIC2-ERLOTINIB-FLAT-NCI-PILOT-001")
ROOT="erlotinib_flat_nci_pilot_v01"
FMO=Path("calculations/phase1_dft/descriptors/orbitals/visualizations/VIS-ERL-FLAT-FMO-PILOT-001/geometry_and_frame.npz")
HASHES={
".dat":"2752a732c7048a7081575b49b86d540986f5711a441f8a9a2b2b19d8dca955a3",
"-dens.cube":"fb16fedf9bdcb6f5e20a7d886397c6faed637fea713ddc670db10c574af6678b",
"-grad.cube":"c757906430ef6145ecf05885880509bd39c837c4d14904b62c128d164adad045",
"-pdens.cube":"6103ccc83307f35a788087cd82093b51ff74a3f6aabe9fafb1f446eda6c3428c",
".vmd":"98a287b37df4aa4a88041bafcdf3a80bf40f3744699074fcae2ccf475dd735ff"}
FMO_HASH="a3ac8e482dbdab6b2277d044e760ad9c12e4bc17b1f11d9815cd8eb2cc232c49"
ISO=.5
LIMIT=.025
COLORS={1:"#C8CDD0",6:"#525A60",7:"#3164A0",8:"#C23B39"}

def cube(path, values=True):
    with path.open() as f:
        titles=[f.readline().strip(),f.readline().strip()]
        head=f.readline().split()
        nat=int(head[0])
        origin=np.array(head[1:4],float)
        axes=[f.readline().split() for _ in range(3)]
        dims=tuple(int(a[0]) for a in axes)
        vecs=np.array([a[1:4] for a in axes],float)
        if nat!=127 or dims!=(206,181,101):
            raise ValueError(f"Unexpected Flat cube dimensions: {path}")
        atoms=np.array([f.readline().split()[:5] for _ in range(nat)],float)
        if not np.isfinite(atoms).all() or not np.isfinite(origin).all() or not np.allclose(vecs,np.eye(3)*.188973,rtol=0,atol=1e-9):
            raise ValueError(f"Invalid cube coordinates: {path}")
        a=None
        if values:
            raw=f.read()
            a=np.fromstring(raw.replace("D","E").replace("d","e"),sep=" ",dtype=np.float64)
            if a.size!=np.prod(dims) or not np.isfinite(a).all():
                raise ValueError(f"Unexpected field length or nonfinite data: {path}")
            a=a.reshape(dims,order="C")
        return titles,dims,origin,vecs,atoms,a

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--outdir",type=Path,required=True)
    args=ap.parse_args()
    if args.outdir.exists(): raise SystemExit("Refusing existing output directory")
    for suffix,expected in HASHES.items():
        p=SRC/(ROOT+suffix)
        if sha(p)!=expected: raise ValueError(f"Source hash mismatch: {p}")
    if sha(FMO)!=FMO_HASH: raise ValueError("Flat FMO frame hash mismatch")
    d=cube(SRC/(ROOT+"-dens.cube"))
    g=cube(SRC/(ROOT+"-grad.cube"))
    p=cube(SRC/(ROOT+"-pdens.cube"),values=False)
    for other in (g,p):
        if d[1]!=other[1] or any(not np.allclose(d[i],other[i],rtol=0,atol=1e-8) for i in (2,3,4)):
            raise ValueError("Cube header/atom registration mismatch")
    z=d[4][:,0].astype(int)
    raw=d[4][:,2:5]*Bohr
    with np.load(FMO,allow_pickle=False) as f:
        ref=f["xyz_aligned_angstrom"]
        zref=f["atomic_numbers"]
    if not np.array_equal(z,zref): raise ValueError("NCI/FMO atom order mismatch")
    mask=np.flatnonzero((np.arange(len(z))<75)&(z==6)&(np.arange(len(z))!=71))
    if len(mask)!=54: raise ValueError("Basal carbon mask mismatch")
    center,rot,rms=fit(raw[mask],ref[mask])
    xyz=(raw-center)@rot
    whole=np.linalg.norm(xyz-ref,axis=1)
    # Critic2 and Gaussian cube coordinates have finite printed precision;
    # this is a same-geometry comparison, not a different-pose fitting gate.
    if whole.max()>.01: raise ValueError(f"NCI/FMO geometry mismatch: max {whole.max():.6f} A")
    field=g[5]
    if field.min()<0 or not field.min()<ISO<field.max():
        raise ValueError("Invalid RDG range")
    boundary=[float(np.min(np.take(field,i,axis=a))) for a in range(3) for i in (0,-1)]
    if min(boundary)<=ISO: raise ValueError("RDG sublevel reaches cube boundary; review before extraction")
    # Use original masked Critic2 field unchanged. Sentinel crossings are
    # diagnosed explicitly rather than silently dropping parts of the contour.
    v,faces,_,_=marching_cubes(field,level=ISO,allow_degenerate=False)
    if not len(faces) or not np.isfinite(v).all(): raise ValueError("Empty or invalid contour")
    # Same affine voxel transform used for the molecule and the surface.
    cart=((d[2]+v@d[3])*Bohr-center)@rot
    signed=map_coordinates(d[5],v.T,order=1,mode="nearest",prefilter=False)/100.
    if not np.isfinite(signed).all(): raise ValueError("Nonfinite surface color")
    # Locate vertices adjacent to the producer's RDG masking sentinel.
    low=np.floor(v).astype(int)
    high=np.minimum(low+1,np.array(g[1])-1)
    sentinel=np.zeros(len(v),bool)
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):
                idx=np.column_stack((high[:,0] if a else low[:,0],high[:,1] if b else low[:,1],high[:,2] if c else low[:,2]))
                sentinel |= field[tuple(idx.T)]>=99.999
    masked_face=np.any(sentinel[faces],axis=1)
    cmap=LinearSegmentedColormap.from_list("nci_bgr",["#164CC9","#22B34B","#D72D30"])
    norm=Normalize(-LIMIT,LIMIT,clip=True)
    color=cmap(norm(signed[faces].mean(axis=1)))
    coords=np.concatenate((xyz,cart))
    lo=coords.min(axis=0)-.65
    hi=coords.max(axis=0)+.65
    edges=bonds(raw,z)
    args.outdir.mkdir(parents=True,exist_ok=False)
    np.savez_compressed(args.outdir/"flat_nci_mesh.npz",vertices_angstrom_aligned=cart,faces=faces,
                        signed_density_au=signed,sentinel_adjacent_vertices=sentinel,
                        sentinel_adjacent_faces=masked_face)
    np.savez_compressed(args.outdir/"flat_geometry.npz",xyz_aligned_angstrom=xyz,atomic_numbers=z,
                        bonds_display=np.asarray(edges),center_angstrom=center,rotation_columns=rot)
    fig=plt.figure(figsize=(12,6),facecolor="white")
    for i,(elev,azim,title) in enumerate(((75,-90,"Near face-on"),(12,-75,"Side-oblique"))):
        ax=fig.add_subplot(1,2,i+1,projection="3d",computed_zorder=False)
        ax.add_collection3d(Poly3DCollection(cart[faces],facecolors=color,edgecolor="none",zorder=2))
        ax.add_collection3d(Line3DCollection([[xyz[a],xyz[b]] for a,b in edges],colors="#596167",linewidths=.85,zorder=1))
        ax.scatter(*xyz.T,s=[8 if a==1 else 20 for a in z],c=[COLORS[a] for a in z],depthshade=False,zorder=3)
        ax.set(xlim=(lo[0],hi[0]),ylim=(lo[1],hi[1]),zlim=(lo[2],hi[2]))
        ax.set_box_aspect(hi-lo,zoom=1.12)
        ax.set_proj_type("ortho")
        ax.view_init(elev=elev,azim=azim)
        ax.set_axis_off()
        ax.set_title(title,fontsize=14)
    fig.suptitle("Erlotinib / COOH-GQD — Flat NCI pilot",fontsize=19)
    cb=fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm,cmap=cmap),cax=fig.add_axes([.25,.095,.5,.025]),orientation="horizontal",ticks=[-.025,0,.025],extend="both")
    cb.set_label("sign(lambda2) rho (a.u.)",fontsize=11)
    fig.text(.5,.025,"RDG = 0.50 | Critic2 masked field | Common signed-density color range | Colors are not energies",ha="center",fontsize=10)
    fig.subplots_adjust(left=.02,right=.98,top=.88,bottom=.19,wspace=.03)
    fig.savefig(args.outdir/"flat_nci_pilot.png",dpi=220)
    plt.close(fig)
    meta={"analysis_id":args.outdir.name,"source_hashes":{str(SRC/(ROOT+k)):v for k,v in HASHES.items()},
          "fmo_frame_path":str(FMO),"fmo_frame_sha256":FMO_HASH,"grid":g[1],"origin_bohr":g[2].tolist(),
          "voxel_vectors_bohr":g[3].tolist(),"rdg_isovalue":ISO,"density_cube_divisor":100,
          "signed_density_color_limits_au":[-LIMIT,LIMIT],"color_map":"blue-green-red, clipped endpoints",
          "registration_rmsd_angstrom":rms,"same_geometry_max_atom_deviation_angstrom":float(whole.max()),
          "center_angstrom":center.tolist(),"rotation_columns":rot.tolist(),"bounds_angstrom":[lo.tolist(),hi.tolist()],
          "vertices":len(v),"faces":len(faces),"boundary_rdg_min":boundary,
          "rdg_min_max":[float(field.min()),float(field.max())],"signed_density_vertex_min_max_au":[float(signed.min()),float(signed.max())],
          "vertices_below_color_range":int(np.count_nonzero(signed<-LIMIT)),
          "vertices_above_color_range":int(np.count_nonzero(signed>LIMIT)),
          "sentinel_adjacent_vertices":int(sentinel.sum()),"sentinel_adjacent_faces":int(masked_face.sum()),
          "sentinel_note":"Review sensitivity to masked-field transitions before quantitative surface interpretation. No faces removed.",
          "python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,
          "skimage":skimage.__version__,"matplotlib":matplotlib.__version__,
          "git_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
          "slurm_job_id":os.getenv("SLURM_JOB_ID","NA")}
    meta["outputs"]={p.name:sha(p) for p in sorted(args.outdir.iterdir()) if p.is_file()}
    (args.outdir/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print("FLAT_NCI_RENDER_EXECUTION=PASS")
    print(f"Registration RMSD={rms:.8f} A; maximum same-geometry deviation={whole.max():.8f} A")
    print(f"Vertices={len(v)} Faces={len(faces)} Sentinel-adjacent faces={masked_face.sum()}")
    print("SCIENTIFIC_VISUAL_REVIEW=PENDING")

if __name__=="__main__":
    main()
