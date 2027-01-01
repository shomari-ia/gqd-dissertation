# GQD Dissertation — Current Scientific Status

**Historical controlled date:** 2026-11-13 | **Latest checkpoint: 2027-01-01 UTC (Entries 126–142, below)**

**Purpose:** Canonical current-state summary for scientific decisions, committee reporting, and evidence-package generation.

This file summarizes the current scientific state. Detailed execution history remains in `LAB_JOURNAL.md`; machine-level run facts remain in `run_log.tsv`; supersession history remains in `supersession_register.tsv`.

## Current scientific baseline

| Component | Current status | Authoritative evidence |
|---|---|---|
| COOH-GQD carrier | ACCEPTED / RELEASED | `B3LYP-COOH-GQD-C1-004`; C55H18O2; 75 atoms; 0 imaginary frequencies; post-DFT molecular-model/topology audit PASS |
| COOH-GQD comparison | RETAINED COMPARISON | `B3LYP-COOH-GQD-C2-005`; valid corrected true minimum |
| Historical COOH-GQD v01 | SUPERSEDED_STRUCTURAL_MODEL | Historical execution retained; not eligible for current downstream scientific use |
| Isolated drug baselines | COMPLETE / ACCEPTED | `B3LYP-ERLOTINIB-001`, `B3LYP-GEFITINIB-001`, `B3LYP-VENETOCLAX-001`, `B3LYP-ABT737-001` |

## Corrected Erlotinib adsorption status

| Pose | Run ID | QC status | Scientific disposition | Current interpretation |
|---|---|---|---|---|
| Flat | `B3LYP-COOH-GQD-ERLOTINIB-FLAT-001` | PASS; 0 imaginary frequencies | ACCEPTED_ADSORPTION_MINIMUM | Valid corrected adsorption minimum |
| Slipped | `B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001` | PASS; 0 imaginary frequencies | ACCEPTED_ADSORPTION_MINIMUM | Valid corrected adsorption minimum; lower than flat at the current B3LYP SCF/Gibbs level |
| Edge | `B3LYP-COOH-GQD-ERLOTINIB-EDGE-003` | PASS; 0 imaginary frequencies | ACCEPTED_ADSORPTION_MINIMUM | Valid corrected adsorption minimum; Edge-001/002 retained separately as infrastructure-failure evidence |

Current B3LYP values:

- Flat: SCF = -3575.30485771 Hartree; Gibbs = -3574.426086 Hartree.
- Slipped: SCF = -3575.30729853 Hartree; Gibbs = -3574.428296 Hartree.
- Edge: SCF = -3575.25578701 Hartree; ZPE = 0.969539 Hartree; Gibbs = -3574.387683 Hartree.

All three required corrected Erlotinib adsorption basins are now resolved as true minima. At the current B3LYP-D3(BJ)/6-31G(d,p), SMD-water level, slipped is lower than flat by approximately 1.532 kcal/mol electronically and 1.387 kcal/mol in Gibbs free energy. Edge is higher than slipped by approximately 32.324 kcal/mol electronically and 25.485 kcal/mol in Gibbs free energy.

These are relative total-system energies for equal-composition adsorption minima. The controlled BSSE gate is now closed; M06-2X validation and planned descriptor analyses remain pending before the final Phase I Erlotinib conclusion.

## Erlotinib BSSE energetic validation

Gas-phase Boys-Bernardi Counterpoise calculations were performed at B3LYP-D3(BJ)/6-31G(d,p) on the frozen accepted SMD-water optimized geometries because Gaussian 16 does not permit automated Counterpoise with SCRF.

The primary adsorption model remains SMD water. The reported corrected estimate is therefore explicitly:

`E_bind,SMD+BSSE = E_bind,raw,SMD + BSSE_gas`

| Pose | Raw SMD binding (kcal/mol) | Gas BSSE (kcal/mol) | SMD + gas-BSSE estimate (kcal/mol) | Δ vs lowest |
|---|---:|---:|---:|---:|
| Slipped | -45.712 | +11.572 | -34.140 | 0.000 |
| Flat | -44.180 | +11.026 | -33.154 | +0.986 |
| Edge | -13.388 | +3.316 | -10.072 | +24.068 |

