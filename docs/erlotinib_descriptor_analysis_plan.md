# Erlotinib Descriptor Analysis Plan — Gate 1

## Scientific purpose

The descriptor stage must explain the accepted energetic result rather than
generate an unrestricted catalog of properties.

Current energetic conclusion:

- Flat and Slipped form a near-degenerate low-energy adsorption pair.
- Slipped is nominally favored.
- Edge is substantially less favorable.

The descriptor questions are therefore:

1. What intermolecular contacts stabilize Flat and Slipped?
2. Why are Flat and Slipped energetically similar?
3. Why is Edge substantially weaker despite its short polar contact?
4. Is adsorption accompanied by reproducible drug-to-GQD charge redistribution?
5. Where are the frontier orbitals localized after adsorption?

## Authoritative source hierarchy

### Geometry descriptors

Use the accepted B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimized minima:

- B3LYP-COOH-GQD-ERLOTINIB-FLAT-001
- B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001
- B3LYP-COOH-GQD-ERLOTINIB-EDGE-003

These remain the authoritative optimized geometries.

### Electronic-density descriptors

Use the accepted method-matched M06-2X/6-311+G(d,p), SMD-water
single-point wavefunctions:

- M062X-COOH-GQD-C1-001
- M062X-ERLOTINIB-001
- M062X-COOH-GQD-ERLOTINIB-FLAT-001
- M062X-COOH-GQD-ERLOTINIB-SLIPPED-001
- M062X-COOH-GQD-ERLOTINIB-EDGE-001

The existing binary checkpoints have been converted with Gaussian formchk
to formatted checkpoints for post-processing. No new SCF calculation is
required for the core descriptor package.

## Core descriptor package

### Tier 1 — accepted existing evidence / direct post-processing

1. Interfragment and pose geometry
   - minimum heavy-atom distance
   - contact counts
   - GQD/drug plane relationship
   - surface separation
   - targeted polar-contact geometry

2. Frontier orbital energies
   - HOMO
   - LUMO
   - HOMO-LUMO gap

3. Frontier orbital spatial distributions
   - HOMO cube
   - LUMO cube
   - qualitative fragment localization

4. Charge redistribution
   - Mulliken fragment charges retained only as preliminary evidence
   - Hirshfeld and Hirshfeld-I fragment charges used for controlled interpretation

5. Noncovalent interaction analysis
   - NCI/RDG restricted to GQD-drug interfragment regions
   - comparison of Flat, Slipped, and Edge

### Tier 2 — conditional

6. QTAIM
   - perform after NCI/RDG validation
   - focus on interfragment bond critical points and the Edge polar contact
   - do not interpret absence of a bond critical point as absence of interaction

## Deferred analyses

The following are not authorized at Gate 1:

- Fukui indices
- TDDFT/UV-Vis
- difference-density calculations requiring new fragment single points
- ELF
- DOS

They may be added only if a specific dissertation question requires them.

## Gate-1 findings

M06-2X HOMO-LUMO gaps:

- C1: 4.1293 eV
- Erlotinib: 6.2646 eV
- Flat: 4.1168 eV
- Slipped: 4.1261 eV
- Edge: 4.1685 eV

Preliminary Mulliken fragment charges:

- Flat: GQD -0.6487 e; Erlotinib +0.6487 e
- Slipped: GQD -0.6351 e; Erlotinib +0.6351 e
- Edge: GQD +0.0063 e; Erlotinib -0.0063 e

These Mulliken values are provisional and are not final charge-transfer claims.

Accepted-geometry contact metrics:

- Flat: heavy minimum 3.2568 Å; principal-plane angle 8.733°;
  129 heavy-atom pairs <= 4.0 Å.
- Slipped: heavy minimum 3.2757 Å; principal-plane angle 7.974°;
  134 heavy-atom pairs <= 4.0 Å.
- Edge: heavy minimum 2.6104 Å; principal-plane angle 32.175°;
  8 heavy-atom pairs <= 4.0 Å.

Edge also contains H75-N81 = 1.5689 Å and O74-N81 = 2.6104 Å.
Hydrogen-bond assignment is withheld pending donor-parent and angular validation.

## Gate decision

PASS.

No new Gaussian electronic-structure calculation is required for the
core Erlotinib descriptor package.

Next controlled stage:

