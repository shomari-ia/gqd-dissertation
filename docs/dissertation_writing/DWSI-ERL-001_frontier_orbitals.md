# DWSI-ERL-001 — Frontier molecular orbital spatial distribution

Version 1.0, 2026-12-01. Working manuscript draft; final chapter numbering and reference numbers pending manuscript/Zotero reconciliation.

## Evidence and placement
SE-ERL-012; Entries 085–086, 089–093; VIS-ERL-FMO-PILOT-001 and VIS-ERL-FMO-COMPARISON-001; Slurm 380313. Accepted localization source: `calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_localization_accepted_v01.tsv`. Renderer: `scripts/render_erlotinib_fmo_comparison.py`. Suggested Methods subsection: Electronic structure descriptors / Frontier molecular orbitals and spatial integration. Suggested Results and Discussion subsection: Phase I — Erlotinib adsorption / Frontier molecular orbital spatial distribution. Appendix: orbital grid QC, alignment and provenance. Section numbers are provisional.

## Methods — manuscript draft

Frontier molecular orbitals were evaluated from M06-2X/6-311+G(d,p) single-point wavefunctions with SMD aqueous solvation on the accepted B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimized adsorption geometries. The M06-2X functional and SMD continuum model are described by Zhao and Truhlar (2008) and Marenich et al. (2009), respectively. The HOMO (286) and LUMO (287) were sampled on Gaussian cube grids. A geometric spatial partition assigned grid points to the carrier or drug according to the nearest nucleus, and squared orbital amplitudes were integrated within each domain and normalized to the total sampled integral. Sensitivity to the partition was assessed by repeating the procedure with heavy atoms only.

For visualization, the Slipped and Edge complexes were registered to the Flat carrier reference frame by proper rigid least-squares alignment of 54 corresponding basal carbon atoms, consistent with the rotation method of Kabsch (1976). Signed orbital-amplitude isosurfaces were rendered at +0.020 and -0.020 a.u. with a common orthographic camera and molecular scale. This transformation preserves intramolecular geometry; the sign of an orbital amplitude is not an electrical charge.

## Results and discussion — manuscript draft

The sampled squared-amplitude integrals were within 0.05% of unity for all six frontier orbitals. The all-atom geometric partition assigned 98.21% and 98.27% of the Flat HOMO and LUMO, respectively, to the COOH-GQD spatial domain. Corresponding values were 98.55% and 98.48% for Slipped and 99.9994% and 99.9590% for Edge. The largest difference between the all-atom and heavy-atom partitions was 0.49 percentage points. Thus carrier-dominated frontier orbital localization was observed across the three sampled geometries and was insensitive to this particular partition change.

The common-scale molecular representations corroborated this finding: visible signed orbital lobes were concentrated on the carrier, while Flat and Slipped exhibited larger drug-domain squared-amplitude fractions than Edge. The latter comparison concerns spatial localization of the frontier orbital pair, not net fragment charge redistribution, electronic coupling, or adsorption energy decomposition. A small drug-domain contribution is not excluded by the absence of a visible isosurface at the chosen threshold. Grid convergence beyond the reported normalization and partition sensitivity was not established. The results apply to these accepted static adsorption minima and do not demonstrate drug release, biological efficacy or transport.

## Captions (figure numbers TBD)

**Face-on:** Comparative HOMO (286, top) and LUMO (287, bottom) isosurfaces of Flat, Slipped and Edge Erlotinib–COOH-GQD adsorption complexes. M06-2X/6-311+G(d,p), SMD water, on accepted B3LYP-D3(BJ) geometries. Carrier-registered orthographic near-face-on views use a common scale and signed orbital amplitudes of ±0.020 a.u. Orange and blue denote positive and negative orbital phase, respectively; overall orbital sign is arbitrary. Source: VIS-ERL-FMO-COMPARISON-001/erlotinib_fmo_face_on.png.

**Side-oblique:** Side-oblique views of the same six frontier orbitals, using the same registration, scale and signed isovalues. These views distinguish the surface-associated Flat/Slipped configurations from the edge-associated configuration. Source: VIS-ERL-FMO-COMPARISON-001/erlotinib_fmo_side_oblique.png.

## Equation and defense notes

P_F = 100 * sum_{g in F} |psi_g|^2 DeltaV_g / sum_g |psi_g|^2 DeltaV_g, where F is the geometric fragment domain, g is a sampled grid point, psi_g is the orbital amplitude and DeltaV_g is voxel volume. This is a spatial proxy, not a formal AO population. The normalization check does not by itself demonstrate grid convergence.

Why use common alignment? To compare pose-dependent distributions without changing internal geometry or scale. Why do FMO and charge-partition results need separate interpretation? Frontier orbitals are two one-electron functions; net fragment charge reflects the partition of total electron density. Neither independently decomposes binding energy.

## Literature support (verified bibliographic metadata; final AMS numbering pending)

- Y. Zhao and D. G. Truhlar, The M06 suite of density functionals for main group thermochemistry, thermochemical kinetics, noncovalent interactions, excited states, and transition elements: two new functionals and systematic testing of four M06-class functionals and 12 other functionals, Theor. Chem. Acc. 120 (2008), 215–241. https://doi.org/10.1007/s00214-007-0310-x — supports functional definition, not this system's results.
- A. V. Marenich, C. J. Cramer, and D. G. Truhlar, Universal solvation model based on solute electron density and on a continuum model of the solvent defined by the bulk dielectric constant and atomic surface tensions, J. Phys. Chem. B 113 (2009), 6378–6396. https://doi.org/10.1021/jp810292n — supports continuum solvation method.
- W. Kabsch, A solution for the best rotation to relate two sets of vectors, Acta Crystallogr. A 32 (1976), 922–923. https://doi.org/10.1107/S0567739476001873 — supports least-squares rotation methodology.

Bibliographic metadata and method relevance checked against indexed publisher/abstract records; no claim of full-text literature review. Gaussian 16, cube utilities, basis set, marching-cubes implementation and other software citations to be reconciled with the full methods bibliography; nearest-nucleus proxy is project-defined and not represented as a published population scheme.
