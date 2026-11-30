# WRONG TRACK! – ROM DEVELOPMENT II / MAIN handoff
Date: 2026-11-30. Disposition: **PRODUCTION_CANDIDATE_PASS_WITH_LIMITATIONS** (not product approval).
- Exact H4 base: 5397560f0c7fd12904b4488d062e0311c4deeb58.
- Frozen production commit: 8550f35e27d031ea5e0208afd8e513ae51a31c80, branch production/h4-arcade-20261130.
- NTSC F6 ROM: 16384 bytes; SHA-256 9ec2fa57fe9d449e187fe5a9c390c5818a9b75b10e54ef34b6d8f6880f54f928.
- Main unchanged at 20e431862a82857b10c23519c4190853e09e6c1a; no merge.
- Native DASM 4 distinct banks × two identical builds. Gopher2600 v0.55.0 (184aea439dee407b67d3889501259b09d1a2731f) executed actual ROM, 18,000 directed + 100,000 stress + 16,000 expert active frames; 134,881 total counted frames, all 262 lines. No test error counters nonzero.
- All 12 switch transitions covered; 936,957 temporal checks; 985,956 position checks; 98,728 delayed-car checks; 119 collisions including 80 wagon collisions; 355 deliveries including 208 three-wagon deliveries; 4,720,730 HUD checks; 134,878 bank checks. Expert reached levels 1–9 without crashes. Directed 1,704,968 expected pixels and 1,704,968 train-colored pixels checked, no errors/ghosts. Pixel checks only in directed.
- 100 bytes declared working RAM incl guard, 4 bytes observed stack, 24 bytes outside these ranges; min SP FB, min blank timer 21, overscan 5, max completed instruction cycles 18,597.
- Two actual board geometries, 3 lives, 10/40/90 scoring, session best, title, game over, 9 levels (gate difficulty capped at level 5), TIA motor and 4 event sounds, wider locomotive with corrected +1 color-clock hardware bias. No oncoming train/separate bonus item. P4a preserved as fully verified fallback. P5a and P4a gameplay-state CSVs agree in all 134,881 rows except instruction_cycles.
- Gopher actual gameplay video 311.57 s with TIA sound. Separate Stella real 35 s video (silent). Reviewed representative real frame sequences. No full manual playtest, listening assessment, physical console test or independent verification. Simple missile car silhouettes and limited map variety remain; human balance/visual quality requires MAIN review.
- Research selectively reused H4 instrument, prior PACHINKO/HEALTH/30-trick principles; not exhaustive 30-trick retest; TEST TOOL LAB separate source not retrieved.
- Evidence stored permanently in production/final-evidence/P5a on this branch. Archive workflow 46326511040 SUCCESS.
- [Native](https://github.com/Odourman/WRONG-TRACK/actions/runs/46326024056), [Gopher](https://github.com/Odourman/WRONG-TRACK/actions/runs/46326024063), [Stella](https://github.com/Odourman/WRONG-TRACK/actions/runs/46326024065).
- [Complete ZIP with source, ROM, raw data, video, screenshots, instructions, report and manifest](https://drive.google.com/open?id=1KLPO73GAsluiuFPOx_50bbFbBsXe_XJh); SHA-256 7b4f969796e16c9b687f07acb303190dfab5155bbbfad98e5688d714e4716374.
- [ROM](https://drive.google.com/open?id=12BmZbFXx6s-gopOvRWqNt0zqwm1MB51z), [longplay](https://drive.google.com/open?id=1xeVSjHxyLIa050BuUWnYEblOe66bSvwK), [detailed Swedish report](https://drive.google.com/open?id=1QzMgN3bgVx_eF2-QFjH9r-cBZ-JAzHdQ), [external manifest](https://drive.google.com/open?id=1gl2TQQhetawv0afWZU-NIIFsO1Mc-6g9).
MAIN to review exact P5a candidate; no main integration authorized.