- validate the Edge polar contact;
- establish Critic2 as the real-space analysis tool;
- calculate Hirshfeld/Hirshfeld-I fragment charges;
- generate interfragment NCI/RDG analyses;
- generate HOMO/LUMO spatial surfaces;
- evaluate targeted QTAIM only after the real-space workflow is validated.


## Gate 2 — real-space charge-partition closure

Status: PASS.

Critic2 analytical-wavefunction post-processing was validated on the accepted
Flat M06-2X formatted checkpoint and then applied without methodological change
to Slipped and Edge. All three analyses completed with zero Critic2 warnings,
zero comments, and Hirshfeld-I convergence in 45 iterations.

Accepted fragment charges (GQD / Erlotinib, e):

- Flat:
  - Hirshfeld: +0.047092 / -0.047107
  - Hirshfeld-I: +0.020731 / -0.020746
- Slipped:
  - Hirshfeld: +0.054966 / -0.054821
  - Hirshfeld-I: +0.031690 / -0.031545
- Edge:
  - Hirshfeld: -0.221890 / +0.222348
  - Hirshfeld-I: -0.170826 / +0.171283

Interpretation:

- Flat and Slipped show only small apparent GQD-to-Erlotinib redistribution.
- Edge shows substantially larger apparent Erlotinib-to-GQD redistribution.
- The preliminary Mulliken pattern from Gate 1 is not reproduced and is
  superseded for charge-transfer interpretation.
- Net charge transfer therefore does not explain why Flat and Slipped are the
  preferred adsorption pair.
- The combined energetic, geometric, and charge-partition evidence supports
  testing distributed interfragment pi/dispersion interactions as the principal
  stabilizing feature of Flat and Slipped.

The initial Hirshfeld-I zero-charge TSVs were a parser artifact caused by reading
the Z column instead of N_HI. Raw Critic2 results were valid and were not rerun.
The corrected parser uses table-specific column mappings and verifies
q_HI = Z - N_HI atom by atom.

Next controlled stage:

1. Validate one interfragment NCI/RDG analysis using the accepted Flat
   M06-2X wavefunction.
2. Apply the identical validated NCI/RDG workflow to Slipped and Edge.
3. Compare the spatial extent and sign(lambda2)rho character of the
   interfragment interaction domains.
4. Generate HOMO/LUMO spatial surfaces.
5. Use targeted QTAIM only after NCI/RDG validation.


## Gate 3 — Flat NCI/RDG pilot

Status: PASS.

The Flat interfragment NCI/RDG pilot validated the Critic2 workflow using the
accepted analytical M06-2X wavefunction and explicit 75-atom GQD / 52-atom
Erlotinib fragments.

Locked parameters:

- CUTOFFS 0.2 2.0
- CUTPLOT 0.05 0.5
- RTHRES 2.0 A
- RHOPARAM 0.95
- RHOPARAM2 0.75
- INCREMENTS 0.10 0.10 0.10 A
- NOCHK

Flat pilot QC:

- Critic2: 0 warnings, 0 comments
- grid: 206 x 181 x 101
- .dat rows: 119493
- sign(lambda2)rho: -0.028380452 to +0.02309261
- RDG: 0.012962228 to 1.9999521
- RDG <= 0.5 points: 10831
- negative signed-density low-RDG points: 3280
- positive signed-density low-RDG points: 7551
- density/RDG/promolecular-density cubes: 127 atoms and identical grids
- expected NCI artifacts: PASS

Interpretive constraint:

The NCI grid-point counts are spatial samples, not interaction energies.
Negative sign(lambda2)rho identifies attractive regions, positive values
repulsive/steric regions, and values close to zero weak/dispersive regions.
Comparative mechanistic conclusions require identical Slipped and Edge analyses.

Advancement:

- RELEASE Slipped and Edge NCI/RDG using the locked Flat-pilot parameters.
- HOLD final NCI interpretation until all three poses pass quantitative QC.
- HOLD targeted QTAIM until the three-pose NCI comparison is complete.


## Gate 4 — three-pose NCI/RDG comparison

Status: PASS.

Identical fragment-restricted NCI/RDG settings were applied to Flat, Slipped,
and Edge. All analyses passed quantitative QC.

Grid-normalized low-RDG fractions:

- Flat: 0.2876%
- Slipped: 0.2760%
- Edge: 0.002445%

