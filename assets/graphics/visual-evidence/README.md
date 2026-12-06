# GQD Visual Evidence Archive — launch collection

Shared handoff between **GQD Workflow & Journal** (scientific authority) and **Create Creative Workspace** (visual design). Initiated 2026-11-25. The archive is a source-controlled reference, not an automatic chat-to-chat sync.

## Asset register

| ID | Asset | Class / status | Source and intended use |
|---|---|---|---|
| VE-001 | [Orbital normalization chart](erlotinib_fmo_normalization.svg) | Data-derived QC figure; design draft | [Six-orbital QC TSV](../../../calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_cube_qc_comparison.tsv); Entry 085; slides 40–46 / validation appendix |
| VE-002 | [Geometric orbital partition](orbital_partition_concept.svg) | Concept schematic; design draft | Gate 6C; method explanation only; no computed orbital surface |
| VE-003 | [Formula and terminology library](formula_library.md) | Teaching/method reference | Methods and oral defense; check final notation against methods chapter |
| VE-004 | [Erlotinib data and figure roadmap](erlotinib_figure_roadmap.md) | Evidence-linked design queue | Energetics, contacts, charge, NCI/RDG, QTAIM, orbital QC and future spatial surfaces |
| VE-005 | Actual three-pose HOMO/LUMO surfaces | Flat pilot executed; preliminary visual review passed; archive identity and comparative rendering pending | Six accepted cubes on Magnolia; matched absolute isovalue, sign colors, camera and representation; no fabricated surfaces |
| VE-006 | Actual NCI scatter and isosurfaces | Pending source-derived rendering | Critic2 .dat and cubes; matched RDG isovalue and signed-density scale; no synthetic plot |

| VE-007 | [Frontier orbital spatial distribution](erlotinib_fmo_spatial_distribution.svg) | Data-derived design draft | [Accepted numerical localization table](../../../calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_localization_accepted_v01.tsv); SE-ERL-012 / Entry 086; 0–100% scale |
| VE-008 | [Erlotinib-domain orbital contribution](erlotinib_fmo_drug_region.svg) | Data-derived design draft | Same source; expanded 0–2% scale; geometric fraction, not charge transfer |

## Handoff rules

- Scientific claims are controlled by the lab journal, scientific evidence register and acceptance gates, not presentation styling.
- Retain exact source path, commit or analysis ID, caption, units, version, status and limitation for each asset.
- Concept illustrations must carry a visible conceptual label. Data-derived charts are not automatically committee-ready.
- Use SVG masters for editing and export PNG/PDF or slide-ready variants in Creative Workspace. Never substitute generated artwork for computed molecular geometry.
- Use graphite, charcoal, silver, cool gray and coral-peach; Georgia working typography. Scientific color conventions can override branding where necessary.
- Keep large wavefunction/cube artifacts in the scientific archive; use small derived figures and source hashes in Git.
- On each major scientific closure, add or update the corresponding visual-evidence record, then share this index in Creative Workspace. Creative edits must not overwrite raw data or alter scientific conclusions.
- Previous inline conversation graphics cannot be imported byte-for-byte here. VE-001 and VE-002 are recreated editable SVG masters based on the preceding chat; older figures are a backfill queue, not a claim of complete archival.

## Creative Workspace entry point

Read this index and [the cross-workspace handoff](../../../docs/design/visual_evidence_handoff.md). Start with VE-001 and VE-002, then develop the roadmap with source-linked figures. Gate 6C numerical localization is accepted (Entry 086); actual surfaces VE-005 and final integrated review remain pending.

### VE-005 pilot review

Entry 089 records Flat pilot VIS-ERL-FLAT-FMO-PILOT-001 (job 375880). Original PNG and meshes remain on Magnolia; uploaded review copy differs in hash from original. No PNG master committed yet. Keep original and design derivatives separate. The visual preview is consistent with the numerical localization result; refine spacing, molecule size, depth/occlusion and fragment labels for the comparative figure. Slipped/Edge surfaces and shared alignment remain pending.

