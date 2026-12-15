# WRONG TRACK! — FREIGHT READABILITY LAB I R2
RAILWAY GRAPHICS → MAIN IV | 2026-12-16 | standalone probes only

Authority: issue #2 comment 7752758280; previous preparation 7752567693. No C2 edit, game variant build, integration, or promotion. C2 verification remains a separate mandate. Original 30-trick research and R2 external source review inform this bounded campaign; no new global renderer search.

## Identity and calibration
Actual approved V1 kit and X11 helper hashes checked. Initial X11 failure retained; helper achieved fresh SMOKE_PASS, native DASM, Gopher 0.55.0, Stella 6.7.1. Exact C2 ROM 44d80f0a5d39190f93290af74d8d9e03e80001627eb6f9006f899efa26c0125b; reconstructed C2 archive ac65072cd42c1ed6550a80eff18966862f135ed41ace906df3e6fb266ae65942 CRC and 1231/1231 manifest checks. Original three archive parts and old dense archive identities in input_hashes.txt. Actual C2 bank0/3 read-only sources, archived epoch RAM, raw PF bus and TIA color traces used. All 8 gate/owner situations at phase11 and four recorded successive gate66 states phase11–14. P/Q LUT nonlinear, naive per-slot OR fails; combined mask reconstruction matches actual archived bus and raw pixels. Old FR157 seven-wagon plus two-head dense strip is a coarse proxy on C2 rail, not a complete C2 state or H9 reconstruction.

## Technique and results
23 executed distinct standalone ROMs including one rejected version, 22 RGB-exact in measured board frames. Native image comparisons 4390/4390 for retained set (95,526,400 pixels), zero protected pixel deviations. Across all versions 4522/4565 exact, 43 rejected, 4386 RGB pixel differences including 3010 protected. All 713/713 complete VSYNC-to-VSYNC intervals 59736cc; retained set 682/682. Gopher traced 138/138 board frames and 32609/32609 board register/value/beam writes, including rejected initial-position variant; retained set 132/132 and 31056/31056. Board write match does not prove setup correctness. Static scheduled board maximum 75c including WSYNC. Scope: 136x160 board only, no game/HUD or original cold/warm schedules; 16384B F6 standalone, phase bank switching, 128B RIOT, one phase byte + two-byte JSR return, #44/#37. Unrolled static phase schedules are not runtime adaptive allocator evidence; ROM and RAM integration unknown.

T1: light gray $0A, white $0E, turquoise $BA on eligible odd PF rows; no fixed rail recoloring, white matched all eight gate/owner states. Foreground-only extends opaque body in true slot on intermediate even rows, does NOT independently mask rail or create separate layer; combined odd white/even gold, not full exact independent occlusion. T2 anchor: stable coarse white body with alternating even-row sprite detail. T2 replacement: substitute high-res sprite in free-Y phase, PF body fallback otherwise. T3: whole-wagon rotation with 3 phases; six wagons 2/3 visible and three 1/3 visible, max absence 1 or 2 frames. T4: complementary physical sprite row phases over stable body, plus two-phase coarse PF dense proxy; 4-phase archived motion replay. T2/T4 stable bodies all nine every tested phase; detail duty varies, gate72 four-phase one wagon gets zero fine detail, remains visible coarse. No final art selection. Sprite art 4/8px experimental silhouettes, not exact H9. Actual logical positions fixed by archive; phase plans computed offline, greedy free-Y conflict grouping with three-row guard. No real-time allocator, natural gameplay, turns, HUD preservation proof, or owner-readability playtest. Motion is 4 real archived consecutive states looped, discontinuity at wrap. No proof all layouts solvable.

## Concrete negative and fix
T2_replace_gate72: phase1 43/175 mismatch frames, 102 RGB pixel errors and 70 protected errors per bad frame, despite exact board trace and frame interval. Position routine at F9FB, PosLoop at F9FE, taken BCS at FA00 crosses page. Actual initial RESP0/RESP1 beam positions late (CL40 vs 34; CL22 vs 19). Corrected by pinning Position to FF60 in standalone banks only. T2_replace_gate72_fixed: 175/175 exact, 31/31 raster, 6/6 traces, 1553 stores. All nine bodies present; fine detail duty varies 0–100%. Retain original rejected ROM and logs. Early generator timing/position/schedule errors also retained (some early HMCLR raw captures not retained, logs/source/ROM retained). Do not combine independent successes into a game PASS.

## Media
Actual unmodified Stella texture output, native sequential raw BGRA and silent native PCM (all captured bytes zero). 60fps exports nearest neighbor, no averaging/interpolation/phase reordering. Board crop, no game audio since probes do not write audio. First five startup callbacks excluded. Some concurrent capture callback ordering errors retained in negatives; affected runs recaptured sequentially. T2 anchor final video uses contiguous ordered 338-frame subset of 355 exact frames, excludes 17 after startup; T3 and motion 355 ordered; other retained exports 175 ordered. Comparison video 175 frames at 60fps, simultaneous first contiguous sequences. Rejected gate72 video is evidence only. MP4 lossy encoding; PNG/raw authoritative.

