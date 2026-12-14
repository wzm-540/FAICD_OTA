#!/bin/bash
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD/tmp" CDS_LOG_PATH="$PWD/logs"
mkdir -p logs tmp
exec virtuoso -log "$PWD/logs/interactive_$(date +%Y%m%d_%H%M%S).log"
