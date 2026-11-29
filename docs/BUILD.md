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

`tools/build.py` assembles `src/main.asm` four times with `BANK=0..3`, checks each output is 4,096 bytes, checks each bank's reset vectors, verifies the bank payloads differ, concatenates the F6 image, checks it is exactly 16,384 bytes, writes a full SHA-256 record, and produces a CRC-checked ZIP.

The game uses the NTSC 262-line standard. PAL work is paused. The F6 hotspot is written after every fourth freight delivery to select the next visual theme. Because all banks use the same assembly layout, execution resumes at the same address after the bank change.

## Emulator checks

Run `python3 tools/test_gopher.py --gopher /path/to/gopher2600` for F6 detection and the Fire-to-game start check. The GitHub workflow `.github/workflows/ntsc-longplay.yml` installs Stella and records a five-minute capture with audio. The capture is not a substitute for a human playability review; see `docs/VERIFICATION_REPORT.md`.
