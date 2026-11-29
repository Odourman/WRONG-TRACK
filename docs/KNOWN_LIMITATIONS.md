# Known limitations

- This is an NTSC reconstruction candidate. PAL development is paused.
- No physical Atari 2600 or human playtester was available. Automated emulator routes do not prove that the game is fun or that late-round balance is sound.
- Four tracks, an automatically moving locomotive, a fire-armed lane change, freight pickup, cargo following the locomotive, depot scoring, hazard collisions, lives, streak bonuses, and four-bank palette progression are implemented. Visual inspection should confirm that the compact Atari graphics communicate these states clearly.
- The title uses a five-character 3x5 font word. The ten-line HUD shows four decimal score digits and alternates its last digit between selected route and delivery streak; the score has no separate printed label. A newly armed switch turns the HUD and locomotive gold.
- High score persists only until console reset because the cartridge has no battery-backed save RAM.
- Route generation is an 8-bit sequence and can repeat. No exhaustive balance proof is claimed.
- Audio is generated on one TIA channel with short cues; there is no continuous music track.
- CPU-cycle and maximum-stack-depth budgets have not been independently profiled. See `VERIFICATION_REPORT.md`.
