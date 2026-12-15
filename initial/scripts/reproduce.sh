#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
id=${1:-balanced}
case "$id" in real|balanced) ;; *) exit 2 ;; esac
name="${id}_$(date +%Y%m%d_%H%M%S)"
bash scripts/cad final_net
grep -q 'FAIC_OK' "$(ls -t logs/final_net*.log | head -1)"
python3 scripts/real.py "$name" "params/$id.txt"
python3 scripts/real_measure.py "$name" | tee "results/$name/metrics.txt"
