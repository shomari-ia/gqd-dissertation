#!/bin/bash
# One-time Gefitinib batch submission; persistent receipt prevents blind retries.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
test -z "$(git status --porcelain --untracked-files=no)"
test "$(git rev-parse 'stash@{0}')" = "458dbe613dc4c6c22771d0ac6287120f1bff1650"
python3 scripts/audit_gefitinib_production_inputs_v01.py
bash -n scripts/run_gaussian_magnolia.slurm
active="$(squeue -h -u "$USER")"
test -z "$active" || { echo "HOLD: active jobs; inspect before submission"; exit 1; }
commit="$(git rev-parse HEAD)"
dirty=false
if [[ -n "$(git status --porcelain)" ]]; then dirty=true; fi
receipt="$HOME/gqd-submission-receipts/GEF-OPT-FREQ-001"
mkdir -p "$(dirname "$receipt")"
mkdir "$receipt" || { echo "HOLD: receipt exists; reconcile scheduler, do not rerun"; exit 1; }
printf 'release_commit=%s\nsubmission_git_dirty=%s\nsubmitted_at=%s\n' "$commit" "$dirty" "$(date --iso-8601=seconds)" > "$receipt/context.txt"
printf 'run_id\tjob_name\tinput\tinput_sha256\tjob_id\n' > "$receipt/jobs.tsv"
for pose in flat slipped edge; do
    rid="B3LYP-COOH-GQD-GEFITINIB-${pose^^}-001"
    name="gef_${pose}_001"
    inp="calculations/phase1_dft/b3lyp/inputs/cooh_gqd_c1_gefitinib_${pose}_b3lyp_optfreq_v01.com"
    sha="$(sha256sum "$inp" | awk '{print $1}')"
    printf '%s\t%s\t%s\t%s\n' "$rid" "$name" "$inp" "$sha" >> "$receipt/intents.tsv"
    echo "SUBMITTING=$rid"
    raw="$(sbatch --parsable -J "$name" --export="ALL,RUN_ID=$rid,INPUT=$inp,GIT_COMMIT=$commit,GIT_DIRTY=$dirty" scripts/run_gaussian_magnolia.slurm)"
    printf '%s\t%s\t%s\t%s\t%s\n' "$rid" "$name" "$inp" "$sha" "$raw" >> "$receipt/jobs.tsv"
    [[ "$raw" =~ ^[0-9]+(\;[^[:space:]]+)?$ ]] || { echo "HOLD: unexpected sbatch response; reconcile receipt"; exit 1; }
    echo "SUBMITTED=$rid $raw"
done
echo "SUBMISSION_RECEIPT=$receipt"
cat "$receipt/jobs.tsv"
squeue -u "$USER"
echo "GEFITINIB_THREE_JOB_SUBMISSION=PASS"
