# DWSI-009 — NCI/RDG interaction analysis

Version 1.0 — 2026-12-02. Working manuscript draft transcribed from the verified DWSI backfill. Final chapter placement and AMS bibliography reconciliation pending. 

Suggested placement: Ch. II: noncovalent interaction theory; Ch. III: Critic2 settings; Ch. IV: accepted numerical results; visualization pending.

## Methods / theoretical rationale

The reduced density gradient is s = |∇ρ|/[2(3π²)^(1/3)ρ^(4/3)]. NCI analysis combines s and sign(λ₂)ρ to characterize low-gradient density regions (Johnson et al., 2010). Critic2 was used with explicit GQD/drug fragments, common 0.10 Å increments, CUTOFFS 0.2 2.0, CUTPLOT 0.05 0.5, RTHRES 2.0 Å, RHOPARAM 0.95 and RHOPARAM2 0.75. Visualization must use a verified signed-density field and common scale.

## Results and discussion

The accepted NCI tables contained 10,831, 11,397 and 200 samples with RDG ≤ 0.5 for Flat, Slipped and Edge, respectively. Minimum signed-density values over the reported tables were −0.028380452, −0.028928209 and −0.198028400 a.u. These are sample statistics from distinct grid boxes, not interaction energy, calibrated strength, or demonstrated surface/volume ratios. The geometric evidence suggests distributed basal-surface versus localized Edge contact; the precise spatial assignment of extrema awaits visualization/source inspection.

Caption draft (not yet a completed figure): Common-scale RDG isosurfaces colored by sign(λ₂)ρ; exact contour and color bounds to be confirmed from retained source scripts. Earlier normalized extent ratios and sevenfold strength interpretation are explicitly superseded.

Evidence and citation control: Entries 079–080, 093; SE-ERL-010. Literature: https://doi.org/10.1021/ja100936w ; https://www.sciencedirect.com/science/article/pii/S0010465513003718



## Version 1.1 supplement — 2026-12-03 (Entry 096)
The following supersedes the pending Flat visualization and unspecified-contour wording above; three-pose visualization remains pending. Provisional chapter placement and final AMS numbering remain under manuscript/reference control.

### Methods — noncovalent interaction surface visualization
The fragment-restricted Critic2 RDG field defined the isosurface at s = 0.50. The corresponding signed-density field (100 times sign(λ₂)ρ in the stored density cube) was divided by 100 before interpolation and color mapping. A common blue–green–red scale from −0.025 to +0.025 a.u. and orthographic projection were used. The accepted Flat FMO coordinate frame was reproduced by a proper rigid registration. The original masked RDG field was retained; boundary and masking-sentinel adjacency diagnostics were reported. These settings are consistent with the original Critic2-generated visualization instructions; see https://aoterodelaroza.github.io/critic2/manual/nciplot/ and the foundational NCI reference https://doi.org/10.1021/ja100936w.

### Results — Flat Erlotinib–COOH-GQD
The near face-on and side-oblique views display a predominantly green intermolecular region distributed between the adsorbed drug and the GQD basal framework. The extracted surface consists of 18,990 vertices and 37,988 triangular faces; interpolated signed-density values range from −0.008727 to +0.008660 a.u. No faces were flagged by the implemented masking-sentinel adjacency diagnostic. Together with the accepted favorable electronic binding energies, near-parallel geometry, extensive interfragment contacts and small Hirshfeld-I fragment charge redistribution, the observation is consistent with distributed weak noncovalent surface interactions. NCI does not independently quantify dispersion contributions, adsorption energy or interaction strength. Comparative interpretation awaits Slipped/Edge visualization.

### Figure caption — accepted Flat pilot, publication layout pending
Figure X. Fragment-restricted NCI isosurfaces for the Flat Erlotinib–COOH-GQD complex from the accepted M06-2X/6-311+G(d,p), SMD-water electron density at the B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimized geometry. Near face-on and side-oblique views show s = 0.50 colored by sign(λ₂)ρ over −0.025 to +0.025 a.u. Colors characterize local electron-density behavior, not interaction energies. Source: VIS-ERL-FLAT-NCI-PILOT-001, job 386513, Entry 096. Original image and manifest hashes are recorded in the journal; the figure needs publication layout refinement. No grid-convergence claim is made.
