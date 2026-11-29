# Research notes

This prototype draws on the supplied Atari research prompt and read-only prior-project material. Those materials remain advisory; no other project's game rules, ROM bytes, artwork, or private source documents are copied into WRONG TRACK!.

## Relevance decisions from the supplied 30-trick reassessment

Both the original 30-trick appendix in `LET_ME_OUT_FORSKNINGSAVHANDLING_55_SIDOR_30_TRICK_HISTORISK_2026-11-16.pdf` and the later Drive source `LET_ME_OUT_MAIN_VI_30_TRICKS_OMVARDERADE_PER_OBJEKT_2026-11-17` were read. The table below records the 30 technique names and evaluates them for this four-lane raster design; the later reassessment informed feasibility and cost, but did not replace the original list. The decisions are project-specific:

| # | Technique | Decision | Application / reason |
|---:|---|---|---|
| 01 | Sprite Multiplexing | DEFER | Distinct objects share vertical bands; current P0/P1/ball allocation is simpler. |
| 02 | Mid-scanline GRP Rewriting | REJECT | No need for horizontal object interleave in the current kernel. |
| 03 | Venetian Blinds | REJECT | Halved vertical resolution is unnecessary. |
| 04 | Sprite Flickering | REJECT | Critical train, freight, and hazard should remain visible each frame. |
| 05 | Dynamic Playfield Sprites | USE | PF0/PF1/PF2 render the rail board and HUD from scanline tables. |
| 06 | Mid-frame Sprite Resizing | DEFER | Adds no gameplay value yet. |
| 07 | Asymmetric Playfield | DEFER | No one-way exit or edge gate is needed in this board model. |
| 08 | Two-Line Kernel | REJECT | Current visible loop budgets one scanline per line. |
| 09 | VDEL / Delayed Graphics | DEFER | No present overlap forces delayed latching. |
| 10 | HMOVE Fine Positioning | USE | Locomotive and attached P1 wagon move continuously using HMOVE after RESP placement. |
| 11 | Late HMOVE Trick | REJECT | Not needed before a measured kernel issue exists. |
| 12 | Raster Color Changes | USE | Track lanes and the active hazard use scanline color tables. |
| 13 | 48-Pixel / Six-Digit Score Kernel | ADAPT | A compact 3x5 four-digit decimal score is rendered with PF0/PF1/PF2. |
| 14 | Multiple Display Kernels | REJECT | One compact board kernel is sufficient for the prototype. |
| 15 | NUSIZ Sprite Duplication | REJECT | The locomotive must remain a single readable object. |
| 16 | Sprite Reflection | DEFER | No directional sprite variant is required. |
| 17 | Missile and Ball Reuse | USE | Ball channel marks the hazard lane; it remains separate from P1 freight. |
| 18 | Playfield Score Mode | ADAPT | A compact numeric HUD uses the playfield registers; special score mode is not needed. |
| 19 | Playfield Priority Switching | REJECT | No layer conflict exists. |
| 20 | Hardware Collision Latches | REJECT | Logical lane/event comparison handles current collisions. |
| 21 | RIOT Timer Scheduling | TEST | Could stabilize frame timing and update budget after emulator measurement. |
| 22 | Stack/RAM Mirroring | REJECT | 128-byte RAM is adequate for current state. |
| 23 | Undocumented 6502 Opcodes | REJECT | Compatibility risk with no measured need. |
| 24 | Precomputed Tables and Cycle-Exact Kernels | USE | Raster masks remove per-line lane selection from the visible kernel. |
| 25 | Stack-Based TIA Register Tricks | REJECT | Unnecessary corruption risk. |
| 26 | Timing-Based Horizontal Scrolling | REJECT | No scrolling map in this design. |
| 27 | SCABS | REJECT | Not compatible with the standard F6 product target. |
| 28 | Extra Cartridge RAM / Superchip / Supercharger | REJECT | Product target is standard F6 without cartridge RAM. |
| 29 | DPC | REJECT | Special cartridge hardware is outside scope. |
| 30 | DPC+, CDF, ARM co-processors | REJECT | Special cartridge hardware is outside scope. |

The separate research material also reinforced a useful practice: test the exact built ROM, keep static evidence separate from dynamic emulator evidence, and make no claim of timing or playability from a successful assembly alone.

## Read-only source checks

- `THE_CABIN_F650_FASTMASK_POC1_FAKTISKA_CPU_TESTER_2026-11-10`: emphasized algebraic equivalence checks and separating bounded CPU evidence from whole-game claims. Its F650 code is not reused.
- MELLANRUM MAIN IV→V handoff: emphasized exact candidate identity and honest status boundaries. No MELLANRUM implementation or authority is transferred.
- FISH SLUICE! GRAPHICS II R4B report: emphasized actual emulator/display evidence and preserving failures. No FISH SLUICE! assets or game code are reused.

The original study is historical research, not implementation authority. Its techniques were reviewed as candidates, but only the entries marked USE are present in the current game. The table is a concise relevance decision record, not a claim that all 30 were implemented or independently benchmarked. Sprite timing, high-score display, unique banks, and long-play quality still require direct video review.
