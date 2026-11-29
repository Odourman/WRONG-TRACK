# Build and reproduce

## Requirements

- DASM 2.20 or newer.
- Python 3.10 or newer.

## Build

```sh
make DASM=/path/to/dasm
# or
python3 tools/build.py --dasm /path/to/dasm
```

`tools/build.py` assembles `src/main.asm` with `BANK=0..3`, checks each 4,096-byte bank and its reset vectors, verifies the bank payloads differ, concatenates the F6 image, checks the final 16,384-byte size, writes SHA-256 records, and produces a CRC-checked ZIP. Use `--preserve-evidence` when rebuilding after emulator checks so the evidence is retained and included.

The game targets NTSC. PAL development is paused.

## Emulator checks

Run `python3 tools/test_gopher.py --gopher /path/to/gopher2600`. The deterministic test steps through lane changes, two freight pickups and depot deliveries, streak scoring, and a hazard collision/life loss. It writes its summary and raw traces under `build/evidence/`.

`.github/workflows/ntsc-longplay.yml` builds the ROM in GitHub Actions and records a 305-second Stella session with audio and automated joystick/Fire inputs. It extracts an initial title-screen frame, gameplay screenshots, and emulator metadata. The recording demonstrates the automated run only; it is not a substitute for a human playability review. See `docs/VERIFICATION_REPORT.md` for exact candidate scope and limits.
