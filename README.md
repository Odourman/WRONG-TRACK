# WRONG TRACK! – ROM Development VI

A separate NTSC visual-polish candidate based on ROM V, without integrating to `main`. ROM V and all earlier candidates are preserved. Acceptance remains with MAIN and independent VERIFICATION.

## Build

```sh
python3 tools/build_romdev_v.py tools/dasm
```

The compatibility build entry point writes the candidate under `production/romdev_v/build/`; ROM VI's preserved candidate is in `production/romdev_vi/checkpoints/B_STEAM_ENGINE/`.

## Play

- Fire starts from Title/Game Over. Console Reset returns to title and keeps the powered-session high score.
- Up chooses the default track at an upcoming switch. Down arms the alternate track. Fire toggles the armed switch choice during play.
- Three deliveries advance a level. The level counter caps at 9 and gameplay continues. Maps alternate by level.
- Safe deliveries score 10, 40 or 90 for one, two or three wagons. Risk deliveries score 20, 60 or 120.
- A new game starts with three lives and up to three wagons. Collisions cost a life and drop cargo.
- Movement pace is eight phases per track cell. Crossings warn before closing; the level difficulty tightens the close threshold.
- High score lasts for the powered session and resets on power cycle.

## ROM VI checkpoint B

- Atari 2600 NTSC, F6, 16,384 bytes, 4 × 4 KiB banks, no cartridge RAM.
- SHA-256: `047cd43da95932c80ed680242870bc382ab11f46e5a032b98fa866b33cc8c814`.
- Horizontal locomotive silhouette, vertical mask, mirrored heading and restrained rail-field luminance experiment.
- No gameplay logic, map topology or audio source change intended.
- Emulator run and actual video review are pending on the separate branch `production/romdev-vi-rail-sprite-audio-20261202`.
