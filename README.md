# WRONG TRACK! — ROM Development V

A targeted NTSC correction candidate based on the exact ROM Development IV commit. ROM V adds a TIA sprite/missile clear at the playfield-to-HUD boundary and repairs the test oracles. P5a, ROM III and ROM IV reference images remain unchanged. This is an unapproved review candidate; product approval belongs to MAIN and independent VERIFICATION.

## Build

The repository CI uses the included native DASM 2.20.14.1 binary and verifies its SHA-256. Locally, from the package root, use a compatible native DASM:

```sh
DASM=/path/to/dasm bash production/build.sh
# Both entry points write only to production/romdev_v/build/:
python3 tools/build_romdev_v.py /path/to/dasm
# Compatibility entry point:
python3 tools/build.py --dasm /path/to/dasm
```

The native build assembles four distinct 4 KiB F6 banks and writes `production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin`. It checks the source mirror, bank sizes, reset vectors, and the exact 16,384-byte image. Historical `build/` and `production/evidence/` files are not used or overwritten.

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
- SHA-256: `1e46570c3bae5fbfc5d892c98dce0553f91bde138e8928f790a63d020db93c54` (native local build; final workflow rebuild must match).
- Production branch: `production/romdev-v-hud-oracle-20261201`.
- Status: review candidate only; emulator acceptance results are pending.