### VE-005 archive reconciliation and comparative release

Entry 090: original Flat PNG confirmed byte-identical in Magnolia, Windows Downloads and local C:\GQD scientific archive (SHA256 a54bc1169433ae4365c4b61b977baf880beacd6bc1701497bc1de41337f49f6f). Review derivative remains separate. Original binary not yet tracked on GitHub. Comparative analysis VIS-ERL-FMO-COMPARISON-001 released: two six-panel PNGs with shared carrier registration and absolute isovalues; execution and final visual review pending.


### VE-005 comparative figure review — 2026-12-01
VIS-ERL-FMO-COMPARISON-001 (Entry 092) scientific visual review PASS. Original source directory: `calculations/phase1_dft/descriptors/orbitals/visualizations/VIS-ERL-FMO-COMPARISON-001` on Magnolia. Two six-panel masters: `erlotinib_fmo_face_on.png` and `erlotinib_fmo_side_oblique.png`; manifest hash e552d3a92ffd5a784813c48aee92c500cf2ab82a9949dc689616dd36949a8b95. All remote artifact hashes verified by user transcript; local Windows archive verification pending. Uploaded review derivatives not byte-identical; no binary tracked in GitHub yet. Scientific use: carrier-centered frontier orbitals, matched frame/scale, +/-0.020 au, not proof of zero drug amplitude or charge transfer. Publication refinements: enlarge panels while preserving common scale, reduce whitespace, distinguish drug/carrier, improve depth cues and label spacing. Preserve original master and version derivatives.


### VE-005 archive closure — 2026-12-01
Windows and Magnolia source masters and all 13 comparative outputs verified against identical manifest (Entry 093). Scientific review and archive reconciliation CLOSED. GitHub records provenance only; original binaries remain on Magnolia and Windows. Manuscript methods/results and captions: [DWSI-ERL-001](../../../docs/dissertation_writing/DWSI-ERL-001_frontier_orbitals.md). Publication styling pending.


### VE-006 NCI visualization pilot release
Entry 095: Flat verified sources; RDG 0.50, physical signed-density color range +/-0.025 au, FMO reference frame. VIS-ERL-FLAT-NCI-PILOT-001 pending execution and review; not an accepted image. See docs/nci_visualization_source_audit.md.



### VE-006 Flat NCI pilot closure — 2026-12-03
Entry 096: VIS-ERL-FLAT-NCI-PILOT-001 (job 386513) scientific visual review and independent numerical QC PASS. Original PNG SHA256 b6b472f1af334361fffd44687844497d7f77a990c935073a40774fce4b97691a; manifest d6738df5e71e510422b556c194f8155f089cc763e1273d983dddc289e7711f05. Original PNG, mesh, geometry and manifest verified across Magnolia, Woods, Downloads and permanent Windows archive. Original binaries not committed; supplied WebP is review derivative. RDG 0.50, signed-density bounds +/-0.025 au, predominantly green intermolecular surface consistent with distributed weak contact. Fix overlapping colorbar label/footer, reduce whitespace, identify fragments and improve depth ordering in comparative layout without altering accepted source data. Comparative release held pending Slipped/Edge checksum reconciliation. See DWSI-009 for draft methods/results/caption.


### VE-006 comparative NCI release — 2026-12-04
Entry 097: all source hashes reconciled. VIS-ERL-NCI-COMPARISON-001 released for validation/execution, with two three-pose molecular views and two comparative RDG scatter plots; Flat mesh reused, new Slipped/Edge meshes from existing fields, shared geometry frame/scale and signed-density color scale. Pending actual outputs, QC and visual review; no final figures accepted yet.


### VE-006 comparative execution hold — 2026-12-04
Entry 098: job 386577 stopped at Edge RDG boundary validation, before writing comparative outputs. Flat pilot remains accepted; no comparative figure promoted. Investigate boundary components and masking before corrected release. Targeted QTAIM original CP 275 coordinates located, but source hash and coordinate mapping must be verified before a molecular BCP figure; no sampled gradient path established by current inventory.