The BSSE correction preserves Slipped as the nominal lowest-energy pose but reduces the Slipped-versus-Flat separation to 0.986 kcal/mol. The independent gas-phase Counterpoise corrected interaction values are -34.71 kcal/mol for Slipped and -34.63 kcal/mol for Flat, a difference of only 0.08 kcal/mol. Accordingly, Flat and Slipped are treated as a near-degenerate low-energy adsorption pair. Edge remains clearly less favorable.

## Erlotinib M06-2X validation

Independent higher-level single-point validation was completed at M06-2X/6-311+G(d,p), SMD water on the accepted B3LYP geometries.

Method-matched electronic reference energies:

- C1 COOH-GQD: -2257.21308993 Ha.
- Erlotinib: -1317.09055446 Ha.

| Pose | M06-2X electronic binding (kcal/mol) | Δ vs Slipped (kcal/mol) |
|---|---:|---:|
| Slipped | -37.074 | 0.000 |
| Flat | -36.029 | +1.044 |
| Edge | -8.335 | +28.739 |

M06-2X independently reproduces the B3LYP+BSSE interpretation. Flat and Slipped form a near-degenerate low-energy adsorption pair, with Slipped nominally favored by approximately 1 kcal/mol. Edge remains substantially less favorable.

These are electronic single-point binding energies evaluated on accepted B3LYP geometries. They are not M06-2X Gibbs free energies and are not M06-2X BSSE-corrected values.


## Active HPC platform

Magnolia / Slurm / Gaussian 16 C.02 is validated and released for new Gaussian production.

Controlled validation:

- Run ID: `B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001`
- Slurm job: `320607`
- Node: `node019`
- Scientific disposition: `ACCEPTED_PLATFORM_VALIDATION`
- SCF = -1317.40085224 Hartree
- ZPE = 0.420518 Hartree
- Gibbs = -1317.040903 Hartree
- optimization completed
- 0 imaginary frequencies
- QC PASS

The Magnolia result reproduced the accepted Maple Gaussian 16 C.01 Erlotinib baseline exactly to the precision reported by the project QC summaries.

Maple is closed to new Gaussian production work. Historical Maple results remain valid according to their scientific dispositions.

## Evidence-control state

- Run ledger: 33 runs at the Erlotinib BSSE closure; execution/QC status remains separated from scientific disposition.
- Archive: 87 physical scientific files inventoried in `archive_manifest.tsv`; checksum verification PASS at the Erlotinib BSSE closure.
- Lab Journal: Entries 001-074; Entry 074 records the accepted Erlotinib BSSE energetic validation.
- Historical malformed-GQD Erlotinib complexes: QUARANTINED / NOT ELIGIBLE FOR REUSE.
- Acceptance logic: governed by `docs/acceptance_gates_v2.md`.
- Execution strategy / forecast: `docs/execution_plan_v2.md`.
- Canonical Phase I workflow: `docs/computational_workflow.md` (v2.0).
- Storage / full-calculation map: `docs/storage_map.md` (v2.0).
- Publication / defense journal design: `docs/research_journal_publication_edition.md`.
- Scientific evidence index: `scientific_evidence_register.tsv`.
- Supersession/change-control index: `supersession_register.tsv`.

## Immediate authorized work

1. Complete the Erlotinib flat/slipped/edge pose comparison using the three accepted adsorption minima.
2. Advance the accepted Erlotinib minima into controlled binding-energy/BSSE and M06-2X validation under the canonical workflow.
3. Record descriptor/interaction analyses required for the final Erlotinib adsorption conclusion.
4. Continue the locked Phase I sequence with Gefitinib after the Erlotinib validation gates are closed.
5. Apply Acceptance Gates v2.0 to every promotion, hold, failure, supersession, and committee-facing claim.

## Committee Notes

The earlier structural criticism applied to the historical GQD lineage and was scientifically valid. That lineage is no longer used as the current carrier model. The underlying structure was rebuilt deterministically, the corrected alternatives were independently validated and recomputed, and Class-1/C1 was selected as the authoritative production baseline.

**Working completion objective:** major computational work targeted for December 2026–January 2027, subject to convergence behavior and the remaining adsorption, pH-response, docking, and molecular-dynamics workloads.


