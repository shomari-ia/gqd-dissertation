# Gefitinib deterministic construction preflight — Entry 108

The exact accepted Gefitinib XYZ is committed; SHA256 4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a, 3023 bytes. Source B3LYP-GEFITINIB-001. Core indices 8,9,17,18,19,20,21,22,23,25; N8 (neighbors C21,C25) selected as analogous quinazoline N6 of Erlotinib, not claimed optimal. Core plane RMS 0.02136586 A from independent inspection of recovered coordinates. Combined atom count 130, C77H42ClFN4O5. Carrier unchanged.

New script scripts/build_complex_configured_v01.py reuses the corrected constructor's geometry helpers, generalizes basal/edge placement through explicit drug configs, and checks reproduction of all three archived Erlotinib starting XYZs against fixed original hashes and 1e-8 A coordinate-component tolerance. It does not replace or rerun the original constructor. Proposed Gefitinib geometry-only grid: basal two faces, azimuth 0..355 degrees by 5, separation 3.4..5.5 A by 0.1, Flat centered and Slipped 2.5 A away from C1. Lowest eligible separation, then greatest all-atom clearance, then heavy clearance; deterministic ties. Edge N8 at H75···N8 1.90 A on donor-axis extension with acceptor lone-pair bisector aligned toward H, twists 0..355 by 5, 70..90 degree core-plane angle; choose nearest 80 degrees then maximum non-target clearance. Heavy minimum 2.0 A and all-atom minimum 2.0 A except only the intended donor H-acceptor contact. This screening is not energy ranking, conformer sampling, optimization, or proof of basin uniqueness. If no eligible geometry, stop without relaxing gates. Actual-data regression and read-only screening must pass before candidate write release; post-write independent topology/geometry/visual inspection and Gaussian inputs/production remain separate. New script not yet runtime tested. No Gaussian submission. Bounded Erlotinib conformer decision and SEP-003 final archive closure still pending.


## Entry 109 — actual-data PASS, candidate write release
Erlotinib three-pose regression max coordinate-component residuals 4.9691e-11/4.9991e-11/4.9938e-11 A; source backup and canonical identity PASS. Gefitinib Flat B/80 deg/3.6 A/0 offset; Slipped B/20 deg/3.6 A/2.5 A away from C1; Edge N8, twist 260 deg, H-N 1.90 A, plane 80.09858 deg. Heavy minima 2.499057/2.431109/2.874176 A, all minima 2.062650/2.037477/1.900000 A; other Edge pairs >=2.569850 A. All three rigid errors 5.3291e-15 A. Geometry-only screening closed. Candidate writing in fresh directory plus independent saved XYZ QC (scripts/audit_gefitinib_start_v01.py) now released; auditor runtime pending. Visual review and Gaussian preparation/production separate. No quantum work authorized by this release.


## Entry 110 — written candidate QC PASS
GEF-CONSTRUCTION-001 all three saved XYZs independently passed actual-data audit; carrier coordinate records, fragment identity/order, proper rigid fit, distance-inferred connectivity, preflight metrics and clash rules preserved. Saved rigid max errors Flat/Slipped/Edge 1.271e-10/1.250e-10/1.119e-10 A, within 1e-8 A tolerance. SHA256 Flat f66caba5b586304838366579a8d13fc225f89b432216a24b9d962b05f298fb7c; Slipped 428470404b00a5d37774208716ec069edbaacf2051852670eb8c712ea721e8a3; Edge c89dd0725b9ebdaf97fff351c8754db27d785e3585925295375506ed73156e10; manifest fe24c45b414d029bcf03bba179f54e4892c8b9dfb933b3dc95e234b3eb9508bb. Original package untracked on Magnolia; exact transfer and visual review pending before Gaussian preparation/release. No rerun required; preserve package unchanged.


## Entry 111 — exact archive and visual review CLOSED
All four decoded package files match Entry 110 SHA256 digests and canonical Git blob identities. FIG-P1-GEF-GEO-001 rendered from original XYZs, common carrier-centered frame and scale, both views; visual review confirms all three starting hypotheses. Display bonds are distance-inferred within fragments; dashed Edge connector identifies intended contact. DWSI embedded image/caption verified. Canonical package structures/complexes_corrected/GEF-CONSTRUCTION-001/. Starting geometry accepted; not optimized minima or energy ranking. Input preparation and production release separate. No new quantum jobs.


## Entry 112 — Gaussian input preparation only
Three new opt/freq v01 files under calculations/phase1_dft/b3lyp/inputs/ from exact archived starting XYZs. Common route based on accepted Erlotinib Edge-003: #p opt=(calcfc,tight,maxcycles=200) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm. Neutral singlet 130 atoms, 16 cores/32 GB Gaussian, unique checkpoints; existing Magnolia wrapper provides 64 GB/48 h/local scratch. Read-only independent input auditor verifies coordinate records, exact header, SHA256 lineage, input blob identity, terminal blank and output collision controls. Actual runtime preflight and advancement decision pending. No submission yet.


