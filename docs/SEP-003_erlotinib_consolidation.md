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


## Entry 113 — core archive index reconciliation and proposed advancement decision
Index-only reconciliation: 13 accepted core quantum run IDs (B3LYP carrier/drug, three adsorption minima, three gas-phase BSSE and five M06-2X) all have at least one indexed log and checkpoint; ledger output digest matches an indexed log for each. 34 indexed artifacts total 4166403508 bytes. Physical presence/byte integrity and Drive package population are not newly verified by this check. Prior accepted descriptor/visual evidence remains unchanged. Legacy construction lineage closed Entry 106; generalized construction/independent QC and all three Gefitinib input gates closed Entries 109–113.

**Proposed, not adopted:** retain the accepted Erlotinib sampled-pose conclusions without a global-minimum claim. Conduct bounded isolated-drug conformer sensitivity validation separately: preserve accepted neutral reference, generate up to 50 deterministic ETKDG candidates, MMFF94 screening only, deduplicate using symmetry-aware heavy-atom RMSD and flexible torsion inspection, take no more than three distinct alternative representatives to the established B3LYP-D3(BJ)/6-31G(d,p)/SMD opt/freq level. Proposed competitive threshold 3 kcal/mol in same-method relative Gibbs versus reference, requiring zero imaginary modes and verified graph/identity. If distinct competitive alternatives survive, reassess whether a bounded adsorption sensitivity test is warranted; monomer energy alone neither proves nor excludes competitive adsorbed basins. No automatic replacement of accepted monomer or complex results; no exhaustive sampling claim. Details require separate protocol and release. Allow Gefitinib independent production once the researcher approves explicit sequencing exception for remaining SEP-003 archive and conformer work in parallel; do not call SEP-003 formally closed, change drug order, or waive any scientific acceptance gate. Until approval, submission HOLD. No calculations released by this note.


## Entry 114 — approved parallel sequencing
Researcher adopted Entry 113 proposed parallel advancement. Gefitinib production released independently while physical archive reconciliation and bounded conformer validation remain open. Protocol docs/erlotinib_conformer_validation_v01.md; no new conformer inputs/jobs yet. Retain accepted sampled-pose conclusions; SEP-003 not formally closed.


## Entry 116 — physical core quantum archive gate CLOSED
User-executed Magnolia size/SHA256 audit: all 34 indexed artifacts for 13 accepted core runs match archive_manifest.tsv, 4166403508 bytes; 14 logs, 14 binary checkpoints and six formatted checkpoints. 34 passed, zero failed. No regeneration or retransmission required for this gate. This does not establish new Drive mirror verification or complete SEP-003 package closure. Remaining bounded conformer validation, Drive evidence population and final integrated report/release remain open under amendment A01.


## Entry 123 — bounded conformer screening and visual gate closed
Independent screening audit PASS, 50/50 candidates and 49 representatives, same selected 046/040/038 across all tested thresholds; candidate 029 duplicates 031. Exact review archive and DWSI FIG-P1-ERL-CONF-001 established. Three alternative isolated DFT inputs prepared (not yet submitted). No accepted results superseded. Alternative quantum validation, integrated interpretation and final Drive/committee package closure pending.


## Entry 124 — bounded quantum validation underway and core evidence transfer index
Three alternative isolated opt/freq jobs 387583/387584/387585 submitted successfully. Reference thermochemistry and terminal candidate scientific QC pending. docs/SEP-003_core_quantum_archive.tsv is an exact 34-row subset (13 core run IDs, 4166403508 bytes) of the canonical archive index, corresponding to previously verified Entry 116 physical evidence. 14 indexed Gaussian logs total 42987805 bytes; original checkpoint archive retained in place. This index is not a new physical verification or Drive package upload. Prioritize core logs and compact supporting records for committee package staging; no automatic bulk checkpoint transfer. SEP-003 final closure remains open.


## Entry 125 — reference thermochemistry verified; core-log staging next
Reference identity/frequency/thermochemistry QC PASS (298.15 K/1 atm, Gibbs -1317.040903 Ha, 150 positive frequencies). Three alternative jobs running. Next stage copies of 14 core Gaussian logs, total 42987805 bytes, from the 34-row verified index into new external staging directory with compact documentation and checksums. Full 4.17 GB archive stays preserved. Staging/Drive transfer not yet executed; alternative quantum acceptance and final integrated SEP-003 release remain open.
