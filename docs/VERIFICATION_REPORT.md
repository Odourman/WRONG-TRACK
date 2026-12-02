# ROM Development V verification status

## Candidate identity

- Parent: ROM IV commit `11fb0ea890a32dbbad964583c3320b53b154332b`.
- Parent ROM SHA-256: `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`.
- ROM V native build: NTSC, F6, no cartridge RAM, exactly 16,384 bytes.
- ROM V candidate SHA-256: `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`.
- Work branch: `production/romdev-v-hud-oracle-20261201`; no `main` integration.
- P5a (`9ec2fa57…`), ROM III (`f15ba076…`) and ROM IV (`cac53b81…`) reference hashes remain exact.
- Product approval: not granted; independent emulator evidence is pending.

## Implemented correction

At `EndS`, ROM V sets X=0 and enters `BottomFirst`. After the pre-existing `WSYNC`, `STX` clears `GRP0`, `GRP1`, `ENAM0`, `ENAM1`, and `PF0` once before the lower rail and HUD. These are zero-page TIA stores without indexed access or page crossing. Clearing `PF0` as well as both player and missile graphics prevents remnants of the last gameplay playfield row from extending into the HUD. The common lower-rail path begins after this one-time clear. Subsequent bottom rows use the constant `$0A` playfield color, matching the ROM's five lower rail color entries; this saves a cycle relative to the old indirect color lookup, and a compensating jump preserves the PF1/PF2 write schedule. Thus the change is designed not to add a scanline. Source-level cycle accounting is not a substitute for the pinned emulator raster measurement; that measurement is still pending.

The probe now derives graphics table bases from DASM symbols and records the exact input trace/hash. It recognizes the narrowly defined level-9 same-bank path reset while leaving ordinary path-history continuity checks intact. Exact RGB tuple membership replaces channel-wise RGB matching; visual map checks operate on lossless 160x224 emulator output rather than RAM-only expectations.

## Finding status

| Finding | Status in ROM V | Evidence required / current limit |
|---|---|---|
| WT-VIDEO-001 active menu artwork replacing gameplay | Targeted visual map oracle and ROM III known-negative control added. | Action result pending; candidate must pass and ROM III must fail. |
| WT-VIDEO-002 duplicate agent behavior | Five separate profile runs and input SHA comparison added. | Distinct-sequence result pending. |
| WT-VIDEO-005 inaccurate play instructions | README now describes controls, three deliveries, scoring, hazards, level cap and bank roles from implementation. | Final readback against captured behavior still pending. |
| WT-VIDEO-006 sprite/playfield pixels leaking into HUD | One-time clear of GRP0, GRP1, ENAM0, ENAM1 and PF0 at the existing lower-band boundary; fixed lower-rail color path. | Full 12k-frame ROM IV negative / ROM V positive emulator run pending. |
| WT-TEST-001 RGB/oracle defects | Exact packed RGB tuple test, false tuple cases, dynamic DASM sprite offsets and level-9 reset handling added. | CI compile and full negative-control result pending. |
| WT-PACKAGE-001 ambiguous release ROM | Versioned ROM filename, isolated build path and compatibility build wrapper added; historical build/evidence paths are not overwritten. | Clean player ZIP and final artifact review pending. |

## Required Action evidence

The branch workflow is configured to build the exact ROM with native DASM, run at least 100,000 active Gopher2600 frames, compare identical adaptive inputs on ROM IV and V, run five distinct agent policies, produce a 20,000-active-frame longplay with TIA audio, and test known-negative ROM III/IV behavior. It also retains lossless FFV1 frame captures and extracts still images. None of those remote workflow results are reported as passed until the run actually completes and its artifacts have been inspected.

## Resource notes

- ROM: 16,384 / 16,384 bytes; four distinct 4,096-byte banks.
- RAM and stack: this change adds no RIOT variables and no subroutine/call frames. Actual runtime stack and RIOT usage remain pending the Gopher probe.
- Raster: NTSC target. A short local Gopher probe reported 262 lines for 9 steady frames; the pinned Gopher 100,000-active-frame histogram and timer minima are pending.
- CPU: the five one-time register clears execute after the existing `WSYNC`; the regular lower-rail color lookup has been replaced with a constant load. Runtime overscan margin and maximum completed instruction cycles are pending the pinned probe output.