## Entry 113 — independent actual Magnolia input QC PASS
All three inputs passed; input SHA256 Flat b34a70faf6de2dc6a7ecbd18a87d70ad2d466865ac4fe9bf95dc4d0269816e45, Slipped 1bbe4480499e8b6b93f0b33cddec58c744c718c094d03c2ba7d93dd99831b2c8, Edge 68ff44c72b29a5baa95edce79a32c5d39c75546d5b63a122ae06fe0ef14ef25d. Four source files locally reconciled; backup /ddnlus/r2751/gqd-gef-construction-cSwZaL; stash retained. No active jobs or tracked changes observed; untracked Erlotinib evidence preserved. Technical preflight closed; submission HOLD remains for explicit scientific advancement disposition. Do not change inputs or misreport runtime Git dirty flag.


## Entry 114 — production submission authorized
Researcher approved sequencing amendment A01. Three audited inputs released via scripts/submit_gefitinib_optfreq_v01.sh and unchanged Magnolia wrapper. One-time receipt and per-job IDs required; stop on partial submission, reconcile rather than retry. Actual job IDs pending. No accepted result or gate changed.


## Entry 115 — scheduler submission acknowledged
All three inputs revalidated and submitted from 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5. Flat job 387325, Slipped 387326, Edge 387327; all PD at captured queue snapshot. Receipt /ddnlus/r2751/gqd-submission-receipts/GEF-OPT-FREQ-001. Submission gate CLOSED, execution/optimization/frequency/independent scientific and archive gates open. Keep running checkout unchanged; no duplicate submission. No new accepted minima yet.


## Entry 117 — initial terminal accounting
Flat 387325 RUNNING 15:27:16 node038; Slipped 387326 FAILED 08:44:41 exit 1:0 node038; Edge 387327 COMPLETED 15:01:08 exit 0:0 node033. Slipped cause unclassified, Edge scientific acceptance pending. Read-only diagnostic only; no duplicate or retry submission, no production checkout changes while Flat active. No adsorption minimum accepted from scheduler state alone.


## Entry 118 — terminal numerical diagnostic
Slipped-001 failed in PCM matrix inversion (Inv3 failed in PCMMkU, L502); incomplete optimization, intermediate SCF only, no frequencies. Root cause not established; preserve original log/checkpoint/provenance/summary, no retry until history and geometry reviewed. Edge-001 normal termination, optimization completed, independent identity/frequency PASS (384 finite positive modes, minimum 4.8001 cm^-1, no imaginary/zero). SCF -4115.50918632 Ha, ZPE .992940 Ha, Gibbs -4114.617304 Ha; H75-N83 1.596302058 A. Final topology and archive/ledger acceptance pending. All terminal artifact digests and resource/provenance facts in Entry 118. Flat still running at snapshot; do not synchronize production checkout.


## Entry 119 — Edge structural acceptance and Slipped recovery assessment
Edge final topology/identity/frequency PASS, ACCEPTED_ADSORPTION_MINIMUM; retain without rerun. Angle 88.203059224 deg, H75-N83 1.596302058 A, O-H-N 178.616018828 deg, heavy minimum 2.632070900 A. Canonical XYZ and exact metadata/ledger registration pending before downstream release. Slipped 29 frames/SCFs, last three indexed graphs unchanged; final parsed frame angle 9.815297594 deg, heavy minimum 3.223619166 A. Step 29 incomplete, subsequent PCM inversion failed; establish raw SCF-coordinate lineage before recovery. Same model, no cavity changes or blind checkpoint restart, no new submission or sync. Exact byte inventory/hash evidence Entries 118–119. Archive generator v01 mappings added remotely; no live rebuild while Flat active.


## Entry 120 — exact terminal archive and recovery input
Six transferred files verified and archived byte-identical: Edge optimized XYZ, Slipped recovery seed, both original provenance and summaries. Slipped source raw orientation 46826 precedes successful SCF 47169 (-4115.54779374 Ha); pair-distance discrepancy 0 A; later orientation 48284 excluded. Source SHA256 45df4a171e721b0c9b7d64c9d511769e96d1f0965e786a0b562728ccbb1dcb45. Recovery input calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v02.com SHA256 c3f10fbe54c59423600a3e0382138b9e9424ae6494ac453a9d257cc2b0ddbf63, route #p opt=(calcfc,tight,maxcycles=200,maxstep=10) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm. Fresh Hessian, reduced initial optimization trust radius, same scientific model; no solver/cavity change or checkpoint reuse. Independent preflight and submission pending. Separate pinned worktree to protect original active checkout; no archive overwrite. Generated ledger/index reconciliation pending. Edge accepted, no repeat.


## Entry 121 — recovery submission acknowledged
Slipped-002 job 387497, defq, PD at captured snapshot; seed/input/wrapper SHA256 and independent coordinate/identity checks PASS. Separate detached worktree /ddnlus/r2751/gqd-gefitinib-slipped-002 pinned 0356588d0d8c67e412a52dfa3246b1406026305b, receipt /ddnlus/r2751/gqd-submission-receipts/GEF-SLIPPED-002. Original production checkout remains pinned; Flat 387325 running 16:57:52 at snapshot. No retry duplicate, no synchronization or output reconciliation while active. Recovery acceptance pending.
