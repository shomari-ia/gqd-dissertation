#!/usr/bin/env python3
"""Deterministic three-pose geometry preflight; no electronic energy ranking.
Default is read-only. Writing candidates requires an explicit fresh --outdir.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

import numpy as np
from build_complex_corrected import (
    file_sha256, read_xyz, fit_plane, rotation_from_to, axis_rotation
)

GQD = Path("structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz")
GQD_SHA = "67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9"
CONFIG = {
    "erlotinib": {
        "path": Path("structures/accepted/erlotinib_b3lyp_accepted.xyz"),
        "sha": "d203adfb4d245f8ef5e9a33248612e348e64ad49f5b1673711fec87cc68c939a",
        "formula": {"C":22,"H":23,"N":3,"O":4},
        "core": [6,7,8,9,10,11,12,13,14,18],
        "acceptor": 6, "neighbors": [9,18],
    },
    "gefitinib": {
        "path": Path("structures/accepted/gefitinib_b3lyp_accepted.xyz"),
        "sha": "4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a",
        "formula": {"C":22,"H":24,"Cl":1,"F":1,"N":4,"O":3},
        "core": [8,9,17,18,19,20,21,22,23,25],
        "acceptor": 8, "neighbors": [21,25],
    }
}
REF = {
    "flat":"2eed5c709275e3fb2d6a8c8138a15a645218d1293e3b71c2d3776aea1eaba901",
    "slipped":"c340b9f887f9a9c386591735956b2721a7fc195a0f29e1e2cbcbc6a49f42e7a5",
    "edge":"e38046cc367634eef7297d8b31b4195734113e20785f8859bccb44c52dd50316",
}
def require(condition, message):
    if not condition:
        raise ValueError(message)

def load(path, digest, formula):
    require(file_sha256(path)==digest, f"Source hash mismatch: {path}")
    n, atoms, raw = read_xyz(path)
    elements = [e for e,_ in atoms]
    x = np.array([v for _,v in atoms])
    require(n==sum(formula.values()) and Counter(elements)==Counter(formula)
            and x.shape==(n,3) and np.isfinite(x).all(), f"Source identity: {path}")
    return elements,x,raw

def unit(v):
    length=np.linalg.norm(v)
    require(length>1e-12, "Degenerate direction")
    return v/length

def proper(r):
    require(np.allclose(r.T@r,np.eye(3),rtol=0,atol=1e-10)
            and abs(np.linalg.det(r)-1)<1e-10, "Improper rotation")

def distances(x,y):
    return np.linalg.norm(x[:,None,:]-y[None,:,:],axis=2)

def graph(e,x):
    radii={"C":.76,"H":.31,"N":.71,"O":.66,"Cl":.99,"F":.57}
    r=np.array([radii[a] for a in e])
    d=distances(x,x)
    return (d>.4)&(d<=r[:,None]+r[None,:]+.45)

class System:
    def __init__(self,name):
        self.name=name
        self.cfg=CONFIG[name]
        self.ge,self.g,self.raw=load(GQD,GQD_SHA,{"C":55,"H":18,"O":2})
        self.de,self.d,_=load(self.cfg["path"],self.cfg["sha"],self.cfg["formula"])
        require(self.ge[:54]==["C"]*54 and self.ge[71:75]==["C","O","O","H"],"Carrier mapping")
        require(graph(self.ge,self.g)[73,74],"Carrier O74-H75 connectivity")
        self.core=np.array(self.cfg["core"])-1
        self.acc=self.cfg["acceptor"]-1
        self.nb=np.array(self.cfg["neighbors"])-1
        require(self.de[self.acc]=="N" and self.acc in self.core and
                set(np.flatnonzero(graph(self.de,self.d)[self.acc]))==set(self.nb),
                "Acceptor connectivity changed")
        self.gc,self.gn=fit_plane(self.g[:54])
        if self.gn[2]<0: self.gn=-self.gn
        self.outward=unit(self.g[0]-self.gc-np.dot(self.g[0]-self.gc,self.gn)*self.gn)
        self.dc,self.dn=fit_plane(self.d[self.core])
        if self.dn[2]<0: self.dn=-self.dn
        self.donor=unit(self.g[74]-self.g[73])
        self.gh=np.array(self.ge)!="H"
        self.dh=np.array(self.de)!="H"
        self.original_dist=distances(self.d,self.d)
        self.original_graph=graph(self.de,self.d)

    def basal(self,sep,azimuth,slip,face):
        r=rotation_from_to(self.dn,face*self.gn)
        spin=axis_rotation(self.gn,azimuth)
        proper(r); proper(spin)
        return (self.d-self.dc)@r.T@spin.T+self.gc+sep*self.gn-slip*self.outward

    def edge(self,twist,hn=1.90):
        n=self.d[self.acc]
        lone=unit(-sum(unit(self.d[i]-n) for i in self.nb))
        r=rotation_from_to(lone,-self.donor)
        spin=axis_rotation(-self.donor,twist)
        proper(r); proper(spin)
        return (self.d-n)@r.T@spin.T+self.g[74]+hn*self.donor

    def metrics(self,x,edge=False):
        d=distances(self.g,x)
        c,n=fit_plane(x[self.core])
        angle=float(np.degrees(np.arccos(np.clip(abs(np.dot(n,self.gn)),0,1))))
        gi,di=np.unravel_index(np.argmin(d),d.shape)
        result={"heavy_min_A":float(d[np.ix_(self.gh,self.dh)].min()),
                "all_min_A":float(d.min()),"closest_pair_1based":[int(gi+1),int(di+1)],
                "core_plane_angle_deg":angle,
                "core_normal_separation_A":float(np.dot(c-self.gc,self.gn)),
                "core_inplane_offset_A":float(np.linalg.norm(c-self.gc-np.dot(c-self.gc,self.gn)*self.gn))}
        if edge:
            nd=d.copy(); nd[74,self.acc]=np.inf
            oh=self.g[73]-self.g[74]; hn=x[self.acc]-self.g[74]
            result.update({"donor_H_acceptor_A":float(d[74,self.acc]),
                           "other_pair_min_A":float(nd.min()),
                           "O_H_N_angle_deg":float(np.degrees(np.arccos(np.clip(np.dot(unit(oh),unit(hn)),-1,1))))})
        return result

    def validate(self,x,pose):
        require(x.shape==self.d.shape and np.isfinite(x).all(),"Nonfinite pose")
        rigid=float(np.max(np.abs(distances(x,x)-self.original_dist)))
        require(rigid<=1e-8 and np.array_equal(graph(self.de,x),self.original_graph),"Rigid geometry / topology")
        m=self.metrics(x,pose=="edge")
        require(m["heavy_min_A"]>=2.0,"Heavy clash")
        if pose=="edge":
            require(m["other_pair_min_A"]>=2.0 and abs(m["donor_H_acceptor_A"]-1.90)<1e-8
                    and m["O_H_N_angle_deg"]>=179.99 and 70<=m["core_plane_angle_deg"]<=90.000001,
                    "Edge contact, angle or non-target clash")
        else:
            require(m["all_min_A"]>=2.0 and m["core_plane_angle_deg"]<=1e-3,"Basal clash/plane")
        m["rigid_pair_distance_max_error_A"]=rigid
        return m

def regression():
    s=System("erlotinib")
    poses={"flat":s.basal(3.9,209,0,1),
           "slipped":s.basal(3.4,324,2.5,1),
           "edge":s.edge(260)}
    for pose,x in poses.items():
        path=Path(f"structures/complexes_corrected/cooh_gqd_c1_erlotinib_{pose}_start_v01.xyz")
        require(file_sha256(path)==REF[pose],f"Regression source hash {pose}")
        n,atoms,raw=read_xyz(path)
        expected=np.array([v for _,v in atoms])
        require(n==127 and [e for e,_ in atoms]==s.ge+s.de and raw[:75]==s.raw,
                f"Regression carrier/order {pose}")
        delta=float(np.max(np.abs(expected-np.vstack([s.g,x]))))
        require(delta<=1e-8,f"Regression coordinate deviation {pose}: {delta}")
        print(f"ERLOTINIB_REGRESSION_{pose.upper()}_MAX_A={delta:.12g}")
    print("ERLOTINIB_CONSTRUCTION_REGRESSION=PASS")

def screen(s):
    result={}
    # Geometry-only rule: lowest screened basal separation satisfying both
    # clash gates; maximize all-atom then heavy clearance at that separation.
    # Tie breaks: face A, lower azimuth. Two faces, fixed slipped displacement.
    for pose,slip in (("flat",0.0),("slipped",2.5)):
        best=None
        for sep10 in range(34,56):
            sep=sep10/10
            for face in (1,-1):
                for az in range(0,360,5):
                    x=s.basal(sep,az,slip,face)
                    m=s.metrics(x)
                    if m["heavy_min_A"]<2 or m["all_min_A"]<2 or m["core_plane_angle_deg"]>1e-3: continue
                    key=(-round(m["all_min_A"],10),-round(m["heavy_min_A"],10),-face,az)
                    if best is None or key<best[0]:
                        best=(key,x,{"separation_A":sep,"azimuth_deg":az,"face":"A" if face==1 else "B","slip_A":slip})
            if best is not None: break
        require(best is not None,f"No eligible {pose} candidate on bounded grid")
        _,x,p=best
        result[pose]=(x,p,s.validate(x,pose))
    # Edge: match prior directed quinazoline donor contact. Select closest
    # to 80 degrees among clash-free 70-90 degree candidates; tie by
    # non-target clearance then twist. No energetic inference.
    best=None
    for twist in range(0,360,5):
        x=s.edge(twist)
        m=s.metrics(x,True)
        if m["heavy_min_A"]<2 or m["other_pair_min_A"]<2 or not 70<=m["core_plane_angle_deg"]<=90.000001: continue
        key=(round(abs(m["core_plane_angle_deg"]-80),10),-round(m["other_pair_min_A"],10),twist)
        if best is None or key<best[0]: best=(key,x,{"twist_deg":twist,"H_acceptor_target_A":1.90,"drug_local_acceptor":s.acc+1})
    require(best is not None,"No eligible edge candidate on bounded grid")
    _,x,p=best
    result["edge"]=(x,p,s.validate(x,"edge"))
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--check-only",action="store_true")
    ap.add_argument("--outdir",type=Path)
    args=ap.parse_args()
    require(not (args.check_only and args.outdir),"Choose check-only or fresh outdir")
    require(args.outdir is None or not args.outdir.exists(),"Output already exists")
    regression()
    s=System("gefitinib")
    result=screen(s)
    report={"system":"COOH-GQD-C1 + Gefitinib","source_gqd_sha256":GQD_SHA,
            "source_drug_sha256":s.cfg["sha"],"builder_sha256":file_sha256(Path(__file__)),
            "numpy_version":np.__version__,"formula":"C77H42ClFN4O5","atoms":130,
            "core_indices_1based":s.cfg["core"],"poses":{}}
    for pose,(x,p,m) in result.items():
        report["poses"][pose]={"parameters":p,"metrics":m}
    print("GEFITINIB_POSE_PREFLIGHT="+json.dumps(report,sort_keys=True,indent=2))
    print("GEFITINIB_CONSTRUCTION_GEOMETRY_PREFLIGHT=PASS")
    if args.outdir is None:
        print("READ_ONLY_PREFLIGHT=PASS")
        return
    args.outdir.mkdir(parents=True,exist_ok=False)
    for pose,(x,p,m) in result.items():
        path=args.outdir/f"cooh_gqd_c1_gefitinib_{pose}_start_v01.xyz"
        header=f"corrected lineage; GQD_sha256={GQD_SHA}; drug_sha256={s.cfg['sha']}; GQD_atoms=1-75; Gefitinib_atoms=76-130; pose={pose}; parameters={json.dumps(p,sort_keys=True)}"
        path.write_text("130\n"+header+"\n"+"\n".join(s.raw)+"\n"+"".join(f"{e:<2} {v[0]: .10f} {v[1]: .10f} {v[2]: .10f}\n" for e,v in zip(s.de,x)))
        report["poses"][pose]["xyz_sha256"]=file_sha256(path)
    (args.outdir/"manifest.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("GEFITINIB_CANDIDATE_WRITE=PASS; INDEPENDENT_POST_WRITE_QC=PENDING")

if __name__=="__main__":
    main()
