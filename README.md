# WRONG TRACK!

A fast four-route NTSC Atari 2600 railway arcade game. The locomotive moves automatically. Read the freight and hazard markers, set a route with Up/Down, then press Fire once to arm the next switch. Pick up freight, tow it to the depot, and build a delivery streak. The enlarged HUD alternates its final digit between your selected route and streak; the HUD and locomotive glow when the switch is armed. Four deliveries advance the round, change the track palette, and award a life; later rounds accelerate the train.

## Controls

- Up / Down: select the next route.
- Fire: arm the selected route at the next junction. A fresh press is required each time.
- Fire on the title or Game Over screen: start a new game.
- Console Reset: clear the session high score.

## Build and verify

Install DASM 2.20+ and Python 3.10+, then run `make DASM=/path/to/dasm`. The build produces an exact 16,384-byte F6 ROM with four unique 4 KiB banks. Run `python3 tools/test_gopher.py --gopher /path/to/gopher2600` for deterministic route checks. See [build instructions](docs/BUILD.md), [design](docs/DESIGN.md), and [verification status](docs/VERIFICATION_REPORT.md).

This candidate targets NTSC. PAL work is paused.
