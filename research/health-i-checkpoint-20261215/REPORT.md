# HEALTH I — first technical checkpoint (2026-12-15)
**G0_PARTIAL / G1_CAUSAL_WITNESSES_REPRODUCED / HOLD / NO_PROMOTION**
Authority: [MAIN III 7717932546](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717932546); current governance 7717985060; cross-research 7717820607. Frozen base B3C commit fdddc38bc0d68931c385b37cdf1a5b249919e096, 16384-byte standard F6 NTSC ROM SHA256 280327cc79705c320cfc98e474462084548fcb1f9a0a21571d7889bf321a8aab. Main observed unchanged 20e431862a82857b10c23519c4190853e09e6c1a. No gameplay or source modification.

## Reproducible evidence
[Drive checkpoint ZIP](https://drive.google.com/file/d/1tq0v7Dcyda3dAyxbcvcRvbgc3G6Uu9QJ/view) 645908 bytes; SHA256 dcc51aac5b32ffa6466fa2c645196053ace6c83e3e3b0b3d6b24e86ea7730c1b (Drive metadata matches). ZIP CRC test and 47 manifest entries passed locally. Includes source, exact ROM, listings/symbols, actual rerun logs, debugger input commands, profile/trace logs, analyzer, smoke evidence, reproduction instructions and full checkpoint report. Approved unchanged kit SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b, original X11 helper, fresh SMOKE_PASS. B3C archive manifest 417/417, four-bank native DASM rebuild byte-identical.
 
## Results
Original 3×600 sampled tests, six checkpoints per sample, 10800/10800 executed. Actual complete log bytes equal original archive:
- solo: 600/600 normal, SHA256 dc21593b2c4619dddfb4c89ac0eb666aa445d0c146a07ab900478900a627e4b6
- route6: 599/600 normal, sample306=335, SHA256 04221794edd34d4c4095a190c5ae2b8e2de25abf43a65f69a235813a3f60e604
- worst_duo: 594/600 normal, samples230–235=316/278/271/267/265/263, one observed TIMINT=true, SHA256 096bbdf08633c917ca164534345893e1113821c02536d2b711c14f82a6b303aa.
All final exit codes 0. Earlier attempts hit execution wrapper limit, final complete runs succeeded. Stock Gopher trace A/A: route6 1842/1842, worst_duo 1416/1416 full checkpoint blocks identical, all trace sample prefixes match. Added breakpoint profiles: worst_duo 2 common checkpoint matches, route6 odd-frame witness matches bus trace (not original sampled checkpoint). Bounded qualification only.

## Cycle profile (measured same-frame beam differences, CPU cycles; call/switch overhead included)
| interval | route6 FR615 | worst_duo FR462 |
|---|---:|---:|
| #37 load to CoordBank call | 1205 | 990 |
| CoordBank | 868 | 875 |
| ContactBank | 387 | 465 |
| UpdateEvents | 63 | 63 |
| remaining to NoSettle entry | 8 | 8 |
| total | 2531 | 2401 |
Both phase0; nominal timer budget 2368 cycles. No GoodsBank phase16 path. Route6 underflows before ContactBank returns; worst_duo during UpdateEvents. NoSettle actual INTIM reads $54 and $D6. CMP #6/BCC/BMI accepts $06..$85; route6 wrapped $54 accepts optional MarkBank, costing 436 cycles from post-read PC F2B6 to NoEarly PC F2C7. Both actual reads acknowledge timer flag and restore nominal divider in stock Gopher; wait reads $4D/$D5 and delays VSYNC. Route6 VSYNC deassert at SL334 vs 261 surrounding frames. Worst_duo first late VSYNC crosses reported emulator epoch (FR463 SL92), subsequent deassert indices 315,282,277,273,270,268,266,265,264,263,262,261. Five later sampled anomalies consistent with sync recovery, not proven independent overruns. Complete physical frame accounting and per-witness causal closure pending.

## Disposition
Repair not yet implemented. Guard-only patch would not remove mandatory overscan overrun. Prioritize phase0 semantic-equivalent shortening of Commit/Coordinates/Contact, preserve epoch and test both timers. Cross-project research advisory: SKRAUN RIOT epoch, CABIN exact mask equivalence, FISH SLUICE local bank/RAM liveness, SHOPNDROP instrumentation, LET ME OUT HBLANK, MELLANRUM cycle/table auditing. Both 30-trick research documents reviewed. Overlay core retrieved, excludes 70 raw members from full archive. Prior 42 anomalies not rerun in this checkpoint; GateCheck +3c common-path nominal hypothesis only. No overlay repair or integration. No verified resource savings, new ROM, full stress/video or independent Verification. No promotion, main merge, release or subsequent graphics phase. Continue SAME mandate after checkpoint; retain frozen baseline and negatives.
