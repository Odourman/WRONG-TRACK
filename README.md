# WRONG TRACK! — ROM Development V

A targeted NTSC correction candidate based on the exact ROM Development IV commit. ROM V clears active TIA sprite, missile and playfield registers at the playfield-to-HUD boundary, fixes the lower-rail timing path, and repairs the test oracles. P5a, ROM III and ROM IV reference images remain unchanged. This is an unapproved review candidate; product approval belongs to MAIN and independent VERIFICATION.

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
- A new game starts with three lives and at most three cargo wagons. Hitting a fixed track obstruction, a closed crossing or an occupied track segment costs one life and drops cargo.
- Deliver three loads to advance a level. The level counter caps at 9; play continues at level 9.
- The default route reaches the safe station. The alternate route can collect cargo and reach the risk station. A safe delivery scores 10, 40 or 90 points for one, two or three wagons. A risk delivery scores 20, 60 or 120.
- Locomotive movement pace is fixed at eight movement phases per track cell. Crossing gates tighten from 112 clock ticks on level 1 to 80 by level 5, then stay at that threshold. Each map also warns shortly before the crossing closes.
- There are two gameplay maps, bank 0 and bank 1, alternated by level. Bank 2 is Game Over; bank 3 is the title screen.
- High score persists across game restarts in the current powered session. A power cycle clears RIOT RAM and therefore the high score.

## Candidate identity

- Mapper: F6, four 4 KiB banks, no cartridge RAM.
- Video: NTSC.
- ROM bytes: 16,384.
- SHA-256: `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72` (native local build; final workflow rebuild must match).
- Production source branch: `production/romdev-v-followup-20261202`. Final report branch: `production/romdev-v-final-report-20261202`.
- Status: final targeted controls and media build passed; the candidate remains unapproved pending MAIN and independent VERIFICATION review.
- The 100,000-frame stress step and seven distinct agent steps passed on the exact ROM hash in Actions run 46777869508. That workflow ended red because an earlier global-color oracle falsely counted map pixels; corrected visual controls passed in run 46784828980.
- Final run artifact: https://github.com/Odourman/WRONG-TRACK/actions/runs/46784828980/artifacts/15559441386
- Complete package plus train showcase: https://github.com/Odourman/WRONG-TRACK/actions/runs/46786570170/artifacts/15558149099
- Product approval remains pending with MAIN.
