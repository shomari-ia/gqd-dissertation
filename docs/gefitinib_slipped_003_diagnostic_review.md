# Gefitinib Slipped-003 — bounded Cartesian recovery diagnostic review

Date: 2026-12-31 UTC | LAB_JOURNAL Entry 137 | **RETAINED_DIAGNOSTIC; NOT a stationary adsorption minimum.**

## Terminal provenance and integrity

Magnolia job 393187, node032, FAILED 1:0, elapsed 2-21:55:37 of 6-00:00:00; MaxRSS 31417952K (batch). Gaussian/QC exits 1/2. Pinned detached worktree 14174ed5ac4d68c6138040966c518dd89a28e95f, tracked status clean, no old checkpoint. Actual Gaussian C.02 AVX2, neutral singlet 130 atoms; Opt=(Cartesian,CalcFC,Tight,MaxCycles=400,MaxStep=10) Freq B3LYP/6-31G(d,p) GD3BJ SMD water UltraFine NoSymm. User terminal checks 2026-12-31 04:35:23 UTC: five provenance-linked SHA256 values match original input/log/checkpoint/summary/wrapper, six files present; no active user jobs at snapshot. Log 28,229,761 bytes, checkpoint 223,293,440 bytes. Original summary gives ABNORMAL, NOT_COMPLETED, imaginary frequencies/Gibbs/ZPE NA, final SCF -4115.55401755 Ha, L9999. 400 SCF Done, zero optimization completion/stationary/frequency/normal-termination markers, one error termination. Not walltime exhaustion; no evidence of OOM. Repeating late step metrics support optimizer cycling, not a diagnosed internal optimizer root cause.

Artifact source digests:
- log `c1879c685f6c0e02a8c3a30819c9d079a8c62b4f5f3d05257e6a9ab1cf50ef90`
- checkpoint `30577765a6b9c907e0c0b4ed62f26f890764f69d65e1c3c8f1f984497e60a2b0`
- input `c667dad8c38959d9862c2d54092b170ced08bffbe7d6096d1f998f91a9cdcd24`
- wrapper `825dc472416dcfb5c618331e0a724fadad84c1d922b635ebbb4de01f9c962fc7`

User's read-only diagnostic extraction verified original log and seed digests, associated the preceding complete orientation with SCF and the subsequent step, and checked 130 indexed elements/no intervening orientation before step. The full raw log is retained on Magnolia, not independently reread here; association is supported by the reported line numbers and extraction checks. The exact compressed evidence package (9089 bytes, SHA256 `6c3835dbfa21c0a5ab026f683e862af739c12e16d81994ac8498a208549965de`) was independently decoded locally; all five lengths and hashes matched the separately reported inventory, and original provenance/summary digests reconciled. Registered files:

| Path | Bytes | SHA256 |
|---|---:|---|
| `calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-GEFITINIB-SLIPPED-003.prov` | 1650 | `07783132907ac0e6435d0507ebc2de7e81e6c6aa9d2124a34c2bdb289aa38631` |
| `calculations/phase1_dft/b3lyp/summaries/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v03.summary.txt` | 990 | `b65d0e33958b9b9b3d6521659ecefe78ef9ec7d707ec7165e1209083e2ceef0b` |
| `structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_slipped_003_step389_diagnostic.xyz` | 4076 | `46085be0bf19d7d83930cb190526c11718d53ceff8d12eed0e494b500af530aa` |
| `structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_slipped_003_step396_diagnostic.xyz` | 4076 | `3a244248ace89b32bc397538798d89e1f2bcd5ac9661773465b4ae63c0e99a89` |
| `structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_slipped_003_step400_diagnostic.xyz` | 4076 | `ada20e08410bc2ed7042282c9c06d59d60e9d9e278430c8dded580119c8151b1` |

## Independent structural audit

