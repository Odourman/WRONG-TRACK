#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p production/evidence
for b in 0 1 2 3; do
  dasm production/game.asm -DBANK=$b -f3 -oproduction/evidence/bank$b.bin -lproduction/evidence/bank$b.lst -sproduction/evidence/bank$b.sym
  dasm production/game.asm -DBANK=$b -f3 -oproduction/evidence/repeat$b.bin
  cmp production/evidence/bank$b.bin production/evidence/repeat$b.bin
  test "$(wc -c <production/evidence/bank$b.bin)" = 4096
done
cat production/evidence/bank{0,1,2,3}.bin >production/evidence/WRONG_TRACK_NTSC.bin
sha256sum production/evidence/WRONG_TRACK_NTSC.bin | tee production/evidence/SHA256.txt
cp production/evidence/bank0.sym production/evidence/hybrid.sym
