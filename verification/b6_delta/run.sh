#!/bin/bash
set -euo pipefail
cd /mnt/data/b6verification
for v in B4 B5 B6; do
 d="$PWD/evidence/native/$v"; mkdir -p "$d/production"; cp kit/$v/{game.asm,tables.inc,graphs.json} "$d/production/"
 for i in 0 1 2 3; do (cd "$d"; "/mnt/data/b6verification/official/kit/bin/dasm" production/game.asm -f3 -obank$i.bin -lbank$i.lst -sbank$i.sym -DNTSC=1 -DBANK=$i -v0); done
 cat "$d"/bank{0,1,2,3}.bin > "$d/rom.bin"; cmp "$d/rom.bin" kit/$v/rom.bin; sha256sum "$d/rom.bin"
done
