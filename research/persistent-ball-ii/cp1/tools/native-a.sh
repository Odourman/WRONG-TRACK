#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
out=$1
mkdir -p "$out"
core=$(cat ../wrong-freight/tools/core-path)
base="$root/../wt-motion-v/variants/G_MITT_GL_KNUT/build/WRONG_TRACK_NTSC_F6.bin"
for route in 1P_103-select 2P_41-live-reset max; do
 case "$route" in
  old) cp ../wt-motion-iv-ball/tape.tape "$out/$route.tape";;
  max) head -c 9000 ../wt-motion-v/capsule/tests/2-419-1-1.tape >"$out/$route.tape";;
  *) cp "../wt-motion-v/capsule/tests/$route.tape" "$out/$route.tape";;
 esac
 for v in G A_WIDTH_DISABLED A_WIDTH_CLEAR_DISABLED; do
  [ "$v" = G ] && rom="$base" || rom="$root/$v/build/WRONG_TRACK_NTSC_F6.bin"
  k=$(($(wc -c <"$out/$route.tape")/2))
  p="$out/$route.$v"
  WT_TIA=1 WT_BEAM_FROM=0 WT_KEEP=1,5,10,30,50,100,150,200,300,390,394,395,396,397,398,399,400,401,402,403,404,405,406,407,410,600,700,880,940,1100,1300,1450,1600,2000,2400,2600,3200,4000,4300 WT_PIXELS=1 WT_WAIT_PC=f15d WT_OS_PC=f2e6 /tmp/wt-motion-v-center/gopher-select "$rom" "$out/$route.tape" "$p.tsv" >"$p.gopher.json" 2>"$p.gopher.log" & gp=$!
  python3 tools/stella-hash.py "$core" "$rom" "$out/$route.tape" "$k" "$p.stella" >"$p.stella.log" 2>&1 & sp=$!
  wait "$gp"; wait "$sp"
 done
done
