# Gefitinib energetic validation — controlled preparation (Entry 139)

**2026-12-31 UTC | Researcher-approved two-minimum advancement; preparation only.**

## Scientific boundary

Flat-003 (job 388306) and Edge-001 (job 387327) are accepted B3LYP-D3(BJ)/6-31G(d,p), SMD-water minima (130 atoms, 384 positive frequencies each). All three original initial-pose lineages remain documented. Slipped-001/002/003 are retained diagnostics; Slipped-003 exhausted bounded recovery with 400 cycles and no stationary or frequency evidence. Near-Flat recurrence is not proof of basin equivalence or global coverage. No Slipped energetics, Slipped-004, Flat-004, alternative carrier, or next-drug jobs are authorized.

The accepted C1 reference is the **corrected** `structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz` (B3LYP-COOH-GQD-C1-004), not the historical generic carrier XYZ. Coordinates are copied from the accepted geometries without translation, reordering, optimization, or checkpoint read.

## Five-run inventory

| Run ID | Source | Job name |
|---|---|---|
| B3LYP-COOH-GQD-GEFITINIB-FLAT-BSSE-001 | Flat-003 | gef_flat_bsse_001 |
| B3LYP-COOH-GQD-GEFITINIB-EDGE-BSSE-001 | Edge-001 | gef_edge_bsse_001 |
| M062X-GEFITINIB-001 | B3LYP-GEFITINIB-001 | gef_m06_iso_001 |
| M062X-COOH-GQD-GEFITINIB-FLAT-001 | Flat-003 | gef_m06_flat_001 |
| M062X-COOH-GQD-GEFITINIB-EDGE-001 | Edge-001 | gef_m06_edge_001 |

`calculations/phase1_dft/gefitinib_energetics_preflight.tsv` pins exact input and accepted-source SHA256, atom counts, run/job names and lineage. CP fragments: carrier atoms 1–75 (C55H18O2; 93 inferred bonds), Gefitinib atoms 76–130 (C22H24ClFN4O3; 58 inferred bonds), combined C77H42ClFN4O5; neutral singlet for both and full complex. Distance-based indexed topology audit matches isolated baselines; zero inferred interfragment covalent bonds. M06 input for isolated Gefitinib contains 55 atoms.

### Controlled methods and interpretation

- Counterpoise: `#p B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ Counterpoise=2 Int=UltraFine NoSymm`. Gas phase on frozen SMD-optimized complex geometries, consistent with accepted Erlotinib method-compatible BSSE protocol. Charge/multiplicity `0 1 0 1 0 1`. No SCRF, Opt, Freq, or checkpoint read.
- M06-2X: `#p M062X/6-311+G(d,p) SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm`. Frozen B3LYP geometries, neutral singlet, no additional GD3, Opt, Freq, CP or checkpoint read.
- All five: Gaussian 16 CPUs, 32 GB process memory, unique output checkpoints; existing Magnolia wrapper defaults 16 CPUs, 64G Slurm memory, 48 h walltime, one node/task. Scheduler resource availability and submission authorization remain separate. No Gaussian computation was performed during preparation.
- Report gas-phase CP-corrected interaction separately from the SMD electronic binding estimate. As in Erlotinib, raw SMD binding = E(complex,SMD) - E(C1,SMD) - E(Gefitinib,SMD), then SMD+gas-BSSE estimate = raw SMD binding + gas BSSE. This is not direct solvated counterpoise. Use consistent Hartree-to-kcal/mol conversion; do not mix electronic and Gibbs energies.
- M06 binding = E(complex,M06,SMD) - E(C1,M06,SMD) - E(Gefitinib,M06,SMD). Not M06 Gibbs or BSSE-corrected binding. Compare only two accepted sampled minima, not a global population or full three-pose ranking.

## Existing method-matched C1 reference and caveat

Reuse of the electronic energy of accepted M062X-COOH-GQD-C1-001 (Magnolia 353011; -2257.21308993 Ha) is conditional on physical reference-log QC. Exact input SHA256 `97d2f79224ffa5910404cbf95d4fe375d1f8c541a9bf9c8e9f89314345514132`; same 75 ordered coordinates as corrected C1 XYZ; summary SHA256 `be28629ac4f563bec4e593bd2f1fa8c136008c7265b8825a9e8b8b0b128e01dc`; log SHA256 `607934c7103b1cc8bfbae3a2be7f4e33c4b4bd77dd4fec20081ae20ae20dc727` agrees across provenance, ledger, summary and archive manifest. Original provenance records runtime_git_dirty=true. Preserve that fact, not a claim of a pristine historical checkout.

