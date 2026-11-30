# Checkpoint A — critical F6 bank correction

- Based on ROM DEVELOPMENT III commit `4bd1ea1fd051ce9db092ee09343dce33a3712cd0`.
- Change: frame dispatch maps title to bank 3, active play to bank 0/1 using (level-1)&1, and Game Over to bank 2. Level progression does not increment the cartridge bank.
- NTSC F6 image: 16,384 bytes.
- SHA-256: `438f7f8a708cbe65f2b82beed99140373fe3c838c567e992e505766c17a3c9f4`.
- Negative control: the ROM III reference displays GAME OVER during active state when forced to bank 2; corrected ROM keeps the active rail map and normalizes to bank 0 for level 1.
- Timing: Gopher2600 observed 262 total scanlines in normal captured frames.