## Disposition
STANDALONE_NATIVE_PASS_WITH_LIMITATIONS / GAME_BASE_HOLD / NO_PROMOTION. Recommend user compare white PF and replacement/fallback before authorizing any game integration. No final palette, shape or flicker acceptance assumed. MAIN must independently approve exact development base and later integration scope; qualification must account for real game kernel deadlines, dispatch/position, phase allocation, full event coverage, owner semantics, original timers and resource budget. No C2 changed. No claim independent verification, physical console or full-game qualification.

## Per-ROM results
|Probe|SHA256|RGB match|Protected errors|Raster|Trace stores|60fps frames|
|---|---|---:|---:|---:|---:|---:|
|T0_dense_control|`463aa6d6dcee99b1a58bd1b282a0e53060ba9dc21ad4fcf9166a23eb881ecc67`|175/175|0|31/31|1170|175|
|T1_closed_white|`13b88cae24c8e02e85192d22658651a6dae5eecf2e464e5cb66a2d5085f5f7bd`|175/175|0|31/31|1332|175|
|T1_combined|`5f89153ca50f8d9bf45e65ff3e47902a860df93b35a578d2724610fcb62e1790`|175/175|0|31/31|1410|175|
|T1_control|`a3357d69a677f09d4d16c7fda54fa73ccd6257cf09f412f4babdac23384554e0`|175/175|0|31/31|1218|175|
|T1_foreground|`4c1795e096e7999920bf11e93ebad4fc1b5c326830bac27c18a0b0126fbcd984`|175/175|0|31/31|1296|175|
|T1_gray|`75790a49ae7fcb61e2ddf694a32e38b23eebad4648f76a58c067d3c5d07be84e`|175/175|0|31/31|1332|175|
|T1_turq|`ea0bcbf41f8808274d7c3762fe3704bc1f8a97be01bb1f45b060682376888a6d`|175/175|0|31/31|1332|175|
|T1_white|`fda9c38cb775eea02bf65be10936f8aac28b82e685ff9a12332de0d05a5180a8`|175/175|0|31/31|1332|175|
|T1_white_gate66-owner1-closed|`2b8729b30aa20cbfa032f078bb1a313e4531c382a94cf51a9e86f9f88df45190`|175/175|0|31/31|1356|175|
|T1_white_gate66-owner1-open|`28da6bb44b1cc7ece01a49cd481e0bc228b8bf253cdbbeaf4ddc814773734cc5`|175/175|0|31/31|1356|175|
|T1_white_gate72-owner0-closed|`eea0d4869309b0d33d32b4db575342176359ec988529b8aaa089f7f55d046cd9`|175/175|0|31/31|1368|175|
|T1_white_gate72-owner0-open|`28a77390aceae46df10a435773e2184f454f8779862a03a91d3612b69907865f`|175/175|0|31/31|1368|175|
|T1_white_gate72-owner1-closed|`da987a8b6f6e90010dd8058c6e034a49fdf4c1e8f4358b7b7c46222919179c14`|175/175|0|31/31|1356|175|
|T1_white_gate72-owner1-open|`0cc0a41725baee677389594c154e991d6dd308e238a36a8af5bcf82bc166ba59`|175/175|0|31/31|1356|175|
|T2_anchor_detail|`599cacf57a02ebd3c591ac198e1513826f63f76a8a5900314360a84e1ce1f3fc`|355/355|0|31/31|1632|338|
|T2_anchor_gate72|`9806d3bd6ebe05b41bddbde0d79ba486e4f2c47a6c6d8c5699dd1242f7063ef1`|175/175|0|31/31|1607|175|
|T2_replace_gate72|`fc06b5520b61e342c17f40439ea0d9d5defe48545ee2e71b6555d8675f55581f`|132/175|3010|31/31|1553|95|
|T2_replace_gate72_fixed|`e37dbefbc038b7d066c681d78e5f139e3b5c369f70fe9e02d771a4a1daf8441d`|175/175|0|31/31|1553|175|
|T2_replace_hybrid|`0d41947adde5e896448a1ef8764d3dc09c213e83d06afcd2d4b235d1b486fde0`|175/175|0|31/31|1662|175|
|T3_whole_rotate|`7f2629a11beaf47696bcbd5673b331fe16b4a68851ad26242796f2f39ef6922f`|355/355|0|31/31|1440|355|
|T4_blinds_hybrid|`9e35f4e39936424c5f0e47dc0d1075c90d1f391016f5e7a5e43055bd489ee0ea`|175/175|0|31/31|1652|175|
|T4_dense_blinds|`a2a4daf06b0746d2f8e7d34814d016070e3c968d69f91df958be00196e480f49`|175/175|0|31/31|1281|175|
|T4_motion|`4dc65da32b6c1df7ee49ff67386f717af050c5a55e3f56bf6b044bf143aee81c`|355/355|0|31/31|1647|355|

Detailed per-frame/phase results, duty, maximum absence, row ledgers, bus/raster traces, raw pixels, source, binaries, negative results, capture scripts and exact evidence hashes are in this archive.
