# LIVE-STATE RESOURCE CLOSURE

Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7679627408

LIVE_DESCRIPTOR_NATIVE_PASS / PF_EPOCH_RECONCILED / SHADOW_TIMING_FAIL / DETACHED_PLANNER_NATIVE_PASS_WITH_RESOURCE_DEFICIT / DENSE_H9_PARTIAL / GAME_RESOURCE_GATE_OPEN / NO_PROMOTION.

Read REPORT.md. 104 PF discrepancies reconciled across 227120 rows, 221/221 native live descriptor groups, 18/18 fixed detached plans. Shadow 1439/2100 raster262 vs control2100/2100: FAIL. Detached measured 2835..3907c, additive deficit711..2217c. Dense FR38 now7/15 H9 dots,8 missing. No production modification or whole-game fit. Fresh SMOKE_PASS.

Complete archive https://drive.google.com/file/d/13jEraAGdi4KnMuTCOpk8Yqo9AVAH_7gU/view (1560296 bytes, SHA256 ee0f9adb4fd901586e24cbee3d4b604f701f15a9f3fd6be093535937b3e5c705). 590 manifest payloads. Includes 30 diagnostic game.bin files plus original RIM8 reference, 30 distinct binary hashes overall. All 16384B.

Reassemble raw binary parts from this directory:

```sh
cat archive/part-* > WRONG_TRACK_LIVE_STATE_RESOURCE_CLOSURE.zip
sha256sum WRONG_TRACK_LIVE_STATE_RESOURCE_CLOSURE.zip
unzip -t WRONG_TRACK_LIVE_STATE_RESOURCE_CLOSURE.zip
unzip WRONG_TRACK_LIVE_STATE_RESOURCE_CLOSURE.zip -d evidence
(cd evidence && sha256sum -c SHA256SUMS.txt)
```

Earlier full archives immutable at original links and parent Git history. Research only; no main merge, LAB IX, E10, PAL or release.
