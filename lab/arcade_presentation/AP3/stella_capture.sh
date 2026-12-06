#!/bin/bash
set -euo pipefail
cd /mnt/data/wt_ap3
export PATH="/mnt/data/kit/kit/bin:$PATH" LD_LIBRARY_PATH=/mnt/data/kit/kit/lib SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=disk SDL_DISKAUDIOFILE="$PWD/evidence/stella_audio.raw"
export HOME="$PWD/stella_home"; mkdir -p "$HOME" evidence
stella -fullscreen 0 -vsync 1 -video software -autopause 0 -bs F6 -format NTSC -audio.enabled 1 "$PWD/AP3_NTSC.bin" >evidence/stella.log 2>&1 &
p=$!; trap 'kill $p 2>/dev/null || true; wait $p 2>/dev/null || true' EXIT
for i in $(seq 1 100); do w=$(xdotool search --onlyvisible --pid "$p" 2>/dev/null | tail -1 || true); [[ -n "$w" ]] && break; sleep .1; done
xdotool windowfocus "$w"; sleep 1
ffmpeg -v warning -y -f x11grab -window_id "$w" -framerate 60 -draw_mouse 0 -i "$DISPLAY" -t 25 -c:v libx264 -preset ultrafast -crf 15 -pix_fmt yuv420p evidence/stella_visual.mp4 >evidence/ffmpeg.log 2>&1 &
f=$!; sleep .6; xdotool keydown space; sleep .15; xdotool keyup space
sleep 14; /usr/bin/magick-im7.q16 import -window "$w" evidence/gameover_first.png
xdotool keydown space; sleep .18; xdotool keyup space; sleep .6
/usr/bin/magick-im7.q16 import -window "$w" evidence/restart.png
wait "$f"
