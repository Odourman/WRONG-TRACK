# WRONG TRACK!

A four-route NTSC Atari 2600 rail arcade game. Keep the locomotive moving, set a junction with Up/Down, and arm the selected line with Fire. Pick up the freight marker, then reach the depot before the route loops. A red warning lane is a collision risk. Four deliveries advance the round and award an extra life; from the second round the train and decision clock accelerate. The score is shown as four decimal digits; Game Over shows the record score.

## Controls

- Up / Down: select a line at the next junction.
- Fire: arm that junction (press once; holding it does not repeat).
- Fire at the title/Game Over screen: start a game.
- Console Reset: restart.

The train moves continuously from right to left. Four horizontally separated routes let the player make frequent decisions while the freight car attaches behind the locomotive and follows it until delivery. The four F6 banks use distinct scenery palettes; every four deliveries advances the palette.

## Build

Install DASM 2.20+ and Python 3.10+, then run:

```sh
make DASM=/path/to/dasm
```

The build emits one NTSC image of exactly 16,384 bytes. It contains four distinct 4 KiB F6 banks and reset vectors in every bank. PAL output is intentionally paused. See [docs/BUILD.md](docs/BUILD.md).

## Verification

`tools/test_gopher.py` checks F6 recognition and Fire-to-game start under Gopher2600 HEADLESS. The GitHub Actions Stella workflow records a five-minute NTSC play session with game audio and saves extracted screenshots, logs, ROM hash, and emulator metadata. Full current findings and limitations are in [docs/VERIFICATION_REPORT.md](docs/VERIFICATION_REPORT.md).
