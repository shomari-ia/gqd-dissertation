#!/usr/bin/env python3
"""Read-only pre-submission gate for the exact archived Gefitinib starting geometries."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"structures/complexes_corrected/GEF-CONSTRUCTION-001"
STAGE=ROOT/"calculations/phase1_dft/b3lyp"
ROUTE="#p opt=(calcfc,tight,maxcycles=200) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm"
MANIFEST="fe24c45b414d029bcf03bba179f54e4892c8b9dfb933b3dc95e234b3eb9508bb"
EXPECTED=[
  {
    "pose": "flat",
    "id": "B3LYP-COOH-GQD-GEFITINIB-FLAT-001",
    "sourceSha": "f66caba5b586304838366579a8d13fc225f89b432216a24b9d962b05f298fb7c",
    "inputBlob": "35771bb6edb8d8a1d397721a2779099829180436"
  },
  {
    "pose": "slipped",
    "id": "B3LYP-COOH-GQD-GEFITINIB-SLIPPED-001",
    "sourceSha": "428470404b00a5d37774208716ec069edbaacf2051852670eb8c712ea721e8a3",
    "inputBlob": "75e04b922d5a77145fc02063b86d5df1a9f04cc5"
  },
  {
    "pose": "edge",
    "id": "B3LYP-COOH-GQD-GEFITINIB-EDGE-001",
    "sourceSha": "c89dd0725b9ebdaf97fff351c8754db27d785e3585925295375506ed73156e10",
    "inputBlob": "f65296f266cc4bf6125fde15fe2832152570e8d0"
  }
]
def require(ok,msg):
    if not ok:
        raise SystemExit("HOLD: "+msg)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    require(sha(SOURCE/"manifest.json")==MANIFEST,"Manifest hash")
    m=json.loads((SOURCE/"manifest.json").read_text())
    require(m["formula"]=="C77H42ClFN4O5" and m["atoms"]==130,"Manifest identity")
    ledger=(ROOT/"run_log.tsv").read_text().splitlines()
    notes=(ROOT/"run_notes.tsv").read_text().splitlines()
    for r in EXPECTED:
        p=r["pose"]; rid=r["id"]; stem=f"cooh_gqd_c1_gefitinib_{p}_b3lyp_optfreq_v01"
        xyz=SOURCE/f"cooh_gqd_c1_gefitinib_{p}_start_v01.xyz"
        inp=STAGE/"inputs"/(stem+".com")
        require(sha(xyz)==r["sourceSha"]==m["poses"][p]["xyz_sha256"],p+" source hash")
        blob=subprocess.check_output(["git","hash-object",str(inp)],cwd=ROOT,text=True).strip()
        require(blob==r["inputBlob"],p+" input blob")
        raw=inp.read_bytes()
        require(raw.endswith(b"\n\n") and not raw.endswith(b"\n\n\n") and b"\r" not in raw,p+" terminal blank record")
        lines=raw.decode("ascii").splitlines()
        x=xyz.read_text().splitlines()
        require(x[0]=="130" and len(x)==132,p+" XYZ count")
        require(lines[:8]==[f"%chk=archive/chk/{stem}.chk","%mem=32GB","%nprocshared=16",ROUTE,"",f"{rid} | corrected C1 COOH-GQD + Gefitinib | {p} | v01","","0 1"],p+" input header")
        require(lines[8:-1]==x[2:] and lines[-1]=="",p+" input coordinate records")
        require(Counter(l.split()[0] for l in lines[8:-1])==Counter(C=77,H=42,Cl=1,F=1,N=4,O=5),p+" formula")
        require(not any(l.split("\t")[0]==rid for l in ledger+notes),rid+" already in ledger or notes")
        for target in [ROOT/"archive/logs"/(stem+".log"),ROOT/"archive/chk"/(stem+".chk"),STAGE/"prov"/(rid+".prov"),STAGE/"summaries"/(stem+".summary.txt")]:
            require(not target.exists(),"Existing evidence: "+str(target))
        print(f"{p.upper()}_INPUT_QC=PASS; RUN_ID={rid}; SHA256={sha(inp)}")
    print("GEFITINIB_INPUT_PREFLIGHT=PASS")
    print("SUBMISSION_NOT_EXECUTED")
if __name__=="__main__":
    main()
