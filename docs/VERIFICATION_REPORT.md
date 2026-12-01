# ROM Development V verification status

## Candidate identity

- Parent: ROM IV commit `11fb0ea890a32dbbad964583c3320b53b154332b`.
- Parent ROM SHA-256: `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`.
- ROM V native build: NTSC, F6, no cartridge RAM, exactly 16,384 bytes.
- ROM V SHA-256: `1e46570c3bae5fbfc5d892c98dce0553f91bde138e8928f790a63d020db93c54`.
- Work branch: `production/romdev-v-hud-oracle-20261201`; no `main` integration.
- P5a (`9ec2fa57…`), ROM III (`f15ba076…`) and ROM IV (`cac53b81…`) reference hashes remain exact.
- Product approval: not granted; independent emulator evidence is pending.

## Implemented correction

At `BottomRow`, immediately after the existing `WSYNC`, ROM V clears `GRP0`, `GRP1`, `ENAM0` and `ENAM1`. This clears delayed player graphics and missile enables before the first HUD-visible color clock while preserving the previous playfield row and adding no scanline. The clear costs 14 6502 cycles after the WSYNC (`LDA #0` plus four zero-page stores). Register writes occur at approximately CPU cycles 5, 8, 11 and 14, corresponding to color clocks 15, 24, 33 and 42 of the new scanline, all within the 68-color-clock horizontal blank. All stores are zero-page TIA addresses; there is no indexed access or page crossing. These are source/listing-derived timing values, not yet emulator-measured.

The probe now derives graphics table bases from DASM symbols and records the exact input trace/hash. It recognizes the narrowly defined level-9 same-bank path reset while leaving ordinary path-history continuity checks intact. Exact RGB tuple membership replaces channel-wise RGB matching; visual map checks operate on lossless 160x224 emulator output rather than RAM-only expectations.

## Finding status

| Finding | Status in ROM V | Evidence required / current limit |
|---|---|---|
| WT-VIDEO-001 active menu artwork replacing gameplay | Targeted visual map oracle and ROM III known-negative control added. | Action result pending; candidate must pass and ROM III must fail. |
| WT-VIDEO-002 duplicate agent behavior | Five separate profile runs and input SHA comparison added. | Distinct-sequence result pending. |
| WT-VIDEO-005 inaccurate play instructions | README now describes controls, three deliveries, scoring, hazards, level cap and bank roles from implementation. | Final readback against captured behavior still pending. |
| WT-VIDEO-006 sprite pixels leaking into HUD | Four TIA graphics/missile registers cleared at the existing boundary. | Full 12k frame IV-negative/V-positive emulator run pending. |
| WT-TEST-001 RGB/oracle defects | Exact packed RGB tuple test, false tuple cases, dynamic DASM sprite offsets and level-9 reset handling added. | CI compile and full negative-control result pending. |
| WT-PACKAGE-001 ambiguous release ROM | Versioned ROM filename, isolated build path and compatibility build wrapper added; historical build/evidence paths are not overwritten. | Clean player ZIP and final artifact review pending. |

## Required Action evidence

The branch workflow is configured to build the exact ROM with native DASM, run at least 100,000 active Gopher2600 frames, compare identical adaptive inputs on ROM IV and V, run five distinct agent policies, produce a 20,000-active-frame longplay with TIA audio, and test known-negative ROM III/IV behavior. It also retains lossless FFV1 frame captures and extracts still images. None of those remote workflow results are reported as passed until the run actually completes and its artifacts have been inspected.

## Resource notes

- ROM: 16,384 / 16,384 bytes; four distinct 4,096-byte banks.
- RAM and stack: this change adds no RIOT variables and no subroutine/call frames. Actual runtime stack and RIOT usage remain pending the Gopher probe.
- Raster: NTSC target. Actual 262-line frame histogram remains pending emulator execution.
- CPU: the four clears add 14 cycles after the existing `WSYNC`; runtime timer/overscan measurements remain pending.
