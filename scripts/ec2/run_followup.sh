#!/bin/bash
set -eu
cd /home/ubuntu/iec-migration/campaign
test -f results/EC2Migration/linux01/restart/verified.json
test ! -e results/EC2Migration/linux-trajectory
mkdir results/EC2Migration/linux-trajectory
export IEC_PROFILE_RUN_DIR="$PWD/results/EC2Migration/linux-trajectory"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 RAYON_NUM_THREADS=1 POLARS_MAX_THREADS=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy PYTHONDONTWRITEBYTECODE=1 TOKENIZERS_PARALLELISM=false PYTHONHASHSEED=0
export PYTHONPATH="$PWD/scripts/continuation_study:$PWD/scripts/integrated:$PWD/scripts/lgp2:$PWD/scripts/lgp1:$PWD/scripts/dac2:$PWD/scripts/dac1:$PWD/scripts/ab3:$PWD/scripts/ab2:$PWD/scripts/ab1"
exec flock -n cache/IntegratedStudyCampaign/worker.lock ../runtime/bin/python scripts/ec2/closed_loop_check.py
