# RIM8 → USER-DESIGNED FREIGHT RECONSTRUCTION

FREIGHT_RESEARCH_PARTIAL / NATIVE_RENDERING_SAMPLED_PASS / NO_PROMOTION.
Authority: issue #2 comments 7676322320 and 7676125597. RIM8 remains immutable. No main integration. COLORPHASE is the preferred sampled working comparison candidate, not final artwork. All 24 selected locomotive art bytes and banks 1–3 identical to RIM8. ROM 16384 bytes NTSC F6 SHA256 a6bc396488a5f05644de43bb513e92b284078c407b11d7b635820b8bfdd4204a.

Fresh official SMOKE_PASS. All 17 principal ROMs rebuilt byte-exact. COLORPHASE 3340/3340 262 lines, no differences in sampled first 89 RAM bytes/FR/SL from paired RIM8, all 3340 guards intact, sampled stack max 6/10, minimum sampled INTIM 1. 453/604 non-startup textures matched board oracle, 151 unmatched. 18/18 observed max-19-run states matched. 21 count-fixture combinations match in seven control/working versions. No exhaustive WCET or physical verification.

Four distinct experimental methods: LUT gaps, reordered phased kernel with color/shape, fixed-position sprite reuse and precomputed directional masks in isolated nine-wagon display lists. Exact provisional FE FE AB 54 proven in NUSIZ diagnostic together with both original RIM8 locomotive masks at fixed positions, not dynamic nine-wagon proof. Four static direction-profile diagnostics 0 board-pixel differences, not playable. PF two 4-clock cells per 8px wagon, current 57B/19-run schedule, cannot directly encode 8 arbitrary horizontal bits. Naive 136-row four-PF-byte buffer requires 544 bytes. Missing original wagon sketch: provisional bytes used. Individual moving wheel/coupler/detail and collision-legibility goals not fully achieved. STRIPE8/FLIP and COLORFULL/FLIP timing failures preserved; latter 279/600 normal raster lines each. Raw intermediate position experiment captures overwritten, first script preserved.

## Archive
Concatenate the 9 binary archive parts in lexicographic order (e.g. `cat archive/WRONG_TRACK_FREIGHT_CORE.zip.part* > WRONG_TRACK_FREIGHT_CORE.zip`). Exact 7,323,206 bytes, SHA256 f45107987e4f566e1d1d0b353e5d2612de585d099617bd7053a79cea79b2ef56. 960 individual files plus manifest, including all assembly/ROMs/listings, full REPORT.md, reproducibility scripts, screenshots and TIA-audio videos. Uncompressed raw data archived separately on Drive (131 files + manifest, 57,479,399 bytes, SHA256 2eaf0e6e50e2c5b2c51c76a3902b09f013669555a653d65c075f5931fe99c9d8).
- CORE: https://drive.google.com/file/d/19pMsb8zOJ-lGv2S0PfHhMV0kNhl9Po6a/view
- RAW: https://drive.google.com/file/d/1CEZXs2EybgJbr2zXwke0WfiHkxdJHYuv/view
- ROM: https://drive.google.com/file/d/126JdMck0CUA04LumFNdGHcp1_EWjBvHB/view
- Gameplay: https://drive.google.com/file/d/1v264WxTNUy_wKbiV1Nd7DH-iqPfgO9BU/view
- Comparison: https://drive.google.com/file/d/1XY_l0oZ1s5FOW9kMhHjmeQ1B8am4I3fz/view

Drive metadata SHA256 readback matches local CORE/RAW/ROM. Raw captures stay on Drive, not duplicated in Git history. Art review required; no promotion, no LAB IX/E10/PAL.
