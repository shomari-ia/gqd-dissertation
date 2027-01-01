## Entry template (copy this block for each new entry)

```text
### Entry NNN — YYYY-MM-DD — <short title>
- Scientific/build objective:
- Starting state:
- Commands / actions performed:
- Files changed:
- Job IDs / run IDs:
- Git commit:
- Validation performed:
- Result:
- Problems encountered:
- Root cause:
- Correction:
- Why the correction was justified:
- Decision / advancement gate:
- Archive / checksum status:
- What remains:
- Next action:
``` 


### Entry 001 — 2026-07-20 → 2026-09-08 — FOUNDATION: Reproducibility Architecture & PM6 COOH-GQD Baseline

*Retrospective foundation entry documenting the computational and
reproducibility work completed before implementation of the formal
session-based Work Journal. Subsequent entries follow the standardized
single-session format.*

- Scientific/build objective:
  Establish a reproducible computational research environment for the GQD
  dissertation and move Phase I from untracked preliminary structure work to
  an accepted, provenance-linked PM6 optimization of the monocarboxylated GQD.

- Starting state:
  Initial structure preparation had been performed outside the final
  reproducibility framework.

  Five PM6 Gaussian inputs had been constructed during early structure
  preparation. Gaussian/GaussView access on the Windows laptop was unavailable,
  so Avogadro and Open Babel were used for local structure preparation.

  Existing PM6 calculations were present on Maple but had not originally been
  executed under the final Git-linked provenance architecture.

  The intended scheduler/environment was initially unclear, and early planning
  incorrectly assumed a Slurm-based workflow.

  B3LYP input preparation had also stalled because optimized Cartesian
  coordinates were being considered for manual transfer from PM6 output.

  At this stage there was no complete system connecting:
      computational input
      → Git commit
      → PBS job
      → Gaussian output
      → QC
      → run log
      → checksum
      → archive
      → scientific journal.

- Commands / actions performed:
  Recovered and reviewed existing PM6 Gaussian calculations.

  Confirmed that five early PM6 calculations had reached:
      Optimization completed
      Normal termination

  Determined that the working HPC environment was Maple using OpenPBS rather
  than Slurm.

  Reworked Gaussian job submission around Maple/OpenPBS and the site's
  node-specific Gaussian execution requirements.

  Established that higher-level Gaussian calculations could read optimized
  PM6 geometries directly from checkpoint files using:
      geom=check

  This eliminated manual copying of large Cartesian coordinate blocks.

  Built the repository-based reproducibility architecture including:
      README.md
      .gitignore
      run_log.tsv
      Gaussian QC scripts
      provenance capture
      checksum/archive scripts
      analysis environment definitions
      bibliography integration.

  Established the GitHub/Maple workflow and the Google Drive write-once
  scientific archive keyed by RUN_ID.

  Established the Python analysis environment and cclib workflow.

  Re-ran the COOH-GQD PM6 calculation under the complete tracked pipeline.

  Accepted:
      PM6-COOH-GQD-005

  as the first fully provenance-linked COOH-GQD baseline calculation.

- Files changed:
  Repository backbone and documentation, including:
      README.md
      .gitignore
      run_log.tsv
      scripts/
      environments/
      docs/references.bib
      Phase I PM6 input/provenance/summary infrastructure
      reproducibility documentation.

  Exact historical changes remain preserved in Git history.

- Job IDs / run IDs:
  ACCEPTED:
      PM6-COOH-GQD-005
      PBS job: 7463337.maple

  SUPERSEDED / PRE-REPRODUCIBILITY:
      earlier PM6 structure-preparation calculations

  EXPLORATORY / NON-PRODUCTION:
      B3LYP pilot job 7420602

  The exploratory B3LYP pilot established workflow feasibility but is not
  treated as a dissertation production result.

- Git commit:
  Key reproducibility commits from the foundation period include:

      2b1d86d — accepted PM6-COOH-GQD-005 provenance state
      59e7c22 — run-log development
      b7adbc0 — archive manifest
      21d5f93 — run003 recovery documentation
      c1c20e0 — Python/R environments
      809a023 — bibliography state

  Git history remains authoritative for exact file-level chronology.

- Validation performed:
  Early PM6 calculations:
      Optimization completed
      Normal termination

  PM6-COOH-GQD-005:
      tracked PBS execution
      Git-linked provenance
      clean/recorded repository state at execution
      Gaussian QC
      final energy capture
      output checksum
      archive linkage
      run-log registration

  Chemical connectivity validation of the optimized COOH-GQD geometry was
  identified as the next scientific QC gate and was intentionally deferred to
  the following journal entry.

- Result:
  PASS — reproducibility foundation established.

  The project transitioned from preliminary computational work into a
  structured, auditable research workflow.

  PM6-COOH-GQD-005 became the accepted pre-optimized geometry for the
  monocarboxylated graphene quantum dot.

  The calculation was accepted computationally, but final chemical connectivity
  validation of the -COOH attachment remained pending before advancement to
  tracked B3LYP production.

- Problems encountered:
  1. Licensed Gaussian/GaussView tools were unavailable on the Windows laptop.
  2. Initial workflow planning assumed Slurm instead of Maple/OpenPBS.
  3. B3LYP geometry preparation was being approached through manual coordinate
     transfer.
  4. Early Gaussian input formatting produced blank-line/input-output naming
     problems.
  5. Early calculations lacked the final compute-node Git provenance system.
  6. One archived run experienced archive truncation and required recovery.
  7. Windows/Linux line-ending differences created reproducibility risk.

- Root cause:
  The project began before the actual HPC environment, scheduler behavior,
  file-transfer policy, repository architecture, and provenance requirements
  had been fully characterized.

  Several issues therefore resulted from infrastructure mismatch rather than
  from the underlying scientific model.

- Correction:
  Windows structure preparation was supported with Avogadro/Open Babel while
  HPC calculations remained on Maple.

  Scheduler scripts were rewritten for OpenPBS.

  Maple's verified Gaussian configuration and node-specific execution behavior
  replaced earlier assumptions.

  `geom=check` was adopted to transfer optimized PM6 geometry through Gaussian
  checkpoint files rather than manually reconstructing coordinates.

  Input-formatting errors were corrected.

  A commit-before-submission provenance rule was adopted.

  Large binary outputs were separated from Git and placed in the write-once
  archive.

  Binary FileZilla transfer was adopted for checkpoint/archive files.

  Git pull-before-work and push-after-work became the synchronization rule for
  text-based project artifacts.

- Why the correction was justified:
  The corrections aligned the workflow with the actual Maple/OpenPBS
  environment while improving scientific provenance.

  None of these corrections were used to conceal unsuccessful work or silently
  alter reported results.

  Failed, exploratory, superseded, and accepted calculations remained
  distinguishable.

  The resulting architecture makes every accepted dissertation result
  traceable through input, scheduler execution, output, QC, checksum,
  archive location, and Git history.

- Archive / checksum status:
  Relevant tracked PM6 outputs were transferred into the established
  write-once archive structure.

  Archive directories use RUN_ID as the joining key between computational
  files and `run_log.tsv`.

  Checksum verification became part of the accepted-run workflow.

  PM6-COOH-GQD-005 was retained as the accepted baseline calculation.

- What remains:
  1. Validate the chemical connectivity of the -COOH group directly from the
     accepted PM6-COOH-GQD-005 optimized Cartesian geometry.
  2. Resolve the Open Babel bonding concern using independent geometric
     analysis.
  3. Confirm whether PM6-COOH-GQD-005 is scientifically cleared for B3LYP.
  4. Finalize the scientific scope document.
  5. Lock the Phase I drug set.
  6. Bring each selected drug through the same tracked structure-preparation
     and QC framework.
  7. Begin B3LYP-D3(BJ)/6-31G(d,p)+SMD optimization/frequency calculations.

- Next action:
  Perform direct connectivity analysis on the final optimized Cartesian
  coordinates from PM6-COOH-GQD-005 using cclib and NumPy.

  If the COOH-to-GQD covalent attachment passes geometric validation,
  document the result in Entry 002 and clear the structure for progression
  to tracked B3LYP optimization/frequency calculations.




### Entry 002 — 2026-09-09 — Validation of COOH-GQD connectivity in accepted PM6 geometry

- Scientific/build objective:
  Verify that the –COOH functional group remains covalently attached to the
  circumcoronene GQD following optimization in the accepted tracked calculation
  PM6-COOH-GQD-005. This validation addresses the concern that a chemically
  plausible molecular formula or visualization alone does not prove correct bonding.

- Starting state:
  PM6-COOH-GQD-005 had previously completed successfully and was accepted under
  full provenance. Open Babel analysis of the optimized Gaussian output produced
  molecular formula C55H18O2 and recognized the structure as one molecular
  component. However, Open Babel also reported an unusual carbon-valence warning,
  so direct geometric verification was required before advancing to B3LYP.

- Commands / actions performed:
  Activated the project Python virtual environment:
      source "$HOME/.venvs/gqd/bin/activate"

  Verified:
      Python 3.11.3
      cclib 1.8.1

  Parsed the final optimized Cartesian coordinates from:
      archive/logs/cooh_gqd_pm6_opt_v01.run005.log

  Used cclib and NumPy to:
      1. count C and O atoms,
      2. identify the carbon lying within 1.8 Å of both oxygen atoms,
      3. measure both carboxyl C–O distances, and
      4. determine the nearest non-carboxyl carbon and its C–C distance.

- Files changed:
  LAB_JOURNAL.md only after documentation of this validation.
  No molecular structures or computational results were modified.

- Job IDs / run IDs:
  PM6-COOH-GQD-005
  PBS job: 7463337.maple

- Git commit:
  Accepted PM6 run provenance commit: 2b1d86d
  Connectivity-validation journal commit: PENDING

- Validation performed:
  Total atoms: 75
  Carbon atoms: 55
  Oxygen atoms: 2
  Gaussian oxygen atom numbers: 73 and 74
  Candidate carboxyl carbon: Gaussian atom 58

  Measured distances:
      C58–O73 = 1.2096 Å
      C58–O74 = 1.3796 Å
      C58–C40 = 1.4618 Å

- Result:
  PASS.

  The optimized structure retains a covalently attached carboxylic acid group.
  The two C–O distances are consistent with the inequivalent carbonyl and
  hydroxyl-side bonds of –COOH, while the 1.4618 Å C58–C40 distance is
  consistent with direct covalent attachment of the carboxyl carbon to the
  conjugated GQD framework.

  Therefore, the optimized PM6 geometry is not represented as a detached
  carboxylic fragment and satisfies the connectivity quality-control gate.

- Problems encountered:
  Open Babel reported:
      "Accepted unusual valence(s): C(3)"
  during automatic bond perception of the conjugated graphene-like structure.

- Root cause:
  The warning was associated with automatic valence/bond perception in the
  extended conjugated structure rather than evidence of physical separation
  of the –COOH group.

- Correction:
  No correction to the molecular geometry was required.
  Connectivity was instead validated directly from the final Gaussian Cartesian
  coordinates using interatomic distances.

- Why the correction was justified:
  Direct Cartesian analysis of the accepted optimized geometry provides stronger
  evidence of covalent attachment than relying solely on file-format bond
  perception or visualization.

- Decision / advancement gate:
  PM6-COOH-GQD-005 is cleared for use as the starting geometry for the
  tracked B3LYP COOH-GQD optimization/frequency calculation.

- Archive / checksum status:
  PM6-COOH-GQD-005 was previously archived under the established reproducibility
  workflow and its provenance/checksum record retained.

- What remains:
  Prepare the accepted PM6 checkpoint as the starting geometry for the tracked
  B3LYP-D3(BJ)/6-31G(d,p)+SMD optimization/frequency calculation.
  Bring the individual drug structures through equivalent tracked structure
  validation before Phase I comparison calculations.

- Next action:
  Resolve the current untracked repository files, commit this validation entry,
  confirm the accepted PM6 checkpoint path, and prepare B3LYP-COOH-GQD-001.




### Entry 003 — 2026-09-10 — B3LYP-COOH-GQD-001 preflight and production submission

- Scientific/build objective:
  Validate the accepted PM6 checkpoint as the starting geometry for the first
  tracked production B3LYP calculation, audit the B3LYP input and reproducibility
  chain, correct any provenance-related problems, and submit
  B3LYP-COOH-GQD-001 to Maple.

- Starting state:
  PM6-COOH-GQD-005 had been accepted under full provenance.

  Direct Cartesian analysis had verified the optimized COOH-GQD structure:

      molecular composition: C55H18O2
      total atoms: 75
      charge: 0
      multiplicity: 1

      C58-O73 = 1.2096 Å
      C58-O74 = 1.3796 Å
      C58-C40 = 1.4618 Å

  The -COOH group therefore passed the direct covalent-connectivity gate.

  The existing B3LYP input used the correct scientific method but still
  referenced the older generic PM6 checkpoint rather than the accepted
  run005 checkpoint.

- Commands / actions performed:
  Located all available PM6 checkpoints and identified:

      archive/chk/cooh_gqd_pm6_opt_v01.run005.chk

  as the checkpoint associated with accepted run:

      PM6-COOH-GQD-005

  Verified checkpoint size:

      12 MB

  Recorded checkpoint SHA256:

      79d756a8ab5ec8968dd7ed022171fda4f194f565a38c518f368e398d1c716677

  `formchk` was not available in the Maple login-shell PATH, so a small
  OpenPBS compute-node validation job was submitted using the same
  node-specific Gaussian environment logic as the production workflow.

  Checkpoint-validation PBS job:

      7633381.maple

  The validation job ran on:

      cn119
      Gaussian build: g16-c01-avx2

  Gaussian successfully read the checkpoint as a G16 checkpoint and produced
  a temporary formatted checkpoint containing:

      Number of atoms: 75
      Charge: 0
      Multiplicity: 1

  Validation result:

      CHECKPOINT_READABILITY=PASS

  Inspected the existing B3LYP input:

      calculations/phase1_dft/b3lyp/inputs/
      cooh_gqd_b3lyp_optfreq_v01.com

  Confirmed:

      %mem=32GB
      %nprocshared=16
      B3LYP/6-31G(d,p)
      EmpiricalDispersion=GD3BJ
      SCRF=(SMD,Solvent=Water)
      opt
      freq
      geom=check
      charge 0
      multiplicity 1
      no guess=read

  Corrected the checkpoint source from:

      %oldchk=archive/chk/cooh_gqd_pm6_opt_v01.chk

  to:

      %oldchk=archive/chk/cooh_gqd_pm6_opt_v01.run005.chk

  Committed the corrected input before submission.

  A remote Git update caused the initial push to be rejected. The local
  commit was safely rebased onto origin/main using:

      git pull --rebase origin main

  and then successfully pushed.

  Final production Git commit:

      795588f

  Verified no pre-existing B3LYP working log or checkpoint existed, preventing
  accidental output collision.

  Recorded B3LYP input SHA256:

      6b29c78bcce591d59cebdf99336dc2452bb99de4c9d94ff99a00c8f9a8ffd57d

  Submitted:

      RUN_ID=B3LYP-COOH-GQD-001

  with:

      1 Maple node
      16 CPU
      32 GB memory
      48-hour walltime

  PBS job:

      7633495.maple

- Files changed:
  calculations/phase1_dft/b3lyp/inputs/
  cooh_gqd_b3lyp_optfreq_v01.com

  The only scientific-input change was the `%oldchk` reference to the
  accepted PM6-COOH-GQD-005 checkpoint.

- Job IDs / run IDs:
  Checkpoint validation:
      PBS job 7633381.maple

  Production:
      RUN_ID B3LYP-COOH-GQD-001
      PBS job 7633495.maple

- Git commit:
  795588f

- Validation performed:
  Production provenance file:

      calculations/phase1_dft/b3lyp/prov/
      B3LYP-COOH-GQD-001.prov

  recorded:

      run_id=B3LYP-COOH-GQD-001
      job_id=7633495.maple
      execution_host=cn045
      gaussian_build=g16-c01-avx2
      git_commit=795588f
      git_dirty=no
      input_sha256=
      6b29c78bcce591d59cebdf99336dc2452bb99de4c9d94ff99a00c8f9a8ffd57d

  The running Gaussian log independently confirmed:

      NAtoms=75
      Charge=0
      Multiplicity=1

  Route:

      #p opt freq B3LYP/6-31G(d,p)
      EmpiricalDispersion=GD3BJ
      SCRF=(SMD,Solvent=Water)
      geom=check

  The first reported B3LYP SCF point converged:

      E(RB3LYP) = -2256.96666058 A.U.
      after 15 cycles

- Result:
  PASS for preflight and production submission.

  B3LYP-COOH-GQD-001 successfully entered production on Maple with the
  correct accepted PM6 geometry, scientific method, computational resources,
  Git provenance, and input checksum.

  The calculation is currently active.

  The reported first SCF energy is an intermediate optimization value and is
  not treated as the final B3LYP energy.

- Problems encountered:
  1. `formchk` was unavailable from the interactive Maple login-shell PATH.
  2. The pre-existing B3LYP input referenced the generic PM6 checkpoint rather
     than the accepted run005 checkpoint.
  3. The first Git push of the corrected B3LYP input was rejected because
     origin/main contained newer work.
  4. Reproducibility inspection identified that archive-manifest RUN_ID parsing
     is currently PM6-specific.
  5. QC summary naming currently derives from the output-log basename rather
     than directly from the explicit production RUN_ID.

- Root cause:
  Gaussian utilities are configured within Maple's compute-node-specific
  environment rather than the login shell.

  The B3LYP input predated final acceptance of PM6-COOH-GQD-005.

  The Git remote had advanced independently before the B3LYP input push.

  Some reproducibility scripts were initially designed around the first PM6
  workflow and have not yet been generalized across all computational stages.

- Correction:
  Used an OpenPBS compute-node validation job to test the checkpoint within
  Maple's verified Gaussian environment.

  Updated `%oldchk` to the accepted run005 checkpoint.

  Rebased the local Git commit onto the current remote main branch and pushed
  successfully.

  Confirmed that the existing QC/run-log fallback remains functional for the
  current B3LYP calculation.

  Deferred generalization of the archive/QC naming architecture to a separate
  infrastructure task rather than modifying production behavior during the
  scientific run.

- Why the correction was justified:
  Each correction preserved the existing validated computational architecture
  while ensuring that B3LYP-COOH-GQD-001 is traceable to the exact accepted
  PM6 geometry and exact Git-controlled input.

  No scientific method was changed during the correction.

- Decision / advancement gate:
  PASS for submission.

  All pre-submission scientific and reproducibility checks were satisfied.
  B3LYP-COOH-GQD-001 was submitted as PBS job 7633495.maple from Git commit
  795588f with a clean repository state.

  Final scientific acceptance remains pending:

      optimization completion,
      frequency calculation,
      zero imaginary frequencies,
      normal Gaussian termination,
      QC PASS,
      final energy extraction,
      Gibbs free-energy extraction,
      checksum verification,
      run-log registration,
      and archive preservation.

- Archive / checksum status:
  Input SHA256 recorded:

      6b29c78bcce591d59cebdf99336dc2452bb99de4c9d94ff99a00c8f9a8ffd57d

  PM6 source checkpoint SHA256 recorded:

      79d756a8ab5ec8968dd7ed022171fda4f194f565a38c518f368e398d1c716677

  Production B3LYP output checksum will be recorded only after completion.

- What remains:
  1. Monitor B3LYP-COOH-GQD-001 without interfering with execution.
  2. Confirm geometry optimization completion.
  3. Confirm frequency calculation completion.
  4. Verify zero imaginary frequencies.
  5. Confirm Normal termination.
  6. Run the Gaussian QC gate.
  7. Record final SCF and Gibbs free energies.
  8. Update run_log.tsv through the automated workflow.
  9. Preserve the accepted B3LYP log/checkpoint in the archive.
  10. Generalize archive-manifest and explicit RUN_ID summary handling as a
      separate reproducibility infrastructure task.

- Next action:
  Begin Entry 004 when B3LYP-COOH-GQD-001 completes or when a scientifically
  meaningful event requiring intervention occurs.




### Entry 004 — 2026-09-11 — B3LYP-COOH-GQD-001 completion, frequency QC, and scientific acceptance

- Scientific/build objective:
  Evaluate the completed B3LYP-COOH-GQD-001 production calculation, verify
  geometry optimization and frequency results, confirm provenance integrity,
  extract final thermochemical quantities, and determine whether the optimized
  COOH-GQD structure passes the advancement gate.

- Starting state:
  B3LYP-COOH-GQD-001 had been submitted from the accepted
  PM6-COOH-GQD-005 geometry as PBS job 7633495.maple.

  Production input:
      calculations/phase1_dft/b3lyp/inputs/
      cooh_gqd_b3lyp_optfreq_v01.com

  Production Git commit:
      795588f

  Input SHA256:
      6b29c78bcce591d59cebdf99336dc2452bb99de4c9d94ff99a00c8f9a8ffd57d

- Commands / actions performed:
  Confirmed that PBS job 7633495.maple had exited the queue.

  Inspected final SCF energies and Gaussian termination.

  Checked geometry-optimization completion.

  Inspected harmonic frequencies and explicitly counted negative frequencies.

  Ran the formal Gaussian QC gate:

      scripts/verify_gaussian.sh \
      archive/logs/cooh_gqd_b3lyp_optfreq_v01.log \
      calculations/phase1_dft/b3lyp/summaries

  Rebuilt the machine-generated run ledger:

      scripts/build_run_log.sh --write

- Job IDs / run IDs:
      RUN_ID: B3LYP-COOH-GQD-001
      PBS job: 7633495.maple
      execution host: cn045

- Validation performed:
  Gaussian termination:
      NORMAL

  Geometry optimization:
      COMPLETED

  Harmonic-frequency analysis:
      imaginary frequencies = 0

  System:
      atoms = 75
      charge = 0
      multiplicity = 1

  QC status:
      PASS

  Gaussian exit:
      0

  QC exit:
      0

- Result:
  Final electronic SCF energy:

      E(RB3LYP) = -2257.22593711 Hartree

  Zero-point correction:

      0.541834 Hartree

  Gibbs free energy:

      -2256.741041 Hartree

  CPU time:

      1 day 12 hours 7 minutes 41.1 seconds

  Wall-clock elapsed time:

      2 hours 16 minutes 6.5 seconds

  Output SHA256:

      bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

- Interpretation:
  The B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimization completed normally.
  Harmonic-frequency analysis found zero imaginary frequencies.

  Therefore, the optimized COOH-GQD geometry corresponds to a local minimum
  on the calculated potential-energy surface at the stated level of theory.

  The final SCF energy and Gibbs free energy supersede intermediate
  optimization energies and are the accepted values for this run.

  Two "Optimization completed." records appeared in the Gaussian log.
  Inspection of both locations showed all four convergence criteria satisfied
  and "Stationary point found." in each case. This did not indicate failure.
  Final acceptance was based on normal termination, successful QC, and zero
  imaginary frequencies.

- Decision / advancement gate:
  PASS.

  B3LYP-COOH-GQD-001 is accepted as the optimized
  B3LYP-D3(BJ)/6-31G(d,p), SMD-water COOH-GQD baseline structure.

  The calculation satisfied all required scientific acceptance criteria:

      normal Gaussian termination,
      completed geometry optimization,
      all optimization convergence criteria satisfied,
      stationary point confirmed,
      zero imaginary frequencies,
      Gaussian exit code = 0,
      QC exit code = 0,
      and reproducible provenance linked to the production Git commit.

  Accepted final values for this run are:

      Electronic SCF energy:
      -2257.22593711 Hartree

      Zero-point correction:
      0.541834 Hartree

      Gibbs free energy:
      -2256.741041 Hartree

      Output SHA256:
      bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

  The optimized structure therefore passes the B3LYP geometry and
  frequency-validation gate and may serve as the accepted DFT baseline
  geometry for subsequent Phase I calculations.

  Advancement beyond this point is permitted only after the accepted
  B3LYP log, checkpoint, completed provenance, QC summary, and run-log
  record are preserved under the reproducibility/archive workflow.

  Scientific status:
      ACCEPTED — B3LYP-COOH-GQD-001

  Reproducibility/archive status:
      ACCEPTANCE RECORD COMPLETE;
      PERMANENT RUN-SPECIFIC ARCHIVE PRESERVATION PENDING.

### Entry 005 — 2026-09-11 — B3LYP-COOH-GQD-001 archive and reproducibility closure

- Scientific/build objective:
  Preserve the accepted B3LYP-COOH-GQD-001 Gaussian artifacts as immutable,
  run-specific records; verify their integrity; and update the archive and
  naming infrastructure so the accepted B3LYP calculation remains traceable
  independently of mutable working files.

- Starting state:
  B3LYP-COOH-GQD-001 had passed geometry optimization, frequency analysis,
  formal QC, and scientific acceptance.

  Accepted production working artifacts:

      archive/logs/cooh_gqd_b3lyp_optfreq_v01.log
      archive/chk/cooh_gqd_b3lyp_optfreq_v01.chk

  Accepted run:

      B3LYP-COOH-GQD-001

  Acceptance Git commit:

      0591f8a

- Commands / actions performed:
  Recorded SHA256 fingerprints of the accepted B3LYP working artifacts.

  Created immutable run-specific preservation copies using `cp -p`:

      archive/logs/cooh_gqd_b3lyp_optfreq_v01.run001.log
      archive/chk/cooh_gqd_b3lyp_optfreq_v01.run001.chk

  Verified the preservation copies against their source artifacts using
  SHA256 checksums.

  Updated `scripts/build_archive_manifest.sh` so:

      PM6 run-specific files map to PM6-COOH-GQD-###,
      B3LYP run-specific files map to B3LYP-COOH-GQD-###,
      and only immutable `.runNNN.*` scientific artifacts are inventoried.

  Mutable generic `.log` and `.chk` working/handoff files are therefore no
  longer treated as permanent archive records.

  Updated `docs/naming_conventions.md` so `B3LYP` is the canonical run-stage
  label for primary B3LYP-D3(BJ)/6-31G(d,p) optimization/frequency
  calculations.

  Regenerated:

      archive_manifest.tsv

  Performed Bash syntax validation:

      bash -n scripts/build_archive_manifest.sh

  Performed Git whitespace validation:

      git diff --check

  Performed full archive checksum verification:

      scripts/build_archive_manifest.sh --verify

- Files changed:
      archive_manifest.tsv
      docs/naming_conventions.md
      scripts/build_archive_manifest.sh
      LAB_JOURNAL.md

  Large Gaussian log/checkpoint preservation copies remain under `archive/`
  and are excluded from Git according to the established storage architecture.

- Job IDs / run IDs:
      RUN_ID: B3LYP-COOH-GQD-001
      PBS job: 7633495.maple
      execution host: cn045

- Validation performed:
  Source B3LYP log SHA256:

      bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

  Preserved run001 log SHA256:

      bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

  Source B3LYP checkpoint SHA256:

      b8d45cb64aaf8bb49d5140bf44167253859dfb65ed1dc740437b0fc79071ba88

  Preserved run001 checkpoint SHA256:

      b8d45cb64aaf8bb49d5140bf44167253859dfb65ed1dc740437b0fc79071ba88

  Source and preservation-copy hashes matched exactly.

  Archive manifest contains eight immutable run-specific scientific files:

      6 PM6 artifacts
      2 B3LYP artifacts

  B3LYP manifest records correctly map to:

      B3LYP-COOH-GQD-001

  Bash syntax validation:

      PASS

  Git whitespace validation:

      PASS

  Archive verification:

      PASS

- Result:
  The accepted B3LYP Gaussian log and checkpoint were preserved without
  alteration as immutable run-specific artifacts associated with
  B3LYP-COOH-GQD-001.

  The mutable generic working artifacts remain available for computational
  handoff while `.run001.*` artifacts preserve the accepted scientific result.

  The archive manifest now distinguishes permanent run-specific records from
  mutable working files.

- Problems encountered:
  The original archive-manifest logic assigned every `.runNNN` artifact to
  the PM6-COOH-GQD run family.

  The initial generalized manifest also inventoried mutable generic B3LYP
  working files, which appeared as UNASSIGNED.

  The naming-conventions document used `DFT` as the primary stage label even
  though the accepted production workflow used `B3LYP`.

  A Python cleanup command using `pathlib` failed because Maple's default
  `python` environment did not provide the `pathlib` module.

- Root cause:
  The original archive infrastructure was developed around the first PM6
  workflow before B3LYP production runs entered the pipeline.

  Generic Gaussian working artifacts and immutable run-specific artifacts had
  not yet been formally separated in the archive-manifest logic.

  The naming documentation predated adoption of the explicit B3LYP RUN_ID
  convention.

- Correction:
  Added explicit PM6 and B3LYP run-family mappings.

  Restricted permanent archive inventory to:

      *.runNNN.*

  Updated naming documentation so `B3LYP` is the canonical primary
  optimization/frequency stage label.

  Used a Perl-based text cleanup compatible with the Maple environment when
  the attempted Python `pathlib` method was unavailable.

- Why the correction was justified:
  Permanent archive records must have stable checksums and explicit RUN_ID
  associations.

  Mutable working and checkpoint handoff files may legitimately change during
  later calculations and therefore should not be treated as immutable
  archived records.

  The naming standard must match the RUN_ID convention actually used by
  accepted production calculations.

- Decision / advancement gate:
  PASS.

  B3LYP-COOH-GQD-001 has completed scientific acceptance and local
  reproducibility/archive closure.

  Its accepted Gaussian log and checkpoint now exist as immutable,
  checksum-verified run-specific artifacts.

  The local archive manifest correctly associates both artifacts with
  B3LYP-COOH-GQD-001 and passes full integrity verification.

  The workflow is cleared to advance beyond the COOH-GQD baseline and begin
  the next defined Phase I scientific calculation.

- Archive / checksum status:
  Permanent log:

      archive/logs/cooh_gqd_b3lyp_optfreq_v01.run001.log

  SHA256:

      bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

  Permanent checkpoint:

      archive/chk/cooh_gqd_b3lyp_optfreq_v01.run001.chk

  SHA256:

      b8d45cb64aaf8bb49d5140bf44167253859dfb65ed1dc740437b0fc79071ba88

  Local archive-manifest verification:

      PASS

- What remains:
  1. Commit Entry 005 together with the archive manifest, manifest-script
     correction, and naming-convention update.
  2. Synchronize the immutable B3LYP run artifacts with the Google Drive
     write-once archive if that transfer has not yet been completed.
  3. Generalize archive RUN_ID mapping further as additional systems and
     computational stages enter production.
  4. Determine the next Phase I production calculation.

- Next action:
  Commit and push the archive-closure documentation and infrastructure changes,
  then begin planning the next Phase I calculation from the accepted B3LYP
  COOH-GQD baseline.




### Entry 006 — 2026-09-13 — Phase I drug-set scope lock and Erlotinib structure-preparation preflight

- Scientific/build objective:
  Formally lock the Phase I anticancer drug set before tracked drug
  calculations begin and establish Erlotinib as the first drug system to enter
  structure preparation and PM6 pre-optimization.

- Starting state:
  The COOH-GQD baseline workflow had completed PM6 optimization, B3LYP
  optimization/frequency validation, scientific acceptance, provenance
  capture, and immutable archive closure.

  The computational workflow already specified the intended drug sequence:

      Erlotinib
      Gefitinib
      Venetoclax
      ABT-737

  However, `docs/scientific_scope.md` still listed:

      DRUG SET STATUS: PENDING FINAL SCOPE LOCK

  No tracked drug PM6 calculations had been launched.

  The structure directories contained no drug structures:

      structures/raw/.gitkeep
      structures/prepared/.gitkeep

- Commands / actions performed:
  Inspected all Phase I calculation directories and files.

  Confirmed that no existing Erlotinib, Gefitinib, Venetoclax, or ABT-737
  calculation files, Gaussian inputs, logs, checkpoints, provenance records,
  QC summaries, or archived drug runs existed.

  Inspected:

      config/systems.yml
      docs/computational_workflow.md
      docs/scientific_scope.md
      structures/raw/
      structures/prepared/

  Confirmed the configured Phase I drug set:

      Erlotinib — EGFR
      Gefitinib — EGFR
      Venetoclax (ABT-199) — Bcl-2
      ABT-737 — Bcl-2

  Confirmed the intended computational order:

      Erlotinib
      Gefitinib
      Venetoclax
      ABT-737

  Updated `docs/scientific_scope.md` so:

      DRUG SET STATUS: LOCKED

  Added explicit language requiring a documented scientific rationale and
  Git-tracked scope amendment for any later drug substitution, removal, or
  addition.

- Files changed:
      docs/scientific_scope.md
      LAB_JOURNAL.md

- Job IDs / run IDs:
  No Gaussian job was submitted during this entry.

  No drug RUN_ID was assigned yet.

- Validation performed:
  Confirmed the drug set matches `config/systems.yml`.

  Confirmed the locked set matches the sequence defined in
  `docs/computational_workflow.md`.

  Confirmed no drug structure files currently exist in:

      structures/raw/
      structures/prepared/

  Confirmed no pre-existing drug Gaussian input or output files are present
  in the Phase I calculation directories.

- Result:
  The Phase I drug set is now formally locked as:

      Erlotinib
      Gefitinib
      Venetoclax (ABT-199)
      ABT-737

  Erlotinib is confirmed as the first drug system to enter the tracked
  structure-preparation and computational workflow.

- Problems encountered:
  The drug systems were fully documented in configuration and workflow files,
  but the scientific-scope document remained in a provisional state.

  No drug source or prepared structures had yet been added to the repository.

- Root cause:
  The COOH-GQD baseline workflow was completed before activation of the drug
  branch of Phase I.

- Correction:
  Formally locked the existing four-drug Phase I set in
  `docs/scientific_scope.md`.

  Established Erlotinib as the first drug to enter structure acquisition,
  preparation, and PM6 pre-optimization.

- Why the correction was justified:
  The scope document explicitly required formal drug-set confirmation before
  tracked drug PM6 calculations were launched.

  Locking the drug set prevents silent scientific-scope drift after
  calculations begin and preserves traceability between the dissertation plan,
  repository configuration, and actual production jobs.

- Decision / advancement gate:
  PASS.

  The Phase I drug set is formally locked.

  Erlotinib is cleared to advance to source-structure acquisition and
  structure preparation.

  No PM6 production job should be submitted until the Erlotinib source
  structure, provenance, connectivity, charge, multiplicity, and prepared
  geometry have been validated.

- Archive / checksum status:
  Not applicable for a new drug calculation yet.

- What remains:
  1. Acquire the Erlotinib source structure from PubChem CID 176870.
  2. Preserve the original source structure under `structures/raw/`.
  3. Prepare and validate the structure under `structures/prepared/`.
  4. Confirm formula, atom count, charge, multiplicity, and connectivity.
  5. Build the Erlotinib PM6 Gaussian input.
  6. Assign the first Erlotinib PM6 RUN_ID.
  7. Commit all pre-submission provenance before launching Gaussian.

- Next action:
  Acquire and validate the Erlotinib source structure before creating its PM6
  production input.




### Entry 007 — 2026-09-17 — Erlotinib raw-source acquisition and validation

- Scientific/build objective:
  Acquire the canonical Erlotinib source structure, preserve it as an immutable
  provenance root, and validate molecular identity, composition, connectivity,
  charge consistency, and source-file integrity before structure preparation.

- Starting state:
  The Phase I drug set had been formally locked.

  Erlotinib was designated as the first drug system to enter the tracked
  Phase I structure-preparation and computational workflow.

  No Erlotinib source or prepared structures previously existed in the
  repository.

- Commands / actions performed:
  Downloaded the PubChem 3D SDF record for:

      Erlotinib
      PubChem CID 176870

  Source file:

      structures/raw/erlotinib_pubchem_cid176870_3d.sdf

  Recorded the SHA256 fingerprint.

  Inspected the SDF atom and bond blocks.

  Verified elemental composition directly from the atom block.

  Inspected charge-related records.

  Confirmed SDF termination and coordinate metadata.

  Performed an independent graph-connectivity check using Python.

  Counted bond orders and explicitly identified the triple bond.

  Checked for Open Babel on Maple; neither `obabel` nor `babel` was available
  in the login environment.

- Files changed:
      structures/raw/erlotinib_pubchem_cid176870_3d.sdf
      LAB_JOURNAL.md

- Job IDs / run IDs:
  No Gaussian job was submitted.

  No computational RUN_ID was assigned.

- Validation performed:
  PubChem CID:

      176870

  Formula from SDF atom block:

      C22H23N3O4

  Element counts:

      C = 22
      H = 23
      N = 3
      O = 4

  Total atoms:

      52

  Total bonds:

      54

  Bond-order distribution:

      single bonds = 45
      double bonds = 8
      triple bonds = 1

  Triple bond:

      atoms 28-29

  Graph-connectivity validation:

      connected atoms = 52
      connected components = 1
      isolated atoms = none

  Formal-charge validation:
      no `M  CHG` formal-charge record was observed.

  PubChem MMFF94 partial-charge data were present, but these represent
  atom-level partial charges rather than a nonzero formal molecular charge.

  SDF terminator:

      $$$$

  Raw source SHA256:

      9e776f75f2a17693890715f5df6e0569ae73b0c8ed3fa150d099f8f0a047e1dc

- Result:
  The raw PubChem Erlotinib structure is internally consistent with the
  intended neutral Erlotinib system.

  The molecular graph contains all 52 atoms in one connected component,
  contains no isolated atoms, and contains the expected single triple bond
  associated with the ethynyl functionality.

  The raw source file is accepted as the provenance root for the Erlotinib
  computational branch.

- Problems encountered:
  The initial PubChem download attempt was executed from the home directory
  rather than the repository root, so `structures/raw/` was not found.

  Open Babel was not available in the Maple login environment.

- Root cause:
  The first download command was run before changing into
  `~/gqd-dissertation`.

  Open Babel is not installed or exposed in the current Maple login PATH.

- Correction:
  Re-ran the PubChem download from the repository root.

  Used direct SDF inspection and a Python graph-connectivity check instead of
  Open Babel for raw-source validation.

- Why the correction was justified:
  Raw-source validation requires confirmation of identity, composition, and
  molecular connectivity, not a specific software package.

  The independent graph check verified one connected molecular component with
  the expected atom and bond counts, which was sufficient for the current
  source-validation gate.

- Decision / advancement gate:
  PASS.

  The Erlotinib raw-source structure is accepted as the immutable provenance
  root for the Erlotinib Phase I workflow.

  Erlotinib may advance to prepared-structure generation.

  No PM6 production job should be submitted until the prepared structure is
  generated, validated, and committed.

- Archive / checksum status:
  Raw source:

      structures/raw/erlotinib_pubchem_cid176870_3d.sdf

  SHA256:

      9e776f75f2a17693890715f5df6e0569ae73b0c8ed3fa150d099f8f0a047e1dc

  Git source commit:

      8027ea9

- What remains:
  1. Generate the prepared Erlotinib structure.
  2. Preserve the raw PubChem file unchanged.
  3. Validate the prepared structure against the raw source.
  4. Confirm formula, atom count, charge, multiplicity, and connectivity.
  5. Build the Erlotinib PM6 Gaussian input.
  6. Assign the first Erlotinib PM6 RUN_ID.
  7. Commit all pre-submission files before launching Gaussian.

- Next action:
  Create and validate the prepared Erlotinib structure under
  `structures/prepared/`.




### Entry 008 — 2026-09-18 — Erlotinib MMFF94 preparation and validation

- Scientific/build objective:
  Generate and validate the prepared Erlotinib geometry that will serve as the
  starting structure for tracked PM6 pre-optimization.

- Starting state:
  The validated raw Erlotinib PubChem structure had been preserved at:

      structures/raw/erlotinib_pubchem_cid176870_3d.sdf

  Raw-source Git commit:

      8027ea9

  Raw-source SHA256:

      9e776f75f2a17693890715f5df6e0569ae73b0c8ed3fa150d099f8f0a047e1dc

  The raw structure had passed identity, composition, connectivity, and
  source-integrity validation.

- Commands / actions performed:
  Loaded the Maple Open Babel module:

      module load obabel/3.1.1

  Verified the executable:

      /usr/local/apps/obabel-3.1.1/bin/obabel

  The executable reported:

      Open Babel 3.1.0 -- Jul 22 2021

  Verified that MMFF94 was available as a supported force field.

  Generated the prepared Erlotinib structure with MMFF94 minimization:

      obabel \
        structures/raw/erlotinib_pubchem_cid176870_3d.sdf \
        -O structures/prepared/erlotinib_mmff94_prep_v01.mol \
        --minimize \
        --ff MMFF94 \
        --steps 500

  Compared raw and prepared molecular identity using SMILES.

  Compared atom count, bond count, elemental composition, atom ordering,
  bond topology, coordinate displacement, and graph connectivity.

- Files changed:
      structures/prepared/erlotinib_mmff94_prep_v01.mol
      LAB_JOURNAL.md

- Job IDs / run IDs:
  No Gaussian job was submitted.

  No production RUN_ID was assigned during this entry.

- Validation performed:
  Prepared structure:

      structures/prepared/erlotinib_mmff94_prep_v01.mol

  Prepared SHA256:

      7342e15fce9c13a399dd6fa4b2bf14694011c708986a0a9bcdfc89886f34e701

  Prepared atom count:

      52

  Prepared bond count:

      54

  Element counts:

      C = 22
      H = 23
      N = 3
      O = 4

  Raw and prepared SMILES were identical:

      O(c1c(OCCOC)cc2ncnc(Nc3cc(ccc3)C#C)c2c1)CCOC

  Raw and prepared atom ordering:

      IDENTICAL

  Raw and prepared bond topology:

      IDENTICAL

  Same-index coordinate RMSD:

      0.039226 Å

  Prepared graph connectivity:

      connected atoms = 52
      connected components = 1
      isolated atoms = none

- Result:
  MMFF94 preparation changed the Erlotinib coordinates slightly without
  altering molecular identity, composition, atom ordering, or bond topology.

  The prepared structure remains one connected neutral Erlotinib molecule and
  is accepted as the starting geometry for PM6 pre-optimization.

- Problems encountered:
  Open Babel was initially thought to be unavailable because it was not present
  in the default Maple PATH.

- Root cause:
  Open Babel is provided through the Maple module system rather than the
  default login environment.

- Correction:
  Loaded:

      obabel/3.1.1

  The loaded executable reported Open Babel 3.1.0.

- Why the correction was justified:
  The canonical workflow specifies MMFF94 cleanup before PM6.

  Using the Maple Open Babel module keeps structure preparation reproducible
  while preserving the raw PubChem structure unchanged.

- Decision / advancement gate:
  PASS.

  The prepared Erlotinib geometry is accepted for PM6 input construction.

  The raw PubChem structure remains the immutable provenance root.

  PM6 input generation may proceed after the prepared structure and journal
  record are committed to Git.

- Archive / checksum status:
  Prepared structure:

      structures/prepared/erlotinib_mmff94_prep_v01.mol

  SHA256:

      7342e15fce9c13a399dd6fa4b2bf14694011c708986a0a9bcdfc89886f34e701

- What remains:
  1. Commit the prepared Erlotinib structure and Entry 008.
  2. Inspect the existing COOH-GQD PM6 input as the canonical template.
  3. Generate the Erlotinib PM6 Gaussian input.
  4. Assign RUN_ID PM6-ERLOTINIB-001.
  5. Validate charge, multiplicity, coordinates, atom count, and checkpoint path.
  6. Commit all pre-submission files before Gaussian submission.

- Next action:
  Commit the validated prepared Erlotinib structure and inspect the existing
  PM6 input template before constructing PM6-ERLOTINIB-001.




### Entry 009 — 2026-09-18 — PM6-ERLOTINIB-001 preflight and production-input lock

- Scientific/build objective:
  Construct and validate the first tracked Erlotinib PM6 production input,
  confirm that the proposed RUN_ID and output paths are unused, and lock the
  Gaussian input in Git before PBS submission.

- Starting state:
  The Erlotinib raw PubChem structure had passed identity and connectivity
  validation.

  The MMFF94-prepared Erlotinib structure had been accepted at:

      structures/prepared/erlotinib_mmff94_prep_v01.mol

  Prepared structure SHA256:

      7342e15fce9c13a399dd6fa4b2bf14694011c708986a0a9bcdfc89886f34e701

  Prepared-structure Git commit:

      af99947

  No tracked Erlotinib Gaussian calculation had yet been submitted.

- Commands / actions performed:
  Generated the Gaussian PM6 input directly from the validated prepared
  Erlotinib coordinates.

  Production input:

      calculations/phase1_dft/pm6/inputs/erlotinib_pm6_opt_v01.com

  Input header:

      %chk=archive/chk/erlotinib_pm6_opt_v01.chk
      %mem=8GB
      %nprocshared=8
      #p PM6 opt SCF=XQC

  Gaussian title:

      erlotinib PM6 pre-optimization | system=erlotinib charge=0 mult=1 | v01

  Charge and multiplicity:

      0 1

  Counted Gaussian coordinate records and elemental composition.

  Compared Gaussian coordinates directly against the prepared `.mol`
  structure.

  Checked for pre-existing Erlotinib RUN_ID records, checkpoints, logs,
  provenance files, and QC summaries.

- Files changed:
      calculations/phase1_dft/pm6/inputs/erlotinib_pm6_opt_v01.com
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Proposed RUN_ID:

      PM6-ERLOTINIB-001

  No PBS job submitted yet.

- Validation performed:
  Input atom count:

      52

  Element counts:

      C = 22
      H = 23
      N = 3
      O = 4

  Charge:

      0

  Multiplicity:

      1

  Prepared-structure atom count:

      52

  Gaussian-input atom count:

      52

  Element ordering:

      IDENTICAL

  Maximum coordinate difference between prepared structure and Gaussian input:

      0.0 Å

  Therefore, the Gaussian coordinate block is an exact transfer of the
  accepted prepared Erlotinib geometry.

  Proposed checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.chk

  Proposed output:

      archive/logs/erlotinib_pm6_opt_v01.log

  Existing PM6-ERLOTINIB RUN_ID records:

      NONE

  Existing Erlotinib PM6 checkpoint:

      NONE

  Existing Erlotinib PM6 log:

      NONE

  Existing PM6-ERLOTINIB-001 provenance:

      NONE

  Existing Erlotinib PM6 QC summary:

      NONE

  Input SHA256:

      004dda6b08e68e6cb97aa9b1e068b73ace5fe8ac76f19fcc0d008b8dfba5572b

- Result:
  The first Erlotinib PM6 Gaussian input was generated successfully from the
  accepted MMFF94-prepared structure.

  Molecular composition, atom ordering, coordinates, charge, multiplicity,
  checkpoint path, and output naming were validated.

  No existing Erlotinib PM6 artifacts or RUN_ID records conflict with the
  proposed production run.

- Problems encountered:
  None during PM6 input construction or collision checking.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  The Erlotinib PM6 production input is accepted for pre-submission Git
  locking.

  RUN_ID:

      PM6-ERLOTINIB-001

  may be used for the first tracked Erlotinib PM6 calculation.

  PBS submission must occur only after the input and this journal record are
  committed to Git so the production job can reference a fixed provenance
  commit.

- Archive / checksum status:
  Production input:

      calculations/phase1_dft/pm6/inputs/erlotinib_pm6_opt_v01.com

  Input SHA256:

      004dda6b08e68e6cb97aa9b1e068b73ace5fe8ac76f19fcc0d008b8dfba5572b

  No production log or checkpoint exists yet.

- What remains:
  1. Commit the Erlotinib PM6 production input and Entry 009.
  2. Record the resulting Git commit.
  3. Submit PM6-ERLOTINIB-001 through OpenPBS.
  4. Confirm job ID, execution host, provenance capture, and initial Gaussian
     parsing.
  5. Run the QC gate after job completion.
  6. Preserve accepted log/checkpoint as run-specific archive artifacts if the
     calculation passes.

- Next action:
  Commit the PM6 Erlotinib input and Entry 009, then submit
  PM6-ERLOTINIB-001.




### Entry 010 — 2026-09-18 — PM6-ERLOTINIB-001 completion, QC, and scientific acceptance

- Scientific/build objective:
  Evaluate the completed PM6-ERLOTINIB-001 production calculation, verify
  optimization success and provenance integrity, record the accepted PM6
  geometry handoff, and determine whether Erlotinib may advance to the B3LYP
  optimization/frequency stage.

- Starting state:
  PM6-ERLOTINIB-001 had been submitted from the validated MMFF94-prepared
  Erlotinib geometry.

  Production input:

      calculations/phase1_dft/pm6/inputs/erlotinib_pm6_opt_v01.com

  Production Git commit:

      f677160

  Input SHA256:

      004dda6b08e68e6cb97aa9b1e068b73ace5fe8ac76f19fcc0d008b8dfba5572b

- Commands / actions performed:
  Submitted the tracked PM6 Erlotinib calculation through OpenPBS.

  Confirmed production provenance capture.

  Inspected the completed Gaussian output.

  Verified Gaussian termination, geometry-optimization completion, and
  stationary-point detection.

  Inspected the formal QC summary.

  Recorded the final PM6 SCF value.

  Verified the production checkpoint and calculated its SHA256 checksum.

  Rebuilt the machine-generated run ledger using:

      scripts/build_run_log.sh --write

- Job IDs / run IDs:
      RUN_ID: PM6-ERLOTINIB-001
      PBS job: 7709167.maple
      execution host: cn037

- Validation performed:
  Gaussian build:

      g16-c01-avx2

  Gaussian termination:

      NORMAL

  Geometry optimization:

      COMPLETED

  Stationary point:

      FOUND

  System:

      atoms = 52
      charge = 0
      multiplicity = 1

  Gaussian exit:

      0

  QC exit:

      0

  QC status:

      PASS

  Production Git provenance:

      git_commit = f677160
      git_dirty = no

- Result:
  Final PM6 SCF value:

      E(RPM6) = -0.367805799799E-01 Hartree

  Gaussian CPU time:

      0 days 0 hours 7 minutes 38.2 seconds

  Gaussian elapsed time:

      0 days 0 hours 1 minute 27.6 seconds

  Output SHA256:

      9a8cf2d2cb6b8c30fd8844a3339d8b39e11d40d4d4cd8298195c49e84af7fcf4

  Checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

- Interpretation:
  The Erlotinib PM6 pre-optimization completed normally and reached a
  stationary optimized geometry.

  The PM6 calculation serves as a geometry-preparation step for subsequent
  B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimization and frequency analysis.

  The PM6 energy is retained for reproducibility and bookkeeping only. It is
  not comparable to the later DFT energies and will not enter binding-energy
  calculations.

- Problems encountered:
  During early monitoring, an incomplete `qstat -f` command was cancelled
  manually after Bash waited for continuation input.

  This did not affect the PBS job, which had already been submitted
  successfully and completed normally.

- Root cause:
  The shell continuation character was entered before the intended filtering
  command was completed.

- Correction:
  Cancelled only the unfinished interactive shell command with Ctrl+C.

  The active PBS job was not cancelled or altered.

- Why the correction was justified:
  The incomplete command existed only in the login shell and had no effect on
  PBS job 7709167.maple.

- Decision / advancement gate:
  PASS.

  PM6-ERLOTINIB-001 is accepted as the PM6-preoptimized Erlotinib geometry.

  The calculation satisfied the required PM6 advancement criteria:

      normal Gaussian termination,
      completed geometry optimization,
      stationary point found,
      Gaussian exit code = 0,
      QC exit code = 0,
      formal QC status = PASS,
      and complete Git-linked production provenance.

  Scientific status:

      ACCEPTED — PM6-ERLOTINIB-001

  Erlotinib is cleared to advance to the B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water optimization/frequency stage after permanent run-specific PM6
  archive preservation is completed.

- Archive / checksum status:
  Working production log:

      archive/logs/erlotinib_pm6_opt_v01.log

  Output SHA256:

      9a8cf2d2cb6b8c30fd8844a3339d8b39e11d40d4d4cd8298195c49e84af7fcf4

  Working production checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.chk

  Checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

  PERMANENT RUN-SPECIFIC ARCHIVE PRESERVATION PENDING.

- What remains:
  1. Commit the completed provenance, QC summary, run-log record, and this
     scientific-acceptance entry.
  2. Preserve the accepted PM6 log and checkpoint as immutable run001
     artifacts.
  3. Extend archive-manifest RUN_ID mapping to PM6-ERLOTINIB.
  4. Verify the updated archive manifest.
  5. Construct the Erlotinib B3LYP optimization/frequency input from the
     accepted PM6 checkpoint.

- Next action:
  Commit the PM6 Erlotinib scientific-acceptance record before performing
  permanent archive closure.




### Entry 011 — 2026-09-18 — PM6-ERLOTINIB-001 immutable archive closure

- Scientific/build objective:
  Preserve the accepted PM6-ERLOTINIB-001 production artifacts as immutable,
  run-specific archive copies and extend the archive manifest so the new
  Erlotinib artifacts resolve to their canonical RUN_ID.

- Starting state:
  PM6-ERLOTINIB-001 had passed scientific acceptance and was committed in:

      ca591f7

  Accepted working log:

      archive/logs/erlotinib_pm6_opt_v01.log

  Accepted working checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.chk

  Output SHA256:

      9a8cf2d2cb6b8c30fd8844a3339d8b39e11d40d4d4cd8298195c49e84af7fcf4

  Checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

- Commands / actions performed:
  Created immutable run-specific archive copies:

      archive/logs/erlotinib_pm6_opt_v01.run001.log
      archive/chk/erlotinib_pm6_opt_v01.run001.chk

  Verified that each immutable copy was byte-identical to its accepted
  working artifact using SHA256.

  Extended:

      scripts/build_archive_manifest.sh

  with Erlotinib PM6 RUN_ID mapping:

      erlotinib_pm6_* -> PM6-ERLOTINIB-${run_number}

  Rebuilt the archive manifest.

  Verified all immutable archive artifacts.

- Files changed:
      scripts/build_archive_manifest.sh
      archive_manifest.tsv
      LAB_JOURNAL.md

- Job IDs / run IDs:
      RUN_ID: PM6-ERLOTINIB-001
      PBS job: 7709167.maple

- Validation performed:
  Working log SHA256:

      9a8cf2d2cb6b8c30fd8844a3339d8b39e11d40d4d4cd8298195c49e84af7fcf4

  Immutable log SHA256:

      9a8cf2d2cb6b8c30fd8844a3339d8b39e11d40d4d4cd8298195c49e84af7fcf4

  Working checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

  Immutable checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

  Archive verification:

      PASSED

  Total immutable archive files verified:

      10

- Result:
  The PM6-ERLOTINIB-001 log and checkpoint have been preserved as immutable,
  run-specific archive artifacts.

  The archive manifest now resolves the Erlotinib PM6 run-specific artifacts
  to:

      PM6-ERLOTINIB-001

  without changing the existing COOH-GQD PM6 or B3LYP mappings.

- Problems encountered:
  An inspection command initially referenced:

      archive/manifest.tsv

  but the manifest builder writes:

      archive_manifest.tsv

  at the repository root.

- Root cause:
  The inspection command used an incorrect manifest path.

- Correction:
  Used the actual manifest filename:

      archive_manifest.tsv

- Why the correction was justified:
  The manifest builder itself completed successfully and explicitly reported:

      wrote archive_manifest.tsv (10 files)

  Archive verification also passed for all 10 files.

- Decision / advancement gate:
  PASS.

  PM6-ERLOTINIB-001 archive closure is complete.

  The accepted PM6 geometry and its provenance are permanently preserved.

  Erlotinib is cleared to advance to the B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water optimization/frequency stage.

- Archive / checksum status:
  IMMUTABLE ARCHIVE CLOSED.

  Log:

      archive/logs/erlotinib_pm6_opt_v01.run001.log

  Checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.run001.chk

  Archive manifest:

      archive_manifest.tsv

  Archive verification status:

      PASS

- What remains:
  1. Commit the archive-manifest update and Entry 011.
  2. Construct the Erlotinib B3LYP optimization/frequency input from the
     accepted PM6 checkpoint.
  3. Perform B3LYP preflight and lock the production input in Git before
     submission.

- Next action:
  Commit the PM6 Erlotinib archive closure, then begin construction of the
  Erlotinib B3LYP optimization/frequency production input.





### Entry 012 — 2026-09-19 — B3LYP-ERLOTINIB-001 preflight and production-input lock

- Scientific/build objective:
  Construct and validate the Erlotinib B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water optimization/frequency production input using the accepted
  immutable PM6 checkpoint as the starting geometry.

- Starting state:
  PM6-ERLOTINIB-001 had passed scientific acceptance and immutable archive
  closure.

  Accepted PM6 checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.run001.chk

  PM6 checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

  PM6 archive closure commit:

      396df99

- Commands / actions performed:
  Checked for existing B3LYP Erlotinib RUN_ID records, output logs,
  checkpoints, provenance files, and summaries.

  No collisions were found.

  Constructed:

      calculations/phase1_dft/b3lyp/inputs/erlotinib_b3lyp_optfreq_v01.com

  using the accepted COOH-GQD B3LYP production input as the canonical syntax
  template.

- Files changed:
      calculations/phase1_dft/b3lyp/inputs/erlotinib_b3lyp_optfreq_v01.com
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Proposed RUN_ID:

      B3LYP-ERLOTINIB-001

  No PBS job submitted yet.

- Validation performed:
  Source checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.run001.chk

  Source checkpoint SHA256:

      90d7869c00373ddae1b9921139d68f149410ed472a11d5671cace8ac3d3b309a

  New checkpoint:

      archive/chk/erlotinib_b3lyp_optfreq_v01.chk

  Route:

      #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check

  Memory:

      32GB

  Shared processors:

      16

  Charge:

      0

  Multiplicity:

      1

  Geometry source:

      accepted PM6 checkpoint via geom=check

  Input SHA256:

      10ad2235c7c2ab1a16007aca9fa63f6bdab137660db00b6301b8508e6cbe8fd6

  Existing B3LYP-ERLOTINIB RUN_ID records:

      NONE

  Existing Erlotinib B3LYP checkpoint:

      NONE

  Existing Erlotinib B3LYP log:

      NONE

- Result:
  The Erlotinib B3LYP optimization/frequency production input was constructed
  successfully from the immutable accepted PM6 checkpoint.

  The calculation follows the same validated B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water protocol used for the accepted COOH-GQD baseline.

- Problems encountered:
  None.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  B3LYP-ERLOTINIB-001 is approved for pre-submission Git locking.

  PBS submission must occur only after this input and journal record are
  committed so the production job can reference a fixed Git commit.

- Archive / checksum status:
  Source PM6 checkpoint is already preserved as an immutable run001 artifact.

  B3LYP production input SHA256:

      10ad2235c7c2ab1a16007aca9fa63f6bdab137660db00b6301b8508e6cbe8fd6

  No B3LYP production log or checkpoint exists yet.

- What remains:
  1. Commit the B3LYP Erlotinib production input and Entry 012.
  2. Record the resulting Git commit.
  3. Submit B3LYP-ERLOTINIB-001.
  4. Capture PBS job ID, node, Gaussian build, and production provenance.
  5. Evaluate optimization completion and frequency results after execution.

- Next action:
  Lock the B3LYP Erlotinib production input in Git before submission.


### Entry 013 — 2026-09-19 — B3LYP-ERLOTINIB-001 completion, frequency QC, and scientific acceptance

- Scientific/build objective:
  Evaluate the completed Erlotinib B3LYP-D3(BJ)/6-31G(d,p), SMD-water
  optimization/frequency calculation, verify that the optimized structure is
  a true minimum, confirm production provenance, and determine whether the
  B3LYP Erlotinib baseline may be scientifically accepted.

- Starting state:
  B3LYP-ERLOTINIB-001 had been submitted from the immutable accepted PM6
  checkpoint:

      archive/chk/erlotinib_pm6_opt_v01.run001.chk

  Production input:

      calculations/phase1_dft/b3lyp/inputs/erlotinib_b3lyp_optfreq_v01.com

  Production Git commit:

      1c91891

  Input SHA256:

      10ad2235c7c2ab1a16007aca9fa63f6bdab137660db00b6301b8508e6cbe8fd6

- Commands / actions performed:
  Inspected the completed Gaussian log and automated QC summary.

  Verified normal Gaussian termination.

  Verified completed geometry optimization and stationary-point detection.

  Counted all vibrational frequencies.

  Confirmed the expected 3N-6 vibrational mode count for a nonlinear
  52-atom system.

  Checked for imaginary frequencies.

  Extracted the final SCF energy, zero-point correction, Gibbs correction,
  and thermochemical energies.

  Verified the production checkpoint and calculated its SHA256 checksum.

  Rebuilt the machine run ledger using:

      scripts/build_run_log.sh --write

- Files changed:
      run_log.tsv
      LAB_JOURNAL.md

  Production provenance and QC files generated:

      calculations/phase1_dft/b3lyp/prov/B3LYP-ERLOTINIB-001.prov
      calculations/phase1_dft/b3lyp/summaries/erlotinib_b3lyp_optfreq_v01.summary.txt

- Job IDs / run IDs:
      RUN_ID: B3LYP-ERLOTINIB-001
      PBS job: 7709220.maple
      execution host: cn046

- Validation performed:
  Gaussian build:

      g16-c01-avx2

  Gaussian termination:

      NORMAL

  Geometry optimization:

      COMPLETED

  Stationary point:

      FOUND

  Gaussian exit:

      0

  QC exit:

      0

  QC status:

      PASS

  System:

      atoms = 52
      charge = 0
      multiplicity = 1

  Expected vibrational modes:

      3N - 6 = 150

  Observed vibrational modes:

      150

  Imaginary frequencies:

      0

  Lowest vibrational frequency:

      14.3361 cm^-1

  Production Git provenance:

      git_commit = 1c91891
      git_dirty = no

- Result:
  Final B3LYP electronic energy:

      E(RB3LYP) = -1317.40085224 Hartree

  Zero-point correction:

      0.420518 Hartree

  Thermal correction to Gibbs Free Energy:

      0.359949 Hartree

  Sum of electronic and zero-point energies:

      -1316.980334 Hartree

  Sum of electronic and thermal free energies:

      -1317.040903 Hartree

  Gaussian CPU time:

      0 days 4 hours 49 minutes 2.5 seconds

  Gaussian elapsed time:

      0 days 0 hours 18 minutes 11.8 seconds

  Output SHA256:

      042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Checkpoint SHA256:

      7b5414ef0a5ada369029e566a838758c1f7faaf68587bb53c2ab9fc4a610faf1

- Interpretation:
  B3LYP-ERLOTINIB-001 converged to a stationary structure with no imaginary
  vibrational frequencies.

  The exact expected number of vibrational modes was recovered:

      150 of 150

  with a lowest positive mode of:

      14.3361 cm^-1

  The absence of negative frequencies supports classification of the optimized
  structure as a local minimum on the B3LYP-D3(BJ)/6-31G(d,p), SMD-water
  potential-energy surface.

  The lowest mode is soft but positive. It does not invalidate the optimized
  minimum, although low-frequency vibrational modes should be treated with
  appropriate caution when interpreting harmonic thermochemical quantities.

- Problems encountered:
  None during production execution or scientific QC.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  B3LYP-ERLOTINIB-001 is scientifically accepted.

  Acceptance criteria satisfied:

      normal Gaussian termination,
      completed optimization,
      stationary point found,
      150 expected vibrational modes observed,
      zero imaginary frequencies,
      Gaussian exit code = 0,
      QC exit code = 0,
      QC status = PASS,
      and complete Git-linked production provenance.

  Scientific status:

      ACCEPTED — B3LYP-ERLOTINIB-001

  Erlotinib may advance to permanent run-specific archive closure.

- Archive / checksum status:
  Working production log:

      archive/logs/erlotinib_b3lyp_optfreq_v01.log

  Output SHA256:

      042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Working production checkpoint:

      archive/chk/erlotinib_b3lyp_optfreq_v01.chk

  Checkpoint SHA256:

      7b5414ef0a5ada369029e566a838758c1f7faaf68587bb53c2ab9fc4a610faf1

  PERMANENT RUN-SPECIFIC ARCHIVE PRESERVATION PENDING.

- What remains:
  1. Commit the completed provenance, QC summary, run-log record, and Entry 013.
  2. Preserve the accepted B3LYP log and checkpoint as immutable run001
     artifacts.
  3. Extend archive-manifest mapping for B3LYP-ERLOTINIB.
  4. Verify archive integrity.
  5. Continue to the next Phase I Erlotinib workflow stage after archive
     closure.

- Next action:
  Commit the B3LYP Erlotinib scientific-acceptance package before immutable
  archive closure.




### Entry 014 — 2026-09-19 — B3LYP-ERLOTINIB-001 immutable archive closure

- Scientific/build objective:
  Preserve the accepted B3LYP-ERLOTINIB-001 production artifacts as immutable,
  run-specific archive copies and extend archive-manifest mapping so the new
  Erlotinib B3LYP artifacts resolve to their canonical RUN_ID.

- Starting state:
  B3LYP-ERLOTINIB-001 had passed scientific acceptance and was committed in:

      bde18ac

  Accepted working log:

      archive/logs/erlotinib_b3lyp_optfreq_v01.log

  Accepted working checkpoint:

      archive/chk/erlotinib_b3lyp_optfreq_v01.chk

  Output SHA256:

      042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Checkpoint SHA256:

      7b5414ef0a5ada369029e566a838758c1f7faaf68587bb53c2ab9fc4a610faf1

- Commands / actions performed:
  Created immutable run-specific archive copies:

      archive/logs/erlotinib_b3lyp_optfreq_v01.run001.log
      archive/chk/erlotinib_b3lyp_optfreq_v01.run001.chk

  Verified that each immutable copy was byte-identical to its accepted
  working artifact using SHA256.

  Extended:

      scripts/build_archive_manifest.sh

  with Erlotinib B3LYP RUN_ID mapping:

      erlotinib_b3lyp_* -> B3LYP-ERLOTINIB-${run_number}

  Rebuilt the archive manifest.

  Verified all immutable archive artifacts.

- Files changed:
      scripts/build_archive_manifest.sh
      archive_manifest.tsv
      LAB_JOURNAL.md

- Job IDs / run IDs:
      RUN_ID: B3LYP-ERLOTINIB-001
      PBS job: 7709220.maple

- Validation performed:
  Working log SHA256:

      042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Immutable log SHA256:

      042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Working checkpoint SHA256:

      7b5414ef0a5ada369029e566a838758c1f7faaf68587bb53c2ab9fc4a610faf1

  Immutable checkpoint SHA256:

      7b5414ef0a5ada369029e566a838758c1f7faaf68587bb53c2ab9fc4a610faf1

  Archive verification:

      PASSED

  Total immutable archive files verified:

      12

  Manifest entries for both Erlotinib B3LYP run001 artifacts resolve to:

      B3LYP-ERLOTINIB-001

- Result:
  The B3LYP-ERLOTINIB-001 log and checkpoint have been preserved as immutable,
  run-specific archive artifacts.

  The archive manifest correctly records both files under the canonical
  B3LYP Erlotinib RUN_ID.

  Existing COOH-GQD and Erlotinib PM6 mappings remain intact.

- Problems encountered:
  None during this archive-closure stage.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  B3LYP-ERLOTINIB-001 archive closure is complete.

  The isolated-molecule Erlotinib PM6 -> B3LYP baseline is now scientifically
  accepted, reproducibly documented, and permanently archived.

- Archive / checksum status:
  IMMUTABLE ARCHIVE CLOSED.

  Log:

      archive/logs/erlotinib_b3lyp_optfreq_v01.run001.log

  Checkpoint:

      archive/chk/erlotinib_b3lyp_optfreq_v01.run001.chk

  Archive manifest:

      archive_manifest.tsv

  Archive verification status:

      PASS

- What remains:
  1. Commit the B3LYP Erlotinib archive closure.
  2. Determine the next Phase I Erlotinib stage according to the canonical
     computational workflow.
  3. Preserve the accepted B3LYP structure as the reference isolated-drug
     state for subsequent interaction calculations.

- Next action:
  Commit the B3LYP Erlotinib archive closure and inspect the canonical workflow
  before beginning the next Erlotinib calculation stage.



### Entry 015 — 2026-09-21 — Gefitinib raw PubChem source acquisition and validation

- Scientific/build objective:
  Acquire the canonical PubChem 3D structure for Gefitinib and validate its
  identity, elemental composition, connectivity, charge state, and suitability
  for reproducible molecular preparation.

- Starting state:
  Gefitinib is the second drug in the locked Phase I calculation order.

  Canonical system definition:

      PubChem CID: 123631
      target context: EGFR
      charge: 0
      multiplicity: 1

  No Gefitinib structure or calculation files existed in the repository before
  this acquisition step.

- Commands / actions performed:
  Downloaded the PubChem 3D SDF for CID 123631.

  Validated the structure using Open Babel and direct SDF parsing.

  Checked:
      molecular formula,
      atom count,
      bond count,
      elemental composition,
      molecular connectivity,
      isolated atoms,
      explicit SDF charge records,
      PubChem conformer metadata,
      and canonical molecular representation.

- Files changed:
      structures/raw/gefitinib_pubchem_cid123631_3d.sdf
      LAB_JOURNAL.md

- Job IDs / run IDs:
  No Gaussian RUN_ID assigned at this stage.

- Git commit:
  Pending.

- Validation performed:
  Raw source:

      PubChem CID 123631

  Molecular formula:

      C22H24ClFN4O3

  Atom count:

      55

  Bond count:

      58

  Element counts:

      C  = 22
      H  = 24
      Cl = 1
      F  = 1
      N  = 4
      O  = 3

  Connected components:

      1

  Component size:

      55 atoms

  Isolated atoms:

      none

  Explicit M CHG records:

      none

  Open Babel SMILES:

      Clc1cc(Nc2ncnc3c2cc(OCCCN2CCOCC2)c(OC)c3)ccc1F

  PubChem MMFF94 conformer energy:

      107.6811

  Raw SDF SHA256:

      b8602df6114c41ef4de41d73209befd7cd84ff0a7431292f718a615fef7d6de9

  Open Babel environment:

      module label: obabel/3.1.1
      executable: /usr/local/apps/obabel-3.1.1/bin/obabel
      reported version: Open Babel 3.1.0

- Result:
  The downloaded PubChem structure is internally consistent with Gefitinib,
  contains the expected 55 atoms and molecular formula C22H24ClFN4O3, consists
  of one connected molecular graph, and contains no isolated atoms or explicit
  formal-charge records.

- Problems encountered:
  None.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  The PubChem CID 123631 3D SDF is accepted as the immutable raw Gefitinib
  source structure.

  Gefitinib may advance to reproducible MMFF94 preparation.

- Archive / checksum status:
  Raw source retained at:

      structures/raw/gefitinib_pubchem_cid123631_3d.sdf

  SHA256:

      b8602df6114c41ef4de41d73209befd7cd84ff0a7431292f718a615fef7d6de9

- What remains:
  1. Commit the validated raw Gefitinib source.
  2. Generate the MMFF94-prepared Gefitinib structure.
  3. Validate atom order, connectivity, composition, and geometry preservation.
  4. Construct the Gefitinib PM6 Gaussian input only after preparation passes.

- Next action:
  Commit the accepted raw Gefitinib source and validation record.




### Entry 016 — 2026-09-21 — Gefitinib MMFF94 preparation and validation

- Scientific/build objective:
  Generate a reproducibly prepared Gefitinib geometry from the accepted raw
  PubChem structure using MMFF94 minimization and verify that molecular identity,
  atom ordering, composition, and bonding remain unchanged.

- Starting state:
  The accepted immutable raw Gefitinib source was:

      structures/raw/gefitinib_pubchem_cid123631_3d.sdf

  PubChem CID:

      123631

  Raw-source acceptance commit:

      3760ef3

  Raw-source SHA256:

      b8602df6114c41ef4de41d73209befd7cd84ff0a7431292f718a615fef7d6de9

- Commands / actions performed:
  Loaded the documented Open Babel Maple environment.

  Performed MMFF94 minimization using:

      obabel structures/raw/gefitinib_pubchem_cid123631_3d.sdf \
        -O structures/prepared/gefitinib_mmff94_prep_v01.mol \
        --minimize --ff MMFF94 --steps 500

  Compared raw and prepared structures using:
      atom count,
      atom ordering,
      bond topology,
      SMILES,
      and same-index Cartesian coordinate RMSD.

- Files changed:
      structures/prepared/gefitinib_mmff94_prep_v01.mol
      LAB_JOURNAL.md

- Job IDs / run IDs:
  No Gaussian RUN_ID assigned at this stage.

- Git commit:
  Pending.

- Validation performed:
  Raw atom count:

      55

  Prepared atom count:

      55

  Atom order identical:

      True

  Bond topology identical:

      True

  Raw SMILES:

      Clc1cc(Nc2ncnc3c2cc(OCCCN2CCOCC2)c(OC)c3)ccc1F

  Prepared SMILES:

      Clc1cc(Nc2ncnc3c2cc(OCCCN2CCOCC2)c(OC)c3)ccc1F

  Same-index coordinate RMSD:

      0.08239655994584419 Å

  Prepared structure SHA256:

      03d3b29cb3f71befd0671c12746b0dbc95f842a6b1308928aaf3fe4d76fba85c

  Open Babel environment:

      module label: obabel/3.1.1
      executable: /usr/local/apps/obabel-3.1.1/bin/obabel
      reported version: Open Babel 3.1.0

- Result:
  MMFF94 minimization produced a modest geometry relaxation while preserving
  the molecular identity, atom order, and complete bond topology of Gefitinib.

- Problems encountered:
  None.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  The prepared Gefitinib structure is accepted for Gaussian PM6 input
  construction.

- Archive / checksum status:
  Prepared structure:

      structures/prepared/gefitinib_mmff94_prep_v01.mol

  SHA256:

      03d3b29cb3f71befd0671c12746b0dbc95f842a6b1308928aaf3fe4d76fba85c

- What remains:
  1. Commit the validated prepared Gefitinib structure.
  2. Construct the Gefitinib PM6 Gaussian input.
  3. Validate exact coordinate transfer from the prepared MOL file.
  4. Lock the production input in Git before submission.

- Next action:
  Commit the validated Gefitinib MMFF94 preparation.


### Entry 017 — 2026-09-21 — Gefitinib PM6 production input construction and preflight lock

- Scientific/build objective:
  Construct the Gefitinib PM6 production input from the accepted MMFF94-prepared
  structure, verify exact coordinate transfer and production metadata, and
  confirm that the proposed RUN_ID and output paths are collision-free before
  submission.

- Starting state:
  Accepted prepared Gefitinib structure:

      structures/prepared/gefitinib_mmff94_prep_v01.mol

  Prepared-structure acceptance commit:

      5156176

  Prepared structure SHA256:

      03d3b29cb3f71befd0671c12746b0dbc95f842a6b1308928aaf3fe4d76fba85c

- Commands / actions performed:
  Generated the Gaussian PM6 input:

      calculations/phase1_dft/pm6/inputs/gefitinib_pm6_opt_v01.com

  using the accepted prepared MOL coordinates without atom reordering.

  Verified:
      Gaussian route,
      checkpoint path,
      memory,
      processor count,
      title,
      charge,
      multiplicity,
      atom count,
      atom order,
      exact coordinate transfer,
      input SHA256,
      RUN_ID collision status,
      and output-path collision status.

- Files changed:
      calculations/phase1_dft/pm6/inputs/gefitinib_pm6_opt_v01.com
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Proposed production RUN_ID:

      PM6-GEFITINIB-001

  PBS job:

      not yet submitted

- Git commit:
  Pending.

- Validation performed:
  Gaussian header:

      %chk=archive/chk/gefitinib_pm6_opt_v01.chk
      %mem=8GB
      %nprocshared=8
      #p PM6 opt SCF=XQC

  Title:

      gefitinib PM6 pre-optimization | system=gefitinib charge=0 mult=1 | v01

  Charge / multiplicity:

      0 1

  Prepared MOL atom count:

      55

  Gaussian input atom count:

      55

  Element order identical:

      True

  Maximum coordinate delta:

      0.0 Å

  Input SHA256:

      065ac1eea119603f167ab3f0e5dd820fb04ff88fde6fddad5c23058d59c5eb9c

  RUN_ID collision check:

      no existing PM6-GEFITINIB-001 records

  Working output collision check:

      no existing archive/logs/gefitinib_pm6_opt_v01.log
      no existing archive/chk/gefitinib_pm6_opt_v01.chk

- Result:
  The Gefitinib PM6 production input is internally consistent with the accepted
  prepared structure and is ready to be locked in Git before submission.

- Problems encountered:
  An initial Python input-generation command used f-string syntax unsupported by
  the Python version available on Maple.

- Root cause:
  The Maple Python interpreter does not support that f-string syntax.

- Correction:
  Replaced the f-string formatting with the older compatible .format() method
  and regenerated the input.

- Why the correction was justified:
  The failure occurred before successful file generation. The corrected script
  produced a 55-atom input with exact atom-order and coordinate preservation.

- Decision / advancement gate:
  PASS.

  The Gefitinib PM6 input is approved for production lock.

  Proposed production identifier:

      PM6-GEFITINIB-001

- Archive / checksum status:
  Production input:

      calculations/phase1_dft/pm6/inputs/gefitinib_pm6_opt_v01.com

  SHA256:

      065ac1eea119603f167ab3f0e5dd820fb04ff88fde6fddad5c23058d59c5eb9c

  No production log or checkpoint exists yet.

- What remains:
  1. Commit the PM6 production input and Entry 017.
  2. Verify clean Git state.
  3. Submit PM6-GEFITINIB-001.
  4. Capture PBS job ID and production provenance.
  5. Perform scientific acceptance after completion.

- Next action:
  Commit the Gefitinib PM6 production input before submission.




### Entry 018 — 2026-09-21 — PM6-GEFITINIB-001 completion and scientific acceptance

- Scientific/build objective:
  Evaluate the completed Gefitinib PM6 geometry optimization, confirm Gaussian
  and QC success, verify the production checkpoint and provenance, and determine
  whether the PM6 Gefitinib baseline may advance to B3LYP optimization.

- Starting state:
  Production input:

      calculations/phase1_dft/pm6/inputs/gefitinib_pm6_opt_v01.com

  Production RUN_ID:

      PM6-GEFITINIB-001

  Production Git commit:

      4356191

  Input SHA256:

      065ac1eea119603f167ab3f0e5dd820fb04ff88fde6fddad5c23058d59c5eb9c

- Commands / actions performed:
  Inspected the completed Gaussian provenance record, QC summary, optimization
  markers, production checkpoint, and run ledger.

  Rebuilt:

      run_log.tsv

  using:

      scripts/build_run_log.sh --write

- Files changed:
      run_log.tsv
      LAB_JOURNAL.md

  Production-generated records:

      calculations/phase1_dft/pm6/prov/PM6-GEFITINIB-001.prov
      calculations/phase1_dft/pm6/summaries/gefitinib_pm6_opt_v01.summary.txt

- Job IDs / run IDs:
      RUN_ID: PM6-GEFITINIB-001
      PBS job: 7712055.maple
      execution host: cn070

- Git commit:
      production input commit: 4356191
      acceptance commit: pending

- Validation performed:
  Gaussian build:

      g16-c01-avx2

  Charge / multiplicity:

      0 1

  Atom count:

      55

  Gaussian termination:

      NORMAL

  Optimization:

      COMPLETED

  Stationary point:

      FOUND

  Gaussian exit:

      0

  QC exit:

      0

  QC status:

      PASS

  Final PM6 SCF energy:

      -0.143959081671 Hartree

  Production Git provenance:

      git_commit = 4356191
      git_dirty = no

  Output SHA256:

      98369b71273ba9db221a7a02a3f55285240e2ccbb1de93041b1b48c66e7a1e68

  Checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

- Result:
  Gefitinib PM6 optimization completed successfully and produced a valid
  stationary geometry and checkpoint suitable for the B3LYP stage.

- Problems encountered:
  None during production execution or QC.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  PM6-GEFITINIB-001 is scientifically accepted.

  Gefitinib may advance to B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimization
  and frequency analysis after immutable PM6 archive closure.

- Archive / checksum status:
  Working log:

      archive/logs/gefitinib_pm6_opt_v01.log

  Log SHA256:

      98369b71273ba9db221a7a02a3f55285240e2ccbb1de93041b1b48c66e7a1e68

  Working checkpoint:

      archive/chk/gefitinib_pm6_opt_v01.chk

  Checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

  Permanent run-specific archive preservation pending.

- What remains:
  1. Commit the PM6 Gefitinib acceptance package.
  2. Preserve the accepted PM6 log and checkpoint as immutable run001 artifacts.
  3. Extend archive-manifest mapping for Gefitinib PM6.
  4. Verify archive integrity.
  5. Construct the Gefitinib B3LYP input from the immutable PM6 checkpoint.

- Next action:
  Commit the PM6 Gefitinib scientific-acceptance package before archive closure.



### Entry 019 — 2026-09-21 — PM6-GEFITINIB-001 immutable archive closure

- Scientific/build objective:
  Preserve the accepted PM6-GEFITINIB-001 production log and checkpoint as
  immutable run-specific archive artifacts and extend archive-manifest mapping
  so the Gefitinib PM6 files resolve to their canonical RUN_ID.

- Starting state:
  PM6-GEFITINIB-001 had passed scientific acceptance and was committed in:

      7a62911

  Accepted working log:

      archive/logs/gefitinib_pm6_opt_v01.log

  Accepted working checkpoint:

      archive/chk/gefitinib_pm6_opt_v01.chk

  Log SHA256:

      98369b71273ba9db221a7a02a3f55285240e2ccbb1de93041b1b48c66e7a1e68

  Checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

- Commands / actions performed:
  Created immutable run-specific copies:

      archive/logs/gefitinib_pm6_opt_v01.run001.log
      archive/chk/gefitinib_pm6_opt_v01.run001.chk

  Verified each immutable copy was byte-identical to the accepted working
  artifact using SHA256.

  Extended:

      scripts/build_archive_manifest.sh

  with Gefitinib PM6 mapping:

      gefitinib_pm6_* -> PM6-GEFITINIB-${run_number}

  Rebuilt:

      archive_manifest.tsv

  Verified the complete immutable archive.

- Files changed:
      scripts/build_archive_manifest.sh
      archive_manifest.tsv
      LAB_JOURNAL.md

- Job IDs / run IDs:
      RUN_ID: PM6-GEFITINIB-001
      PBS job: 7712055.maple

- Validation performed:
  Working log SHA256:

      98369b71273ba9db221a7a02a3f55285240e2ccbb1de93041b1b48c66e7a1e68

  Immutable log SHA256:

      98369b71273ba9db221a7a02a3f55285240e2ccbb1de93041b1b48c66e7a1e68

  Working checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

  Immutable checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

  Archive verification:

      PASSED

  Total immutable archive files verified:

      14

  Manifest entries for both Gefitinib PM6 run001 artifacts resolve to:

      PM6-GEFITINIB-001

- Result:
  PM6-GEFITINIB-001 has been preserved as a fully traceable immutable archive
  set.

  The archive manifest correctly records both the production log and checkpoint
  under the canonical Gefitinib PM6 RUN_ID.

- Problems encountered:
  None during archive closure.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  PM6-GEFITINIB-001 archive closure is complete.

  Gefitinib may advance to B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimization
  and frequency analysis using the immutable PM6 checkpoint.

- Archive / checksum status:
  IMMUTABLE ARCHIVE CLOSED.

  Log:

      archive/logs/gefitinib_pm6_opt_v01.run001.log

  Checkpoint:

      archive/chk/gefitinib_pm6_opt_v01.run001.chk

  Archive manifest:

      archive_manifest.tsv

  Archive verification:

      PASS

- What remains:
  1. Commit the Gefitinib PM6 archive closure.
  2. Construct the Gefitinib B3LYP input from the immutable PM6 checkpoint.
  3. Preflight and lock the B3LYP production input.
  4. Submit B3LYP-GEFITINIB-001.

- Next action:
  Commit the PM6 Gefitinib reproducibility archive closure.



### Entry 020 — 2026-09-21 — Gefitinib B3LYP input construction and preflight

- Scientific/build objective:
  Construct and validate the Gefitinib B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water optimization and frequency-analysis input from the accepted
  immutable PM6 checkpoint.

- Starting state:
  Gefitinib PM6 baseline had passed scientific acceptance and immutable
  archive closure.

  Accepted immutable PM6 checkpoint:

      archive/chk/gefitinib_pm6_opt_v01.run001.chk

  PM6 checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

  PM6 archive-closure commit:

      24dbd86

- Commands / actions performed:
  Constructed:

      calculations/phase1_dft/b3lyp/inputs/gefitinib_b3lyp_optfreq_v01.com

  using the accepted Erlotinib B3LYP input as the production-method template.

  The input reads geometry and wavefunction information from the immutable
  Gefitinib PM6 checkpoint using:

      %oldchk=archive/chk/gefitinib_pm6_opt_v01.run001.chk

  The B3LYP working checkpoint is:

      %chk=archive/chk/gefitinib_b3lyp_optfreq_v01.chk

- Files changed:
      calculations/phase1_dft/b3lyp/inputs/gefitinib_b3lyp_optfreq_v01.com
      LAB_JOURNAL.md

- Job IDs / run IDs:
      Planned RUN_ID: B3LYP-GEFITINIB-001

- Git commit:
      input lock commit: pending

- Validation performed:
  Gefitinib B3LYP input SHA256:

      8b54814e17859421125fcb4874f9e7ce0f8b66858ee8ea5f36d3db985a61342d

  Immutable PM6 source-checkpoint SHA256:

      4caf81939e1808f877c0360758b9274190af73655d69064d87fecda7bcaa2925

  Compared against accepted Erlotinib B3LYP input template.

  Validation results:

      template_lines = 10
      target_lines = 10
      route_identical = True
      memory_identical = True
      nproc_identical = True
      charge_mult_identical = True
      nonblank_lines_after_charge_mult = 0

  Route:

      #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check

  Resources encoded in Gaussian input:

      %mem=32GB
      %nprocshared=16

  Charge / multiplicity:

      0 1

  Collision preflight:
  No existing Gefitinib B3LYP working log or checkpoint was found.

  The existing occurrence of B3LYP-GEFITINIB-001 in LAB_JOURNAL.md is a
  previously documented planned future action and is not an executed-run
  record.

- Result:
  Gefitinib B3LYP production input is structurally consistent with the
  previously accepted B3LYP workflow and points to the correct immutable
  PM6 checkpoint.

- Problems encountered:
  None.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  The Gefitinib B3LYP input is approved for production locking in Git.

  Submission must occur only after the input and this journal entry are
  committed, pushed, and the repository is confirmed clean.

- Archive / checksum status:
  Source PM6 checkpoint is immutable and archive-verified.

  B3LYP output archive artifacts do not yet exist because the production run
  has not yet been submitted.

- What remains:
  1. Commit and push the validated Gefitinib B3LYP input.
  2. Confirm repository synchronization and clean state.
  3. Assign production RUN_ID B3LYP-GEFITINIB-001.
  4. Submit the production calculation.
  5. Validate optimization, frequencies, and thermochemistry after completion.

- Next action:
  Lock the Gefitinib B3LYP production input in Git.




### Entry 021 — 2026-09-21 — B3LYP-GEFITINIB-001 completion and scientific acceptance

- Scientific/build objective:
  Evaluate the completed Gefitinib B3LYP-D3(BJ)/6-31G(d,p),
  SMD-water optimization and frequency analysis and determine whether the
  optimized isolated-drug structure satisfies the Phase I acceptance criteria.

- Starting state:
  Production input:

      calculations/phase1_dft/b3lyp/inputs/gefitinib_b3lyp_optfreq_v01.com

  Production RUN_ID:

      B3LYP-GEFITINIB-001

  Production Git commit:

      58199fe

  Input SHA256:

      8b54814e17859421125fcb4874f9e7ce0f8b66858ee8ea5f36d3db985a61342d

- Commands / actions performed:
  Inspected the production provenance, QC summary, Gaussian optimization
  markers, vibrational frequencies, thermochemistry, and B3LYP checkpoint.

  Counted all reported vibrational frequencies programmatically and checked
  for negative frequencies.

- Files changed:
      run_log.tsv
      LAB_JOURNAL.md

  Production-generated records:

      calculations/phase1_dft/b3lyp/prov/B3LYP-GEFITINIB-001.prov
      calculations/phase1_dft/b3lyp/summaries/gefitinib_b3lyp_optfreq_v01.summary.txt

- Job IDs / run IDs:
      RUN_ID: B3LYP-GEFITINIB-001
      PBS job: 7712077.maple
      execution host: cn136

- Git commit:
      production input commit: 58199fe
      acceptance commit: pending

- Validation performed:
  Gaussian build:

      g16-c01-avx2

  Charge / multiplicity:

      0 1

  Atom count:

      55

  Gaussian termination:

      NORMAL

  Optimization:

      COMPLETED

  Stationary point:

      FOUND

  Expected vibrational modes for nonlinear 55-atom molecule:

      3N - 6 = 159

  Observed frequencies:

      159

  Imaginary frequencies:

      0

  Lowest frequency:

      15.9122 cm^-1

  Highest frequency:

      3643.7339 cm^-1

  Final B3LYP SCF energy:

      -1857.65516482 Hartree

  Zero-point correction:

      0.443494 Hartree

  Thermal correction to Gibbs Free Energy:

      0.382699 Hartree

  Sum of electronic and zero-point Energies:

      -1857.211671 Hartree

  Gibbs free energy:

      -1857.272466 Hartree

  Gaussian exit:

      0

  QC exit:

      0

  QC status:

      PASS

  Production Git provenance:

      git_commit = 58199fe
      git_dirty = no

  Output SHA256:

      ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5

  Checkpoint SHA256:

      e25c56576ab5bdfad14b8fd215c0005f8137ec767932f69007a2487e5fe7082d

- Result:
  Gefitinib B3LYP optimization and frequency analysis completed successfully.

  The optimized structure is a stationary point with no imaginary
  frequencies and therefore satisfies the isolated-species minimum-energy
  acceptance criterion for this stage.

- Problems encountered:
  None during production execution or scientific QC.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  B3LYP-GEFITINIB-001 is scientifically accepted.

  The isolated Gefitinib B3LYP baseline is complete and may be preserved as
  immutable archive artifacts.

- Archive / checksum status:
  Working log:

      archive/logs/gefitinib_b3lyp_optfreq_v01.log

  Log SHA256:

      ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5

  Working checkpoint:

      archive/chk/gefitinib_b3lyp_optfreq_v01.chk

  Checkpoint SHA256:

      e25c56576ab5bdfad14b8fd215c0005f8137ec767932f69007a2487e5fe7082d

  Permanent run-specific archive preservation pending.

- What remains:
  1. Rebuild run_log.tsv.
  2. Commit the Gefitinib B3LYP acceptance package.
  3. Create immutable run001 B3LYP log and checkpoint copies.
  4. Extend archive-manifest mapping for Gefitinib B3LYP.
  5. Verify the complete archive.
  6. Advance to the next isolated drug baseline after archive closure.

- Next action:
  Rebuild the run ledger and commit the B3LYP Gefitinib scientific-acceptance package.




### Entry 022 — 2026-09-21 — B3LYP-GEFITINIB-001 immutable archive closure

- Scientific/build objective:
  Preserve the accepted B3LYP-GEFITINIB-001 production log and checkpoint as
  immutable run-specific artifacts and extend archive-manifest mapping so the
  Gefitinib B3LYP files resolve to their canonical RUN_ID.

- Starting state:
  B3LYP-GEFITINIB-001 had passed scientific acceptance and was committed in:

      16eaf1d

  Accepted working log:

      archive/logs/gefitinib_b3lyp_optfreq_v01.log

  Accepted working checkpoint:

      archive/chk/gefitinib_b3lyp_optfreq_v01.chk

  Log SHA256:

      ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5

  Checkpoint SHA256:

      e25c56576ab5bdfad14b8fd215c0005f8137ec767932f69007a2487e5fe7082d

- Commands / actions performed:
  Created immutable run-specific copies:

      archive/logs/gefitinib_b3lyp_optfreq_v01.run001.log
      archive/chk/gefitinib_b3lyp_optfreq_v01.run001.chk

  Verified each immutable copy was byte-identical to the accepted working
  artifact using SHA256.

  Extended:

      scripts/build_archive_manifest.sh

  with Gefitinib B3LYP mapping:

      gefitinib_b3lyp_* -> B3LYP-GEFITINIB-${run_number}

  Rebuilt:

      archive_manifest.tsv

  Verified the complete immutable archive.

- Files changed:
      scripts/build_archive_manifest.sh
      archive_manifest.tsv
      LAB_JOURNAL.md

- Job IDs / run IDs:
      RUN_ID: B3LYP-GEFITINIB-001
      PBS job: 7712077.maple

- Git commit:
      scientific acceptance commit: 16eaf1d
      archive closure commit: pending

- Validation performed:
  Working log SHA256:

      ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5

  Immutable log SHA256:

      ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5

  Working checkpoint SHA256:

      e25c56576ab5bdfad14b8fd215c0005f8137ec767932f69007a2487e5fe7082d

  Immutable checkpoint SHA256:

      e25c56576ab5bdfad14b8fd215c0005f8137ec767932f69007a2487e5fe7082d

  Archive verification:

      PASSED

  Total immutable archive files verified:

      16

  Manifest entries for both Gefitinib B3LYP run001 artifacts resolve to:

      B3LYP-GEFITINIB-001

- Result:
  B3LYP-GEFITINIB-001 has been preserved as a fully traceable immutable archive
  set.

  The archive manifest correctly records both the production log and checkpoint
  under the canonical Gefitinib B3LYP RUN_ID.

- Problems encountered:
  None during archive closure.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  B3LYP-GEFITINIB-001 archive closure is complete.

  The Gefitinib isolated-species baseline is now fully closed.

- Archive / checksum status:
  IMMUTABLE ARCHIVE CLOSED.

  Log:

      archive/logs/gefitinib_b3lyp_optfreq_v01.run001.log

  Checkpoint:

      archive/chk/gefitinib_b3lyp_optfreq_v01.run001.chk

  Archive manifest:

      archive_manifest.tsv

  Archive verification:

      PASS

- What remains:
  1. Commit the Gefitinib B3LYP archive closure.
  2. Begin the next isolated-drug baseline.
  3. Prepare Venetoclax raw PubChem structure.
  4. Continue the same raw -> MMFF94 -> PM6 -> B3LYP acceptance workflow.

- Next action:
  Commit the B3LYP Gefitinib reproducibility archive closure.



### Entry 023 — 2026-09-21 — Venetoclax raw-source acceptance and 3D source limitation

- Scientific/build objective:
  Acquire and validate an authoritative raw Venetoclax molecular structure
  suitable for reproducible preparation of the isolated-drug baseline.

- Starting state:
  Locked drug scope identifies:

      Venetoclax
      PubChem CID: 49846579
      target: Bcl-2
      charge: 0
      multiplicity: 1

  The established isolated-drug workflow normally begins from a PubChem
  3D structure when available.

- Commands / actions performed:
  Attempted to retrieve a PubChem 3D SDF using PUG-REST.

  The request returned an 82-byte error response rather than a molecular
  structure:

      Status: 404
      Code: PUGREST.NotFound
      Message: No records found for the given CID(s)

  Open Babel rejected the file because it contained no valid MDL atom/bond
  block.

  The failed artifact was deleted.

  Retrieved the PubChem 2D SDF instead:

      structures/raw/venetoclax_pubchem_cid49846579_2d.sdf

  Performed structural validation using Open Babel and direct SDF parsing.

- Files changed:
      structures/raw/venetoclax_pubchem_cid49846579_2d.sdf
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Not applicable. This is a structure-preparation stage.

- Git commit:
      raw-source acceptance commit: pending

- Validation performed:
  PubChem CID:

      49846579

  Molecular formula:

      C45H50ClN7O7S

  Exact mass:

      867.3180958

  Molecular weight:

      868.4

  Atom count:

      111

  Heavy-atom count:

      61

  Bond count:

      118

  Element counts:

      C45
      H50
      Cl1
      N7
      O7
      S1

  Connected components:

      1

  Component size:

      111

  Isolated atoms:

      0

  Bond orders:

      single: 100
      double: 18

  Rotatable bonds reported by PubChem:

      12

  Total molecular charge:

      0

  Explicit SDF charge record:

      M  CHG  2   8  -1  14   1

  This corresponds to an internal charge-separated representation while the
  complete molecular system remains neutral.

  PubChem stereochemistry metadata:

      defined atom stereo: 0
      undefined atom stereo: 0
      defined bond stereo: 0
      undefined bond stereo: 0

  Coordinate validation:

      all_z_zero = True

  Therefore the accepted PubChem file is an explicitly 2D molecular
  representation and not a previously generated 3D conformer.

  PubChem InChIKey:

      LQBVNQSMGBZMKD-UHFFFAOYSA-N

  Accepted raw-file SHA256:

      9dff3ed26809ef2ebe54b2260e188e7fd2383f74fdbfd99137a91eecfe68bf04

- Result:
  The PubChem 2D record is chemically coherent and suitable as the
  authoritative molecular-graph source for Venetoclax.

  Connectivity, elemental composition, formal charge, component count,
  and database identity are internally consistent.

- Problems encountered:
  1. PubChem did not return a usable 3D SDF for CID 49846579 through the
     attempted PUG-REST 3D request.

  2. Two separate downloads of the valid PubChem 2D record produced different
     byte-level SHA256 hashes.

- Root cause:
  Problem 1:
  A PubChem 3D record was not available through the attempted retrieval route.

  Problem 2:
  The generated OEChem SDF header contains a time-dependent generation string.
  The observed files remained chemically equivalent but were not
  byte-for-byte identical.

- Correction:
  Deleted the invalid 3D-response artifact.

  Adopted the authoritative PubChem 2D record as the raw molecular source.

  Selected and preserved one exact downloaded 2D instance with SHA256:

      9dff3ed26809ef2ebe54b2260e188e7fd2383f74fdbfd99137a91eecfe68bf04

- Why the correction was justified:
  The 2D record preserves the required molecular identity, atoms, bonds,
  bond orders, formal-charge representation, and PubChem metadata.

  Reproducible 3D coordinates can therefore be generated downstream from
  this locked molecular graph rather than relying on an unavailable database
  conformer.

- Decision / advancement gate:
  PASS.

  The PubChem 2D Venetoclax structure is accepted as the authoritative raw
  source.

  The molecule may advance to a separately documented reproducible
  2D-to-3D conformer-generation stage.

  No PM6 calculation will be started until the generated 3D structure has
  passed connectivity, composition, charge, and geometry validation.

- Archive / checksum status:
  Raw source accepted:

      structures/raw/venetoclax_pubchem_cid49846579_2d.sdf

  SHA256:

      9dff3ed26809ef2ebe54b2260e188e7fd2383f74fdbfd99137a91eecfe68bf04

- What remains:
  1. Commit and push the accepted raw PubChem 2D record.
  2. Design a reproducible Venetoclax 2D-to-3D conformer-generation protocol.
  3. Generate one or more candidate 3D conformers.
  4. Perform MMFF94 preparation/conformer evaluation.
  5. Validate connectivity and charge against the accepted raw source.
  6. Select and document the production starting conformer before PM6.

- Next action:
  Lock the accepted Venetoclax raw PubChem 2D source in Git.



### Entry 024 — 2026-09-22 — Venetoclax reproducible 3D conformer generation and MMFF94 selection

- Scientific/build objective:
  Generate and validate a reproducible three-dimensional starting structure
  for Venetoclax from the accepted PubChem 2D molecular graph.

- Starting state:
  Accepted raw source:

      structures/raw/venetoclax_pubchem_cid49846579_2d.sdf

  PubChem CID:

      49846579

  Formula:

      C45H50ClN7O7S

  Charge:

      0

  Raw-source commit:

      03fed70

  PubChem did not provide a usable 3D SDF through the attempted PUG-REST
  retrieval, so a reproducible 2D-to-3D procedure was required.

- Commands / actions performed:
  Evaluated the available Maple molecular-preparation environment.

  Available Open Babel installation:

      module: obabel/3.1.1
      executable: /usr/local/apps/obabel-3.1.1/bin/obabel
      reported version: Open Babel 3.1.0

  Open Babel provided gen3D and MMFF94 but did not expose the separate
  conformer or Confab operation plugins in the installed build.

  Existing Python virtual environment:

      /ddnlus/r2751/.venvs/gqd/bin/python
      Python 3.11.3

  Installed the pinned package:

      rdkit==2024.3.2

  No existing packages required replacement during installation.

  Created:

      scripts/prepare_venetoclax_rdkit.py

  The production preparation protocol used:

      RDKit 2024.03.2
      ETKDGv3
      100 requested conformers
      random seed 20260922
      prune RMS threshold 0.75 Å
      small-ring torsions enabled
      macrocycle torsions enabled
      chirality enforcement enabled
      one thread
      MMFF94 optimization
      maximum 2000 optimization iterations

  The lowest-energy converged structure identified within the sampled
  ensemble was selected as the production starting conformer.

- Files changed:
      scripts/prepare_venetoclax_rdkit.py
      structures/prepared/venetoclax_rdkit_mmff94_prep_v01.sdf
      structures/prepared/venetoclax_rdkit_mmff94_prep_v01.energies.tsv
      environments/venetoclax_rdkit_2024.03.2.freeze.txt
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Not applicable. Structure-preparation stage.

- Git commit:
  Pending.

- Validation performed:
  Conformers requested:

      100

  Conformers generated:

      100

  MMFF94-converged conformers:

      100

  Nonconverged conformers:

      0

  MMFF status codes:

      0 for all 100 conformers

  MMFF94 parameter coverage:

      complete

  Selected conformer:

      conformer 24

  Selected MMFF94 energy:

      124.035453 kcal/mol

  Energy range of sampled ensemble:

      124.035453 to 154.116621 kcal/mol

  Conformers within 5 kcal/mol of selected minimum:

      6

  Conformers within 10 kcal/mol:

      19

  Molecular identity validation:

      raw formula:      C45H50ClN7O7S
      prepared formula: C45H50ClN7O7S

      raw charge:       0
      prepared charge:  0

      raw heavy atoms:      61
      prepared heavy atoms: 61
      prepared total atoms: 111

      canonical SMILES match: True

      raw InChIKey:
      LQBVNQSMGBZMKD-UHFFFAOYSA-N

      prepared InChIKey:
      LQBVNQSMGBZMKD-UHFFFAOYSA-N

      InChIKey match: True

  Geometry validation:

      conformer_is_3D = True
      finite_coordinates = True
      atoms_with_nonzero_z = 111
      minimum bonded distance = 1.010150 Å
      maximum bonded distance = 1.776597 Å

  Reproducibility validation:
  The production script was rerun using the same pinned environment,
  random seed, and single-thread settings.

  The regenerated SDF and energy-ranking table were byte-for-byte
  identical to the preceding production run.

- Result:
  PASS.

  A chemically consistent, reproducible 3D Venetoclax starting structure
  was generated from the accepted PubChem 2D molecular graph.

  The selected structure is conformer 24, the lowest-MMFF94-energy
  conformer identified within the sampled 100-member ETKDGv3 ensemble.

- Problems encountered:
  PubChem did not supply a usable 3D SDF through the attempted retrieval.

  The installed Maple Open Babel build did not expose dedicated conformer
  or Confab operation plugins.

  RDKit was initially unavailable in both the system Python environment and
  the existing project virtual environment.

- Root cause:
  The available database and Maple software environment did not provide a
  suitable pre-generated conformer ensemble for Venetoclax.

- Correction:
  Installed a pinned RDKit release inside the isolated existing GQD Python
  virtual environment and implemented a version-controlled ETKDGv3/MMFF94
  conformer-generation workflow.

- Why the correction was justified:
  Venetoclax contains 12 rotatable bonds and is substantially more
  conformationally flexible than Erlotinib or Gefitinib.

  Generating and ranking an explicit conformer ensemble provides a more
  defensible starting geometry than accepting a single arbitrary 3D build.

  Molecular identity, charge, formula, connectivity, force-field coverage,
  geometry, convergence, and reproducibility were independently validated.

- Decision / advancement gate:
  PASS.

  The selected Venetoclax structure is accepted as the production
  pre-quantum starting geometry.

  It may advance to PM6 geometry optimization.

  The selected structure must be described as the lowest-energy conformer
  identified within the sampled ETKDGv3/MMFF94 ensemble, not as a proven
  global conformational minimum.

- Archive / checksum status:
  Production hashes to be recorded from final checksum output before commit.

- What remains:
  1. Record final checksums.
  2. Commit and push the reproducible preparation package.
  3. Construct the Venetoclax PM6 Gaussian input.
  4. Validate coordinate transfer, charge, multiplicity, and atom count.
  5. Lock the PM6 input before submission.

- Next action:
  Lock the accepted Venetoclax conformer-preparation package in Git.



### Entry 025 — 2026-09-22 — Venetoclax PM6 input construction and validation

- Scientific/build objective:
  Construct and validate the Gaussian PM6 geometry-optimization input for
  isolated Venetoclax using the accepted RDKit ETKDGv3/MMFF94 production
  conformer.

- Starting state:
  Accepted prepared structure:

      structures/prepared/venetoclax_rdkit_mmff94_prep_v01.sdf

  Preparation commit:

      16fef56

  Molecular formula:

      C45H50ClN7O7S

  Total atoms:

      111

  Charge:

      0

  Multiplicity:

      1

  Selected prepared conformer:

      conformer 24

  MMFF94 energy:

      124.035453 kcal/mol

- Commands / actions performed:
  Generated the Gaussian PM6 input programmatically from the accepted
  prepared SDF without manual coordinate copying.

  Created:

      calculations/phase1_dft/pm6/inputs/venetoclax_pm6_opt_v01.com

  Gaussian route:

      #p PM6 opt SCF=XQC

  Resource directives:

      %mem=32GB
      %nprocshared=16

  Checkpoint:

      archive/chk/venetoclax_pm6_opt_v01.chk

- Files changed:
      calculations/phase1_dft/pm6/inputs/venetoclax_pm6_opt_v01.com
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Planned production run:

      PM6-VENETOCLAX-001

- Git commit:
  Pending input-lock commit.

- Validation performed:
  Prepared SDF atom count:

      111

  Gaussian input atom count:

      111

  Element/order comparison:

      PASS

  Maximum coordinate-transfer deviation:

      0.000000000000 Å

  Route validation:

      PASS

  Checkpoint directive validation:

      PASS

  Memory directive validation:

      PASS

  Processor directive validation:

      PASS

  Charge/multiplicity validation:

      PASS

  Gaussian charge and multiplicity:

      0 1

- Result:
  PASS.

  The PM6 input reproduces the accepted prepared Venetoclax coordinates
  exactly and preserves atom identity and ordering.

- Problems encountered:
  None during PM6 input construction.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS.

  The Venetoclax PM6 input is accepted for production submission.

  No production job should be submitted from any modified input unless a
  new checksum and validation record are created.

- Archive / checksum status:
  Final PM6 input SHA256:

      <INSERT FINAL SHA256>

- What remains:
  1. Record final input checksum.
  2. Commit and push the locked PM6 input.
  3. Submit PM6-VENETOCLAX-001.
  4. Record PBS job ID, host, Git commit, and working-tree state.
  5. Validate Gaussian termination and optimization completion.
  6. Archive immutable log/checkpoint outputs after acceptance.

- Next action:
  Lock the validated Venetoclax PM6 input in Git before production submission.



### Entry 026 — 2026-09-22 — Venetoclax PM6 production acceptance
- Scientific/build objective:
  Validate and formally accept the production PM6 geometry optimization for isolated Venetoclax prior to advancement to the B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency stage.
- Starting state:
  Venetoclax PM6 input was locked at Git commit 395a72b with SHA256 98494cb1dc1e9608909aa689259911da18f92bde5cf83104f9c7157e1a0bb2ec. The input contained 111 atoms transferred exactly from the accepted RDKit ETKDGv3/MMFF94 prepared conformer.
- Commands / actions performed:
  Submitted PM6-VENETOCLAX-001 through scripts/run_gaussian.pbs on Maple. Monitored PBS execution, Gaussian log development, checkpoint generation, optimization convergence, provenance output, QC summary, and ledger entry.
- Files changed:
  run_log.tsv
  calculations/phase1_dft/pm6/prov/PM6-VENETOCLAX-001.prov
  calculations/phase1_dft/pm6/summaries/venetoclax_pm6_opt_v01.summary.txt
  LAB_JOURNAL.md
- Job IDs / run IDs:
  RUN_ID: PM6-VENETOCLAX-001
  PBS: 7727742.maple
  Execution host: cn044
- Git commit:
  Production input commit: 395a72b
- Validation performed:
  Gaussian 16 C.01 terminated normally.
  Optimization completed.
  Stationary point found.
  Final convergence criteria: Maximum Force YES; RMS Force YES; Maximum Displacement YES; RMS Displacement YES.
  QC status PASS.
  Charge 0; multiplicity 1.
  Atom count 111.
  Final PM6 SCF energy: -0.188235089884 Hartree.
  Gaussian CPU time: 5 h 20 min 28.9 s.
  Elapsed time: 41 min 26.7 s.
  Gaussian exit code 0.
  QC exit code 0.
- Result:
  PM6-VENETOCLAX-001 passed the scientific and reproducibility acceptance criteria and is accepted as the isolated Venetoclax PM6 baseline geometry.
- Problems encountered:
  The production wrapper generated the provenance and QC summary but did not automatically append the run to run_log.tsv. During manual ledger entry, the row was accidentally appended twice.
- Root cause:
  The ledger update required manual completion after the production run, and the append command was executed twice.
- Correction:
  Added the verified 14-column PM6-VENETOCLAX-001 row to run_log.tsv and removed the duplicate while retaining one validated entry.
- Why the correction was justified:
  The surviving ledger row matches the verified provenance file, QC summary, Gaussian log, production Git commit, PBS metadata, SCF energy, and SHA256 checksum.
- Decision / advancement gate:
  PASS. Venetoclax PM6 geometry is accepted. Advance only after immutable run001 archive copies and manifest verification are completed. B3LYP input construction remains blocked until archive closure.
- Archive / checksum status:
  Working log SHA256:
  2bb87bd1095aa149bcf472299ad4ce2596d448ac97bdc9ca9879ca445326f335

  Working checkpoint SHA256:
  7435d942b3f2124eb72099430c77a57c839b35c571a79bcb55a62258e0a0837f

  Immutable run001 copies not yet created.
- What remains:
  Create immutable Venetoclax PM6 .run001.log and .run001.chk copies, add archive-manifest mapping, rebuild and verify archive_manifest.tsv, commit archive closure, then construct the Venetoclax B3LYP input.
- Next action:
  Stage and commit the PM6 acceptance metadata and journal entry, then close the immutable PM6 archive.



### Entry 027 — 2026-09-23 — Venetoclax PM6 immutable archive closure
- Scientific/build objective:
  Close the reproducibility archive for the accepted isolated Venetoclax PM6 production calculation before advancement to the B3LYP-D3(BJ)/6-31G(d,p) SMD-water stage.
- Starting state:
  PM6-VENETOCLAX-001 was scientifically accepted in Entry 026 with Gaussian normal termination, completed optimization, stationary point confirmation, all final convergence criteria satisfied, QC PASS, and production input provenance linked to Git commit 395a72b.
- Commands / actions performed:
  Created immutable run001 copies of the accepted Venetoclax PM6 Gaussian log and checkpoint.
  Verified the immutable copies against the accepted working files using SHA256.
  Added the venetoclax_pm6_* mapping to scripts/build_archive_manifest.sh.
  Rebuilt archive_manifest.tsv using the established --write mode.
  Verified all archived immutable scientific files using the established --verify mode.
- Files changed:
  archive_manifest.tsv
  scripts/build_archive_manifest.sh
  LAB_JOURNAL.md
- Job IDs / run IDs:
  RUN_ID: PM6-VENETOCLAX-001
  PBS: 7727742.maple
- Git commit:
  PM6 acceptance commit: ba85818
  Production input commit: 395a72b
- Validation performed:
  Immutable log:
  archive/logs/venetoclax_pm6_opt_v01.run001.log

  Immutable checkpoint:
  archive/chk/venetoclax_pm6_opt_v01.run001.chk

  Immutable log SHA256:
  2bb87bd1095aa149bcf472299ad4ce2596d448ac97bdc9ca9879ca445326f335

  Immutable checkpoint SHA256:
  7435d942b3f2124eb72099430c77a57c839b35c571a79bcb55a62258e0a0837f

  Working and immutable copies matched exactly by SHA256.
  archive_manifest.tsv contains exactly two PM6-VENETOCLAX-001 records.
  Archive manifest contains 18 immutable files total.
  scripts/build_archive_manifest.sh --verify returned PASS for all 18 archived files.
  Final result: Archive verification passed.
- Result:
  The accepted Venetoclax PM6 calculation is now reproducibly closed in the immutable archive and correctly mapped to PM6-VENETOCLAX-001.
- Problems encountered:
  Running scripts/build_archive_manifest.sh without an option emitted the prospective manifest to standard output but did not update archive_manifest.tsv.
- Root cause:
  The established manifest utility uses separate modes: the default invocation prints the manifest, --write updates archive_manifest.tsv, and --verify validates recorded checksums.
- Correction:
  Re-ran the manifest builder with --write, confirmed exactly two PM6-VENETOCLAX-001 entries, and then ran --verify.
- Why the correction was justified:
  The documented command interface explicitly defines --write as the persistent manifest-generation mode and --verify as the checksum-validation mode. The resulting recorded hashes match the independently verified immutable files.
- Decision / advancement gate:
  PASS. PM6-VENETOCLAX-001 archive closure is complete. Venetoclax may now advance to construction and validation of the isolated B3LYP-D3(BJ)/6-31G(d,p) SMD-water opt+freq input.
- Archive / checksum status:
  CLOSED and VERIFIED.
  18/18 immutable archive files passed checksum verification.
- What remains:
  Commit and push the archive closure metadata, then construct and validate the Venetoclax B3LYP opt+freq input using the immutable PM6 run001 checkpoint as %oldchk.
- Next action:
  Commit the Venetoclax PM6 archive closure, return to a clean synchronized repository state, and begin B3LYP input construction.


### Entry 028 — 2026-09-23 — Venetoclax B3LYP input construction and validation
- Scientific/build objective:
  Construct and validate the isolated Venetoclax B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization and frequency input using the accepted immutable PM6 geometry checkpoint.
- Starting state:
  PM6-VENETOCLAX-001 archive closure was completed and verified in Entry 027. The immutable PM6 run001 checkpoint was available at archive/chk/venetoclax_pm6_opt_v01.run001.chk.
- Commands / actions performed:
  Constructed calculations/phase1_dft/b3lyp/inputs/venetoclax_b3lyp_optfreq_v01.com using the accepted Erlotinib and Gefitinib B3LYP input architecture.
  Validated the route, memory, processor count, charge/multiplicity, checkpoint references, title line, line count, and absence of coordinate content after the charge/multiplicity line.
  Re-verified the immutable PM6 run001 checkpoint SHA256 before locking the B3LYP input.
- Files changed:
  calculations/phase1_dft/b3lyp/inputs/venetoclax_b3lyp_optfreq_v01.com
  LAB_JOURNAL.md
- Job IDs / run IDs:
  Planned RUN_ID: B3LYP-VENETOCLAX-001
- Git commit:
  PM6 archive closure commit: fbe42f0
  B3LYP input lock commit: pending
- Validation performed:
  B3LYP input line count: 10.
  Accepted Gefitinib reference line count: 10.
  Route match: True.
  Memory match: True.
  Processor-count match: True.
  Charge/multiplicity match: True.
  %oldchk path correct: True.
  %chk path correct: True.
  Title line correct: True.
  Nonblank lines after charge/multiplicity: 0.

  Route:
  #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check

  Charge/multiplicity:
  0 1

  Immutable PM6 checkpoint:
  archive/chk/venetoclax_pm6_opt_v01.run001.chk

  Immutable PM6 checkpoint SHA256:
  7435d942b3f2124eb72099430c77a57c839b35c571a79bcb55a62258e0a0837f

  Venetoclax B3LYP input SHA256:
  15a0541181707340886882b0f0571e3d601696057b21dd9d7ad2ccbf0f8aada2
- Result:
  The isolated Venetoclax B3LYP opt+freq input matches the accepted drug-level B3LYP protocol and is ready to be locked in Git before production submission.
- Problems encountered:
  The initial validation script used pathlib.Path.read_text(), which was unavailable in the default Maple Python environment.
- Root cause:
  The default Maple Python version lacks the pathlib.Path.read_text() method used in the first validator.
- Correction:
  Re-ran the validation using standard open() calls, which completed successfully.
- Why the correction was justified:
  The validation logic was unchanged; only the file-reading method was replaced for compatibility with the Maple Python environment.
- Decision / advancement gate:
  PASS. Venetoclax B3LYP input is validated. Production submission is permitted only after the input and journal entry are committed and pushed from a clean Git state.
- Archive / checksum status:
  PM6 source checkpoint remains immutable and verified.
  B3LYP production outputs do not yet exist.
- What remains:
  Commit and push the validated B3LYP input, then submit B3LYP-VENETOCLAX-001 from the locked Git state.
- Next action:
  Stage and commit the Venetoclax B3LYP input and Entry 028.



### Entry 029 — 2026-09-24 — Venetoclax B3LYP production acceptance
- Scientific/build objective:
  Validate and formally accept the isolated Venetoclax B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization and frequency production run.
- Starting state:
  The validated B3LYP input was locked at Git commit 0ce200d and submitted as B3LYP-VENETOCLAX-001 using PBS job 7733231.maple.
- Commands / actions performed:
  Monitored Gaussian optimization progress and scheduler resource use.
  Verified optimization completion, stationary-point identification, full vibrational analysis, absence of imaginary frequencies, Gaussian normal termination, PBS exit status, and wrapper QC status.
  Verified production provenance and summary files.
  Calculated final SHA256 checksums for the working log and checkpoint.
  Added the missing B3LYP-VENETOCLAX-001 record manually to run_log.tsv and validated that exactly one 14-field row exists.
- Files changed:
  run_log.tsv
  LAB_JOURNAL.md
  calculations/phase1_dft/b3lyp/prov/B3LYP-VENETOCLAX-001.prov
  calculations/phase1_dft/b3lyp/summaries/venetoclax_b3lyp_optfreq_v01.summary.txt
- Job IDs / run IDs:
  RUN_ID: B3LYP-VENETOCLAX-001
  PBS job: 7733231.maple
  Execution host: cn083
- Git commit:
  Production input commit: 0ce200d
  Acceptance commit: pending
- Validation performed:
  Gaussian build: g16-c01-avx2.
  Input SHA256:
  15a0541181707340886882b0f0571e3d601696057b21dd9d7ad2ccbf0f8aada2

  Start time:
  2026-09-23T22:35:56-05:00

  End time:
  2026-09-24T04:24:49-05:00

  Gaussian exit code: 0.
  QC exit code: 0.
  PBS Exit_status: 0.

  Optimization completed count: 1.
  Stationary point count: 1.
  Error termination count: 0.
  Vibrational frequency count: 327.
  Expected vibrational frequency count for 111-atom nonlinear system: 327.
  Imaginary frequency count: 0.
  Lowest frequency: +9.9997 cm^-1.
  Highest frequency: 3652.8508 cm^-1.

  Final SCF energy:
  -3513.36374367 Hartree

  Zero-point correction:
  0.910095 Hartree

  Sum of electronic and zero-point energies:
  -3512.453649 Hartree

  Thermal correction to Gibbs free energy:
  0.819342 Hartree

  Sum of electronic and thermal free energies:
  -3512.544402 Hartree

  Final log SHA256:
  21492babb3b95def7d9fcddc916e417ded8db3a3c4d71cc51c60d9905dcc2ad0

  Final checkpoint SHA256:
  0ccf1cb08cbaa9a3f89225415e9c25ccb5594d7fe486a32712affad150e22c31

  PBS walltime:
  05:48:54

  PBS CPU time:
  91:59:02

  PBS resource use:
  memory = 33554432 kb
  vmem = 33554432 kb
  requested memory = 33554432 kb

  run_log.tsv:
  exactly one B3LYP-VENETOCLAX-001 row
  14 tab-separated fields
  status = PASS
  imag_freq = 0
- Result:
  B3LYP-VENETOCLAX-001 completed successfully. The optimized Venetoclax structure is a local minimum at the requested B3LYP-D3(BJ)/6-31G(d,p) SMD-water level, supported by a complete 327-mode vibrational analysis with zero imaginary frequencies.
- Problems encountered:
  The Gaussian/PBS output reported "Cgroup memsw limit exceeded" after the wrapper printed the PASS result.
  The scheduler record showed both memory and virtual-memory use reaching the requested 32 GB ceiling.
  The wrapper did not automatically append the run to run_log.tsv.
- Root cause:
  The production calculation reached the configured 32 GB cgroup memory limit.
  The automatic run-log append step did not execute or complete, requiring a manual ledger update.
- Correction:
  No scientific rerun was performed because Gaussian completed normally, the full frequency calculation finished, the wrapper QC status was PASS, gaussian_exit=0, qc_exit=0, and PBS Exit_status=0.
  The memory event was explicitly documented as a resource-limit warning.
  The missing run_log.tsv row was added manually and validated for uniqueness and schema compliance.
- Why the correction was justified:
  Independent Gaussian, wrapper, provenance, summary, and scheduler records all confirm successful completion and valid scientific output despite the post-run cgroup memory warning.
  Manual ledger insertion preserved the established 14-field schema and was verified to occur exactly once.
- Decision / advancement gate:
  PASS. B3LYP-VENETOCLAX-001 is scientifically accepted and may advance to immutable archive closure after the acceptance package is committed and pushed.
- Archive / checksum status:
  Working log and checkpoint hashes are finalized.
  Immutable run001 archive copies have not yet been created.
- What remains:
  Commit and push the B3LYP acceptance package.
  Create immutable run001 copies of the final log and checkpoint.
  Update the archive manifest builder mapping for Venetoclax B3LYP.
  Write and verify archive_manifest.tsv.
- Next action:
  Stage and inspect Entry 029, run_log.tsv, provenance, and summary files for the acceptance commit.


### Entry 030 — 2026-09-24 — Venetoclax B3LYP reproducibility archive closure
- Scientific/build objective:
  Close the reproducibility archive for the accepted B3LYP-VENETOCLAX-001 production calculation.
- Starting state:
  B3LYP-VENETOCLAX-001 was scientifically accepted in Entry 029 and committed at Git commit 17c3ec0.
  Final working log and checkpoint hashes were already established.
- Commands / actions performed:
  Created immutable run001 copies of the accepted Venetoclax B3LYP log and checkpoint.
  Verified that the immutable copies were byte-identical to the accepted working artifacts using SHA256.
  Updated scripts/build_archive_manifest.sh with a Venetoclax B3LYP mapping.
  Validated the manifest-builder script syntax.
  Ran the archive builder prospectively and confirmed correct B3LYP-VENETOCLAX-001 assignment.
  Confirmed no immutable archive files were assigned UNASSIGNED.
  Rebuilt archive_manifest.tsv using --write.
  Verified the complete immutable archive using --verify.
- Files changed:
  LAB_JOURNAL.md
  scripts/build_archive_manifest.sh
  archive_manifest.tsv
  archive/logs/venetoclax_b3lyp_optfreq_v01.run001.log
  archive/chk/venetoclax_b3lyp_optfreq_v01.run001.chk
- Job IDs / run IDs:
  RUN_ID: B3LYP-VENETOCLAX-001
  PBS job: 7733231.maple
- Git commit:
  Production input commit: 0ce200d
  Acceptance commit: 17c3ec0
  Archive closure commit: pending
- Validation performed:
  Immutable log:
  archive/logs/venetoclax_b3lyp_optfreq_v01.run001.log

  Immutable log SHA256:
  21492babb3b95def7d9fcddc916e417ded8db3a3c4d71cc51c60d9905dcc2ad0

  Immutable checkpoint:
  archive/chk/venetoclax_b3lyp_optfreq_v01.run001.chk

  Immutable checkpoint SHA256:
  0ccf1cb08cbaa9a3f89225415e9c25ccb5594d7fe486a32712affad150e22c31

  Immutable checkpoint size:
  153907200 bytes

  Immutable log size:
  6101446 bytes

  Manifest mapping:
  venetoclax_b3lyp_* -> B3LYP-VENETOCLAX-${run_number}

  archive_manifest.tsv file count:
  20 files

  B3LYP-VENETOCLAX-001 manifest record count:
  2

  UNASSIGNED manifest records:
  0

  Archive verification:
  PASS for all 20 immutable files.
  Final result: Archive verification passed.
- Result:
  The B3LYP-VENETOCLAX-001 working outputs are preserved as immutable run001 artifacts and fully registered in the verified archive manifest.
- Problems encountered:
  No archive-integrity problems were encountered during closure.
- Root cause:
  Not applicable.
- Correction:
  Not applicable.
- Why the correction was justified:
  Not applicable.
- Decision / advancement gate:
  PASS. B3LYP-VENETOCLAX-001 archive closure is complete. The isolated Venetoclax PM6 -> B3LYP baseline workflow is fully accepted and reproducibly archived.
- Archive / checksum status:
  COMPLETE.
  Immutable log and checkpoint hashes match the accepted working artifacts.
  archive_manifest.tsv verifies all 20 immutable files.
- What remains:
  Commit and push the archive closure package.
  After repository synchronization, advance to the next isolated drug baseline: ABT-737.
- Next action:
  Stage and inspect the archive closure changes, commit them, push to origin/main, and return to a clean synchronized repository state.



### Entry 031 — 2026-09-24 — ABT-737 PubChem source acquisition and raw-structure validation
- Scientific/build objective:
  Acquire and validate the authoritative PubChem source structure for isolated ABT-737 before deterministic 3D preparation.
- Starting state:
  Venetoclax PM6 and B3LYP isolated baselines were fully accepted, reproducibly archived, and closed at Git commit 07e4c1a.
  ABT-737 was the next isolated drug baseline in the locked Phase I sequence.
  config/systems.yml specifies ABT-737, PubChem CID 11228183, Bcl-2 target, charge 0, multiplicity 1.
  No prior ABT-737 raw, prepared, PM6, or B3LYP files existed in the repository.
- Commands / actions performed:
  Queried PubChem PUG REST for a 3D SDF record for CID 11228183.
  The 3D request returned HTTP 404 with the message "No records found for the given CID(s)".
  Deleted the temporary 82-byte error payload.
  Retrieved the PubChem 2D SDF record for CID 11228183.
  Parsed and validated the structure with RDKit.
  Compared RDKit-derived identity information with PubChem metadata in the SDF.
  Examined explicit formal charges, stereochemistry, connectivity, molecular formula, fragment count, and coordinate dimensionality.
- Files changed:
  structures/raw/abt737_pubchem_cid11228183_2d.sdf
  LAB_JOURNAL.md
- Job IDs / run IDs:
  Not applicable.
- Git commit:
  Previous archive closure commit: 07e4c1a
  ABT-737 raw-source commit: pending
- Validation performed:
  PubChem CID:
  11228183

  3D PubChem request:
  HTTP 404
  Message: No records found for the given CID(s)

  2D PubChem request:
  HTTP 200

  Raw file:
  structures/raw/abt737_pubchem_cid11228183_2d.sdf

  Raw file size:
  12559 bytes

  Raw SHA256:
  824fa864ba621ad3a73cc8ec354302590c989a0efc00c3500e02ba95575baa76

  Atom count:
  101

  Bond count:
  106

  Molecular formula:
  C42H45ClN6O5S2

  Molecular weight:
  approximately 813.4 g/mol

  Heavy-atom count:
  56

  Molecular fragments:
  1

  Formal charge:
  0

  Explicit charge-separated atoms:
  atom 7 = O, formal charge -1
  atom 14 = N, formal charge +1

  PubChem total charge:
  0

  Rotatable bonds:
  18

  Defined stereocenters:
  1

  RDKit stereocenter:
  atom index 25 (zero-based), R configuration

  PubChem stereochemical representation:
  [C@H] in the isomeric SMILES and (1R) in the traditional name.

  PubChem InChIKey:
  HPLNQCPCUACXLM-PGUFJCEWSA-N

  RDKit-derived InChIKey:
  HPLNQCPCUACXLM-PGUFJCEWSA-N

  Coordinate dimensionality:
  max absolute Z coordinate = 0.0
  RDKit conformer Is3D = False

  PubChem 3D source:
  unavailable through the tested PUG REST 3D request for CID 11228183.
- Result:
  The PubChem 2D SDF for ABT-737 CID 11228183 is accepted as the immutable raw molecular source for downstream 3D preparation.
  Formula, total charge, connectivity, InChIKey, and defined R stereochemistry are internally consistent between PubChem metadata and RDKit parsing.
- Problems encountered:
  PubChem returned no 3D record for the locked CID.
  RDKit emitted a "Charges were rearranged" warning during InChI generation.
- Root cause:
  The PubChem 3D PUG REST request returned no record for CID 11228183; no additional cause is asserted.
  The RDKit warning occurred during InChI normalization of the charge-separated molecular representation.
- Correction:
  Used the valid PubChem 2D record as the immutable source instead of fabricating or substituting an external 3D structure.
  Verified molecular identity by matching the RDKit-derived InChIKey to the PubChem-provided InChIKey and by confirming formula, charge, stereochemistry, and connectivity metadata.
- Why the correction was justified:
  A deterministic 3D conformer can be generated reproducibly from the validated PubChem 2D molecular graph while retaining the locked chemical identity and stereochemistry.
- Decision / advancement gate:
  PASS. The ABT-737 raw 2D PubChem structure is accepted and may advance to deterministic 3D conformer generation and MMFF94 preparation.
- Archive / checksum status:
  Raw PubChem source SHA256 established.
  Prepared 3D structure does not yet exist.
- What remains:
  Lock the validated raw source in Git.
  Create a deterministic ABT-737 RDKit ETKDGv3 + MMFF94 preparation workflow.
  Validate formula, charge, stereochemistry, InChIKey, convergence, and deterministic reproducibility of the selected 3D conformer.
- Next action:
  Commit and push the validated ABT-737 raw PubChem source before generating prepared structures.




### Entry 032 — 2026-09-24 — ABT-737 reproducible 3D conformer generation and MMFF94 selection
- Scientific/build objective:
  Generate, evaluate, validate, and reproducibly select a three-dimensional ABT-737 starting structure from the accepted PubChem 2D molecular graph before PM6 geometry optimization.

- Starting state:
  The accepted raw ABT-737 source was:

      structures/raw/abt737_pubchem_cid11228183_2d.sdf

  PubChem CID:

      11228183

  Raw-source acceptance commit:

      002d84a

  Raw-source SHA256:

      824fa864ba621ad3a73cc8ec354302590c989a0efc00c3500e02ba95575baa76

  Molecular formula:

      C42H45ClN6O5S2

  Charge:

      0

  Multiplicity:

      1

  The validated PubChem source contains one defined R stereocenter and 18 rotatable bonds.

  The attempted PubChem 3D retrieval returned no molecular record, so reproducible 2D-to-3D conformer generation was required.

- Commands / actions performed:
  Reused the validated RDKit ETKDGv3/MMFF94 architecture previously established for Venetoclax.

  Confirmed MMFF94 parameter coverage before conformer generation:

      MMFF94_all_params = True

  Created:

      scripts/prepare_abt737_rdkit.py

  The ABT-737 preparation protocol used:

      RDKit 2024.03.2
      ETKDGv3
      200 requested conformers
      random seed 20260924
      prune RMS threshold 0.75 Å
      small-ring torsions enabled
      macrocycle torsions enabled
      chirality enforcement enabled
      one thread
      MMFF94 optimization
      maximum 2000 optimization iterations

  Generated and ranked the ETKDGv3/MMFF94 conformer ensemble.

  Selected the lowest-MMFF94-energy converged conformer identified within the sampled ensemble.

  Validated the prepared structure against the accepted raw PubChem source using formula, atom count, heavy-atom count, total formal charge, InChIKey, stereochemistry, and three-dimensional coordinate checks.

  Preserved the first generated SDF and energy table temporarily, reran the complete preparation script using the same environment and parameters, and compared both production outputs byte-for-byte.

- Files changed:
      scripts/prepare_abt737_rdkit.py
      structures/prepared/abt737_rdkit_mmff94_prep_v01.sdf
      structures/prepared/abt737_rdkit_mmff94_prep_v01.energies.tsv
      LAB_JOURNAL.md

- Job IDs / run IDs:
  Not applicable. Structure-preparation stage.

- Git commit:
  Raw-source acceptance commit:

      002d84a

  Prepared-structure acceptance commit:

      pending

- Validation performed:
  RDKit version:

      2024.03.2

  MMFF94 parameter coverage:

      True

  Conformers requested:

      200

  Conformers generated after ETKDGv3 embedding/pruning:

      197

  MMFF94-converged conformers:

      197

  Nonconverged generated conformers:

      0

  Selected conformer:

      135

  Selected MMFF94 energy:

      144.688178 kcal/mol

  Second-ranked conformer:

      144

  Second-ranked MMFF94 energy:

      145.399157 kcal/mol

  Molecular identity validation:

      raw formula:      C42H45ClN6O5S2
      prepared formula: C42H45ClN6O5S2

      raw atoms:        101
      prepared atoms:   101

      raw heavy atoms:      56
      prepared heavy atoms: 56

      raw charge:       0
      prepared charge:  0

  Raw InChIKey:

      HPLNQCPCUACXLM-PGUFJCEWSA-N

  Prepared InChIKey:

      HPLNQCPCUACXLM-PGUFJCEWSA-N

  InChIKey match:

      True

  Raw stereocenter:

      atom index 25, R

  Prepared stereocenter:

      atom index 25, R

  Stereochemistry preserved:

      True

  Geometry validation:

      conformer_is_3D = True
      finite_coordinates = True
      atoms_with_nonzero_z = 101
      minimum bonded distance = 1.013991 Å
      maximum bonded distance = 1.835587 Å

  Preparation script SHA256:

      c53be7a995998fe93900f4776b66e84ac28de43028e49206bc882876106de774

  Prepared SDF SHA256:

      96595ae26cb5b3729e9720f40db586fc6b3a6afeb87152ab7123f80b877c9563

  Energy-ranking TSV SHA256:

      7c14bdff8ffec2aa0c30d074bcd202fb6ac3d6629cd1e086d85f22f2ca00d95f

  Reproducibility validation:
  The preparation script was executed twice using the same pinned RDKit environment, fixed random seed, one-thread execution, ETKDGv3 parameters, and MMFF94 settings.

  Results from the second execution:

      embedded conformers = 197
      converged conformers = 197
      selected conformer = 135
      selected energy = 144.688178 kcal/mol

  Byte-level comparison:

      SDF_BYTE_IDENTICAL = YES
      TSV_BYTE_IDENTICAL = YES

  Existing pinned environment record reused:

      environments/venetoclax_rdkit_2024.03.2.freeze.txt

  Environment SHA256:

      89af87318011dd47dca8580abcd2a349bbda2c36ea5dc49994b327b8d2653f35

- Result:
  PASS.

  A chemically consistent and reproducible three-dimensional ABT-737 starting structure was generated from the accepted PubChem 2D molecular graph.

  Conformer 135 is the lowest-MMFF94-energy conformer identified within the sampled 197-member generated ETKDGv3 ensemble.

  Molecular formula, total formal charge, atom count, molecular identity, and the defined R stereocenter were preserved.

  All 197 generated conformers converged under MMFF94.

  Independent rerunning of the deterministic preparation procedure produced byte-identical SDF and energy-ranking outputs.

- Problems encountered:
  PubChem did not return a usable 3D molecular record through the attempted 3D retrieval.

  ABT-737 contains 18 rotatable bonds and therefore requires broader conformational sampling than the previously prepared Venetoclax system.

  During staging, Git reported that CRLF line endings in the generated
  energy-ranking TSV would be normalized to LF because the repository
  attributes specify text eol=lf for TSV files.

- Root cause:
  The accepted database record provides the molecular graph and stereochemistry but not a usable pre-generated 3D conformer through the tested retrieval route.

  ABT-737 is also conformationally flexible, making selection of a single arbitrary generated geometry insufficiently defensible.

  Python csv.writer uses CRLF as its default record terminator. The original
  preparation script therefore generated a byte representation that differed
  from the LF-normalized representation preserved by Git.

- Correction:
  Used the previously validated deterministic RDKit ETKDGv3/MMFF94 conformer-generation workflow.

  Increased the requested ensemble from 100 conformers used for Venetoclax to 200 conformers for ABT-737 while retaining the same core preparation controls:

      fixed random seed
      chirality enforcement
      0.75 Å pruning threshold
      single-thread execution
      MMFF94 optimization
      2000 maximum optimization iterations

   Updated the TSV writer to use an explicit LF line terminator:

       writer = csv.writer(f, delimiter="\t", lineterminator="\n")

  Regenerated the ABT-737 preparation outputs using the corrected script.

  The scientific conformer result was unchanged, while the generated TSV now
  matches the repository's canonical LF representation directly.


- Why the correction was justified:
  ABT-737 has 18 rotatable bonds compared with 12 for Venetoclax, supporting broader conformational sampling before quantum-mechanical optimization.

  The approach preserves methodological continuity with the validated Venetoclax preparation while increasing sampling for the more flexible ABT-737 system.

  Molecular identity, formal charge, stereochemistry, force-field coverage, geometry, convergence, and deterministic reproducibility were independently validated.

  The correction changes only the text-file record terminator and does not
  alter conformer generation, MMFF94 optimization, ranking, molecular
  structure, selected conformer, or calculated energy.

  Generating the canonical LF representation directly prevents Git from
  silently transforming a checksummed reproducibility artifact during staging.

- Decision / advancement gate:
  PASS.

  The selected ABT-737 conformer is accepted as the production pre-quantum starting geometry.

  It may advance to PM6 geometry optimization after the preparation package is committed and pushed from a clean Git state.

  The selected structure must be described as the lowest-MMFF94-energy conformer identified within the sampled ETKDGv3/MMFF94 ensemble, not as a proven global conformational minimum.

- Archive / checksum status:
  Preparation script SHA256:

      2423edb3799cbd0309cf6752415f4b28d238b072732dc6dfbfc1206ff7d7c409

  Prepared SDF SHA256:

      96595ae26cb5b3729e9720f40db586fc6b3a6afeb87152ab7123f80b877c9563

  Energy-ranking TSV SHA256:

      e5d68b1e859fbf1529d1dff61cb3ab33debb0d6dd81702fc70f02cf90b980175

  Existing pinned RDKit environment SHA256:

      89af87318011dd47dca8580abcd2a349bbda2c36ea5dc49994b327b8d2653f35

- What remains:
  Commit and push the accepted ABT-737 conformer-preparation package.

  Construct the ABT-737 PM6 Gaussian input from the accepted prepared SDF.

  Validate exact coordinate transfer, atom order, formula, charge, multiplicity, checkpoint path, and RUN_ID collision status.

  Lock the PM6 production input in Git before submission.

- Next action:
  Stage and validate the ABT-737 preparation package before committing it to Git.





### Entry 033 — 2026-09-25 — ABT-737 PM6 production input construction and validation
- Scientific/build objective:
  Construct and validate the isolated ABT-737 PM6 geometry-optimization input from the accepted reproducible RDKit/MMFF94 conformer.

- Starting state:
  ABT-737 reproducible conformer preparation accepted and committed at Git commit 29a8f05.
  Accepted prepared structure:
  structures/prepared/abt737_rdkit_mmff94_prep_v01.sdf
  Selected conformer: 135
  Selected MMFF94 energy: 144.688178 kcal/mol
  Molecular formula: C42H45ClN6O5S2
  Formal charge: 0
  Multiplicity: 1

- Commands / actions performed:
  Generated Gaussian PM6 input directly from the accepted prepared SDF using RDKit.
  Preserved atom ordering and Cartesian coordinates exactly.
  Used the established isolated-drug PM6 production settings:
  %mem=32GB
  %nprocshared=16
  #p PM6 opt SCF=XQC

- Files changed:
  calculations/phase1_dft/pm6/inputs/abt737_pm6_opt_v01.com

- Job IDs / run IDs:
  Planned run ID: PM6-ABT737-001
  No job submitted yet.

- Git commit:
  Pending input-lock commit.

- Validation performed:
  Gaussian coordinate records: 101
  Prepared SDF atoms: 101
  Gaussian COM atoms: 101
  Atom-symbol mismatches: 0
  Maximum absolute coordinate difference: 0 Angstrom
  Coordinate transfer validation: PASS

  Header validation:
  checkpoint = archive/chk/abt737_pm6_opt_v01.chk
  memory = 32GB
  processors = 16
  route = #p PM6 opt SCF=XQC
  charge/multiplicity = 0 1

  Input SHA256:
  7a815bca47d50a681ab83e54679c5f0cc405bb66d9ed71027ab47a35e13f949d

- Result:
  ABT-737 PM6 input constructed successfully from the accepted conformer with exact coordinate and atom-order preservation.

- Problems encountered:
  None during PM6 input construction or coordinate validation.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS — PM6 input is scientifically and structurally validated and may advance to input-lock commit before production submission.

- Archive / checksum status:
  Input checksum recorded.
  No PM6 production log or checkpoint exists yet because the job has not been submitted.

- What remains:
  Commit and push the validated PM6 input and journal entry.
  Submit PM6-ABT737-001 through the established Gaussian PBS workflow.
  Validate optimization completion, convergence, provenance, summary, run ledger, and immutable archive artifacts.

- Next action:
  Stage, verify, commit, and push the validated ABT-737 PM6 production input.

### Entry 034 — 2026-09-25 — PM6-ABT737-001 failed input-formatting attempt and correction
- Scientific/build objective:
  Diagnose the failed first ABT-737 PM6 submission, preserve its provenance, and correct the production input without altering the molecular structure or computational method.

- Starting state:
  ABT-737 PM6 input was locked at Git commit baf40eb with SHA256:
  7a815bca47d50a681ab83e54679c5f0cc405bb66d9ed71027ab47a35e13f949d

  Planned production run:
  PM6-ABT737-001

- Commands / actions performed:
  Submitted PM6-ABT737-001 through scripts/run_gaussian.pbs.
  PBS job ID:
  7738511.maple

  Inspected PBS history, Gaussian log, QC summary, provenance, checkpoint, and final input bytes.
  Preserved failed-run binary artifacts under:
  archive/failed_runs/PM6-ABT737-001/

  Preserved failed-run textual records under:
  calculations/phase1_dft/pm6/failed_runs/PM6-ABT737-001/

  Added archive/failed_runs/ to .gitignore to keep failed binary Gaussian artifacts outside Git.

  Corrected the production input by adding the required blank line after the final Cartesian coordinate.

- Files changed:
  .gitignore
  calculations/phase1_dft/pm6/inputs/abt737_pm6_opt_v01.com
  calculations/phase1_dft/pm6/failed_runs/PM6-ABT737-001/PM6-ABT737-001.prov
  calculations/phase1_dft/pm6/failed_runs/PM6-ABT737-001/abt737_pm6_opt_v01.failed.summary.txt
  LAB_JOURNAL.md

- Job IDs / run IDs:
  Failed run ID: PM6-ABT737-001
  PBS: 7738511.maple
  Execution host: cn080
  Planned corrected run ID: PM6-ABT737-002

- Git commit:
  Failed input production commit: baf40eb
  Corrected input lock commit: pending

- Validation performed:
  PBS historical status:
  job_state = F
  Exit_status = 1
  walltime = 00:00:02
  cput = 00:00:06

  Gaussian QC summary:
  termination = ABNORMAL
  optimization = NOT_COMPLETED
  qc_status = FAILED

  Gaussian error:
  End of file in ZSymb.
  Error termination via Lnk1e in Gaussian l101.exe.

  Failed log SHA256:
  92281568580c8bdf45415ac973bd23a997118426b1beb02abd1f44401eeb9b12

  Failed checkpoint SHA256:
  1abf4d40ef9910a80aab004c591593790402e687fe93da17282327473c37e687

  Failed summary SHA256:
  00e251ba8e83282e241279f06b264fbeea68e1e2eabc5f5fb8dbe2511e77a5e2

  Failed provenance SHA256:
  647ed11bf2a016f0ed160106bc3f060d3218b343f6a540808c79acd1272c2d76

  Input-format comparison showed:
  failed ABT-737 input ended with one newline byte: 0a
  successful prior Venetoclax input ended with a blank record: 0a 0a

  Corrected ABT-737 input now ends with:
  0a 0a

  Coordinate count after correction:
  101

  Corrected input SHA256:
  9fa1c7995f43b7543639ad18de03bc228d8f03111b41fe52918d3798a8be6a79

- Result:
  PM6-ABT737-001 is classified as an input-formatting failure, not a scientific PM6 failure.

  The molecular geometry, atom ordering, charge, multiplicity, PM6 method, SCF settings, memory, and processor settings were not changed.

  The only production-input correction was addition of the required terminating blank line after the molecular specification.

- Problems encountered:
  The generated Gaussian input lacked a terminating blank line after the final Cartesian coordinate.

- Root cause:
  The input-generation logic produced a file ending with only a single newline after the final coordinate. Gaussian requires a blank record to terminate the molecular specification.

- Correction:
  Added one newline byte so the file ends with two consecutive newline bytes (0a 0a), creating the required blank line.

- Why the correction was justified:
  The correction is purely syntactic and does not change the molecular structure or computational model.

  Comparison with the previously successful Venetoclax PM6 input confirmed the required terminating blank-line convention.

- Decision / advancement gate:
  PASS FOR RESUBMISSION — PM6-ABT737-001 remains preserved as the failed first attempt. The corrected input may advance to a new lock commit and then be submitted as PM6-ABT737-002.

- Archive / checksum status:
  Failed full log and checkpoint preserved outside Git under archive/failed_runs/PM6-ABT737-001/.
  Failed textual provenance and summary preserved for Git tracking.
  Corrected production input checksum recorded.

- What remains:
  Stage and verify the corrected input, failed-run text records, journal entry, and .gitignore update.
  Commit and push the corrected input lock.
  Submit PM6-ABT737-002.
  Validate Gaussian termination, optimization completion, convergence, provenance, QC, ledger entry, and immutable archive closure.

- Next action:
  Lock the corrected ABT-737 PM6 input and failed-run documentation in Git before resubmission.

### Entry 035 — 2026-09-25 — PM6-ABT737-002 scientific acceptance
- Scientific/build objective:
  Validate and formally accept the corrected production PM6 geometry optimization for isolated ABT-737 before advancement to the B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency stage.

- Starting state:
  PM6-ABT737-001 had been preserved as a failed input-formatting attempt caused by a missing terminating blank line in the Gaussian molecular specification.

  The corrected ABT-737 PM6 input was locked at Git commit:
  29a5939

  Corrected input SHA256:
  9fa1c7995f43b7543639ad18de03bc228d8f03111b41fe52918d3798a8be6a79

  The corrected input retained the same 101-atom geometry, atom order, charge, multiplicity, PM6 method, SCF settings, memory allocation, and processor allocation as the failed first attempt.

- Commands / actions performed:
  Submitted PM6-ABT737-002 through scripts/run_gaussian.pbs on Maple.
  Monitored PBS execution, Gaussian log progression, checkpoint creation, optimization convergence, provenance output, QC summary, and run ledger entry.

- Files changed:
  run_log.tsv
  calculations/phase1_dft/pm6/prov/PM6-ABT737-002.prov
  calculations/phase1_dft/pm6/summaries/abt737_pm6_opt_v01.summary.txt
  LAB_JOURNAL.md

- Job IDs / run IDs:
  RUN_ID: PM6-ABT737-002
  PBS: 7738520.maple
  Execution host: cn070

- Git commit:
  Production input commit: 29a5939

- Validation performed:
  Gaussian 16 C.01 completed with gaussian_exit=0.
  PBS Exit_status=0.
  QC exit=0.
  QC status PASS.

  Charge: 0
  Multiplicity: 1
  Atom count: 101

  Gaussian normal termination confirmed.
  Optimization completed.
  Stationary point found.

  Final convergence criteria:
  Maximum Force: YES
  RMS Force: YES
  Maximum Displacement: YES
  RMS Displacement: YES

  Final PM6 SCF energy:
  -0.392804361086E-01 Hartree

  Gaussian CPU time:
  0 days 0 hours 34 minutes 37.3 seconds

  Gaussian elapsed time:
  0 days 0 hours 3 minutes 4.7 seconds

  PBS historical resources:
  cput = 00:34:38
  walltime = 00:03:11
  mem = 1100500kb
  vmem = 1100500kb
  ncpus = 16

  Production log SHA256:
  2472e357cb4ea5ba080a0331fb5e60ff9bcccb110f354afe93bbe82d68f2fc53

  Production checkpoint SHA256:
  94e7fae8afc3dd245c5bb48bfd94d762c723df142f2f5b50cf030c2c01e9893e

  Provenance SHA256:
  1865f0fbf8336db1c700f5d73fec9f4e62a4b60ae39fd21ae500f0b13a17d1fc

  QC summary SHA256:
  ba18de00e97cf4c44d4f98028cd7247127066ef7818e1d000b7233c64f8233bc

  run_log.tsv:
  PM6-ABT737-002 recorded exactly once.
  Ledger field count: 14.
  Ledger status: PASS.

- Result:
  PM6-ABT737-002 passed the scientific and reproducibility acceptance criteria and is accepted as the isolated ABT-737 PM6 baseline geometry.

  The successful run confirms that the prior PM6-ABT737-001 failure was syntactic input formatting rather than a failure of the molecular model or PM6 optimization.

- Problems encountered:
  No scientific or computational failure occurred during PM6-ABT737-002.

  The only prior issue was the missing terminating blank line documented in Entry 034 and corrected before this run.

- Root cause:
  Not applicable to PM6-ABT737-002.

- Correction:
  Not applicable to PM6-ABT737-002.

- Why the correction was justified:
  The preceding formatting correction altered only the Gaussian input terminator and did not alter the molecular geometry or computational method.

- Decision / advancement gate:
  PASS — PM6-ABT737-002 is scientifically accepted.

  ABT-737 may advance to immutable PM6 archive closure and, after archive verification, to construction of the isolated B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency input.

- Archive / checksum status:
  Accepted working production log and checkpoint hashes recorded.
  Provenance and QC summary hashes recorded.
  Ledger row validated.

  Immutable run-specific archive copies have not yet been created.

- What remains:
  Preserve the accepted PM6 production log and checkpoint as immutable run-specific artifacts.
  Update archive_manifest.tsv mapping for ABT-737 PM6.
  Verify archive checksums and manifest integrity.
  Commit and push PM6 acceptance and archive-closure records.
  Construct and validate the isolated ABT-737 B3LYP-D3(BJ)/6-31G(d,p) SMD-water opt+freq input.

- Next action:
  Stage and commit the PM6-ABT737-002 acceptance package, then perform immutable archive closure.

### Entry 036 — 2026-09-25 — ABT-737 PM6 immutable archive closure
- Scientific/build objective:
  Preserve the scientifically accepted PM6-ABT737-002 production outputs as immutable run-specific artifacts and close the ABT-737 PM6 stage before advancement to B3LYP.

- Starting state:
  PM6-ABT737-002 had passed scientific acceptance and was committed at:
  961d8a2

  Accepted working production outputs:
  archive/logs/abt737_pm6_opt_v01.log
  archive/chk/abt737_pm6_opt_v01.chk

- Commands / actions performed:
  Added ABT-737 PM6 run-ID mapping to scripts/build_archive_manifest.sh.

  Added mapping:
  abt737_pm6_* -> PM6-ABT737-${run_number}

  Created immutable run-specific copies:
  archive/logs/abt737_pm6_opt_v01.run002.log
  archive/chk/abt737_pm6_opt_v01.run002.chk

  Compared working and immutable files byte-for-byte.
  Generated a prospective archive manifest.
  Rebuilt archive_manifest.tsv using --write.
  Verified the complete archive using --verify.

- Files changed:
  archive_manifest.tsv
  scripts/build_archive_manifest.sh
  LAB_JOURNAL.md

- Job IDs / run IDs:
  PM6-ABT737-002
  PBS: 7738520.maple

- Git commit:
  Scientific acceptance commit: 961d8a2
  Archive-closure commit: pending

- Validation performed:
  Immutable log copy: IDENTICAL to accepted production log.
  Immutable checkpoint copy: IDENTICAL to accepted production checkpoint.

  Immutable log SHA256:
  2472e357cb4ea5ba080a0331fb5e60ff9bcccb110f354afe93bbe82d68f2fc53

  Immutable checkpoint SHA256:
  94e7fae8afc3dd245c5bb48bfd94d762c723df142f2f5b50cf030c2c01e9893e

  archive_manifest.tsv contains exactly two PM6-ABT737-002 records:
  one Gaussian checkpoint and one Gaussian log.

  archive_manifest.tsv line count:
  23 total lines = 1 header + 22 immutable files.

  scripts/build_archive_manifest.sh --verify:
  PASS for all 22 recorded immutable files.
  Final result: Archive verification passed.

  archive_manifest.tsv SHA256 before this journal update:
  bcf62a87a85083e94a39b2bb0f1187bac9b8dc14683079a44475e81cb3f9eaa0

  scripts/build_archive_manifest.sh SHA256:
  c3911ecdd67678693b24ae739d348e91c311dfea92440ded510750067d1c07d2

- Result:
  The accepted PM6-ABT737-002 log and checkpoint are preserved as immutable .run002 artifacts.

  The archive manifest deterministically maps both immutable ABT-737 PM6 artifacts to PM6-ABT737-002 and verifies their stored sizes and SHA-256 checksums.

- Problems encountered:
  The manifest builder was initially referenced using an incorrect .py filename during inspection.

- Root cause:
  The existing repository utility is scripts/build_archive_manifest.sh rather than scripts/build_archive_manifest.py.

- Correction:
  Located the actual archive utility, inspected its existing mapping logic, and extended the established shell-script mapping pattern for ABT-737.

- Why the correction was justified:
  The existing builder is the canonical repository mechanism for deterministic immutable archive inventory, manifest writing, and checksum verification.

- Decision / advancement gate:
  PASS — PM6-ABT737-002 immutable archive closure is complete.

  ABT-737 may advance to construction and validation of the isolated B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency input using the accepted PM6 geometry/checkpoint.

- Archive / checksum status:
  PM6-ABT737-002 immutable log: archived and verified.
  PM6-ABT737-002 immutable checkpoint: archived and verified.
  archive_manifest.tsv: rebuilt and verified.
  Complete immutable archive: 22 files, all PASS.

- What remains:
  Commit and push the archive-closure metadata.
  Construct the ABT-737 B3LYP production input from the accepted immutable PM6 checkpoint.
  Validate route section, checkpoint linkage, charge/multiplicity, and production provenance before submission.

- Next action:
  Commit and push the PM6-ABT737-002 archive closure, then begin ABT-737 B3LYP input construction.

### Entry 037 — 2026-09-25 — ABT-737 B3LYP production input construction and validation
- Scientific/build objective:
  Construct and validate the isolated ABT-737 B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency production input from the scientifically accepted and immutable PM6-ABT737-002 checkpoint.

- Starting state:
  PM6-ABT737-002 scientific acceptance was committed at:
  961d8a2

  PM6 immutable archive closure was committed at:
  2731225

  Accepted immutable PM6 checkpoint:
  archive/chk/abt737_pm6_opt_v01.run002.chk

  Immutable PM6 checkpoint SHA256:
  94e7fae8afc3dd245c5bb48bfd94d762c723df142f2f5b50cf030c2c01e9893e

- Commands / actions performed:
  Used the accepted Venetoclax isolated-drug B3LYP input as the production template.

  Created:
  calculations/phase1_dft/b3lyp/inputs/abt737_b3lyp_optfreq_v01.com

  Configured the ABT-737 input to read geometry from the immutable PM6 run002 checkpoint using geom=check.

- Files changed:
  calculations/phase1_dft/b3lyp/inputs/abt737_b3lyp_optfreq_v01.com
  LAB_JOURNAL.md

- Job IDs / run IDs:
  Planned production RUN_ID:
  B3LYP-ABT737-001

- Git commit:
  Production-input lock commit: pending

- Validation performed:
  %oldchk:
  archive/chk/abt737_pm6_opt_v01.run002.chk

  %chk:
  archive/chk/abt737_b3lyp_optfreq_v01.chk

  Resources:
  %mem=32GB
  %nprocshared=16

  Route:
  #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check

  Charge: 0
  Multiplicity: 1

  The immutable PM6 checkpoint exists and its SHA256 matches the accepted archive record.

  The ABT-737 route section is identical to the accepted Venetoclax isolated-drug B3LYP production route.

  The ABT-737 memory and processor directives are identical to the accepted Venetoclax B3LYP production settings.

  Gaussian input termination was checked at the byte level and ends with:
  0 1 followed by the required blank line.

  ABT-737 B3LYP input SHA256:
  033e2c15b2af9d495345dc45a05e30e92d2b5418faf876c692d953996d9b132b

- Result:
  The isolated ABT-737 B3LYP production input is structurally and methodologically consistent with the established Phase I isolated-drug workflow.

- Problems encountered:
  None during B3LYP input construction or validation.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS FOR PRODUCTION LOCK.

  The ABT-737 B3LYP input may be committed as the immutable production-input definition before PBS submission.

- Archive / checksum status:
  PM6 source checkpoint is immutable and verified.
  B3LYP input SHA256 recorded.
  No B3LYP output archive exists yet because the production calculation has not been submitted.

- What remains:
  Commit and push the validated B3LYP production input.
  Submit B3LYP-ABT737-001 through the canonical Gaussian PBS wrapper.
  Monitor execution and validate optimization, frequency analysis, stationary-point status, imaginary-frequency count, thermochemistry, scheduler exit, Gaussian exit, and QC exit.

- Next action:
  Lock the ABT-737 B3LYP production input in Git before submission.

### Entry 038 — 2026-09-25 — B3LYP-ABT737-001 scientific acceptance
- Scientific/build objective:
  Formally validate and accept the isolated ABT-737 B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency result before immutable archive closure.

- Starting state:
  The ABT-737 B3LYP production input was locked at Git commit:
  1d8f7ef

  Input SHA256:
  033e2c15b2af9d495345dc45a05e30e92d2b5418faf876c692d953996d9b132b

  The calculation used the accepted immutable PM6 checkpoint:
  archive/chk/abt737_pm6_opt_v01.run002.chk

- Commands / actions performed:
  Submitted and monitored B3LYP-ABT737-001 through scripts/run_gaussian.pbs.
  Validated Gaussian termination, optimization convergence, stationary-point status, harmonic frequency analysis, thermochemistry, scheduler exit status, provenance, QC summary, and run ledger entry.

- Files changed:
  run_log.tsv
  calculations/phase1_dft/b3lyp/prov/B3LYP-ABT737-001.prov
  calculations/phase1_dft/b3lyp/summaries/abt737_b3lyp_optfreq_v01.summary.txt
  LAB_JOURNAL.md

- Job IDs / run IDs:
  RUN_ID: B3LYP-ABT737-001
  PBS: 7738543.maple
  Execution host: cn080

- Git commit:
  Production input commit: 1d8f7ef

- Validation performed:
  Gaussian normal termination confirmed.
  Gaussian exit: 0
  QC exit: 0
  PBS Exit_status: 0
  QC status: PASS

  Charge: 0
  Multiplicity: 1
  Atom count: 101

  Optimization completed.
  Stationary point found.

  Optimization-completion convergence criteria:
  Maximum Force: YES
  RMS Force: YES
  Maximum Displacement: YES
  RMS Displacement: YES

  A later block showing Maximum Displacement = NO was explicitly labeled:
  Non-Optimized Parameters

  It therefore does not supersede the completed optimization acceptance block.

  Imaginary frequencies:
  0

  Final SCF energy:
  -3588.99456165 Hartree

  Zero-point correction:
  0.819707 Hartree

  Sum of electronic and thermal Free Energies:
  -3588.264881 Hartree

  Gaussian CPU time:
  1 days 1 hours 47 minutes 5.7 seconds

  Gaussian elapsed time:
  0 days 1 hours 36 minutes 49.9 seconds

  PBS historical resources:
  cput = 88:39:59
  walltime = 05:36:29
  mem = 27392744kb
  vmem = 27392744kb
  ncpus = 16

  Production log SHA256:
  ed69563c3e9d40a8653da370ff54ddaa9d6111111dc0d3e19b369db54c8ec9ef

  Production checkpoint SHA256:
  fa501e2f57dd228080de4daeee246d3f15fa4ae8dbc4c4b5ee97bad78f792d1f

  Provenance SHA256:
  c321a5067078e695b3d4fe70c74bf82e3d04f2dca44f380c85bc79b23c9288bf

  QC summary SHA256:
  a0ac6f4ed96e8635a632c080240e4016452a6f9c30f2d885ab3daeecf42713ba

  run_log.tsv:
  B3LYP-ABT737-001 recorded exactly once.
  Ledger field count: 14.
  Ledger status: PASS.

- Result:
  B3LYP-ABT737-001 passed the scientific and reproducibility acceptance criteria.

  The isolated ABT-737 structure is accepted as a B3LYP-D3(BJ)/6-31G(d,p) SMD-water stationary minimum with zero imaginary frequencies.

- Problems encountered:
  A later convergence-style block showed Maximum Displacement = NO and required interpretation.

- Root cause:
  The later block was not the optimization acceptance block. It was explicitly labeled Non-Optimized Parameters.

- Correction:
  Inspected the actual Optimization completed / Stationary point found context and verified that all four convergence criteria were YES at the accepted geometry.

- Why the correction was justified:
  Scientific acceptance must be based on the actual completed optimization block rather than a later non-optimized parameter section.

- Decision / advancement gate:
  PASS — B3LYP-ABT737-001 is scientifically accepted.

  The result may advance to immutable B3LYP archive closure.

- Archive / checksum status:
  Accepted working production log and checkpoint hashes recorded.
  Provenance and QC summary hashes recorded.
  Ledger row validated.

  Immutable B3LYP run-specific archive copies have not yet been created.

- What remains:
  Preserve the accepted B3LYP log and checkpoint as immutable .run001 artifacts.
  Add ABT-737 B3LYP mapping to the archive-manifest builder.
  Rebuild and verify archive_manifest.tsv.
  Commit and push the B3LYP acceptance and archive-closure records.

- Next action:
  Stage and commit the B3LYP-ABT737-001 scientific acceptance package, then perform immutable archive closure.

### Entry 039 — 2026-09-25 — ABT-737 B3LYP immutable archive closure
- Scientific/build objective:
  Preserve the scientifically accepted B3LYP-ABT737-001 production outputs as immutable run-specific artifacts and formally close the isolated ABT-737 baseline stage.

- Starting state:
  B3LYP-ABT737-001 had passed scientific acceptance and was committed at:
  3ed15c0

  Accepted working production outputs:
  archive/logs/abt737_b3lyp_optfreq_v01.log
  archive/chk/abt737_b3lyp_optfreq_v01.chk

- Commands / actions performed:
  Added ABT-737 B3LYP run-ID mapping to scripts/build_archive_manifest.sh.

  Added mapping:
  abt737_b3lyp_* -> B3LYP-ABT737-${run_number}

  Created immutable run-specific copies:
  archive/logs/abt737_b3lyp_optfreq_v01.run001.log
  archive/chk/abt737_b3lyp_optfreq_v01.run001.chk

  Compared working and immutable files byte-for-byte.
  Generated a prospective archive manifest.
  Rebuilt archive_manifest.tsv using --write.
  Verified the complete archive using --verify.

- Files changed:
  archive_manifest.tsv
  scripts/build_archive_manifest.sh
  LAB_JOURNAL.md

- Job IDs / run IDs:
  B3LYP-ABT737-001
  PBS: 7738543.maple

- Git commit:
  Scientific acceptance commit: 3ed15c0
  Archive-closure commit: pending

- Validation performed:
  Immutable log copy: IDENTICAL to accepted production log.
  Immutable checkpoint copy: IDENTICAL to accepted production checkpoint.

  Immutable log SHA256:
  ed69563c3e9d40a8653da370ff54ddaa9d6111111dc0d3e19b369db54c8ec9ef

  Immutable checkpoint SHA256:
  fa501e2f57dd228080de4daeee246d3f15fa4ae8dbc4c4b5ee97bad78f792d1f

  archive_manifest.tsv contains exactly two B3LYP-ABT737-001 records:
  one Gaussian checkpoint and one Gaussian log.

  archive_manifest.tsv line count:
  25 total lines = 1 header + 24 immutable files.

  scripts/build_archive_manifest.sh --verify:
  PASS for all 24 recorded immutable files.
  Final result: Archive verification passed.

  archive_manifest.tsv SHA256:
  84ce94b68c811ba793858ce8739d6c2f0916714ef307ff80bc6751b91a01fd72

  scripts/build_archive_manifest.sh SHA256:
  33197fbc369cd0cb3eded1193782608b7f0cd2c2051d9753b6670b166c8f5435

- Result:
  The accepted B3LYP-ABT737-001 log and checkpoint are preserved as immutable .run001 artifacts.

  The archive manifest deterministically maps both immutable ABT-737 B3LYP artifacts to B3LYP-ABT737-001 and verifies their stored sizes and SHA-256 checksums.

  The isolated ABT-737 PM6 -> B3LYP baseline workflow is now fully accepted, archived, reproducible, and closed.

- Problems encountered:
  None during B3LYP archive closure.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS — B3LYP-ABT737-001 immutable archive closure is complete.

  The isolated ABT-737 baseline is formally closed.

  With Erlotinib, Gefitinib, Venetoclax, and ABT-737 isolated B3LYP baselines complete, the Phase I isolated-drug baseline set is complete and the project may advance to the next scientifically authorized stage.

- Archive / checksum status:
  B3LYP-ABT737-001 immutable log: archived and verified.
  B3LYP-ABT737-001 immutable checkpoint: archived and verified.
  archive_manifest.tsv: rebuilt and verified.
  Complete immutable archive: 24 files, all PASS.

- What remains:
  Commit and push the B3LYP archive-closure metadata.
  Review the completed isolated-species baseline set and confirm the next advancement stage before constructing GQD-drug complexes.

- Next action:
  Commit and push the B3LYP-ABT737-001 archive closure, then perform a Phase I isolated-baseline completion review before beginning complex construction.

### Entry 040 — 2026-09-27 — Complex-construction workflow initialization and Erlotinib pilot mapping
- Scientific/build objective:
  Establish provenance-clean accepted monomer coordinates and identify the atom mappings required for deterministic COOH-GQD–Erlotinib complex construction.

- Starting state:
  Phase I isolated-species B3LYP baselines were complete, accepted, archived, and verified.

  Repository baseline:
  5030dcc — Close ABT-737 B3LYP immutable archive

- Commands / actions performed:
  Added scripts/export_final_xyz.py to export final optimized coordinates directly from accepted immutable Gaussian logs using cclib while preserving atom order.

  Exported accepted COOH-GQD and Erlotinib B3LYP geometries to XYZ.

  Added scripts/inspect_drug.py to inspect the accepted Erlotinib geometry, perceive connectivity/rings, detect the fused quinazoline core, and report polar-contact candidates without automatically making the final chemical choice.

  Inspected the accepted COOH-GQD geometry to identify the exact carboxyl atoms and graphene scaffold.

- Files changed:
  scripts/export_final_xyz.py
  scripts/inspect_drug.py
  structures/accepted/cooh_gqd_b3lyp_accepted.xyz
  structures/accepted/erlotinib_b3lyp_accepted.xyz
  LAB_JOURNAL.md

- Job IDs / run IDs:
  Source GQD run:
  B3LYP-COOH-GQD-001

  Source Erlotinib run:
  B3LYP-ERLOTINIB-001

- Git commit:
  Pending

- Validation performed:
  Source COOH-GQD immutable log SHA256:
  bcc0062f2341239b8cc12a2f92ef14f714c558ca4acf3b2e7d73c92b5d1c8467

  Source Erlotinib immutable log SHA256:
  042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4

  Exported COOH-GQD XYZ:
  atoms = 75
  formula = C55H18O2
  SHA256 = 6f1067c16342a9b42c0798898771a72a93077667ebe8fd31b604d891b0d3511f

  Exported Erlotinib XYZ:
  atoms = 52
  formula = C22H23N3O4
  SHA256 = d203adfb4d245f8ef5e9a33248612e348e64ad49f5b1673711fec87cc68c939a

  export_final_xyz.py SHA256:
  cbbd57d19cc6a138c42e8b625d0dd0de092d1689f9fd6b7b515f6937900e8963

  inspect_drug.py SHA256:
  0713d981f9ea8250541473016bd1e2e7bc120b9f9acd78a41d984c61c677220f

  Erlotinib unique quinazoline core:
  --drug-core 6 7 8 9 10 11 12 13 14 18

  Erlotinib quinazoline-N edge candidates:
  atom 6
  atom 7

  Working pilot edge-polar choice:
  --drug-polar 6

  This remains subject to required visual confirmation of the accepted geometry before production submission.

  COOH-GQD functional-group mapping:
  carboxyl carbon = C58
  carbonyl oxygen = O73
  hydroxyl oxygen = O74
  hydroxyl hydrogen = H75

  Accepted B3LYP bond lengths:
  C58-O74 = 1.3952 A
  O74-H75 = 0.9711 A
  C58-O73 = 1.2543 A

  Graphene scaffold carbons:
  54
  status = PASS

- Result:
  The two authoritative monomer geometries required for the Erlotinib pilot have been exported directly from accepted immutable B3LYP logs with atom order preserved.

  The exact GQD COOH donor atoms and Erlotinib quinazoline core indices are now known.

- Problems encountered:
  None during coordinate export or structural mapping.

- Root cause:
  Not applicable.

- Correction:
  The previous planned Open Babel geometry export was replaced by direct cclib extraction from the accepted Gaussian logs to preserve atom ordering and source provenance explicitly.

  PM6 remains excluded from scientific complex-basin decisions. Complex construction will proceed deterministically from accepted B3LYP monomers to B3LYP-D3(BJ) production calculations.

- Why the correction was justified:
  The complex-construction stage requires exact fragment atom ordering for reproducibility and later BSSE/counterpoise analysis. Direct extraction from the accepted Gaussian source minimizes unnecessary coordinate reinterpretation.

  Dispersion is central to GQD-drug adsorption, so adsorption-basin and orientation decisions must be made at the dispersion-corrected B3LYP-D3(BJ) level rather than plain PM6.

- Decision / advancement gate:
  PASS — authoritative COOH-GQD and Erlotinib monomer coordinate sources are validated.

  PASS — Erlotinib quinazoline core mapping is structurally resolved.

  CONDITIONAL — Erlotinib atom 6 is the working edge-polar choice and requires visual confirmation before production submission.

  The workflow may advance to deterministic complex-builder implementation and validation.

- Archive / checksum status:
  Source Gaussian logs remain preserved in the immutable archive.
  Derived accepted XYZ checksums are recorded above.

- What remains:
  Implement and validate the corrected deterministic build_complex.py.
  Generate flat, slipped, and edge Erlotinib starting structures.
  Perform automated geometry QC.
  Visually confirm the three structures and Erlotinib edge-contact atom before submission.
  Update docs/computational_workflow.md and the complex-construction protocol with the finalized implementation and methodological rationale.
  Record the PM6-to-direct-DFT refinement explicitly as a reproducibility/methodological improvement rather than a dissertation-scope change.

- Next action:
  Commit the validated exporter, inspector, and accepted monomer XYZ files, then implement the corrected deterministic complex builder.

### Entry 041 — 2026-09-28 — COOH-GQD baseline geometry/topology audit and rebuild decision
- Scientific/build objective:
  Validate the accepted COOH-GQD structure before using it as the adsorption surface for Phase I drug-complex calculations.

- Starting state:
  The isolated COOH-GQD B3LYP run B3LYP-COOH-GQD-001 had previously passed optimization/frequency acceptance and archive closure.

  The corrected complex-construction workflow began with COOH-GQD–Erlotinib flat, slipped, and edge starting hypotheses.

- Commands / actions performed:
  Constructed preliminary Erlotinib flat, slipped, and edge complexes using the deterministic development builder.

  Performed automated interfragment clash analysis.

  Audited the canonicalized COOH-GQD graphene scaffold for planarity.

  Traced the warped geometry backward through the accepted B3LYP calculation to the PM6 source geometry and original PM6 Gaussian input.

  Performed distance-derived scaffold topology analysis.

  Tested minimal graph-repair hypotheses against the expected circumcoronene graph invariants, including six-membered-ring count.

- Files changed:
  LAB_JOURNAL.md

  Development artifacts currently remain untracked and have not been accepted:
  scripts/build_complex.py
  structures/complexes/erlotinib/*
  calculations/phase1_dft/b3lyp/inputs/cooh_gqd_erlotinib_*_b3lyp_optfreq_v01.com

- Job IDs / run IDs:
  Existing accepted source baseline:
  B3LYP-COOH-GQD-001

  No GQD-drug complex Gaussian jobs were submitted.

- Git commit:
  Pending

- Validation performed:
  Preliminary Erlotinib complex construction:
  flat:
    total atoms = 127
    core plane = 0.000 degrees
    nominal core z = 3.400 A
    minimum heavy-atom interfragment distance = 0.733 A
    status = FAIL_HEAVY_CLASH

  slipped:
    total atoms = 127
    core plane = 0.000 degrees
    nominal core z = 3.400 A
    minimum heavy-atom interfragment distance = 0.829 A
    status = FAIL_HEAVY_CLASH

  edge:
    total atoms = 127
    core plane angle = 80.000 degrees
    O...N contact = 3.000 A
    O-H...N angle = 180.000 degrees
    minimum heavy-atom interfragment distance = 2.925 A
    construction status = PASS

  Despite the edge construction pass, all complex work was placed on hold because the GQD surface itself required validation.

  Canonicalized final B3LYP COOH-GQD graphene scaffold:
    scaffold carbons = 54
    z_min = -2.2562 A
    z_max = +3.8493 A
    z_span = 6.1055 A
    plane RMS = 1.6887 A

  Geometry entering B3LYP:
    plane RMS = 1.5598 A
    z_span = 5.6912 A

  PM6-source geometry -> B3LYP first scaffold RMSD:
    0.000000 A

  Original PM6 input:
    plane RMS = 1.5598 A
    z_span = 5.6912 A

  Therefore the strong nonplanarity was already present in the original PM6 input geometry and was not created by the B3LYP optimization.

  Distance-derived original scaffold topology:
    formula = C55H18O2
    scaffold carbons = 54
    scaffold C-H bonds = 17
    carboxyl attachment = one scaffold carbon
    perceived scaffold C-C edges = 73

  Expected circumcoronene scaffold:
    scaffold carbons = 54
    scaffold C-C edges = 72
    C-C degree 2 = 18
    C-C degree 3 = 36
    cycle rank = 19
    six-membered carbon rings = 19

  Observed distance-derived degree distribution:
    C-C degree 2 = 18
    C-C degree 3 = 34
    C-C degree 4 = 2

  Degree-4 scaffold carbons:
    C4
    C14

  C4 and C14 are not directly bonded:
    C4...C14 distance = 3.7773 A

  Notable long perceived C-C contacts:
    C4-C19 = 1.6246 A
    C14-C54 = 1.6796 A

  Observed scaffold graph:
    V = 54
    E = 73
    cycle rank = 20

  Minimal topology-repair search:
    tested all allowed two-remove/one-add candidates associated with the two degree-4 carbons.

    Every tested candidate restored:
      E = 72
      degree-2 count = 18
      degree-3 count = 36
      cycle rank = 19
      connected graph = yes

    However, none restored the full expected circumcoronene six-membered-ring signature.

    Candidate six-cycle counts ranged from 12 to 15.

    signature-passing candidates = 0

- Result:
  The existing COOH-GQD geometry is not suitable for continued use as the authoritative circumcoronene adsorption surface.

  The problem predates PM6 and B3LYP optimization and is present in the original starting geometry.

  The structure cannot be defensibly repaired by a minimal manual bond or coordinate correction.

- Problems encountered:
  Flat and slipped Erlotinib construction produced severe interfragment clashes even though the nominal aromatic-core separation was 3.4 A.

  Investigation showed that the assumed graphene basal surface itself spans more than 6 A in the direction normal to its best-fit plane.

  Distance-derived topology is also inconsistent with the expected circumcoronene scaffold.

- Root cause:
  Upstream COOH-GQD starting-geometry construction/model implementation.

  The exact historical construction operation that produced the malformed starting coordinates has not yet been established, but the malformed geometry is demonstrably present before the archived PM6/B3LYP optimization sequence.

- Correction:
  Do not repair the warped structure manually.

  Preserve the original calculations and archives as provenance.

  Generate a new deterministic ideal circumcoronene C54H18 scaffold from a validated graphene lattice.

  Validate the unfunctionalized scaffold topology and geometry before functionalization.

  Replace one defined peripheral hydrogen with COOH to obtain C55H18O2.

  Validate formula, connectivity, edge count, degree distribution, cycle rank, ring topology, planarity, atom ordering, and functional-group connectivity before any quantum-chemical calculation.

  Recompute the corrected isolated COOH-GQD baseline before restarting complex construction.

- Why the correction was justified:
  Zero imaginary frequencies demonstrate that an optimization reached a local minimum for the supplied structure, but they do not establish that the supplied molecular model correctly represents the intended circumcoronene GQD.

  Phase I adsorption calculations require a scientifically valid GQD surface. Continuing with the malformed structure would propagate the starting-model defect into adsorption geometry, binding-energy, charge-transfer, pH, docking, and MD interpretations.

  A deterministic rebuild is more reproducible and defensible than manually manipulating the warped coordinates.

- Decision / advancement gate:
  FAIL — existing COOH-GQD geometry is not authorized for new complex calculations.

  HOLD — all preliminary Erlotinib complex structures, including the geometrically passing edge pose, remain development artifacts only.

  PASS — investigation established that the defect predates the PM6/B3LYP sequence.

  PASS — manual minimal topology repair is rejected.

  AUTHORIZED NEXT STEP — build and validate a new deterministic circumcoronene C54H18 scaffold before adding COOH.

- Archive / checksum status:
  Previously accepted COOH-GQD PM6/B3LYP source files and immutable archives are retained unchanged for provenance.

  No previously archived file is deleted or overwritten.

  No preliminary GQD-drug complex job was submitted.

- What remains:
  Build deterministic ideal circumcoronene C54H18.
  Validate C54 graph before hydrogenation acceptance.
  Validate C54H18 formula and peripheral hydrogens.
  Select and document the COOH substitution site.
  Generate C55H18O2.
  Validate corrected COOH-GQD geometry and topology.
  Establish new PM6/B3LYP run IDs without overwriting historical runs.
  Supersede the old GQD baseline explicitly rather than deleting it.
  Update docs/computational_workflow.md.
  Update docs/complex_construction_protocol.md.
  Resume Erlotinib complex construction only after the corrected GQD baseline passes all gates.

- Next action:
  Implement a deterministic ideal circumcoronene scaffold generator and validate its graph before performing any QM calculation.

### Entry 042 — 2026-10-02 — Deterministic circumcoronene rebuild and parent-structure validation
- Scientific/build objective:
  Rebuild the circumcoronene parent structure from a deterministic graphene lattice after the previous COOH-GQD starting geometry failed the topology and planarity audit.

- Starting state:
  Entry 041 established that the previous COOH-GQD baseline was unsuitable for continued adsorption calculations and authorized a deterministic rebuild from an ideal circumcoronene C54 scaffold.

  Existing preliminary Erlotinib complex structures and scripts remain quarantined and are not part of this rebuild checkpoint.

- Commands / actions performed:
  Constructed an ideal shell-radius-2 hexagonal graphene lattice corresponding to 19 fused six-membered rings.

  Implemented scripts/build_circumcoronene.py with deterministic atom ordering and fail-before-write graph validation.

  Generated structures/prepared/circumcoronene_c54_scaffold_v01.xyz only after the internal C54 graph/lattice gate passed.

  Independently reconstructed the C-C graph from the written XYZ coordinates and validated the scaffold without importing the generator.

  Implemented scripts/hydrogenate_circumcoronene.py to add one hydrogen to each of the 18 degree-2 boundary carbons.

  Preserved C1-C54 ordering and appended the 18 hydrogens deterministically from ascending boundary-carbon index.

  Generated structures/prepared/circumcoronene_c54h18_v01.xyz only after the hydrogenation gate passed.

  Independently reconstructed C-C and C-H connectivity from the written C54H18 XYZ and validated the complete parent molecule.

  Performed a D6 edge-site symmetry audit.

  Performed a representative Class-1 versus Class-2 steric-exposure audit.

  Prototyped monocarboxylation at one representative site from each symmetry class.

  Performed a 10-degree rigid torsional-clearance scan about the parent-C--C(COOH) axis for both site classes.

- Files changed:
  LAB_JOURNAL.md
  scripts/build_circumcoronene.py
  scripts/hydrogenate_circumcoronene.py
  structures/prepared/circumcoronene_c54_scaffold_v01.xyz
  structures/prepared/circumcoronene_c54h18_v01.xyz

- Job IDs / run IDs:
  No Gaussian jobs were submitted.

- Git commit:
  Pending

- Validation performed:
  C54 generator-internal validation:
    hexagonal cells = 19
    carbon vertices = 54
    C-C edges = 72
    degree-2 carbons = 18
    degree-3 carbons = 36
    boundary carbons = 18
    connected graph = yes
    cycle rank = 19
    six-membered cycles = 19
    C-C edge length = 1.420000 A
    z span = 0.000000 A
    maximum C...C span = 12.379273 A
    C54 GRAPH/LATTICE GATE = PASS

  Independent written-XYZ C54 validation:
    formula = C54
    C-C edges = 72
    degree-2 carbons = 18
    degree-3 carbons = 36
    cycle rank = 19
    six-membered cycles = 19
    nearest nonbonded C...C = 2.45951214 A
    centrosymmetric coordinates = yes
    INDEPENDENT C54 XYZ GATE = PASS

  C54 generator SHA256:
    326b59d972b372ffb8fb997184ec048275692afa0c8adadfea412b4b02cb3413

  C54 scaffold XYZ SHA256:
    c48d2b9c3f7ac58d59cbda613d3304c9b823737f551aa2179bb341bf9de0203f

  C54H18 hydrogenation validation:
    input carbons = 54
    C-C edges = 72
    boundary carbons = 18
    interior carbons = 36
    hydrogens generated = 18
    total atoms = 72
    formula = C54H18
    C-H min/max = 1.09000000 A
    H-C-C min/max = 120.000000 degrees
    nearest-H-parent check = true
    nearest non-parent H...C = 2.179977 A
    minimum H...H = 2.459512 A
    z span = 0.00000000 A
    centrosymmetric coordinates = yes
    C54H18 HYDROGENATION GATE = PASS

  Independent written-XYZ C54H18 validation:
    declared atoms = 72
    parsed atoms = 72
    formula = C54H18
    C1-C54 ordering = true
    H55-H72 ordering = true
    unique coordinates = true
    C-C edges = 72
    C-degree 2 = 18
    C-degree 3 = 36
    boundary carbons = 18
    interior carbons = 36
    connected = true
    cycle rank = 19
    six-membered cycles = 19
    C-H bonds = 18
    hydrogens with exactly one carbon parent = 18
    boundary carbons with one H = 18
    interior carbons with H = 0
    all 54 carbons total degree = 3
    INDEPENDENT C54H18 XYZ GATE = PASS

  C54H18 hydrogenation-script SHA256:
    16fe093342acc19f6905691b3cb3d2786be59e1aaf8e853d3af957e5288773c5

  C54H18 XYZ SHA256:
    226f0401e0a690645ca9d5d85304ebac51da41321fc953c5148a74ab938b072b

  Edge-site symmetry audit:
    peripheral C-H sites = 18
    symmetry classes = 2

    Class 1:
      size = 12
      representative = C1/H55
      boundary-carbon radius = 6.18963650 A

    Class 2:
      size = 6
      representative = C3/H57
      boundary-carbon radius = 5.68000000 A

    EDGE-SITE SYMMETRY AUDIT = PASS

  Representative radial steric-exposure comparison:
    Class 1 and Class 2 showed essentially identical outward-ray nearest-contact distances.

    The small difference in neighbor counts was not considered sufficient evidence to select one class as chemically preferred.

  Initial planar COOH prototypes:
    both representatives produced C55H18O2 with correct internal starting geometry.

    Class 1 planar shortest oxygen contact:
      1.72461591 A

    Class 2 planar shortest oxygen contact:
      1.67606682 A

    Therefore a coplanar initial COOH geometry was rejected as the production starting orientation.

  Rigid COOH torsional-clearance scan:
    scan increment = 10 degrees

    Class 1 best:
      torsion = 90 or 270 degrees
      O-min = 2.866025 A
      acid-H-min = 3.267988 A
      heavy-min = 2.359174 A

    Class 2 best:
      torsion = 90 or 270 degrees
      O-min = 2.866025 A
      acid-H-min = 3.267988 A
      heavy-min = 2.359174 A

    The +90 and 270 degree solutions are mirror-related orientations relative to the planar parent structure.

- Result:
  A deterministic and independently validated circumcoronene C54H18 parent structure has been established.

  The corrected parent does not inherit the strong nonplanarity or topology defect of the previous COOH-GQD starting model.

  The 18 peripheral C-H positions separate into two symmetry-distinct substitution classes: one 12-site class and one 6-site class.

  Steric diagnostics do not justify declaring either site class chemically preferred before quantum-chemical comparison.

- Problems encountered:
  Initial planar COOH prototypes produced short oxygen-edge contacts.

- Root cause:
  The initial carboxyl group was placed coplanar with the graphene scaffold, producing avoidable steric proximity to neighboring edge hydrogens.

- Correction:
  Use an out-of-plane initial COOH torsion.

  Retain one representative monocarboxylated structure from each of the two symmetry-distinct edge-site classes.

  Use +90 degrees as the deterministic starting torsion convention because +90 and 270 degrees give equivalent clearance and are mirror-related relative to the planar parent scaffold.

- Why the correction was justified:
  Selecting a symmetry class solely from radial position or simple steric counts would impose an unsupported chemical preference.

  Comparing one representative from each symmetry class reduces the 18 nominal substitution sites to the two genuinely distinct parent-site environments while preserving scientific completeness.

  The out-of-plane starting torsion substantially improves initial oxygen-edge clearance without altering the internal carboxylic-acid geometry.

- Decision / advancement gate:
  PASS — deterministic C54 scaffold accepted.

  PASS — independently validated C54 scaffold accepted.

  PASS — deterministic C54H18 parent accepted.

  PASS — independently validated C54H18 parent accepted.

  PASS — two symmetry-distinct edge-site classes established.

  HOLD — no single COOH substitution class is yet designated the authoritative COOH-GQD model.

  AUTHORIZED NEXT STEP — construct one C55H18O2 candidate from Class 1 and one from Class 2 using the deterministic +90-degree initial COOH torsion, then independently validate both structures before any QM calculation.

- Archive / checksum status:
  No previous archive was overwritten.

  No new Gaussian calculation was submitted.

  Parent rebuild artifacts remain local pending this checkpoint commit.

- What remains:
  Implement deterministic COOH functionalization script.
  Generate Class-1 and Class-2 C55H18O2 candidates.
  Independently validate both written XYZ structures.
  Establish atom mapping for scaffold, carboxyl group, and remaining hydrogens.
  Create new PM6/B3LYP calculation versions without overwriting historical GQD runs.
  Compare the two symmetry-class candidates quantum chemically.
  Select and document the authoritative COOH-GQD baseline.
  Resume drug-complex construction only after corrected COOH-GQD acceptance.

- Next action:
  Commit the validated circumcoronene parent-rebuild checkpoint, then implement deterministic two-class monocarboxylation.

### Entry 043 — 2026-10-04 — Two-class COOH-GQD construction and independent validation
- Scientific/build objective:
  Construct and independently validate one monocarboxylated circumcoronene candidate from each of the two symmetry-distinct peripheral C-H site classes identified in Entry 042.

- Starting state:
  The deterministic C54 scaffold and C54H18 circumcoronene parent were validated and committed at 7c3f770.

  The 18 peripheral C-H sites had been reduced by symmetry to:
    Class 1 — 12 equivalent sites; representative C1/H55.
    Class 2 — 6 equivalent sites; representative C3/H57.

  A torsional-clearance scan established +90 degrees as the deterministic initial COOH torsion convention.

  No symmetry class had yet been selected as the authoritative COOH-GQD baseline.

- Commands / actions performed:
  Implemented scripts/functionalize_circumcoronene_cooh.py.

  The script verifies the SHA256 of the validated C54H18 parent before construction.

  Constructed one Class-1 candidate by replacing source H55 attached to C1.

  Constructed one Class-2 candidate by replacing source H57 attached to C3.

  Preserved C1-C54 graphene coordinates exactly.

  Preserved the 17 retained edge-hydrogen coordinates exactly.

  Standardized the output atom ordering for both candidates:
    C1-C54 = graphene scaffold.
    H55-H71 = retained edge hydrogens in source order.
    C72 = carboxyl carbon.
    O73 = carbonyl oxygen.
    O74 = hydroxyl oxygen.
    H75 = acidic hydroxyl hydrogen.

  Used identical deterministic starting COOH geometry for both candidates:
    parent-C--C72 = 1.49 A.
    C72=O73 = 1.23 A.
    C72-O74 = 1.36 A.
    O74-H75 = 0.97 A.
    Cparent-C72-O angles = 120 degrees.
    O73-C72-O74 = 120 degrees.
    C72-O74-H75 = 108 degrees.
    COOH/scaffold starting plane angle = 90 degrees.

  Generated:
    structures/prepared/cooh_gqd_class1_c1_v01.xyz
    structures/prepared/cooh_gqd_class2_c3_v01.xyz

  Independently audited both written XYZ files without importing the functionalization script.

- Files changed:
  LAB_JOURNAL.md
  scripts/functionalize_circumcoronene_cooh.py
  structures/prepared/cooh_gqd_class1_c1_v01.xyz
  structures/prepared/cooh_gqd_class2_c3_v01.xyz

- Job IDs / run IDs:
  No Gaussian jobs were submitted.

- Git commit:
  Pending

- Validation performed:
  Functionalization script SHA256:
    a9bd98d63ea15abe3e36400864213857810c91ce74a07a2926fcf2620f12c507

  Class 1 candidate:
    representative = C1/H55
    formula = C55H18O2
    atoms = 75
    standardized output ordering = PASS
    C1-C54 scaffold unchanged = PASS
    retained parent-H coordinates unchanged = PASS
    initial COOH construction gate = PASS

    XYZ SHA256:
      33cda2addb0a7962dacab5fe3816a1935a520dbf8f183a57058c145c8ac01571

    Independent written-XYZ audit:
      lines = 77
      declared atoms = 75
      parsed atoms = 75
      formula = C55H18O2
      standard atom ordering = true
      provenance comment = true
      C1-C54 scaffold unchanged = true
      17 retained-H coordinates preserved = true
      total distance-derived bonds = 93
      C-C bonds = 73
      C-H bonds = 17
      C-O bonds = 2
      O-H bonds = 1
      connected = true
      full cycle rank = 19
      graphene C-C edges = 72
      graphene degree-2 carbons = 18
      graphene degree-3 carbons = 36
      six-membered cycles = 19
      recovered substitution carbon = C1
      expected substitution carbon = C1
      all scaffold carbons total degree 3 = true
      C72 degree = 3
      O73 degree = 1
      O74 degree = 2
      H75 degree = 1
      all retained edge hydrogens degree 1 = true
      standardized COOH connectivity only = true
      C1-C72 = 1.49000000 A
      C72-O73 = 1.23000000 A
      C72-O74 = 1.36000000 A
      O74-H75 = 0.97000000 A
      COOH/scaffold plane angle = 90.000000 degrees
      scaffold z span = 0.00000000 A
      INDEPENDENT CLASS1 COOH XYZ GATE = PASS

  Class 2 candidate:
    representative = C3/H57
    formula = C55H18O2
    atoms = 75
    standardized output ordering = PASS
    C1-C54 scaffold unchanged = PASS
    retained parent-H coordinates unchanged = PASS
    initial COOH construction gate = PASS

    XYZ SHA256:
      c1c4856b9f7dc618ec4757dc131c844a82bbee473ddd114a3457ef8fe7815b73

    Independent written-XYZ audit:
      lines = 77
      declared atoms = 75
      parsed atoms = 75
      formula = C55H18O2
      standard atom ordering = true
      provenance comment = true
      C1-C54 scaffold unchanged = true
      17 retained-H coordinates preserved = true
      total distance-derived bonds = 93
      C-C bonds = 73
      C-H bonds = 17
      C-O bonds = 2
      O-H bonds = 1
      connected = true
      full cycle rank = 19
      graphene C-C edges = 72
      graphene degree-2 carbons = 18
      graphene degree-3 carbons = 36
      six-membered cycles = 19
      recovered substitution carbon = C3
      expected substitution carbon = C3
      all scaffold carbons total degree 3 = true
      C72 degree = 3
      O73 degree = 1
      O74 degree = 2
      H75 degree = 1
      all retained edge hydrogens degree 1 = true
      standardized COOH connectivity only = true
      C3-C72 = 1.49000000 A
      C72-O73 = 1.23000000 A
      C72-O74 = 1.36000000 A
      O74-H75 = 0.97000000 A
      COOH/scaffold plane angle = 90.000000 degrees
      scaffold z span = 0.00000000 A
      INDEPENDENT CLASS2 COOH XYZ GATE = PASS

  The shortest reported nonbonded distances involving C72/H75 and O73/O74 are intrafunctional-group geometric relationships and did not correspond to unintended graphene-edge bonds.

- Result:
  Two independently validated C55H18O2 starting structures now represent the two genuinely distinct monocarboxylation site classes of the validated C54H18 parent.

  Both candidates use the same functional-group atom indices and the same deterministic starting geometry, allowing a controlled quantum-chemical comparison.

  Neither Class 1 nor Class 2 is presently designated as the authoritative COOH-GQD baseline.

- Problems encountered:
  No construction or topology failure occurred in the permanent two-class build.

  The earlier planar COOH starting orientation had produced unnecessarily short edge contacts; this was corrected before permanent candidate generation.

- Root cause:
  The planar prototype placed the carboxyl group in an unfavorable starting orientation relative to neighboring edge hydrogens.

- Correction:
  Use the reproducibly selected +90-degree out-of-plane starting torsion for both symmetry classes.

- Why the correction was justified:
  The +90-degree orientation was selected from an explicit torsional-clearance scan and gives the same maximum clearance as its mirror-related 270-degree orientation.

  Applying the same convention to both symmetry classes avoids introducing an orientation bias into the subsequent energy comparison.

- Decision / advancement gate:
  PASS — Class-1 C55H18O2 construction accepted as a validated QM starting candidate.

  PASS — Class-2 C55H18O2 construction accepted as a validated QM starting candidate.

  PASS — common C72/O73/O74/H75 functional-group mapping established.

  HOLD — neither symmetry class is yet the authoritative isolated COOH-GQD baseline.

  HOLD — drug-complex construction remains unauthorized.

  AUTHORIZED NEXT STEP — create new isolated-GQD quantum-chemical comparison inputs for both candidates without overwriting or reusing the historical malformed GQD calculation lineage.

- Archive / checksum status:
  Historical GQD calculations remain immutable and are not overwritten.

  No new Gaussian job has yet been submitted.

  New Class-1 and Class-2 starting XYZ files remain local pending this checkpoint commit.

- What remains:
  Commit the two-class functionalization checkpoint.
  Define new run/version identifiers for corrected Class-1 and Class-2 isolated-GQD calculations.
  Prepare quantum-chemical inputs for both symmetry classes.
  Validate all generated Gaussian inputs before submission.
  Optimize and compare the two symmetry-class candidates.
  Confirm topology, planarity/geometry behavior, convergence, frequencies, and relative energy.
  Select and document the authoritative corrected COOH-GQD baseline.
  Update downstream GQD-dependent files only after baseline selection.
  Resume complex construction only after corrected baseline acceptance.

- Next action:
  Commit the validated two-class COOH-GQD construction checkpoint before creating new Gaussian inputs.

### Entry 044 — 2026-10-04 — Reconcile scientific scope and computational workflow after GQD rebuild
- Scientific/build objective:
  Reconcile the canonical scientific-scope and computational-workflow documents with the corrected circumcoronene rebuild and two-class COOH-GQD construction before generating any new quantum-chemical inputs.

- Starting state:
  The historical isolated COOH-GQD lineage had previously passed numerical PM6/B3LYP quality-control gates.

  Subsequent geometry/topology auditing established that the historical GQD starting structure did not reproduce the intended ideal circumcoronene scaffold.

  The corrected deterministic rebuild produced a validated C54H18 parent and two independently validated C55H18O2 monocarboxylated candidates representing the two symmetry-distinct edge-site classes.

  The two-class construction milestone was committed and remotely closed at Git commit 5ff3437.

- Commands / actions performed:
  Reviewed the existing GQD structure-status language in docs/scientific_scope.md.

  Reviewed the existing Phase I preparation, PM6, and B3LYP advancement rules in docs/computational_workflow.md.

  Replaced the obsolete description of PM6-COOH-GQD-005 as the current accepted structural baseline.

  Preserved PM6-COOH-GQD-005 and B3LYP-COOH-GQD-001 as immutable historical provenance records while explicitly marking the associated historical v01 structural baseline as scientifically superseded.

  Added the corrected deterministic C54H18 parent and the validated Class-1 and Class-2 C55H18O2 candidates to the canonical scope description.

  Added the standardized corrected functional-group atom mapping:
    C1-C54 = graphene scaffold.
    H55-H71 = retained edge hydrogens.
    C72 = carboxyl carbon.
    O73 = carbonyl oxygen.
    O74 = hydroxyl oxygen.
    H75 = acidic hydroxyl hydrogen.

  Updated the current scope-status table:
    historical COOH-GQD v01 baseline = SUPERSEDED.
    corrected COOH-GQD candidates = VALIDATED FOR QM START.
    authoritative COOH-GQD baseline = PENDING QM COMPARISON.
    final drug set = LOCKED.

  Replaced the old generic/manual GQD-preparation description in the computational workflow with the deterministic script-based rebuild path.

  Updated the PM6 workflow to use versioned input naming and explicitly identify the corrected GQD work as a new v02 lineage.

  Added a mandatory post-PM6 molecular-model advancement gate for corrected COOH-GQD candidates.

  Updated the B3LYP workflow to require a post-DFT molecular-model audit in addition to normal termination, completed optimization, and zero imaginary frequencies.

  Preserved the established primary DFT method:
    B3LYP-D3(BJ)/6-31G(d,p)
    EmpiricalDispersion=GD3BJ
    SMD water

  Preserved the established PM6-to-B3LYP transition rule:
    use the corresponding PM6 checkpoint geometry through %oldchk and geom=check.
    do not carry guess=read across the PM6-to-DFT method change.

  Clarified that the previously accepted isolated drug baselines remain valid and are not recomputed solely because the GQD structural model was rebuilt.

  Removed wording that described the historical v01 GQD lineage as manually prepared because the exact historical construction operation was not established by the audit.

- Files changed:
  LAB_JOURNAL.md
  docs/scientific_scope.md
  docs/computational_workflow.md

- Job IDs / run IDs:
  No Gaussian jobs were created or submitted.

- Git commit:
  Pending

- Validation performed:
  git diff --check returned no output.

  docs/scientific_scope.md now records:
    historical COOH-GQD v01 baseline = SUPERSEDED.
    corrected COOH-GQD candidates = VALIDATED FOR QM START.
    authoritative COOH-GQD baseline = PENDING QM COMPARISON.
    final drug set = LOCKED.

  docs/computational_workflow.md now records:
    deterministic corrected GQD preparation.
    corrected GQD v02 PM6/B3LYP lineage.
    independent post-PM6 topology/geometry audit.
    post-DFT molecular-model audit.
    Class-1 versus Class-2 corrected isolated-GQD comparison.

  Historical-construction wording was checked and corrected to:
    historical v01 GQD lineage is retained for provenance but is
    not reused as the corrected structural baseline.

- Result:
  The canonical scientific-scope and computational-workflow documents now match the corrected GQD rebuild state.

  Historical numerical acceptance is preserved as provenance without being treated as proof that the historical molecular model was structurally correct.

  The corrected two-class GQD candidates are now the only structures authorized to enter the new isolated-GQD QM comparison.

- Problems encountered:
  The prior canonical documents still described the historical PM6 GQD geometry as the accepted current structure.

  The prior workflow advanced PM6 structures based primarily on Gaussian convergence and did not require an independent post-PM6 molecular-model audit.

  One draft reconciliation sentence initially described the historical v01 lineage as manually prepared even though the exact historical construction operation had not been established.

- Root cause:
  The canonical documentation predated the geometry/topology audit and deterministic GQD rebuild.

- Correction:
  Reconcile the canonical scope and workflow with the validated rebuild while retaining all historical calculations as immutable provenance.

  Require independent molecular-model validation after PM6 and again after B3LYP for corrected COOH-GQD candidates.

  Avoid unsupported statements about the exact historical construction method.

- Why the correction was justified:
  Numerical optimization, normal termination, and frequency acceptance do not by themselves establish that the intended molecular model was constructed correctly.

  The corrected workflow now separates computational convergence from molecular-model validity.

  Retaining historical runs while explicitly superseding their structural baseline preserves reproducibility without rewriting prior scientific history.

- Decision / advancement gate:
  PASS — canonical scientific scope reconciled with corrected GQD rebuild.

  PASS — canonical Phase I workflow reconciled with corrected GQD rebuild.

  PASS — corrected isolated-GQD work designated as a new v02 QM lineage.

  PASS — post-PM6 topology/geometry validation required before B3LYP advancement.

  PASS — post-B3LYP molecular-model validation required before scientific acceptance.

  HOLD — neither Class 1 nor Class 2 is yet the authoritative COOH-GQD baseline.

  HOLD — drug-complex construction remains unauthorized.

  AUTHORIZED NEXT STEP — commit the documentation-reconciliation checkpoint, then define and generate the corrected Class-1 and Class-2 PM6 v02 inputs and run identifiers.

- Archive / checksum status:
  No historical archive file was modified or overwritten.

  No new Gaussian input or checkpoint was created during this reconciliation.

  No Gaussian job was submitted.

- What remains:
  Commit and remotely close the documentation-reconciliation checkpoint.
  Freeze corrected PM6 and B3LYP run identifiers for Class 1 and Class 2.
  Generate corrected PM6 v02 Gaussian inputs from the validated XYZ candidates.
  Independently validate the generated Gaussian inputs before submission.
  Submit PM6 candidates.
  Audit final PM6 geometries before B3LYP advancement.
  Generate and run corrected B3LYP v02 calculations only after PM6 advancement gates pass.
  Compare the two symmetry-class candidates and select the authoritative corrected COOH-GQD baseline.
  Resume complex construction only after corrected baseline acceptance.

- Next action:
  Stage and review the reconciliation checkpoint before commit.

### Entry 045 — 2026-10-05 — Corrected COOH-GQD PM6 v02 input generation and independent validation
- Scientific/build objective:
  Establish reproducible PM6 pre-optimization inputs for the two validated corrected COOH-GQD symmetry-class candidates and independently verify the inputs before any Gaussian submission.

- Starting state:
  The documentation-reconciliation checkpoint was remotely closed at Git commit 44e9810.

  The historical COOH-GQD v01 structural baseline remains scientifically superseded.

  Two corrected C55H18O2 starting candidates are validated for quantum-chemical work:
    Class 1 representative = C1/H55 substitution class.
    Class 2 representative = C3/H57 substitution class.

  Neither candidate is yet the authoritative isolated COOH-GQD baseline.

  Drug-complex construction remains on HOLD.

- Commands / actions performed:
  Verified the corrected source XYZ files and SHA-256 hashes.

  Verified the unified Gaussian runner interface and existing PM6 naming/resource conventions.

  Created a deterministic PM6 input-generation utility:
    scripts/build_cooh_gqd_pm6_inputs.py

  The generator validates source-file checksums, atom count, formula, standardized atom ordering, and Cartesian parseability before rendering any Gaussian input.

  The generator was first executed in validation-only mode.

  Dry-run validation passed for both corrected candidates and confirmed that no v02 Gaussian input was written prematurely.

  The same validated generator was then executed with --write to create exactly two corrected PM6 v02 Gaussian inputs.

  Frozen PM6 run identifiers:
    PM6-COOH-GQD-C1-006
    PM6-COOH-GQD-C2-007

  Corrected PM6 v02 inputs:
    calculations/phase1_dft/pm6/inputs/cooh_gqd_class1_c1_pm6_opt_v02.com
    calculations/phase1_dft/pm6/inputs/cooh_gqd_class2_c3_pm6_opt_v02.com

  Corresponding planned checkpoints:
    archive/chk/cooh_gqd_class1_c1_pm6_opt_v02.chk
    archive/chk/cooh_gqd_class2_c3_pm6_opt_v02.chk

  Both inputs use:
    #p PM6 opt SCF=XQC
    %mem=8GB
    %nprocshared=8
    charge = 0
    multiplicity = 1

  An independent audit was then performed without importing or relying on the input-generation script.

  The independent audit verified:
    75 atoms in each input.
    molecular formula C55H18O2.
    C1-C54 = graphene scaffold.
    H55-H71 = retained edge hydrogens.
    C72 = carboxyl carbon.
    O73 = carbonyl oxygen.
    O74 = hydroxyl oxygen.
    H75 = acidic hydroxyl hydrogen.
    charge/multiplicity = 0 1.
    route = #p PM6 opt SCF=XQC.
    resources = 8 GB / 8 cores.
    exact XYZ-to-Gaussian Cartesian transfer.
    absence of geom=check.
    absence of guess=read.
    absence of freq.
    absence of B3LYP/GD3/SCRF keywords.

  A preexisting-output collision check was also performed for the two planned checkpoints, two planned logs, and two planned provenance files.

  All six destinations were clear.

- Files changed:
  LAB_JOURNAL.md
  scripts/build_cooh_gqd_pm6_inputs.py
  calculations/phase1_dft/pm6/inputs/cooh_gqd_class1_c1_pm6_opt_v02.com
  calculations/phase1_dft/pm6/inputs/cooh_gqd_class2_c3_pm6_opt_v02.com

- Job IDs / run IDs:
  PM6-COOH-GQD-C1-006 — defined, not submitted.
  PM6-COOH-GQD-C2-007 — defined, not submitted.

  No PBS job IDs exist yet.

- Git commit:
  Pending

- Validation performed:
  Generator Python syntax check:
    PASS

  Generator SHA-256:
    ceef56efd5de161f04fb7b9aeb55debb5fb21e0389f969323f162443fd4b8999

  Class 1 source:
    structures/prepared/cooh_gqd_class1_c1_v01.xyz
    SHA-256:
    33cda2addb0a7962dacab5fe3816a1935a520dbf8f183a57058c145c8ac01571

  Class 2 source:
    structures/prepared/cooh_gqd_class2_c3_v01.xyz
    SHA-256:
    c1c4856b9f7dc618ec4757dc131c844a82bbee473ddd114a3457ef8fe7815b73

  Class 1 PM6 v02 input:
    calculations/phase1_dft/pm6/inputs/cooh_gqd_class1_c1_pm6_opt_v02.com
    SHA-256:
    41a96cda2410d1c0bcdc5d0f77bb5259f4d0e486b56a381e713331aec1b94608

  Class 2 PM6 v02 input:
    calculations/phase1_dft/pm6/inputs/cooh_gqd_class2_c3_pm6_opt_v02.com
    SHA-256:
    7bd0dd5610afdf46159ff9cca4d0608caa3009859ba2590c4ae2b0be735524e9

  Independent Class 1 input audit:
    PASS

  Independent Class 2 input audit:
    PASS

  Independent PM6 v02 input gate:
    PASS

  Preexisting output/checkpoint/provenance collision gate:
    PASS — all six planned destinations clear.

- Result:
  Two reproducible and independently validated corrected PM6 v02 inputs now exist for the two symmetry-distinct COOH-GQD candidates.

  The structural source files remain the validated corrected XYZ candidates created during the rebuild. The v02 designation identifies the corrected quantum-chemical calculation lineage and does not rewrite the immutable prepared-structure history.

  No Gaussian calculation has yet been submitted.

- Problems encountered:
  None during input generation or independent validation.

- Root cause:
  Not applicable.

- Correction:
  Not applicable.

- Why the correction was justified:
  Not applicable.

- Decision / advancement gate:
  PASS — corrected Class 1 source XYZ validated against expected checksum.

  PASS — corrected Class 2 source XYZ validated against expected checksum.

  PASS — deterministic PM6 v02 input generator validated.

  PASS — Class 1 PM6 v02 input independently validated.

  PASS — Class 2 PM6 v02 input independently validated.

  PASS — exact XYZ-to-input Cartesian transfer confirmed for both candidates.

  PASS — no preexisting checkpoint, log, or provenance collision detected.

  HOLD — neither PM6 calculation is submitted until this input-generation checkpoint is committed and remotely closed.

  HOLD — neither corrected candidate may advance to B3LYP solely because PM6 later converges; each final PM6 geometry must pass the required independent topology/geometry audit.

  HOLD — neither Class 1 nor Class 2 is yet the authoritative isolated COOH-GQD baseline.

  HOLD — drug-complex construction remains unauthorized.

  AUTHORIZED NEXT STEP — commit and remotely close the validated PM6 v02 input-generation checkpoint, then submit PM6-COOH-GQD-C1-006 and PM6-COOH-GQD-C2-007 using the established Maple Gaussian runner and PM6 resource overrides.

- Archive / checksum status:
  No historical archive file was modified or overwritten.

  No PM6 v02 log exists yet.

  No PM6 v02 checkpoint exists yet.

  No PM6 v02 provenance file exists yet.

  Input and source SHA-256 values are recorded above.

- What remains:
  Commit and remotely close the PM6 v02 input-generation checkpoint.
  Submit both corrected PM6 candidates.
  Record PBS job IDs.
  Monitor Gaussian completion without modifying active calculations.
  Run standard Gaussian QC.
  Independently audit each final PM6 geometry for composition, connectivity, circumcoronene topology, unintended bonding, and scaffold distortion.
  Advance only PM6 candidates that pass both computational and molecular-model gates.
  Generate corrected B3LYP v02 inputs only after PM6 advancement.
  Compare the two corrected symmetry classes at the final DFT level before selecting the authoritative COOH-GQD baseline.
  Resume complex construction only after corrected baseline acceptance.

- Next action:
  Selectively stage and review the PM6 v02 input-generation checkpoint before commit.

### Entry 046 — 2026-10-06 — COOH-GQD PM6 v02 failure diagnosis and validated v03 retry preparation
- Scientific/build objective: Diagnose the immediate Gaussian failure of the corrected COOH-GQD Class-1 and Class-2 PM6 jobs, preserve the failed execution history, correct the input-generation defect, and prepare independently validated immutable retry inputs before resubmission.
- Starting state: Corrected COOH-GQD Class-1 and Class-2 structures had passed structural validation and their PM6 v02 inputs were committed at Git checkpoint 89dccbd. PM6-COOH-GQD-C1-006 and PM6-COOH-GQD-C2-007 were submitted as PBS jobs 7818072.maple and 7818090.maple, respectively.
- Commands / actions performed: Inspected PBS history, Gaussian logs, provenance, and QC summaries; compared the failed v02 file endings byte-for-byte with known successful historical Gaussian inputs; identified the missing terminal blank record after the Cartesian molecular specification; recorded both failed executions in run_log.tsv; added a reusable Gaussian ZSymb/EOF troubleshooting record; updated scripts/build_cooh_gqd_pm6_inputs.py to create a new immutable v03 retry lineage and enforce the terminal blank-line requirement; generated the new v03 inputs; performed independent content, mapping, coordinate, resource, keyword, and EOF validation.
- Files changed: LAB_JOURNAL.md; run_log.tsv; docs/troubleshooting.md; scripts/build_cooh_gqd_pm6_inputs.py; calculations/phase1_dft/pm6/inputs/cooh_gqd_class1_c1_pm6_opt_v03.com; calculations/phase1_dft/pm6/inputs/cooh_gqd_class2_c3_pm6_opt_v03.com; calculations/phase1_dft/pm6/prov/PM6-COOH-GQD-C1-006.prov; calculations/phase1_dft/pm6/prov/PM6-COOH-GQD-C2-007.prov; calculations/phase1_dft/pm6/summaries/cooh_gqd_class1_c1_pm6_opt_v02.summary.txt; calculations/phase1_dft/pm6/summaries/cooh_gqd_class2_c3_pm6_opt_v02.summary.txt.
- Job IDs / run IDs: PM6-COOH-GQD-C1-006 / 7818072.maple; PM6-COOH-GQD-C2-007 / 7818090.maple. Corrected retry IDs reserved as PM6-COOH-GQD-C1-008 and PM6-COOH-GQD-C2-009; no retry jobs submitted yet.
- Git commit: Pending.
- Validation performed: Both failed v02 runs recorded gaussian_exit=1 and qc_exit=2 with Gaussian Link 101/ZSymb termination before SCF. Failed v02 inputs were confirmed to end with one newline byte rather than the required terminal blank record. Known successful project Gaussian inputs ended with two newline bytes. Failed v02 input hashes remained unchanged: Class-1 41a96cda2410d1c0bcdc5d0f77bb5259f4d0e486b56a381e713331aec1b94608; Class-2 7bd0dd5610afdf46159ff9cca4d0608caa3009859ba2590c4ae2b0be735524e9. Updated generator SHA256=df9fd8880121e75450ea96ac083a07dbdea881a6556c479db48b4131ceb1bd84. Corrected v03 input SHA256 values: Class-1=1d9a0aa10d52aaf5f17f8774bbcfda75a02032621dfee4dcb2984d5452780c3c; Class-2=7e956523a4bcc120fde2153866cb6606f3a8762f66cec0725ba0a442bcb4397e. Independent v03 audit passed for both candidates: 75 atoms, C55H18O2, charge/multiplicity 0 1, exact source-coordinate preservation, standardized atom order C1-C54/H55-H71/C72-O73-O74-H75, route #p PM6 opt SCF=XQC, 8 GB memory, 8 processors, prohibited keyword absence, and exactly two terminal newline bytes representing one required blank record.
- Result: The v02 executions failed because of Gaussian input-file termination formatting before any SCF or geometry optimization occurred. No chemical or convergence conclusion can be drawn from PM6-COOH-GQD-C1-006 or PM6-COOH-GQD-C2-007. Corrected immutable v03 retry inputs have been generated and independently validated.
- Problems encountered: Both corrected COOH-GQD PM6 v02 jobs terminated within seconds with `End of file in ZSymb.` and `Error termination via Lnk1e` in l101.exe. An initial independent v03 audit also incorrectly counted the intentional terminal blank record as a 76th coordinate when Python splitlines() was used without excluding the final empty record.
- Root cause: The v02 generator appended one empty string and returned `"\\n".join(parts)`, which produced only one newline byte after the final Cartesian atom rather than the required Gaussian terminal blank record. The later audit-script discrepancy was a validation-script interpretation issue: splitlines() represented the intentional terminal blank record as an empty final item.
- Correction: The executed v02 inputs and run identifiers were preserved unchanged. New retry identifiers PM6-COOH-GQD-C1-008 and PM6-COOH-GQD-C2-009 and new v03 filenames were assigned. The generator now explicitly appends `"\\n\\n"` and contains hard checks requiring exactly one terminal blank record. The independent audit was corrected to distinguish the 75 Cartesian atom records from the required final blank record.
- Why the correction was justified: Gaussian terminated only after successfully reading the route, charge/multiplicity, and complete 75-atom Cartesian specification, while known successful project inputs contained the terminal blank record absent from the failed v02 files. The corrected v03 files now reproduce that required format while preserving the validated molecular structures and all scientific settings.
- Decision / advancement gate: PASS for version-control checkpoint of the diagnosed failure and validated v03 retry inputs. PM6 retry submission remains HOLD until this checkpoint is committed and pushed. B3LYP corrected-GQD calculations remain HOLD until the v03 PM6 jobs achieve normal optimization completion and each optimized structure passes an independent post-PM6 molecular-model/topology audit. All COOH-GQD–drug complex calculations remain HOLD until an authoritative corrected isolated COOH-GQD baseline is established.
- Archive / checksum status: Failed v02 Gaussian execution evidence is preserved through the run ledger, provenance files, QC summaries, archived logs/checkpoints, and immutable executed v02 inputs. Corrected v03 inputs have stable SHA-256 hashes recorded above. Large Gaussian binary/output artifacts are not added to Git under the text-first repository policy.
- What remains: Commit and push the failure/correction checkpoint; submit PM6-COOH-GQD-C1-008 and PM6-COOH-GQD-C2-009 from that committed state; verify Gaussian/QC completion; independently audit each final PM6 geometry for molecular formula, COOH connectivity, graphene scaffold topology, unintended bonding, and physically reasonable scaffold deformation; only then advance passing candidates to matched B3LYP-D3(BJ)/6-31G(d,p)/SMD-water optimization/frequency calculations.
- Next action: Stage and inspect the exact failure/correction checkpoint, excluding all quarantined complex-construction artifacts.

### Entry 047 — 2026-10-06 — Corrected COOH-GQD PM6 acceptance and B3LYP advancement
- Scientific/build objective: Complete formal acceptance of the corrected COOH-GQD Class-1/C1 and Class-2/C3 PM6 preoptimization runs, verify that each optimized structure preserves the intended molecular model, and determine whether both candidates are scientifically eligible for matched DFT treatment.
- Starting state: The corrected v03 PM6 inputs had been committed and remotely closed at Git checkpoint 57ab616 after the v02 Gaussian ZSymb/EOF input-format failure was diagnosed and corrected. PM6-COOH-GQD-C1-008 and PM6-COOH-GQD-C2-009 were subsequently submitted from that clean checkpoint.
- Commands / actions performed: Submitted Class 1 as PBS job 7818344.maple and Class 2 as PBS job 7818345.maple using 8 cores, 8 GB memory, and a 4-hour walltime; inspected Gaussian completion markers, QC summaries, provenance records, and PBS histories; independently parsed each final optimized geometry; compared final connectivity against the validated corrected source structures; audited formula, atom order, full molecular connectivity, graphene scaffold topology, COOH attachment, retained hydrogens, bond lengths, and scaffold planarity; recorded final archive hashes.
- Files changed: LAB_JOURNAL.md; run_log.tsv. New execution evidence to be version controlled: calculations/phase1_dft/pm6/prov/PM6-COOH-GQD-C1-008.prov; calculations/phase1_dft/pm6/prov/PM6-COOH-GQD-C2-009.prov; calculations/phase1_dft/pm6/summaries/cooh_gqd_class1_c1_pm6_opt_v03.summary.txt; calculations/phase1_dft/pm6/summaries/cooh_gqd_class2_c3_pm6_opt_v03.summary.txt.
- Job IDs / run IDs: PM6-COOH-GQD-C1-008 / 7818344.maple / cn057; PM6-COOH-GQD-C2-009 / 7818345.maple / cn057.
- Git commit: Pending.
- Validation performed: Class 1 completed normally with optimization completed, stationary point found, gaussian_exit=0, qc_exit=0, 75 atoms, SCF=0.153815032330 Hartree, output SHA256=7528570e258302e3e9bf0f70eb28d89971e95e817d6144125699dd83f03abb2d, and checkpoint SHA256=fa85f2b1f881f9da2d5458e872360c12aa497f60b5e281750217413c1efd33a5. Class 2 completed normally with optimization completed, stationary point found, gaussian_exit=0, qc_exit=0, 75 atoms, SCF=0.157794872635 Hartree, output SHA256=a38d7c9aaa123f07e9b3083c99a71842ebd8b11dddb7f9e62f375f56ba0d8bd3, and checkpoint SHA256=c29f86350d485170c382bad8337ebc0e13b602e5512fbfbfe886e78453e5b205. Both provenance records identify Git checkpoint 57ab616 with git_dirty=false.
- Result: Both corrected PM6 candidates passed the computational execution gate and the independent molecular-model gate. Each final structure remains C55H18O2 with the standardized C1-C54/H55-H71/C72-O73-O74-H75 atom order. Both preserve exactly 93 inferred molecular bonds with no bonds lost or gained. Each C54 graphene scaffold retains 72 C-C edges, 18 degree-2 carbons, 36 degree-3 carbons, connectivity, cycle rank 19, and 19 six-membered cycles. Class 1 retains the intended C1-C72 attachment; Class 2 retains the intended C3-C72 attachment. Both COOH tails and all retained edge hydrogens pass connectivity checks.
- Problems encountered: No Gaussian execution or molecular-topology failure occurred in the v03 retries. The earlier v02 EOF/ZSymb failure remains preserved as a separate immutable failed lineage and does not invalidate the corrected v03 results.
- Root cause: Not applicable to the accepted v03 executions. The prior v02 root cause was the missing terminal Gaussian blank record and was corrected before these runs.
- Correction: No further correction is required at the PM6 stage. Both corrected candidates remain distinct site-class hypotheses and are carried forward independently.
- Why the correction was justified: The v03 retry lineage preserved the validated corrected starting structures and scientific settings while repairing only the previously demonstrated Gaussian input-termination defect. Successful execution followed by independent structural validation confirms that the corrected molecular models survived PM6 optimization without the severe topology distortion found in the superseded historical COOH-GQD baseline.
- Decision / advancement gate: PASS — PM6-COOH-GQD-C1-008 accepted as a valid corrected Class-1/C1 preoptimized candidate. PASS — PM6-COOH-GQD-C2-009 accepted as a valid corrected Class-2/C3 preoptimized candidate. AUTHORIZED — both candidates may advance to matched B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency calculations. HOLD — neither candidate is yet the authoritative isolated COOH-GQD baseline. HOLD — PM6 energies are not used to select the final site class. Final site-class selection requires matched DFT results and post-DFT validation. HOLD — COOH-GQD–drug complex construction remains unauthorized until the authoritative corrected isolated COOH-GQD baseline is selected and accepted.
- Archive / checksum status: Class-1 v03 log SHA256=7528570e258302e3e9bf0f70eb28d89971e95e817d6144125699dd83f03abb2d; Class-1 v03 checkpoint SHA256=fa85f2b1f881f9da2d5458e872360c12aa497f60b5e281750217413c1efd33a5. Class-2 v03 log SHA256=a38d7c9aaa123f07e9b3083c99a71842ebd8b11dddb7f9e62f375f56ba0d8bd3; Class-2 v03 checkpoint SHA256=c29f86350d485170c382bad8337ebc0e13b602e5512fbfbfe886e78453e5b205. Large Gaussian logs/checkpoints remain outside Git under the text-first repository policy; provenance and QC summary text files will be committed.
- What remains: Version-control and remotely close the PM6 acceptance/provenance checkpoint; generate matched corrected B3LYP inputs from the accepted PM6 final geometries; independently validate those inputs; commit and remotely close the B3LYP input checkpoint; submit both DFT candidates; require normal optimization, zero imaginary frequencies, and post-DFT molecular-model validation before selecting the authoritative isolated COOH-GQD baseline.
- Next action: Selectively stage and inspect the six-file PM6 acceptance checkpoint, excluding all quarantined complex-construction artifacts.

### Entry 048 — 2026-10-07 — Corrected COOH-GQD matched B3LYP input preparation and pre-submit validation
- Scientific/build objective: Prepare matched corrected B3LYP-D3(BJ)/6-31G(d,p) SMD-water optimization/frequency inputs for the accepted COOH-GQD Class-1/C1 and Class-2/C3 PM6 candidates, preserve the established PM6-checkpoint-to-B3LYP handoff convention, and independently validate both inputs before any DFT submission.
- Starting state: PM6-COOH-GQD-C1-008 and PM6-COOH-GQD-C2-009 had achieved normal optimization completion, QC PASS, independent post-PM6 molecular-model/topology PASS, and formal acceptance. The PM6 acceptance checkpoint had been committed and remotely closed at Git commit cb2601b. Neither corrected site class had been selected as the authoritative isolated COOH-GQD baseline.
- Commands / actions performed: Audited historical accepted COOH-GQD and drug B3LYP inputs to confirm the established `%oldchk` to `%chk` handoff using `geom=check`; verified accepted corrected PM6 checkpoint existence and SHA-256 hashes; checked proposed B3LYP run identifiers and all expected output/provenance paths for collisions; confirmed both accepted PM6 final geometries parse as 75-atom structures; created matched corrected Class-1 and Class-2 B3LYP v02 inputs; independently audited both files for checkpoint lineage, resource settings, route, title, charge/multiplicity, absence of Cartesian coordinates, terminal Gaussian blank record, immutable input hash, and output-path clearance.
- Files changed: LAB_JOURNAL.md; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_class1_c1_b3lyp_optfreq_v02.com; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_class2_c3_b3lyp_optfreq_v02.com.
- Job IDs / run IDs: Reserved B3LYP-COOH-GQD-C1-002 for Class-1/C1 and B3LYP-COOH-GQD-C2-003 for Class-2/C3. Neither run has been submitted.
- Git commit: Pending.
- Validation performed: Class-1 input SHA256=64001d5a8a58890d1562148a3dab769e2cf5e9ff9e636d0b47050b58ba0dcf5b. Class-2 input SHA256=1a6552de677e0990b492b6f3dec5a5a169eab6ce94e14601ca291c1ef7dc1c05. Class-1 `%oldchk` points to archive/chk/cooh_gqd_class1_c1_pm6_opt_v03.chk with accepted SHA256=fa85f2b1f881f9da2d5458e872360c12aa497f60b5e281750217413c1efd33a5. Class-2 `%oldchk` points to archive/chk/cooh_gqd_class2_c3_pm6_opt_v03.chk with accepted SHA256=c29f86350d485170c382bad8337ebc0e13b602e5512fbfbfe886e78453e5b205. Both inputs use `%mem=32GB`, `%nprocshared=16`, route `#p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check`, charge/multiplicity `0 1`, no Cartesian geometry block, and exactly one terminal blank Gaussian record. The paired independent pre-submit audit returned PASS for both candidates. Run-ID and output-path collision checks returned CLEAR.
- Result: Two matched corrected B3LYP inputs were prepared successfully from the independently accepted PM6 checkpoints. The inputs follow the established project checkpoint-handoff convention and differ only in the site-class-specific PM6 source and corresponding B3LYP checkpoint/output lineage.
- Problems encountered: No input-construction or validation failure occurred. The historical COOH-GQD and accepted drug B3LYP inputs initially required inspection of the full file rather than header-only grep output to confirm `%oldchk`; this verification established the canonical checkpoint-handoff pattern before the corrected inputs were created.
- Root cause: Not applicable. No scientific or execution failure occurred during this input-preparation stage.
- Correction: No correction required. The matched inputs remain immutable candidates for the next execution stage once version-control closure is complete.
- Why the correction was justified: Not applicable. The preparation followed the already accepted PM6-to-B3LYP monomer workflow and preserved the independently validated corrected site-class structures through their accepted PM6 checkpoints.
- Decision / advancement gate: PASS — corrected Class-1/C1 B3LYP v02 input independently validated. PASS — corrected Class-2/C3 B3LYP v02 input independently validated. HOLD — neither B3LYP job may be submitted until this input checkpoint is committed and remotely closed. HOLD — neither site class is authoritative until matched DFT calculations complete, each reaches a true minimum with zero imaginary frequencies, each passes post-DFT molecular-model validation, and the two candidates are scientifically compared. HOLD — all COOH-GQD–drug complex construction remains unauthorized.
- Archive / checksum status: No historical B3LYP, PM6, log, or checkpoint artifact was modified or overwritten. No corrected B3LYP v02 log, checkpoint, provenance, or QC summary exists yet. Validated input and accepted source-checkpoint SHA-256 hashes are recorded above.
- What remains: Commit and remotely close the corrected B3LYP input checkpoint; submit B3LYP-COOH-GQD-C1-002 and B3LYP-COOH-GQD-C2-003 using the established Gaussian runner and 16-core/32-GB production resources; monitor completion; require normal optimization and frequency completion; verify zero imaginary frequencies; independently audit final DFT topology, connectivity, atom order, and scaffold deformation; compare the two matched DFT candidates before selecting the authoritative corrected isolated COOH-GQD baseline.
- Next action: Selectively stage and inspect the three-file corrected B3LYP input checkpoint, excluding all quarantined complex-construction artifacts.

### Entry 049 — 2026-10-08 — Corrected COOH-GQD B3LYP minimum-gate failure diagnosis and symmetry-broken retry design
- Scientific/build objective: Complete execution-level and frequency-level assessment of the matched corrected COOH-GQD Class-1/C1 and Class-2/C3 B3LYP-D3(BJ)/6-31G(d,p) SMD-water calculations, diagnose the cause of the zero-imaginary-frequency gate failure, preserve the completed v02 lineages, and design the smallest scientifically defensible symmetry-broken retry set.
- Starting state: B3LYP-COOH-GQD-C1-002 and B3LYP-COOH-GQD-C2-003 had been submitted from clean Git checkpoint 10748c4718257f06c5e28cb9f0ed9a149e7a8032 using the established Maple Gaussian runner. Both corrected site classes remained non-authoritative and all COOH-GQD-drug complex construction remained on HOLD.
- Commands / actions performed: Monitored both PBS jobs through optimization and frequency analysis; verified provenance and Gaussian completion; inspected QC exit code 4; audited all 219 vibrational modes for each 75-atom candidate; localized each imaginary normal mode by atom and structural region; measured final COOH/scaffold torsions and symmetry; generated +/-0.10 A imaginary-mode-displaced retry seeds while preserving atom order and molecular connectivity; compared PLUS and MINUS seeds by scaffold alignment and reflection; identified the actual Class-2 Cs mirror operation; determined whether both eigenvector signs represented distinct physical retry branches.
- Files changed: LAB_JOURNAL.md; run_log.tsv; docs/troubleshooting.md. New execution/diagnostic evidence prepared for version control: calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-C1-002.prov; calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-C2-003.prov; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class1_c1_b3lyp_optfreq_v02.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class2_c3_b3lyp_optfreq_v02.summary.txt; scripts/build_b3lyp_imag_retry_seeds.py; structures/prepared/cooh_gqd_class1_c1_b3lyp_v02_imag_plus_010A.xyz; structures/prepared/cooh_gqd_class1_c1_b3lyp_v02_imag_minus_010A.xyz; structures/prepared/cooh_gqd_class2_c3_b3lyp_v02_imag_plus_010A.xyz; structures/prepared/cooh_gqd_class2_c3_b3lyp_v02_imag_minus_010A.xyz.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-002 / 7820403.maple / cn096; B3LYP-COOH-GQD-C2-003 / 7820404.maple / cn087. Proposed retry identifiers reserved as B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005; no retry input or job has yet been created or submitted.
- Git commit: Pending.
- Validation performed: Both v02 Gaussian executions terminated normally with gaussian_exit=0 and completed optimization/frequency analysis. Each calculation produced exactly 219 vibrational modes. Class 1 final SCF=-2257.83332209 Hartree and Gibbs=-2257.341590 Hartree, but contained one imaginary mode at -6.2326 cm^-1; 96.788% of the mode displacement was localized on C72/O73/O74/H75. Class 2 final SCF=-2257.82704683 Hartree and Gibbs=-2257.337436 Hartree, but contained one imaginary mode at -54.3969 cm^-1; 93.843% of the mode displacement was localized on C72/O73/O74/H75. Both therefore returned qc_exit=4 under the established zero-imaginary-frequency gate. Class 1 relaxed to an approximately coplanar COOH geometry with local GQD-to-COOH plane angle 0.011914 degrees and C1 molecular symmetry; its +/- mode displacements move the COOH approximately 4.5 degrees out of plane. Class 2 retained an exactly 90.000000-degree perpendicular COOH geometry with Cs symmetry; its imaginary mode moves the COOH to approximately 84.55 degrees. The Class-2 Cs mirror plane was independently identified as the XY plane (z -> -z), and reflection maps the PLUS retry seed exactly onto the MINUS seed with 0.0000000000 A all-atom RMSD and 0.0000000000 A maximum error. Class-1 PLUS/MINUS seeds are also mirror-equivalent to numerical precision after reflection through the graphene plane (all-atom RMSD 0.00008413 A; COOH RMSD 0.00036276 A). All four +/-0.10 A seeds retain 75 atoms, formula C55H18O2, 93 inferred bonds, zero bonds lost, and zero bonds gained. Seed-builder SHA256=923d9c6f09a576e5d185ff3ab880b8b197d2786145a28e73556c60700d36158b. Selected deterministic PLUS seed hashes: Class 1=63c79218e8f76d23ba99280d2030512abfd6db6407eb408d5163cf4063885e41; Class 2=1527707060436d1f1cbd173eb03fcb0dd15ef89b5c28d8d1fcda7c79a5ad8bc5.
- Result: Both matched corrected B3LYP v02 calculations are valid completed Gaussian calculations but fail the project's true-minimum acceptance gate because each has exactly one COOH-localized imaginary frequency. The failure is not a molecular-topology failure and does not justify returning to PM6. Imaginary-mode displacement produces connectivity-preserving symmetry-broken seeds. PLUS and MINUS directions are not independent physical retry basins for either site class; therefore only one deterministic PLUS branch per site class is required for the next production retry.
- Problems encountered: Both B3LYP v02 candidates reached optimized stationary structures yet failed QC with one imaginary frequency each. Class 1 has an extremely shallow COOH out-of-plane/torsional instability. Class 2 remained trapped at a higher-curvature symmetry-associated perpendicular Cs stationary geometry.
- Root cause: The negative Hessian directions are overwhelmingly localized on the COOH substituent rather than the graphene framework. For Class 2, the exact Cs geometry and exact PLUS/MINUS mirror mapping demonstrate a symmetry-associated COOH torsional saddle. For Class 1, the much smaller -6.2326 cm^-1 mode represents a very shallow COOH out-of-plane/torsional coordinate near the nearly coplanar stationary structure; although numerically small, it still fails the project's zero-imaginary-frequency acceptance rule.
- Correction: Preserve both executed v02 inputs, logs, checkpoints, provenance records, and QC summaries unchanged. Preserve the generated +/-0.10 A mode-displaced structures as diagnostic/reproducibility evidence. Use the PLUS direction by deterministic convention for one Class-1 retry and one Class-2 retry because the opposite directions were demonstrated to be mirror/symmetry-equivalent. Prepare new immutable v03 B3LYP retry inputs from those selected seeds while keeping the scientific method B3LYP-D3(BJ)/6-31G(d,p) with SMD water unchanged and using symmetry-disabled/tighter optimization recovery controls rather than reusing the failed v02 stationary structures.
- Why the correction was justified: Displacement along the calculated negative Hessian eigenvector follows the demonstrated unstable coordinate rather than introducing an arbitrary structural perturbation. The 0.10 A displacement preserves the full molecular graph and standardized atom order. Explicit symmetry-equivalence tests show that running both eigenvector signs would duplicate the same physical branch, so reducing four possible seeds to two production retries preserves scientific coverage while avoiding redundant computation.
- Decision / advancement gate: PASS — B3LYP v02 execution/frequency diagnosis is complete and both failed-minimum lineages are scientifically interpretable and preserved. PASS — four connectivity-preserving retry seeds generated and validated. PASS — symmetry analysis authorizes reduction to one deterministic PLUS retry branch for Class 1 and one for Class 2. HOLD — neither site class is an accepted true minimum or authoritative isolated COOH-GQD baseline. HOLD — the current v02 SCF/Gibbs values must not be used for final site-class selection. HOLD — B3LYP v03 retry input creation/submission until this failure-diagnosis/retry-seed checkpoint is version-controlled and remotely closed. HOLD — all COOH-GQD-drug complex construction remains unauthorized.
- Archive / checksum status: Class-1 v02 output SHA256=fcf25ba62c89aac307ec66b7cd950580c8ed63abf2c29239af729b733db4cb1e. Class-2 v02 output SHA256=e20358e3ecddc0cf44878abfdd4e56fdcd0bf8973dc57d21eb5d863882c05960. Existing v02 logs, checkpoints, provenance files, QC summaries, and executed inputs remain preserved and are not overwritten. Large Gaussian log/checkpoint artifacts remain outside Git under the text-first repository policy.
- What remains: Version-control and remotely close the B3LYP v02 failure-diagnosis/retry-seed checkpoint; create new v03 B3LYP retry inputs for B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005 from the selected PLUS seeds; independently validate method, resources, Cartesian atom order, seed hashes, terminal input formatting, and output-path clearance; commit and remotely close the retry-input checkpoint; submit both retries; require normal termination, completed optimization, complete frequency analysis, zero imaginary frequencies, and post-DFT molecular-model/topology validation before comparing site classes.
- Next action: Selectively stage and inspect the exact B3LYP v02 failure-diagnosis/retry-seed checkpoint, explicitly excluding all quarantined COOH-GQD-erlotinib complex artifacts.

### Entry 050 — 2026-10-09 — Corrected COOH-GQD B3LYP v03 retry input preparation
- Scientific/build objective: Prepare the two symmetry-broken B3LYP v03 retry inputs for the corrected COOH-GQD Class-1/C1 and Class-2/C3 candidates after the v02 minimum-gate failures, while preserving the scientific level of theory and establishing a clean version-controlled checkpoint before submission.
- Starting state: The B3LYP v02 calculations B3LYP-COOH-GQD-C1-002 and B3LYP-COOH-GQD-C2-003 were preserved as completed but non-minimum lineages because each contained one COOH-localized imaginary frequency. Entry 049 documented the failure diagnosis, symmetry analysis, and selection of one deterministic PLUS 0.10 A imaginary-mode-displaced retry seed per site class. The failure-diagnosis checkpoint was committed and remotely closed at Git commit 129ea101ef8e0c059a37cc05f3349ed6b22cb264.
- Commands / actions performed: Created scripts/build_cooh_gqd_b3lyp_retry_inputs.py; verified the selected PLUS seed SHA256 values before input generation; generated new explicit-Cartesian Gaussian inputs for B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005; retained B3LYP-D3(BJ)/6-31G(d,p) with SMD water; added NoSymm, Int=UltraFine, and Opt=(CalcFC,Tight,MaxCycles=200) as documented recovery controls; used fresh checkpoint files without %oldchk or geom=check; independently audited both generated inputs against the selected retry seeds.
- Files changed: LAB_JOURNAL.md. New files prepared for version control: scripts/build_cooh_gqd_b3lyp_retry_inputs.py; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_class1_c1_b3lyp_optfreq_v03.com; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_class2_c3_b3lyp_optfreq_v03.com.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005 reserved. No PBS job has yet been submitted.
- Git commit: Pending.
- Validation performed: Class-1 selected seed SHA256=63c79218e8f76d23ba99280d2030512abfd6db6407eb408d5163cf4063885e41. Class-2 selected seed SHA256=1527707060436d1f1cbd173eb03fcb0dd15ef89b5c28d8d1fcda7c79a5ad8bc5. Both generated inputs contain 75 atoms with formula C55H18O2 and the standardized atom order. Independent audit confirmed exact seed-to-input Cartesian identity with maximum and RMS coordinate differences of 0.000000000000 A for both systems. Both inputs contain the intended B3LYP/6-31G(d,p), EmpiricalDispersion=GD3BJ, SCRF=(SMD,Solvent=Water), Opt=(CalcFC,Tight,MaxCycles=200), Freq, Int=UltraFine, and NoSymm controls; both retain charge/multiplicity 0 1, %mem=32GB, %nprocshared=16, and two terminal newline characters. Neither contains %oldchk or geom=check. All planned CHK, LOG, provenance, and summary output paths were clear before submission. Class-1 input SHA256=8cca2c602a32c5e5a0ca3f206d9cfbf0cd5a53926af453f4a5980fe9adb892a2. Class-2 input SHA256=1eef932d58af80e8e1e7fe28640788117f491023b4e4e87d69b61aedd389045b. Retry-input builder SHA256=052af59ad838258e84aed931682f0a65f60f82469e0c1177283a8aa76e4d335f.
- Result: Two independently validated B3LYP v03 retry inputs have been prepared from the selected symmetry-broken PLUS seeds. The scientific method remains unchanged from the matched v02 comparison; only the optimization/numerical recovery controls and explicit symmetry-broken starting geometries were changed in response to the diagnosed COOH-localized negative Hessian modes.
- Problems encountered: No input-generation or independent-audit failure occurred. The prior v02 issue being addressed is the presence of one COOH-localized imaginary frequency in each optimized stationary structure.
- Root cause: The v02 negative modes were localized overwhelmingly on the COOH substituent. Class 2 represented a symmetry-associated perpendicular Cs saddle, while Class 1 contained a very shallow COOH out-of-plane/torsional instability near a nearly coplanar stationary geometry.
- Correction: Use one deterministic PLUS 0.10 A imaginary-mode-displaced Cartesian seed for each site class, disable symmetry, calculate the initial force constants, tighten the geometry optimization, use an ultrafine integration grid, and allow up to 200 optimization cycles while preserving the B3LYP-D3(BJ)/6-31G(d,p) SMD-water scientific level.
- Why the correction was justified: The retry begins along the explicitly calculated unstable normal-mode coordinate rather than from an arbitrary perturbation. The selected seeds preserve the molecular graph and atom order, and the PLUS/MINUS branches were previously shown to be symmetry- or mirror-equivalent. The numerical recovery controls address the diagnosed optimization problem without changing the underlying scientific comparison.
- Decision / advancement gate: PASS — both B3LYP v03 retry inputs are built and independently validated. PASS — seed identity, method, atom order, resources, formatting, and future output-path clearance are confirmed. HOLD — neither retry may be submitted until the retry-input builder, both v03 inputs, and this journal entry are version-controlled and remotely closed. HOLD — neither COOH-GQD site class is yet an accepted true minimum or authoritative baseline. HOLD — site-class energy comparison remains unauthorized until both retry calculations pass normal termination, complete frequency analysis, zero imaginary frequencies, and post-DFT molecular-model/topology validation. HOLD — all COOH-GQD-drug complex construction remains unauthorized.
- Archive / checksum status: No v03 Gaussian log or checkpoint exists yet because neither retry has been submitted. Immutable pre-submission hashes recorded above for both inputs, both selected seeds, and the input-builder script.
- What remains: Validate the exact Git diff; selectively stage LAB_JOURNAL.md, scripts/build_cooh_gqd_b3lyp_retry_inputs.py, and the two v03 Gaussian inputs while excluding all quarantined Erlotinib complex artifacts and unrelated debris; commit the input checkpoint; push to origin/main; verify local HEAD equals origin/main; only then submit B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005.
- Next action: Inspect repository status and the exact pre-submission diff before selective staging.

### Entry 051 — 2026-10-10 — Corrected COOH-GQD B3LYP v03 acceptance and authoritative site-class selection
- Scientific/build objective: Complete the corrected isolated COOH-GQD B3LYP recovery workflow by evaluating the v03 symmetry-broken retries, independently validating the final molecular models, comparing the two symmetry-distinct substitution classes at the matched DFT level, and selecting the authoritative corrected isolated COOH-GQD baseline.
- Starting state: Entry 050 documented independently validated v03 retry inputs for B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005. The inputs were subsequently committed and remotely closed at Git checkpoint dca688091cb1b9f475c6f6f8ed36218095c0b4f7. Both site classes remained non-authoritative pending normal Gaussian completion, zero imaginary frequencies, post-DFT molecular-model validation, and matched energy comparison.
- Commands / actions performed: Submitted B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005 through scripts/run_gaussian.pbs from clean Git checkpoint dca688091cb1b9f475c6f6f8ed36218095c0b4f7; inspected completed provenance and QC summaries; confirmed Gaussian normal termination and automated QC PASS for both runs; verified zero imaginary frequencies; computed SHA-256 hashes for both final checkpoints; performed an independent paired post-DFT molecular-model/topology audit against the deterministic corrected source structures; verified formula, standardized atom order, exact inferred molecular connectivity, graphene scaffold invariants, intended COOH attachment, retained edge-hydrogen connectivity, and scaffold deformation; compared matched B3LYP electronic and Gibbs free energies; appended both successful v03 lineages to run_log.tsv.
- Files changed: run_log.tsv; LAB_JOURNAL.md. New execution evidence generated by the Gaussian runner: calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-C1-004.prov; calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-C2-005.prov; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class1_c1_b3lyp_optfreq_v03.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class2_c3_b3lyp_optfreq_v03.summary.txt. Large Gaussian logs and checkpoints remain outside Git under the text-first repository policy.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-004 / 7821189.maple / cn052; B3LYP-COOH-GQD-C2-005 / 7821200.maple / cn103.
- Git commit: Pending acceptance-checkpoint commit. Both calculations were executed from input checkpoint dca688091cb1b9f475c6f6f8ed36218095c0b4f7 with git_dirty=false.
- Validation performed: Class 1 completed with gaussian_exit=0, qc_exit=0, normal termination, completed optimization, 75 atoms, zero imaginary frequencies, SCF=-2257.83360021 Hartree, ZPE=0.548993 Hartree, Gibbs=-2257.343499 Hartree, output SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61, and checkpoint SHA256=ed7e231a5c624b49898022f044f496cc413650cbf385d3f49e78171eb237ac75. Class 2 completed with gaussian_exit=0, qc_exit=0, normal termination, completed optimization, 75 atoms, zero imaginary frequencies, SCF=-2257.82849431 Hartree, ZPE=0.548704 Hartree, Gibbs=-2257.338676 Hartree, output SHA256=16937f1784d58843c48516a25640a164bb81c37d22ede0db0dab013c1d288f32, and checkpoint SHA256=4c19b3636fc590cc09939d8ea1627f58d968bb6a489c5e898230b52109eb5950. The paired post-DFT audit returned PASS for both candidates. Each remains C55H18O2 with the standardized C1-C54/H55-H71/C72-O73-O74-H75 atom order, exactly 93 inferred molecular bonds, zero bonds lost or gained, 72 scaffold C-C edges, 18 degree-2 carbons, 36 degree-3 carbons, connected C54 scaffold, cycle rank 19, and 19 six-membered cycles. Class 1 retains C1-C72 attachment with C1-C72=1.4851 A, C72-O73=1.2244 A, C72-O74=1.3531 A, and O74-H75=0.9742 A; final scaffold plane RMS/span/max|d|=0.008792/0.047391/0.027413 A. Class 2 retains C3-C72 attachment with C3-C72=1.4934 A, C72-O73=1.2213 A, C72-O74=1.3478 A, and O74-H75=0.9757 A; final scaffold plane RMS/span/max|d|=0.006990/0.044045/0.024069 A.
- Result: Both v03 retries are accepted corrected B3LYP true minima and preserve the intended molecular models. Because both candidates have identical composition, charge/multiplicity, level of theory, solvent treatment, frequency acceptance criteria, and post-DFT structural gates, their energies form a matched site-class comparison. Class 1 is lower than Class 2 by 0.00510590 Hartree in electronic energy, equivalent to approximately 3.2040 kcal/mol, and by 0.004823 Hartree in Gibbs free energy, equivalent to approximately 3.0265 kcal/mol. The electronic and Gibbs criteria therefore independently favor the Class-1/C1 substitution site.
- Problems encountered: The preceding v02 B3LYP lineages each contained one COOH-localized imaginary frequency and failed the project's true-minimum gate despite normal Gaussian completion. No execution, frequency, connectivity, topology, or molecular-model failure occurred in the v03 retries.
- Root cause: The v02 failures arose from COOH-localized unstable torsional/out-of-plane Hessian directions rather than from a defective graphene scaffold or incorrect molecular connectivity. The symmetry-broken PLUS-mode displacement and tighter symmetry-disabled optimization controls allowed both candidates to relax to true minima without changing the scientific B3LYP-D3(BJ)/6-31G(d,p) SMD-water comparison.
- Correction: Preserve the v02 failures as immutable diagnostic lineages and accept the independently validated v03 retry minima as their corrected successors. Use the matched v03 energies, not the failed-v02 stationary-point energies or PM6 energies, for the substitution-site decision.
- Why the correction was justified: The retry geometries were generated by displacement along the explicitly calculated unstable normal modes, retained the complete intended molecular graph and atom order, and were evaluated using the same scientific level of theory. Both resulting structures independently satisfy the zero-imaginary-frequency and post-DFT molecular-model gates, making the final Class-1 versus Class-2 energy comparison scientifically controlled.
- Decision / advancement gate: PASS — B3LYP-COOH-GQD-C1-004 accepted as a corrected Class-1/C1 true minimum. PASS — B3LYP-COOH-GQD-C2-005 accepted as a corrected Class-2/C3 true minimum. PASS — paired post-DFT molecular-model/topology audit passed for both candidates. SELECT — Class 1 / C1, represented by B3LYP-COOH-GQD-C1-004, is selected as the authoritative corrected isolated COOH-GQD baseline because it is lower than Class 2 at both the matched electronic-energy and Gibbs-free-energy levels. RETAIN — Class 2 / C3 remains a valid accepted comparison minimum but is not the production baseline. HOLD — downstream COOH-GQD-drug complex construction remains unauthorized until this acceptance/selection checkpoint is version-controlled and remotely closed, the canonical scientific-scope status is updated, and the authoritative Class-1 final geometry is exported and independently validated for downstream use.
- Archive / checksum status: Class-1 v03 output SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61; checkpoint SHA256=ed7e231a5c624b49898022f044f496cc413650cbf385d3f49e78171eb237ac75. Class-2 v03 output SHA256=16937f1784d58843c48516a25640a164bb81c37d22ede0db0dab013c1d288f32; checkpoint SHA256=4c19b3636fc590cc09939d8ea1627f58d968bb6a489c5e898230b52109eb5950. Both provenance records and QC summaries are available as text evidence for version control; large Gaussian logs/checkpoints remain outside Git.
- What remains: Inspect Entry 051 and the updated run ledger; update docs/scientific_scope.md and, where necessary, docs/computational_workflow.md to identify B3LYP-COOH-GQD-C1-004 as the authoritative corrected isolated baseline; export the final Class-1 B3LYP geometry to a canonical downstream XYZ while preserving atom order; independently validate the exported geometry against the accepted Gaussian final geometry; prepare the acceptance/provenance checkpoint for selective Git staging and remote closure; only after that closure may corrected COOH-GQD-drug complex construction resume.
- Next action: Inspect the newly appended Entry 051 before making any canonical-scope or downstream-geometry changes.

### Entry 052 — 2026-10-14 — Authoritative corrected COOH-GQD geometry export and downstream identity validation
- Scientific/build objective: Export the final accepted B3LYP geometry for the authoritative corrected Class-1/C1 COOH-GQD baseline into a repository-controlled XYZ file and independently verify that the exported downstream structure is identical to the accepted Gaussian final geometry with preserved atom order and composition.
- Starting state: Entry 051 accepted both corrected B3LYP v03 site-class minima and selected B3LYP-COOH-GQD-C1-004 as the authoritative isolated COOH-GQD baseline. The canonical scientific-scope and computational-workflow documents were updated to reflect the completed site-class comparison. Downstream complex construction remained on HOLD pending export, validation, version-control closure, and archive verification.
- Commands / actions performed: Inspected scripts/export_final_xyz.py usage; identified archive/logs/cooh_gqd_class1_c1_b3lyp_optfreq_v03.log as the accepted Class-1 source log; created structures/optimized/ after the first export attempt revealed that the directory did not yet exist; exported the final Gaussian geometry with --expected-atoms 75 to structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz; computed the exported XYZ SHA-256 hash; independently parsed the accepted Gaussian log with cclib and compared its final Cartesian coordinates and element sequence directly against the exported XYZ.
- Files changed: LAB_JOURNAL.md. New validated downstream structure: structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz.
- Job IDs / run IDs: Source calculation B3LYP-COOH-GQD-C1-004 / 7821189.maple / cn052.
- Git commit: Pending acceptance/geometry-closure commit.
- Validation performed: The exporter identified source_log=archive/logs/cooh_gqd_class1_c1_b3lyp_optfreq_v03.log with source SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61, matching the accepted B3LYP-COOH-GQD-C1-004 output hash. Export reported atoms=75, geometry_index=final, and atom_order=preserved. Exported XYZ SHA256=67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9. Independent log-versus-XYZ validation confirmed XYZ_ATOMS=75, FORMULA=C55H18O2, ELEMENT_ORDER=PASS, maximum Cartesian coordinate difference=0.000000000000e+00 A, RMS Cartesian coordinate difference=0.000000000000e+00 A, and EXPORT_GEOMETRY_IDENTITY=PASS. structures/optimized/ contains only this validated authoritative export.
- Result: The final Class-1/C1 geometry from B3LYP-COOH-GQD-C1-004 has been exported successfully into a lineage-explicit repository XYZ and independently demonstrated to be coordinate-identical to the accepted Gaussian final geometry. The exported structure is therefore scientifically valid for designation as the corrected downstream COOH-GQD production geometry.
- Problems encountered: The first export attempt failed with FileNotFoundError because structures/optimized/ did not yet exist. No Gaussian, parsing, molecular-model, or geometry-identity failure occurred.
- Root cause: The exporter writes the requested output file but does not create missing parent directories. The earlier directory listing had suppressed the nonexistent-directory error with shell stderr redirection.
- Correction: Created structures/optimized/ explicitly with mkdir -p and reran the unchanged export command from the same accepted source log.
- Why the correction was justified: Creating the missing destination directory changes no scientific data, source geometry, atom order, or export logic. The successful rerun was independently validated against the accepted Gaussian final coordinates.
- Decision / advancement gate: PASS — authoritative Class-1/C1 final geometry exported from B3LYP-COOH-GQD-C1-004. PASS — 75-atom count, C55H18O2 composition, element/atom order, source-log lineage, and exact Cartesian identity independently verified. PASS — structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz is approved as the corrected downstream production geometry. HOLD — COOH-GQD-drug complex construction remains unauthorized until the acceptance/geometry checkpoint is selectively version-controlled, remotely closed, and the archive manifest is updated and verified.
- Archive / checksum status: Accepted Gaussian source log SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61. Accepted Class-1 checkpoint SHA256=ed7e231a5c624b49898022f044f496cc413650cbf385d3f49e78171eb237ac75. Exported authoritative XYZ SHA256=67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9. Archive-manifest update and verification remain pending.
- What remains: Update and verify archive_manifest.tsv for the newly accepted v03 Gaussian artifacts; inspect the exact intended Git diff; selectively stage only the accepted v03 provenance, summaries, ledger/journal/docs changes, and authoritative optimized XYZ while excluding all quarantined historical complex-construction artifacts; validate the staged diff; commit and push the acceptance/geometry checkpoint; verify local HEAD equals origin/main; then formally release the corrected isolated COOH-GQD baseline for downstream complex construction.
- Next action: Update the archive manifest using the established repository utility and verify all archived artifacts before Git staging.

### Entry 053 — 2026-10-14 — Archive-manifest coverage repair and corrected COOH-GQD archive closure
- Scientific/build objective: Complete local archive integrity closure for the corrected COOH-GQD lineages and repair the archive-manifest utility so that it satisfies the documented project requirement that every physical scientific file under archive/ is inventoried with size, SHA-256 checksum, file type, and associated run_id.
- Starting state: Entry 052 approved structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz as the validated downstream production geometry but kept complex construction on HOLD pending archive-manifest verification and version-control closure. The existing archive_manifest.tsv contained 24 historical files selected only by the legacy *.runNNN.* filename pattern and therefore omitted the corrected COOH-GQD PM6/B3LYP v02/v03 files, failed-run artifacts, and unsuffixed physical archive copies.
- Commands / actions performed: Regenerated the legacy manifest and verified its 24 recorded files; demonstrated that corrected v03 COOH-GQD artifacts were absent; inspected scripts/build_archive_manifest.sh and identified its restrictive *.runNNN.* find filter; enumerated all physical files under archive/ and identified 60 scientific files; confirmed historical unsuffixed Gaussian files are byte-identical to their corresponding immutable .runNNN. copies but remain separate physical files; inspected archive/README.md and docs/storage_map.md and confirmed that every archived physical file is required to appear in archive_manifest.tsv; recovered the preserved failed ABT-737 lineage mapping PM6-ABT737-001 from the journal/provenance record; independently dry-ran a complete run-ID mapping for all 60 archive files and obtained UNASSIGNED=0; updated scripts/build_archive_manifest.sh to inventory the complete archive, support failed_runs/ directory run IDs, preserve historical .runNNN. mapping, map current unsuffixed files, and map corrected COOH-GQD v02/v03 lineages; required unmapped future artifacts to fail rather than silently emit UNASSIGNED; validated shell syntax with bash -n; confirmed preview output contained 61 lines consisting of one header plus 60 scientific files; regenerated archive_manifest.tsv; verified all 60 archived files successfully against recorded sizes and SHA-256 hashes; inspected corrected COOH-GQD manifest rows and confirmed their run-ID assignments.
- Files changed: LAB_JOURNAL.md; scripts/build_archive_manifest.sh; archive_manifest.tsv.
- Job IDs / run IDs: Archive coverage includes the complete currently stored scientific archive. Corrected COOH-GQD mappings include PM6-COOH-GQD-C1-006, PM6-COOH-GQD-C2-007, PM6-COOH-GQD-C1-008, PM6-COOH-GQD-C2-009, B3LYP-COOH-GQD-C1-002, B3LYP-COOH-GQD-C2-003, B3LYP-COOH-GQD-C1-004, and B3LYP-COOH-GQD-C2-005. Preserved failed-run mapping PM6-ABT737-001 is also included.
- Git commit: Pending acceptance/archive-closure commit.
- Validation performed: Independent archive inventory found ARCHIVE_FILES=60, MAPPED=60, UNASSIGNED=0, and ARCHIVE_RUN_ID_MAPPING=PASS. bash -n scripts/build_archive_manifest.sh returned no syntax error. Read-only manifest preview returned 61 lines, confirming one header plus 60 scientific-file records. scripts/build_archive_manifest.sh --write reported 60 files. scripts/build_archive_manifest.sh --verify returned PASS for every one of the 60 recorded files and ended with "Archive verification passed." Corrected accepted mappings include Class-1 v03 checkpoint SHA256=ed7e231a5c624b49898022f044f496cc413650cbf385d3f49e78171eb237ac75 and log SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61 under B3LYP-COOH-GQD-C1-004; Class-2 v03 checkpoint SHA256=4c19b3636fc590cc09939d8ea1627f58d968bb6a489c5e898230b52109eb5950 and log SHA256=16937f1784d58843c48516a25640a164bb81c37d22ede0db0dab013c1d288f32 under B3LYP-COOH-GQD-C2-005.
- Result: Local archive integrity coverage is now complete for the current scientific archive. The manifest records all 60 physical scientific files rather than only the legacy .runNNN. subset, and every recorded artifact passes size/checksum verification with a deterministic run-ID association.
- Problems encountered: The original archive-manifest utility silently excluded any archived file whose filename did not contain the legacy .runNNN. pattern. Consequently, a successful 24-file verification did not establish completeness of the current archive and omitted the corrected COOH-GQD lineages.
- Root cause: The archive inventory implementation had not been updated when the project naming/provenance system evolved from historical .runNNN. archive filenames to current lineage-explicit filenames and preserved failed-run directories.
- Correction: Replaced the restrictive inventory filter with complete physical-file enumeration under archive/, added deterministic mappings for historical, current, corrected COOH-GQD, and failed-run artifacts, and made unmapped archive files a hard error.
- Why the correction was justified: archive/README.md and docs/storage_map.md explicitly require every archived scientific file to be traceable by SHA-256, size, file type, and run_id. Including all physical files preserves integrity coverage even where byte-identical working and immutable copies coexist, while deterministic run-ID mapping maintains the project join key.
- Decision / advancement gate: PASS — complete 60-file archive inventory established. PASS — every archive file assigned to a deterministic run_id. PASS — shell syntax, preview count, manifest generation, and full checksum verification passed. PASS — corrected COOH-GQD v02/v03 archive artifacts are now explicitly represented and verified. HOLD — downstream COOH-GQD-drug complex construction remains unauthorized until the complete acceptance/archive checkpoint is selectively staged, inspected, committed, pushed to origin/main, and remote Git closure is verified.
- Archive / checksum status: LOCAL ARCHIVE VERIFIED — 60 of 60 recorded scientific files passed size and SHA-256 verification. The authoritative Class-1 Gaussian source log, checkpoint, and exported XYZ hashes remain consistent with Entries 051-052. External Drive-mirror status was not evaluated in this step.
- What remains: Inspect repository status and the exact acceptance/archive diff; selectively stage only LAB_JOURNAL.md, run_log.tsv, canonical documentation updates, archive_manifest.tsv, scripts/build_archive_manifest.sh, accepted v03 provenance and summary files, and the authoritative optimized XYZ; explicitly exclude quarantined historical Erlotinib complex artifacts; inspect staged contents and run git diff --cached --check; commit; push origin/main; verify local HEAD equals origin/main.
- Next action: Inspect the repository status before any selective Git staging.

### Entry 054 — 2026-10-14 — Canonical run-ID repair for Gaussian QC summaries
- Scientific/build objective: Resolve a reproducibility inconsistency discovered during final staged-diff inspection in which Gaussian QC summary files recorded the log filename stem in the `run_id` field rather than the canonical project run ID used by provenance, the run ledger, and the archive manifest.
- Starting state: The corrected COOH-GQD acceptance/archive checkpoint was fully staged and passed `git diff --cached --check`. Final staged-diff inspection showed that the two accepted v03 B3LYP summary files contained `cooh_gqd_class1_c1_b3lyp_optfreq_v03` and `cooh_gqd_class2_c3_b3lyp_optfreq_v03` in their `run_id` fields even though their canonical run IDs are B3LYP-COOH-GQD-C1-004 and B3LYP-COOH-GQD-C2-005.
- Commands / actions performed: Inspected scripts/verify_gaussian.sh and determined that `RUN_ID` was derived directly from the Gaussian log basename; inspected scripts/run_gaussian.pbs and confirmed that the canonical project RUN_ID is already mandatory at PBS submission but was not passed to the verifier; updated verify_gaussian.sh to accept an optional canonical run ID while separately preserving the log-derived summary filename stem; updated run_gaussian.pbs to pass its canonical RUN_ID to the verifier; repaired only the `run_id` metadata line in the two already-generated v03 summaries so their original verification timestamps and QC values remained unchanged; validated both shell scripts with `bash -n`; function-tested the corrected verifier against the accepted Class-1 v03 Gaussian log in a temporary directory.
- Files changed: LAB_JOURNAL.md; scripts/verify_gaussian.sh; scripts/run_gaussian.pbs; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class1_c1_b3lyp_optfreq_v03.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class2_c3_b3lyp_optfreq_v03.summary.txt.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-004; B3LYP-COOH-GQD-C2-005.
- Git commit: Pending acceptance/archive-closure commit.
- Validation performed: `bash -n scripts/verify_gaussian.sh` PASS; `bash -n scripts/run_gaussian.pbs` PASS. Functional test returned canonical TSV identifier `B3LYP-COOH-GQD-C1-004`, generated the existing filename `cooh_gqd_class1_c1_b3lyp_optfreq_v03.summary.txt`, wrote `run_id          B3LYP-COOH-GQD-C1-004` inside that summary, and confirmed `SUMMARY_FILENAME_PRESERVED=PASS`.
- Result: The QC summary metadata now uses the same canonical run-ID join key as provenance, run_log.tsv, and archive_manifest.tsv, while the established summary filename convention remains unchanged.
- Problems encountered: The verifier overloaded one variable for two different concepts: the log-derived filename stem and the project-wide canonical run ID.
- Root cause: scripts/run_gaussian.pbs required the canonical RUN_ID but did not pass it to scripts/verify_gaussian.sh; the verifier therefore inferred RUN_ID from the log filename.
- Correction: Separate `SUMMARY_STEM` from canonical `RUN_ID`; allow an optional third verifier argument for canonical run ID; pass `$RUN_ID` from the Gaussian runner; preserve backward-compatible basename behavior when the optional argument is absent; repair the two accepted v03 summary metadata lines without regenerating the summaries.
- Why the correction was justified: The project uses run_id as the cross-file join key. The correction changes only provenance metadata plumbing and does not alter Gaussian calculations, energies, geometries, QC criteria, hashes of scientific output logs/checkpoints, or the accepted site-class decision.
- Decision / advancement gate: PASS — canonical run-ID propagation is corrected and function-tested. PASS — existing summary filenames are preserved. PASS — accepted v03 scientific results remain unchanged. HOLD — downstream complex construction remains unauthorized until the revised acceptance/archive checkpoint, including this reproducibility repair, is selectively restaged, inspected, committed, pushed to origin/main, and remote closure is verified.
- Archive / checksum status: No archived Gaussian log or checkpoint was modified. Existing accepted archive hashes remain unchanged and previously verified. The repaired QC summaries are Git text artifacts rather than archived Gaussian binaries.
- What remains: Restage the two repaired summaries, LAB_JOURNAL.md, scripts/verify_gaussian.sh, and scripts/run_gaussian.pbs; re-run staged-diff validation; commit the complete corrected isolated COOH-GQD acceptance/archive checkpoint; push and verify remote closure.
- Next action: Selectively restage the pre-commit reproducibility repair and inspect the resulting repository state.

### Entry 055 — 2026-10-14 — Complete Gaussian route-metadata capture repair
- Scientific/build objective: Correct a second reproducibility-metadata defect discovered during final acceptance-checkpoint inspection: Gaussian QC summaries captured only the first physical line of wrapped route sections from Gaussian logs, truncating the recorded computational method.
- Starting state: Entry 054 corrected canonical run-ID propagation and preserved established summary filenames. Subsequent targeted staged-diff review showed the v03 summary `route` fields ended at `EmpiricalDis`, while the accepted Gaussian logs demonstrated that the route was physically wrapped across multiple output lines.
- Commands / actions performed: Inspected the accepted Class-1 Gaussian log around the route section and confirmed Gaussian wrapped `EmpiricalDispersion=GD3BJ` across two physical log lines; inspected the exact accepted v03 Gaussian input and confirmed the complete route exists there on one authoritative line; updated scripts/verify_gaussian.sh to accept an optional fourth argument containing the Gaussian input path and to read the route directly from that input when available, with the existing log parser retained as a backward-compatible fallback; updated scripts/run_gaussian.pbs to pass `$INPUT` to the verifier; validated both scripts with `bash -n`; function-tested the corrected verifier against the accepted Class-1 v03 log/input pair in a temporary directory; repaired only the `route` metadata lines in the two already-generated accepted v03 summaries using their corresponding committed Gaussian inputs.
- Files changed: LAB_JOURNAL.md; scripts/verify_gaussian.sh; scripts/run_gaussian.pbs; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class1_c1_b3lyp_optfreq_v03.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_class2_c3_b3lyp_optfreq_v03.summary.txt.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-004; B3LYP-COOH-GQD-C2-005.
- Git commit: Pending acceptance/archive-closure commit.
- Validation performed: `bash -n scripts/verify_gaussian.sh` PASS; `bash -n scripts/run_gaussian.pbs` PASS. Functional verifier test returned QC PASS and recorded the complete route `#p opt=(calcfc,tight,maxcycles=200) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm`. Final direct inspection confirmed both accepted v03 summaries contain their canonical run IDs and this complete route.
- Result: Gaussian QC summaries can now retain the exact submitted route specification rather than a log-wrap-truncated representation. Both accepted corrected COOH-GQD v03 summaries have been repaired accordingly.
- Problems encountered: Gaussian formats long route sections across multiple physical output lines, while the previous verifier used only `grep -m1 "^ #"` and therefore captured only the first line.
- Root cause: The verifier treated the formatted Gaussian output log as the authoritative route source even though the original submitted input already contains the exact route specification without output wrapping.
- Correction: Prefer the supplied Gaussian input file as the route source when available; preserve the former log parser as a fallback for manual/legacy verification; repair the two accepted v03 summary route lines directly from their committed input files without regenerating the summaries.
- Why the correction was justified: The committed Gaussian input is the authoritative record of the submitted computational method. Using it prevents formatting-induced truncation while leaving all scientific calculations and accepted numerical results unchanged.
- Decision / advancement gate: PASS — canonical run-ID metadata and complete route metadata are now both correct and function-tested. PASS — accepted v03 scientific results and archive hashes remain unchanged. HOLD — downstream complex construction remains unauthorized until the complete revised acceptance/archive checkpoint is restaged, revalidated, committed, pushed to origin/main, and remote closure is verified.
- Archive / checksum status: No archived Gaussian log or checkpoint was modified. Accepted archive hashes remain unchanged and previously verified. Only Git-controlled text metadata and parser/runner logic were repaired.
- What remains: Restage LAB_JOURNAL.md, both corrected v03 summaries, scripts/verify_gaussian.sh, and scripts/run_gaussian.pbs; rerun staged integrity checks; commit and push the complete corrected isolated COOH-GQD acceptance/archive checkpoint; verify remote closure.
- Next action: Restage the final metadata repair and validate the complete staged checkpoint.

### Entry 056 — 2026-10-16 — Corrected COOH-GQD remote closure and downstream release
- Scientific/build objective: Verify remote version-control closure of the corrected isolated COOH-GQD acceptance/archive checkpoint and formally release the authoritative corrected baseline for downstream COOH-GQD-drug complex construction.
- Starting state: Entries 051-055 documented acceptance of both corrected B3LYP v03 site-class minima, selection of Class-1/C1 as the authoritative isolated COOH-GQD baseline, exact export and validation of the production geometry, full 60-file archive-manifest verification, and repair of canonical run-ID and complete-route metadata propagation. Downstream complex construction remained on HOLD pending commit, push, and verification that local HEAD matched origin/main.
- Commands / actions performed: Committed the complete corrected isolated COOH-GQD acceptance/archive checkpoint with commit c386f21f6f229e27b8cecc874a85ef3d4075c0d0; pushed main to https://github.com/shomari-ia/gqd-dissertation.git; verified local and remote-tracking commit identities using `git rev-parse HEAD origin/main`.
- Files changed: LAB_JOURNAL.md only for this closure record. The remotely closed scientific checkpoint itself contains the accepted provenance, QC summaries, run ledger updates, scientific-scope/workflow updates, complete archive manifest, archive-manifest utility repair, Gaussian verifier/runner metadata repairs, and authoritative optimized COOH-GQD XYZ.
- Job IDs / run IDs: Authoritative baseline B3LYP-COOH-GQD-C1-004; retained comparison minimum B3LYP-COOH-GQD-C2-005.
- Git commit: Acceptance/archive checkpoint c386f21f6f229e27b8cecc874a85ef3d4075c0d0.
- Validation performed: `git push origin main` completed successfully with main advanced from dca6880 to c386f21. `git rev-parse HEAD origin/main` returned c386f21f6f229e27b8cecc874a85ef3d4075c0d0 for both local HEAD and origin/main.
- Result: The corrected isolated COOH-GQD acceptance/archive checkpoint is locally committed, present on GitHub, and remotely verified. The authoritative corrected substrate is therefore reproducibly closed and available for downstream work.
- Problems encountered: None during commit, push, or remote-closure verification. Historical malformed-GQD Erlotinib complex-construction artifacts remain intentionally untracked and quarantined.
- Root cause: Not applicable to this closure step.
- Correction: Not applicable to this closure step.
- Why the correction was justified: Not applicable; this step verifies and records completed version-control closure.
- Decision / advancement gate: PASS — local Git closure complete. PASS — GitHub remote closure complete. PASS — HEAD equals origin/main at c386f21f6f229e27b8cecc874a85ef3d4075c0d0. RELEASE — B3LYP-COOH-GQD-C1-004 and structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz are authorized as the corrected isolated COOH-GQD production baseline for downstream complex construction. QUARANTINE — the previously generated Erlotinib edge/flat/slipped inputs, scripts/build_complex.py, and structures/complexes/ derived from the malformed historical GQD must not be reused as scientific starting structures.
- Archive / checksum status: Local scientific archive previously verified 60/60 PASS. Authoritative Class-1 Gaussian log SHA256=ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61; checkpoint SHA256=ed7e231a5c624b49898022f044f496cc413650cbf385d3f49e78171eb237ac75; validated production XYZ SHA256=67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9.
- What remains: Version-control this closure record, then begin corrected COOH-GQD-drug complex construction from the authoritative Class-1 production geometry using fresh lineage-explicit structures and inputs. Erlotinib remains the first drug in the planned complex sequence.
- Next action: Commit and push this closure record before beginning fresh Erlotinib complex construction.


### Entry 057 — 2026-10-20 — Corrected Erlotinib complex starting-pose construction and independent validation
- Scientific/build objective: Restart COOH-GQD–Erlotinib complex construction from the authoritative corrected isolated Class-1/C1 COOH-GQD baseline and the accepted isolated Erlotinib B3LYP geometry, create three fresh lineage-explicit adsorption starting poses, and independently validate fragment identity, atom ordering, rigid-body preservation, intended pose geometry, and interfragment contact safety before any Gaussian production input is generated or submitted.
- Starting state: The corrected isolated COOH-GQD baseline B3LYP-COOH-GQD-C1-004 had been accepted, archived, committed, pushed, and remotely verified at Git commit 6a1e8372a68d17f1ea97ed05d10082e8a8d21089. Historical Erlotinib flat/slipped/edge inputs, scripts/build_complex.py, and structures/complexes/ remained intentionally untracked and quarantined because they were derived from the malformed historical GQD and were not eligible for reuse.
- Commands / actions performed: Identified the authoritative source geometries as structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz and structures/accepted/erlotinib_b3lyp_accepted.xyz. Verified their SHA256 identities as 67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9 and d203adfb4d245f8ef5e9a33248612e348e64ad49f5b1673711fec87cc68c939a, respectively. Confirmed the corrected COOH-GQD mapping C1-C54 scaffold, H55-H71 retained edge hydrogens, C72 carboxyl carbon, O73 carbonyl oxygen, O74 hydroxyl oxygen, and H75 acidic hydrogen. Recovered the accepted Erlotinib quinazoline core mapping 6,7,8,9,10,11,12,13,14,18 and the working quinazoline N6 polar-contact site. Quantified the corrected GQD and Erlotinib core best-fit planes, tested both Erlotinib faces, investigated full-molecule out-of-plane protrusion, scanned basal-plane azimuths and vertical separations, and evaluated all-atom, heavy-atom, and van-der-Waals-scaled interfragment contacts. Built a fresh corrected constructor scripts/build_complex_corrected.py and wrote new structures only under structures/complexes_corrected/. Independently audited the final written XYZ files without importing or calling the builder.
- Files changed: New untracked corrected-lineage files only: scripts/build_complex_corrected.py; structures/complexes_corrected/cooh_gqd_c1_erlotinib_flat_start_v01.xyz; structures/complexes_corrected/cooh_gqd_c1_erlotinib_slipped_start_v01.xyz; structures/complexes_corrected/cooh_gqd_c1_erlotinib_edge_start_v01.xyz. LAB_JOURNAL.md modified by this entry. Historical malformed-GQD complex artifacts remain untouched and untracked.
- Job IDs / run IDs: No Gaussian job submitted. No new computational run ID assigned yet. Source monomers: B3LYP-COOH-GQD-C1-004 and accepted Erlotinib baseline B3LYP-ERLOTINIB-001.
- Git commit: Pending corrected-complex construction checkpoint.
- Validation performed: Source SHA256 validation PASS. Corrected GQD formula C55H18O2 / 75 atoms PASS. Accepted Erlotinib 52 atoms PASS. Complex formula C77H41N3O6 / 127 atoms PASS for all three poses. Exact GQD preservation as complex atoms 1-75 PASS with maximum coordinate difference 0.000e+00 A. Erlotinib element ordering as complex atoms 76-127 PASS. Erlotinib rigid-body invariance PASS for all poses with independent pairwise-distance errors approximately 1.1e-10 to 1.3e-10 A after XYZ write/read precision. Independent fragment audit PASS. Independent pose-geometry audit PASS.
- Result: Three corrected, independently validated Erlotinib starting poses were produced from the authoritative monomers. Final flat pose: Face A, quinazoline/GQD plane angle 0.000000 deg, core normal separation 3.900000 A, zero in-plane centroid shift, azimuth 209 deg, all-atom minimum 2.008109 A, heavy-atom minimum 2.714391 A. Final slipped pose: Face A, plane angle 0.000000 deg, core normal separation 3.400000 A, 2.500000 A in-plane shift away from C1, azimuth 324 deg, all-atom minimum 2.235228 A, heavy-atom minimum 3.392421 A. Final edge pose: quinazoline/GQD plane angle 79.972179 deg, O74-H75...N6-directed construction, H75...N6 1.900000 A, O74...N6 2.874176 A, heavy-atom minimum 2.874176 A, and all 29 Erlotinib heavy atoms positioned beyond the C1 edge.
- Problems encountered: The initial corrected flat construction at a nominal 3.40 A quinazoline-core separation passed the 2.0 A heavy-atom gate but contained an unintended H70...H51 contact of 1.122708 A and a C53...H51 contact of 1.513024 A. Flipping Erlotinib to the opposite face made the shortest all-atom contact worse at 0.997443 A. A simple shared azimuth for flat and slipped poses also produced avoidable short contacts.
- Root cause: A heavy-atom-only clash gate was insufficient for a large, nonplanar Erlotinib molecule whose peripheral hydrogens and substituents protrude substantially from the quinazoline plane. The basal-pose construction also retained an unconstrained in-plane rotational degree of freedom that materially affected contact quality.
- Correction: Retained Face A, added independent azimuth optimization for flat and slipped hypotheses, evaluated van-der-Waals-scaled contact ratios in addition to raw distances, and established an explicit 2.0 A all-atom safety gate for basal starting poses while retaining the 2.0 A heavy-atom gate. Flat was set to the smallest tested separation satisfying the basal all-atom gate: 3.90 A at 209 deg. Slipped was independently set to 3.40 A, 324 deg, and 2.50 A away from C1. The builder now fails on gate violations rather than silently translating a geometry outward. The edge pose retains its intentional 1.90 A H75...N6 hydrogen-bond contact and therefore is evaluated separately from the basal all-atom gate.
- Why the correction was justified: The purpose of these structures is to provide physically reasonable, reproducible starting basins for unconstrained B3LYP-D3(BJ) optimization, not to assert equilibrium adsorption distances in advance. Eliminating severe artificial starting contacts reduces the risk of numerical instability or biased relaxation while preserving three chemically distinct hypotheses: centered basal adsorption, laterally slipped basal adsorption, and COOH-directed edge interaction. Independent validation of the written files ensures that these conclusions do not depend only on the constructor's own internal reporting.
- Decision / advancement gate: PASS — authoritative corrected monomer sources and hashes verified. PASS — fresh corrected complex lineage established without reusing quarantined malformed-GQD coordinates or builder outputs. PASS — all three 127-atom starting structures preserve GQD atom order 1-75 and Erlotinib atom order 76-127. PASS — independent fragment audit. PASS — independent pose-geometry audit. PASS — flat, slipped, and edge starting geometries are eligible for workflow documentation and version-control checkpointing. HOLD — no Gaussian production input may be generated or submitted until this corrected builder/structure checkpoint is selectively staged, reviewed, committed, pushed to origin/main, and remote closure is verified.
- Archive / checksum status: No new Gaussian scientific output exists yet, so the scientific archive and archive_manifest.tsv are unchanged. Current corrected-construction SHA256 values: scripts/build_complex_corrected.py=dce7ad39abdfd83c790d6786d9d89ce076fbe37ca843f5dc749e333efe98a0f1; edge XYZ=e38046cc367634eef7297d8b31b4195734113e20785f8859bccb44c52dd50316; flat XYZ=2eed5c709275e3fb2d6a8c8138a15a645218d1293e3b71c2d3776aea1eaba901; slipped XYZ=c340b9f887f9a9c386591735956b2721a7fc195a0f29e1e2cbcbc6a49f42e7a5.
- What remains: Selectively stage only the corrected builder, corrected complex structures, workflow documentation, and LAB_JOURNAL.md; inspect the staged diff; commit and push the corrected-complex construction checkpoint; verify HEAD equals origin/main; then generate fresh lineage-explicit Gaussian B3LYP-D3(BJ)/6-31G(d,p) SMD-water complex inputs.
- Next action: Selectively stage the corrected construction checkpoint while leaving all historical malformed-GQD complex artifacts untracked and quarantined.


### Entry 058 — 2026-10-20 — Corrected Erlotinib Gaussian production-input generation and audit
- Scientific/build objective: Generate fresh lineage-explicit Gaussian production inputs for the independently validated corrected COOH-GQD-C1–Erlotinib flat, slipped, and edge starting structures, and validate the written input files before any cluster submission.
- Starting state: Corrected Erlotinib starting structures and builder were committed and pushed in Git commit 3cb1c8933b0f49de9f24894bb9f910d18f9f1af4, with local HEAD and origin/main verified identical. Historical malformed-GQD Erlotinib inputs without the C1 lineage marker remained intentionally untracked and quarantined.
- Commands / actions performed: Confirmed the canonical Step-3 production level as B3LYP-D3(BJ)/6-31G(d,p), SMD water. Reused the exact accepted corrected C1 Gaussian route syntax: #p opt=(calcfc,tight,maxcycles=200) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm. Confirmed 16 shared cores and 32 GB memory. Verified that no previous COOH-GQD/Erlotinib complex run IDs existed in run_log.tsv and that the fresh C1-explicit filenames did not already exist. Generated three new v01 Gaussian inputs directly from the validated corrected XYZ structures with fresh checkpoint paths and terminal blank lines.
- Files changed: New untracked corrected-lineage inputs: calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_erlotinib_flat_b3lyp_optfreq_v01.com; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_erlotinib_slipped_b3lyp_optfreq_v01.com; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_erlotinib_edge_b3lyp_optfreq_v01.com. LAB_JOURNAL.md modified by this entry. Historical non-C1 Erlotinib complex inputs remain untouched and untracked.
- Job IDs / run IDs: B3LYP-COOH-GQD-ERLOTINIB-FLAT-001; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001; B3LYP-COOH-GQD-ERLOTINIB-EDGE-001. No Gaussian jobs submitted yet; therefore no PBS job IDs exist.
- Git commit: Pending corrected Erlotinib production-input checkpoint.
- Validation performed: Independent post-write Gaussian-input audit PASS for all three files. Header PASS. Route PASS. Charge/multiplicity 0 1 PASS. Coordinate count 127 PASS. Every coordinate record exactly matches the corresponding independently validated corrected XYZ source. Required terminal blank line PASS. Input filenames and checkpoint paths contain the explicit corrected C1 lineage marker and do not collide with historical quarantined filenames.
- Result: Three corrected Erlotinib B3LYP-D3(BJ)/6-31G(d,p) SMD-water Opt+Freq production inputs are complete and independently validated. Flat input SHA256=2cd49a8776ed2531b69cd9f0a4990523d6d16aebcc885ce03ecdf8c8162cff41. Slipped input SHA256=da8186ad21216ea364472c98f9053f8ad6cb8d8899fcc1f47c8d7cfcd3ebb093. Edge input SHA256=a1d55c8da4a18e2f3fbf92f2e9e66df92df28465ea32b9582c0ac040143c87c4.
- Problems encountered: None during corrected production-input generation. The explicit terminal-blank-line check was retained because earlier corrected-GQD PM6 v02 inputs demonstrated that omission of the final blank line can cause Gaussian l101/ZSymb input-format failure before SCF.
- Root cause: Not applicable to this generation step. Historical formatting failure and malformed-GQD lineage were treated as known reproducibility hazards and explicitly guarded against.
- Correction: Fresh C1-explicit filenames, fresh checkpoint paths, exact validated Cartesian coordinates, deterministic run IDs, and an independent post-write audit were used. Historical non-C1 complex input files were not overwritten, edited, staged, or reused.
- Why the correction was justified: The corrected COOH-GQD structural model supersedes the malformed historical substrate. Fresh lineage-explicit production inputs prevent accidental reuse or ambiguity and ensure that submitted calculations can be traced exactly to the accepted corrected monomers and validated complex-construction checkpoint.
- Decision / advancement gate: PASS — corrected production inputs generated. PASS — all three inputs independently audited against their validated XYZ sources. PASS — exact production method/resources confirmed. PASS — unique fresh run IDs established. HOLD — no Gaussian job may be submitted until these three corrected inputs and this journal record are selectively staged, reviewed, committed, pushed to origin/main, and local HEAD is verified identical to origin/main.
- Archive / checksum status: No Gaussian output or checkpoint exists yet for these three runs, so the scientific archive and archive_manifest.tsv are unchanged. Input SHA256 values are recorded above and will define the immutable pre-submission input identities.
- What remains: Selectively stage LAB_JOURNAL.md and only the three C1-explicit corrected Erlotinib Gaussian inputs; verify the staged set and staged diff checks; commit and push the production-input checkpoint; verify HEAD equals origin/main; then submit the corrected Erlotinib calculations.
- Next action: Selectively stage the corrected Erlotinib production-input checkpoint while leaving the three historical non-C1 complex inputs, scripts/build_complex.py, and structures/complexes/ untracked and quarantined.

### Entry 059 — 2026-10-27 — Corrected Erlotinib Maple production execution and disposition reconciliation
- Scientific/build objective: Reconcile the actual Maple execution outcomes for the three corrected C1-explicit COOH-GQD–Erlotinib production calculations generated in Entry 058, assign scientific dispositions without conflating computational QC with scientific interpretation, and establish the transition point from Maple to Magnolia.
- Starting state: Entry 058 generated and independently audited the corrected flat, slipped, and edge Gaussian inputs and placed submission on HOLD pending version-control closure. The production-input checkpoint was committed as 62955485963f3f4eb9496127b57d04b15c7278b1 at 2026-10-20 15:36:38 -0500 and pushed to origin/main at 15:40:01 -0500, before the first production job started. The executed input SHA256 values exactly match both the committed files and the execution provenance.
- Input identities: Flat SHA256=2cd49a8776ed2531b69cd9f0a4990523d6d16aebcc885ce03ecdf8c8162cff41. Slipped SHA256=da8186ad21216ea364472c98f9053f8ad6cb8d8899fcc1f47c8d7cfcd3ebb093. Edge SHA256=a1d55c8da4a18e2f3fbf92f2e9e66df92df28465ea32b9582c0ac040143c87c4.
- Job IDs / run IDs: Flat B3LYP-COOH-GQD-ERLOTINIB-FLAT-001 / PBS 7843624.maple / cn056. Slipped B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001 / PBS 7843630.maple / cn119. Edge B3LYP-COOH-GQD-ERLOTINIB-EDGE-001 / PBS 7843638.maple / cn067.
- Git commit: Executed scientific inputs trace exactly to 62955485963f3f4eb9496127b57d04b15c7278b1. Post-run reconciliation checkpoint pending.
- Commands / actions performed: Reconciled preserved Maple provenance, Gaussian logs, QC summaries, scheduler evidence, run ledger, and archive artifacts for all three corrected Erlotinib orientations. Confirmed that each execution referenced the committed C1-explicit input lineage. Added scientific dispositions through run_notes.tsv while preserving automatic execution/QC status in run_log.tsv. Retained successful adsorption minima as scientific evidence and retained the failed edge run as infrastructure-failure evidence without assigning a scientific conclusion to the edge geometry.
- Files changed: run_notes.tsv; run_log.tsv; calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-ERLOTINIB-FLAT-001.prov; calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001.prov; calculations/phase1_dft/b3lyp/prov/B3LYP-COOH-GQD-ERLOTINIB-EDGE-001.prov; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_c1_erlotinib_flat_b3lyp_optfreq_v01.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_c1_erlotinib_slipped_b3lyp_optfreq_v01.summary.txt; calculations/phase1_dft/b3lyp/summaries/cooh_gqd_c1_erlotinib_edge_b3lyp_optfreq_v01.summary.txt; archive_manifest.tsv; scripts/build_archive_manifest.sh; LAB_JOURNAL.md.
- Validation performed: Flat — normal termination, optimization completed, zero imaginary frequencies, QC PASS, SCF=-3575.30485771 Hartree, ZPE=0.971034 Hartree, Gibbs=-3574.426086 Hartree, log SHA256=7ddbddbaabd9ce547a9402c8832fa94e45eaeb001e4ed342622c6c49ab0adc48. Slipped — normal termination, optimization completed, zero imaginary frequencies, QC PASS, SCF=-3575.30729853 Hartree, ZPE=0.971369 Hartree, Gibbs=-3574.428296 Hartree, log SHA256=42c463a40ffe43ec56b9ffbbc22d2ba06a2ba82c842593ecc6797c58f4f22c6d. Edge — abnormal termination, optimization not completed, QC FAILED; preserved evidence records a Gaussian write/allocation failure, segmentation violation, and Cgroup memsw-limit condition; log SHA256=dcd48c53a3755848fe76d48c8fd6bdbe18c3accac78b8c47d17bccbc27364274. The incomplete edge SCF value is retained only as execution metadata and is not treated as a final scientific energy.
- Result: Flat and slipped are valid corrected C1 Erlotinib adsorption minima and receive scientific_disposition=ACCEPTED_ADSORPTION_MINIMUM. The edge calculation did not complete and receives scientific_disposition=RETAINED_INFRASTRUCTURE_FAILURE. No scientific rejection or acceptance of the edge adsorption hypothesis is inferred from the failed Maple execution.
- Problems encountered: The edge calculation failed within minutes after Gaussian reported an erroneous write/allocation condition; preserved scheduler output records `g_write: Cannot allocate memory`, segmentation violation, and `Cgroup memsw limit exceeded`. No run-specific numeric memory-allocation value is assigned beyond the directly preserved evidence.
- Root cause: The directly preserved evidence supports classification as an execution-resource/infrastructure failure. It does not support a chemical or structural failure conclusion for the edge starting geometry.
- Correction: Do not retry B3LYP-COOH-GQD-ERLOTINIB-EDGE-001 on Maple. Preserve the failed run immutably, retain flat/slipped as valid scientific evidence, and move further Gaussian execution to Magnolia only after controlled platform validation.
- Why the correction was justified: Separating execution/QC status from scientific disposition preserves the factual history of each job while preventing a scheduler/resource failure from being misinterpreted as evidence against a molecular hypothesis.
- Decision / advancement gate: PASS — flat corrected Erlotinib adsorption minimum accepted. PASS — slipped corrected Erlotinib adsorption minimum accepted. RETAIN — edge Maple failure as infrastructure evidence only. HOLD — new Gaussian production on Magnolia remains unauthorized until the Magnolia Gaussian workflow is validated against an already accepted scientific baseline.
- Archive / checksum status: New Erlotinib Maple logs/checkpoints are inventoried in archive_manifest.tsv. The complete archive manifest contains 71 files and passes checksum verification. Flat checkpoint SHA256=50ba43048b015bea7509f4aa511e5bf362c4fa6f29bd43661f26e33e391747e8; slipped checkpoint SHA256=4a01c2a5683afc3cd75238d61204b4d24f9974364d11ac6acc9fb759691363d5; edge checkpoint SHA256=2a36ddfa1ea85d0ca0ab00e4face8e80a83f3c5c6e2df0336469dd6f7f93d355.
- What remains: Complete and validate the Magnolia Slurm Gaussian wrapper, establish checkpoint portability from historical Gaussian 16 C.01 data, execute a controlled cross-platform validation against the accepted isolated Erlotinib baseline, and reconcile the resulting provenance, ledger, and archive records.
- Next action: Validate the Magnolia Gaussian workflow against the accepted isolated Erlotinib baseline.

### Entry 060 — 2026-10-27 — Magnolia Gaussian workflow and cross-platform validation
- Scientific/build objective: Establish a controlled Gaussian 16 workflow on Magnolia, verify portability of the historical Erlotinib checkpoint lineage from Gaussian 16 C.01 to C.02, and determine whether Magnolia reproduces the already accepted isolated Erlotinib B3LYP baseline before authorizing further production calculations.
- Starting state: Maple was being retired in favor of Magnolia. MCSR guidance established Gaussian on Magnolia as a CPU workload using Gaussian 16 C.02. Corrected Erlotinib flat and slipped Maple calculations had passed, while the edge job was retained as an infrastructure/resource failure. New Magnolia production remained on HOLD pending platform validation.
- Commands / actions performed: Developed scripts/run_gaussian_magnolia.slurm for Slurm execution on defq with one node, one task, 16 CPUs, 64 GB scheduler memory, and Gaussian input resources of 16 shared cores and 32 GB. Added immutable input/provenance gates, local /tmp Gaussian scratch, Gaussian build capture, scheduler metadata, Git/runtime metadata, input/output/checkpoint hashes, QC summary generation, and exit-code capture. Confirmed Gaussian 16 C.02 formchk could read historical Gaussian 16 C.01 Erlotinib checkpoints. Converted the historical Erlotinib PM6 checkpoint through formchk/unfchk into a Magnolia-native seed checkpoint and created a dedicated B3LYP validation input using geom=check. Committed the Magnolia validation workflow as 109a079336a9215bdb472b9908db63002a4aac45 before submission.
- Validation input: calculations/phase1_dft/b3lyp/inputs/erlotinib_b3lyp_optfreq_magnolia_validation_v01.com. Input SHA256=941371ccdefa43d930d37200fd4e3fdd3483ddb931b5c487022df22852b464b0. Magnolia seed checkpoint SHA256=c06d039ef78b62b42ec121a7269fb95229a2c546cb5646e7cbb3986a3449fea7.
- Files changed: scripts/run_gaussian_magnolia.slurm; calculations/phase1_dft/b3lyp/inputs/erlotinib_b3lyp_optfreq_magnolia_validation_v01.com; calculations/phase1_dft/b3lyp/prov/B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001.prov; calculations/phase1_dft/b3lyp/summaries/erlotinib_b3lyp_optfreq_magnolia_validation_v01.summary.txt; run_notes.tsv; run_log.tsv; archive_manifest.tsv; scripts/build_archive_manifest.sh; scripts/build_run_log.sh; LAB_JOURNAL.md.
- Job ID / run ID: B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001 / Slurm job 320607 / node019 / defq.
- Git commit: Magnolia validation workflow committed as 109a079336a9215bdb472b9908db63002a4aac45. Validation provenance records runtime_git_commit=109a079336a9215bdb472b9908db63002a4aac45.
- Validation performed: Magnolia Gaussian 16 C.02 run completed normally with optimization completed, zero imaginary frequencies, and QC PASS. SCF=-1317.40085224 Hartree; ZPE=0.420518 Hartree; Gibbs=-1317.040903 Hartree. These values reproduce the accepted Maple Gaussian 16 C.01 B3LYP-ERLOTINIB-001 baseline exactly to the precision reported by the QC summaries. Gaussian exit=0 and QC exit=0. Validation log SHA256=3a4b5820655e5e4ca65f7b35fb2402e7682bcd3af6dea96c0ebab139860bdecf. Validation checkpoint SHA256=1e7ce47fc3fa33328a8679ac0c9f73bc9c1ad686cabf0f04ccc2f72f1905843e. Validation summary SHA256=21448b95c49914cf91ff057fb803dc5daf067719841c11034baea4ed65cf7427.
- Result: Magnolia Gaussian 16 C.02 reproduced the accepted Maple Gaussian 16 C.01 isolated Erlotinib baseline at all scientific acceptance gates and reported energies. The run receives scientific_disposition=ACCEPTED_PLATFORM_VALIDATION. Magnolia is therefore scientifically validated for continuation of the Gaussian workflow.
- Problems encountered: Historical binary checkpoints originated under Gaussian 16 C.01, while Magnolia uses Gaussian 16 C.02. Direct platform migration required explicit checkpoint-read testing and conversion rather than assuming binary portability. The validation provenance also stored the committed repository identity under runtime_git_commit while the legacy git_commit field remained NA.
- Root cause: Platform migration introduced both a Gaussian-version boundary and a provenance-schema difference. Neither issue altered the scientific method, but both required controlled validation before production continuation.
- Correction: Use formchk/unfchk to establish a Magnolia-native seed when crossing the historical C.01/C.02 checkpoint boundary. Update scripts/build_run_log.sh so runtime_git_commit is used when git_commit is empty, NA, or UNKNOWN. Regenerate run_log.tsv after the repair.
- Why the correction was justified: The accepted isolated Erlotinib calculation provides a direct scientific control for validating the new platform. Exact reproduction of the accepted QC gates and reported SCF, ZPE, and Gibbs values demonstrates continuity of the Gaussian workflow, while preserving the actual runtime commit restores traceability in the generated ledger.
- Decision / advancement gate: PASS — Magnolia Slurm wrapper validated. PASS — Gaussian 16 C.01 historical checkpoint lineage successfully migrated to a C.02-native seed. PASS — controlled Erlotinib cross-platform validation. PASS — normal termination, completed optimization, zero imaginary frequencies, QC PASS, and exact reported-energy reproduction. RELEASE — Magnolia Gaussian 16 C.02 CPU workflow is authorized for subsequent dissertation Gaussian production. Maple remains closed to new production work.
- Archive / checksum status: Magnolia validation log/checkpoint and portability seed are inventoried in archive_manifest.tsv. scripts/build_archive_manifest.sh was extended for corrected Erlotinib adsorption and Magnolia-validation lineages. The regenerated archive manifest contains 71 physical archive files, and `scripts/build_archive_manifest.sh --verify` returned PASS for all 71.
- What remains: Complete the post-Entry-058 repository reconciliation, verify scientific-disposition and ledger records for the Maple and Magnolia runs, inspect the complete Git diff, selectively stage only authoritative corrected-lineage/reproducibility artifacts, commit and push the reconciliation checkpoint, and verify HEAD equals origin/main.
- Next action: Perform final post-Entry-058 reconciliation and remote-closure validation.

### Entry 061 — 2026-10-28 — Magnolia checkpoint remote closure and post-Entry-058 reconciliation
- Scientific/build objective: Record final remote closure of the post-Entry-058 Erlotinib execution reconciliation and Magnolia platform-validation checkpoint after scientific, provenance, ledger, archive, and version-control validation.
- Starting state: Entries 059 and 060 reconciled the corrected Erlotinib Maple production outcomes and Magnolia Gaussian 16 C.02 validation. The complete authoritative reconciliation set was committed as cf5801de06460b7dfbf15ba606ca767c507503ac and pushed to origin/main.
- Commands / actions performed: Validated scripts/build_run_log.sh and scripts/build_archive_manifest.sh with bash syntax checks; regenerated the 25-run ledger; verified the complete 71-file archive manifest; confirmed staged-diff integrity; selectively committed only authoritative corrected-lineage, provenance, summary, ledger, archive, and workflow artifacts; pushed main to GitHub; verified local HEAD and origin/main with git rev-parse; inspected the post-push working tree.
- Files changed: LAB_JOURNAL.md only for this closure record. The remotely closed reconciliation checkpoint contains Entries 059-060, Maple and Magnolia provenance, QC summaries, run_notes.tsv, run_log.tsv, archive_manifest.tsv, and the repaired deterministic ledger/archive builders.
- Git commit: Reconciliation checkpoint cf5801de06460b7dfbf15ba606ca767c507503ac. Closure-record commit pending.
- Validation performed: Archive verification PASS for all 71 physical archive files. Ledger contains 25 runs. B3LYP-COOH-GQD-ERLOTINIB-FLAT-001 and B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001 remain QC PASS with scientific_disposition=ACCEPTED_ADSORPTION_MINIMUM. B3LYP-COOH-GQD-ERLOTINIB-EDGE-001 remains execution FAILED with scientific_disposition=RETAINED_INFRASTRUCTURE_FAILURE and no scientific conclusion assigned to the edge geometry. B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001 remains QC PASS with scientific_disposition=ACCEPTED_PLATFORM_VALIDATION. `git rev-parse HEAD` and `git rev-parse origin/main` both returned cf5801de06460b7dfbf15ba606ca767c507503ac.
- Result: The complete post-Entry-058 scientific and computational reconciliation is present on GitHub and remotely verified. Magnolia Gaussian 16 C.02 has reproduced the accepted Maple Gaussian 16 C.01 Erlotinib baseline and is authorized for subsequent dissertation Gaussian production. Maple is closed to new production calculations. Corrected flat and slipped Erlotinib adsorption minima are retained as accepted scientific evidence; the failed Maple edge run is retained only as infrastructure/resource-failure evidence.
- Problems encountered: During reconciliation, long interactive heredoc pastes required recovery and verification, and generated run_log.tsv rows with absent notes initially produced trailing-tab whitespace. The journal was verified intact, and scripts/build_run_log.sh was repaired to write NA for absent notes so deterministic ledger generation passes Git whitespace checks.
- Correction: Preserve the repaired builders, reconciled run dispositions, validated Magnolia workflow, complete archive inventory, and quarantined historical malformed-GQD artifacts as separate lineages.
- Decision / advancement gate: PASS — Maple production outcomes reconciled. PASS — Magnolia Gaussian platform validation accepted. PASS — scientific dispositions separated from execution/QC status. PASS — 71-file archive integrity verified. PASS — post-Entry-058 reconciliation committed, pushed, and remotely verified at cf5801de06460b7dfbf15ba606ca767c507503ac. HOLD — this closure record itself must be committed, pushed, and remotely verified before the Magnolia checkpoint is declared fully closed.
- Archive / checksum status: Complete archive inventory remains 71 files with verification PASS. No archived Gaussian scientific output was modified during final closure.
- What remains: Commit and push this Entry 061 closure record and perform one final HEAD-versus-origin/main verification.
- Next action: Version-control this closure record, verify remote identity, then formally close the Magnolia checkpoint and proceed from the validated Magnolia production baseline.

### Entry 062 — 2026-10-28 — Evidence-register audit repair of PM6-ABT737-001 ledger classification
- Scientific/build objective: Reconcile a run-ledger status inconsistency discovered while constructing the Scientific Evidence Register and prevent a preserved failed ABT-737 PM6 attempt from inheriting the QC summary of its successful retry.
- Starting state: The journal and failed-run archive classify PM6-ABT737-001 as an abnormal Gaussian input-format failure caused by a missing terminating blank record, superseded by PM6-ABT737-002. The generated run_log.tsv incorrectly showed PM6-ABT737-001 as PASS because the run-log builder's legacy basename-summary fallback resolved to the successful retry summary sharing the same output basename.
- Commands / actions performed: Audited the failed-run provenance and failed summary; confirmed PBS job 7738511.maple on cn080, gaussian_exit=1, qc_exit=2, abnormal termination, optimization not completed, and failed log SHA256=92281568580c8bdf45415ac973bd23a997118426b1beb02abd1f44401eeb9b12. Updated scripts/build_run_log.sh to prefer a run-local *.failed.summary.txt when provenance resides under a failed_runs/<RUN_ID>/ lineage. Added RETAINED_INPUT_FORMAT_FAILURE to run_notes.tsv for PM6-ABT737-001 and repaired the generated ledger row to status=FAILED with no final SCF/Gibbs values.
- Files changed: scripts/build_run_log.sh; run_notes.tsv; run_log.tsv; LAB_JOURNAL.md.
- Job IDs / run IDs: PM6-ABT737-001 / PBS 7738511.maple / cn080; successful corrected retry PM6-ABT737-002 remains unchanged.
- Validation performed: Failed-run provenance and failed summary agree on abnormal termination and qc_status=FAILED. The preserved failed log SHA256 matches the failed-run archive record. The corrected ledger no longer imports the successful PM6-ABT737-002 summary into the PM6-ABT737-001 row.
- Result: PM6-ABT737-001 is correctly represented as execution FAILED with scientific_disposition=RETAINED_INPUT_FORMAT_FAILURE. PM6-ABT737-002 remains the valid corrected PM6 result. The run-log builder now prevents this class of basename collision for preserved failed-run lineages.
- Problems encountered: Legacy output-basename summary fallback was ambiguous when a failed attempt and successful retry reused the same working output basename.
- Root cause: The run-log builder selected summaries from the normal stage summaries directory using the output basename without first checking for a run-local failed summary associated with failed-run provenance.
- Correction: Prioritize run-local failed summaries for provenance paths under failed_runs/, then fall back to canonical run-ID and legacy basename summaries only when appropriate.
- Why the correction was justified: Execution/QC history must remain immutable and must not be overwritten by later retries. The repair changes only ledger reconstruction logic and scientific-disposition metadata; it does not alter any Gaussian calculation or accepted scientific result.
- Decision / advancement gate: PASS — ledger classification repaired. PASS — successful ABT-737 retry remains unaffected. PASS — Scientific Evidence Register may use the corrected canonical ledger state.
- Archive / checksum status: No archived Gaussian file was modified. Failed-run log/checkpoint remain preserved under archive/failed_runs/PM6-ABT737-001/.
- What remains: Commit and remotely verify this evidence-register audit repair together with subsequent evidence-control artifacts as appropriate.
- Next action: Build the Scientific Evidence Register, Acceptance Gates v2.0, SEP-001, Scientific Status Brief, and Supersession Register from the corrected canonical repository state.

### Entry 063 — 2026-10-28 — Scientific Evidence and Decision-Control layer initialization
- Scientific/build objective: Establish a repository-controlled evidence layer that converts the detailed run/journal history into concise current scientific status, explicit acceptance gates, claim-level evidence indexing, and controlled supersession records for dissertation and committee review.
- Starting state: The Magnolia checkpoint was remotely closed; corrected COOH-GQD C1 was the authoritative baseline; isolated drug baselines remained accepted; corrected Erlotinib flat/slipped minima were accepted; edge remained unresolved after a retained Maple infrastructure failure; Magnolia was validated for production. Entry 062 repaired the PM6-ABT737-001 failed-run ledger reconstruction defect discovered during evidence-register audit.
- Commands / actions performed: Created SCIENTIFIC_STATUS.md as the canonical current-state summary; created docs/acceptance_gates_v2.md to separate machine QC from full scientific acceptance; created scientific_evidence_register.tsv to index current scientific claims against run IDs, gates, dispositions, and archive evidence; created supersession_register.tsv to preserve predecessor/replacement lineages and open follow-up; updated README.md to point users to the evidence-control layer.
- Files changed: SCIENTIFIC_STATUS.md; docs/acceptance_gates_v2.md; scientific_evidence_register.tsv; supersession_register.tsv; README.md; LAB_JOURNAL.md.
- Job IDs / run IDs: No new Gaussian run was submitted. Evidence control references the existing canonical run ledger, including B3LYP-COOH-GQD-C1-004, B3LYP-COOH-GQD-C2-005, the accepted isolated drug baselines, corrected Erlotinib flat/slipped/edge executions, and B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001.
- Validation performed: Evidence-control claims were cross-checked against run_log.tsv, run_notes.tsv, archive_manifest.tsv, docs/scientific_scope.md, docs/computational_workflow.md, and relevant LAB_JOURNAL entries. The register preserves the distinction between execution/QC status and scientific disposition. Historical malformed-GQD results remain preserved and superseded rather than deleted. PM6-ABT737-001 is represented as FAILED / RETAINED_INPUT_FORMAT_FAILURE after the Entry-062 ledger repair.
- Result: The repository now has a canonical scientific evidence and decision-control layer suitable for generating committee-facing status briefs and Scientific Evidence Packages without requiring reconstruction of the full computational history.
- Problems encountered: During register construction, the PM6-ABT737-001 ledger inconsistency exposed a legacy failed-run summary-selection bug. That defect was repaired and documented in Entry 062 before freezing the evidence-control records.
- Root cause: Prior project architecture emphasized run execution, provenance, and journaling but did not provide a single controlled layer for current claims, acceptance meaning, and supersession relationships.
- Correction: Add explicit current-status, evidence-register, acceptance-gate, and supersession controls while preserving the detailed Lab Journal, run ledger, provenance, and archive as the underlying audit trail.
- Why the correction was justified: Committee review requires a concise view of what is currently accepted, superseded, unresolved, and authorized next. The evidence layer reduces communication ambiguity without hiding failures or rewriting historical science.
- Decision / advancement gate: PASS — scientific evidence-control architecture established. PASS — repository and committee-facing terminology aligned. RELEASE — SEP-001 and the Current Scientific Status Brief may be generated from these canonical controls. HOLD — later SEP packages must be populated only as their underlying scientific claims pass the applicable Acceptance Gates v2.0 controls.
- Archive / checksum status: No Gaussian archive artifact was modified. Existing 71-file reconciliation archive verification remains the latest completed archive-integrity checkpoint.
- What remains: Generate and store the committee-readable Scientific Evidence Register workbook, Supersession Register workbook, Acceptance Gates v2.0 document, SEP-001, Current Scientific Status Brief, and committee package index in the controlled Google Drive hierarchy; then proceed with the corrected Erlotinib edge calculation on Magnolia and subsequent Phase I evidence packages.
- Next action: Populate CDSE/GQD Dissertation/00_CURRENT_STATUS and Current_Committee_Package from the canonical evidence-control checkpoint.

### Entry 064 — 2026-10-29 — Execution Plan v2.0, Computational Workflow v2.0, storage-map reconciliation, and publication-journal architecture
- Scientific/build objective: Reconcile the project execution plan and canonical Phase I computational workflow with the corrected GQD baseline, Acceptance Gates v2.0, the validated Magnolia production platform, the current Erlotinib adsorption state, the Scientific Evidence/Supersession control layer, and the new scientific-state Google Drive architecture; establish a separate curated Research Journal Publication/Defense Edition without replacing the audit journal.
- Starting state: The older Drive execution plan remained calendar-first and predated the structural-model correction, Magnolia validation, current Erlotinib flat/slipped results, evidence-control layer, and revised completion forecast. The live computational workflow already contained much of the corrected structural and complex-construction logic but did not yet formally integrate G0-G9 governance, active-platform status, current edge disposition, the scientific-disposition model, or the new Drive run-archive map. The prior storage map still referenced the legacy Drive 02_archive structure. The existing journal drafts were audit-oriented and too verbose for a future defense-table publication copy.
- Commands / actions performed: Added docs/execution_plan_v2.md; replaced docs/computational_workflow.md with the canonical Phase I Workflow v2.0; reconciled docs/storage_map.md to CDSE/GQD Dissertation and 04_RUN_ARCHIVE/<RUN_ID>; added docs/research_journal_publication_edition.md defining the curated print/defense journal design, milestone templates, failure/correction templates, defining principles, and update rules; linked the new controls from README.md and SCIENTIFIC_STATUS.md.
- Files changed: docs/execution_plan_v2.md; docs/computational_workflow.md; docs/storage_map.md; docs/research_journal_publication_edition.md; README.md; SCIENTIFIC_STATUS.md; LAB_JOURNAL.md.
- Scientific state preserved: Authoritative carrier remains B3LYP-COOH-GQD-C1-004. Isolated drug baselines remain accepted. Erlotinib flat and slipped remain ACCEPTED_ADSORPTION_MINIMUM. Maple edge remains RETAINED_INFRASTRUCTURE_FAILURE with no scientific conclusion. Magnolia remains the active validated Gaussian production environment.
- Methodological refinement recorded: PM6 remains an isolated-monomer preparation step where applicable but is not used to choose, pre-optimize, deduplicate, or rank complex adsorption basins. Complex basin decisions proceed from accepted B3LYP monomers directly at B3LYP-D3(BJ)/6-31G(d,p), SMD water, under the applicable acceptance gates.
- Phase III implementation control: GROMACS remains the planned MD engine in the scientific scope, but a pre-production implementation checkpoint will evaluate GPU-enabled GROMACS availability and the potential role of NAMD/VMD for validation, visualization, or production with committee input. This does not change the scientific question.
- Execution forecast: Replaced the obsolete week-number calendar with a gate-based forecast beginning from the current corrected Erlotinib checkpoint. Stretch objective is major Phase I/II computational completion by late December 2026; controlled objective is major computational-dataset closure and docking/MD transition during January 2027, with final defense readiness dependent on MD throughput, analysis, committee review, and dissertation integration.
- Publication-journal control: LAB_JOURNAL.md remains the authoritative chronological audit record. The Publication/Defense Edition is a curated derivative updated only at scientific milestones and organized around question → evidence → decision → defining principle → next gate.
- Decision / advancement gate: PASS — execution strategy, Phase I workflow, storage map, and journal-publication architecture are reconciled with the current scientific state. No accepted energy, geometry, or scientific disposition was changed by this documentation update.
- Archive / checksum status: No Gaussian log/checkpoint/archive artifact was modified. Existing archive-manifest evidence remains unchanged.
- What remains: Generate and visually verify the formatted Execution Plan v2.0, Computational Workflow v2.0, and initial Research Journal Publication Edition template for Google Drive/committee use; continue the corrected Erlotinib edge calculation on Magnolia under a new run ID.
- Next action: Publish the formatted v2 documentation and living journal template while the execution workspace proceeds with the next Magnolia calculation.

### Entry 065 — 2026-10-29 — Formatted v2 documentation and Research Journal Publication Edition Drive closure
- Scientific/build objective: Complete the formatted, visually verified working editions of the GQD Dissertation Execution Plan v2.0, Computational Workflow v2.0, and initial GQD Computational Research Journal Publication/Defense Edition template, and place the canonical working copies into the scientific-state Google Drive hierarchy.
- Starting state: Entry 064 established the canonical repository text and publication-journal architecture. Formatted DOCX/PDF deliverables still required layout QA and Drive placement.
- Commands / actions performed: Generated Georgia-based charcoal/gray/muted-gold working editions; rendered every DOCX to page images for visual QA; corrected orphaned pagination and split callouts; re-rendered and reviewed the final 6-page Execution Plan, 8-page Computational Workflow, and 10-page Research Journal template. Uploaded DOCX and PDF copies of the Execution Plan and Computational Workflow to CDSE/GQD Dissertation/08_METHODS_REPRODUCIBILITY/. Created CDSE/GQD Dissertation/10_RESEARCH_JOURNAL_PUBLICATION_EDITION/ with 00_CURRENT_EDITION, 01_MILESTONE_ASSETS, 02_FIGURES, and 03_PRINT_EXPORTS subfolders; uploaded the current journal-template DOCX/PDF to 00_CURRENT_EDITION/.
- Files changed in repository: LAB_JOURNAL.md only. Canonical v2 content remains in docs/execution_plan_v2.md, docs/computational_workflow.md, docs/storage_map.md, and docs/research_journal_publication_edition.md.
- Validation performed: Final formatted documents were rendered and visually inspected page-by-page. No clipping, broken tables, orphan continuation pages, or unresolved pagination defects remained at closure.
- Result: PASS — Execution Plan v2.0, Computational Workflow v2.0, and the living Research Journal Publication/Defense Edition template are established in both canonical repository form and human-reviewable Drive deliverable form.
- Publication-journal rule: LAB_JOURNAL.md remains the authoritative chronological audit record. The publication edition is updated at scientific milestones and may improve aesthetically over time without rewriting audit history.
- Scientific effect: Documentation and presentation controls only. No Gaussian result, accepted energy, geometry, scientific disposition, or advancement decision changed.
- What remains: Continue the computational workflow from the current advancement point; update the publication edition after new scientific milestones; add full calculation run packages to 04_RUN_ARCHIVE/<RUN_ID>/ as that archive layer is populated.
- Next action: Execute/reconcile the next corrected Erlotinib edge lineage on Magnolia and update evidence/control documents only when the scientific state changes.

### Entry 066 — 2026-11-02 — Canonical standalone GQD geometry/topology audit and SEP-001 reproducibility control
- Scientific/build objective: Consolidate the previously distributed independent COOH-GQD geometry/topology validation logic into one named repository-controlled audit tool so that historical and corrected GQD model decisions, best-fit-plane metrics, graph invariants, COOH connectivity, and SEP-001 side-profile figures can be reproduced from a single command.
- Starting state: Entries 041, 047, and 051 documented independent historical, post-PM6, and post-DFT GQD geometry/topology audits, while deterministic graph/structure controls were implemented across scripts/build_circumcoronene.py, scripts/hydrogenate_circumcoronene.py, and scripts/functionalize_circumcoronene_cooh.py. No single standalone script previously represented the complete independent audit. The repository did not use Open Babel, RDKit, or NetworkX as the deciding GQD topology audit.
- Commands / actions performed: Added scripts/audit_gqd_geometry_topology.py. The tool accepts repository-controlled XYZ files and Gaussian .log/.out files parsed through cclib; Gaussian trajectories can be audited at the first, last, or an explicitly indexed coordinate frame. The default project mapping treats the first 75 atoms as the GQD fragment and C1-C54 as the graphene scaffold. The tool independently infers whole-GQD covalent bonds from covalent-radius-scaled Cartesian distances; reconstructs the C54 scaffold graph from C-C distances; calculates edge count, degree distribution, connectedness, cycle rank, and six-membered-cycle count; computes a least-squares best-fit scaffold plane by singular-value decomposition and reports RMS/span/max-absolute deviation; identifies the COOH carbon, scaffold attachment, two oxygens, and hydroxyl O-H connectivity; returns component PASS/FAIL gates and an overall GQD MODEL AUDIT result; and can write JSON, inferred-bond TSV, and reproducible side-profile figures. Added docs/gqd_geometry_topology_audit.md with the audit definition, thresholds, reference commands, expected reference values, and historical-geometry nuance. Updated docs/computational_workflow.md and docs/acceptance_gates_v2.md to identify this script as the canonical independent GQD model audit.
- Files changed: scripts/audit_gqd_geometry_topology.py; docs/gqd_geometry_topology_audit.md; docs/computational_workflow.md; docs/acceptance_gates_v2.md; LAB_JOURNAL.md.
- Job IDs / run IDs: No Gaussian job was submitted. The audit references the historical B3LYP-COOH-GQD-001 lineage and the corrected B3LYP-COOH-GQD-C1-004 baseline as reproducibility controls.
- Validation performed: The audit mathematics were cross-checked independently against the repository-controlled historical final XYZ structures/accepted/cooh_gqd_b3lyp_accepted.xyz and authoritative corrected XYZ structures/optimized/cooh_gqd_class1_c1_b3lyp_optfreq_v03.xyz. Historical final scaffold best-fit-plane metrics reproduce RMS=1.688714 A, span=6.105481 A, max|deviation|=3.849276 A. Under the canonical final-XYZ distance audit it has 72 scaffold edges, 18 degree-2 carbons, 36 degree-3 carbons, connected graph, cycle rank 19, but only 16 six-membered cycles and therefore fails the circumcoronene topology gate in addition to the severe-planarity gate. Corrected C1 reproduces RMS=0.008792 A, span=0.047391 A, max|deviation|=0.027413 A, 72 scaffold edges, 18 degree-2 carbons, 36 degree-3 carbons, connected graph, cycle rank 19, 19 six-membered cycles, and 93 inferred GQD bonds; it passes the structural audit.
- Historical-geometry nuance: Entry 041's 73 perceived scaffold edges, two degree-4 carbons, and cycle rank 20 describe the original/source historical geometry traced before the accepted B3LYP endpoint. The repository-controlled final historical B3LYP XYZ need not reproduce every original-source distance classification. It independently remains invalid because the final geometry has the wrong six-membered-ring signature and extreme out-of-plane deformation. The new Gaussian-log --geometry first/last control makes this distinction explicitly reproducible when the full historical log is present in the scientific archive.
- Planarity thresholds: The standalone audit currently uses configurable screening defaults of scaffold plane RMS <=0.25 A and span <=0.75 A. These are project reproducibility screening limits for severe deformation, not universal graphene constants, and are deliberately looser than the accepted corrected C1 geometry while decisively rejecting the historical warped scaffold.
- Result: PASS — one named canonical independent GQD geometry/topology audit tool now exists. PASS — the tool's reported reference quantities are aligned with the documented historical and corrected structural decisions. PASS — SEP-001 Figures 1-2 can be regenerated from the same committed tool rather than from an untracked plotting calculation. No prior scientific result is changed.
- Problems encountered: The earlier evidence package could accurately describe a custom Python audit but could not name one standalone repository script because the original independent checks were distributed across journaled analyses and construction/validation scripts.
- Root cause: The project evolved its structural-validation gates incrementally during the GQD correction, before a consolidated audit utility was formalized.
- Correction: Preserve the historical audit record, consolidate its established logic into a standalone independent script, explicitly document the final-XYZ versus original-source historical distinction, and use the script for future GQD structural acceptance and reproducible evidence figures.
- Why the correction was justified: A single named, version-controlled audit reduces ambiguity in committee review, makes independent model validation repeatable, prevents builder self-validation from being the sole basis for acceptance, and directly supports Acceptance Gates G1, G2, G3, and G9.
- Decision / advancement gate: PASS — canonical audit tool established and integrated into Workflow v2.0 / Acceptance Gates v2.0. RETAIN — historical Entry-041 findings as provenance; do not rewrite them to force identity with the final-XYZ audit. RELEASE — future SEP-001 structural figures and model-audit statements should cite scripts/audit_gqd_geometry_topology.py and docs/gqd_geometry_topology_audit.md.
- Archive / checksum status: No Gaussian log, checkpoint, accepted geometry, or archive-manifest entry was modified. The authoritative C1 Gaussian log hash remains ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61.
- What remains: Regenerate the SEP-001 side-profile figures with the canonical script in a local repository/archive environment; revise the committee-facing SEP-001 method language and remove any unsupported claim about the exact historical construction operation; reconcile the one-page Phase I results summary against the live run ledger and current repository checkpoint.
- Next action: Prepare the revised SEP-001 and one-page accepted-results summary for committee transmission together with the raw accepted Gaussian calculation evidence requested by Dr. Leszczynski.

### Entry 067 — 2026-11-02 — Committee calculation-evidence package reconciliation after request for direct calculation review
- Scientific/build objective: Reconcile committee-facing calculation evidence after a direct request from the dissertation chair to see calculation results, while preserving the separation between raw Gaussian execution evidence, repository reproducibility records, scientific interpretation, and the unresolved Erlotinib edge calculation.
- Starting state: Entry 066 established scripts/audit_gqd_geometry_topology.py as the canonical standalone GQD structural audit. The existing SEP-001 and one-page Phase I results-summary drafts predated that named tool and contained two committee-facing issues: SEP-001 included an unsupported statement assigning the historical defect to a specific automated construction mechanism, and the Phase I summary incorrectly described the accepted carrier/drug/Erlotinib Maple calculations as Magnolia executions. The Phase I summary also used placeholders instead of the four isolated-drug energies and implied that full Gaussian logs were stored directly in GitHub.
- Commands / actions performed: Cross-checked all committee-facing energies, frequency counts, scientific dispositions, platform identities, and the authoritative C1 log checksum against the live run_log.tsv and archive_manifest.tsv. Reconciled the four isolated drug energies explicitly. Revised SEP-001 to state only the supported historical root-cause conclusion: the malformed coordinates predated the PM6/B3LYP sequence, while the exact historical construction operation remains unestablished. Replaced the prior generic structural-validation description with the named canonical audit tool and its documented outputs. Regenerated the SEP structural side-profile evidence using the canonical audit algorithm and repository-controlled XYZ coordinates, showing scaffold and non-scaffold GQD atoms separately. Rebuilt the one-page Phase I calculation-evidence summary with the correct Maple/Gaussian 16 C.01 execution provenance for accepted historical production results and Magnolia/Gaussian 16 C.02 as the subsequently validated active production platform. Corrected the storage statement so GitHub is described as the reproducibility/control record while full .log/.chk artifacts remain outside Git and are indexed by archive_manifest.tsv.
- Files changed in repository: LAB_JOURNAL.md only. Committee-facing revised DOCX/PDF artifacts were produced outside Git from the repository checkpoint recorded in the documents.
- Job IDs / run IDs: B3LYP-COOH-GQD-C1-004; B3LYP-COOH-GQD-C2-005; B3LYP-ERLOTINIB-001; B3LYP-GEFITINIB-001; B3LYP-VENETOCLAX-001; B3LYP-ABT737-001; B3LYP-COOH-GQD-ERLOTINIB-FLAT-001; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001; B3LYP-COOH-GQD-ERLOTINIB-EDGE-001; B3LYP-ERLOTINIB-MAGNOLIA-VALIDATION-001.
- Validation performed: Live run-ledger values confirm C1 SCF/Gibbs=-2257.83360021/-2257.343499 Ha; C2=-2257.82849431/-2257.338676 Ha; isolated Erlotinib=-1317.40085224/-1317.040903 Ha; Gefitinib=-1857.65516482/-1857.272466 Ha; Venetoclax=-3513.36374367/-3512.544402 Ha; ABT-737=-3588.99456165/-3588.264881 Ha; corrected Erlotinib flat=-3575.30485771/-3574.426086 Ha; slipped=-3575.30729853/-3574.428296 Ha. Accepted minima have zero imaginary frequencies. The edge Maple run remains incomplete and RETAINED_INFRASTRUCTURE_FAILURE. C1 authoritative log SHA256 remains ca303317021c984ea1a7420d111c0db57aa64818a05039c9c39bd46123c11f61. The canonical structural audit reference values reproduce historical final scaffold RMS/span/max|d|=1.688714/6.105481/3.849276 A with 16 six-membered cycles and FAIL; corrected C1 RMS/span/max|d|=0.008792/0.047391/0.027413 A with 19 six-membered cycles and PASS.
- Result: PASS — committee-facing numerical values are reconciled with the live repository. PASS — SEP-001 no longer assigns an unsupported historical construction mechanism. PASS — the one-page summary correctly separates Maple production evidence from Magnolia platform validation. PASS — raw Gaussian artifacts are no longer described as GitHub-hosted. PASS — the revised evidence package can be used as the concise front end to the underlying calculation record.
- Scientific interpretation guardrail: Flat and slipped Erlotinib values are total optimized-complex electronic/Gibbs energies, not counterpoise-corrected binding energies. No complete three-pose ranking is authorized while the edge basin remains unresolved. The failed Maple edge execution is infrastructure evidence only.
- Communication control: The committee response should attach the one-page calculation-evidence summary and revised SEP-001, make clear that raw Gaussian logs/checkpoints can be supplied directly or through a controlled archive, offer a live calculation walkthrough, and treat the campus-arrangement issue as a separate administrative/research-supervision discussion rather than mixing it with the scientific validity of the calculation results.
- Decision / advancement gate: PASS — committee evidence package is ready for transmission after the user attaches the finalized files. HOLD — do not claim that the full raw Gaussian logs are currently in GitHub. HOLD — do not state a final Erlotinib pose ranking until edge is resolved.
- Archive / checksum status: No Gaussian calculation, log, checkpoint, accepted geometry, or archive-manifest record was changed. This reconciliation changes only committee-facing presentation and the audit trail.
- What remains: Provide or upload the full accepted Gaussian .log files if the chair requests raw-output inspection beyond the concise evidence package; continue the corrected edge lineage on Magnolia under a new run ID; proceed with BSSE/binding and M06-2X validation only after the required adsorption-basin set is scientifically resolved.
- Next action: Send the corrected committee response with the revised one-page calculation-evidence summary and SEP-001, while preserving the prior remote-work arrangement issue for explicit discussion with the chair and Dr. Kwembe.

### Entry 068 — 2026-11-10 — Corrected Erlotinib Edge-002 Magnolia retry preparation and resource preflight
- Scientific/build objective: Prepare a fresh Magnolia retry lineage for the unresolved corrected C1 COOH-GQD–Erlotinib edge adsorption hypothesis without changing the molecular model, starting geometry, electronic-structure method, charge, multiplicity, or Gaussian directives.
- Starting state: B3LYP-COOH-GQD-ERLOTINIB-EDGE-001 remains RETAINED_INFRASTRUCTURE_FAILURE from Maple and supports no scientific conclusion about the edge adsorption hypothesis. Magnolia Gaussian 16 C.02 is validated and released for production. Repository HEAD and origin/main were synchronized at 28852f989659ce1ff24d5c14dc997371fade81f3 before retry preparation.
- New run ID/input: B3LYP-COOH-GQD-ERLOTINIB-EDGE-002; calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_erlotinib_edge_b3lyp_optfreq_v02.com.
- Input identity: Edge-001 SHA256=a1d55c8da4a18e2f3fbf92f2e9e66df92df28465ea32b9582c0ac040143c87c4. Edge-002 SHA256=9588f1a45b7ba9f279d1e8560b0ca9218d32bb4d3debdabbf257eb46e0219cdf.
- Validation performed: Independent diff confirms only the checkpoint path and run-title/version changed. The B3LYP-D3(BJ)/6-31G(d,p), SMD-water Opt+Freq route is unchanged; charge/multiplicity remains 0 1; coordinate count is 127; Edge-002 coordinates are byte-identical to Edge-001; required Gaussian terminal blank line PASS.
- Resource preflight: Magnolia defq reports no partition-level memory/time maximum. Sample nodes provide approximately 464090 MB RAM and 48 CPUs. The validated Magnolia Erlotinib control completed with 16 CPUs, Gaussian %mem=32GB, and a 64 GB Slurm allocation. Edge-002 therefore retains %nprocshared=16, %mem=32GB, and the validated 64 GB scheduler envelope.
- Scientific control: This is an infrastructure retry, not a new adsorption hypothesis. EDGE-001 remains immutable failure evidence. EDGE-002 will receive an independent execution/QC, frequency, structural, provenance, archive, and scientific-disposition assessment.
- Decision / advancement gate: PASS — Edge-002 input identity/geometry audit. PASS — Magnolia resource preflight. HOLD — no submission until this input and journal record are committed, pushed to origin/main, and remote identity is verified.
- Next action: Commit and remotely close the Edge-002 pre-submission checkpoint, then submit B3LYP-COOH-GQD-ERLOTINIB-EDGE-002 through scripts/run_gaussian_magnolia.slurm.

### Entry 069 — 2026-11-10 — Erlotinib Edge-002 Magnolia scratch-filesystem failure and root-cause closure
- Scientific/build objective: Execute the corrected C1 COOH-GQD–Erlotinib edge adsorption hypothesis on Magnolia using the validated Gaussian 16 C.02 production environment.
- Run ID / job ID: B3LYP-COOH-GQD-ERLOTINIB-EDGE-002; Slurm job 340779; execution host node019.
- Input control: Edge-002 input SHA256=9588f1a45b7ba9f279d1e8560b0ca9218d32bb4d3debdabbf257eb46e0219cdf. The committed input retained the corrected 127-atom Edge-001 geometry, charge/multiplicity 0 1, B3LYP-D3(BJ)/6-31G(d,p), SMD water, Opt+Freq, Int=UltraFine, and NoSymm.
- Execution result: FAILED. Gaussian terminated during the initial SCF with "Erroneous write" and "g_write: No space left on device", followed by segmentation termination.
- Resource evidence: Slurm allocated 16 CPUs and 64 GB; Gaussian requested %mem=32GB. MaxRSS was approximately 3.2 GB. The failure therefore does not support a RAM-allocation diagnosis.
- Scratch provenance: GAUSS_SCRDIR was /tmp/r2751.340779.
- Root-cause validation: An independent Slurm compute-node probe on Magnolia node054 established that /tmp is a dedicated 2.0 GB XFS filesystem that was 100% utilized with approximately 700 KB free and 99% inode utilization. The same compute node exposed /local as a separate approximately 3.5 TB XFS filesystem with approximately 3.4 TB available and sticky world-writable permissions suitable for isolated per-job scratch directories. /scratch and /localscratch were not mounted.
- Infrastructure interpretation: The installed Magnolia Gaussian example still references /tmp and the historical PBS_JOBID variable. The live Magnolia Slurm compute-node filesystem probe therefore provides the authoritative basis for the current wrapper correction.
- QC result: ABNORMAL termination; optimization NOT_COMPLETED; frequency result, final SCF energy, ZPE, and Gibbs energy unavailable.
- Scientific disposition: RETAINED_INFRASTRUCTURE_FAILURE. No scientific conclusion is drawn about the corrected edge adsorption hypothesis.
- Correction: scripts/run_gaussian_magnolia.slurm was hardened to place Gaussian temporary files under /local/${USER}.${SLURM_JOB_ID}, verify that /local exists and is writable, refuse scratch-directory reuse, and clean the isolated job directory on exit. No molecular structure, scientific method, charge, multiplicity, Gaussian memory directive, or CPU allocation was changed.
- Decision / advancement gate: PASS — Edge-002 infrastructure root cause established. PASS — Magnolia scratch correction implemented. HOLD — no Edge-003 submission until this failure record and infrastructure correction are committed, pushed to origin/main, and remotely verified.
- Archive / evidence status: Edge-002 Gaussian log and checkpoint remain preserved in the scientific archive. Provenance and QC summary are retained in the repository. The failed execution remains immutable evidence.
- Next action: Remotely close the Edge-002 infrastructure correction, then prepare B3LYP-COOH-GQD-ERLOTINIB-EDGE-003 as a fresh immutable retry with scientific coordinates and method unchanged.

### Entry 070 — 2026-11-11 — Magnolia /local scratch validation and Edge-003 preparation release
- Scientific/build objective: Validate the corrected Magnolia Gaussian scratch target under a real Slurm batch job before releasing the next corrected Erlotinib edge retry.
- Infrastructure validation job: Slurm job 343024 (`gqd_local_probe`) on node054.
- Validation result: PASS. The batch probe confirmed that `/local` exists on the compute node as a separate XFS filesystem (~3.5 TB total, ~3.4 TB available), supports user-isolated directory creation, permits write/readback of a 64 MB test file, and allows successful cleanup.
- Interpretation: The prior Edge-002 failure was correctly attributed to exhaustion of node-local `/tmp`, while `/local` is suitable for Magnolia Gaussian scratch.
- Repository control state: `HEAD` and `origin/main` were already synchronized at commit `0ee60e9c631a475ba254a46ff9156bab81021261`, and unrelated legacy construction artifacts were preserved in `stash@{0}` before release of the next retry.
- Edge-003 preparation: `cooh_gqd_c1_erlotinib_edge_b3lyp_optfreq_v03.com` was created as a fresh immutable retry derived from Edge-002.
- Identity control: Only the checkpoint filename and run/title identity were changed (`EDGE-002`/`v02` → `EDGE-003`/`v03`). The 127-atom coordinate block, charge/multiplicity, route section, scientific method, and computational resource directives were preserved.
- Advancement gate: PASS — Magnolia `/local` scratch validated. PASS — Edge-003 input prepared and identity-controlled. Next action: commit/push the released Edge-003 input, verify remote closure, and submit `B3LYP-COOH-GQD-ERLOTINIB-EDGE-003` on Magnolia.

### Entry 071 — 2026-11-13 — Erlotinib Edge-003 scientific acceptance and adsorption-basin resolution
- Scientific/build objective: Resolve the corrected C1 COOH-GQD–Erlotinib edge adsorption hypothesis after the Edge-001 Maple infrastructure failure and Edge-002 Magnolia `/tmp` scratch-filesystem failure.
- Run ID / job ID: B3LYP-COOH-GQD-ERLOTINIB-EDGE-003; Slurm job 343829; node011; Gaussian 16 C.02 (`g16-c02-avx2`).
- Reproducibility state: Runtime Git commit ef82f0cb2636e341602bce3325fe5b6e474d18fe; runtime worktree clean; input SHA256=4bf626102c4da7fd0f584f0145cf62f78612d23b48414aff6bf0a79a6daead55.
- Infrastructure result: PASS. Gaussian used `/local/r2751.343829`; Slurm allocated 16 CPUs and 64 GB; batch MaxRSS=28923920K. The corrected `/local` scratch architecture remained stable through the complete Opt+Freq calculation.
- Gaussian/QC result: PASS. Normal termination; optimization completed; stationary point found; 375 vibrational modes; 0 imaginary frequencies; lowest frequency=4.8585 cm^-1.
- Final energies: SCF=-3575.25578701 Ha; ZPE=0.969539 Ha; Gibbs free energy=-3574.387683 Ha.
- Independent structural validation: PASS using cclib 1.8.1 in `$HOME/.venvs/gqd-tools`. Final geometry retained 127 atoms and C77H41N3O6 total composition; GQD=C55H18O2; Erlotinib=C22H23N3O4; atom order preserved; GQD and Erlotinib intrafragment connectivity preserved; no unintended interfragment covalent bond detected. Minimum interfragment distance=1.5689 Å between H75 and N81.
- Scientific disposition: ACCEPTED_ADSORPTION_MINIMUM.
- Failure-lineage interpretation: Edge-001 and Edge-002 remain immutable `RETAINED_INFRASTRUCTURE_FAILURE` evidence and are not rerun or overwritten. Edge-003 is the authoritative scientific edge minimum.
- Current pose comparison: At this common B3LYP-D3(BJ)/6-31G(d,p), SMD-water level, slipped is lower than flat by approximately 1.532 kcal/mol electronically and 1.387 kcal/mol in Gibbs free energy. Edge is higher than slipped by approximately 32.324 kcal/mol electronically and 25.485 kcal/mol in Gibbs free energy. These are relative equal-composition total-system energies, not final BSSE-corrected adsorption/binding energies.
- Archive/evidence closure: run ledger=27 runs; archive manifest=75 physical files with checksum verification PASS; Edge-003 provenance/QC summary and scientific evidence-register records added.
- Decision / advancement gate: PASS — corrected Erlotinib flat, slipped, and edge adsorption basins are all resolved as accepted minima. RELEASE — proceed to controlled pose comparison and energetic validation (binding-energy/BSSE, M06-2X, and planned descriptors) before advancing to Gefitinib.

### Entry 072 — 2026-11-13 — Erlotinib pose-comparison lock and Counterpoise/BSSE pre-submission release
- Scientific/build objective: Advance the fully resolved Erlotinib flat/slipped/edge adsorption-minimum set into controlled electronic binding-energy and BSSE validation.
- Accepted source minima: B3LYP-COOH-GQD-ERLOTINIB-FLAT-001; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-001; B3LYP-COOH-GQD-ERLOTINIB-EDGE-003.
- Reproducible pose comparison: Slipped is the current electronic/Gibbs reference minimum. Flat is +1.532 kcal/mol electronic and +1.387 kcal/mol Gibbs relative to Slipped. Edge is +32.324 kcal/mol electronic and +25.485 kcal/mol Gibbs relative to Slipped.
- PRE_BSSE raw electronic binding energies relative to the accepted optimized isolated C1 GQD and Erlotinib baselines: Slipped=-45.712 kcal/mol; Flat=-44.180 kcal/mol; Edge=-13.388 kcal/mol. These values are not promoted as final binding energies before BSSE correction.
- Counterpoise protocol: single-point B3LYP-D3(BJ)/6-31G(d,p), SMD water, `Counterpoise=2`, `Int=UltraFine`, `NoSymm`, 16 Gaussian shared cores, `%mem=32GB`, Magnolia 64-GB scheduler envelope.
- Fragment control: fragment 1=75-atom C55H18O2 GQD; fragment 2=52-atom C22H23N3O4 Erlotinib; total and fragment charge/multiplicity line=`0 1 0 1 0 1`.
- Geometry control: each Counterpoise input was generated from the final accepted optimized geometry of its corresponding B3LYP adsorption minimum; GQD atoms remain first and Erlotinib atoms second.
- New run IDs: B3LYP-COOH-GQD-ERLOTINIB-FLAT-BSSE-001; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-BSSE-001; B3LYP-COOH-GQD-ERLOTINIB-EDGE-BSSE-001.
- Input SHA256: Flat=3c324f4cbc9cd57a80bebc2dd40abbb3bcd8b038e1842167e419312d33be068c; Slipped=b5751d06c7c5ab91e0a62e9a6ac1354a7abbc648816289521b1b7198381e7fd9; Edge=e3f39928897119b64e7844fbc6bd00adb74f8a626d5ec60fbad8daa189171ba4.
- Tooling: `scripts/analyze_erlotinib_pose_energies.py` creates the deterministic pose-comparison table; `scripts/build_counterpoise_input.py` creates fragment-controlled CP inputs from accepted Gaussian geometries; `scripts/verify_gaussian.sh` was hardened to preserve the full-complex SCF and capture Counterpoise corrected/BSSE energies.
- Binding-energy interpretation rule: Gaussian frozen-geometry Counterpoise interaction/complexation energy is kept distinct from full binding relative to optimized isolated monomers. The project BSSE-corrected binding quantity is computed as raw electronic binding plus the Gaussian BSSE correction, with deformation/interaction terms separately labeled where resolved.
- Archive control: BSSE output/checkpoint filename mappings added to `scripts/build_archive_manifest.sh` before execution.
- Decision / advancement gate: PASS — pose comparison. PASS — three BSSE input identity/composition/method preflights. HOLD — no submission until this pre-submission state is committed, pushed to `origin/main`, and remotely verified.

### Entry 073 — 2026-11-13 — Erlotinib BSSE-001 method-compatibility failure and corrected Counterpoise protocol
- Scientific/build objective: Execute Boys-Bernardi Counterpoise calculations for the accepted Erlotinib Flat, Slipped, and Edge adsorption minima.
- Failed run IDs / jobs: B3LYP-COOH-GQD-ERLOTINIB-FLAT-BSSE-001 / Slurm 346509; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-BSSE-001 / Slurm 346510; B3LYP-COOH-GQD-ERLOTINIB-EDGE-BSSE-001 / Slurm 346511.
- Execution result: all three jobs failed during Gaussian route processing within 3-4 seconds, before SCF execution.
- Diagnostic: Gaussian 16 C.02 reported `No SCRF with counterpoise/fragments.` for every job.
- Resource interpretation: MaxRSS was only approximately 4.8-5.3 MB and execution never reached the electronic-structure calculation. The failures are not attributable to Magnolia memory, CPU, scratch, molecular geometry, convergence, or accepted adsorption-minimum validity.
- Scientific disposition: all three BSSE-001 runs are `RETAINED_INPUT_FORMAT_FAILURE`. They support no scientific conclusion about Flat, Slipped, Edge, binding strength, or BSSE.
- Method correction: Gaussian's automated `Counterpoise=2` facility will be run without SCRF at B3LYP-D3(BJ)/6-31G(d,p), using the frozen accepted SMD-water optimized complex geometries.
- Scientific interpretation rule: the primary adsorption energies remain the SMD-water B3LYP energies. Gas-phase Counterpoise is used only to estimate the basis-set superposition correction. The corrected electronic binding estimate is reported as `E_bind,SMD+BSSE = E_bind,raw,SMD + BSSE_gas`, using Gaussian's positive reported BSSE magnitude.
- Reporting constraint: this result must be labeled as an SMD binding energy with a gas-phase BSSE correction, not as a fully solvent-phase Counterpoise calculation.
- Retry control: fresh immutable run IDs will be B3LYP-COOH-GQD-ERLOTINIB-FLAT-BSSE-002, B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-BSSE-002, and B3LYP-COOH-GQD-ERLOTINIB-EDGE-BSSE-002. BSSE-001 artifacts remain preserved.
- Advancement gate: PASS — root cause established. PASS — corrected protocol defined. HOLD — BSSE-002 submission requires new-input identity validation and Git pre-submission closure.

### Entry 074 — 2026-11-15 — Erlotinib BSSE-002 energetic validation acceptance
- Scientific objective: Complete controlled basis-set-superposition-error validation for the accepted Erlotinib Flat, Slipped, and Edge adsorption minima.
- Successful runs: B3LYP-COOH-GQD-ERLOTINIB-FLAT-BSSE-002 / Slurm 352916; B3LYP-COOH-GQD-ERLOTINIB-SLIPPED-BSSE-002 / Slurm 352917; B3LYP-COOH-GQD-ERLOTINIB-EDGE-BSSE-002 / Slurm 352918.
- Execution result: PASS for all three. Gaussian 16 C.02 normal termination; single-point Counterpoise calculations; optimization and frequency gates not applicable.
- Method: gas-phase B3LYP-D3(BJ)/6-31G(d,p), Counterpoise=2, on the frozen accepted B3LYP-D3(BJ)/6-31G(d,p), SMD-water optimized geometries. Gas-phase CP is used only as a BSSE estimate because automated Gaussian Counterpoise cannot be combined with SCRF.
- Flat: BSSE=0.017571042223 Ha=11.026 kcal/mol; raw SMD binding=-44.180 kcal/mol; SMD+gas-BSSE=-33.154 kcal/mol; Gaussian gas CP corrected interaction=-34.63 kcal/mol.
- Slipped: BSSE=0.018441748922 Ha=11.572 kcal/mol; raw SMD binding=-45.712 kcal/mol; SMD+gas-BSSE=-34.140 kcal/mol; Gaussian gas CP corrected interaction=-34.71 kcal/mol.
- Edge: BSSE=0.005285059110 Ha=3.316 kcal/mol; raw SMD binding=-13.388 kcal/mol; SMD+gas-BSSE=-10.072 kcal/mol; Gaussian gas CP corrected interaction=-17.97 kcal/mol.
- Scientific interpretation: BSSE correction preserves Slipped as the nominal lowest SMD-based corrected estimate but reduces the Slipped-versus-Flat difference to 0.986 kcal/mol. The gas-phase corrected CP interaction values differ by only 0.08 kcal/mol. Flat and Slipped are therefore treated as a near-degenerate low-energy adsorption pair pending M06-2X validation. Edge remains energetically distinct and substantially less favorable.
- Scientific disposition: all three BSSE-002 runs = ACCEPTED_ENERGETIC_VALIDATION.
- Reproducibility: deterministic comparison table stored at calculations/phase1_dft/b3lyp/results/erlotinib_bsse_comparison.tsv; QC parser updated for Gaussian 16 C.02 Counterpoise wording and interaction-energy fields.
- Evidence-control state: run ledger=33 runs; archive manifest=87 physical files; archive checksum verification PASS.
- Advancement gate: PASS — Erlotinib BSSE energetic-validation gate closed. RELEASE — proceed to M06-2X/6-311+G(d,p), SMD-water validation using the accepted B3LYP geometries.

### Entry 075 — 2026-11-15 — Erlotinib five-system M06-2X validation release
- Scientific objective: Begin higher-level energetic validation of the accepted Erlotinib adsorption system after closure of the B3LYP pose and BSSE gates.
- Validation method: single-point M06-2X/6-311+G(d,p), SMD water, `Int=UltraFine`, `NoSymm`; no empirical GD3BJ correction is added.
- Geometry rule: all five calculations use frozen accepted B3LYP optimized geometries. No M06-2X geometry optimization or frequency calculation is performed at this validation stage.
- Systems / run IDs: C1 carrier=`M062X-COOH-GQD-C1-001`; isolated Erlotinib=`M062X-ERLOTINIB-001`; Flat=`M062X-COOH-GQD-ERLOTINIB-FLAT-001`; Slipped=`M062X-COOH-GQD-ERLOTINIB-SLIPPED-001`; Edge=`M062X-COOH-GQD-ERLOTINIB-EDGE-001`.
- Scientific purpose of the five-system set: the isolated carrier and drug provide method-matched M06-2X monomer energies so that M06-2X binding energies can be calculated for all three accepted complex geometries rather than relying only on total-complex energy ranking.
- Input preflight: atom count, molecular composition, neutral-singlet state, source-geometry coordinate identity, route controls, and prohibited-keyword checks PASS for all five inputs.
- Input SHA256: C1=97d2f79224ffa5910404cbf95d4fe375d1f8c541a9bf9c8e9f89314345514132; Erlotinib=8154fd0e4b1d92519416d5740a5947a8e38800af32cfb28146c0cae5c34f2ba0; Flat=a956a3f53482df0171650b22571cd02b44cc74724187299ee21e37c518360df2; Slipped=c076cf36a266e9d46d8f3ab681846d415e4775cd29b124361b5796f4940f9706; Edge=5a6e583a848a167d8007c932eb485cc565676fc8234b2605f0ebdfbcebd50088.
- Current hypothesis to test: B3LYP+BSSE supports Flat and Slipped as a near-degenerate low-energy pair with Slipped nominally favored, while Edge remains clearly less favorable. M06-2X is an independent higher-level energetic validation of that conclusion.
- Advancement gate: PASS — five-system M06-2X input set prepared and independently validated. HOLD — no execution until the inputs, builder, archive mappings, and Entry 075 are committed, pushed, and remotely verified.

### Entry 076 — 2026-11-16 — Erlotinib M06-2X energetic validation acceptance
- Scientific objective: Complete independent higher-level energetic validation of the accepted Erlotinib adsorption system after B3LYP optimization and BSSE closure.
- Validation level: M06-2X/6-311+G(d,p), SMD water, `Int=UltraFine`, `NoSymm`, no GD3BJ; single-point calculations on frozen accepted B3LYP geometries.
- Successful jobs: C1=353011; isolated Erlotinib=353012; Flat=353013; Slipped=353014; Edge=353015. All completed with Slurm exit code 0:0 and Gaussian normal termination.
- M06-2X electronic energies: C1=-2257.21308993 Ha; Erlotinib=-1317.09055446 Ha; Flat=-3574.36106094 Ha; Slipped=-3574.36272538 Ha; Edge=-3574.31692708 Ha.
- Method-matched electronic binding energies calculated as `E_complex - (E_C1 + E_Erlotinib)`: Flat=-36.029 kcal/mol; Slipped=-37.074 kcal/mol; Edge=-8.335 kcal/mol.
- Relative validation ordering: Slipped=0.000 kcal/mol; Flat=+1.044 kcal/mol; Edge=+28.739 kcal/mol relative to Slipped.
- Cross-method interpretation: B3LYP+gas-BSSE produced a Slipped-versus-Flat separation of 0.986 kcal/mol; M06-2X produces 1.044 kcal/mol. The independent methods therefore converge on the same interpretation: Flat and Slipped form a near-degenerate low-energy adsorption pair with Slipped nominally favored, while Edge is energetically distinct and substantially less favorable.
- Scientific limitation: these are electronic single-point binding energies evaluated on accepted B3LYP geometries; they are not M06-2X thermal/Gibbs free energies and are not M06-2X BSSE-corrected values.
- Scientific disposition: all five M06-2X runs = `ACCEPTED_ENERGETIC_VALIDATION`.
- Reproducibility: deterministic validation table stored at `calculations/phase1_dft/m062x/results/erlotinib_m062x_validation.tsv`.
- Legacy control: historical `cooh_gqd_m062x_sp_v01.com` remains preserved but is quarantined from reuse because it references the superseded historical GQD checkpoint; the explicit-coordinate five-system validation is authoritative.
- Evidence-control state: run ledger=38 runs; archive manifest=97 physical files; checksum verification PASS.
- Advancement gate: PASS — Erlotinib higher-level energetic validation closed. RELEASE — proceed to the controlled electronic/noncovalent interaction descriptor package before final Erlotinib Phase I promotion and advancement to Gefitinib.

### Entry 077 — 2026-11-16 — Erlotinib descriptor analysis Gate 1
- Objective: Determine which Erlotinib electronic/noncovalent descriptors can be obtained from accepted evidence without unnecessary new quantum calculations.
- Gate result: PASS — no new Gaussian SCF calculation is required for the core descriptor package.
- Geometry source: accepted B3LYP Flat, Slipped, and Edge minima.
- Electronic-density source: accepted five-system M06-2X/6-311+G(d,p), SMD-water checkpoints.
- Tool audit: cclib 1.8.1 PASS; Gaussian `formchk` FOUND; Gaussian `cubegen` FOUND; Multiwfn NOT FOUND; Critic2 NOT FOUND.
- Wavefunction preparation: all five accepted M06-2X checkpoints converted successfully to formatted checkpoints using `formchk`.
- Frontier gaps (eV): C1=4.1293; Erlotinib=6.2646; Flat=4.1168; Slipped=4.1261; Edge=4.1685.
- Preliminary Mulliken fragment charges (e): Flat GQD=-0.6487 / drug=+0.6487; Slipped GQD=-0.6351 / drug=+0.6351; Edge GQD=+0.0063 / drug=-0.0063. Mulliken values are retained as provisional evidence only and require Hirshfeld/Hirshfeld-I confirmation before scientific promotion.
- Contact geometry: Flat heavy-min=3.2568 A, plane angle=8.733 deg, 129 heavy contacts <=4 A; Slipped=3.2757 A, 7.974 deg, 134 contacts; Edge=2.6104 A, 32.175 deg, 8 contacts.
- Edge special contact: H75-N81=1.5689 A and O74-N81=2.6104 A; no hydrogen-bond claim is made pending donor-parent and angular validation.
- Core descriptor plan: contact geometry, HOMO/LUMO energies and surfaces, Hirshfeld/Hirshfeld-I fragment charge, NCI/RDG, followed by targeted QTAIM if warranted.
- Deferred at this gate: Fukui, TDDFT/UV-Vis, difference-density fragment calculations, ELF, and DOS.
- Archive state after formatted-checkpoint addition: 102 physical files; checksum verification required before Git closure.
- Advancement gate: RELEASE post-processing tool validation; HOLD final descriptor interpretation until Hirshfeld/NCI workflow is validated.


### Entry 078 — 2026-11-18 — Erlotinib real-space charge-partition validation closure
- Scientific objective: Validate whether the preliminary Mulliken fragment-charge pattern survives a more robust real-space population analysis and determine whether net charge redistribution explains the accepted Flat/Slipped/Edge adsorption ordering.
- Source wavefunctions: accepted M06-2X/6-311+G(d,p), SMD-water single-point wavefunctions on the frozen accepted B3LYP geometries for Flat, Slipped, and Edge.
- Critic2 workflow validation: Flat smoke analysis `CRITIC2-ERLOTINIB-FLAT-HIRSHFELD-SMOKE-004`, Slurm job 354283, completed successfully with exit code 0:0, empty stderr, 0 warnings, 0 comments, and Hirshfeld-I convergence in 45 iterations.
- Production analyses: `CRITIC2-ERLOTINIB-SLIPPED-HIRSHFELD-001` / Slurm 355114 and `CRITIC2-ERLOTINIB-EDGE-HIRSHFELD-001` / Slurm 355115; both completed with exit code 0:0. Hirshfeld-I converged in 45 iterations for all three poses.
- Numerical charge-partition results (GQD / Erlotinib, e): Flat Hirshfeld=+0.047092/-0.047107 and Hirshfeld-I=+0.020731/-0.020746; Slipped Hirshfeld=+0.054966/-0.054821 and Hirshfeld-I=+0.031690/-0.031545; Edge Hirshfeld=-0.221890/+0.222348 and Hirshfeld-I=-0.170826/+0.171283.
- Direction convention: positive GQD fragment charge means electron depletion from GQD. Flat and Slipped therefore show only small apparent GQD-to-Erlotinib redistribution, while Edge shows substantially larger apparent Erlotinib-to-GQD redistribution.
- Electron-count QC: Flat=572.00001505 e, Slipped=571.99985485 e, Edge=571.99954237 e, consistent with the neutral 572-electron complex within the controlled integration tolerance.
- Parser correction: the first Hirshfeld-I parser revision incorrectly read the nuclear-charge Z column as N_HI and therefore produced false zero fragment charges. Raw Critic2 output showed nonzero N_HI/q_HI values. The parser was corrected at commit 161bd95068961287d722bed698ae5919c04c6820 to use table-specific column mappings and to verify q_HI=Z-N_HI atom by atom. No Critic2 calculation was rerun because the underlying outputs were valid.
- Mulliken supersession: Gate-1 Mulliken fragment charges are retained as preliminary evidence but are not accepted for charge-transfer interpretation. Their large Flat/Slipped drug-to-GQD pattern is contradicted by both Hirshfeld and Hirshfeld-I and is treated as population-scheme-sensitive artifact for this question.
- Mechanistic interpretation: Net charge transfer is not the origin of the Flat/Slipped energetic preference. The low-energy surface-parallel poses combine broad contact networks with only small net charge redistribution. Edge shows stronger localized polar/electronic redistribution yet remains much less favorable energetically, supporting the working interpretation that distributed pi/dispersion contact dominates overall Flat/Slipped stabilization.
- Edge polar-contact context: accepted geometry gives O74-H75=1.0440 A, H75...N81=1.5689 A, O74...N81=2.6104 A, and O74-H75...N81=174.869 degrees, geometrically consistent with a strong O-H...N hydrogen-bond candidate. Electron-density characterization remains reserved for NCI/RDG and targeted QTAIM.
- Scientific disposition: ACCEPTED_DESCRIPTOR_VALIDATION for Hirshfeld/Hirshfeld-I fragment charge. Preliminary Mulliken charge-transfer interpretation is superseded.
- Advancement gate: PASS — real-space charge-partition sub-gate closed. RELEASE — proceed to controlled interfragment NCI/RDG using the accepted M06-2X wavefunctions. HOLD targeted QTAIM until the NCI workflow is validated.
- Quantum-run count: unchanged at 38; all work in this entry is post-processing of accepted wavefunctions.


### Entry 079 — 2026-11-19 — Erlotinib Flat NCI/RDG pilot validation and production release
- Scientific objective: Validate a fragment-restricted Critic2 NCI/RDG workflow on the accepted Flat Erlotinib adsorption wavefunction before applying the identical settings to Slipped and Edge.
- Source wavefunction: `M062X-COOH-GQD-ERLOTINIB-FLAT-001`, M06-2X/6-311+G(d,p), SMD-water single-point density on the frozen accepted B3LYP Flat geometry.
- Pilot analysis: `CRITIC2-ERLOTINIB-FLAT-NCI-PILOT-001`; Slurm job 355537; node011.
- Execution result: PASS. Slurm state COMPLETED, exit code 0:0, elapsed 00:03:40; Critic2 return code 0; stderr empty; Critic2 ended successfully with 0 warnings and 0 comments.
- Fragment control: GQD atoms 1-75, formula C55H18O2; Erlotinib atoms 76-127, formula C22H23N3O4. Critic2 recognized two fragments and restricted NCIPLOT to their intermolecular region.
- Locked pilot parameters: CUTOFFS 0.2 2.0; CUTPLOT 0.05 0.5; RTHRES 2.0 A; RHOPARAM 0.95; RHOPARAM2 0.75; INCREMENTS 0.10 0.10 0.10 A; NOCHK.
- Grid result: 206 x 181 x 101 nodes; 0.188973 bohr (~0.10 A) step; box lengths 20.6 x 18.1 x 10.1 A.
- Quantitative NCI QC: 119493 .dat rows; sign(lambda2)rho range -0.028380452 to +0.02309261; RDG range 0.012962228 to 1.9999521; 10831 points with RDG <= 0.5, of which 3280 have negative sign(lambda2)rho and 7551 positive. These point counts are spatial samples and are not interpreted as interaction energies.
- Low-RDG signed-density percentiles: p05=-0.00646955425; median=+0.0041574583; p95=+0.00588946825.
- Artifact QC: density, RDG, promolecular-density cubes each contain 127 atoms and identical 206 x 181 x 101 grids. Five expected NCI artifacts are present after recovery of the initially uncollected promolecular-density cube.
- Artifact SHA256: dat=2752a732c7048a7081575b49b86d540986f5711a441f8a9a2b2b19d8dca955a3; dens=fb16fedf9bdcb6f5e20a7d886397c6faed637fea713ddc670db10c574af6678b; grad=c757906430ef6145ecf05885880509bd39c837c4d14904b62c128d164adad045; pdens=6103ccc83307f35a788087cd82093b51ff74a3f6aabe9fafb1f446eda6c3428c; vmd=98a287b37df4aa4a88041bafcdf3a80bf40f3744699074fcae2ccf475dd735ff.
- Workflow hardening: the production NCI wrapper now requires, moves, and hashes the promolecular-density cube in addition to the .dat, density cube, RDG cube, and VMD script. Quantitative NCI QC is performed by `scripts/analyze_critic2_nci.py`.
- Scientific interpretation at pilot stage: the validated Flat interfragment NCI dataset contains both attractive and repulsive/steric signed-density regimes. The presence of negative low-RDG points establishes an attractive intermolecular domain, but grid-point counts are not treated as interaction energies. Comparative interpretation is deferred until Slipped and Edge are analyzed under identical settings.
- Advancement gate: PASS — Flat NCI/RDG pilot validated and parameter set locked. RELEASE — Slipped and Edge production NCI/RDG analyses under identical settings. HOLD final three-pose NCI interpretation and targeted QTAIM until comparative QC is complete.
- Quantum-run count: unchanged at 38; NCI/RDG is post-processing of accepted M06-2X wavefunctions.


### Entry 080 — 2026-11-19 — Erlotinib three-pose NCI/RDG comparison closure
- Scientific objective: Compare Flat, Slipped, and Edge intermolecular NCI/RDG domains under the identical fragment-restricted Critic2 protocol validated in the Flat pilot.
- Source wavefunctions: accepted M06-2X/6-311+G(d,p), SMD-water single-point densities on frozen accepted B3LYP geometries.
- Analyses / jobs: Flat pilot `CRITIC2-ERLOTINIB-FLAT-NCI-PILOT-001` / Slurm 355537; Slipped `CRITIC2-ERLOTINIB-SLIPPED-NCI-001` / Slurm 355543; Edge `CRITIC2-ERLOTINIB-EDGE-NCI-001` / Slurm 355544.
- Execution result: PASS for all three. Slipped and Edge completed with exit code 0:0; quantitative NCI QC PASS. Locked Flat-pilot settings were used unchanged: CUTOFFS 0.2 2.0; CUTPLOT 0.05 0.5; RTHRES 2.0 A; RHOPARAM 0.95; RHOPARAM2 0.75; INCREMENTS 0.10 A; explicit GQD/Erlotinib fragments; NOCHK.
- Flat QC: 119493 NCI rows; 10831 low-RDG points (RDG <= 0.5); sign(lambda2)rho range -0.028380452 to +0.023092610; grid 206 x 181 x 101 = 3765886 points.
- Slipped QC: 121321 NCI rows; 11397 low-RDG points; sign(lambda2)rho range -0.028928209 to +0.029757990; grid 224 x 179 x 103 = 4129888 points.
- Edge QC: 11599 NCI rows; 200 low-RDG points; sign(lambda2)rho range -0.198028400 to +0.052231277; grid 297 x 170 x 162 = 8179380 points.
- Grid-normalized low-RDG extent: Flat=0.00287608 of all grid points (0.2876%); Slipped=0.00275964 (0.2760%); Edge=0.00002445 (0.002445%). Flat and Slipped therefore exhibit about 118x and 113x, respectively, the normalized low-RDG spatial extent of Edge.
- NCI-row-normalized low-RDG fraction: Flat=9.064%; Slipped=9.394%; Edge=1.724%.
- Attractive-domain intensity: Edge reaches sign(lambda2)rho=-0.1980, approximately seven times more negative in magnitude than the Flat/Slipped minima near -0.029. The Edge low-RDG median is negative (-0.00654), whereas Flat and Slipped medians are weakly positive (~+0.0042).
- Interpretive constraint: NCI/RDG point counts and grid fractions are spatial descriptors, not interaction energies. They are used only to compare the extent and character of interaction domains generated under identical thresholds and grid spacing.
- Scientific interpretation: Flat and Slipped form the same broad distributed surface-interaction regime, consistent with their near-parallel geometry, large contact counts, and near-degenerate strong adsorption energies. Edge instead exhibits a highly localized but much stronger attractive/polar density feature, consistent with the geometrically identified O74-H75...N81 hydrogen-bond candidate, while lacking the broad interaction domain present in Flat/Slipped.
- Cross-descriptor synthesis: corrected B3LYP+BSSE and M06-2X energetics favor Flat/Slipped strongly over Edge; contact geometry shows 129/134 versus 8 heavy-atom contacts <=4 A; Hirshfeld/Hirshfeld-I shows minimal net redistribution for Flat/Slipped but stronger localized redistribution for Edge; NCI/RDG now independently supports broad distributed interactions for Flat/Slipped versus localized strong polarity in Edge.
- Mechanistic conclusion: the accepted evidence supports distributed pi/dispersion-dominated surface contact as the principal source of Flat/Slipped stabilization. The localized Edge O-H...N interaction is strong enough to produce a pronounced attractive NCI signature but cannot compensate energetically for the loss of broad GQD-drug surface contact.
- Scientific disposition: ACCEPTED_DESCRIPTOR_VALIDATION.
- Advancement gate: PASS — three-pose NCI/RDG comparison closed. RELEASE — targeted QTAIM of the Edge O74-H75...N81 region and frontier-orbital spatial localization. HOLD final Erlotinib descriptor-package closure until those remaining core descriptors are complete.
- Quantum-run count: unchanged at 38; all NCI/RDG analyses are post-processing of accepted wavefunctions.


### Entry 081 — 2026-11-19 — Targeted Edge QTAIM pilot release
- Scientific objective: Test whether the geometrically strong Edge O74-H75...N81 hydrogen-bond candidate is accompanied by an H75...N81 bond critical point in the accepted M06-2X electron density.
- Scientific context: NCI/RDG shows Edge has a highly localized attractive density feature (minimum sign(lambda2)rho=-0.1980) but a much smaller intermolecular interaction domain than Flat/Slipped.
- Source wavefunction: `M062X-COOH-GQD-ERLOTINIB-EDGE-001`, accepted M06-2X/6-311+G(d,p), SMD-water single-point wavefunction on the frozen accepted B3LYP Edge minimum.
- Atom identity control: accepted ordering is retained; O74 and H75 belong to the GQD carboxylic acid group and N81 belongs to Erlotinib. Critic2 atom labels are deterministically rewritten as element+atom-ID using `ATOMLABEL %S%aid`.
- QTAIM search protocol: Critic2 AUTO restricted to bond critical points (`TYPES b`) with manual pair seeding for atom pairs <=2.0 A (`SEED PAIR DIST 2.0 NPTS 9`). This includes the accepted H75...N81 distance of 1.5689 A while avoiding an unrestricted all-space critical-point search.
- Interpretation rule: presence of an H75-N81 BCP will provide QTAIM topological support for the localized interaction and allow rho/Laplacian/ellipticity characterization. Absence of a BCP will be retained as a valid topological result and will not be interpreted as absence of the noncovalent interaction.
- Run ID released: `CRITIC2-ERLOTINIB-EDGE-QTAIM-OHN-PILOT-001`.
- Advancement gate: RELEASE targeted QTAIM pilot. HOLD final QTAIM interpretation until Critic2 execution and endpoint-specific parsing are complete.
- Quantum-run count: remains 38; this is post-processing of an accepted wavefunction.


### Entry 082 — 2026-11-19 — Targeted Edge QTAIM acceptance
- Scientific objective: Determine whether the localized Edge O74-H75...N81 interaction identified geometrically and by NCI/RDG is represented by a QTAIM bond critical point in the accepted M06-2X electron density.
- Source wavefunction: `M062X-COOH-GQD-ERLOTINIB-EDGE-001`, M06-2X/6-311+G(d,p), SMD-water single-point wavefunction on the frozen accepted B3LYP Edge geometry.
- Analysis / job: `CRITIC2-ERLOTINIB-EDGE-QTAIM-OHN-PILOT-001`; Slurm job 355737; node025.
- Execution result: PASS. Slurm completed with exit code 0:0 in 13 s; runtime Git commit 6a6f874ef7f746569e6b794bc880d0ff5c2dc3e2; worktree clean; Critic2 return code 0; stderr empty; Critic2 ended successfully with 0 warnings and 0 comments.
- Geometry context: O74-H75=1.0440 A; H75...N81=1.5689 A; O74...N81=2.6104 A; O74-H75...N81=174.869 degrees.
- QTAIM connectivity result: the validated Critic2 bond-analysis table contains CP 275 connecting H75 (atom 75) directly to N81 (atom 81). CP 275 is a `(3,-1)` bond critical point.
- Target BCP path geometry: H75-to-BCP distance=0.4610 A; N81-to-BCP distance=1.1080 A; ratio=0.4161; H75-BCP-N81 angle=179.79 degrees; bond-path lengths=0.4610 A and 1.1080 A.
- Target BCP properties: electron density rho=0.0740003548 a.u.; Laplacian del2rho=+0.0855291841 a.u.; ellipticity=0.0442019362.
- Interpretation: The H75...N81 bond critical point provides direct QTAIM topological support for the localized O-H...N interaction in the Edge pose. The positive Laplacian and rho<0.1 a.u. are consistent with closed-shell/noncovalent QTAIM character. Because local total energy density H(r) was not extracted, no stronger covalency classification is made from rho/Laplacian alone.
- Cross-descriptor synthesis: Edge is weak in total adsorption energy relative to Flat/Slipped but possesses a strong localized interaction signature across geometry, Hirshfeld/Hirshfeld-I redistribution, NCI/RDG, and now QTAIM. This localized interaction does not compensate for the loss of the broad surface-contact network that stabilizes Flat and Slipped.
- Parser lineage: initial v01-v03 endpoint interpretations are superseded parser artifacts. Raw Critic2 bond rows use the native format `ncp End-1 (idx1) End-2 (idx2) r1 r2 ratio angle p1 p2`. The corrected parser at commit 4f1ac0d3c74e4aa1f1f729227a5278ef8af01ca1 resolves this format and recovers CP 275 correctly. No Critic2 calculation was rerun.
- Scientific disposition: ACCEPTED_DESCRIPTOR_VALIDATION.
- Advancement gate: PASS — targeted Edge QTAIM gate closed. RELEASE — frontier-orbital spatial localization from the accepted M06-2X wavefunctions. HOLD final Erlotinib descriptor-package closure until HOMO/LUMO spatial localization is complete.
- Quantum-run count: unchanged at 38; QTAIM is post-processing of an accepted wavefunction.


### Entry 083 — 2026-11-19 — Frontier-orbital spatial localization pilot release
- Scientific objective: Generate spatial HOMO/LUMO surfaces from accepted M06-2X wavefunctions to determine whether the frontier orbitals of the Erlotinib adsorption complexes are localized primarily on the GQD, the drug, or shared across both fragments.
- Source hierarchy: accepted M06-2X/6-311+G(d,p), SMD-water formatted checkpoints generated from the five accepted validation calculations; no new SCF calculation is required.
- Tool selection: Gaussian `cubegen` is used directly with `MO=HOMO` and `MO=LUMO` on the formatted checkpoint. The Flat complex is used as the first pilot.
- Pilot source: `archive/wfn/cooh_gqd_c1_erlotinib_flat_m062x_smd_sp_v01.fchk`, associated with `M062X-COOH-GQD-ERLOTINIB-FLAT-001`.
- Pilot analysis ID released: `CUBEGEN-ERLOTINIB-FLAT-FMO-PILOT-001`.
- Output control: one HOMO cube and one LUMO cube written under an immutable analysis-specific result directory; source fchk SHA256 and output cube hashes captured in provenance.
- QC plan: verify 127 atoms, matching HOMO/LUMO grids/origins/vectors, nonempty orbital amplitudes, and approximate numerical integral of psi^2 over the generated grid. The integral is a cube-grid QC diagnostic, not a fragment population analysis.
- Interpretation rule: orbital localization will be assessed qualitatively from matched-isovalue surfaces. The cube voxel count above an amplitude threshold is not treated as an orbital population or charge-transfer metric.
- Advancement gate: RELEASE Flat HOMO/LUMO cube pilot. HOLD Slipped/Edge production orbital cubes until the Flat cubegen syntax, provenance, and QC pass.
- Quantum-run count: unchanged at 38; cubegen is post-processing of an accepted wavefunction.


### Entry 084 — 2026-11-24 — Flat frontier-orbital cube pilot acceptance
- Analysis: CUBEGEN-ERLOTINIB-FLAT-FMO-PILOT-001; Slurm 356034, node041; COMPLETED 0:0, elapsed 00:01:15, MaxRSS 380196K, one CPU. Generation commit d3a84b9d588006fd09050b9c531b488e331cfc91; tracked worktree clean; Gaussian 16 C.02 cubegen, both return codes zero.
- Source: accepted Flat M06-2X/6-311+G(d,p), SMD-water formatted checkpoint SHA256 985ede889dbeab659b2201bb0d30f54ae6a97512e369eec9b570ed1cb95b5ac1; 286 alpha and 286 beta electrons.
- Cube hashes: HOMO c8ff7c4a585212a3fb0874b09fc9523a75898a6969fc907c444df85da8cec50a; LUMO ef94e21aa83073888fac158c27fe096e1a177443f7d0231e4480b55c731df586; matched recorded provenance.
- Parser correction: original reader included the two-integer single-MO metadata record in the grid data, yielding 511040 instead of 511038 values. Corrected analyzer at e4ed8315ef116df8df577527db434f58ca6053f2 successfully reads the existing cubes. No cube regeneration or quantum rerun.
- Accepted QC: 127 atoms, MO indices 286/287, identical 99 x 89 x 58 grids, 511038 samples per cube, voxel volume 0.06541526587137199 bohr^3. Approximate integrated squared orbital amplitudes HOMO 1.0002213096936226, LUMO 1.0002882561718864. Both deviations from unity <0.03%. QC table reproduced from the reported Magnolia v02 TSV at calculations/phase1_dft/descriptors/orbitals/results/flat_fmo_pilot_qc_v02.tsv.
- Disposition: PASS for cube-generation and grid QC; no fragment-localization conclusion yet. RELEASE Slipped and Edge production pairs using the unchanged cubegen 0 MO=HOMO/LUMO ... 0 h settings and corrected reader with expected 127 atoms and HOMO index 286. Require provenance/hash checks and numerical normalization review for each pair before localization. Default grid extent and dimensions may differ by pose.
- HOLD final Erlotinib descriptor closure until spatial localization is evaluated with matched absolute isovalues; voxel counts alone are not fragment orbital populations. Quantum-run count unchanged at 38.


### Entry 085 — 2026-11-25 — Three-pose frontier-orbital cube QC and localization release
- Slipped job 373879 and Edge job 373880 completed 0:0 on node016, elapsed 00:01:12 and 00:01:09, MaxRSS 385200K and 385584K respectively. Both generation provenance records report commit e4ed8315ef116df8df577527db434f58ca6053f2, tracked state clean, Gaussian C.02, both cubegen return codes zero. The initial documentation merge was blocked by an untracked identical Flat QC table; the backup/local/remote table comparison passed, local original was moved to the backup directory, and fast-forward to 59eda45db151342748ceb9931c36897c6082e4f4 succeeded after both jobs completed. Legacy stash preserved. No rerun.
- Both production pairs have 127 atoms, 286 alpha and beta electrons, HOMO 286, LUMO 287, within-pose matched grid. Slipped grid 104 x 86 x 57 (509808 values each); integrals 1.0004083867784728 and 1.000169926675158. Edge grid 114 x 68 x 66 (511632 values each); integrals 0.9996414616044275 and 1.0003314714921592. All source fchk and cube SHA256 values match reported provenance. All six orbitals have absolute normalization deviation below 0.05%. Consolidated QC: calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_cube_qc_comparison.tsv (transcribed from terminal evidence).
- ACCEPTED: three-pose cube generation and QC. Different automatic voxel volumes preclude comparing unweighted threshold voxel counts as spatial extent or population.
- RELEASE: scripts/analyze_erlotinib_fmo_localization.py, a geometric real-space proxy integrating psi^2 over nearest-nucleus fragment domains (GQD atoms 1-75, drug atoms 76-127). Repeat with all atoms and heavy atoms only as a partition sensitivity check. Gaussian cube axis order and voxel determinant used; exact cube hashes checked. These are spatial fractions under a specified geometric partition, not AO populations, charge transfer, Hirshfeld or QTAIM basins. Script includes internal synthetic checks for distance partition and grid ordering; actual execution pending.
- HOLD final orbital interpretation until spatial proxy results and matched-isovalue visualizations reviewed. Quantum calculation count remains 38.


### Entry 086 — 2026-11-25 — Frontier-orbital spatial localization numerical acceptance
- Magnolia fast-forward to ee9c6d59387e420db958e9062dbc467463367730 resolved the missing script; no calculation failed. Existing six cubes were analyzed by scripts/analyze_erlotinib_fmo_localization.py (released at 49afaca061c2ad78b7d92c41d321b190964fa682). Internal synthetic checks, cube SHA256 checks, formula/atom-order split, MO indices, matched within-pose grids, normalization and spatial integration all passed. No new Slurm jobs or SCF calculations.
- Original Magnolia result: calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_localization_v01.tsv. Canonical tracked transcription of user-reported terminal rows: calculations/phase1_dft/descriptors/orbitals/results/erlotinib_fmo_localization_accepted_v01.tsv. Distinct filename avoids overwriting the original local artifact.
- All-atom GQD-domain squared-amplitude fractions (HOMO/LUMO %): Flat 98.20682473/98.26822225; Slipped 98.54958566/98.47910172; Edge 99.99939867/99.95898370. Heavy-atom partitions give the same qualitative result; maximum sensitivity 0.49029943 percentage points. Complementary fractions sum to 100%. Different automatic grid resolutions remain a limitation, not a convergence study.
- Interpretation: both frontier orbitals predominantly occupy the GQD geometric domain for all accepted orientations. Flat/Slipped have larger small drug-domain tails than Edge. These fractions are geometric integrals of squared orbital amplitude, not formal orbital populations, orbital hybridization measurements, or ground-state charge-transfer quantities. The result is compatible with larger Edge Hirshfeld redistribution because total ground-state density is not determined by the HOMO/LUMO pair alone. It does not establish an adsorption-energy mechanism, release performance or biological efficacy.
- ACCEPTED_DESCRIPTOR_VALIDATION: numerical spatial proxy (SE-ERL-012). HOLD final descriptor package closure pending matched absolute isovalue molecular rendering and review. Visual evidence register VE-007/VE-008 records data-derived SVG design drafts; actual surfaces VE-005 remain pending.
- Interpretative control for final synthesis: NCI signed-density minima are not bond energies or spatial assignments by themselves; full-box fractions depend on grid extent. Positive QTAIM Laplacian supports closed-shell character but does not alone determine interaction strength or covalency.
- Quantum calculation count unchanged at 38. Legacy construction stash remains to be reconciled before Gefitinib.


### Entry 087 — 2026-11-26 — Core scientific visualization environment acceptance
- Magnolia localization archive byte comparison PASS; local HEAD fa1d1161490e3f45d1057b6d038f520b5be8bc8a; legacy construction stash preserved.
- Separate user-space environment $HOME/.venvs/gqd-viz created with Python 3.12.3. Existing gqd-tools preserved. Binary-wheel installation completed; pip check reported no broken requirements; NumPy 2.5.5, Matplotlib 3.11.2 and scikit-image 0.26.0 imports PASS.
- Synthetic marching-cubes test: 888 vertices, 1772 faces, MARCHING_CUBES=PASS, HEADLESS_RENDERING=PASS. Matplotlib Agg PNG and pip freeze retained in $HOME/gqd-viz-check.zXZHk4/. The tracked core manifest at docs/environments/gqd-viz-core-20261126.txt is transcribed from the reported terminal output; original manifest remains on Magnolia.
- ACCEPTED_ENVIRONMENT_VALIDATION: core visualization capability only. Actual accepted-cube molecular rendering remains pending. Additional molecular structure, cheminformatics, data plotting, trajectory and VTK tools proposed; installation and functional checks not yet confirmed. Preserve core versions and avoid modifying gqd-tools. VMD, NAMD, Open Babel and docking executables require separately verified installation/build and phase-specific validation.
- Quantum calculation count unchanged at 38; no new scientific calculations.


### Entry 088 — Expanded visualization environment acceptance and real-data pilot release
- User terminal evidence: gqd-viz Python 3.12.3; ASE 3.29.0, cclib 1.8.1, RDKit 2026.9.2, pandas 3.1.1, Plotly 7.2.0, PyVista 0.49.3, VTK 9.7.2, MDAnalysis 2.11.0 installed and imported; ALL_SCIENTIFIC_IMPORTS=PASS, CORE_VERSION_PRESERVATION=PASS, pip check no broken requirements. Original freeze $HOME/gqd-viz-expanded.yMPC8X/requirements-lock.txt; tracked transcription docs/environments/gqd-viz-expanded-20261126.txt. Import/dependency acceptance only; no VTK offscreen or trajectory test yet.
- /usr/local/apps listing matched gromacs only; all tested standalone executables absent from current PATH. Do not infer cluster-wide absence. Defer MD/docking engine build choice and force-field validation to phase preparation; GROMACS path discovery released.
- RELEASE VIS-ERL-FLAT-FMO-PILOT-001 using existing Flat cubes with canonical QC hash verification, matched geometry/grid, both signed surfaces at absolute amplitude 0.020 au, full cube affine coordinate transform, carrier-plane frame, shared orthographic views and bounds within pilot. Matplotlib Agg renderer uses already validated core; geometry and inferred within-fragment display bonds, mesh arrays, PNG and hash manifest retained separately. Rendering script and Slurm wrapper not yet executed on Magnolia. Visual review and common cross-pose alignment/scale remain pending.
- HOLD Slipped/Edge rendering and integrated descriptor closure until pilot execution and visual review. No new quantum calculations; count 38. Preserve legacy stash and original raw data.


### Entry 089 — 2026-11-30 — Flat frontier-orbital rendering execution and preliminary visual review
- VIS-ERL-FLAT-FMO-PILOT-001, Slurm 375880, node016, COMPLETED 0:0, elapsed 00:00:11; generation commit a34d1570d883086c2dd4d20131fd542e7aa8b280. User reported execution log and manifest; original Magnolia PNG SHA256 a54bc1169433ae4365c4b61b977baf880beacd6bc1701497bc1de41337f49f6f matches manifest. All four signed meshes extracted at absolute isovalue 0.020 au: HOMO+ 6254 vertices/12432 faces, HOMO- 6240/12404, LUMO+ 6522/12928, LUMO- 6422/12728. Maximum boundary amplitude HOMO 0.000667059, LUMO 0.000985518; below requested isovalue. No independent check of all NPZ hashes yet.
- Visual review of two user-uploaded PNG copies: both 2048 x 1706 RGBA and identical SHA256 f436dc3a11a59a0f28c3d0b79ca7458a54dbe0a411c308ef4dd29e04bb9f1918, different from the original Magnolia hash. These copies are reviewed derivatives of unconfirmed transfer/re-encoding lineage, not byte-verified archive masters. The original remains on Magnolia. Verify the local downloaded/archive copy against original hash before archiving or replacing any file. No image binary committed in this entry.
- Preliminary visual review PASS: both HOMO/LUMO panels show signed lobes around the carrier, side-oblique views distinguish the adsorbed drug above it, consistent with the accepted geometric localization proxy. Method, MO indices, isovalue and phase legend are legible. Presentation refinement recommended: crop excess whitespace, enlarge molecules, improve depth ordering/occlusion and fragment labels; keep phase colors distinct from charge. Visual evidence does not quantify populations, prove zero drug-domain amplitude or establish an adsorption mechanism. The overall sign of each MO is arbitrary.
- Execution gate PASS; preliminary visual review PASS on supplied derivative; original-file archival verification and shared cross-pose registration/scale still OPEN. Prepare comparative rendering with matched absolute isovalues and carrier-atom alignment after archive reconciliation. HOLD production release until comparative renderer is ready; HOLD integrated descriptor closure. No new quantum runs; count 38. Legacy stash remains untouched.


### Entry 090 — 2026-11-30 — Flat original PNG reconciliation and comparative rendering release
- User PowerShell evidence confirms successful SCP through hpcwoods.olemiss.edu, followed by direct Copy-Item from Downloads to C:\GQD\03_ERLOTINIB_Adsorption\Visualizations\Frontier_Orbitals\VIS-ERL-FLAT-FMO-PILOT-001. Both local copies independently match the original Magnolia manifest and reported PNG SHA256 a54bc1169433ae4365c4b61b977baf880beacd6bc1701497bc1de41337f49f6f. Original PNG archive reconciliation PASS. Earlier uploaded review derivative discrepancy does not indicate corruption of the local original; exact transformation cause undetermined.
- RELEASE VIS-ERL-FMO-COMPARISON-001. New comparative renderer verifies the six Flat pilot outputs against recorded SHA256 values and all six cube hashes against canonical QC. Reuses Flat signed meshes and frame; extracts Slipped/Edge surfaces at identical signed levels +/-0.020 au. Registers matching 54 basal carbons to the accepted Flat frame by proper rigid least-squares fit; review limit 0.5 A carrier RMSD (operational, not physical acceptance). No rescaling or reflection. Common orthographic cameras, bounds, and phase colors; separate six-panel face-on and side-oblique PNGs. Retains aligned geometry, new meshes, and output manifest. Existing pilot unchanged. Synthetic registration self-test included; production execution and actual visual review pending. Do not interpret global MO phase colors as absolute or charge.
- Original PNG remains on Magnolia and local archive, not a GitHub binary yet. Creative index records source and integrity. No new Gaussian runs or cube generation; quantum count 38. Preserve legacy stash.


### Entry 091 — 2026-12-01 — Dual-path execution strategy and scheduling diagnostic
- User diagnostic at 10:05:43 CST: job 380313 PENDING Reason=Priority, no dependencies/restarts or allocations, submitted 2026-11-30 09:48:06 CST; tentative Backfill start moved from 15:05:23 to 17:27:29 CST on 2026-12-01, tentative node032. Priority 642 (displayed age 145, fair-share 498; rounding difference); CPU partitions reported no idle nodes. No execution failure established.
- User endorsed separate HPC computational and lightweight visualization pathways. Documented routing, provenance and local qualification gates in docs/dual_path_execution_strategy.md. Windows is a candidate lightweight renderer; not yet installed or qualified. Preserve existing Magnolia environment and authoritative scientific methods. Use accepted mesh/geometry or cube artifacts, not new wavefunction calculations, for visualization derivatives.
- HOLD job 380313 unchanged under efa1cf0e3fb628749e48bc5da7ac56bc0bf881e8 until terminal status and output QC. Documentation-only remote update; no Magnolia sync while job remains active, no new jobs, no stash modifications. Quantum calculation count unchanged at 38.


### Entry 092 — 2026-12-01 — Three-pose orbital visualization execution and scientific review
- VIS-ERL-FMO-COMPARISON-001, job 380313, node042, COMPLETED 0:0, 19 s; renderer commit efa1cf0e3fb628749e48bc5da7ac56bc0bf881e8. User terminal transcript confirms THREE_POSE_FMO_RENDER_EXECUTION=PASS and all 13 outputs match manifest. Manifest SHA256 e552d3a92ffd5a784813c48aee92c500cf2ab82a9949dc689616dd36949a8b95. Original face-on PNG SHA256 40336c76c1da1f0261445aded62b0897b2d91b8566954393ff2e8c8133ed97bf; side-oblique fd0ab825d9ea141065ac9791d86f0211597135421cab1f9fe0ab8a83ef1b884d. Original data and Flat pilot preserved.
- Manifest inspection confirms Flat/Slipped/Edge carrier registration RMSD 0 / 0.05827769289907425 / 0.06162440824242469 A; all rotations proper (determinants +1 within numerical precision); shared frame/bounds, +/-0.020 au, same camera and scale. Mesh counts (vertices/faces) Flat 25438/50492, Slipped 24070/47768, Edge 15917/31458; totals 65425/129718. Maximum absolute boundary amplitudes respectively 0.000985518, 0.000708243, 0.000361896, all below isovalue. Mesh counts are not orbital populations, strength or spatial volume measures.
- Scientific visual review PASS on both user-supplied comparison PNG derivatives, 2048 x 1228 pixels each. All six panels per view legible, expected pose differentiation, carrier-centered HOMO/LUMO isosurfaces consistent with Entry 086 numerical geometric proxy; Edge shows drug laterally adjacent to carrier, Flat/Slipped above basal surface. Absence of visible drug lobes at this threshold does not prove zero orbital amplitude. Orbital sign arbitrary; not charge, population or binding mechanism. Preserve common scale; refine whitespace, molecule size, depth/occlusion, panel titles and fragment annotation for publication without changing scientific data.
- Uploaded face-on SHA256 374137f2025e1ccc57d50a5f58a8ff89b07035bc744f508cb5d3ccf129f43e12; side-oblique ec2f030f720bd4d0cad62147f53d6654d477747389444976ae29cbf95e1ab2bc. Neither upload is byte-identical to the original; transformation cause undetermined. Original remote checks PASS. Windows local manifest and all 13 file hash verification still awaiting successful transcript; prior empty-variable false PASS explicitly rejected. No PNG binaries or mesh files committed by this entry.
- Gate 6D scientific rendering and visual review PASS; local archive reconciliation and formal administrative closure pending. Next action verify Windows archive; then release subsequent descriptor visualization tasks under controlled protocol. No new quantum jobs or rendering rerun. Count 38. Legacy stash untouched. Local lightweight renderer not qualified.


### Entry 093 — 2026-12-01 — Gate 6D closure and dissertation writing integration
- User Windows PowerShell evidence confirms manifest SHA256 e552d3a92ffd5a784813c48aee92c500cf2ab82a9949dc689616dd36949a8b95 and all 13 comparative outputs verified; LOCAL_COMPARATIVE_ARCHIVE=PASS in two nonempty fail-fast checks. Local source path C:\GQD\03_ERLOTINIB_Adsorption\Visualizations\Frontier_Orbitals\VIS-ERL-FMO-COMPARISON-001. Byte-identical comparison archive on Magnolia and Windows. Gate 6D CLOSED for execution, scientific visualization and archive reconciliation. GitHub binary archival and publication styling remain separate outstanding tasks; no implication of local rendering qualification.
- User requested recurring dissertation-ready scientific language with literature and suggested chapter/section placement. Adopted DWSI v1.0 at docs/dissertation_writing/README.md; first packet DWSI-ERL-001_frontier_orbitals.md includes methods/results, captions, equation, defense notes and DOI-verified method literature. Draft placement and AMS numbering provisional; bibliography control remains in Reference & Citation Control. No new scientific claims or calculations released.
- Next scientific task: inventory existing NCI/RDG grids, VMD scripts, settings and provenance for controlled matched surface visualization; no reruns or submission until source audit and renderer release. Earlier Gate 4 normalized spatial-extent ratios and stronger-interaction inference from signed-density minima must not be carried into manuscript; differing grid boxes and density extrema do not justify these claims. Final integrated interpretation pending. Quantum count 38, legacy stash untouched.


### Entry 094 — 2026-12-02 — DWSI backfill and NCI source inventory
- User requested editing the existing Google Docs DWSI manuscript bank and completing the initial writing backfill. Existing FMO prose, figures and tables preserved; copied citation-interface text removed, equation made readable, Gate 6D provenance/limitations added. Verified Docs readback confirms DWSI-002–011, two existing tables and three embedded objects. Versioned matching backfill drafts archived under docs/dissertation_writing; private document URL not recorded in Git. All are manuscript drafts, final citation numbering and chapter placement pending. DWSI-011 remains provisional; NCI/RDG and QTAIM figures are not yet complete.
- User Magnolia transcript confirms fast-forward to 7dce6e25c511a7e5252cdfbc12087b32ab17288a and retained legacy stash. Inventory confirms nine NCI cube files (dens/grad/pdens for each pose) and three VMD scripts under the accepted analysis directories. Presence and file sizes are not sufficient to establish byte identity or signed-density/contour semantics; source-script and hash audit required before renderer release. Prior Windows-only commands entered on Linux produced command-not-found/usage errors; no evidence of new calculations or successful unintended transfer. Gate 6D remains closed; no repetition necessary.
- HOLD visualization renderer release until original VMD instructions, cube headers and hashes reconciled with Entry 080. No new SCF, Critic2 or cubegen runs. Quantum count remains 38; legacy stash untouched.


### Entry 095 — 2026-12-02 — NCI source audit and Flat visualization pilot release
- User terminal source audit completed: all 15 listed artifacts present, nine cube headers and three VMD scripts inspected. Flat five hashes match Entry 079; Slipped/Edge ten hashes recorded as current snapshots, original checksums not yet independently reconciled. Grid counts confirmed 3765886, 4129888, 8179380. See docs/nci_visualization_source_audit.md.
- Critic2 manual confirms density cube is 100*sign(lambda2)*rho; VMD range +/-2.50 thus physical +/-0.025 au. RDG contour 0.50, orthographic BGR. Original masked RDG retained; sentinel adjacency diagnostics required. RELEASE Flat pilot VIS-ERL-FLAT-NCI-PILOT-001 with verified sources and same-geometry FMO registration, existing gqd-viz, manifest and reusable meshes. Script not yet runtime tested; no scientific visual acceptance. HOLD Slipped/Edge release pending pilot and original hash reconciliation. No new Gaussian, Critic2 or cubegen runs. Quantum count 38; legacy stash preserved.



### Entry 096 — 2026-12-03 — Flat NCI visualization pilot acceptance and archive closure
- VIS-ERL-FLAT-NCI-PILOT-001, Slurm 386513, node021, COMPLETED 0:0, elapsed 19 s, one CPU, generation commit e937cb1b94f36895d74e749f30335edaf62ea12b. User-provided terminal transcript reports FLAT_NCI_RENDER_EXECUTION=PASS and FLAT_NCI_INDEPENDENT_QC=PASS. Five source hashes, Flat FMO frame hash and all three generated output hashes verified; manifest SHA256 d6738df5e71e510422b556c194f8155f089cc763e1273d983dddc289e7711f05. Grid 206 x 181 x 101, 127 atoms, RDG 0.50, density divisor 100, physical color bounds +/-0.025 au. Registration RMSD 4.2486149637724225e-07 A; maximum same-geometry deviation 6.633634746206894e-07 A; proper rotation determinant 0.9999999999999996. Mesh 18990 vertices / 37988 faces; signed-density surface vertex range -0.008727237446746826 to +0.008660314867858888 au; no color clipping or sentinel-adjacent vertices/faces; minimum boundary RDG 12.1667. These checks do not establish grid convergence or quantitative interaction energies.
- Scientific visual review PASS on user-supplied WebP review derivative: predominantly green distributed intermolecular surface in face-on and side-oblique views, consistent with weak noncovalent surface contact; not a quantitative dispersion/energy decomposition. Publication refinements required: overlapping colorbar label/footer, whitespace, fragment labels and depth ordering. Preserve source master; no Flat rerender required for scientific acceptance. Uploaded derivative not the original PNG.
- ProxyJump attempt failed because Woods rejected forwarding; no scientific failure. Ordinary two-stage SCP Magnolia -> Woods -> Windows succeeded. User terminal evidence confirms all four original file hashes agree across Magnolia, Woods staging, Windows Downloads and permanent archive C:\GQD\03_ERLOTINIB_Adsorption\Visualizations\NCI_RDG\VIS-ERL-FLAT-NCI-PILOT-001; LOCAL_FLAT_NCI_TRANSFER=PASS and LOCAL_FLAT_NCI_ARCHIVE=PASS. Original PNG SHA256 b6b472f1af334361fffd44687844497d7f77a990c935073a40774fce4b97691a; geometry 72cee5f837ee18b882e2837bb1f77310b738942787e481dcace9b5338cca1a83; mesh 611fcbb92751220ed40a1fc298da7297f0d2e3b96bb5fca6f3ebc769c0b4d348. No original binaries committed.
- Slipped/Edge producer provenance located at calculations/phase1_dft/descriptors/critic2/nci/prov/CRITIC2-ERLOTINIB-{SLIPPED,EDGE}-NCI-001.prov. Original density-cube hashes match Entry 095 snapshots (Slipped 4fd4ee075adbff2a3ae7a142286d4b8c1025ac89e9fc9677a2a090cbcad0a278; Edge 3ece3623d756b0abc087e8573018007d9fe74e5ee856628285cc8fccded3e6d5); eight other source hashes not yet reconciled because grep only selected density hashes and named metadata. HOLD comparative renderer release until all ten original records are independently matched to current files and audit snapshots.
- ACCEPTED Flat visualization pilot; scientific and local archive gates closed. DWSI-009 Git draft supplemented with methods/results/caption; live manuscript bank not updated in this entry. Quantum count remains 38. No Gaussian, Critic2, cubegen or rendering reruns. Preserve legacy construction stash. Next: verify original Slipped/Edge producer checksum records, then controlled comparative rendering release.


### Entry 097 — 2026-12-04 — Three-pose NCI source reconciliation and comparative release
- User terminal evidence confirms all ten Slipped/Edge original producer hashes match Entry 095 audit snapshots and freshly computed source hashes (SLIPPED_EDGE_SOURCE_RECONCILIATION=PASS, 10/10). Both original Critic2 jobs 355543/355544 on node060, execution commit d26bc7dec8b21df23a1c54d2b957381c1700f05c, clean tracked state, eight threads, return code zero. Original binary SHA256 585dbb4604fe02feda9d9632639b164a9c3dad56f61a802a773e7005eb506f5b. All 15 sources now reconciled; no replacement or scientific rerun.
- RELEASE VIS-ERL-NCI-COMPARISON-001 via scripts/render_erlotinib_nci_comparison.py and scripts/run_erlotinib_nci_comparison_magnolia.slurm. Verify all 15 source hashes, accepted Flat pilot manifest/output hashes, FMO frame and method-matched Slipped/Edge orbital cube references; reuse byte-identical Flat geometry/mesh. Extract remaining surfaces from original masked RDG at 0.50; divide signed-density cube by 100; same BGR +/-0.025 au, proper rigid 54-carbon alignment, common orthographic cameras/scale. Require same-geometry max residual <=0.01 A, carrier RMSD <=0.5 A, finite valid mesh, boundary RDG >0.50; report sentinel adjacency and color clipping rather than remove surfaces. Generate full-range and near-zero comparative scatter plots from original unscaled .dat columns with exact accepted row/low-RDG counts, common axes and zoom exclusion counts. Separate colorbar/footer, fragment display-bond colors; no guarantee of publication aesthetics. No grid convergence or energy decomposition implied.
- New script includes synthetic contour/scaling and existing rigid-registration tests; syntax, dependency, synthetic and real-data execution not yet demonstrated on Magnolia. Provisional resource allocation one CPU, 8 GB, 15 min. HOLD scientific visual acceptance and DWSI comparative claims until output QC and visual review; hold final descriptor closure. Preserve original sources and legacy stash. Quantum run count unchanged at 38.


### Entry 098 — 2026-12-04 — Comparative NCI boundary safeguard and targeted QTAIM coordinate inventory
- User transcript: VIS-ERL-NCI-COMPARISON-001 job 386577, node058, FAILED 1:0 after 7 s; execution release a38dab2582991128d191cf2d502429af3af2b665. Synthetic test PASS. Flat 18990 vertices/37988 faces, max geometry residual 6.6336347e-07 A, zero sentinel-adjacent faces; Slipped 20339 vertices/40674 faces, residual 7.4764883e-07 A, 8 sentinel-adjacent faces (0.01967%). Edge extraction stopped at RDG sublevel boundary check; no comparative output directory created. Classify as controlled visualization validation hold, not a failure of accepted quantum/NCI calculations. No comparative scientific acceptance. Do not disable guard, pad synthetic grid values or overwrite original sources. Next diagnose actual boundary minima, sublevel components, density and molecular distances from immutable cubes before deciding on a corrected renderer or new explicitly versioned post-processing grid. Retain failed job log. No new quantum runs; count 38.
- QTAIM inventory located original job 355737 output/provenance and accepted v04 tables. CP 275 (3,-1), Cartesian printed coordinates (-9.38634765, 0.68719577, -0.42434534); native input UNITS ANGSTROM. Nuclear coordinates H75 (-8.94688495, 0.57475600, -0.50644400), N81 (-10.44370698, 0.95540700, -0.23037700); connectivity row confirms H75/N81. Source output recorded SHA256 3608e665b79f9da76eaed2bf640ac39dcf6535ce6d6d25778f9573b7d57fad2d; current file hash and full atom mapping to accepted Edge geometry still to verify. Scalar path lengths/endpoint connectivity are not sampled path coordinates. Coordinate-accurate BCP visualization may proceed after provenance and registration validation; do not label a schematic line as a computed gradient path. No QTAIM rerun authorized.


### Entry 099 — 2026-12-04 — Edge corner diagnosis and independent NCI/QTAIM visualization release
- User Magnolia diagnostics: all five original Edge source hashes PASS. Grid 297x170x162, 8179380 nodes, 117 RDG<=0.50 grid points, nine six-neighbor components. Exactly two unique low-RDG boundary nodes at corner indices (0,0,161),(1,0,161), inferred from reported 0.10 A spacing and corner coordinates; both RDG=0 and signed density=0. Six-neighbor component contains only those two points. Minimum distances to GQD 16.3365 A, drug 12.9417 A, H75/N81 midpoint 15.8802 A. Consistent with remote numerical feature, not identified intermolecular contact. Original cubes, .dat and failed job 386577 preserved.
- RELEASE VIS-ERL-NCI-COMPARISON-002 via versioned renderer/wrapper; original 001 retained. Strict exact two-point location/value, 117 sublevel points, 26-neighbor isolation and remote-distance checks required before removing only disconnected corner mesh faces from marching cubes of unchanged RDG field. Retained mesh must have no boundary vertices; report original/removed/retained geometry and excluded corner mesh voxel coordinates and triangle indices in manifest. No blanket guard bypass, no field edits, no altered numerical .dat or Flat pilot. Synthetic tests include interior-mesh equivalence and rejection of unexpected boundary contact. Slipped sentinel faces retained for review. No area/energy/grid convergence inference. Runtime validation pending.
- QTAIM CRO hash matches original 3608e665b79f9da76eaed2bf640ac39dcf6535ce6d6d25778f9573b7d57fad2d. Explicit nuclear and CP coordinate headers confirm angstroms, CP275 H75/N81 connectivity confirmed; artifact search found no sampled gradient paths. RELEASE independent VIS-ERL-EDGE-QTAIM-001 using immutable CRO/input, accepted v04 target table and FMO geometry reference; all 127 atom mapping, CP coordinates, distance and registration checks required. Dashed connectors indicate endpoints only, not sampled paths; targeted bond-only search is not complete topological census (Poincare-Hopf sum -22). Independent visualization jobs do not require one another. Runtime/visual review and archive pending. Quantum count 38; legacy stash untouched; no Gaussian, Critic2 or cubegen reruns.


### Entry 100 — 2026-12-04 — Corrected NCI comparative execution and QTAIM parser recovery
- User terminal: job 386679 COMPLETED 0:0, node021, 13 s, one allocated CPU, commit 20b6d5e07d01bd29190ed049de0322f1fe0a742d. Both synthetic tests PASS. All 11 expected artifacts present; ten output hashes match manifest and separate sha256sum listing. Manifest SHA256 d2cee9d7ac6fc24ddb3279d57a52d0d7493ad1012b963e908b06f48ea497d581. Flat geometry and mesh byte-identical to accepted pilot. Flat 18990/37988 vertices/faces, Slipped 20339/40674, Edge 351/694. Same-geometry max deviations 6.6336347e-07, 7.4764883e-07, 7.1086717e-07 A; cross-pose carrier RMSD approximately zero, 0.05827769, 0.06162441 A. All zero color clipping; sentinel faces 0/8/0. Edge audited exact two remote zero-density grid nodes, 26-neighbor isolated; 355/696 original vertices/faces, excluded 4/2, retained boundary vertices zero. Original field and .dat unchanged. No grid convergence, physical area ratio or energy inferred. Full/near-zero RDG .dat counts preserved 119493/121321/11599, low-RDG counts 10831/11397/200; zoom excludes 14/47/1687 rows. PASS execution and reported manifest/hash reconciliation; independent array QC, visual review of four PNGs and local archive still pending. No rerun of NCI comparison authorized.
- Job 386680 FAILED 1:0 on node021 at literal Cartesian-header uniqueness test before any output directory or atom registration; original CRO hash previously verified. Actual count of matching headers not reported; do not assume missing vs repeated. Preserve 001 code/log. RELEASE versioned QTAIM recovery VIS-ERL-EDGE-QTAIM-002 with exact line-header selection, complete sequential 127-atom label/Z/coordinate validation, audit of candidates, reject conflicting complete labeled tables; retain original CP275 and all-atom FMO registration gates. New --check-only mode must pass against actual immutable sources before submission; no plotting or output creation in preflight. Syntax and runtime pending. No sampled gradient path claimed. Quantum count unchanged 38, no Gaussian/Critic2/cubegen rerun. Legacy stash preserved as last reported.


### Entry 101 — 2026-12-04 — NCI independent QC and QTAIM interleaved-output recovery
- User transcript confirms COMPARATIVE_NCI_INDEPENDENT_QC=PASS, all eleven hashes (manifest plus ten outputs), byte-identical Flat geometry/mesh, saved-array shapes/connectivity, proper transformations, and zero retained boundary vertices for all poses. Slipped eight sentinel-adjacent face centroids confined to bounds [-6.14247751,1.39312135,2.41057216] to [-6.14236402,1.39344446,2.41073854] A; retain and disclose, no area/energy inference. NCI four PNG visual review and permanent Windows archive still pending. No NCI rerun.
- QTAIM 002 actual-data preflight failed before Slurm submission: two headings, first extended ten-column table not recognized by six-column parser, second indexed table interrupted after atom 125 by Critic2 command echoes and ANSI terminal control sequences. Diagnostic excerpts show atoms H126/H127 in first extended Cartesian table and final nuclear CP report, H126 also in interrupted second table. Original CRO remains hash-locked. Preserve v01 failed job 386680 and v02 failed preflight; no v02 job submitted.
- RELEASE VIS-ERL-EDGE-QTAIM-003 for preflight only: select first extended table by explicit schema and molecular-cell terminator, require 127 sequential identities/finite coordinates, log recognized nondata lines, independently cross-check all 127 final nuclear CP labels and coordinates (maximum 1e-7 A, printed-coordinate comparison), retain CP275 scalar/connectivity and accepted FMO geometry registration gates. Synthetic interrupted-table and mismatched-identity tests added; require syntax, synthetic and actual-data --check-only PASS before submission. Actual source-wide checks not yet executed. Original outputs, prior code and scientific results unchanged. No new Gaussian/Critic2/cubegen; quantum ledger count 38. Legacy stash preserved as last reported.


### Entry 102 — 2026-12-04 — Successful targeted QTAIM visualization production
- User terminal evidence: VIS-ERL-EDGE-QTAIM-003 actual-data preflight PASS and Slurm job 386683 COMPLETED 0:0 on node021, 2 s, one allocated CPU, execution commit b00892472cef2682ffd29b9e5496c1d18fd33f08. Original CRO/input and accepted FMO reference checks PASS. 127 extended Cartesian atoms and 127 nuclear CPs agree within 8.263776533554832e-09 A; same-geometry max residual 6.856205207469207e-07 A, registration RMSD 2.5550545365282154e-07 A, carrier RMSD 0.06162440824242469 A, rotation determinant 1.0000000000000002. BCP275 raw (-9.38634765,0.68719577,-0.42434534) A; aligned (9.918157638933858,-0.19877579183925667,-0.20639383791339694) A. O-H/H-N/H-BCP/BCP-N straight distances 1.044017573034285/1.5689437051639554/0.4609884548963498/1.1079574574885827 A. Density 0.0740003548 au, Laplacian +0.0855291841 au, ellipticity 0.04420193622. Dashed connectors not sampled gradient paths; targeted BCP evidence, not complete topology or interaction energy. Original 001 failure and 002 preflight failure preserved.
- Three expected output files present. SHA256: edge_qtaim_bcp275.png 0e4990d7be1428a6ac06640bb4f1af27db39d71a38acfd72490530653d01860f; edge_qtaim_geometry.npz a9fea8adef85396b9b58eac4126af61e0a568ed481607b9afc8a7c8f1dd91202; manifest.json 30dcafa9c1ba36b01fd2c36ef783dfb2d02512893ce44b8b729f492dfe8eebc4. Two manifest output hashes match separate sha256sum listing; manifest hash captured. Accepted target table SHA256 69f0be51b90e1c5996e22a5f86b804776b1d0026b7d7ddd6e40866336df4f7fa. Later squeue invalid-job message does not supersede completed sacct record. PASS production; independent saved-array/source and cross-visualization registration QC, PNG visual review and permanent archive remain pending. No rerender or new quantum computation authorized. NCI comparison 002 previously passed independent QC; four PNG visual reviews and archive pending. Both visualization packages can now be retrieved following QTAIM independent QC. Quantum ledger count remains 38 as previously recorded; legacy stash preserved at last inspection. No manuscript promotion before figure review and evidence/method reconciliation.


### Entry 103 — 2026-12-04 — Independent QTAIM QC and consolidated NCI/QTAIM archive closure
- User Magnolia transcript: QTAIM_INDEPENDENT_QC=PASS; PNG structurally verified, 2860x1320; saved molecular composition C77H41N3O6 (127 atoms), target atom identities, finite arrays and proper rigid transformation PASS. Raw BCP recovered as (-9.38634765,0.68719577,-0.42434534) A; aligned (9.91815764,-0.19877579,-0.20639384) A. O-H/H-N/H-BCP/BCP-N distances 1.0440175730/1.5689437052/0.4609884549/1.1079574575 A; O-H-N angle 174.869272 degrees. Independent NCI/QTAIM saved Edge coordinate comparison: maximum 4.493810111747989e-07 A, RMSD 2.8817877890596716e-07 A, identical atomic-number sequence, PASS against 2e-6 A computational consistency tolerance. This is registration precision, not physical prediction accuracy.
- Transfer/archival evidence: 14 artifacts (NCI comparison 002 eleven files; QTAIM 003 three files) staged on Woods at ~/gqd-transfer-erl-descriptors-386683 and transferred to Windows Downloads. Assistant compared all 14 staged digest values against Windows download digest values in supplied transcripts; all match. NCI manifest SHA256 d2cee9d7ac6fc24ddb3279d57a52d0d7493ad1012b963e908b06f48ea497d581; QTAIM manifest SHA256 30dcafa9c1ba36b01fd2c36ef783dfb2d02512893ce44b8b729f492dfe8eebc4. User fail-fast PowerShell verified each manifest, package identity, expected artifact counts and every listed output in both Downloads and permanent archive; ARCHIVE_PASS for both IDs and ERLOTINIB_NCI_QTAIM_ARCHIVE=PASS. Permanent directories: C:\\GQD\\03_ERLOTINIB_Adsorption\\Visualizations\\NCI_RDG\\VIS-ERL-NCI-COMPARISON-002 and C:\\GQD\\03_ERLOTINIB_Adsorption\\Visualizations\\QTAIM\\VIS-ERL-EDGE-QTAIM-003. Previously accepted Flat pilot archive remains separate. Preserve staging and originals; no additional transfer or rerender required at this checkpoint.
- CLOSED independent numerical QC and local archive gates for both packages. Five actual PNGs have not been supplied for scientific visual review; figure acceptance/publication styling, DWSI-009/010/011 integration, SEP-003 closure, conformer decision and legacy construction reconciliation remain pending. No new quantum calculations; ledger count remains 38 as previously recorded. Evidence is user terminal transcripts, not direct filesystem access to HPC or Windows. No production scripts or scientific source data changed.


### Entry 104 — 2026-12-04 — Erlotinib five-figure scientific visual review and DWSI integration
- Reviewed five supplied WebP display derivatives of the archived NCI comparison 002 and QTAIM 003 PNGs. User transcripts reconfirm Entry 103 numerical and local archive acceptance. Research-use visual review PASS for all five, with explicit caption qualification for the near-zero RDG figure. Uploaded derivatives are not byte-identical PNGs; their sizes/hashes and review dispositions are recorded in docs/erlotinib_visual_review.md. Original PNG authenticity remains established by user terminal checksum evidence, not by hashing the uploaded derivatives against PNG digests.
- Face-on and side-oblique panels show predominantly green distributed basal-interface surfaces for Flat/Slipped and localized Edge surfaces; side-oblique view particularly clarifies interfragment placement. Full RDG range retains Edge negative-density excursion. Near-zero figure reports outside-window counts 14/47/1687 (of 119493/121321/11599), corresponding to 119479/121274/9912 within-window samples; footer must clarify that not all samples are visible in zoom. QTAIM BCP marker and local projected distances/scalars agree visually with accepted numerical record; straight connectors are not sampled gradient paths. No claim that extrema, grid counts, mesh face counts or colors measure interaction energies, quantitative physical extent, or dispersion contributions. No grid-convergence or complete QTAIM topology claim. Research-use visual gate CLOSED; publication-layout gate remains open. Preserve original archived artifacts; no new Gaussian/Critic2/cubegen or mesh extraction needed for presentation corrections.
- Verified density-method and sample-count lineage against Entries 079–082: M06-2X/6-311+G(d,p), SMD-water single-point densities at accepted B3LYP geometries; .dat rows agree with comparative manifests. DWSI-009 v1.2, DWSI-010 v1.1, DWSI-011 v1.1 supplements added to repository writing packets and index; replace obsolete pending-visualization statements for research-use status. Integrated interpretation limited to three sampled poses; preserve distinction between gas-phase BSSE correction to SMD energy and frozen-geometry M06-2X electronic estimates. Existing literature reference links retained; no new citation or final AMS numbering introduced. Live manuscript bank synchronization, final bibliography, final figure placement/publication derivatives, SEP-003 evidence consolidation, bounded conformer decision and legacy construction reconciliation remain pending. Quantum ledger unchanged at 38 as previously recorded. No new production release or change to approved scope.


### Entry 105 — 2026-12-05 — DFR and SEP-003 consolidation initiation
User requested figure retrieval with captions/descriptors in DWSI and then research advancement. Live DWSI updated in place: eight permanent ID headings, six embedded review images (Flat NCI pilot plus five comparative NCI/RDG/QTAIM), two FMO comparison locator/caption records pending images. Three older Figure X captions relabeled. Top navigation link and six inline objects verified by connector readback; three existing tables retained. https://docs.google.com/document/d/1XsEIYFHZVvdx-ytNYytSHleddw7sXqe0s6SPtde385s/edit#heading=h.2fo5nacccudm. WebP review images converted to PNG containers for embedding only; original scientific bytes unchanged. DFR index and protocol established; earlier figures not yet exhaustive. Live document summarizes current NCI/QTAIM status rather than verbatim synchronization of all historical prose. Final numbers/publication styling separate. SE-ERL-010 reconciled with Entry 093 supersession of physical extent and strength ratios; numerical values and original history preserved. Current status appended; SEP-003 working draft created, actual archive reconciliation, conformer decision and stash/construction audit pending. Existing SEP-003 Drive folder listing empty; full package not closed. Quantum ledger unchanged at last recorded 38; no new runs, stash edits or production release. Parent includes intervening README update; preserved.


### Entry 106 — 2026-12-05 — Legacy construction lineage reconciled; Gefitinib source gate pending
- User read-only Magnolia audit: HEAD b00892472cef2682ffd29b9e5496c1d18fd33f08, tracked worktree clean, no active jobs at initial inspection. Preserved stash 458dbe613dc4c6c22771d0ac6287120f1bff1650, untracked parent 31aacd497a77dd424e4049952f1864c0f17c0648; eight files. Legacy constructor SHA256 3f7cecb2a0d4c016707bac5e1302dd52848f324b6877ac8102fd8d606e3c3bf0; corrected constructor dce7ad39abdfd83c790d6786d9d89ce076fbe37ca843f5dc749e333efe98a0f1 matches prior corrected construction record. User exited Git pager; no observed tracked modifications. Future inspection uses git --no-pager and targeted output.
- Recovered legacy manifest: Flat heavy/all minima 0.733/0.593 A FAIL_HEAVY_CLASH; Slipped 0.829/0.349 A FAIL_HEAVY_CLASH; Edge 2.925/1.732 A historical PASS, not current release. All three reference carrier SHA256 6f1067c16342a9b42c0798898771a72a93077667ebe8fd31b604d891b0d3511f, explicitly traced to Entry 040 export from superseded B3LYP-COOH-GQD-001. Current C1 accepted export SHA256 67e3c0968faec4b251d0801315273a6a5ed2d34c2536abda7460982e29c0f3c9. Legacy constructor also canonicalizes carrier coordinates, incompatible with exact carrier-coordinate preservation requirement. CLOSE legacy lineage disposition: preserve stash and historical artifacts intact, bar all three legacy geometries/inputs from current production, reuse only reviewed mathematical/configuration concepts as appropriate. No apply/pop/drop, no legacy execution. Corrected Erlotinib constructor remains immutable regression reference; generalized construction implementation, drug-specific mapping and independent QC remain pending.
- Gefitinib accepted isolated run B3LYP-GEFITINIB-001, Maple 7712077.maple, 0 imaginary, SCF -1857.65516482 Ha, Gibbs -1857.272466 Ha, expected log SHA256 ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5 verified in run_log/archive index; physical log/hash verification and actual accepted-coordinate export pending. No quantum submissions or change in ledger count (last recorded 38). SEP-003 archive closure and bounded Erlotinib conformer decision remain pending. Next: synchronize documentation and verify current C1 XYZ/log and Gefitinib source hashes; inspect drug atom mapping before releasing construction.


### Entry 107 — 2026-12-06 — Gefitinib accepted monomer export and atom mapping
- User Magnolia transcript: physical authoritative C1 XYZ and C1 Gaussian log plus accepted Gefitinib Gaussian log match expected SHA256; source integrity PASS. Fast-forward from b00892472cef2682ffd29b9e5496c1d18fd33f08 to 318e771d1c32e0233da8f7669062f5cad611a0f8; stash 458dbe613dc4c6c22771d0ac6287120f1bff1650 preserved, tracked pre-sync worktree clean. No quantum jobs submitted.
- Exported structures/accepted/gefitinib_b3lyp_accepted.xyz using scripts/export_final_xyz.py in gqd-tools from archive/logs/gefitinib_b3lyp_optfreq_v01.log (SHA256 ff33af5564e89743737835f13fccf64ad581bcc38da7899104d9a4656c6f70f5, B3LYP-GEFITINIB-001). Export SHA256 4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a. Independent cclib log-versus-XYZ check: 55 atoms, C22H24ClFN4O3, 31 heavy atoms, neutral singlet, 159 finite positive frequencies, identical element order and maximum coordinate-component difference 0.0 A at parsed precision. Export and inspection PASS. XYZ exists locally as untracked file, exact bytes not yet retrieved/committed.
- inspect_drug.py detected four six-membered rings and one fused quinazoline-like 6+6 core (drug-local 1-based indices 8,9,17,18,19,20,21,22,23,25). N8 neighbors C21/C25; N9 neighbors C23/C25; N7 (exocyclic NH) neighbors C23/C24 and H48. Independent repository inspection of Erlotinib accepted geometry confirms N6 neighbors C9/C18; N7 neighbors C13/C18; exocyclic N5 attached to C13/C16/H32. N8 is the provisional analogous quinazoline acceptor to Erlotinib N6, based on ring connectivity relative to the anilino-substituted carbon; confirm from actual complete Gefitinib coordinates and graph before construction. Combined indices N83/N84; candidate donor O74-H75. Expected complex C77H42ClFN4O5, 130 atoms. N8 selection is a controlled starting hypothesis, not evidence of strongest binding or exclusive site.
- Next retrieve exact accepted XYZ bytes for canonical commit and full geometric inspection; prepare versioned generalized constructor preserving C1 coordinates, drug order and rigid-body geometry, with Erlotinib regression against accepted starting geometries and independent Gefitinib pose validation. No construction/DFT release yet. SEP-003 full archive closure and bounded conformer-sampling decision remain outstanding; quantum ledger last recorded 38 unchanged.


### Entry 108 — 2026-12-06 — Exact Gefitinib geometry archival and configured construction preflight release
- Reconstructed the user-supplied accepted XYZ coordinates using the canonical exporter formatting; independently verified SHA256 4f3441c1e4b989dd537afe8470c998ad9d0a1081a3e2729d80414a82de9b981a (3023 bytes) and Git blob identity 725a8d4db35b08553ee0dea7da79f1b9e7b35634. Exact source geometry committed, not a new optimization. Independent geometry graph confirms N8 neighbors C21/C25 and N9 neighbors C23/C25; exocyclic N7 attached to C23/C24/H48. Quinazoline core plane RMS 0.02136586 A. Select analogous N8 (complex N83) as controlled Edge starting hypothesis, not strongest-site claim. Local untracked export must be preserved before fast-forward to new tracked file.
- Release scripts/build_complex_configured_v01.py for read-only actual-data preflight. Explicit Erlotinib and Gefitinib configurations, reuse corrected mathematical helpers; compare three accepted Erlotinib starting structures with fixed digests, exact carrier records/order and coordinate-component error <=1e-8 A. Gefitinib bounded geometry grid and strict heavy/all-atom clash controls with sole targeted H75-N8 exception; geometry-only selection, no energy ranking. Settings and rationale in docs/gefitinib_construction_preflight.md. No actual-data regression/screening performed yet; no candidate-write release, Gaussian input generation, or production submission. Quantum count 38 last recorded. Legacy stash preserved; conformer decision and SEP-003 archive closure pending.


### Entry 109 — 2026-12-06 — Configured constructor actual-data preflight PASS
- Magnolia fast-forward to ea87136ec4db3cb2823399a15ed7acf85ef9908b; local accepted Gefitinib export preserved at /ddnlus/r2751/gqd-gef-export-aw9P2O and compared byte-identical to tracked XYZ. Repository synchronization, source identity, stash preservation and syntax PASS. Constructor SHA256 bb9e2abefb39b0a67fd724e23ddc9e2e4ca7f52b18340068144f039584c0e277; NumPy 2.5.4. Actual Erlotinib Flat/Slipped/Edge regression maximum coordinate-component errors 4.9690918047e-11 / 4.99906782636e-11 / 4.99378316476e-11 A, all <=1e-8 A. No change to original structures. 
- Gefitinib read-only screening PASS: Flat face B azimuth 80 deg separation 3.6 A offset 0; Slipped face B azimuth 20 deg separation 3.6 A offset 2.5 A away from C1; both core plane angles 0. Edge twist 260 deg N8 (complex N83), H75-N83 1.9 A, O74-H75-N83 179.999999146 deg, core plane angle 80.098580142 deg, in-plane offset 12.368822735 A. Heavy minima Flat/Slipped/Edge 2.499057335/2.431108547/2.874175799 A; all minima 2.062650086/2.037477269/1.9 A; Edge non-target minimum 2.569849711 A. Rigid pair-distance max errors 5.329070518e-15 A for each. These are geometric starting hypotheses, not energy-ranked or optimized minima.
- Release candidate XYZ writing only to fresh directory and independent saved-file auditor scripts/audit_gefitinib_start_v01.py; auditor checks original source and builder hashes, manifest and files, carrier exact records, order, formula, proper rigid fit, distance-based connectivity and actual metrics against preflight. Auditor runtime not yet tested. Post-write QC/visual review and Gaussian input/submission remain pending; no quantum execution, last ledger count 38. SEP-003 archival and bounded Erlotinib conformer decision remain open; no scope change.


### Entry 110 — 2026-12-06 — Gefitinib three-pose construction and independent saved-structure QC PASS
- User Magnolia transcript: fast-forward to 15f334312a69ff32aa0627f3ad2e8860b434a25d; stash preservation, independent auditor syntax and repeated Erlotinib regression PASS. GEF-CONSTRUCTION-001 created under structures/complexes_corrected/ with configured constructor SHA256 bb9e2abefb39b0a67fd724e23ddc9e2e4ca7f52b18340068144f039584c0e277, NumPy 2.5.4. All three written XYZs independently passed source identity, manifest/file checksum, 130-atom order/composition C77H42ClFN4O5, exact carrier records, proper rigid fit, intrafragment distance-inferred connectivity, no unintended distance-inferred interfragment bond, preflight metric reconciliation, orientation and clash gates. Flat heavy/all minima 2.499057335/2.062650086 A, angle 0.00000121 deg, saved rigid max error 1.271e-10 A; Slipped 2.431108547/2.037477269 A, angle 0.00000121 deg, error 1.250e-10 A; Edge 2.874175799/1.900000000 A, angle 80.09858014 deg, error 1.119e-10 A. Sole Edge exception H75-N83, other pairs pass. These are starting hypotheses, not optimized minima or energetic rankings. Saved-coordinate residuals within 1e-8 A tolerance.
- Four package SHA256 digests, independent auditor output agrees with subsequent sha256sum: Flat f66caba5b586304838366579a8d13fc225f89b432216a24b9d962b05f298fb7c; Slipped 428470404b00a5d37774208716ec069edbaacf2051852670eb8c712ea721e8a3; Edge c89dd0725b9ebdaf97fff351c8754db27d785e3585925295375506ed73156e10; manifest fe24c45b414d029bcf03bba179f54e4892c8b9dfb933b3dc95e234b3eb9508bb. Local package untracked; exact artifact bytes not yet retrieved or canonically committed. Numerical construction gate CLOSED; retrieve unchanged package for independent visual inspection and canonical archive. No new Gaussian input or submission released. No scientific source or legacy stash changes; last quantum ledger count 38. SEP-003 archive closure and bounded Erlotinib conformer decision remain open.


### Entry 111 — 2026-12-06 — Gefitinib construction exact archive and scientific visual acceptance
- User supplied compressed GEF-CONSTRUCTION-001 terminal package; decoded and extracted exactly four expected files in assistant workspace, all SHA256 digests match Entry 110 and user transcript. File lengths Flat 6684, Slipped 6689, Edge 6739, manifest 2522 bytes. No rerendered/reconstructed geometry substituted for original bytes. Git blob identities verified against decoded files: Flat 517603303fce39faee105ed0471c3b51352eb0f6, Slipped bfebfe92a9b108ce19ca160aeed404a40c00ed74, Edge e95e7d5b0d92c7193438692305ad3e5c23b609fe, manifest 66c76e433ab441e734752e2bcf71510b91b35d3a. Package canonically archived in structures/complexes_corrected/GEF-CONSTRUCTION-001/; local untracked originals must be protected before fast-forward.
- Coordinate-derived six-panel face-on and side-oblique review image FIG-P1-GEF-GEO-001 generated from actual recovered coordinates in common C1 carrier-centered frame and scale, no generative imaging. Visual review PASS: Flat centered, Slipped laterally offset, Edge beside COOH with directed H75···N83. Distance-inferred display bonds only within fragments; dashed target connector not covalent bond. Scientific starting-geometry acceptance only; no optimized minimum or energy ranking. Review PNG SHA256 a27f055c23bb9d5c27d6978ebd8efd77c428f9bba58e2c7fda4c657f04e904ed, renderer SHA256 55eed4f479f12bc7b3df77c69da0a51971c862db0388a748e9f7390f928dde66 (review files supplied as conversation artifacts, not claimed Git binary archive). DWSI updated and read back: figure heading, actual embedded image and caption/descriptors/limits, seven inline images and three existing tables. DFR now nine records, two earlier FMO images remain pending. Final publication styling/numbering pending.
- Construction numerical/visual and canonical source archive gates CLOSED. Next Gaussian input preparation/independent validation; no Gaussian submissions yet. No new quantum ledger rows (last recorded 38). Preserve legacy stash. SEP-003 full archive closure and bounded Erlotinib conformer decision remain outstanding; no unapproved scope change.


### Entry 112 — 2026-12-06 — Gefitinib opt/freq inputs prepared; submission held for preflight and advancement decision
- Prepared three new Gaussian inputs directly from byte-verified GEF-CONSTRUCTION-001 XYZ coordinate records, preserving all 130 records, neutral singlet, unique checkpoint and run IDs. Common route copied from accepted Erlotinib Edge-003: #p opt=(calcfc,tight,maxcycles=200) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm. Uniform CalcFC/tight/UltraFine and maxcycles=200 chosen as conservative optimization settings; electronic method unchanged. Gaussian 16 C.02 resource profile 16 cores, 32 GB Gaussian, 64 GB Slurm, node-local /local; existing wrapper 48 h defq default. No scheduler override or submission.
- B3LYP-COOH-GQD-GEFITINIB-FLAT-001: calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_flat_b3lyp_optfreq_v01.com; source SHA256 f66caba5b586304838366579a8d13fc225f89b432216a24b9d962b05f298fb7c; input Git blob 35771bb6edb8d8a1d397721a2779099829180436.
- B3LYP-COOH-GQD-GEFITINIB-SLIPPED-001: calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v01.com; source SHA256 428470404b00a5d37774208716ec069edbaacf2051852670eb8c712ea721e8a3; input Git blob 75e04b922d5a77145fc02063b86d5df1a9f04cc5.
- B3LYP-COOH-GQD-GEFITINIB-EDGE-001: calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_edge_b3lyp_optfreq_v01.com; source SHA256 c89dd0725b9ebdaf97fff351c8754db27d785e3585925295375506ed73156e10; input Git blob f65296f266cc4bf6125fde15fe2832152570e8d0.
- Released read-only scripts/audit_gefitinib_production_inputs_v01.py for actual Magnolia input check: source manifest/hash, exact coordinate lines, method/header/charge/multiplicity, terminal blank, unique run IDs, no existing outputs/checkpoints/provenance/summaries. Script not runtime tested. Actual local archive reconciliation, auditor execution, scheduler check, input SHA256 and advancement decision pending. Explicit HOLD on sbatch until those checks and SEP-003/conformer advancement disposition. Last ledger count 38 unchanged. Construction archive and visual gate closed Entry 111; no repeated accepted quantum calculations.


### Entry 113 — 2026-12-06 — Gefitinib independent input preflight PASS; scientific advancement decision pending
- User Magnolia transcript: fast-forward to d0b6e9d6a546693cbe0c9dfcbca33abbecb558ae; all four local GEF-CONSTRUCTION-001 files matched remote SHA256 before transfer to tracked files; original local package preserved at /ddnlus/r2751/gqd-gef-construction-cSwZaL, diff reconciliation PASS; legacy stash preserved. Independent production-input auditor executed successfully: Flat b34a70faf6de2dc6a7ecbd18a87d70ad2d466865ac4fe9bf95dc4d0269816e45; Slipped 1bbe4480499e8b6b93f0b33cddec58c744c718c094d03c2ba7d93dd99831b2c8; Edge 68ff44c72b29a5baa95edce79a32c5d39c75546d5b63a122ae06fe0ef14ef25d (SHA256). Exact coordinate records, input lineage, route/header, unique IDs and output collision checks PASS at checkpoint. No active jobs and SUBMISSION_NOT_EXECUTED. Final git status shows untracked prior Erlotinib descriptor/provenance/visualization and auxiliary files, no tracked modifications reported. Full runtime Git dirty flag must be truthful; do not clean or broadly stage/stash artifacts.
- SEP-003 register audit: 13 accepted core quantum run IDs (two B3LYP monomers, three minima, three gas-phase BSSE, five M06-2X) mapped to 34 archive_manifest rows totaling 4166403508 bytes; all 13 have indexed log and checkpoint and matching ledger output SHA256 for at least one indexed log. This is index consistency, not a new physical archive or Drive verification. Earlier descriptor and visual gates closed Entries 093–104; formal package closure pending. Execution Plan v2.0 requires Erlotinib gate closure before Gefitinib production. Recommend explicit researcher decision allowing independent Gefitinib jobs while outstanding archive consolidation and bounded Erlotinib conformer sensitivity validation proceed separately; not adopted or released here. No submission authorization until decision documented; no new ledger rows (38). See docs/SEP-003_erlotinib_consolidation.md.


### Entry 114 — 2026-12-06 — Researcher-approved parallel advancement and Gefitinib production release
- Researcher explicitly approved parallel Gefitinib production, bounded Erlotinib conformer validation and SEP-003 consolidation, preserving accepted results and all acceptance gates. Adopt sequencing exception to Execution Plan v2.0 (not scope or acceptance-policy change): accepted sampled-pose Erlotinib conclusions retained; SEP-003 formal archive and sensitivity validation may proceed in parallel with independent Gefitinib production. No full SEP-003 closure or global minimum claim. Locked drug sequence retained; no supersession.
- Entry 113 independent input preflight PASS releases three canonical opt/freq inputs for submission with unchanged Magnolia wrapper (defq, 1 node, 16 cores, 64 GB Slurm, 32 GB Gaussian, 48h, /local scratch). scripts/submit_gefitinib_optfreq_v01.sh provides one-time receipt outside repo, per-run intent/returned job IDs, input revalidation, full truthful Git dirty flag. Actual runtime pending; no scheduler submission or new ledger rows at commit time (38). On partial submission stop and reconcile, do not blindly retry. Preserve stash and untracked evidence. No sync or production file modification while jobs active.
- Bounded conformer protocol docs/erlotinib_conformer_validation_v01.md: up to 50 ETKDGv3 embeddings, MMFF94 screen only, max three distinct alternative isolated opt/freq jobs, same electronic method, relative Gibbs <=+3 kcal/mol review trigger, not automatic adsorption expansion/baseline replacement. Mapping, implementation, screening and independent validation required before release. SEP-003 core index consistent Entry 113; physical 34-artifact reconciliation and Drive population pending.


### Entry 115 — 2026-12-06 — Gefitinib three-job scheduler submission PASS
- User Magnolia transcript: fast-forward d0b6e9d6a546693cbe0c9dfcbca33abbecb558ae to 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5; release synchronization and submission script syntax PASS. Repeated independent input preflight PASS with unchanged SHA256 values: Flat b34a70faf6de2dc6a7ecbd18a87d70ad2d466865ac4fe9bf95dc4d0269816e45; Slipped 1bbe4480499e8b6b93f0b33cddec58c744c718c094d03c2ba7d93dd99831b2c8; Edge 68ff44c72b29a5baa95edce79a32c5d39c75546d5b63a122ae06fe0ef14ef25d. All three submitted successfully under unchanged Magnolia Gaussian wrapper; B3LYP-COOH-GQD-GEFITINIB-FLAT-001 job 387325 (gef_flat_001), SLIPPED-001 job 387326 (gef_slipped_001), EDGE-001 job 387327 (gef_edge_001). At captured squeue all PD in defq, Flat reason None, Slipped/Edge Priority, 0:00, one node each; no execution host or terminal result yet. Submission receipt /ddnlus/r2751/gqd-submission-receipts/GEF-OPT-FREQ-001, jobs.tsv maps IDs/input paths/digests. GEFITINIB_THREE_JOB_SUBMISSION=PASS. Do not repeat submission; preflight SUBMISSION_NOT_EXECUTED refers only to auditor before sbatch. Actual runtime provenance, execution and scientific acceptance remain pending. No new completed quantum ledger rows; last count 38. No changes to accepted results.
- Parallel amendment A01 now operational. Keep Magnolia production checkout pinned to 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5 during active jobs; documentation-only remote updates do not require local sync. Preserve legacy stash and untracked evidence. Next Track B: read-only physical SHA256 and size audit for the 34 indexed artifacts of 13 accepted SEP-003 core quantum runs (4166403508 bytes), then Erlotinib conformer source/graph mapping and candidate protocol implementation. No conformer jobs yet; no final SEP-003 closure. Verify physical presence separately from Drive copies; missing/mismatched evidence requires reconciliation, never overwrite. No acceptance of Gefitinib minima until terminal accounting, full 384-mode frequency validation, independent structure and archive gates.


### Entry 116 — 2026-12-06 — SEP-003 physical core archive PASS and conformer source mapping preflight
- User Magnolia transcript reports all 34 indexed core quantum artifacts present with exact manifest sizes and SHA256 values (13 accepted run IDs, 4166403508 bytes; 14 Gaussian logs, 14 binary checkpoints, six formatted checkpoints). SEP003_PHYSICAL_ARCHIVE_QC=PASS, 34 passed, zero failed. Physical core quantum archive gate CLOSED; evidence is user-executed audit transcript, not direct remote filesystem access. No retransmission, regeneration or replacement required. Prior descriptor/visual evidence acceptance remains intact; Drive package population and bounded conformer validation pending, no formal SEP-003 closure.
- Independent repository source inspection for Erlotinib conformer validation: raw SDF structures/raw/erlotinib_pubchem_cid176870_3d.sdf blob a46925eb85ef3dd161a8be18b91ba82aaa6e742c; prepared MOL structures/prepared/erlotinib_mmff94_prep_v01.mol blob b78e0d9a779d26c6e6f5f784fa71f93fbacce0c3; accepted XYZ structures/accepted/erlotinib_b3lyp_accepted.xyz blob 7a376d9c51cfd8457abdd938e24eaeefc3d57a2f. Raw and prepared V2000 records each contain 52 atoms, 54 bonds, identical indexed elements and bond orders; accepted XYZ has identical indexed elements, and radius-based connectivity check (C .76/H .31/N .71/O .66 A, sum + .45 A, distance > .4 A) yields 54 matching edges, no extra/missing edges, listed bond lengths 1.0105668–1.5299815 A. Supports identity mapping, not independent proof of bond orders from XYZ or distinguishability of symmetry-equivalent H atoms. Use chemically sanitized SDF/MOL bond orders, retain accepted XYZ atom ordering. Actual local RDKit identity/MMFF parameter/coordinate validation and candidate generation pending.
- Gefitinib jobs 387325/387326/387327 last observed pending at Entry 115; no fresh queue observation in this transcript. Production checkout remains pinned to 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5; do not sync or change production files during active jobs. No new quantum jobs or completed ledger rows; last count 38. Continue parallel validation under A01.


### Entry 117 — 2026-12-06 — Erlotinib RDKit source QC PASS; first Gefitinib terminal accounting
- User Magnolia transcript: RDKit 2026.09.2 in gqd-viz; sanitized raw/prepared sources 52 atoms, 54 bonds, C22H23N3O4, formal charge zero; canonical SMILES C#Cc1cccc(Nc2ncnc3cc(OCCOC)c(OCCOC)cc23)c1; RDKit rotatable bond count 10 (default definition); indexed element and bond-order checks PASS, no raw radical electrons, MMFF parameter availability for both sources, ETKDGv3 available. ERLOTINIB_CONFORMER_SOURCE_QC=PASS. Combined with Entry 116 repository graph reconciliation, source chemical identity/environment gate closed. Candidate-generation implementation, reference coordinate transfer and independent screening/deduplication still pending; no conformers or DFT jobs generated.
- Fresh user scheduler accounting: Gefitinib Flat 387325 RUNNING 15:27:16 node038; Slipped 387326 FAILED 08:44:41 exit 1:0 node038; Edge 387327 COMPLETED 15:01:08 exit 0:0 node033. Batch rows agree. Slipped failure cause UNCLASSIFIED pending actual log, summary, provenance and scheduler output; no chemical conclusion or retry released. Edge scheduler completion is not scientific acceptance; require normal termination, completed optimization, 384 finite positive frequencies, independent formula/charge/order/topology and archive/provenance checks. Flat remains active; production checkout pinned to 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5, no synchronization or running-file modifications. No new completed ledger entries yet; last recorded 38. Next read-only terminal evidence diagnosis and independent Edge checks, preserve both terminal attempts. Parallel A01 remains in force; SEP-003 physical archive gate closed, conformer sensitivity and Drive package closure pending.


### Entry 118 — 2026-12-06 — Gefitinib Edge numerical QC PASS; Slipped PCM inversion failure diagnosed
- User uploaded diagnostic transcript: Flat 387325 RUNNING 15:48:29 node038; Slipped 387326 FAILED 08:44:41 exit 1:0 node038; Edge 387327 COMPLETED 15:01:08 exit 0:0 node033. Both terminal runs Gaussian 16 C.02 AVX2, 16 cores/32 GB Gaussian, 64 GB Slurm, /local scratch, runtime and submitted Git 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5, dirty=true truthfully recorded. Wrapper SHA256 825dc472416dcfb5c618331e0a724fadad84c1d922b635ebbb4de01f9c962fc7. Input digests match Entry 113. No production sync or modification while Flat active.
- Slipped-001: Gaussian exit 1, QC exit 2, abnormal termination, optimization incomplete, no frequencies/ZPE/Gibbs. Last reported SCF -4115.54779374 Ha is intermediate diagnostic evidence only. Immediate failure: Inv3 failed in PCMMkU, L502, first SCF cycle of failing step after ten matrix-inverse refinement iterations, then segmentation violation in scheduler output. Classified numerical PCM matrix inversion failure; root trigger (geometry/cavity conditioning or other numerical issue) not established; no evidence of Slurm OOM or explicit scratch-write error, MaxRSS 32821704K, /local 1.7T available and 1% inode use at startup (not continuous monitoring). Preserve failure; no claim about Slipped minimum or energy ranking. SHA256 log 4badacfd849ce0830493ebdbcbc08ee74cad182ec2b4b9b35b8e8f285d73751c; chk 17e7e5628a236b571da996e1613987e47b1d0646b881685cbbee0ec8a75565e9; prov 2f7f8c40daf659a59f2d32d25f6435efeefbc9ee9401752e74ffec9f787fd102; summary e59f007070f200d3ec1a04b6c789d65fbc98990a52c9d5552ee5293668a9e550. Log/chk/summary match recorded provenance. Next inspect energy/optimization history and last available geometries, distinguish last successful SCF from failing trial; assess solver-only or step-size recovery preserving SMD model and comparable method, no retry yet. New ID/input required; no solvent/cavity changes without explicit comparability evaluation.
- Edge-001: Gaussian exit 0, QC exit 0, normal termination, optimization completed. SCF -4115.50918632 Ha, ZPE .992940 Ha, Gibbs -4114.617304 Ha. Independent cclib confirms 130 atoms C77H42ClFN4O5, exact element order, neutral singlet, finite coordinates, 384 finite positive modes, 0 imaginary/zero modes, min 4.8001 max 3636.5082 cm^-1. O74-H75 1.035952118 A, H75-N83 1.596302058 A (starting 1.90 A, contraction .303697942 A). Supports retained localized contact, not proof of interaction strength. Soft mode qualifies harmonic thermochemistry. SHA256 log c29dc8286c21efbc51b55a59158717d209b35ca24894b5131f0329ba7c1a90c2; chk 7aab1f0d29d18eaa5ed51e69e2e207b6e8aed399063c104b3076e12cf7709b2e; prov 53f81726670a34041255bc808ececf17b8903f9dec48050307e259d57a993b86; summary 360e1e790ab5f37dca0db8668406a15e312c7ba5bc8227b37c46f82dc9b161f1. Log/chk/summary match recorded provenance. Slurm elapsed 15:01:08 vs Gaussian final printed elapsed 2:24:12.1 (do not conflate). Numerical identity/frequency gate closed; full final topology, precise byte inventory and ledger/archive reconciliation remain pending. No final scientific acceptance or downstream energetic release. No new completed ledger rows yet (38 last recorded). Parallel A01 and pending conformer/SEP-003 tasks unchanged.


### Entry 119 — 2026-12-06 — Gefitinib Edge structural acceptance; Slipped recovery source diagnosis
- User Magnolia transcript: Flat 387325 RUNNING 15:57:45 node038; Slipped 387326 FAILED 08:44:41 exit 1:0; Edge 387327 COMPLETED 15:01:08 exit 0:0. Edge cclib 122 geometry/SCF records, optdone=True; final topology PASS: carrier/drug indexed distance-inferred intrafragment graphs unchanged, no cross-fragment inferred bond. Heavy minimum 2.6320709001805027 A, all minimum H75-N83 1.596302058252448 A, core plane angle 88.20305922405565 deg, core center normal distance 1.5170217403173514 A, O74-H75 1.0359521181145388 A, O74-H75-N83 178.6160188275802 deg. Together with Entry 118 normal termination, 384 finite positive modes, zero imaginary, neutral singlet identity and matching provenance/log/chk digests, scientific disposition ACCEPTED_ADSORPTION_MINIMUM. Local physical terminal integrity verified; canonical optimized XYZ, exact provenance/summary and generated ledger/index registration pending; HOLD downstream until registration. No repeat or global-minimum/ranking claim.
- Exact bytes, all hashes unchanged from Entry 118: Edge log 15729383, chk 257822720, prov 1615, summary 903; Slipped log 3328976, chk 228372480, prov 1630, summary 1030. Preserve both attempts.
- Slipped 29 parsed frames and SCF energies, optdone absent. Frames 26/27/28 zero based retain indexed graphs/no cross bond; heavy minima 3.377738404/3.212141877/3.223619166 A, all minima 2.621137925/2.577229034/2.572733374 A, core angles 8.081150260/9.516667705/9.815297593 deg, normal center distances 3.883016234/3.627576339/3.603024844 A. Step 26 SCF -4115.37869762 after step 25 -4115.54819302 (excursion .16949540 Ha), max force 1.958599. Step 29 SCF -4115.54779374 Ha, max force .010662 vs .000015 target, max displacement .108217 vs .000060; subsequent PCM inversion failure. Intermediate energy not usable for adsorption ranking. Root trigger not established. Retained diagnostic numerical failure. Proposed recovery from last successfully evaluated geometry only after raw orientation/SCF association verified, fresh Hessian and smaller optimization step; same electronic method and SMD water, tight opt/freq, no cavity change. No blind checkpoint reuse, no retry released. Retrieve exact final Edge and candidate Slipped coordinates plus terminal metadata read-only from pinned checkout.
- run_notes.tsv records dispositions; run_log.tsv generated, not hand edited. Archive generator extended remotely for three v01 Gefitinib stems; local deployment/rebuild only after Flat terminal and evidence reconciliation. Last generated ledger count 38, two terminal records awaiting generation. A01 remains in force; conformer generation/SEP-003 final closure pending.


### Entry 120 — 2026-12-06 — Exact terminal geometry/metadata archive and Slipped-002 recovery input
- User transfer decoded in assistant workspace; all six original SHA256 and byte lengths verified, independently matched Git blob identities. Exact Edge optimized XYZ structures/optimized/cooh_gqd_c1_gefitinib_edge_b3lyp_optfreq_v01.xyz: 6941 bytes, SHA256 f2e530b8be0c2d4ad0436dc77d335060c2f1ae85e1fa9881d7fbb969d5e708ef. Exact Slipped diagnostic recovery XYZ structures/recovery/gefitinib_slipped_recovery_seed_v01.xyz: 7026 bytes, SHA256 45df4a171e721b0c9b7d64c9d511769e96d1f0965e786a0b562728ccbb1dcb45. Both terminal original prov and summary files archived byte-identical; hashes/lengths Entries 118–119. Slipped frame 28 associated with raw orientation line 46826, SCF line 47169 -4115.54779374 Ha; raw vs parsed pairwise max error 0.0 A. Later orientation line 48284 explicitly excluded. Seed is nonstationary diagnostic intermediate, not accepted minimum. Flat 387325 RUNNING 16:45:56 node038 at user snapshot; Slipped failed/Edge completed unchanged.
- Prepared canonical B3LYP-COOH-GQD-GEFITINIB-SLIPPED-002 input calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v02.com, input SHA256 c3f10fbe54c59423600a3e0382138b9e9424ae6494ac453a9d257cc2b0ddbf63, blob 03f80198215eef033c91ea0aeeef9dff95a68c96. Exact 130 seed coordinate lines retained. Fresh CalcFC, tight, 200 cycles, MaxStep=10 (reduced initial trust radius; not guarantee of a hard Cartesian displacement bound). Numerical-only intervention: same functional, dispersion, basis, SMD water, grid, symmetry setting, charge/multiplicity, opt/freq; no PCM cavity/solver or SCF algorithm change yet. New checkpoint v02, no oldchk/restart. This is the selected first bounded recovery intervention; failure trigger remains uncertain and success not assured. Actual independent preflight and submission pending. Separate pinned detached worktree for recovery deployment while Flat active; original production checkout remains unchanged. Reconcile outputs back to main only when terminal, verify hashes and avoid overwrite. No new job submitted here.
- Archive generator extended for Slipped v02. Exact terminal metadata now canonical; generated run_log/archive manifest remain unchanged pending actual local regeneration when safe. Edge remains ACCEPTED_ADSORPTION_MINIMUM, downstream hold until ledger/index reconciliation; last generated ledger 38. No scope changes. Conformer workstream and SEP-003 final release pending.


### Entry 121 — 2026-12-06 — Gefitinib Slipped-002 submitted; bounded conformer screening implementation
- User Magnolia transcript confirms predecessor 387326 FAILED, original checkout pinned 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5 preserved, separate detached recovery worktree /ddnlus/r2751/gqd-gefitinib-slipped-002 at 0356588d0d8c67e412a52dfa3246b1406026305b. Seed/input/wrapper SHA256, coordinate identity, independent input QC and collision checks PASS. Slipped-002 job 387497 acknowledged by Slurm, defq PD reason None at snapshot. Receipt /ddnlus/r2751/gqd-submission-receipts/GEF-SLIPPED-002. Flat 387325 RUNNING 16:57:52 node038. Edge accepted, downstream canonical generated ledger/archive integration pending. Do not resubmit, change either active checkout or copy outputs before terminal accounting. No new generated ledger rows (38 last recorded). Recovery settings not guaranteed to resolve PCM failure.
- Implemented bounded Erlotinib screening scripts/screen_erlotinib_conformers_v01.py (blob d9e6b6a3b1e36dc6213b2e7458e12ccf4c1c71e7); local runtime untested. Uses pinned immutable source blobs, sanitized indexed graph, explicit identity atom mapping, accepted reference XYZ preserved unchanged, ETKDGv3 50 requested seed 20261206 one thread no pruning, MMFF94 max 1000 iterations, eligibility finite/converged/exact inferred graph. Proper-rotation heavy RMSD over graph automorphisms and all heavy-neighbor torsions around RDKit rotatable SMARTS bonds; duplicate only when same symmetry map satisfies both RMSD <=0.50 A and max periodic torsion difference <=30 deg. Greedy MMFF-energy-ranked representatives, at most three nonreference candidates; sensitivity .35 A/20 deg and .75 A/45 deg. No energy-based proof or exhaustive coverage. Actual embedding count, failed candidates, SDF, mapping, comparison records, selected XYZ and manifest retained in separate outside-production package. No DFT input or submission. Candidate QC/visual review and sensitivity interpretation required before release. A01 parallel execution continues, SEP-003 final closure pending.


### Entry 122 — 2026-12-06 — Erlotinib bounded conformer screening completed; independent review pending
- User Magnolia transcript: screening script blob d9e6b6a3b1e36dc6213b2e7458e12ccf4c1c71e7 identity/syntax PASS; 50 requested/50 embedded/50 eligible. One heavy graph symmetry map, 14 enumerated torsions. At all three RMSD/torsion thresholds (.35 A/20 deg, .50 A/30 deg, .75 A/45 deg), 49 representatives and identical selected IDs 46,40,38. MMFF94 energies 52.934581967520636,53.91923415488057,56.21679877353684 kcal/mol; reference RMSD 2.295702147527214,2.2544791747015767,1.9989268563305251 A; max periodic torsion difference 121.22363777330244,133.70993756362967,161.82817672152086 deg. No DFT acceptance or adsorption inference; high representative count warrants independent review. No reference modification or new Gaussian submission. Both production checkouts preserved. Flat 387325 RUNNING 17:45:25 node038; Slipped-002 387497 RUNNING 00:47:32 node027 at snapshot.
- Package /ddnlus/r2751/gqd-validation/ERL-CONFORMER-SCREEN-001 SHA256: atom_map.tsv 36a01a005bb6414c3899dedbf853f6696a59904224d369e614bad9e730fe7e0a; candidate_038.xyz 5020f7b6b1180ef315feebee49d86825e5d1ac0449f3a79913f9f8a92288afa6; candidate_040.xyz 77597fda8037e07b98ac6d4c3e12495efb2943f5eea484b0ce610bd44df1830f; candidate_046.xyz d1da04e3583ce9c65a237c4507d7d63ea5f5112c1c5fd6a34b15d7eaf19857f1; embedded_and_screened.sdf d7e388bfa75b55bfb802fd99b5971aa60f4305070ab8adf7a1e09006cdff0089; manifest.json 651ba3e9c28a5f7c3df6fd4bf91db5299b8a18a4df1e29f7db7ff01cdee84e7b; reference.xyz d203adfb4d245f8ef5e9a33248612e348e64ad49f5b1673711fec87cc68c939a; screening.json e912cb1d35d556ef96a663f55208037a5340e2a794cc65db67ac9dfe25818920. User-reported hashes; actual bytes not yet transferred. Preserve full ensemble outside active checkout.
- Added independent read-only auditor scripts/audit_erlotinib_conformer_screen_v01.py blob e9566fbf9f89750623aa0709c559e623dc274e61: package/source hash reconciliation, all 50 archived SDF records and chemical identity, MMFF energy re-evaluation without minimization, independent RDKit AlignMol/dihedral comparisons, rerun selection logic on rounded saved SDFs, exact selected XYZ identity and mutual distinctness, compact candidate review transfer. Chosen rounding tolerances .05 kcal/mol, .001 A and .1 deg; selected exact reference tolerances 1e-6 A and 1e-4 deg; no rerun embedding. Runtime untested. Candidate visual review and DFT release pending. SEP-003 final closure open; generated quantum ledger remains 38. No changes to active production inputs.


### Entry 123 — 2026-12-06 — Independent Erlotinib candidate review PASS; exact archive and bounded DFT inputs prepared
- User Magnolia independent audit identity/syntax/runtime PASS: all 8 original file hashes and all 50 archived SDF identities, MMFF eligibility, independent RDKit alignment/dihedral calculations, selection and XYZ/SDF lineage verified. RDKit 2026.09.2, audit script SHA256 fd0f700dbe7c57aa248d5d85014a2952b7e373717cca455b2254bd103961f946. Max SDF rounding differences energy 6.486548743822595e-05 kcal/mol, RMSD 3.291776359581659e-05 A, torsion .013827706102063075 deg. At all 3 thresholds 49 representatives; candidate 29 duplicates 31 under primary rule. Exact reference RMSD/torsion: 46 2.2957021472842145 A/121.22363809692432 deg; 40 2.2544791742414794/133.7099372462152; 38 1.9989268572293353/161.82817626184263. Mutual 46:40 1.3669099703750636 A/122.54169985199144 deg; 46:38 2.0118932601449644/175.63068750691286; 40:38 2.006852097133562/172.37046903625009. Both active checkouts preserved; Flat 387325 RUNNING 18:01:17 node038, Slipped-002 387497 RUNNING 01:03:24 node027 at captured snapshot.
- Six exact transferred files decoded with byte count/SHA256 independently verified and corresponding Git blob identities; canonical structures/conformers/ERL-CONFORMER-SCREEN-001/ contains candidate_046/040/038.xyz (2777 bytes each; original hashes Entry 122), atom_map.tsv (618), manifest.json (3396), independent_audit.json (2269, SHA256 e6c184e0f362d77d20db5c5c1f1e509b34b0e9e7eb7bd4fdff5d75f5c822d05b). Original manifest references full package on Magnolia; embedded_and_screened.sdf (359825 bytes) and screening.json (128826) remain there, not claimed transferred; immutable accepted reference already canonical. Review from actual checksum-verified XYZs including reference, all 54 inferred indexed edges independently match, proper rotation ten-atom quinazoline alignment, matched scale face-on/70-degree oblique. FIG-P1-ERL-CONF-001 research visual PASS, figure SHA256 5237cc479fb8e4df8fc2301879c4a91a7eb083a979b3e21bce10374e290b63ce, renderer SHA256 8398f99993e85d451c56b92adaa527952488e33c15f3d0d7ea346907e2df2fd2, local conversation artifacts not Git binary archive. Embedded in live DWSI, readback heading h.ao7l2a3gyc2q, 8 inline images/3 tables preserved; rendered Docs page fit not verified. Candidate visual distinction in flexible ether chain and aryl conformations; no claim distinct DFT basins or exhaustive sampling.
- Three bounded isolated opt/freq inputs prepared under authorized A01: B3LYP-ERLOTINIB-CONF-ALT-001/002/003 correspond 046/040/038 respectively. Exact coordinate records and unique v01 checkpoints; 0 1; 16 cores/32 GB Gaussian, existing 64 GB/48h wrapper. Reference input erlotinib_b3lyp_optfreq_v01.com blob e96d567109e8beb0cb97f8c2782ca600349a26cb has #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check. Alternatives retain same route except explicit Cartesian coordinates remove geom=check and oldchk; no addition of tight/grid/NoSymm controls that change reference numerical settings. Reference thermochemistry T/P and successful opt/freq must be verified from logs before Gibbs comparison; 150 finite positive modes, graph/identity and archive gates required, deduplicate resulting minima vs reference and each other before inference. Input blobs 58d432bb1f079aec6fffb801377ed256f43faa15, 886d0e48bd9f38da5dfd5b4e50169ab84fda8c75, e0a547f5d3cde6859f9c3f1bbeda1e144c7fa6db. Archive generator updated for these names. Actual local input preflight and submissions pending; no new jobs or generated ledger rows (38). Separate pinned worktree required, no modification of original/recovery production. Preserve accepted reference and all prior results. SEP-003 final closure remains pending.


### Entry 124 — 2026-12-06 — Three bounded Erlotinib alternative DFT jobs submitted; SEP-003 core transfer index prepared
- User Magnolia transcript: detached validation worktree /ddnlus/r2751/gqd-erlotinib-conformer-dft pinned 189b8b8464988b583e3996622886c4bc3197d870; all three independent input preflights, wrapper SHA256, output collision and preservation of original/recovery/validation checkout HEADs PASS. ALT-001 candidate 046 job 387583 SHA256 5d479888cad4fc9a04588ee6e80f38bb4b894f06d02223f1ef73a6cfdd6e30f1; ALT-002 candidate 040 job 387584 SHA256 59e2ee6a55d576b874c9f335afbfc7f0bc9c9207c497fe5f93b3795d67ca665c; ALT-003 candidate 038 job 387585 SHA256 19b26f5db6f9738d93b36da29df52628ed9dc2898f063fb38aca288ba58cbee9. Receipt /ddnlus/r2751/gqd-submission-receipts/ERL-CONFORMER-DFT-001; ERLOTINIB_THREE_CONFORMER_SUBMISSION=PASS. Queue snapshot defq: 387583 R node058 0:00; 387584 PD None; 387585 PD Priority; Gefitinib Flat 387325 R node038 19:08:34, Slipped-002 387497 R node027 02:10:41. Five active jobs, three R/two PD. No duplicate submission, no sync/modification of active worktrees; runtime provenance and all acceptance checks pending. No new accepted DFT minima or generated ledger entries (38 last recorded).
- Prepared docs/SEP-003_core_quantum_archive.tsv as exact subset of canonical archive_manifest.tsv at 189b8b8464988b583e3996622886c4bc3197d870: 34 entries/13 accepted core runs/4166403508 bytes, all previously physically verified Entry 116; 14 logs totaling 42987805 bytes, including byte-identical Erlotinib reference log alias. Index is a compact transfer/control reference, not a new archive verification or evidence of Drive upload. Original archive remains immutable. Next verify reference Gaussian log route, thermochemistry T/P and 150 positive modes; fresh read-only scheduler accounting. For SEP-003 committee package prioritize indexed logs and compact evidence; actual staging/Drive population remains pending, no automatic bulk checkpoint upload. Bounded quantum comparison and final SEP-003 closure pending.


### Entry 125 — 2026-12-06 — Erlotinib accepted thermochemistry reference QC PASS; all five jobs running
- User Magnolia transcript confirms all three checkout HEADs preserved. Accepted original reference log archive/logs/erlotinib_b3lyp_optfreq_v01.run001.log SHA256 042787f2a35a5ff283eafb0d8fab152d3fcb02d8c123780b26f8358f4a7698a4 matches canonical archive and ledger. Raw route lines 87–88: #p opt freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) geom=check. Raw log lines 21002/21103/21106/21110 report 298.150 K, 1.00000 atm, ZPE .420518 Ha, thermal Gibbs correction .359949 Ha, Gibbs -1317.040903 Ha; optimization completed and normal termination markers including final normal termination line 24152. Independent cclib confirms C22H23N3O4, 52 atoms, neutral singlet, optdone=True, 150 finite positive modes, 0 imaginary, min 14.3361 cm^-1, temperature 298.15 K, pressure 1 atm, Gibbs -1317.040903 Ha. REFERENCE_IDENTITY_FREQUENCY_QC=PASS. SCF -1317.40085224 Ha from existing accepted ledger (not freshly parsed in this check). Reference thermochemistry gate CLOSED; no repeat or reference replacement. Harmonic low-frequency sensitivity acknowledged; confirm actual alternative routes/T/P, convergence, identity and graph, frequency QC and post-DFT structural deduplication before relative Gibbs interpretation. No alternative accepted yet.
- Fresh scheduler snapshot: 387325 Gefitinib Flat RUNNING 19:21:05 node038; 387497 Slipped-002 RUNNING 02:23:12 node027; 387583 Erlotinib ALT-001 RUNNING 00:12:31 node058; 387584 ALT-002 RUNNING 00:12:29 node026; 387585 ALT-003 RUNNING 00:12:29 node026. All five running; all batch rows agree. All production worktrees remain pinned; no duplicate/restart, no local sync or output modification. Last generated ledger count 38. SEP-003 next stage: copy and verify the 14 accepted core Gaussian logs (42987805 bytes) using exact Entry 124 subset index to a fresh external staging directory; include compact reference documents and manifest; retain all 34 archive artifacts in place. Staging not yet performed, Drive mirror not populated by this checkpoint, final SEP-003 closure pending.

### Entry 126 — 2026-12-07 — Bounded Erlotinib terminal QC, SEP-003 staging and Gefitinib Slipped-002 failure reconciliation
- Evidence from user Magnolia transcripts at 07:39:46, 07:50:39 and 07:52:32 UTC. All three pinned checkout HEADs preserved (production 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5; Slipped-002 0356588d0d8c67e412a52dfa3246b1406026305b; conformer validation 189b8b8464988b583e3996622886c4bc3197d870). Main verified at parent 3095fd2c39a6b3e95993085ce8cbb3bc9e409b79 before this entry. Last scheduler snapshot Flat 387325 RUNNING 1-01:43:17, 48h limit; Slipped-002 387497 FAILED 1:0 08:42:56. Three ALT jobs terminal, no duplicate/restart. Flat last progress snapshot step 137/200, max force .001205 vs .000015, max displacement .036439 vs .000060; elevated convergence/cycle and runtime risk, no intervention authorized.
- SEP-003 physical archive 34/34 verified; staging actually completed after Entry 125, 13 core runs, 14 logs, 42987805 bytes, 21 package files, SEP003_CORE_STAGING_QC=PASS. /ddnlus/r2751/gqd-committee-staging/SEP-003-CORE-001/manifest.json SHA256 951071b2de29f1ef7514900c7c7ece721ddce17fb44bc36e2bcd7f146e7bf0d4. Later readback confirms 21 files, same manifest digest, NO_DUPLICATE_STAGING_DIR and three preserved HEADs. Staging gate closed; Drive transfer and verified package closure still pending. No duplicate staging.
- ALT-001 candidate 046 job 387583 COMPLETED 0:0 00:32:53 node058, Gaussian/QC exits 0/0; SCF -1317.39456286, G -1317.037448 Ha. ALT-002 candidate 040 job 387584 COMPLETED 0:0 01:33:03 node026, exits 0/0; SCF -1317.39242849, G -1317.035745 Ha. Both reference-matched B3LYP-D3(BJ)/6-31G(d,p), SMD water, 298.15 K/1 atm, neutral singlet C22H23N3O4 (52 atoms), element order and 54 inferred indexed edges match reference, opt complete, two normal terminations, 150 finite positive modes, zero imaginary. Lowest modes 11.7262 and 17.8888 cm^-1; six below 50 cm^-1 each. Heavy atom RMSD vs reference 2.5192 and 2.7158 A; mutual 1.6955 A, exceeding all screening RMSD cutoffs, consistent with distinct sampled minima under the existing conjunctive duplicate rule. Relative harmonic G vs -1317.040903 Ha reference +2.168 and +3.237 kcal/mol, provisional, low-frequency sensitivity acknowledged, not exhaustive/global ranking. Preserve accepted production reference; exact final geometry/terminal metadata registration and validation-only release pending.
- ALT-003 candidate 038 job 387585 FAILED 1:0 01:07:44 node026, exits 1/2; L502 Inv3 failed in PCMMkU after step 53, segmentation violation, intermediate SCF -1317.39514323 Ha, no completed optimization/frequencies/Gibbs. Last parsed connectivity matches reference but not a minimum. Retained diagnostic; no retry authorized. ALT output SHA256 001 2a6defafb8178d307d6f01119f6551ba27c9f7cb74b4aa2f104d992c4fce7ac5; 002 60c48d64db0ac6b3bc522af44c0b50abac0ee4796dbdbedef2fe7d461c58362e; 003 9b84959de1f0dc1e5b93c8e732d7f06b4fd19ae40968abcde7c325a5589d59ce. All output, input, checkpoint, wrapper and summary hashes matched reported provenance; current tracked status clean, input/wrapper match pinned Git bytes. Original provenance SHA256 001 3b60846a698177559095db3ddf2160eb377f9c33a43c445abe0d00ca05896be5; 002 ddc1ceb294d0165d77f575ee1afb40e89a47f03ecc114444ce22f069621e9c07; 003 a2c2dd07da79b85457a9da2cfde6efa4494ace07c37df3274fde4511dedf224a. Runtime dirty flags false/true/true respectively; current verification supports input integrity but does not reconstruct historical dirty contents. Preserve original provenance without rewriting flags.
- Slipped-002 job 387497 FAILED, Gaussian/QC exits 1/2, node027, pinned runtime commit clean. Route #p opt=(calcfc,tight,maxcycles=200,maxstep=10) freq B3LYP/6-31G(d,p) EmpiricalDispersion=GD3BJ SCRF=(SMD,Solvent=Water) Int=UltraFine NoSymm. 130 atoms, neutral singlet; step 25 max force .012321 and max displacement .692483, not converged; subsequent SCF line 42813 -4115.55977196 Ha, gradient followed by L103 Berny GEDIIS/GDIIS Linear angle in Tors, error line 42987. No opt completion/freq/Gibbs. Distinct failure from predecessor L502; no evidence for walltime or memory-limit failure. Input SHA256 c3f10fbe54c59423600a3e0382138b9e9424ae6494ac453a9d257cc2b0ddbf63, output ebcf1f80ecc0a2e21a2640afbc37589325a94df738648fb01154fc846d6a5774, checkpoint bc172f693076e099f52ec0d60111a435590d2a66be488e9f9ee4ff85087d078e, all three matched actual files. Summary reported 1e513ae1379cc92f361993e13c47a8c0b1df7b0641537b6a14be5fb4a314478b, actual summary hash and exact original metadata transfer pending. No scientific minimum. Proposed bounded Cartesian optimization intervention (same electronic method/SMD/acceptance thresholds) only after exact SCF-coordinate association and topology audit; no input/retry released.
- Record four new terminal observations in run_notes.tsv without overriding execution status. ALT-001/002 dispositions remain blank pending exact artifact registration; ALT-003/Slipped-002 retained diagnostic. Generated run_log.tsv and archive_manifest.tsv deliberately unchanged (38 quantum records, generated regeneration remains pending). Existing Gefitinib Edge acceptance and downstream hold preserved. Next one read-only exact metadata/geometry retrieval and registration, then bounded recovery decision; no fresh calculation, active worktree sync, scope change or accepted input replacement.

### Entry 127 — 2026-12-07 — Exact terminal artifact registration and Gefitinib pose convergence review
- Two transferred gzip packages independently decoded and SHA256 verified: 95e8b867188a6786e09d2032a17cd8a151a3d3e594b1d6e63cff830536309e95 (10 files), 36cb4de4126620a72ea8bc8e11ecc2224ad7760e784e9291f7ef95311bd61519 (2 files). All 12 per-file lengths and SHA256 verified in assistant workspace; Git blob SHA1 identities independently computed from exact bytes and matched remote created blobs. Four original provenance and four original summaries archived at original canonical paths; all four summary digests match respective provenance. Slipped-002 original prov SHA256 4802ef32882860c1ae467af8e6d65ab301bb0a93c37158c35123fe542e65fc48. Exact ALT-001/002 final parsed XYZs archived under structures/conformers/ERL-CONFORMER-DFT-001, SHA256 c177fef15e0a537522a3142869966c43f69224ba4f3ef9043ebea80334a4100c and a9593117d659032694353ba946429ebca09f3fdcdd843c6431835c3ef6172337. Raw logs/checkpoints remain in Magnolia pinned worktrees, previously verified there; generated ledger/archive manifest not yet rebuilt (38 quantum rows).
- Original Slipped-002 parser comparison HOLD (raw orientation line 42430 vs nearest parsed frame 24, max pairwise discrepancy .540545 A). Follow-up raw sequence confirms orientation 42430 then L502 entry 42653, SCF 42813 -4115.55977196 Ha, L502 exit 42818, Cartesian gradient 42979 then L103 Linear angle in Tors/error 42986/42987, no intervening orientation shown. This supports raw SCF-coordinate association; cclib trajectory mismatch remains a parser qualification, not claimed resolved. Exact diagnostic XYZ SHA256 8fbcfa686347d68d7684ef05bddd2cdd1b8ba1a6bb65141b7bf1ec7ae0fb7bec. Flat running snapshot orientation 224316, SCF 224651 -4115.56236898 Ha, gradient then step 142; later orientation 225885 excluded. SHA256 d237f81d129df0952b0ec664cb83bafb62aaa9ad2825e7736cf5695879addc3d. Both under structures/recovery/GEF-DIAGNOSTIC-001, explicitly nonstationary, not accepted inputs. Flat snapshot raw log was mutable; no whole-log digest claimed.
- Independent coordinate-based graph reconstruction (1.2 times sum of covalent radii, C .76/H .31/N .71/O .66/F .57/Cl 1.02 A) vs canonical initial Flat and Slipped indexed graph: exact element order, 130 atoms, C55H18O2 plus C22H24ClFN4O3, 151 inferred bonds, no missing/extra or interfragment covalent bonds. 54-carbon carrier plane and builder's indexed quinazoline core (complex atoms 83,84,92,93,94,95,96,97,98,100): Flat/Slipped angles 5.211859/7.205838 deg, normal separation 3.461993/3.414157 A, centroid lateral offset 2.573204/2.506724 A, min interfragment distance 2.706822/2.701297 A. Proper-rotation fixed-index 54-carbon carrier alignment RMSD .052138 A; drug heavy RMSD .351458 A, quinazoline .410858 A, core-centroid distance .400638 A. Slipped intermediate SCF +1.62965 kcal/mol vs Flat intermediate, not a binding or stationary energy comparison. Strong evidence of approach to similar basal adsorption region, not proof of same optimized minimum. Slipped O74-H75 .974168 A, H75-N83 6.168224 A, O-H-N angle 51.700998 deg (Edge 1.03595/1.59630 A/178.616 deg); max inferred bonded angle 130.839368 deg, atoms 99-82-98. No evidence for hypothesized near-linear COOH-to-N contact or ordinary covalent angle; Gaussian's actual failing redundant torsional definition not identified. No chemical cause assigned.
- Decision: defer Slipped-003 until Flat terminal evidence and pose comparison; do not spend another allocation on a possibly redundant configuration. Proposed Cartesian/CalcFC/Tight/MaxCycles=400/MaxStep=10 and 144h allocation remain unreleased and scheduler limits unverified; initial trust-radius reduction may mitigate erratic steps but cannot guarantee against PCM failure. If Flat hits cycle limit, inspect terminal checkpoint and actual route before new-ID tight continuation; no blind restart or weakening of thresholds. Latest 08:18:50 UTC job 387325 RUNNING 1-02:09:35, 48h limit; 387497 FAILED 1:0 08:42:56. Step 142 max force .000658 vs .000015, max displacement .042349 vs .000060; 200-cycle exhaustion a credible risk, no certain prediction. All existing checkouts remain unchanged by remote documentation.
- Bounded Erlotinib isolated validation scientific review: reference lowest among two converged alternatives; delta harmonic G +2.168/+3.237 kcal/mol and electronic E +3.947/+5.286. ALT-003 incomplete electronic E +3.582 relative to reference is diagnostic only; no inference about hypothetical final energy. ALT-001 meets predeclared <=+3 kcal/mol review trigger in validation protocol; review performed: no automatic adsorption expansion or reference replacement, preserve explicit limitation that isolated ranking cannot exclude competitive adsorption; defer any further adsorption sensitivity unless separately justified/authorized. Close new conformer computation at two distinct verified minima and one failure; no ALT-003 retry. Mark ALT-001/002 ACCEPTED_COMPARISON (validation only; downstream release held until archive/ledger reconciliation), ALT-003 retained diagnostic. No changes to accepted production reference.
- Deferred technical improvements: record default isolated-drug opt vs tight carrier/complex criteria under G6, keep method/criteria comparable within defined classes; apply same future quasi-RRHO sensitivity protocol to compared stationary structures before interpreting soft-mode-sensitive Gibbs differences (not performed, no replacement of harmonic values). Wrapper untracked outputs plausibly explain historical dirty flags; future tracked-status/diff-digest enhancement, no active wrapper modifications or retroactive metadata rewrite. SEP-003 Drive transfer still open. Next gate: Flat terminal evidence, then decide if Slipped needs any distinct recovery; prepare exact external archive/ledger reconciliation when safe. No new Gaussian submission, production scope change or downstream release.

### Entry 128 — 2026-12-07 — Flat-001 terminal evidence and bounded Flat-002 restart preparation
- User Magnolia accounting 23:21:28 UTC: 387325 FAILED 1:0 (34:06:55 of 48h), node038, batch MaxRSS 32830544K; 387497 FAILED unchanged. Flat-001 L9999 Number of steps exceeded NStep=200, end 2026-12-07 10:16:09 -06:00. Gaussian/QC exits 1/2, incomplete opt, no frequencies/Gibbs; last evaluated SCF -4115.56238695 Ha. Step 200 max force .000063 vs .000015, max displacement .000997 vs .000060; improved vs step142 .000658/.042349 but not converged. No walltime failure or new accepted minimum. Historical git_dirty/runtime_git_dirty true preserved; pinned HEAD 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5 and current tracked status clean. All five artifact SHA256 checks PASS; input/wrapper independently match pinned Git bytes. Input b34a70faf6de2dc6a7ecbd18a87d70ad2d466865ac4fe9bf95dc4d0269816e45; wrapper 825dc472416dcfb5c618331e0a724fadad84c1d922b635ebbb4de01f9c962fc7; log d31bd9a35a1a95964b106d4e921e41127880bd81d41d2f4a41d8bbe42d4b540e; checkpoint e33ac02a20e8649f9e8899f2be6e9330a71d6bc4a392a051c907d8ebc7896025 (228683776 bytes). Exact terminal prov 1615 bytes SHA256 b56248a25877d9a858eeebb4db7144ba489f6f141362f943a95d30ab1baacd4b and summary 963 bytes e3d314935a14d3bd3b7b8c9fdbb8242ba68d33e8fb25708ad1b9471def4ce4ce decoded from gzip package 9b0cc3ce0737cfee30b11b0d80efd227a7eecf2f13cc0dc6f60cb95629b43c4b; exact Git blob identities matched remote. Original raw log/checkpoint remain Magnolia.
- Geometry package 9c48e478c26cf7fb1548beb36c2f7e734fe940ed3f3a3c7e5bc662586f33d5f5 independently decoded, both per-file hashes matched. Slipped diagnostic identical to Entry127. Flat last evaluated geometry SHA256 1fc10e107b3fb421bfdea5a90e78aea22eb151990fe36f6ed5d1eb03387dfda1 (4961 bytes), raw orientation 315400 before L502 SCF 315708, gradient 315874 then step 200, subsequent orientation 317876 excluded; registered under structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_flat_387325_step200_diagnostic.xyz without replacing earlier snapshot. Diagnostic only, not necessarily identical to final checkpoint optimizer coordinates. Earlier pose comparison motivates prioritizing one basal recovery; Slipped-003 remains HOLD, no claim of stationary basin equivalence.
- Prepared new ID B3LYP-COOH-GQD-GEFITINIB-FLAT-002, input calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_flat_b3lyp_optrestart_v02.com. True Opt restart using %oldchk source and distinct %chk destination, #p Opt=(Restart,Tight,MaxCycles=400), no title/coordinates. Gaussian optimization restart documentation (https://github.com/wxyhgk/g16-docs/blob/main/md/part2/05_List_of_Gaussian_Keywords/05.58_Optimization.md, Restarting an Optimization) retrieves method/geometry from checkpoint and allows altered cycle cap; omit CalcFC intentionally to retain saved Hessian/history rather than recomputing. Expected original B3LYP/6-31G(d,p) GD3BJ SMD water UltraFine NoSymm, neutral singlet; must verify recovered actual route, optimizer state, criteria and source lineage from runtime log. 96h proposed within Magnolia login notice 168h maximum, 16 CPUs/32GB Gaussian/64GB Slurm unchanged. No automatic frequency completion assumption: require 384 finite positive modes and thermochemistry/opt convergence/topology/lineage before minimum acceptance; if restart does not perform frequency analysis, release separate new-ID matched frequency job only after successful optimization. Existing wrapper QC alone insufficient (can PASS with imag_freq NA). No change to wrapper now. Independent checkpoint readability/preflight and separate pinned checkout required before submission; formchk conversion is not proof of optimizer restart compatibility. Preserve original checkpoint and all prior worktrees. No submission performed here.
- Added archive manifest stem mapping for Flat-002, recorded predecessor failure in run_notes; generated run_log/archive_manifest unchanged (38 last recorded), archive reconciliation and SEP-003 Drive transfer pending. Next local checkpoint preflight, then controlled release. No scope expansion, no Slipped retry, no new accepted scientific result.
- Entry 128 follow-up before deployment: archive generator review found Gefitinib mappings in the run-suffixed fallback branch only. Added all five Gefitinib stem mappings to the unsuffixed current-file branch too. No generated ledger/manifest changed; local runtime validation and reconciliation still pending.

### Entry 129 — 2026-12-08 — Flat-002 checkpoint preflight and submission
- Separate detached recovery checkout /ddnlus/r2751/gqd-gefitinib-flat-002 at 47f37e6c2ea565e23a3ca659ff0939945b03eaec. Exact prepared input Git blob 92edc11edbeca23322b9d5a2ade423ed24d29d38; original and copied Flat-001 checkpoint SHA256 e33ac02a20e8649f9e8899f2be6e9330a71d6bc4a392a051c907d8ebc7896025 PASS before and after formchk on temporary copy. Gaussian C.02 formchk successfully reads G16 checkpoint: 130 atoms, charge 0, multiplicity 1, 1534 basis functions, 130 atomic numbers, 390 Cartesian coordinate values, Opt point 1 results array N=400, geometries and gradients N=78000 each. Saved optimization records present; optimizer restart compatibility and full indexed identity still to be verified from runtime evidence, not inferred solely from formchk. Prior three pins preserved: production 6f831589f9e13f458d2c1e23fc8ecc506fc26ed5, Slipped-002 0356588d0d8c67e412a52dfa3246b1406026305b, Erlotinib validation 189b8b8464988b583e3996622886c4bc3197d870. Tracked recovery status clean.
- B3LYP-COOH-GQD-GEFITINIB-FLAT-002 submitted exactly once per user terminal receipt, Slurm 388273, 2026-12-08T00:11:25+00:00; initial PD (None), defq, 96h, 16 CPUs, 64G allocated, Gaussian 32GB. Submission git_dirty=false. Input SHA256 39ffb398c4962b26489b1d25ecfafd6c13327b866c4367f3f3be7320b8626df7, old checkpoint digest matches predecessor. Original receipt /ddnlus/r2751/gqd-submission-receipts/GEF-FLAT-002/submission.txt. No duplicate submission, no active checkout synchronization. Runtime status not independently observed beyond user snapshot. Next gate: read-only scheduler/provenance/log check for actual restart, restored method B3LYP/6-31G(d,p) GD3BJ SMD water UltraFine NoSymm, Tight, cycle allowance and initial SCF/optimization progress. At terminal require full convergence, 384 finite positive modes and other acceptance gates; separate frequency job if needed. Slipped-003 deferred; no new minimum or downstream release. Generated run_log/archive_manifest unchanged; terminal artifact reconciliation and SEP-003 Drive transfer remain open.

### Entry 130 — 2026-12-08 — Flat-002 restart-state failure and coordinate-based recovery preparation
- Latest user runtime observation 00:14:54 UTC: job 388273 FAILED 1:0, 12 s, node058, runtime pin 47f37e6c2ea565e23a3ca659ff0939945b03eaec, submission/runtime dirty flags false, Gaussian/QC exits 1/2. Source checkpoint digest e33ac02a20e8649f9e8899f2be6e9330a71d6bc4a392a051c907d8ebc7896025 and input 39ffb398c4962b26489b1d25ecfafd6c13327b866c4367f3f3be7320b8626df7 match submission receipt. Reported output 4144857e659715eabd9d29369cc99299543a89f1655d2a9e0d754de876f2fed2, checkpoint d05273e0ca32b589f7bf565a0b742e55a65d23e7ba5cce410a4685270ce393ca, summary 837baf5a13c57d118681f34deaa3538313251acf43bbe5f7870db1d0457cef62; terminal exact byte transfer/checksum reconciliation pending.
- Gaussian copied old checkpoint and recovered Berny GEDIIS/GDIIS optimization history, original route/title, step 200/400 and previous nonconverged force/displacement .000063/.000997. Initial guess read followed by FileIO operation on non-existent file, IOper=2 IFilNo(1)=-755 Len=80658361, NtrErr Called from FileIO. No new SCF or completed optimization/frequency shown. Classify retained diagnostic restart-state/FileIO failure, exact internal missing dependency and root cause unresolved; not established infrastructure or PCM failure. No chemical conclusion. No retry of Opt=Restart, preserve all four prior worktrees and files.
- Prepare bounded fresh optimization B3LYP-COOH-GQD-GEFITINIB-FLAT-003, calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_flat_b3lyp_optfreq_v03.com, from exact canonical structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_flat_387325_step200_diagnostic.xyz, SHA256 1fc10e107b3fb421bfdea5a90e78aea22eb151990fe36f6ed5d1eb03387dfda1, Git blob b8a8de13215d4584aacb17400b00f2b68be37bc2. Independently checked current indexed seed against original Flat-001 input: 130 finite coordinates, exact element order, identical 151 inferred covalent edges using 1.2 sum of covalent radii, no interfragment edges. Explicit coordinate rows preserved. New optimizer and fresh SCF guess, no oldchk/Geom=Check/Guess=Read/Opt=Restart. Original electronic method B3LYP-D3(BJ)/6-31G(d,p), SMD water, UltraFine, NoSymm, neutral singlet; opt=(CalcFC,Tight,MaxCycles=400,MaxStep=10) freq; new initial Hessian, same redundant internal coordinate approach, reduced initial trust radius as precaution (not hard step bound), 16 CPUs 32GB Gaussian/64G Slurm, proposed 96h. New attempt begins at cycle 1 from late optimized geometry, not a continuation of old optimizer history. Release only after isolated checkout/input lineage and predecessor integrity checks, no submission yet. One bounded fresh attempt proposed; if unsuccessful reassess rather than blind retries. Slipped-003 remains HOLD; no acceptance or downstream release until full G0-G5/G7-G9 and 384 finite positive modes. Added archive generator mappings for Flat-003 in both branches; generated ledger/manifest unchanged, previous raw archive reconciliation pending.

### Entry 131 — 2026-12-08 — Flat-002 terminal registration and Flat-003 submission
- Flat-002 terminal artifact preflight six checksum passes (input, output, new and old checkpoints, wrapper, summary). Exact package b31e39f703f656e2f4da0d5af36921467e194e3d4d3c584d9cf9c57d480d1441 independently decoded and SHA256 verified; original provenance 1758 bytes SHA256 08d7c0e2b3443c1f18c255061da5a13864797c856215fa5ed571f3a27a8812bc; summary 698 bytes SHA256 837baf5a13c57d118681f34deaa3538313251acf43bbe5f7870db1d0457cef62. Exact Git blob identities independently computed and matched remote. Summary confirms SCF/Gibbs/imag_freq NA, opt NOT_COMPLETED, QC FAILED; no new evaluated energy. Raw log/checkpoint remain verified on Magnolia, not newly transferred to Git. Existing retained diagnostic disposition unchanged. Earlier read-only squeue for retired job 388273 returned Invalid job id; subsequent sacct confirms FAILED 1:0 12s. Not a new calculation failure.
- Fresh Flat-003 worktree /ddnlus/r2751/gqd-gefitinib-flat-003 pinned 5af7f45777ae54409cac4192a0035d79d3ded2e3. Input Git blob d33abb7139a4d98738e180b583491f1a3ec3c02b, SHA256 3e8c793bd300a4e344474d3f7f5dde684270ff7580f5136de4357e27355b3414. Exact Flat-001 step200 seed SHA256 1fc10e107b3fb421bfdea5a90e78aea22eb151990fe36f6ed5d1eb03387dfda1 verified; indexed coordinate equality, finite values and method preflight PASS; checkpoint dependency NONE. No output collision or duplicate submission detected. B3LYP-COOH-GQD-GEFITINIB-FLAT-003 submitted job 388306 at 2026-12-08T03:09:09+00:00, initial PD (None), defq, 96h, 16 CPUs, 64G Slurm/32GB Gaussian, submission git_dirty=false. Receipt path $HOME/gqd-submission-receipts/GEF-FLAT-003/submission.txt per submission script. No active checkout synchronization. Preserve all five worktrees. Runtime initialization, new SCF, Hessian, convergence and 384 finite positive modes pending. Slipped-003 remains deferred, no new scientific acceptance. Generated run_log/archive_manifest unchanged (38 last recorded); remaining raw archive/ledger reconciliation and SEP-003 Drive transfer open. Next gate: compact read-only initial SCF/optimizer evidence; no resubmit.

### Entry 132 — 2026-12-10 (UTC) — Gefitinib Flat-003 stationary-minimum acceptance and Slipped decision control
- Magnolia observation 2026-12-10T00:54:07Z: 388306 COMPLETED 0:0, elapsed 14:22:14 of 96h, node058, batch MaxRSS 31412332K. Runtime 5af7f45777ae54409cac4192a0035d79d3ded2e3, submission/runtime dirty=false, G16 C.02 AVX2, neutral singlet 130 atoms, 16 CPUs/32GB Gaussian/64GB allocation, no predecessor checkpoint dependency. Gaussian/QC exit 0/0, opt completed, two normal terminations (primary step 8/400, final linked step 1/2). First fresh SCF -4115.56238695 Ha reproduced predecessor step-200 energy to printed precision; final -4115.56238697 Ha. Last printed max force .000001 vs .000015, max displacement .000056 vs .000060, both YES. Final 384 finite positive frequencies, 0 imaginary, 0 zero/nonfinite, min 12.9283 max 3729.064 cm^-1, 9 modes below 50; T=298.15 K P=1 atm, ZPE .995008 Ha, thermal energy -4114.506100, H -4114.505156, G -4114.658899 Ha. Harmonic thermochemistry only; retain low-mode sensitivity for consistent quasi-RRHO, no binding/BSSE claim.
- All five Magnolia checksums PASS: input 3e8c793bd300a4e344474d3f7f5dde684270ff7580f5136de4357e27355b3414, output 778bc2a0ffd6fbe7a13aa3fa3a12c819e7302f3912976a56672893046a293508, checkpoint 3009a6679e8f4a6d7f5838214939a77a97186476841630b0a6ae956384288f8a, wrapper 825dc472416dcfb5c618331e0a724fadad84c1d922b635ebbb4de01f9c962fc7, summary 29ef4f12d4af1d0c0c5cfc4b96853a60b9f12608dbb4a88d430e1b2da8771610. Exact gzip package 5039 bytes SHA256 5b5a716d35b9572cc72759220d765fd392f45651f952575dbed8bf90cb2461c0 independently decoded and verified against all lengths/digests. Prov 1629 bytes SHA256 8ce7f126b19862d13c04bce558f9440ca68b7eeefb555eb2232e1cb2689e0584, summary 914 bytes, final evaluated XYZ 5151 bytes SHA256 bd7c9ee26911f484482a272a3e2cc91a4d015431235d660f04465b03b7066136, orientation line 17234 associated final SCF line 17485 per user extraction, registered at structures/optimized/cooh_gqd_c1_gefitinib_flat_b3lyp_optfreq_v03.xyz. Exact Git blobs independently verified; no raw log/checkpoint transfer claimed.
- Independent local Python coordinate audit against verified Flat-001 step-200 and Slipped-002 diagnostics: exact indexed element order, C77H42ClFN4O5 (130 atoms), identical 151 inferred covalent edges (1.2 times sum of covalent radii), no interfragment covalent edges. Carrier core atoms 1-54, drug quinazoline atoms 83,84,92,93,94,95,96,97,98,100. Final best-fit plane angle 5.208542 degrees, normal centroid separation 3.450815 A, lateral offset 2.579441 A, minimum interfragment contact 2.709827 A, carrier plane RMS .081419 A. Fixed-index proper Kabsch rotation of carrier core: seed-to-final core RMSD .000130 A, drug heavy .000739 A, quinazoline .000788 A; confirms same local geometry within printed precision, not global minimum. Slipped-002 diagnostic-to-final core .056036 A, drug heavy .394082 A, quinazoline .465983 A; consistent with nearby basal geometry, does NOT prove same stationary basin or establish a third minimum. Retain Flat lineage label despite lateral slip in final geometry.
- Disposition ACCEPTED_ADSORPTION_MINIMUM for Flat-003 on scientific QC, independent geometry/pose and verified per-run evidence; full project G8 archive inventory/ledger reconciliation remains HOLD for downstream release. Flat-001/002 retained diagnostic unchanged, Edge accepted unchanged; Slipped-001/002 remain nonstationary retained diagnostics. Recommend defer Slipped-003 submission while archive/ledger reconciliation completed, then explicit decision on independent Cartesian recovery if needed for pose completeness; cannot claim Slipped and Flat equivalence or all three minima, no automatic downstream release. No new job or active worktree change. Update scientific_evidence_register and run_notes; generated run_log and archive_manifest unchanged (38 last recorded); SEP-003 Drive transfer pending.

### Entry 133 — 2026-12-10 (UTC) — Phase I archive and ledger reconciliation

- RECONCILIATION-001 candidate PASS. Separate worktree: /ddnlus/r2751/gqd-phase1-reconcile-001. Base commit f3152b56d894d0c8b48bb031a6fe9103d94e4574.
- Preserved five original production/recovery worktrees. No active affected jobs detected; no new jobs submitted. Original artifacts retained without overwrite.
- Canonical generators regenerated run_log.tsv from 38 to 47 unique quantum records and archive_manifest.tsv from 102 to 120 unique physical files, totaling 7344044405 bytes.
- All source and copied artifact checksums PASS; archive verification PASS; zero unmapped source artifacts, duplicate run IDs, duplicate archive paths or unassigned archive files. Historical machine facts unchanged.
- Nine additional terminal runs incorporated: Gefitinib Edge-001, Flat-001/002/003, Slipped-001/002, and Erlotinib CONF-ALT-001/002/003. Existing scientific dispositions retained.
- run_log.tsv SHA256: 921d92646fb85bc805b65ff220adaa8d6ef206e3dfcdea986a7d6357ab925e20.
- archive_manifest.tsv SHA256: 9f4d3c8c4d22f8355689bfd4e9c0cb0d3a946b05fc1fbf22b143f4e8f9b341e6.
- Physical reconciliation complete. Canonical closure requires successful commit/push and remote verification. Google Drive archive mirroring and SEP-003 committee evidence transfer remain separate outstanding controls.
- Next scientific gate: bounded Gefitinib Slipped recovery decision. Flat-003 and Edge-001 accepted minima preserved. No Slipped-003 submission authorized by this entry.

### Entry 134 — 2026-12-12 (UTC) — Canonical reconciliation closure and bounded Slipped-003 release
- Entry 133 Magnolia local commit cd6a5f331a7a268ea416fb16f9f0ddeb67d86d70; HTTPS push failed authentication, no password accepted. Exact transfer package SHA256 65b718a9372d14ddc1301339055de149ffd94684eb5d177d520b90b6bc2dc9d0 (234828 compressed bytes) independently verified; all three original constituent SHA256 and Git blob identities verified. Canonical main d273faec56bdb316c1adb10468b3e863b35dd046, tree 461bbc7d3ff036ad7751d6047879539e11b132c7, exact files: LAB_JOURNAL.md blob 203fb569d1ea25fcfe78f2631f17e14b8747ff03; run_log.tsv blob f1d7ed596b9c06609aa009ac31ab00931af10577; archive_manifest.tsv blob 4c50a0eb0528d86015b9459a9f688d2894e9afef. Remote readback PASS. Local and canonical commits intentionally differ; preserve reconciliation worktree and 120-file physical archive, no forced synchronization. Gate A closed: 47 quantum records, 120 inventoried artifacts, 7344044405 bytes. Drive mirror and SEP-003 remain separate.
- Gate B decision: one bounded independent Cartesian Opt+Freq recovery from retained nonstationary Slipped-002 last evaluated geometry (job 387497, orientation line 42430, SCF line 42813, -4115.55977196 Ha; prior Berny L103 Linear angle in Tors failure). No claim of equivalent minimum from diagnostic RMSD alone. Preserve the Flat-003 and Edge-001 accepted minima. Seed structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_slipped_002_diagnostic.xyz SHA256 8fbcfa686347d68d7684ef05bddd2cdd1b8ba1a6bb65141b7bf1ec7ae0fb7bec, Git blob 805a80e7e73005462aae757043259c941dfc2da6. Exact 130 coordinate rows transferred with indexed elements preserved; independent comparison to Slipped-002 input confirms 151 inferred edges (1.2 times sum radii), no interfragment covalent edges, finite coordinates. Input calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v03.com, Git blob 5a2237d5bfbc76d26847029f787d6be408cd5ded. Neutral singlet. Fresh SCF, no %oldchk or restart/Guess=Read; Opt=(Cartesian,CalcFC,Tight,MaxCycles=400,MaxStep=10) Freq B3LYP/6-31G(d,p) GD3BJ SMD water Int=UltraFine NoSymm. Cartesian avoids the prior internal-coordinate representation failure but cannot guarantee convergence or eliminate PCM failures. MaxStep is optimizer control, not a guaranteed Cartesian displacement bound. Allocation 144h/16 CPUs/64G Slurm, 32GB Gaussian. Submit only after fresh scheduler collision, immutable output and exact seed/input preflight in separate detached worktree. No new job ID at release.
- Apply all applicable acceptance gates including frequency (384 finite positive modes), final topology, geometry, lineage, method and comparability. Compare any accepted Slipped stationary result against Flat using fixed-index carrier-core alignment, drug-heavy and quinazoline RMSD, plane geometry, electronic energy, frequency/thermochemistry; do not assert equivalence from energy or RMSD alone. If distinct characterize independently; if equivalent retain both lineages without double counting a basin; if failure/unresolved preserve evidence and stop automatic recovery, document limitation before downstream release. No Flat-004. No new global-minimum claim. Archive generator mapping added for Slipped-003 in both naming branches; generated ledger/manifest unchanged pending terminal evidence.

### Entry 135 — 2026-12-12 (UTC) — Slipped-003 submission registration
- User-supplied Magnolia terminal receipt: 2026-12-12T02:45:21+00:00, Slurm job 393187, run B3LYP-COOH-GQD-GEFITINIB-SLIPPED-003, defq, 144h, 16 CPUs, 64G scheduler memory, 32GB Gaussian. Initial scheduler state PD (None), elapsed 0:00; runtime initialization and scientific QC not yet verified.
- Separate detached worktree /ddnlus/r2751/gqd-gefitinib-slipped-003 at 14174ed5ac4d68c6138040966c518dd89a28e95f; submission git_dirty=false. Input calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_slipped_b3lyp_optfreq_v03.com SHA256 c667dad8c38959d9862c2d54092b170ced08bffbe7d6096d1f998f91a9cdcd24, Git blob 5a2237d5bfbc76d26847029f787d6be408cd5ded. Seed structures/recovery/GEF-DIAGNOSTIC-001/gefitinib_slipped_002_diagnostic.xyz SHA256 8fbcfa686347d68d7684ef05bddd2cdd1b8ba1a6bb65141b7bf1ec7ae0fb7bec. Coordinate/method identity, Cartesian optimizer, no checkpoint dependency, duplicate and output collision preflight PASS. Receipt $HOME/gqd-submission-receipts/GEF-SLIPPED-003/submission.txt.
- Gate B bounded recovery submitted; no additional recovery authorized. Retain all seven worktrees; do not synchronize active checkout. Next observe runtime provenance and first SCF/optimization progress, then terminal scientific gates and basin comparison. Accepted Flat-003/Edge-001 unchanged; downstream Gefitinib release held. Generated quantum ledger and manifest remain at 47 records/120 files pending terminal evidence. SEP-003 transfer, Drive archive mirror and consistent quasi-RRHO protocol remain independent outstanding controls. No further jobs submitted by this registration.

### Entry 136 — 2026-12-18 (UTC) — SEP-003 core evidence transfer and integrated scientific closure
- User executed Woods direct shared-filesystem copy after aborted SSH IP host-key mismatch; original staging /ddnlus/r2751/gqd-committee-staging/SEP-003-CORE-001 preserved. WOODS_TRANSFER_QC=PASS and WINDOWS_TRANSFER_QC=PASS, 21/21 original byte-level SHA256 verifications; outer transfer inventory remains separate from 21-file package. Windows copy C:\GQD\COMMITTEE_TRANSFER_STAGING\gqd-transfer-SEP003-001\SEP-003-CORE-001. No duplicate staging or retransmission required.
- User confirmed Drive upload. Independent Drive folder traversal https://drive.google.com/drive/folders/1qZ-25ZI8yvvFSRq8BIDGflzAJfFBRkO0 established exact nested file set (14 logs, five documentation files, README, manifest). All 21 Drive-reported SHA256 and sizes equal the original manifest (20 listed files plus pinned manifest), zero mismatches, 43,035,925 total bytes; manifest SHA256 951071b2de29f1ef7514900c7c7ece721ddce17fb44bc36e2bcd7f146e7bf0d4, 3818 bytes; 14 logs total 42,987,805 bytes, all match current canonical archive_manifest.tsv. DRIVE_TRANSFER_QC=PASS. Per-file verification record docs/SEP-003_core_drive_verification.tsv. Provider metadata checked, not all bytes redownloaded/rehashed; source byte-level Woods/Windows checks separately observed. Preserve staging and uploaded manifest/status CORE_STAGING_ONLY as frozen historical snapshot.
- Integrated scientific disposition in docs/SEP-003_erlotinib_consolidation.md: SEP-003 CLOSED for accepted sampled-pose findings and verified core evidence package, not external committee submission. Entry 116 verified 34/34 full core artifacts (13 accepted runs, 4,166,403,508 bytes), original checkpoints retained on HPC. Entries 126–127 bounded conformer decision and Entries 133–134 canonical ledger/physical reconciliation now reflected in final consolidation. ALT-001/002 validation-only ACCEPTED_COMPARISON relative harmonic G +2.168/+3.237 kcal/mol and electronic +3.947/+5.286; ALT-001 triggers review, already resolved without automatic adsorption expansion or reference replacement. ALT-003 failed, retained diagnostic; no retry. Keep low-frequency/quasi-RRHO, limited pose/conformer coverage, approximate gas-phase CP applied to SMD and frozen-geometry M06-2X qualifications. Slipped nominally favored, basal pair near-degenerate, Edge less favorable in sampled evidence; no global minimum, binding free energy, release or biological inference.
- Current remote main pre-write 04447b8d5a5af064d47ec02312033dc2ecc8a413; verified unchanged 47 quantum ledger rows/120 archive files, all three ALT rows and six corresponding log/checkpoint entries present. Preserve existing README updates and HPC checkouts. No change to run_log.tsv, archive_manifest.tsv, any accepted result, Drive sharing or frozen files. No new job/recovery, no assumption about current job 393187 state: last user runtime snapshot 2026-12-12 02:50:34 UTC RUNNING with first SCF cycle 5, no completed SCF or stationary/frequency result. Get current read-only scheduler/terminal evidence before any Gefitinib decision.
- Remaining independent controls: full Drive archive mirror, consistent quasi-RRHO sensitivity, publication styling/FMO embeds and subsequent Gefitinib minimum/basin decision. Communicate completed SEP-003 checkpoint to Dissertation Progress workspace.

### Entry 137 — 2026-12-31 (UTC) — Slipped-003 terminal evidence and bounded Cartesian recovery disposition
- User terminal accounting 2026-12-30 19:21:58 UTC: Magnolia 393187 FAILED 1:0, node032, elapsed 2-21:55:37 of 6-00:00:00, batch MaxRSS 31417952K; Gaussian/QC exits 1/2, clean runtime pin 14174ed5ac4d68c6138040966c518dd89a28e95f. Actual specified neutral singlet 130-atom B3LYP-D3(BJ)/6-31G(d,p), SMD-water, UltraFine NoSymm, Cartesian CalcFC Tight MaxCycles=400 MaxStep=10. 400 SCF evaluations, geometry not completed, no stationary/frequency or normal-termination markers, L9999 cycle exhaustion, not walltime exhaustion. Last SCF -4115.55401755 Ha; no Gibbs/ZPE/frequency acceptance. No inferred precise numerical root cause beyond cycle limit and recurring optimizer behavior.
- 2026-12-31 04:35:23 UTC physical inventory: no active user scheduler jobs at observation; five provenance-linked file checksums PASS (input, log, checkpoint, summary, wrapper). Log 28229761 bytes SHA256 c1879c685f6c0e02a8c3a30819c9d079a8c62b4f5f3d05257e6a9ab1cf50ef90; checkpoint 223293440 bytes SHA256 30577765a6b9c907e0c0b4ed62f26f890764f69d65e1c3c8f1f984497e60a2b0. Original provenance and QC summary independently decoded from package GEF003-TERMINAL-DIAGNOSTIC-001 (9089 compressed bytes SHA256 6c3835dbfa21c0a5ab026f683e862af739c12e16d81994ac8498a208549965de); five per-file lengths/digests and independently computed Git blob identities verified; three diagnostic XYZ records under structures/recovery/GEF-DIAGNOSTIC-001, full raw output/checkpoint retained on Magnolia. Exact file hashes and source line associations in docs/gefitinib_slipped_003_diagnostic_review.md; raw association supported by reported extraction, full log not independently reread here.
- Independent coordinate audit PASS: exact 130 indexed elements C77H42ClFN4O5, 151 inferred edges same as accepted Flat-003 and Slipped-002 seed, zero missing/extra/interfragment inferred covalent edges. Fixed-index proper Kabsch on C1 core 1–54: step 389/396/400 drug-heavy RMSD to Flat-003 .024332/.024331/.039703 Å; quinazoline .020553/.020554/.041328 Å; core .008201/.008201/.029658 Å. Step 396 plane angle 5.112439 deg, normal separation 3.451277 Å, lateral offset 2.592903 Å; accepted Flat 5.208542/3.450815/2.579441. Steps 389/396 recurrence drug-heavy and all-atom RMSD 0.000003218/0.000003386 Å; same SCF -4115.56232508 Ha (+0.03884 kcal/mol diagnostic vs accepted Flat E), max force .000061 and displacement .006533 both fail Tight. Step 400 force .011406, displacement .049822; final intermediate +5.25189 kcal/mol vs Flat. Demonstrates recurring near-Flat geometry, not stationary basin equivalence/global coverage or binding/Gibbs ranking.
- Bounded recovery exhausted under Entry 134: Slipped-003 RETAINED_DIAGNOSTIC, no further automatic recovery, no Slipped-004/Flat-004. Preserve all prior lineages; Flat-003 and Edge-001 accepted minima unchanged. Recommend explicit two-minimum downstream release after generated archive/ledger reconciliation and researcher approval; unresolved Slipped pose disclosed, no new minimum or downstream authorization. No new jobs, no active worktree synchronization. Original 47-record/120-file generated ledger/manifest unchanged; expect 48/122 after actual incremental reconciliation (two additional physical raw artifacts). SEP-003 closed unchanged. Scientific register, run_notes, current status and detailed diagnostic review updated.

### Entry 138 — 2026-12-31 (UTC) — RECONCILIATION-002 physical archive and canonical generated ledger closure
- User terminal preflight 2026-12-31 17:27:50 UTC: no active user jobs at observation, detached reconciliation worktree /ddnlus/r2751/gqd-phase1-reconcile-002 pinned to 343bafa68da4ce043e39a7ed31bea7c7f7d1d619 (Entry 137). Prior reconciliation and recovery worktrees preserved; no production synchronization, no new calculation. Prior 120 physical artifacts copied into the separate worktree and two Slipped-003 raw artifacts incorporated without collision; both new source digests PASS.
- Canonical generators executed on Magnolia: 48 unique quantum records, 122 physical archive files totaling 7595567606 bytes. Archive verification PASS; uploaded transcript includes exactly 122 distinct PASS paths, matching the complete reconstructed canonical inventory. Independent historical row comparison confirms all previous 47 run records and 120 archive entries unchanged, no unassigned archive run IDs, no duplicates. Only additions: B3LYP-COOH-GQD-GEFITINIB-SLIPPED-003 (job 393187, FAILED, RETAINED_DIAGNOSTIC; last SCF -4115.55401755 Ha, Gibbs/imaginary frequencies NA), its 28229761-byte log and 223293440-byte checkpoint. No new accepted minimum.
- Magnolia generated run_log.tsv SHA256 dc7de2d8a672ef30ee6538c6e6de14f3df531bb29d7f73a291696f27566a1de3; archive_manifest.tsv SHA256 6e5aac8dc0cf364a4326b5d6e5ece664635c34fc59170036bd2915f28e96a3c2. Reconstructed exact candidate bytes locally from previously verified canonical records plus verified original Slipped-003 provenance, QC summary, run_notes and raw artifact identities; both independently computed SHA256 values exactly match actual Magnolia output. No separate transfer of the TSV bytes required; raw 122-file archive verification is user-executed HPC evidence, not remote download. Historical run_notes retained verbatim to preserve generated ledger identity. Physical archive and canonical generated inventory reconciliation CLOSED; full Drive mirror independent and still open.
- Retain Flat-003 and Edge-001 as accepted Gefitinib stationary minima, Slipped-001/002/003 as retained diagnostics; Entry 137 bounded recovery conclusion unchanged. No additional automatic recovery, no Slipped-004/Flat-004. Next gate is explicit researcher approval of two-minimum advancement, retaining all three starting-pose lineages and documenting unresolved Slipped; no downstream input release, BSSE/M06-2X submission, or drug advancement authorized by this archive closure alone. SEP-003 scientific/core evidence closure unchanged. No acceptance threshold, scope, or drug order change.

### Entry 139 — 2026-12-31 (UTC) — researcher-approved two-minimum Gefitinib energetic preparation
- Researcher explicitly approved the two-minimum advancement decision and controlled BSSE/M06-2X input preparation and preflight. Flat-003 (388306) and Edge-001 (387327) accepted minima retained; Slipped-001/002/003 retained diagnostic history, no independent third minimum, no formal equivalence/global coverage, no automatic recovery. Entry 138 reconciled physical archive/canonical ledger closed; SEP-003 remains CLOSED within defined scientific/core evidence scope. Preserve locked C1 and drug sequence.
- Pinned starting repository main cd6d6c44f41911a8c8515ce517bffc8206ce9adf. Prepared five uniquely named frozen-geometry single-point inputs: B3LYP-COOH-GQD-GEFITINIB-FLAT-BSSE-001 and EDGE-BSSE-001 (gas-phase B3LYP-D3(BJ)/6-31G(d,p) Counterpoise=2); M062X-GEFITINIB-001, M062X-COOH-GQD-GEFITINIB-FLAT-001 and EDGE-001 (M06-2X/6-311+G(d,p), SMD water, no extra dispersion). Match previously accepted Erlotinib validation routes; no Opt/Freq/checkpoint read. Gaussian 16 cores/32 GB, Slurm wrapper default 16 CPUs/64G/48 h. No actual job IDs, terminal evidence or submissions.
- Exact source and input hashes, run IDs, scheduler names and atom counts in calculations/phase1_dft/gefitinib_energetics_preflight.tsv. Independent standard-library static preflight PASS: all five exact Decimal coordinate and atom-order matches, accepted corrected C1 and isolated Gefitinib indexed topology (151 inferred complex edges, zero interfragment; 58 Gefitinib), 75/55 fragments and neutral-singlet charges, frozen geometry/method identity, unique checkpoints and no local output collision. Preserved wrapper and Entry 138 run_log.tsv/archive_manifest.tsv hashes and sizes/counts (48/122). Added five deterministic archive mappings for both current and run-suffixed files; synthetic 20-path mapping test PASS, altered-input hash rejection test PASS, wrapper/generator bash syntax PASS. Physical reference log QC and all registered Magnolia worktree/HPC scheduler collision checks pending.
- Candidate reuse of M062X-COOH-GQD-C1-001 (353011, -2257.21308993 Ha) accepted method-matched carrier reference. Exact existing input and summary hashes agree with runtime provenance; exact coordinates equal corrected C1-004 optimized geometry, log hash agrees across provenance/summary/ledger/manifest. Historical runtime_git_dirty=true preserved. Historical archived carrier checkpoint digest aa8e3a638bbb1aee84c7928a2b3eb6fd76000ccaea7717bbf538584022311379 differs from original runtime provenance e0364e309aa68fbcea63c4a84202f3e3e496f46e747faf764c6fab510715774b; cause unresolved, no checkpoint dependency for energy extraction or new inputs. Require physical original log checksum verification before reuse; do not rewrite historical metadata or rerun automatically.
- Documented controlled preparation and terminal acceptance in docs/gefitinib_energetics_preflight.md, Execution Plan v2.0 amendment A02, Scientific Status and evidence register. Gas-phase CP interaction must remain separate from SMD+gas-BSSE estimate; M06 electronic binding is not Gibbs or M06 BSSE corrected. No scientific claims beyond accepted sampled minima. Next gate: user-run clean pinned separate Magnolia worktree preflight, exact historical and active job-name collision checks and five physical accepted reference log hashes. Explicit separate submission authorization after preflight; no downstream drug advancement or ledger/manifest regeneration until actual terminal evidence. 

### Entry 140 — 2026-12-31 (UTC) — Magnolia Gefitinib energetic preflight PASS
- User-reported Magnolia observation at 19:08:12 UTC: no active user jobs. Fetched and deployed separate detached worktree /ddnlus/r2751/gqd-gefitinib-energetics-001 pinned d55dea3fd499ce4e200f8dbbfc94502f34c28b17 (Entry 139), clean tracked/untracked status at preflight. Prior recovery and reconciliation worktrees preserved; no production synchronization.
- DUPLICATE_JOB_QC=PASS; wrapper syntax and Python availability confirmed; all five independent static inputs PASS. Compared uploaded transcript against committed preflight manifest: five run IDs, atom counts, inferred-edge counts (151 each complex/58 isolated), and all five exact SHA256 values match. PHYSICAL_REFERENCE_LOG_QC=PASS for B3LYP-COOH-GQD-C1-004, B3LYP-GEFITINIB-001, B3LYP-COOH-GQD-GEFITINIB-FLAT-003, B3LYP-COOH-GQD-GEFITINIB-EDGE-001 and M062X-COOH-GQD-C1-001; verified by researcher-executed Magnolia script, not remote download. The accepted C1 M06 electronic reference -2257.21308993 Ha is released for method-matched electronic comparison after future calculation acceptance. Historical carrier checkpoint discrepancy remains retained and unused; cause unresolved.
- WORKTREE_OUTPUT_COLLISION_QC=PASS across registered worktrees; defq up, observed 21 idle nodes (availability snapshot, not allocation guarantee). Final clean worktree and empty user queue checks passed. GEFITINIB_ENERGETICS_PREFLIGHT=PASS; SUBMISSION=NOT_PERFORMED. No new job IDs, energies or scientific acceptance; preserve 48 terminal quantum records/122 archive files and SEP-003 CLOSED in defined scientific/core evidence scope. No additional automatic Slipped recovery, third minimum claim, scope expansion or next-drug release.
- Decision gate: five-run set is preflight-qualified and awaits explicit separate researcher submission authorization. Recheck scheduler and collision gates at submission, keep Entry 139 worktree pinned rather than updating it to this documentation commit. Use validated wrapper and preserve individual scheduler receipts; if partial submission occurs do not blindly rerun. Terminal scientific validation and actual archive/ledger reconciliation required before energetic interpretation or advancing.

### Entry 141 — 2027-01-01 (UTC) — Controlled Gefitinib energetic submission PASS
- Researcher explicitly authorized submission of all five preflight-qualified jobs following Entry 140. User-provided Magnolia transcript: final preflight at 02:49:02 UTC, clean detached production checkout /ddnlus/r2751/gqd-gefitinib-energetics-001 pinned d55dea3fd499ce4e200f8dbbfc94502f34c28b17; empty initial user queue, duplicate-job check, five physical reference logs, five inputs and registered-worktree output collision checks PASS. Existing wrapper (16 CPUs, 64G Slurm memory, 48 h walltime; input %mem=32GB; defq, one task/node). Slipped diagnostics and historical carrier checkpoint discrepancy retained; no old checkpoint dependency. No changes to the accepted geometries or input bytes.
- Slurm acknowledged all five jobs at 02:49:07 UTC: B3LYP-COOH-GQD-GEFITINIB-FLAT-BSSE-001 = 426545; B3LYP-COOH-GQD-GEFITINIB-EDGE-BSSE-001 = 426546; M062X-GEFITINIB-001 = 426547; M062X-COOH-GQD-GEFITINIB-FLAT-001 = 426548; M062X-COOH-GQD-GEFITINIB-EDGE-001 = 426549. All five PENDING at the immediate post-submission snapshot; Flat BSSE reason None, the other four Priority. JOBS_SUBMITTED=5 and GEFITINIB_ENERGETICS_SUBMISSION=PASS. Independently compared the five reported run IDs, scheduler names and full SHA256 values with the canonical Entry 139 manifest: exact match and five unique job IDs. Scheduler acknowledgment does not establish successful execution, convergence or scientific acceptance.
- Original submission receipts retained on Magnolia at /ddnlus/r2751/gqd-submission-receipts/GEF-ENERGETICS-001. Machine-readable submission inventory in calculations/phase1_dft/gefitinib_energetics_submission.tsv transcribes the reported receipt fields and queue snapshot (not independently downloaded original receipt bytes). No resubmission and no production worktree pull/checkout/cleanup; runtime-generated metadata may make the shared worktree dirty, which must be accurately retained in provenance. Preserve Entry 138 generated ledger/archive unchanged (48 terminal runs, 122 verified physical artifacts) until actual terminal evidence and independent QC. No new accepted energies, no Slipped job, no carrier rerun, no next-drug release; SEP-003 remains CLOSED within its defined scientific/core evidence scope.
- Next gate: monitor all five exact job IDs with squeue/sacct, capture terminal wrapper provenance, summary, raw logs and checkpoint digests, audit Counterpoise subcalculations and numerical correction consistency, M06-2X method/energy identity, then reconcile actual archive records and evaluate two-minimum energetics. Hold further advancement until scientific terminal acceptance.

### Entry 142 — 2027-01-01 (UTC) — Interim Gefitinib energetic execution checkpoint
- User-supplied Magnolia observation 03:17:37 UTC: 426545 Flat BSSE RUNNING 00:28:30 node059 (three SCFs reported); 426546 Edge BSSE COMPLETED 0:0, 00:14:54 node059; 426547 isolated Gefitinib M06-2X COMPLETED 0:0, 00:07:37 node059; 426548 Flat M06-2X RUNNING 00:28:29 node060; 426549 Edge M06-2X RUNNING 00:28:29 node060. All 48 h limits. Two terminal executions, three running. No resubmissions.
- Edge BSSE 426546: Gaussian exit 0, QC exit 0, normal termination, five RB3LYP SCFs -4115.46761241, -2257.81120815, -1857.63150585, -2257.80847271, -1857.62921369 Ha; Gaussian CP-corrected total -4115.462584799528 Ha, BSSE +0.005027609558 Ha, gas-phase raw -18.78 and corrected -15.62 kcal/mol. Preliminary arithmetic from printed SCFs independently reproduces BSSE +0.00502760 Ha (+3.15487 kcal/mol), raw -18.77885 and corrected -15.62399 kcal/mol, with agreement within printed precision, assuming first two monomer energies use ghost basis and final two isolated fragment basis (actual sequence to be checked from full log). No final acceptance prior to checksums, fragment/ghost sequence and exact terminal artifact QC.
- Isolated M06-2X 426547: Gaussian exit 0, QC exit 0, normal termination, SCF -1857.33642169 Ha. Candidate reference only pending terminal artifact/method identity. Both completed jobs and active Flat BSSE report runtime_git_dirty=false; active complex M06 jobs report runtime_git_dirty=true, all five runtime commits equal d55dea3fd499ce4e200f8dbbfc94502f34c28b17. Shared worktree generated metadata is a plausible reason but not asserted without inspection; preserve observed flags, verify tracked source identity and exact input/wrapper hashes, never clean/sync active checkout. 
- Interim observations only, not final results, no ledger/manifest changes (48/122). Keep SEP-003 closed within defined scope, no Slipped recovery or next-drug authorization. Next: read-only terminal artifact capture for completed jobs and continue monitoring others; independently validate all five before energetic comparison, archive/ledger reconciliation and subsequent scientific advancement.