The Flat and Slipped low-RDG interaction domains are therefore approximately
118x and 113x more spatially extensive than the Edge domain under the same
spacing and thresholds.

The minimum sign(lambda2)rho values are:

- Flat: -0.02838
- Slipped: -0.02893
- Edge: -0.19803

Thus Edge contains a much stronger localized attractive-density feature but a
far smaller overall intermolecular interaction domain.

Accepted interpretation:

- Flat and Slipped: broad, distributed surface interaction consistent with
  extensive pi/dispersion contact.
- Edge: localized strong polar interaction consistent with the O-H...N
  hydrogen-bond candidate, but insufficient spatial contact to compete
  energetically with Flat/Slipped.

NCI point counts are not treated as energies.

Next controlled stages:

1. targeted QTAIM of the Edge O74-H75...N81 region;
2. HOMO/LUMO spatial localization for the accepted complexes;
3. final integrated Erlotinib descriptor-package closure.


## Gate 5 — targeted Edge QTAIM

Status: PASS.

The accepted Edge M06-2X wavefunction contains a `(3,-1)` bond critical point
directly connecting H75 and N81 (CP 275).

Target BCP properties:

- H75-to-BCP distance: 0.4610 A
- N81-to-BCP distance: 1.1080 A
- H75-BCP-N81 angle: 179.79 degrees
- rho_BCP: 0.0740003548 a.u.
- Laplacian: +0.0855291841 a.u.
- ellipticity: 0.0442019362

Accepted interpretation:

- the H75...N81 BCP provides direct topological support for the localized
  O-H...N interaction identified by geometry and NCI/RDG;
- the positive Laplacian and rho<0.1 a.u. are consistent with closed-shell /
  noncovalent QTAIM character;
- no stronger covalency classification is made without the local total energy
  density H(r).

Parser-control note:

The earlier v01-v03 target tables are superseded parser artifacts. Critic2's
native bond-table format separates each endpoint label from its parenthesized
atom index. The corrected parser resolves CP 275 as H75 (75) -- N81 (81)
without rerunning Critic2.

Next controlled stage:

1. generate HOMO and LUMO cube files from the accepted M06-2X formatted
   checkpoints;
2. evaluate orbital localization on GQD versus Erlotinib for Flat, Slipped,
   and Edge, with isolated C1/Erlotinib available as references;
3. integrate geometry, energetics, charge, NCI/RDG, QTAIM, and orbital
   localization into the final Erlotinib descriptor-package conclusion.


## Gate 6A — Flat frontier-orbital cube pilot
Status: PASS (generation and grid QC; localization pending).

Job 356034 generated HOMO 286 and LUMO 287 on matched 99 x 89 x 58 grids, 127 atoms, 511038 samples each. Corrected MO-header parser at e4ed8315ef116df8df577527db434f58ca6053f2 validated the existing cubes. Approximate squared-amplitude integrals: HOMO 1.00022131, LUMO 1.00028826. See Entry 084 and flat_fmo_pilot_qc_v02.tsv.

RELEASE Slipped/Edge production cube generation using unchanged cubegen settings and corrected analyzer. Verify source electron counts, orbital indices, hashes, matching within-pose grids and normalization. Automatic grid dimensions may differ between poses. HOLD fragment localization and final descriptor closure until spatial comparison; grid integrals are QC, not fragment populations.


## Gate 6B — Three-pose frontier-orbital cube generation
Status: PASS. Slipped/Edge job 373879/373880 completed with valid provenance and matching hashes; all six cubes pass QC with normalization within 0.05% of unity. See Entry 085 and erlotinib_fmo_cube_qc_comparison.tsv. Different automatic voxel volumes are expected.

## Gate 6C — Orbital spatial localization
Status: RELEASED, results pending. Integrate squared orbital amplitudes on existing grids using nearest-nucleus GQD/drug spatial domains, with all-atom and heavy-atom partitions for sensitivity. Treat as a geometric localization proxy, not an atomic-orbital population or charge-transfer measure. Compare with matched-isovalue molecular surfaces before interpretation. No new Gaussian runs.


