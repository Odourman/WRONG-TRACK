export HOME=$PWD SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy XDG_CONFIG_HOME=$PWD XDG_DATA_HOME=$PWD
timeout 60 stella -video software -debug -bs F6 -format NTSC -audio.enabled 0 -userdir "$PWD" -snapsavedir "$PWD" game.bin
