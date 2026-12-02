#!/bin/bash
# One issue end to end. Usage: one.sh MODEL INSTANCE_ID
set -a; . /root/.docagent_env; set +a
B="/workspace/swebvenv/bin/python /workspace/DocAgent_main/experiments/paired_runs/bench.py"
M=/workspace/task2/$1/prepared/frozen.json; id=$2
echo "== controls $id $(date -u +%T)"; $B grade --manifest $M --workers 1 --instance-id $id --controls --route local
echo "== run $id $(date -u +%T)"; $B run --manifest $M --backend /workspace/task2/backend.$1.json --instance-id $id
echo "== grade $id $(date -u +%T)"; $B grade --manifest $M --workers 1 --instance-id $id --route local
echo "== done $id $(date -u +%T)"