## 2026-12-05 checkpoint (Entry 105; supersedes earlier pending-descriptor status)
Erlotinib sampled minima, BSSE/M06-2X energetic validation, geometric/charge/FMO/NCI/QTAIM descriptors and research-use visualization QC/archive/visual review accepted. Interpretation bounded to three sampled configurations. Last quantum count 38. DFR linked in DWSI; SEP-003 working consolidation in docs/SEP-003_erlotinib_consolidation.md. Actual archive reconciliation, conformer decision and legacy construction reconciliation pending; Gefitinib construction/submission not released. Publication styles and remaining FMO image embeds nonblocking. No scope/order change.


## 2026-12-06 checkpoint — Entry 107
Gefitinib source integrity and accepted isolated monomer geometry export/inspection PASS on Magnolia; 55 atoms C22H24ClFN4O3, neutral singlet, 159 positive modes, atom order and final Gaussian coordinates identical at parsed precision. Accepted export SHA256 4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a, locally untracked; exact byte retrieval and canonical commit pending. Quinazoline core indices 8,9,17,18,19,20,21,22,23,25; N8 provisional Erlotinib-N6 analogous acceptor (confirm full geometry), N9 alternative. Legacy stash preserved; no new quantum submissions. Gefitinib construction and production not yet released; SEP-003 and conformer decision pending.


## Entry 108 — accepted Gefitinib XYZ canonical archive and preflight release
Exact accepted Gefitinib geometry now Git-tracked, SHA256 4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a. N8 selected as analogous quinazoline edge starting hypothesis. Configured constructor v01 released for read-only regression and geometry screening; no production release or new quantum calculations. See docs/gefitinib_construction_preflight.md. Local export backup and fast-forward, runtime preflight, candidate write/post-write gates pending.


## Entry 109 — Gefitinib construction preflight PASS
Actual Erlotinib regression and Gefitinib three-pose geometry-only screening passed. Candidate write and independent saved-file QC released; no candidate files or Gaussian submissions yet. Source and legacy stash intact. SEP-003 archive and bounded conformer decision pending; no change to last quantum ledger count 38.


## Entry 110 — Gefitinib three starting structures numerically accepted
GEF-CONSTRUCTION-001 actual XYZ construction and independent saved-file QC PASS. All four file digests recorded. Canonical archive and scientific visual review pending; Gaussian input/submission not released. No new quantum calculations; last ledger count 38. SEP-003 final archive and bounded conformer decision remain open.


## Entry 111 — Gefitinib construction archive and visual gate closed
GEF-CONSTRUCTION-001 all four original artifacts recovered byte-identical and canonically archived. FIG-P1-GEF-GEO-001 actual coordinate review passed and embedded in DWSI. Starting-geometry acceptance complete; Gaussian input preparation/validation and submission pending. No new quantum work, last ledger count 38. SEP-003 final evidence package and bounded conformer decision pending.


## Entry 112 — Gefitinib inputs prepared, not submitted
Three canonical B3LYP-D3(BJ)/6-31G(d,p) SMD-water opt/freq v01 inputs prepared from accepted GEF-CONSTRUCTION-001. Independent Magnolia input preflight and advancement disposition pending; no jobs submitted. Quantum ledger remains 38 as last recorded. SEP-003/conformer decision outstanding.


## Entry 113 — Gefitinib technical release gate complete; advancement HOLD
Three canonical inputs independently passed on Magnolia. Construction backup and archive identity verified; legacy stash preserved. No active jobs or new submissions; 38 quantum records. Untracked prior Erlotinib evidence retained. Remaining gate is explicit scientific advancement disposition under Execution Plan v2.0, with SEP-003 formal archive/conformer decisions pending. No new production release yet.


## Entry 114 — parallel advancement approved
Gefitinib three opt/freq inputs RELEASED for scheduler submission; actual job IDs pending. Erlotinib bounded conformer validation protocol and SEP-003 archive consolidation proceed in parallel. No scope/gate change, final SEP-003 closure or new quantum ledger rows (38). Execution Plan v2.0 amendment A01 controls sequencing.


## Entry 115 — Gefitinib production submitted
Three opt/freq jobs acknowledged by Slurm: Flat 387325, Slipped 387326, Edge 387327, defq. All pending in supplied submission transcript; completion and scientific acceptance unknown. Receipt /ddnlus/r2751/gqd-submission-receipts/GEF-OPT-FREQ-001. Production checkout pinned to 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5 while active. Do not resubmit or synchronize during active production. Last completed quantum ledger count 38. Parallel SEP-003 archive and bounded conformer validation continue; physical archive audit and conformer implementation pending.


