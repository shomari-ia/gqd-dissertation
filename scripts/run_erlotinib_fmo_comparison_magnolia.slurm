#!/bin/bash
#SBATCH --job-name=viz_erl_compare
#SBATCH --partition=defq
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=slurm-%x-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?}"
source "$HOME/.venvs/gqd-viz/bin/activate"
export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 scripts/render_erlotinib_fmo_comparison.py --outdir calculations/phase1_dft/descriptors/orbitals/visualizations/VIS-ERL-FMO-COMPARISON-001
