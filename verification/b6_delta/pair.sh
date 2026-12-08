#!/bin/bash
set -euo pipefail
cd /mnt/data/b6verification
policy=$1; n=$2; r="$PWD/evidence/$policy";mkdir -p "$r"
for v in B5 B6; do
 d="$r/$v";mkdir -p "$d";cp evidence/native/$v/bank*.sym "$d/"
 export WT_AP=3 WT_G1=1 WT_FORECAST=1 WT_AUDIO="$d/audio.u8" WT_RESET=0
 unset WT_REPLAY WT_VIDEO
 if [ "$v" = B6 ]; then export WT_REPLAY="$r/B5/$policy.inputs.bin";fi
 if [ "$policy" = balance-expert ] && [ "$v" = B6 ]; then export WT_VIDEO="$d/capture.rgb";fi
 set +e
 kit/pvprobe "$PWD/evidence/native/$v/rom.bin" "$PWD/kit/$v/graphs.json" "$d" "$policy" "$n" >"$d/runtime.log" 2>&1
 rc=$?;set -e;echo "$rc" >"$d/exit-code.txt";test "$rc" = 0
 done
