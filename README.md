# WRONG TRACK!

**Keep the freight moving!** A four-route Atari 2600 arcade game. The locomotive runs automatically between junctions. Set a branch with Up/Down, arm it with Fire, collect the marked freight, and avoid the hazard. Each junction is a short timing decision; the interval shrinks as rounds advance.

## Controls

- Up / Down: select one of four routes.
- Fire: arm the selected route for the next junction. The input is edge-triggered, so holding Fire does not repeatedly toggle it.
- Reset: restart the console/game.
- At the title or Game Over screen, press Fire to start a new game.

The visible board uses four horizontal rails, the locomotive, a freight marker, and a hazard marker. A correct route adds freight and score; four deliveries advance the round. A route through the hazard costs a life. The game ends at zero lives. Difficulty increases to a fixed minimum junction interval. An 8-bit pseudorandom sequence chooses freight and hazard lanes.

## Build

Install DASM 2.20 or newer and Python 3.10+, then run `make DASM=/path/to/dasm`. The build creates an NTSC and PAL image, each exactly 16,384 bytes, with four identical 4 KiB banks and reset vectors in each bank. The current image does not issue bank switches; duplicate banks provide a conservative F6-compatible cartridge layout.

ROMs and the source/build evidence are placed in `build/`. The package is `build/WRONG_TRACK_PARTIAL_CANDIDATE_2026-11-29.zip`.

## Status

This is a playable development candidate, not a final release. Gopher2600 HEADLESS normal-input checks cover one successful freight junction and one hazard collision in both regions, with measured 262/312 scanline frames. Human playtesting, longer sessions, physical hardware, sound review, and Stella are still outstanding. Numeric HUD and title text are not implemented. See `docs/VERIFICATION_REPORT.md` and `docs/KNOWN_LIMITATIONS.md`.
