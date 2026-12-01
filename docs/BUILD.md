# ROM Development V build

## Requirements

- Atari 2600 NTSC target.
- Native DASM 2.20 or newer.
- Python 3.10 or newer.

## Build

```sh
python3 tools/build_romdev_v.py /path/to/dasm
# or
DASM=/path/to/dasm bash production/build.sh
```

Both commands build `production/game.asm` for banks 0-3 into the isolated directory `production/romdev_v/build/`. They require `src/main.asm` to be byte-identical to the production source, verify four distinct 4,096-byte banks and their vectors, concatenate in F6 order, and require exactly 16,384 bytes. The release filename is `WRONG_TRACK_ROMDEV_V_NTSC.bin`; the build manifest is `build.json`.

`python3 tools/build.py --dasm /path/to/dasm` remains as a compatibility entry point and forwards to the same isolated ROM V build. It no longer deletes `build/` or packages historical ROMs under a current release filename.

## Verification

GitHub Actions workflow `ROM Development V - HUD boundary and regression` runs pinned Gopher2600 v0.55.0, including the 100,000-active-frame stress run, directed audiovisual captures, identical adaptive input playback on ROM IV and V, lossless frame analysis, exact RGB tuple controls, and a known-negative ROM III map test. Local DASM success alone is not gameplay verification.

The work branch is separate from `main`. MAIN and independent VERIFICATION decide product acceptance.