## Entry 116 — physical core quantum archive verified
SEP-003 physical core archive PASS (34/34, 13 accepted runs, 4166403508 bytes). Descriptor/visual acceptance unchanged; Drive consolidation and bounded conformer validation remain open. Repository source atom order and indexed graph reconcile; local RDKit preflight next. Gefitinib jobs 387325–387327 last observed pending, no fresh status. Keep production checkout pinned; no new completed quantum records (38).


## Entry 117 — first Gefitinib terminal accounting and Erlotinib conformer source QC
User scheduler snapshot: Flat 387325 RUNNING 15:27:16 node038; Slipped 387326 FAILED 08:44:41 exit 1:0 node038 (cause unclassified); Edge 387327 COMPLETED 15:01:08 exit 0:0 node033 (scientific QC pending). No retry or acceptance released. RDKit 2026.09.2 source QC PASS for neutral Erlotinib, MMFF parameters and ETKDGv3 available; conformer generation/validation pending. Keep production checkout pinned while Flat active; last completed quantum ledger count 38. SEP-003 final closure pending.


## Entry 118 — Gefitinib terminal diagnostics
Flat 387325 still RUNNING at captured accounting (15:48:29). Slipped 387326 numerical PCM matrix inversion failure (Inv3 failed in PCMMkU, L502, incomplete optimization); root trigger unresolved; no retry. Edge 387327 Gaussian/QC PASS, independent identity and 384 positive frequencies PASS, SCF -4115.50918632 Ha, Gibbs -4114.617304 Ha, H75-N83 1.596302058 A. Final topology and archive/ledger acceptance pending. Artifact digests recorded in Entry 118. Keep active checkout pinned. No new accepted minima or completed ledger rows yet. Conformer validation and SEP-003 closure remain open.


## Entry 119 — Edge scientific minimum; Slipped diagnostic retained
Edge 387327 final topology and identity/frequency checks PASS; ACCEPTED_ADSORPTION_MINIMUM, H75-N83 1.596302058 A, plane angle 88.203059224 deg. HOLD downstream until canonical XYZ/metadata/ledger archive registration. Slipped 387326 retained numerical diagnostic; last three frames intact, raw SCF-coordinate association/recovery input pending. Flat running at 15:57:45 snapshot. Exact terminal byte inventory recorded; no Edge repeat or retry/sync. Generated ledger still 38 rows. Parallel Erlotinib validation remains open.


## Entry 120 — Gefitinib exact terminal artifacts archived; recovery input prepared
Edge optimized XYZ and Slipped diagnostic seed plus four exact terminal metadata files archived. Slipped frame 28 raw SCF association PASS (orientation 46826, SCF 47169; 0 A pair-distance discrepancy; later 48284 excluded). Slipped-002 prepared with fresh CalcFC and MaxStep=10, unchanged SMD/electronic model; actual deployment/preflight/submission pending. Flat 387325 running 16:45:56 in supplied snapshot. Preserve active production checkout; separate worktree for recovery. Edge accepted, downstream hold until canonical generated ledger/index reconciliation. Last generated ledger 38; SEP-003/conformer validation open.


## Entry 121 — Slipped recovery submitted; conformer screening prepared
Slipped-002 job 387497 submitted, pending in user snapshot, independent worktree pinned 0356588d0d8c67e412a52dfa3246b1406026305b. Flat 387325 running 16:57:52 at snapshot; original checkout preserved. Edge accepted, generated ledger/index registration pending. Bounded Erlotinib candidate-screening script prepared, actual execution and candidate acceptance pending. No conformer quantum jobs. SEP-003 final release open.


## Entry 122 — bounded Erlotinib screening completed
50/50 embedded and eligible; 49 distinct representatives across three tested criteria; selected 46,40,38 consistently. Manifest/hash inventory in Entry 122. Independent saved-ensemble audit and candidate visual review pending before DFT; no new conformer quantum submissions. Flat 387325 running 17:45:25 node038, Slipped-002 387497 running 00:47:32 node027 at snapshot; both checkouts preserved. Edge accepted. SEP-003 final closure and generated ledger/index reconciliation pending.


