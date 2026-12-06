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


## Entry 116 — source mapping preflight
Canonical raw SDF and prepared MOL each have 52 atoms/54 bonds, identical indexed elements and bond-order records. Accepted XYZ element order matches both; radius-based adjacency yields exactly the same 54 edges (no missing/extra edges; expected bond lengths 1.0105668–1.5299815 A). Identity mapping supported; bond orders must come from sanitized chemical files, not XYZ distances. Preserve symmetry-equivalent atom labeling by canonical order. Source blobs raw a46925eb85ef3dd161a8be18b91ba82aaa6e742c, prepared b78e0d9a779d26c6e6f5f784fa71f93fbacce0c3, reference 7a376d9c51cfd8457abdd938e24eaeefc3d57a2f. Actual local RDKit chemical identity, MMFF94 availability and mapping preflight remain pending; no candidate generation or quantum release.


## Entry 117 — local RDKit source gate PASS
RDKit 2026.09.2, 52 atoms/54 bonds, C22H23N3O4, neutral, canonical SMILES C#Cc1cccc(Nc2ncnc3cc(OCCOC)c(OCCOC)cc23)c1, default rotatable bond count 10. Indexed element and sanitized bond-order checks, raw nonradical check, MMFF parameter availability and ETKDGv3 availability passed on Magnolia. Source/environment gate closed. Reference coordinate transfer and bounded candidate-generation implementation, deduplication and independent candidate review remain pending; no conformer production release yet.


## Entry 121 — bounded candidate screening implementation
scripts/screen_erlotinib_conformers_v01.py implements identity mapping, immutable DFT reference, 50 requested ETKDGv3 embeddings (fixed seed, one thread, no pruning), MMFF94 convergence/finite energy/inferred graph screening. Heavy graph automorphisms, proper rotation RMSD and periodic torsions: duplicate if a single symmetry mapping satisfies both 0.50 A RMSD and 30 degree max torsion difference. Torsions enumerate heavy-neighbor choices around RDKit rotatable-bond SMARTS; report sensitivity at 0.35 A/20 degrees and 0.75 A/45 degrees. Rank by MMFF94 energy only as heuristic; max three distinct representatives excluding reference-equivalent candidates. All actual screened candidates and failure statuses retained; actual runtime and candidate review pending. Package outside production checkout, no DFT jobs or source modifications. These thresholds/greedy selection are bounded operational choices, not proof of exhaustive sampling.


## Entry 122 — actual bounded screening results
50 requested/50 embedded/50 eligible; one heavy symmetry map, 14 torsions; 49 representatives and selected 46,40,38 at all three threshold combinations. MMFF94 energies 52.9345819675/53.9192341549/56.2167987735 kcal/mol; reference RMSD 2.2957021475/2.2544791747/1.9989268563 A; max torsion differences 121.2236377733/133.7099375636/161.8281767215 deg. Full package /ddnlus/r2751/gqd-validation/ERL-CONFORMER-SCREEN-001; manifest SHA256 651ba3e9c28a5f7c3df6fd4bf91db5299b8a18a4df1e29f7db7ff01cdee84e7b. Independent auditor added, runtime pending; compares saved SDFs with RDKit alignment/dihedrals, exact XYZs, full selection and compact candidate package. High diversity count warrants review. No proof of distinct DFT basins or exhaustive sampling. No DFT release until audit/visual gate.
