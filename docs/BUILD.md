# Build instructions

## Requirements

- DASM 2.20 or newer.
- Python 3.10 or newer.
- `zipfile` from the Python standard library (no third-party Python packages).

The DASM used for the local build was compiled from the public `cprieto/dasm` source repository at commit `2fa8541440f3d96cdeb2564899a2a7aa6ece5d53` with GCC. It reports DASM 2.20.12. The source is GPL-2.0-or-later; this project does not copy or redistribute DASM source.

## Commands

```sh
make DASM=/path/to/dasm
# or
python3 tools/build.py --dasm /path/to/dasm
```

The script builds one 4 KiB native bank per region, checks its reset vectors, duplicates it four times, and verifies the resulting 16 KiB images. It writes listings and symbols for both regions, a JSON build record, SHA-256 records, a file manifest, and a CRC-checked ZIP. Gopher2600 HEADLESS measured 262 total lines for NTSC and 312 for PAL in the scripted gameplay profiles. NTSC uses 37 nominal VBlank scanlines; PAL uses 87. Overscan is 26 lines, with two additional lines on junction frames to keep frame totals stable.

Rebuild outputs are deterministic when the same DASM version and source are used. No claim of byte identity across different DASM versions is made.