## Entry 123 — independent Erlotinib screening and visual review PASS
All 50 saved structures independently audited; selected 046/040/038, distinct by tested criteria; 29 duplicate of 31. Six exact review files archived, reference already canonical; full ensemble and screening JSON stay on Magnolia. FIG-P1-ERL-CONF-001 research visual PASS and embedded DWSI. Three isolated opt/freq inputs prepared with reference-matched electronic/numerical method; independent local preflight and submission pending. No new accepted DFT minima. Flat 387325 running 18:01:17 node038; Slipped-002 387497 running 01:03:24 node027 at captured snapshot. No active checkout changes. Generated ledger 38; SEP-003 final closure open.


## Entry 124 — bounded Erlotinib DFT submission PASS
ALT-001/046 387583 running node058, ALT-002/040 387584 pending None, ALT-003/038 387585 pending Priority at captured submission snapshot. Gefitinib Flat 387325 running 19:08:34 node038; Slipped-002 387497 running 02:10:41 node027. Five active jobs, all three checkouts preserved. Validation checkout pinned 189b8b8464988b583e3996622886c4bc3197d870. Actual terminal evidence and scientific acceptance pending, no new generated ledger rows (38). SEP-003 core transfer index prepared; reference thermochemistry verification, conformer comparison and Drive package closure pending.


## Entry 125 — Erlotinib reference thermochemistry verified; five jobs running
Accepted reference original log SHA256 matched; B3LYP-D3(BJ)/6-31G(d,p), SMD water, 298.15 K/1 atm, 52 atoms neutral singlet, converged optimization, 150 positive modes (min 14.3361 cm^-1), Gibbs -1317.040903 Ha independently verified. ZPE .420518 Ha, Gibbs correction .359949 Ha. Reference gate closed. At captured accounting all five jobs running: Gefitinib Flat 387325 node038 19:21:05, Slipped-002 387497 node027 02:23:12; Erlotinib ALT-001 387583 node058 00:12:31, ALT-002 387584 and ALT-003 387585 node026 00:12:29. All three checkouts preserved. No new accepted quantum results, last generated ledger 38. Next external SEP-003 core-log staging; actual terminal acceptance and final Drive/committee closure pending.

## Entries 126–137 — current checkpoint (2026-12-31 UTC; supersedes prior pending-status statements)
SEP-003 Erlotinib CLOSED within sampled-pose scientific and verified core-evidence scope (Entry 136, 21/21 Drive metadata SHA256/size matches; full archive cloud mirror and quasi-RRHO remain separate, no external committee submission). Canonical archive reconciliation Entry 133/134: 47 generated quantum rows, 120 physical artifacts; two accepted validation-only Erlotinib conformer alternatives and one retained failed diagnostic, no production baseline replacement. Gefitinib Flat-003 and Edge-001 are accepted adsorption minima, each 384 positive frequencies; Flat SCF -4115.56238697 Ha/G -4114.658899 Ha, Edge -4115.50918632 Ha/G -4114.617304 Ha. Slipped-001/002/003 are retained diagnostics. Slipped-003 job 393187 FAILED L9999 after 400 Cartesian cycles, no frequency/Gibbs; terminal hashes verified and exact metadata/3 diagnostic geometries registered. Recurring near-Flat geometry, steps 389/396 drug-heavy RMSD to Flat 0.02433 Å and mutual 0.000003218 Å, supports approach to basal region but no independent stationary point or formal basin equivalence. Stop automatic recovery. Generated ledger/physical archive reconciliation of one additional terminal run/two physical raw artifacts pending; no downstream release yet. Recommend explicit two-minimum advancement after reconciliation and researcher approval. See LAB_JOURNAL Entry 137 and docs/gefitinib_slipped_003_diagnostic_review.md. Preserve locked C1 carrier, drug order, three initial-pose lineages and original worktrees.

