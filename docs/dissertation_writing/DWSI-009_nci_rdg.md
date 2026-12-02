# DWSI-009 — NCI/RDG interaction analysis

Version 1.0 — 2026-12-02. Working manuscript draft transcribed from the verified DWSI backfill. Final chapter placement and AMS bibliography reconciliation pending. 

Suggested placement: Ch. II: noncovalent interaction theory; Ch. III: Critic2 settings; Ch. IV: accepted numerical results; visualization pending.

## Methods / theoretical rationale

The reduced density gradient is s = |∇ρ|/[2(3π²)^(1/3)ρ^(4/3)]. NCI analysis combines s and sign(λ₂)ρ to characterize low-gradient density regions (Johnson et al., 2010). Critic2 was used with explicit GQD/drug fragments, common 0.10 Å increments, CUTOFFS 0.2 2.0, CUTPLOT 0.05 0.5, RTHRES 2.0 Å, RHOPARAM 0.95 and RHOPARAM2 0.75. Visualization must use a verified signed-density field and common scale.

## Results and discussion

The accepted NCI tables contained 10,831, 11,397 and 200 samples with RDG ≤ 0.5 for Flat, Slipped and Edge, respectively. Minimum signed-density values over the reported tables were −0.028380452, −0.028928209 and −0.198028400 a.u. These are sample statistics from distinct grid boxes, not interaction energy, calibrated strength, or demonstrated surface/volume ratios. The geometric evidence suggests distributed basal-surface versus localized Edge contact; the precise spatial assignment of extrema awaits visualization/source inspection.

Caption draft (not yet a completed figure): Common-scale RDG isosurfaces colored by sign(λ₂)ρ; exact contour and color bounds to be confirmed from retained source scripts. Earlier normalized extent ratios and sevenfold strength interpretation are explicitly superseded.

Evidence and citation control: Entries 079–080, 093; SE-ERL-010. Literature: https://doi.org/10.1021/ja100936w ; https://www.sciencedirect.com/science/article/pii/S0010465513003718