### Gate 6C numerical result — 2026-11-25 (supersedes pending status above)
PASS for geometric spatial localization proxy. SE-ERL-012 / Entry 086. All six orbitals occupy the GQD domain by >98.2% under the all-atom nearest-nucleus partition; heavy-atom partition sensitivity <0.5 percentage points. Drug-domain tails are larger for Flat/Slipped than Edge. Not formal orbital populations or charge transfer; grid convergence not established. Source: calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_localization_accepted_v01.tsv. RELEASE actual matched-isovalue molecular surfaces from existing cubes (VE-005); HOLD final integrated descriptor closure until reviewed.


## Gate 6D — Actual molecular orbital rendering
Core and expanded visualization environment imports accepted (Entries 087–088). RELEASE Flat rendering pilot VIS-ERL-FLAT-FMO-PILOT-001; use accepted cube hashes, both signs at |psi|=0.020 au, complete affine grid transform and shared within-pose camera bounds. Render via validated Agg backend; VTK offscreen capability still untested. Pilot visual review and common cross-pose registration required before production and integrated closure. No SCF or cubegen reruns.


### Gate 6D pilot execution and review — 2026-11-30
Flat rendering job 375880 completed 0:0 and all four signed meshes passed extraction and boundary checks. Preliminary visual review of uploaded derivative passed; original Magnolia PNG SHA256 a54bc1169433ae4365c4b61b977baf880beacd6bc1701497bc1de41337f49f6f differs from uploaded copy SHA256 f436dc3a11a59a0f28c3d0b79ca7458a54dbe0a411c308ef4dd29e04bb9f1918. Preserve original, verify local copy, and distinguish review derivative from archive master. See Entry 089. Comparative renderer requires shared carrier registration and bounds; production release and integrated closure pending. No rerun of Flat cubegen or pilot required.


### Gate 6D comparative release — 2026-11-30
Local original PNG hash reconciliation PASS (Entry 090). RELEASE VIS-ERL-FMO-COMPARISON-001 via scripts/render_erlotinib_fmo_comparison.py and scripts/run_erlotinib_fmo_comparison_magnolia.slurm. Verify all pilot output and cube hashes, reuse Flat meshes/frame, extract Slipped/Edge at +/-0.020 au, align matching 54 basal carbons by rigid proper rotation to Flat, review limit 0.5 A RMSD, use shared bounds and camera. HOLD final scientific visual acceptance and integrated descriptor closure until execution evidence and PNG review. No quantum reruns.


### Gate 6D execution and scientific review — 2026-12-01
PASS: job 380313, all 13 remote output hashes, 12 signed meshes, proper carrier registration (RMSD <0.062 A), common scale and scientific visual review of both uploaded derivatives. See Entry 092. Windows archive verification and final administrative closure remain pending; do not interpret the uploaded PNG hash difference as local corruption. No further orbital calculations or comparative rerender required for scientific review. Publication styling is a separate derivative task.


### Gate 6D closure — 2026-12-01
PASS/CLOSED: remote and Windows manifest plus all 13 comparative artifacts verified, scientific visual review passed (Entries 092–093). Binary Git archival and publication styling separate. DWSI-ERL-001 manuscript draft recorded. Next: audit retained NCI/RDG source files for visualization before releasing renderer. Do not use Gate 4 grid-normalized fractions as spatial extent ratios or extrema as quantitative interaction strength; earlier such wording is superseded pending corrected integrated synthesis. No new quantum runs.


### NCI visualization pilot release — 2026-12-02
Entry 095: Flat sources hash-verified against Entry 079; original VMD settings and 100x density scaling reconciled with Critic2 manual. See docs/nci_visualization_source_audit.md. Flat pilot released; Slipped/Edge and scientific review held. No quantum reruns.



### NCI Flat visualization pilot closure — 2026-12-03
PASS/CLOSED: VIS-ERL-FLAT-NCI-PILOT-001 (job 386513), independent numerical QC, visual review of supplied derivative, and byte-identical original-file archive reconciliation across Magnolia, Woods and Windows (Entry 096). RDG 0.50, physical signed-density range +/-0.025 au; 18990 vertices, 37988 faces, zero sentinel-adjacent faces, proper same-geometry registration; no clipping or boundary crossing. Surface predominantly green, consistent with distributed weak intermolecular interactions; no energy decomposition or grid convergence implied. Publication layout refinements separate. Slipped/Edge original density hashes match audit snapshots; eight other source hashes still require reconciliation. HOLD comparative release until full source integrity is verified. No new quantum calculations.


