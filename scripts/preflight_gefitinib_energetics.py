#!/usr/bin/env python3
"""Entry 139: independent local input audit, optionally with HPC reference log hashes.
No Gaussian execution, ledger writes or submission. Run from repository root.
"""
import argparse
from collections import Counter
import csv
from decimal import Decimal
import hashlib
import math
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "calculations/phase1_dft/gefitinib_energetics_preflight.tsv"
CP = "#p B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ Counterpoise=2 Int=UltraFine NoSymm"
M06 = "#p M062X/6-311+G(d,p) SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm"
C1 = "structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz"
GEF = "structures/accepted/gefitinib_b3lyp_accepted.xyz"
C1_M06 = "calculations/phase1_dft/m062x/inputs/cooh_gqd_c1_m062x_smd_sp_v01.com"
C1_PROV = "calculations/phase1_dft/m062x/prov/M062X-COOH-GQD-C1-001.prov"
C1_CK = "archive/chk/cooh_gqd_c1_m062x_smd_sp_v01.chk"
EXPECTED = {
    ("bsse","flat"): ("B3LYP-COOH-GQD-GEFITINIB-FLAT-BSSE-001","gef_flat_bsse_001"),
    ("bsse","edge"): ("B3LYP-COOH-GQD-GEFITINIB-EDGE-BSSE-001","gef_edge_bsse_001"),
    ("m062x","iso"): ("M062X-GEFITINIB-001","gef_m06_iso_001"),
    ("m062x","flat"): ("M062X-COOH-GQD-GEFITINIB-FLAT-001","gef_m06_flat_001"),
    ("m062x","edge"): ("M062X-COOH-GQD-GEFITINIB-EDGE-001","gef_m06_edge_001"),
}
SOURCES = {
    "flat": ("B3LYP-COOH-GQD-GEFITINIB-FLAT-003","structures/optimized/cooh_gqd_c1_gefitinib_flat_b3lyp_optfreq_v03.xyz","bd7c9ee26911f484482a272a3e2cc91a4d015431235d660f04465b03b7066136"),
    "edge": ("B3LYP-COOH-GQD-GEFITINIB-EDGE-001","structures/optimized/cooh_gqd_c1_gefitinib_edge_b3lyp_optfreq_v01.xyz","f2e530b8be0c2d4ad0436dc77d335060c2f1ae85e1fa9881d7fbb969d5e708ef"),
    "iso": ("B3LYP-GEFITINIB-001",GEF,"4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a"),
}
REFERENCES = {
    "B3LYP-COOH-GQD-C1-004": ("ACCEPTED_CURRENT","-2257.83360021",75),
    "B3LYP-GEFITINIB-001": ("ACCEPTED_ISOLATED_BASELINE","-1857.65516482",55),
    "B3LYP-COOH-GQD-GEFITINIB-FLAT-003": ("ACCEPTED_ADSORPTION_MINIMUM","-4115.56238697",130),
    "B3LYP-COOH-GQD-GEFITINIB-EDGE-001": ("ACCEPTED_ADSORPTION_MINIMUM","-4115.50918632",130),
    "M062X-COOH-GQD-C1-001": ("ACCEPTED_ENERGETIC_VALIDATION","-2257.21308993",75),
}
RADIUS = {"C":0.76,"H":0.31,"N":0.71,"O":0.66,"F":0.57,"Cl":1.02}

def require(condition, message):
    if not condition:
        raise SystemExit("HOLD: "+message)

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()

