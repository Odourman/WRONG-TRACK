#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH=/mnt/data/wt-toolchain/kit/bin:$PATH LD_LIBRARY_PATH=/mnt/data/wt-toolchain/kit/lib
export HOME="$PWD/evidence_c/stella-home" SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=disk SDL_DISKAUDIOFILE="$PWD/evidence_c/stella_audio.raw"
mkdir -p "$HOME"
Xvfb :77 -screen 0 640x480x24 >evidence_c/xvfb.log 2>&1 & xp=$!; trap 'kill "$xp" ${sp:-} 2>/dev/null || true' EXIT
export DISPLAY=:77
sleep .4
stella -video software -fullscreen 0 -zoom 2 -sound 1 -audio.freq 44100 -bs F6 -format NTSC -exitlauncher 0 "$PWD/WRONG_TRACK_R1C_NTSC_F6.bin" >evidence_c/stella.log 2>&1 & sp=$!
sleep 1
win=$(xdotool search --name 'Stella' | head -1); xdotool windowfocus "$win"; xdotool keydown Down
ffmpeg -hide_banner -loglevel error -y -f x11grab -framerate 30 -video_size 640x480 -i :77 -t 25 -c:v libx264 -preset ultrafast -crf 18 -pix_fmt yuv420p evidence_c/stella_capture.mp4 >evidence_c/ffmpeg.log 2>&1 & fp=$!
sleep 1; xdotool keyup Down; sleep 2; import -window "$win" evidence_c/stella_1.png || true
sleep 5; xdotool keydown Up; sleep .4; xdotool keyup Up; sleep 1; import -window "$win" evidence_c/stella_2.png || true
sleep 5; xdotool keydown Down; sleep .4; xdotool keyup Down; sleep 1; import -window "$win" evidence_c/stella_3.png || true
wait "$fp"; kill "$sp" 2>/dev/null || true; wait "$sp" || true
ffmpeg -hide_banner -loglevel error -y -i evidence_c/stella_capture.mp4 -ss 1.0 -f f32le -ar 44100 -ac 2 -i evidence_c/stella_audio.raw -c:v copy -c:a aac -b:a 128k -shortest /mnt/data/WRONG_TRACK_R1C_gameplay.mp4
