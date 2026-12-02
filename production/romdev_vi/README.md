# WRONG TRACK! – ROM Development VI

ROM VI is a separate NTSC visual-polish candidate based on exact ROM V (`c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`). ROM V and earlier candidates remain unchanged. No integration to `main` is authorized.

## Build and play

```sh
python3 tools/build_romdev_v.py tools/dasm
```

This legacy build entry point writes four native DASM banks and the current candidate to `production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin`. That path/name is retained for compatibility; ROM VI's preserved distribution copy is `production/romdev_vi/checkpoints/B_STEAM_ENGINE/ROMDEV_VI_B_NTSC.bin`.

Title/Game Over: Fire starts; console Reset returns to title and keeps the powered-session high score. Up selects the default route at an upcoming switch, Down arms the alternate route, and Fire toggles the armed choice during play. Three deliveries advance a level, capped at 9; play continues at level 9. There are two gameplay maps that alternate by level. Safe deliveries score 10/40/90 for one/two/three wagons; risk deliveries score 20/60/120. The locomotive moves eight phases per track cell. Crossings warn before closing. A collision costs one life and drops cargo. The active game has three lives and up to three wagons.

## Current candidate identity

- NTSC, Atari 2600, F6, 16,384 bytes, 4 × 4 KiB banks, no cartridge RAM.
- SHA-256: `c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004`.
- Separate branch: `production/romdev-vi-rail-sprite-audio-20261202`.
- Checkpoint A: clipping oracle fix and sprite masks.
- Checkpoint B2: locomotive side silhouette, wider sprite pixels, restrained rail contrast and score-cap oracle correction.
- Status: development candidate; acceptance is reserved for MAIN and independent VERIFICATION.

See `STATUS_TO_MAIN.md` for test completion and limits.
