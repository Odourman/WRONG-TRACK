#!/usr/bin/env bash
# Run from a reconstructed reproduction folder containing A, REF, inputs and observer.
set -euo pipefail
export WT_TIA=1 WT_WAIT_PC=f162 WT_OS_PC=f5a6
: "${GOPHER_OBSERVER:?Set GOPHER_OBSERVER to the built observer executable}"
: "${ROM_A:?Set ROM_A to exact candidate BIN}"
: "${ROM_REF:?Set ROM_REF to exact frozen baseline BIN}"
mkdir -p native
for t in "$@"; do
  n="$(basename "$t" .tape)"
  for v in A REF; do
    p="native/GO-$v-$n"
    if test -s "$p.log.json"; then continue; fi
    if [[ "$v" == A ]]; then rom="$ROM_A"; else rom="$ROM_REF"; fi
    "$GOPHER_OBSERVER" "$rom" "$t" "$p.tsv" > "$p.log.json" 2> "$p.err"
  done
done