Reconstructed indexed graph by pair distance <= 1.2 times sum of covalent radii (C .76, H .31, N .71, O .66, F .57, Cl 1.02 Å). All three 130-atom records preserve exact element order and formula C77H42ClFN4O5, carrier/drug split C55H18O2 + C22H24ClFN4O3, all 151 inferred edges of the accepted Flat-003 and seed, zero extra/missing edges and zero interfragment inferred covalent edges. This geometric graph test is not a bond-order assignment. Reference Flat file SHA256 bd7c9ee26911f484482a272a3e2cc91a4d015431235d660f04465b03b7066136; Slipped-002 seed SHA256 8fbcfa686347d68d7684ef05bddd2cdd1b8ba1a6bb65141b7bf1ec7ae0fb7bec. Proper Kabsch rotation (det +1) on indexed carrier core atoms 1–54; drug heavy and quinazoline (83,84,92,93,94,95,96,97,98,100) RMSD computed without further fitting or permutations. SVD least-squares planes; angle acute normal-normal, normal centroid separation and in-plane lateral displacement projected onto carrier plane; min contact all interfragment atom pairs.

| Geometry | Plane angle (deg) | Normal separation (Å) | Lateral offset (Å) | Min contact (Å) | Core plane RMS (Å) | Core RMSD vs Flat (Å) | Drug heavy RMSD vs Flat (Å) | Quinazoline RMSD vs Flat (Å) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Flat-003 | 5.208542 | 3.450815 | 2.579441 | 2.709827 | 0.081419 | 0 | 0 | 0 |
| Slipped step 389 | 5.112446 | 3.451275 | 2.592902 | 2.700425 | 0.089180 | 0.008201 | 0.024332 | 0.020553 |
| Slipped step 396 | 5.112439 | 3.451277 | 2.592903 | 2.700427 | 0.089180 | 0.008201 | 0.024331 | 0.020554 |
| Slipped step 400 | 5.112444 | 3.472273 | 2.608677 | 2.716854 | 0.089722 | 0.029658 | 0.039703 | 0.041328 |

Steps 389/396: SCF -4115.56232508 Ha both; max force 0.000061 vs 0.000015 and max displacement 0.006533 vs 0.000060 at both. Orientation/SCF/step lines 405318/405583/405756 and 412617/412882/413055, respectively. Direct fixed-index aligned pair RMSDs core 0.000002890 Å, drug-heavy 0.000003218 Å, quinazoline 0.000002744 Å, all-atom 0.000003386 Å. Maximum difference in indexed pair distances 0.000010232 Å. Recurrent structures at printed precision. Step 400 orientation/SCF/step 416988/417368/417541; SCF -4115.55401755 Ha, force 0.011406, displacement 0.049822, both NO. Ten lowest reported SCFs identical to printed precision, -4115.56232508 Ha. Relative to accepted Flat-003 electronic E -4115.56238697 Ha, recurring intermediate +0.00006189 Ha (+0.03884 kcal/mol); final intermediate +0.00836942 Ha (+5.25189 kcal/mol). These are nonstationary diagnostic energy differences, not binding/Gibbs rankings.

## Scientific decision

The three Slipped attempted lineages are retained as diagnostic failures (001 PCM inversion, 002 internal-coordinate linear torsion, 003 bounded Cartesian cycle exhaustion). The close geometries and recurrence strongly support approach to the accepted Flat basal region; not proof of convergence to an identical stationary minimum, exhaustion of other basins, or a distinct Slipped minimum. Preserve Flat-003 and Edge-001 as the two verified Gefitinib minima. Under Entry 134 stop automatic recovery; no Slipped-004 or Flat-004. No diagnostic geometry qualifies for BSSE, frozen-geometry validation or later scientific use as an accepted minimum. Recommend explicit two-minimum downstream release only after 48-record/122-artifact candidate archive/ledger reconciliation and researcher approval; preserve all three initial-pose lineages and report unresolved Slipped starting configuration. No new calculations or changes to acceptance criteria. SEP-003 Erlotinib closed under Entry 136 remains unchanged.

`run_notes.tsv` and scientific evidence register updated; generated `run_log.tsv` and `archive_manifest.tsv` intentionally unchanged until actual Magnolia reconciliation. Raw log/checkpoint remain in original pinned worktree, not transferred to Git or Drive by this record.

## Entry 138 — archive reconciliation closure
RECONCILIATION-002 passed physical verification on Magnolia: 48 generated run records, 122 raw scientific artifacts, 7,595,567,606 bytes; the previous 47/120 records are unchanged. The new Slipped-003 log and checkpoint have been incorporated into the separately pinned reconciliation worktree. Both canonical generated TSV SHA256 digests exactly match the HPC-reported values; original worktrees remain preserved. Archive control CLOSED; two-minimum downstream release remains subject to explicit researcher approval. No new scientific acceptance or calculation authorization.
