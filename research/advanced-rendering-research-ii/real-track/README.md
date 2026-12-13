# REAL-TRACK STATE & MULTIPLEXER FEASIBILITY

Research only. Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7678281483

REAL_TRACK_ADAPTIVE_NATIVE_PASS / FULL_NINE_NATIVE_SELECTED_PHASES_PASS / UNIVERSAL_DENSE_AND_GAME_RESOURCE_GATE_OPEN / NO_PROMOTION.

All 3340 archived states analyzed; 6467 active head positions reconstructed exactly. 51-state real diagnostic replay from test_worst_duo FR38–88; 17/33 full-load source frames exact nine high-res wagons and both RIM8 heads, 16 fallback; 18/18 postdelivery exact. 109/109 adaptive native captures match scoped models, 109/109 complete raster262; 38 full-nine exact captured boards. Eight dense position classes. No universal planner or production integration. See REPORT.md.

Complete archive (951 manifest payloads, 79 new ROMs including negatives, prior checkpoint unchanged): https://drive.google.com/file/d/1rxgCRo97pP_9gAYCuSY-lfrgj6EYdTe-/view

Git archive identical bytes split into 25 raw binary parts, not text. From this directory:

```sh
cat archive/part-* > WRONG_TRACK_REAL_TRACK_FEASIBILITY.zip
sha256sum WRONG_TRACK_REAL_TRACK_FEASIBILITY.zip
unzip -t WRONG_TRACK_REAL_TRACK_FEASIBILITY.zip
unzip WRONG_TRACK_REAL_TRACK_FEASIBILITY.zip -d real-track-evidence
(cd real-track-evidence && sha256sum -c SHA256SUMS.txt)
```

Expected size 10863869 bytes, SHA256 9f358b0b7ca46ce0819bff3adb57155f3bcc09a2b8b9e5de36c0a90ea5902059. Read REPRODUCE.md inside archive. Main unchanged; no merge or release. Diagnostic adaptive ROM SHA256 be47e3f56fa6eacc79db6de9542986d1c4b290ee94a1bc6af0a03a07a05b3549. Actual fresh official SMOKE_PASS.
