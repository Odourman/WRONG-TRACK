# WRONG TRACK! — ROM Development IV

A targeted NTSC correction candidate for Atari 2600, based on ROM Development III. The P5a reserve and ROM Development III source and images are retained unchanged in the evidence bundle. This is a review candidate; MAIN and independent VERIFICATION approval remain blocked.

## Build

The repository CI uses the included native DASM 2.20.14.1 binary and verifies its SHA-256. Locally, from the package root, use a compatible native DASM:

```sh
DASM=/path/to/dasm bash production/build.sh
# Or reproduce the GitHub Actions build:
python3 tools/build.py --dasm tools/dasm
```

The build assembles four 4 KiB F6 banks, compares repeat builds, concatenates them in bank order, and rejects a final image that is not exactly 16,384 bytes. The verified ROM is `production/evidence/WRONG_TRACK_NTSC.bin`.

## Play

- **Title/Game Over:** press Fire to start. The console Reset switch returns to the title; it does not clear the high score.
- **Up:** choose the default track at an upcoming switch.
- **Down:** arm the alternate track at an upcoming switch.
- **Fire during play:** toggle the armed switch choice. A valid alternate route consumes the armed choice and gives a short switch sound/visual cue.
- A new game starts with three lives and at most three cargo wagons. Hitting a closed crossing, another train or an occupied track segment costs one life and drops cargo.
- Deliver three loads to advance a level. The level counter caps at 9; play continues at level 9.
- The default route reaches the safe station. The alternate route can collect cargo and reach the risk station. A safe delivery scores 10, 40 or 90 points for one, two or three wagons. A risk delivery scores 20, 60 or 120.
- Locomotive movement pace is fixed at eight movement phases per track cell. Crossing gates tighten from 112 clock ticks on level 1 to 80 by level 5, then stay at that threshold. Each map also warns shortly before the crossing closes.
- There are two gameplay maps, bank 0 and bank 1, alternated by level. Bank 2 is Game Over; bank 3 is the title screen.
- High score persists across game restarts in the current powered session. A power cycle clears RIOT RAM and therefore the high score.

## Candidate identity

- Mapper: F6, four 4 KiB banks, no cartridge RAM.
- Video: NTSC.
- ROM bytes: 16,384.
- SHA-256: `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`.
- Final production branch: `production/romdev-iv-critical-bank-graphics-20261130`.
