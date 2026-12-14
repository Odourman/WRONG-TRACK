#!/bin/bash
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); K=$(realpath "$1"); name=$2; N=$3; d="$R/$name"; cd "$d"; mkdir -p home; export HOME="$d/home" SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy LD_PRELOAD="$R/capture.so" N
exec "$K/bin/stella" -video software -vsync 0 -autopause 0 -audio.enabled 1 -audio.preset 1 -audio.sample_rate 44100 -speed 1 -turbo 0 -bs F6 -format NTSC -uimessages 0 "$d/game.bin" > capture.log 2>&1