Historical checkpoint discrepancy: original provenance checkpoint SHA256 `e0364e309aa68fbcea63c4a84202f3e3e496f46e747faf764c6fab510715774b`; current reconciled archive checkpoint SHA256 `aa8e3a638bbb1aee84c7928a2b3eb6fd76000ccaea7717bbf538584022311379`. Cause unresolved. Preserve both identities and investigate separately; no claim of original checkpoint byte identity. It is not used for the new runs or for electronic-energy extraction. If raw-log identity fails, HOLD reference reuse and revisit the calculation decision; no automatic carrier rerun.

## Gates

Local independent static preflight: PASS for all five (exact decimal coordinates, methods, charge/multiplicity, formulas, indexed topology, hashes, source ledger/summary metadata, unique names, historical ledgers unchanged). Synthetic mapping test: PASS, 20 paths (new stems with/without .run001, log/checkpoint). Negative altered-input hash test: PASS (rejected). Both wrapper and archive generator shell syntax PASS.

Magnolia deployment and preflight pending. From a separate pinned clean checkout, run:

```bash
python3 scripts/preflight_gefitinib_energetics.py \
  --archive-root "$HOME/gqd-phase1-reconcile-002" --check-worktrees
```

Verify current Slurm status, no duplicate active/historical exact job names, wrapper identity and physical hashes of the five accepted source logs. Do not overwrite prior files, submit jobs, or change the ledger during preflight.

**Terminal gate (after separately authorized submission):** capture scheduler accounting, wrapper provenance/summary, log and checkpoint hashes, exact input/route/atom identity and Gaussian normal termination. Independently audit CP output for five finite SCF results, fragment/ghost sequence, finite corrected energy and BSSE, and raw/corrected interaction consistency (allow printed rounding; investigate any anomalies). Require physically sensible nonnegative BSSE or documented investigation; wrapper PASS alone is insufficient. M06 requires finite single-point SCF, correct SMD/functional/basis and no error termination. Only then calculate method-matched energies, assess the two-minimum comparison, reconcile actual generated run and archive records, and decide on further descriptor/next-drug gates.

Entry 138 remains unchanged: 48 terminal run rows and 122 archive files; no new terminal evidence, no fake rows, no new job IDs. SEP-003 remains CLOSED in its defined scientific/core evidence scope, not a full archive mirror or external committee delivery.

## Entry 140 — Magnolia preflight result

At 19:08:12 UTC on 2026-12-31, the researcher-executed preflight in a clean detached worktree `$HOME/gqd-gefitinib-energetics-001` pinned to `d55dea3fd499ce4e200f8dbbfc94502f34c28b17` passed all five input audits, all five physical reference-log hashes, duplicate-job and worktree collision checks. Independently compared the five reported input digests, atom counts and graph counts with the committed manifest: exact match. The C1 M06 carrier electronic reference is verified for future method-matched comparison; the unrelated historical checkpoint discrepancy remains unresolved and not used. No active jobs or new submission at observation; defq up with 21 idle nodes at snapshot. Keep the pinned checkout unchanged. **Preflight qualified; separate submission authorization pending.** No new terminal ledger records or archive entries.

## Entry 141 — Controlled submission result

Explicit researcher authorization obtained. Final Magnolia preflight at 02:49:02 UTC on 2027-01-01 PASS; all five scheduler submissions acknowledged at 02:49:07 UTC. Receipt fields were compared to the canonical manifest; five exact input hashes and five unique scheduler job IDs match. See `calculations/phase1_dft/gefitinib_energetics_submission.tsv` for the transcript-derived inventory. Original receipts remain at `$HOME/gqd-submission-receipts/GEF-ENERGETICS-001`; original receipt bytes were not independently downloaded. All five jobs were PENDING at the immediate observation. Maintain the production checkout at Entry 139 `d55dea3fd499ce4e200f8dbbfc94502f34c28b17` until terminal evidence is preserved. No duplicate submission, no new accepted results or generated ledger changes. Follow terminal QC and reconciliation gates above.
