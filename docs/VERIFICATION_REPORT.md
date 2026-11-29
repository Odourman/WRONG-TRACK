# Verification report

## Candidate

- Platform: Atari 2600 NTSC.
- Mapper: F6, four distinct 4 KiB banks.
- Build output: exactly 16,384 bytes.
- ROM SHA-256 (current candidate): `fe0c295e6c7283e8f0089d3c501ba63ba459602eb5d2c1120cd711167d1cc757`.
- PAL development is paused.

## Completed checks

- DASM assembled all four banks and checked their 4,096-byte lengths, reset vectors, distinct payloads, and final 16,384-byte ROM.
- The local Gopher2600 0.57.2 HEADLESS smoke recognizes the cartridge as F6 and accepts Fire to enter game mode. The resulting RAM trace is saved under `build/evidence/`.
- A Stella workflow records a five-minute NTSC session with audio, ordinary keyboard joystick/Fire inputs, and several extracted emulator frames. It validates the output file has video and audio streams and a duration of at least 300 seconds.

## Design scope in this candidate

The game has four tracks, a continuously moving locomotive, a Fire-armed lane switch, freight pickup and wagon attachment, depot delivery, hazard collision, lives, decimal score, a session high score shown after Game Over, and an 8-bit route generator. Every four deliveries award a bonus life and switch the F6 bank palette.

## Limits of verification

The Gopher debugger smoke is intentionally narrow. It verifies F6 detection and the Fire-to-game start path; HEADLESS stepped-screen captures were black or partial, so they are not presented as final visual evidence. The Stella long-play capture is the actual frame/audio evidence, but its inputs are automated rather than human. No physical Atari 2600 or human playtester was available here. These limits are reported instead of treating ROM size, mapper detection, or raster measurements as proof of finished gameplay quality.

## Resource use

- ROM: 16,384 bytes total; four unique banks of 4,096 bytes.
- RIOT RAM: state and HUD row buffers occupy `$80-$BC`, 61 bytes total, with 67 bytes of RIOT RAM remaining before stack reservation.
- Stack: 6502 page 1; shallow, non-recursive subroutine depth.
- Video: 192 visible kernel lines, NTSC frame budget of 262 scanlines. The Stella frames should be inspected for any transition-specific line-count drift.
- CPU: HUD pixels are precomputed during VBlank; the visible kernel performs fixed-time table reads and TIA writes.

## Latest bounded run

Gopher2600 HEADLESS reports `WRONG_TRACK_NTSC (F6)`, enters game mode (`MODE=1`) after Fire, and returns the 16-byte state prefix captured in `build/evidence/gopher_summary.json`. This is a start-path check only; it does not independently prove delivery, collision fairness, or round balance.
