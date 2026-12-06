# Erlotinib bounded conformer sensitivity validation — v1.0

Researcher-approved workstream, 2026-12-06 (Entry 114). Supplements, not supersedes, accepted Erlotinib monomer and three-pose evidence. No conformer quantum inputs or submissions released here.

## Candidate stage
- Neutral singlet C22H23N3O4, 52 atoms. Accepted B3LYP-ERLOTINIB-001 immutable reference. Verify exact accepted XYZ and raw/prepared chemical structure connectivity, bond orders, protonation, stereochemistry and explicit atom mapping. Stop on ambiguity. Record source hashes and RDKit version.
- ETKDGv3 up to 50 requested embeddings, seed 20261206, one thread, no embedding pruning. Record actual success count and failures. MMFF94 minimize each (up to 1000 iterations); require finite energy and convergence, report failures. Rank is selection heuristic only, never adsorption energy. Include accepted reference for structural comparison and optional MMFF screening without replacing it.
- Deduplicate using symmetry-aware aligned heavy-atom RMSD (proposed 0.50 A) and mapped flexible torsions (proposed 30 degree periodic difference), inspecting symmetry-equivalent rotamers. Select at most three distinct non-reference representatives in MMFF94 rank order with explicit diversity/selection report. No forced three. Review implementation and threshold sensitivity before release.
- Retain seeds, mapping, candidate inventory, convergence, energies, RMSD/torsions, selected XYZs and hashes in versioned package. Independent graph/identity and visual review before DFT.

## DFT and disposition
- At most three alternative isolated opt/freq jobs, distinct B3LYP-ERLOTINIB-CONF-ALT-001 through 003 IDs, same B3LYP-D3(BJ)/6-31G(d,p), SMD water, neutral singlet. Verify thermochemistry temperature/pressure and units against accepted reference. Require normal termination, converged optimization, 150 finite positive frequencies, independent identity/connectivity, deduplication, archive and provenance gates.
- A distinct accepted alternative with relative Gibbs <= +3 kcal/mol versus reference (including lower energies) triggers review for bounded adsorption sensitivity or baseline reconciliation, not automatic expansion/replacement. If none qualifies, report bounded negative result only, not exhaustive coverage. Failed/unresolved candidates are not negative evidence. Isolated conformer energies neither prove nor exclude competitive adsorbed basins.
- No wholesale repeat or scope change. Expansion requires separate decision. Preparation may proceed alongside Gefitinib; resource releases separate. Do not synchronize production working tree or modify running inputs/wrapper while jobs are active; use a separately pinned worktree or defer deployment until terminal accounting.
