#!/usr/bin/env bash
set -euxo pipefail
profile="$1"
policy="$profile"; export WT_RESET=0
case "$profile" in
 pv-nine-reset) policy=pv-nine; export WT_RESET=1; n=14500;;
 pv-nine) n=14500;;
 strategic) n=8500;;
 cautious) n=12500;;
 random) n=18000;;
 *) exit 64;;
esac
export WT_AP=3 WT_G1=1 WT_FORECAST=1
mkdir -p results
(cd kit; sha256sum -c SHA256SUMS.txt)
chmod +x kit/pvprobe kit/pvfixtures
status=0
for V in B5 B6; do
 d="$PWD/results/$V";mkdir -p "$d";cp kit/"$V"/bank*.sym "$d/"
 export WT_AUDIO="$d/audio.u8"
 unset WT_REPLAY WT_VIDEO
 if [ "$V" = B6 ]; then export WT_REPLAY="$PWD/results/B5/$policy.inputs.bin";fi
 if [ "$profile" = pv-nine-reset ]; then export WT_VIDEO="$d/capture.rgb";fi
 set +e
 kit/pvprobe "$PWD/kit/$V/rom.bin" "$PWD/kit/$V/graphs.json" "$d" "$policy" "$n" >"$d/runtime.log" 2>&1
 rc=$?
 set -e
 echo "$rc" > "$d/exit-code.txt"
 if [ "$rc" != 0 ]; then status=1;fi
 if [ -s "$d/capture.rgb" ]; then
  python3 health/b6/recovery/media.py "$d"
 fi
done
python3 health/b6/recovery/compare.py results "$policy" "$profile" || status=1
exit "$status"