### NCI comparative visualization release — 2026-12-04
Entry 097: all 15 source hashes reconciled. RELEASE VIS-ERL-NCI-COMPARISON-001 with verified Flat mesh reuse, same-geometry FMO controls, matched RDG 0.50 and signed-density range +/-0.025 au, shared proper carrier frame and cameras; full-range and near-zero RDG scatter plots from original .dat data. Synthetic test and real-data execution pending. No new quantum calculations. HOLD comparative acceptance and integrated descriptor closure until scientific review and archive checks.


### NCI comparative execution hold — 2026-12-04
Entry 098: job 386577 failed at Edge RDG boundary guard after Flat and Slipped extraction; no comparative artifacts written. Accepted original NCI and Flat pilot unaffected. Slipped 8/40674 sentinel-adjacent faces require review. HOLD comparative release/retry pending boundary-component, density and geometry diagnostics from immutable grids; no silent guard bypass. QTAIM CP 275 coordinates located in original output; source hashes and coordinate registration pending. No new quantum runs.


### NCI corner correction and independent QTAIM release — 2026-12-04
Entry 099: Edge boundary feature consists of two remote zero-density nodes isolated under six-neighbor diagnostic. RELEASE version 002 only with exact location/value, 26-neighbor and mesh separation gates; original field unchanged, removed mesh geometry and counts recorded, no retained boundary vertices. Original failed job retained. RELEASE independent coordinate-registered Edge BCP275 figure from original verified CRO; no sampled gradient path claimed. Both runtime/visual acceptance and archive pending. No new quantum runs.


### Entry 100 execution checkpoint — 2026-12-04
NCI comparison 002 job 386679 completed, 11 outputs present, manifest/output hashes reconciled from transcript, exact remote-corner exclusion passed. Independent array QC, four-figure review and archive pending. QTAIM visualization 001 job 386680 failed at header-uniqueness parser; no scientific result invalidated. Release 002 with labeled-table audit and actual-data check-only preflight before submission; preserve original code/log. No new quantum runs.


### Entry 101 — independent NCI QC and QTAIM parser correction
NCI comparison 002 independent saved-array/hash QC PASS; four-figure review and Windows archive pending. QTAIM 002 preflight failed at interrupted 125/127 labeled rows; original extended Cartesian and final nuclear CP tables retain H126/H127. Release version 003 for synthetic and actual-data preflight: require complete extended table and independent 127-nucleus label/coordinate agreement, then original BCP and registration controls. Preserve all earlier failures; no new scientific computation.


### Entry 102 — QTAIM production PASS
VIS-ERL-EDGE-QTAIM-003 job 386683 completed 0:0 in 2 s, node021. Complete 127-atom/nuclear consistency and accepted FMO registration passed; three outputs present with reported checksum reconciliation. Manifest SHA256 30dcafa9c1ba36b01fd2c36ef783dfb2d02512893ce44b8b729f492dfe8eebc4. Independent saved-array QC, cross-visualization coordinate check, actual PNG review and permanent archive pending. NCI comparison 002 numerical QC already passed. No reruns or new quantum calculations; descriptor closure and manuscript promotion remain pending.


### Entry 103 — independent QC and archive closure
NCI comparison 002 and QTAIM 003 numerical and local archive gates CLOSED. QTAIM PNG integrity, saved arrays, BCP coordinates and distances PASS; independent shared Edge coordinate max deviation 4.493810111747989e-07 A, RMSD 2.8817877890596716e-07 A. All 14 artifacts reconciled from Magnolia through Woods and Windows; both permanent archives verified against fixed manifests. Five actual PNG scientific reviews remain pending. No rerun, no publication promotion yet; DWSI and SEP-003 consolidation pending.


### Entry 104 — five-figure research visual acceptance
All five reviewed WebP display derivatives of VIS-ERL-NCI-COMPARISON-002 and VIS-ERL-EDGE-QTAIM-003 pass research-use visual review, subject to near-zero RDG caption clarification. Independent numerical QC and local archive gates already closed in Entry 103. See docs/erlotinib_visual_review.md for precise dispositions, uploaded-derivative checksums, publication corrections and interpretation limits. Publication styling and caption correction must use verified original data/geometry/meshes, not alter the scientific source fields or regenerate quantum calculations. Repository DWSI-009/010/011 supplements updated. SEP-003, live manuscript bank, conformer decision and legacy construction reconciliation pending. No new quantum runs.