def table(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def coords(lines, fragments=False):
    out = []
    for i,line in enumerate(lines):
        fields = line.split()
        require(len(fields)==4, "invalid coordinate row")
        label = fields[0]
        if fragments:
            m = re.fullmatch(r"([A-Z][a-z]?)\(Fragment=([12])\)", label)
            require(m is not None and int(m.group(2))==(1 if i<75 else 2),"fragment label/order")
            label = m.group(1)
        row = tuple(Decimal(x) for x in fields[1:])
        require(label in RADIUS and all(x.is_finite() for x in row), "element or nonfinite coordinate")
        out.append((label,row))
    return out

def xyz(path):
    lines = path.read_text().splitlines()
    out = coords(lines[2:])
    require(len(out)==int(lines[0]),"XYZ atom count: "+str(path))
    return out

def edges(a):
    es=set()
    for i,(el,p) in enumerate(a):
        for j,(el2,q) in enumerate(a[:i]):
            d=math.dist(p,q)
            require(d>0.3,"overlapping atoms")
            if d<=1.2*(RADIUS[el]+RADIUS[el2]):
                es.add((j,i))
    return es

def input_coords(path,route,charge,rid,source,fragments):
    raw=path.read_bytes()
    require(raw.endswith(b"\n\n") and b"\r" not in raw,"Gaussian blank termination/LF")
    lines=raw.decode().splitlines()
    require(lines[:4]==[f"%chk=archive/chk/{path.stem}.chk","%mem=32GB","%nprocshared=16",route],
            "Link0/route identity: "+str(path))
    require(lines[4]==lines[6]==lines[-1]=="" and lines[5].startswith(rid+" | ") and
            lines[5].endswith("source="+source) and lines[7]==charge,"title/charge/format")
    return coords(lines[8:-1],fragments)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--archive-root",type=Path,help="separate reconciled archive checkout; verify five actual source logs")
    ap.add_argument("--check-worktrees",action="store_true",help="check output collisions in all registered Git worktrees")
    args=ap.parse_args()
    require(sha(ROOT/"run_log.tsv")=="dc7de2d8a672ef30ee6538c6e6de14f3df531bb29d7f73a291696f27566a1de3","Entry 138 ledger identity")
    require(sha(ROOT/"archive_manifest.tsv")=="6e5aac8dc0cf364a4326b5d6e5ece664635c34fc59170036bd2915f28e96a3c2","Entry 138 archive identity")
    require(sha(ROOT/"scripts/run_gaussian_magnolia.slurm")=="825dc472416dcfb5c618331e0a724fadad84c1d922b635ebbb4de01f9c962fc7","wrapper identity")
    ledger=table(ROOT/"run_log.tsv")
    inv=table(ROOT/"archive_manifest.tsv")
    require(len(ledger)==48 and len({r["run_id"] for r in ledger})==48 and
            len(inv)==122 and len({r["file_path"] for r in inv})==122,"prior inventory counts")
    ld={r["run_id"]:r for r in ledger}; archives={r["file_path"]:r for r in inv}
    require(sha(ROOT/C1)=="67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9","corrected C1 geometry")
    c,g=xyz(ROOT/C1),xyz(ROOT/GEF)
    require(Counter(e for e,_ in c)==Counter(C=55,H=18,O=2) and
            Counter(e for e,_ in g)==Counter(C=22,H=24,Cl=1,F=1,N=4,O=3),"isolated formulas")
    expected_edges=edges(c)|{(i+75,j+75) for i,j in edges(g)}
    require(len(expected_edges)==151,"indexed graph count")
    for rid,(disposition,energy,n) in REFERENCES.items():
        r=ld[rid]
        require(r["status"]=="PASS" and r["scientific_disposition"]==disposition and r["scf_hartree"]==energy,"reference ledger: "+rid)
        s=ROOT/r["input_file"]
        summary=s.parent.parent/"summaries"/(s.stem+".summary.txt")
        fields=dict(x.split(None,1) for x in summary.read_text().splitlines() if x.strip())
        require(fields["qc_status"]=="PASS" and fields["termination"]=="NORMAL" and
                fields["scf_hartree"]==energy and int(fields["n_atoms"])==n and
                fields["log_sha256"]==r["output_sha256"],"reference summary: "+rid)
        if rid.startswith("B3LYP"):
            require(fields["optimization"]=="COMPLETED" and fields["imag_freq"]=="0" and
                    r["imag_freq"]=="0","accepted stationary reference: "+rid)
        else:
            require(fields["route"]==M06 and fields["optimization"]=="NA","carrier M06 route")
        log=archives[fields["log_file"]]
        require(log["run_id"]==rid and log["sha256"]==r["output_sha256"],"reference archive metadata: "+rid)
        if args.archive_root:
            path=args.archive_root/log["file_path"]
            require(path.is_file() and path.stat().st_size==int(log["size_bytes"]) and sha(path)==log["sha256"],"physical reference log: "+rid)
        print("REFERENCE_"+("LOG" if args.archive_root else "METADATA")+"=PASS",rid,energy)
    prov=dict(x.split("=",1) for x in (ROOT/C1_PROV).read_text().splitlines() if "=" in x)
    require(prov["input_sha256"]==sha(ROOT/C1_M06) and prov["output_sha256"]==ld["M062X-COOH-GQD-C1-001"]["output_sha256"] and
            prov["summary_sha256"]==sha(ROOT/"calculations/phase1_dft/m062x/summaries/cooh_gqd_c1_m062x_smd_sp_v01.summary.txt") and
            prov["gaussian_exit"]=="0" and prov["qc_exit"]=="0","M06 carrier provenance")
    require(input_coords(ROOT/C1_M06,M06,"0 1","M062X-COOH-GQD-C1-001","B3LYP-COOH-GQD-C1-004",False)==c,"M06 carrier corrected C1 exact xyz")
    print("CARRIER_M06_COORDINATE_AND_ENERGY_REFERENCE=PASS")
    require(prov["checkpoint_sha256"]=="e0364e309aa68fbcea63c4a84202f3e3e496f46e747faf764c6fab510715774b" and
            archives[C1_CK]["sha256"]=="aa8e3a638bbb1aee84c7928a2b3eb6fd76000ccaea7717bbf538584022311379","known carrier checkpoint discrepancy identity")
    print("CARRIER_M06_HISTORICAL_CHECKPOINT=DISCREPANCY_RETAINED_NOT_USED")
    roots={ROOT}
    if args.archive_root: roots.add(args.archive_root.resolve())
    if args.check_worktrees:
        output=subprocess.check_output(["git","-C",str(ROOT),"worktree","list","--porcelain","-z"]).decode()
        roots.update(Path(line[9:]) for line in output.split("\0") if line.startswith("worktree "))
        for root in roots: require(root.is_dir(),"inaccessible worktree "+str(root))
    rows=table(MANIFEST)
    require(len(rows)==5 and {(r["kind"],r["pose"]) for r in rows}==set(EXPECTED),"five-run scope")
    require(len({r["input_file"] for r in rows})==5,"unique input paths")
    for r in rows:
        method,pose=r["kind"],r["pose"]; cp=method=="bsse"
        rid,job=EXPECTED[method,pose]; source,source_path,source_hash=SOURCES[pose]
        require((r["run_id"],r["job_name"],r["source_run_id"],r["source_xyz"],r["source_sha256"])==
                (rid,job,source,source_path,source_hash),"run and source identity")
        require(rid not in ld and not any(a["run_id"]==rid for a in inv),"prior quantum run collision")
        stage="b3lyp" if cp else "m062x"
        prefix="gefitinib" if pose=="iso" else "cooh_gqd_c1_gefitinib_"+pose
        stem=prefix+("_b3lyp_bsse_v01" if cp else "_m062x_smd_sp_v01")
        parent=f"calculations/phase1_dft/{stage}"
        require(r["input_file"]==f"{parent}/inputs/{stem}.com","input naming")
        p=ROOT/r["input_file"]; source_xyz=ROOT/source_path
        require(sha(source_xyz)==source_hash and sha(p)==r["input_sha256"],"source/input SHA256")
        a=xyz(source_xyz); b=input_coords(p,CP if cp else M06,"0 1 0 1 0 1" if cp else "0 1",rid,source,cp)
        require(a==b and len(a)==int(r["n_atoms"])==(55 if pose=="iso" else 130),"exact indexed coordinates")
        require([e for e,_ in a]==[e for e,_ in (g if pose=="iso" else c+g)],"atomic order")
        require(edges(a)==(edges(g) if pose=="iso" else expected_edges),"inferred graph identity/no cross bonds")
        for root in roots:
            paths=[f"archive/logs/{stem}.log",f"archive/chk/{stem}.chk",f"{parent}/prov/{rid}.prov",f"{parent}/summaries/{stem}.summary.txt"]
            for path in paths:
                target=root/path
                require(not target.exists() and not target.is_symlink(),"output collision: "+str(target))
        print(f"INPUT=PASS {rid} atoms={len(a)} inferred_edges={len(edges(a))} sha256={r['input_sha256']}")
    print("FIVE_INPUT_STATIC_QC=PASS")
    print("PHYSICAL_REFERENCE_LOG_QC="+("PASS" if args.archive_root else "PENDING"))
    print("WORKTREE_OUTPUT_COLLISION_QC="+("PASS" if args.check_worktrees else "LOCAL_ONLY"))
    print("SUBMISSION=NOT_PERFORMED")

if __name__=="__main__":
    main()
