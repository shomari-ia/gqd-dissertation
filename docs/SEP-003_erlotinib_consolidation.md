# SEP-003 — Erlotinib scientific consolidation (working draft)
2026-12-05 | Core sampled-pose evidence accepted; package closure pending. Not a committee submission.

Corrected C1 COOH-GQD (C55H18O2, B3LYP-COOH-GQD-C1-004) and accepted Erlotinib (C22H23N3O4, B3LYP-ERLOTINIB-001); three C77H41N3O6 127-atom complexes. B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimization/frequency; accepted Flat-001, Slipped-001, Edge-003, zero imaginary frequencies. Edge-001/002 retained infrastructure failures.

| Descriptor | Flat | Slipped | Edge |
|---|---:|---:|---:|
| SCF (Ha) | -3575.30485771 | -3575.30729853 | -3575.25578701 |
| Gibbs (Ha) | -3574.426086 | -3574.428296 | -3574.387683 |
| Relative Gibbs to Slipped (kcal/mol) | 1.387 | 0 | 25.485 |
| Raw SMD electronic binding (kcal/mol) | -44.180 | -45.712 | -13.388 |
| Gas BSSE (kcal/mol) | 11.026 | 11.572 | 3.316 |
| SMD+gas-BSSE electronic estimate (kcal/mol) | -33.154 | -34.140 | -10.072 |
| M06-2X/SMD electronic binding (kcal/mol) | -36.029 | -37.074 | -8.335 |
| Heavy-atom pairs within 4 Å | 129 | 134 | 8 |
| Minimum heavy-atom distance (Å) | 3.2568 | 3.2757 | 2.6104 |
| Principal-plane angle (degrees) | 8.733 | 7.974 | 32.175 |
| Hirshfeld-I carrier charge (e) | +0.020731 | +0.031690 | -0.170826 |
| NCI .dat samples | 119493 | 121321 | 11599 |
| RDG <= 0.50 samples | 10831 | 11397 | 200 |
| GQD spatial HOMO/LUMO (%) | 98.2068 / 98.2682 | 98.5496 / 98.4791 | 99.9994 / 99.9590 |

Gas-phase CP is an approximate correction to SMD electronic binding, not solvent-phase CP. M06-2X/6-311+G(d,p), SMD-water frozen-geometry electronic estimates, no M06-2X CP or thermal correction. Relative total-system Gibbs is not binding free energy. Orbital spatial proxy is not AO population. Edge target H75···N81 1.5689 Å, O74–H75···N81 174.869°, BCP275 (3,-1), rho 0.0740003548 au, Laplacian +0.0855291841 au, ellipticity 0.04420193622. Targeted topology, not sampled gradient path/energy/covalency classification.

The sampled basal pair is near-degenerate and consistently favored over Edge, consistent with distributed weak contact and plausible aromatic/dispersion contributions. Slipped nominally lowest among sampled structures. Edge localized polar contact supported by targeted BCP and larger partition-dependent net redistribution. No global-minimum/exhaustive conformer, energy decomposition, NCI physical extent/strength ratio, release or biological claim.

## Evidence links
scientific_evidence_register.tsv SE-ERL-001–012; run_log.tsv and archive_manifest.tsv; Entries 071–104; docs/erlotinib_descriptor_analysis_plan.md; docs/erlotinib_visual_review.md; DWSI-004–011 and DWSI-ERL-001; docs/dissertation_figure_registry.md; [illustrated DWSI](https://docs.google.com/document/d/1XsEIYFHZVvdx-ytNYytSHleddw7sXqe0s6SPtde385s/edit#heading=h.2fo5nacccudm). 

## Remaining closure gates
1. Actual archive inventory/hash and accepted run-ID reconciliation, including shared carrier/isolated baselines; SEP-003 Drive folder listing returned no files 2026-12-05. No complete committee package claimed.
2. Explicit bounded conformer-sampling decision: retain accepted minima; any new sampling must use defined scope/escalation rules and versioned run IDs, not wholesale restart.
3. Read-only legacy stash audit, reconcile construction implementation against accepted B3LYP monomer export/rigid pose/QC rules; preserve original work, no blind apply/pop/drop.
4. Release Gefitinib starting structures from accepted C1 and B3LYP-GEFITINIB-001 only after required construction and advancement gates; distinguish construction from Gaussian submission.
5. Finalize SEP-003 manifest and decision record; communicate to Dissertation Progress. Publication styling and missing FMO embeds nonblocking. No new quantum work or scope change authorized here.


## Entry 106 — legacy construction disposition (2026-12-05)
Legacy stash preserved intact. Manifest source SHA256 traced to Entry 040 superseded B3LYP-COOH-GQD-001 export. Flat/Slipped fail historical heavy clash checks; Edge historical PASS does not release superseded carrier lineage. All three legacy inputs/XYZs barred from production; retain stash, do not apply/pop/drop. Corrected constructor is authoritative regression reference; generalized drug-configurable implementation and independent Gefitinib construction QC pending. Legacy lineage decision closed, not a declaration of completed new constructor or SEP-003 package closure.