### VE-006 corrected NCI and targeted QTAIM release — 2026-12-04
Entry 099: VIS-ERL-NCI-COMPARISON-002 uses original field and excludes only the verified remote zero-density corner mesh under strict runtime checks, records excluded geometry, preserves 001 failure and Flat pilot. Independent VIS-ERL-EDGE-QTAIM-001 uses verified Cartesian BCP275 coordinates and all-atom registration; connectors are not gradient paths. Both await execution and review; no new comparative figures accepted.


### VE-006 Entry 100 — NCI execution PASS, QTAIM recovery pending
VIS-ERL-NCI-COMPARISON-002 job 386679 completed; four original PNGs and six NPZs plus manifest on Magnolia; manifest SHA256 d2cee9d7ac6fc24ddb3279d57a52d0d7493ad1012b963e908b06f48ea497d581. No independent array/visual review or Windows archive yet. QTAIM 001 failed before output at atom table parser; independent 002 released for actual-data check-only preflight. No new accepted visuals beyond Flat pilot.


### VE-006 Entry 101 — NCI QC and QTAIM preflight recovery
NCI comparison 002 independent array and hash QC PASS; original PNG review and permanent archive pending. QTAIM 002 preflight failed (no Slurm submission), due to interleaved command echoes/control sequences and strict contiguous row parser. Version 003 uses extended Cartesian table plus final nuclear CP crosscheck, pending synthetic and actual-data preflight. No QTAIM figure accepted yet.


### VE-006 Entry 102 — targeted QTAIM production PASS
VIS-ERL-EDGE-QTAIM-003 job 386683 completed; original PNG, registered NPZ and manifest on Magnolia. Manifest SHA256 30dcafa9c1ba36b01fd2c36ef783dfb2d02512893ce44b8b729f492dfe8eebc4. BCP275 actual Cartesian coordinates preserved by proper rigid transform; dashed lines denote endpoint connectivity only, not sampled paths. Independent array QC and figure review pending. NCI comparison 002 (job 386679) independent QC passed previously; both packages await permanent archive and five-figure review. No comparative publication figure acceptance yet.


### VE-006 Entry 103 — numerical and local archive gates CLOSED
VIS-ERL-NCI-COMPARISON-002 (386679, 11 files) and VIS-ERL-EDGE-QTAIM-003 (386683, 3 files) independent numerical QC PASS, cross-registered Edge geometry max difference 4.493810111747989e-07 A. All 14 files match reported staging/download digests and verified permanent Windows archive manifests. Archive root C:\\GQD\\03_ERLOTINIB_Adsorption\\Visualizations; respective NCI_RDG and QTAIM subdirectories named by analysis ID. Actual five PNG scientific visual review pending; no publication-ready claim or binary GitHub upload. No rerender required on current evidence.


### VE-006 Entry 104 — research visual acceptance CLOSED; publication styling open
All five uploaded display derivatives reviewed: both NCI molecular views, both RDG scatter views and targeted Edge QTAIM BCP275. Research PASS (near-zero footer qualified); not final publication-ready. Original PNG archive verified in Entry 103, uploaded WebP derivatives are separately identified in docs/erlotinib_visual_review.md. Preserve original files; generate any presentation derivatives from verified sources with independent version/provenance. Title/legend collision, zoom caption, BCP annotation and whitespace corrections tracked in review. No production rerun needed for these changes.


### Entry 105 — permanent figure identifiers
[DFR](../../../docs/dissertation_figure_registry.md) maps eight IDs, source PNG hashes, jobs and DWSI associations. [Live DWSI registry](https://docs.google.com/document/d/1XsEIYFHZVvdx-ytNYytSHleddw7sXqe0s6SPtde385s/edit#heading=h.2fo5nacccudm) contains six review images and two FMO pending-image locators. Original files immutable; version publication derivatives separately. Figure layout and noncritical backfill do not block research production.
