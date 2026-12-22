# Reproduktion
Använd den gemensamma godkända ATARI2600 TOOLCHAIN och kör smoke med projektets X11-bootstrap om det behövs. De fyra separata 4 KiB-bankerna byggs utan extra RAM eller specialmapper.
```sh
DASM=/absolute/path/to/dasm bash source/build.sh build-a
```
Bygg övriga experiment i kopior av källdir: A `8,7`, B `15,7`, C `22,7`, D `29,15` (FreightBase, FreightJitter). SHA-256 återges i källregistret. Filsökvägar i offentliga loggar är reproduktionsdetaljer, inte externa källor.

Stella observer: observer-final.so (samma passiva Libretro-instrument som föregående Rail Contact II), faktisk TIA/scanline per set. Videotest återspelar endast tidsbundna joystickkommandon. Fixture-test använder uttryckligen injicerad spel-RAM endast för kantfallet; aldrig som gameplayfilm. Go-filerna för Gopher byggs mot samma projektversion som föregående kvalificering; se SHA-listan för använd observer.
```sh
python3 repro/round_rules.py /absolute/stella.so build-a/WRONG_TRACK_NTSC_F6.bin new-rules --photos
python3 repro/refill_checks.py /absolute/stella.so build-a/WRONG_TRACK_NTSC_F6.bin
WT_BEAM_FROM=5 WT_WAIT_PC=f162 WT_OS_PC=f5a6 gopher-observer build-a/WRONG_TRACK_NTSC_F6.bin input.tape observer.tsv
```
Bygg Go-filerna var för sig från Gopher2600-modulroten med `go build -o /tmp/gopher-observer /absolute/repro/main.go` respektive `go build -o /tmp/rule-fixture /absolute/repro/arbitrate.go`. `input.tape` är bytespar för P0/P1 (FIRE=$01, SELECT=$08, upp=$10, ned=$20, vänster=$40, höger=$80).
