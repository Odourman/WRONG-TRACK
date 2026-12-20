#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)/src"
out="$(realpath -m "${1:?Pass a new output directory}")"
mkdir -p "$out"
for b in 0 1 2 3; do
  "${DASM:-dasm}" "$src/bank$b.asm" -f3 -I"$src/" -o"$out/bank$b.bin" -l"$out/bank$b.lst" -s"$out/bank$b.sym"
  test "$(wc -c < "$out/bank$b.bin")" -eq 4096
done
cat "$out"/bank{0,1,2,3}.bin > "$out/WRONG_TRACK_NTSC_F6.bin"
sha256sum "$out/WRONG_TRACK_NTSC_F6.bin"
