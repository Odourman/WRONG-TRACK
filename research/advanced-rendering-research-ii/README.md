# WRONG TRACK! — ADVANCED RENDERING RESEARCH II

2026-12-13. **ADVISORY_RESEARCH_PARTIAL / STATIC_FR152_HYBRID_NATIVE_SAMPLED_PASS / ARTISTIC_GATE_OPEN / NO_PROMOTION**. Researcher-observed, not independent verification. No gameplay integration, geometry/rule/capacity change, LAB IX, E10, PAL, extra cartridge RAM, main merge or promotion.

## Authority and complete reproducible delivery

- MAIN II technical advisory: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7677264551
- COLORPHASE artistic gate not met: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7676953604
- RIM8 artwork lock: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7676125597
- Immutable parent evidence c3c810854b05985537df062f8e2655dacc30fc1d. Main before research publication 20e431862a82857b10c23519c4190853e09e6c1a.
- **Complete archive**: https://drive.google.com/file/d/19X74xondN0J_FUxoquhDakA6ylxakVE0/view
- 7,624,284 bytes, SHA256 5fad19d70fa54441d871ab2d79bc1d8f7a2db54bd59d42dee88e999b8e4f5b73. Drive metadata matches local hash. 268 ZIP entries including manifest. REPORT.md, REPRODUCE.md, SHA256SUMS.txt, all 16 diagnostic 16KiB ROMs, ASM, listings/symbols, event scripts, tests, raw captures and Gopher traces, authentic static-scene H264/PNG, negatives and unchanged upstream CORE. Do not treat the diagnostics as playable.
- Upstream CORE SHA256 f45107987e4f566e1d1d0b353e5d2612de585d099617bd7053a79cea79b2ef56, actual download and 960/960 manifest checks. RIM8 SHA256 8f5c572dfa4f7276d9591566adea69d213b0dcaa6e9e80dd8af7c2dca24828ee. Other upstream RAW, RIM8 CORE and TIMING CLOSURE metadata checked only. Original drawing absent; explicit FE FE AB 54 mask used.
- Shared approved toolchain zip SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b and X11 helper 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37 verified; fresh actual SMOKE_PASS. DASM, Stella 6.7.1, Gopher2600 v0.55.0. Archived SDL capture observer rebuilt byte-identical; A/A 120 raw textures equal. No original-console or independent verification.

## Mathematics reproduced

3,340 archived RIM8 snapshots, six traces: 1,240 require >2 optimistic fixed NUSIZ groups on a row; 67 require >4 in common-start even/odd row pair model. New: 68 snapshots >6 distinct starts, 60 have >6 disjoint 8-clock footprint intervals on a row. Distribution maximum concurrent footprints: 1:216, 2:1381, 3:907, 4:353, 5:368, 6:36, 7:34, 8:32, 9:13. Restricted fixed group model ignores mask, color, bus, latch state and allows extra copies blanked. Not a bound on retriggering. 900 snapshots from POKE fixtures; remaining 2440 no POKE, but CPU SET A/PC initialization used, not cold-start natural reachability proof. FR133/135/152 require six fixed groups; worst disjoint counts 7/8/9 respectively. 62 of 67 two-line failures from injected trace_worst, 5 reg_route6. FR133/135 not newly rendered in full.

## Native results

16 standard F6 NTSC 16384-byte diagnostics; bank0 diagnostic, other banks identical RIM8. 590 SDL textures + A/A 120; 574 post-startup textures identical to respective last image. One Gopher 262-line observation per ROM, extra 30/30 on FR152. Six_reset NUSIZ3 with P0 c23/36/49 and P1 c26/39/52 gives 12 nominal masks at observed positions, but three one-pixel footprint overlaps cause 6 P1 pixels hidden on AB rows (P0 priority). Composited mask oracle has zero mismatches; NOT 12 fully disjoint independently positioned objects. Three further NUSIZ1 six-reset disjoint12_c19/c20/c21 tests each yielded only six complete separated masks, so failed 12 target. Four_reset gives 8 nominal masks with 4 P1 pixels occluded, tight_reset 8 nominal with 2 occluded. NUSIZ0 reset-only negative: no visible players. Adjacent close resets can shift prior copy +2; changing mode too late can awaken old decode. No general arbitrary-position theorem.

FR152 exact six-object subset: 2 heads +4 wagons, 224 player pixels, no missing/extra. FR152 fullscene: **2 exact east RIM8 heads, 6 exact high-resolution freight masks and 3 coarse PF wagons, reference rail PF**. All 11 footprints represented across board, nine on y33. Head mask and color retained; some wagon colors follow drawing channel rather than owner. Three PF wagons not artistically accepted. Other directions, moving game, hazards, HUD, audio, dynamic scheduling and natural reachability open. Final diagnostic SHA256 3983e00c2bfcdb0b3430b2c61868053c663938cef351adc2f1c09a6f1295d2fb. Static model 21,760 board pixels exactly matched, 119 stable textures => 2,589,440 stable board-pixel comparisons. Initial ghost5 had 5 extra pixels, preserved; mode-switch c48 correction resolved. One earlier assembler long .byte failure preserved. Raw source, evidence, negatives in archive.

Dense FR152 y33 actual Gopher trace SL69: PF1 c5, PF2 c10, GRP0 c17, GRP1 c20, RESP1 c23 & c29, RESP0 c32, GRP1 c39, GRP0 c42, RESP0 c45, NUSIZ0 c50, PF2 c53, PF1 c56, RESP1 c60, NUSIZ0 c65, COLUPF c72; conservative WSYNC c75, 1 cycle residual. Gopher CL represents instruction completion. Static diagnostic code span 975B, PF tables 328B, artwork 24B, padding 141B, prefix 1468B; stub/vectors separate 12B. No new persistent RAM, no subroutine pushes in static kernel; SP FF in trace. NOT production free ROM or dynamic budget. 55B hypothesis excludes scheduling scratch/pointers/colors/fallback; only 2B smaller than current 57B. Existing sample min INTIM1. No dynamic WCET or liveness qualification.

## Recommended next research within existing authority

1. Rail-aware adaptive P0/P1 multiplexer: dense retrigger templates + sparse band handoffs + rail-only row classes, dynamic exact scheduling based on actual TIA state/latches, physical bus windows and PF deadlines. No permanent loco reservation. First solve FR133/135 and remaining three FR152 high-resolution masks, ownership colors, all orientations. Drop only provably redundant writes.
2. Hybrid body/detail with local PF and narrow M0/M1/BL details as secondary route; no silent coarse substitution or accepted final art. New standalone M/BL retrigger sweep not done.
3. Event-based replacement of 57B using existing history/coordinates and ROM row templates, active set and boundary indices with proven lifetime overlay and prep time. 55B remains hypothesis.
4. Adaptive Venetian only conflict-local details, not whole hazards/heads and not frame flicker. New native VDEL and adaptive Venetian proofs open.
5. Geometry/capacity unchanged. No later phase or production authorization.

All 30 original techniques classified for applicability; not 30 native tests. Read actual SKRAUN HEALTH VII and XXVII, LET ME OUT object-specific 30-trick review, SHOP F13, CABIN FASTMASK and FISH SLUICE HEALTH I reports; I LOVE A FISH search found unrelated text-adventure code study, no TIA technique transferred. External Stella guide, Towers hardware notes, Hugg three streams, Bumbershoot and Video Chess history reviewed. Full source links and limitations in REPORT.md. Not exhaustive cross-project or historic disassembly survey.

This is a research checkpoint, not a graphics candidate or independent verification. Preserve RIM8, COLORPHASE, TIMING CLOSURE and all negatives.