## Entry 138 — incremental archive/ledger reconciliation CLOSED (2026-12-31 UTC)
RECONCILIATION-002 physical archive and generated canonical records reconciled: 48 run records, 122 verified raw artifacts, 7,595,567,606 bytes. Previous 47/120 records unchanged. New Slipped-003 run FAILED / RETAINED_DIAGNOSTIC and its log/checkpoint only; both reconstructed generated TSV digests match Magnolia exactly. Two-minimum Gefitinib scientific advancement (Flat-003, Edge-001) remains HOLD pending explicit researcher approval, with Slipped unresolved and no additional automatic recovery. SEP-003 remains CLOSED within defined scientific/core evidence scope. No additional calculation released; full Drive archive mirror and consistent quasi-RRHO remain separate.

## Entry 139 — researcher-approved two-minimum Gefitinib energetic preparation (2026-12-31 UTC)
Flat-003 and Edge-001 released for five controlled downstream input preparations only (two gas-phase BSSE and three M06-2X SMD single points, including isolated Gefitinib). Actual Magnolia preflight and separate submission authorization pending. Slipped-001/002/003 remain retained diagnostics, not a third minimum or formal basin equivalence. No further automatic recovery, scope expansion, or next-drug release. Local exact coordinate, fragment, topology, method, naming and checksum QC PASS; see docs/gefitinib_energetics_preflight.md and calculations/phase1_dft/gefitinib_energetics_preflight.tsv. Existing M06 C1 energy reference eligible conditionally on original physical log verification; historical checkpoint digest discrepancy retained, no dependency. Entry 138 48/122 generated records unchanged; SEP-003 remains CLOSED within defined scientific/core evidence scope.

## Entry 140 — Magnolia energetic preflight PASS (2026-12-31 UTC)
At 19:08:12 UTC, separate clean detached worktree gqd-gefitinib-energetics-001 pinned to Entry 139 d55dea3fd499ce4e200f8dbbfc94502f34c28b17; five static input hashes/atom counts/graphs matched the manifest, all five physical reference logs PASS, duplicate-job and registered-worktree collision checks PASS; no active user jobs, no submission. Method-matched C1 M06 electronic reference verified for reuse; historical checkpoint discrepancy retained and not used. Five prepared runs preflight-qualified; explicit submission authorization pending. Preserve the pinned production worktree, Entry 138 generated ledger/archive (48/122), accepted two-minimum scope and Slipped diagnostics. SEP-003 CLOSED within defined scientific/core evidence scope.

## Entry 141 — Controlled Gefitinib energetic submission PASS (2027-01-01 UTC)
At 02:49:07 UTC, Slurm acknowledged all five approved energetic validation jobs after repeat preflight PASS: Flat BSSE 426545, Edge BSSE 426546, isolated Gefitinib M06-2X 426547, Flat M06-2X 426548, Edge M06-2X 426549. All PENDING at the immediate scheduler observation (Flat BSSE None; four Priority); actual current state and terminal scientific QC unknown. Input hashes and job names match the committed manifest. Dedicated worktree remains pinned to d55dea3fd499ce4e200f8dbbfc94502f34c28b17; receipts /ddnlus/r2751/gqd-submission-receipts/GEF-ENERGETICS-001; transcribed scheduler/receipt inventory calculations/phase1_dft/gefitinib_energetics_submission.tsv. No new scientific results or terminal ledger rows (48/122 unchanged). Preserve historical carrier checkpoint discrepancy and Slipped diagnostics; no additional submissions or next-drug release. SEP-003 CLOSED within defined scope. Next: track five job IDs and independently validate terminal evidence.

## Entry 142 — Interim Gefitinib energetic execution status (2027-01-01 UTC)
At 03:17:37 UTC user-reported scheduler accounting: 426546 Edge BSSE and 426547 isolated Gefitinib M06-2X COMPLETED 0:0, Gaussian/QC exit 0 and normal termination. Edge BSSE +0.005027609558 Ha (gas-phase raw -18.78/corrected -15.62 kcal/mol; printed five-SCF arithmetic consistent subject to full fragment sequence audit); isolated M06-2X SCF -1857.33642169 Ha. These are preliminary terminal values, not yet independently accepted. Flat BSSE 426545 and complex M06-2X 426548/426549 RUNNING. All runtime commits match Entry 139; complex M06 runtime dirty=true, other three false, cause to verify read-only. Preserve pinned worktree, no resubmission or cleanup and no new generated ledger/archive entries (48/122). SEP-003 remains closed within defined scope. Next: artifact-level terminal QC and monitor remaining three jobs.
