# NCI visualization source audit — 2026-12-02

User-provided terminal evidence: all 15 sources inventoried. Flat five hashes match Entry 079 exactly. Slipped and Edge current hashes are recorded below as audit snapshots, pending comparison to original run checksum records. Headers show matched dimensions, origin (15.117809 bohr each axis), positive 127 atoms and 0.188973 bohr increments. Full coordinate and field validation is deferred to the renderer.

| Pose | Dimensions | Points |
|---|---|---:|
| Flat | 206 x 181 x 101 | 3765886 |
| Slipped | 224 x 179 x 103 | 4129888 |
| Edge | 297 x 170 x 162 | 8179380 |

All three VMD scripts load dens cube as volume 0, grad cube as volume 1; RDG contour 0.50, range -2.50 to 2.50, BGR, orthographic. Critic2 manual https://aoterodelaroza.github.io/critic2/manual/nciplot/ confirms dens cube is 100*sign(lambda2)*rho. Physical scale +/-0.025 au. Use original masked grad field, not promolecular density; report sentinel-adjacent faces and avoid equating area or extrema to energy. The VMD scripts also refer to *_cell.xyz files; not needed by Python renderer, which validates cube atoms against accepted FMO reference.

| Pose | File suffix | SHA256 |
|---|---|---|
| Flat | .dat | 2752a732c7048a7081575b49b86d540986f5711a441f8a9a2b2b19d8dca955a3 |
| Flat | -dens.cube | fb16fedf9bdcb6f5e20a7d886397c6faed637fea713ddc670db10c574af6678b |
| Flat | -grad.cube | c757906430ef6145ecf05885880509bd39c837c4d14904b62c128d164adad045 |
| Flat | -pdens.cube | 6103ccc83307f35a788087cd82093b51ff74a3f6aabe9fafb1f446eda6c3428c |
| Flat | .vmd | 98a287b37df4aa4a88041bafcdf3a80bf40f3744699074fcae2ccf475dd735ff |
| Slipped | .dat | 88d217988bd56c061f489f1969ed7b8a8824568f7ba704ecb7321347fdaba26f |
| Slipped | -dens.cube | 4fd4ee075adbff2a3ae7a142286d4b8c1025ac89e9fc9677a2a090cbcad0a278 |
| Slipped | -grad.cube | 9a9328ad6a76ccebcad01f07a289f2419c3887b53ebdfdf74a7fe603e6cad30e |
| Slipped | -pdens.cube | 48d72d853950808852f5cc2e12dc321701dad4e7ee07a427b37a3f38675521ea |
| Slipped | .vmd | 0fd1fec6b9510830c0ef9530c48eb1749f3c1beeee791e2993bdc8debfccac1c |
| Edge | .dat | ade651b0f733990a033602d289d0019dfa5258823b1c13935ba911e090e34539 |
| Edge | -dens.cube | 3ece3623d756b0abc087e8573018007d9fe74e5ee856628285cc8fccded3e6d5 |
| Edge | -grad.cube | a67d4825e034110a25120a01db032a8bdb763c0d4159fb6a565dabfd9a1ad35e |
| Edge | -pdens.cube | 30b15df193e7e5f01e028af5cce4ef17af54d6d6f9d9af70d7f0b338a0705e57 |
| Edge | .vmd | e68860d61cb8d69533c71ed8139d68a95930eab1325acbe147385c9d834311ad |

## Flat pilot release
VIS-ERL-FLAT-NCI-PILOT-001. Hash lock five Flat sources and Flat FMO frame; parse density and RDG fields and verify exact dimensions and finite values; check all cube atom headers; same-geometry registration to Flat FMO via 54 basal carbons with maximum all-atom residual 0.01 A (operational tolerance). Use RDG 0.50, trilinear signed-density interpolation divided by 100, BGR common scale clipped at +/-0.025 au. Retain mesh, vertex signed density, sentinel adjacency, geometry and manifest. Boundary review fails if sublevel touches grid edge. Use existing gqd-viz, no VMD install, no Critic2 or Gaussian rerun. Pilot only; new code not yet runtime qualified. Slipped/Edge held pending source hash reconciliation and pilot review. The color mapping approximates original BGR, not byte-identical VMD rendering. Masked-field contour geometry is not an energy decomposition.



## Entry 096 update — 2026-12-03
Flat pilot executed and accepted; all four originals hash-verified on Magnolia, Woods and Windows. Original Slipped and Edge provenance files located in `calculations/phase1_dft/descriptors/critic2/nci/prov/`. Grep output explicitly confirms the original two -dens.cube checksums equal the audit snapshots in the table above. This is partial reconciliation (2/10); verify the other eight original entries and recompute all ten current source hashes before comparative rendering release. No source replacement or rerun authorized.


## Entry 097 update — 2026-12-04
All ten Slipped/Edge original producer checksums match the audit table and freshly recomputed files (user terminal three-way verification, 10/10). Original job IDs 355543/355544, node060, commit d26bc7dec8b21df23a1c54d2b957381c1700f05c, return code 0. Flat previously reconciled, total 15/15. RELEASE comparative renderer using original sources, Flat mesh reuse and accepted FMO geometry checks. Runtime and scientific review pending.


## Entry 099 update — 2026-12-04
Edge job 386577 boundary hold traced to two remote zero-signed-density/zero-RDG points, isolated as one two-point six-neighbor component. Nearest GQD/drug/target-midpoint distances 16.3365/12.9417/15.8802 A. Version 002 permits only the exact audited corner mesh exclusion, contingent on independent 26-neighbor isolation and retained-mesh boundary validation. Original sources unchanged; exclusion is recorded and only affects visualization, not .dat statistics. Synthetic and actual runtime tests pending. No grid convergence claim.
