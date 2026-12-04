#!/bin/bash
#SBATCH --job-name=viz_erl_nci_cmp2
#SBATCH --partition=defq
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=00:15:00
#SBATCH --output=slurm-%x-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?}"
source "$HOME/.venvs/gqd-viz/bin/activate"
export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 scripts/render_erlotinib_nci_comparison_v02.py --outdir calculations/phase1_dft/descriptors/critic2/nci/visualizations/VIS-ERL-NCI-COMPARISON-002
