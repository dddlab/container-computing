#!/bin/bash

#SBATCH -J pytorch_matmul_scaling_test       # Job name
#SBATCH -o pytorch_matmul_scaling_test.%j    # stdout output file (%j is jobId)
#SBATCH -p h100                              # Queue name
#SBATCH -N 1                                 # Number of nodes requested
#SBATCH -n 1                                 # Number of mpi tasks requested
#SBATCH -t 00:15:00                          # Run time (hh:mm:ss)

set -eo pipefail

export OMP_NUM_THREADS=96

cd "$SCRATCH"

module purge
module load tacc-apptainer

SIF="${SIF:-pytorch.sif}"

if [[ ! -f "$SIF" ]]; then
  echo "=== building $SIF (first run only) ==="
  apptainer pull "$SIF" docker://nvcr.io/nvidia/pytorch:25.08-py3
fi

echo "### Using CPUs"
apptainer exec --nv "$SIF" python pytorch_matmul_scaling_test.py --no-gpu

echo "### Using GPUs"
apptainer exec --nv "$SIF" python pytorch_matmul_scaling_test.py
