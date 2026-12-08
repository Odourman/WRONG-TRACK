#!/bin/bash
set -euo pipefail
W=/mnt/data/health_work
export PATH="$W/toolchain/kit/bin:$PATH" LD_LIBRARY_PATH="$W/toolchain/kit/lib:${LD_LIBRARY_PATH:-}" SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11
for v in B5 H1; do
 d="$W/results/stella_$v"; mkdir -p "$d"; export d v W
 xvfb-run -a -s '-screen 0 1024x768x24' bash -c '
 set -euo pipefail
 mkdir -p "$d/home"; export HOME="$d/home"
 stella -fullscreen 0 -video software -autopause 0 -bs F6 -format NTSC "$W/$v/production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin" >"$d/stella.log" 2>&1 & p=$!; trap "kill $p 2>/dev/null || true" EXIT
 sleep 2; w=$(xdotool search --onlyvisible --pid "$p" | tail -1); xdotool windowfocus "$w"
 capture(){ ffmpeg -y -hide_banner -loglevel error -f x11grab -video_size 1024x768 -i "$DISPLAY" -frames:v 1 -threads 1 "$d/$1.png"; }
 capture title; xdotool keydown space; sleep .2; xdotool keyup space; sleep 1; capture play1
 xdotool keydown Right; sleep 2; xdotool keyup Right; capture play3
 sleep 2; capture play5; xdotool key F2; sleep 1; capture reset; kill -0 "$p"
 '
done
