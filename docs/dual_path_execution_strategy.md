# Dual-path execution strategy — v1.0

Decision date: 2026-12-01. Adopted as a planning and routing policy; local rendering execution remains unvalidated. This is not a change to the accepted scientific methods, current production release, or molecular model.

## Motivation

The Flat orbital rendering pilot (Slurm 375880) took 11 seconds of execution after a lengthy queue delay. The three-pose comparison (380313) was still PENDING at the 2026-12-01 10:05:43 CST diagnostic, after submission on 2026-11-30 09:48:06 CST. Reason=Priority, no dependencies, no restarts, no allocated resources; tentative start 2026-12-01 17:27:29 CST and tentative node032. Estimates are not guarantees. Reported priority 642; displayed age 145, fair-share 498. CPU partitions reported no idle nodes. These observations motivate separating scientific computation from lightweight visualization; they do not establish a defective scheduler or an exact reason for the fair-share score.

## Path A — HPC computational pathway

- Magnolia remains authoritative for production Gaussian optimizations, frequencies, single points, counterpoise and other demanding wavefunction/descriptor calculations.
- Docking and MD execution routes will be validated separately against their scientific and resource requirements.
- Use authorized Slurm partitions, measured resource requests, immutable analysis/run IDs and existing acceptance gates.
- Retain raw scientific files, logs, checkpoints and hashes on the controlled archive.
- For future small HPC jobs, review measured wall time and peak memory, select a conservative validated request, and consult MCSR about authorized short-job or interactive options if needed. Do not assume GPU access or bypass scheduler/login-node policies.

## Path B — lightweight visualization pathway

- Candidate execution environment: Windows workstation, isolated visualization environment (not the existing gqd-tools environment); other authorized environments possible.
- Route charts, approved table-based figures, molecular mesh viewing, comparative panels, and presentation derivatives here when resources and validation permit.
- Prefer transferring existing accepted meshes and geometry for layout/rendering rather than recomputing quantum wavefunctions or extracting surfaces repeatedly. Where new surface extraction is required, transfer accepted cubes and verify hashes before processing.
- Preserve computational geometry, isovalues, units, colors-as-phase convention, alignment transformations, view settings and scientifically meaningful scale. Cross-platform PNG bytes need not match if renderer/font/platform differs; label and hash each derivative independently, and validate geometric/numerical equivalence and visual quality.
- Keep source artifacts immutable; transfer via verified gateway and compare SHA256. Use a fresh output directory and analysis ID. Record OS, Python/package versions, repository commit, script and input hashes, output hashes and QC. No credentials or secrets in logs.
- Route accepted and clearly labeled derived assets to the Visual Evidence Archive and Create Creative Workspace. Do not substitute AI artwork for scientific evidence.

## Local qualification gate (not yet released for production)

1. Check Windows Python availability, RAM, disk space and appropriate environment setup.
2. Establish an isolated environment with a compatible, version-recorded stack; preserve the existing Magnolia environments.
3. Transfer a small verified fixture and Flat pilot geometry/meshes plus manifest, not the full wavefunction archive.
4. Test headless rendering, coordinate/mesh integrity, shared camera and scale, source hash verification, output manifests and visual review. Compare with the accepted Flat pilot. If surface extraction is needed locally, additionally test on a verified cube and compare mesh/geometry diagnostics.
5. Record acceptance before releasing lightweight production. If qualification fails, preserve the existing HPC path and investigate separately.

## Current execution control

Job 380313 remains submitted under release efa1cf0e3fb628749e48bc5da7ac56bc0bf881e8. Do not cancel, duplicate, change its scripts, or synchronize the Magnolia worktree while it is queued/running. Check its terminal accounting status and validate outputs before any next release. No new Gaussian runs; count 38. Legacy complex-construction stash remains preserved. This document does not release new calculations or install any software.
