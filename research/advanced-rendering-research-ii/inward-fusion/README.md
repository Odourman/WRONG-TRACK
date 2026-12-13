# INWARD WHEEL ORIENTATION & COORDINATE FUSION

Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7680917978

INWARD_ORIENTATION_HYBRID_NATIVE_PASS / H9_CORNER_PRIMITIVE_PASS / COORDINATE_FUSION_DETACHED_PASS / PACKED_DIRTY_DETECTOR_DETACHED_PASS / DENSE_H9_PARTIAL / GAME_RESOURCE_GATE_OPEN / NO_PROMOTION.

Read REPORT.md. 1460/1460 hybrid boards; 438/438 isolated H9/V4 boards; 1924/1924 complete raster262 across 26 replay ROMs. Dense new-art FR38 7/15 H9 dots,8 missing plus2 ghosts;30/30 complete raster. Fusion16/16 matched original coordinate outputs, overhead131..159c; pack16/16 native key/dirty comparisons, combined925..1840c. No full game fit or live incremental planner proof. Fresh SMOKE_PASS.

Complete archive https://drive.google.com/file/d/1GbcJ8iu9kBgRxG8zwZuyrdIuBS5An8Cp/view (4258057 bytes, SHA256 e411f8767f9a5e21f9be55f3cdefe4e7179eee038521c769aa0fdcdc231156a7). 1525 manifest payloads. Includes76 diagnostic game.bin files (75 unique), all16384B, original reference and all raw/negative evidence.

Reassemble raw binary parts from this directory:

```sh
cat archive/part-* > WRONG_TRACK_INWARD_FUSION_RESEARCH.zip
sha256sum WRONG_TRACK_INWARD_FUSION_RESEARCH.zip
unzip -t WRONG_TRACK_INWARD_FUSION_RESEARCH.zip
unzip WRONG_TRACK_INWARD_FUSION_RESEARCH.zip -d evidence
(cd evidence && sha256sum -c SHA256SUMS.txt)
```

Earlier full archives immutable at original links and parent Git history. Research only; no main merge, LAB IX, E10, PAL or release.
