# Erlotinib five-figure visual review — Entry 104

Date: 2026-12-04. Disposition: research-use PASS, publication layout/caption revisions required.

## Evidence identity and boundaries

Accepted originals: VIS-ERL-NCI-COMPARISON-002 (386679), VIS-ERL-EDGE-QTAIM-003 (386683). Original PNGs, numerical arrays and manifests verified by user terminal evidence at Entry 103 (all 14 artifacts). Reviewed files arrived as RGB WebP display derivatives, not byte-identical archive PNGs. Recorded derivative SHA256 values identify the inspected files only; they are not replacements for original PNG hashes.

| Reviewed derivative | Dimensions | Bytes | SHA256 |
|---|---:|---:|---|
| erlotinib_nci_face_on.webp | 2048x819 | 69958 | 2f592506909268f919078820f7fb5838e0af6168d88ec0882dae467e3403705b |
| erlotinib_nci_side_oblique.webp | 2048x819 | 58124 | 921077f780b98486bba44dfb35d34bdd9722649e6dc1e63d4f604e84e3688101 |
| erlotinib_rdg_full.webp | 2048x740 | 85094 | 3b50fb22016981309575fe0a3bc89152c497e1381c546ef7327ed706c8a8fdf8 |
| erlotinib_rdg_near_zero.webp | 2048x740 | 178354 | 23c5a3b0ff64a84b55dd0fffa343f4437c8f41e27ec6445110047b12e9bf14ea |
| edge_qtaim_bcp275.webp | 2048x945 | 76786 | 30d3ea32622eae98435c5491a61e601ba3c22e2de9ebb15cbcf34770dcdebec6 |

## Figure-specific dispositions

| Figure | Research review | Publication correction |
|---|---|---|
| NCI face-on | PASS: distributed predominantly green basal surfaces Flat/Slipped; small localized Edge patches; common signed-density scale and contour documented. | Main title overlaps Slipped heading; colorbar label collides with bond legend; increase molecular occupancy without compromising common scale, add fragment/panel labels and proper math. |
| NCI side-oblique | PASS: surfaces visibly between drug and basal plane for Flat/Slipped, no comparable sheet in Edge. | Same label/legend collision; reduce whitespace, review depth ordering/translucency and add labels. |
| RDG full | PASS: common axes; Edge negative excursion retained; original sample counts consistent with Entry 080. | Refine math typesetting and panel labels; retain full range as companion to zoom. |
| RDG near-zero | PASS with explicit caption qualification: original data retained, visible window excludes 14/47/1687 points. | Replace footer 'All original .dat samples plotted' with 'Original data retained; common signed-density window ±0.025 a.u.; outside-window counts reported; dashed line s = 0.50.' |
| QTAIM BCP275 | PASS: marker at target contact; local projected coordinates and distance/scalar labels consistent with accepted manifest; connectivity disclaimer correct. | Reposition BCP label away from atoms, add leader and panel labels, enlarge molecular overview, improve whitespace and units/math. |

## Scientific limits and publication policy

The NCI and QTAIM wavefunction method is confirmed in Entries 079–082: M06-2X/6-311+G(d,p), SMD-water density on accepted B3LYP optimized geometries. Three-pose .dat row counts match the original QC records. No new quantitative physical area/volume or energy interpretation is authorized. Preserve Edge two-face remote corner exclusion and Slipped eight sentinel-adjacent face disclosure. Do not identify Edge negative .dat extremum with BCP275 without explicit spatial evidence. QTAIM coordinates are actual reported values; dashed lines are straight endpoint connectors rather than sampled gradient paths. No complete topology, grid convergence, global minimum or biological efficacy claim.

All layout work must preserve accepted original PNGs and underlying sources. Create separately versioned presentation derivatives from archived geometry/mesh/.dat sources, with input/output hashes and review; no quantum rerun required. Do not use generative image editing for molecular/plot evidence. DWSI-009/010/011 repository supplements provide updated captions and discussion. Final publication acceptance and live manuscript integration pending.
