# WRONG TRACK! – VERIFICATION IV
## Final railway graphics delta verification – 2026-12-04

**Disposition: VERIFICATION_PASS_WITH_LIMITATIONS.** Recommend A as final technical NTSC candidate subject to MAIN's explicit visual acceptance of WT-RAIL-A-001. No demonstrated P0/P1 functional or raster regression. Retain VI as frozen reserve; if zero visual ambiguity is a hard requirement, retain VI. Product decision belongs to MAIN.

## Exact identity and independent evidence
Experiment commit 94e73e321cc7eba2ef64d95a90cf75bddb62b73a.
A SHA-256 6e215a26df58a719d1d6adad6e70ea3296c1cb0ae878eef1ff91d30cdbafb014.
VI commit 083d571b14f5616c02f3074871fc0daa5cbe1b02, SHA-256 c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004.
NTSC F6, 16384 bytes. Two clean independent native DASM builds reproduce A exactly. Exact A table Git blob de8e241662710903da68a5fcd1eadf184b091289. Only 31 bytes differ (14 bank 0,17 bank 1), all within Rail0–Rail5 ranges. 50 PF bits added, zero removed. Banks 2/3 identical, code and graph identical. 138 edges/1242 cross-sections supported. Six switches unchanged.

**WT-RAIL-A-001 (P2 visual ambiguity):** map 2 bank 1, PF row 13 cols 8–9 zero-based (raw RGB x32–39 y64–67), added single crossbar between separate parallel rail pairs. No corresponding logical graph connection. Not a complete double-rail path, but possible misleading visual choice; explicit MAIN acceptance required. [Marked actual screenshot](https://drive.google.com/file/d/1RXX0BZd3Eei6QmW6KHkZy4B8Z1GzSZHq/view). No fix attempted.

## Fresh execution and pixel/TIA verification
All 15 jobs successful across [main](https://github.com/Odourman/WRONG-TRACK/actions/runs/47336368176), [switch](https://github.com/Odourman/WRONG-TRACK/actions/runs/47337105503) and [outer-loop](https://github.com/Odourman/WRONG-TRACK/actions/runs/47337973814). Gopher2600 v0.55.0 pinned revision 184aea439dee407b67d3889501259b09d1a2731f.
- Main 102,000 active frames per ROM; supplemental 16,000 each. Total 118,000 actual new A frames +118,000 VI, 121,677 traced rows each. Exact CSV/input equality between each pair. Supplemental sequences are prefixes of random trace, not additional unique paths. Prior 1,002,000 VI frames and lab evidence not counted as new A frames.
- All 262 scanlines; min SP251, blank21, overscan4, max completed instruction cycles18619. Sampled TIA boundary checks passed. Main A 242 deliveries (109 safe/133 risk), 130 three-wagon deliveries, 100 crashes, 32 Game Over. Longplay all nine levels, 77 safe deliveries, no crashes or Game Over, score770.
- 58,976 lossless RGB frame pairs, 57,996 active rendered per ROM. All 138 edges, 12 switch exits, 1104 locomotive edge/phase states. 1,336 active frames with all three wagons. 8,415,872 exact expected sprite-pixel checks; 20,801,152 expected changed rail pixels, identical observed count, zero unexpected/missing delta, confirmed clipping/HUD/sprite/rail-color/map errors. Initial first stress frame state-alignment flag explained with independent preceding-phase check; original log retained. Not every wagon configuration or hardware state exhaustively covered. Main random/aggressive 60k frames have no pixel checks.
- Five raw TIA pairs, 30,932,464 samples per ROM, byte-identical. 541 event windows all nonzero, 534 RMS increase, seven same-waveform stress exceptions. No subjective listening claimed. New 20,088-frame 334.8s actual longplay with TIA audio; alternate synchronized copy trims 5808 startup audio samples only. New Stella smoke 25s/1500 captured samples, no audio, excluded from active-frame count.
- No new A 9999 saturation test or natural v2/v3 collision proof; unchanged VI code evidence reused. Physical hardware and subjective controls/audio/rail interpretation remain limits.

## Permanent delivery
All 27 Drive files uploaded, re-downloaded and SHA-256 verified. Full report, 15 original Actions artifacts, build/source/ROM/player, media, scripts, CSV, JSON, audit and manifests preserved. Full index inside analysis archive. Original lab and VI untouched.

- [Complete independent report](https://drive.google.com/file/d/1eYtcldUM3PJWz5D12W23rmfBSOQ5LWol/view), SHA-256 7d413d18e2560c4c618419a3ca2412946029189d292185c1b566a9bbf74f5611
- [Independent analysis archive (127 entries)](https://drive.google.com/file/d/1umjScVJ41BqGaP71j-tPC7F1CxI5_8JF/view), SHA-256 74d19dcd0930c57cadc71b8fa950bf35064fdfff856b402462fa898ca68dc7ea
- [SHA-256 manifest](https://drive.google.com/file/d/130g9EzcPug8j8a3r0dQz1VQ3d7BxMgvY/view), SHA-256 e47116e9d3fe2dcab861a8c624402dcf4781a8e337eabc61498c6027ab11abe5
- [Dedicated archive folder](https://drive.google.com/drive/folders/1i8Ajw2AVP6yk7Cq7091fZI9jci5FQiv-)
- [Exact A ROM](https://drive.google.com/file/d/1izMgl8kIAolQJy3_oR7YJcgqaooV5Ppe/view)
- [A-only player ZIP](https://drive.google.com/file/d/1DjVWmugDkKpFyEc22AlkZ0pzPj2NyIrK/view), SHA-256 f910f8b0254f0983cfd6f492429d31b35588a227b3122677b0ecf0dc4e006e8a
- [Exact build inputs/instructions](https://drive.google.com/file/d/14JNSVXN2IWvievpAkbleGD8cUFGTSgvl/view), SHA-256 b5082924f45ae6a5292e19b2cfca93fb429dc726c3c12eb67ea509da56d33646
- [New synchronized longplay](https://drive.google.com/file/d/1BW0Fe-SAOvmDm_8PRruS4Vo4bercdG0w/view), SHA-256 82f6bf0612382d6870bcb5de645eea4a896c56af448cb90ec0878e526867e4d5
- [Original Actions longplay](https://drive.google.com/file/d/1oyElvTQtENJI1ob-ledvx2k3r09POG7H/view)
- [Actual map 1 comparison](https://drive.google.com/file/d/1_EBcg_z5OuaP_MEM5SR90H5GZAHAZ9Hv/view), [map 2](https://drive.google.com/file/d/1vyfaXrNGVvU8uJ0YkOAtvsQPSSZGrsFh/view)
- [Stella capture](https://drive.google.com/file/d/1Cw2nA88MSCfElWUiW8_GBp_VCmigfULQ/view)
- [Frozen VI reserve](https://drive.google.com/file/d/12yH90dL4Z7iTyfQFhDOtHuSW1p3bMxbu/view)

Only verification workflows and report on separate branch. No candidate modification, kernel work, ROM DEVELOPMENT, PAL, mechanics change or main integration. MAIN decides product approval.
