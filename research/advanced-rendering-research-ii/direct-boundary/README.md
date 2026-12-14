# DIRECT BOUNDARY EMISSION & SHARED EVENT ARCHITECTURE
Authority: MAIN II issue #2 comment 7684156403. Research only; no promotion. Parent 2baf19b41668e7ee26c4ce882f934aa05b997aed.

Disposition: DIRECT_DESCRIPTOR_PRODUCER_PASS / DIRECT_RASTER_DECODER_CPU_FAIL / SHARED_57B_PF_KEY_SCOPED_PASS / FUSED_AND_EMIT_CPU_FAIL / ORIGINAL_TIMER_CONTROL_SCOPED_PASS / RESIDUAL_COMPARATOR_SCOPED_PASS / H9_PARTIAL_UNCHANGED / GAME_RESOURCE_GATE_OPEN / ARCHITECTURE_DECISION_REQUIRED / NO_PROMOTION.

Archive 1408303 bytes SHA256 07b52d510640130f0937c5b6a0f5cc79ea5b648ec628b697f6c38d341fdae987, 374 verified payloads, 14 distinct new 16384-byte NTSC F6 ROMs. Drive https://drive.google.com/file/d/1QtLpiIZdDf93OzNKncfzKkOOSdZwsiJ0/view . Prior exact UNIFIED archive dependency, not duplicated: https://drive.google.com/file/d/1Gv-32j_5DAMmand2e_85hMPYtJRYjsKS/view SHA256 7fb323c24b2ab7fa292f094a957bf1d4df7c57e7be1ce2180e6d72aaef3c64da. All five prior archive manifests and CRC reverified. Fresh approved toolchain SMOKE_PASS, four 1800-frame regressions and Stella input/restoration.

Reassemble:
```sh
cat archive.part-* > WRONG_TRACK_DIRECT_BOUNDARY_RESEARCH.zip
sha256sum WRONG_TRACK_DIRECT_BOUNDARY_RESEARCH.zip
unzip WRONG_TRACK_DIRECT_BOUNDARY_RESEARCH.zip
sha256sum -c SHA256SUMS.txt
```
See wt_direct_boundary/REPORT.md, REPRODUCE.md, SUMMARY.json, ROM_INVENTORY.json, raw/, media/. Three binary parts match independently computed local Git SHA1.

All three detached producers 2096/2096 real and29/29 synthetic PF-equivalence. Descriptor37B producer -109..413c, but native rank decoder152..618c (732 checks) exceeds76c scanline. EMIT direct from original Paint masks +383..1461c, 290/2096 timer expired, destroys key. FUSED direct from original sorted boundary work +971..2686c, 1723/2096 expired, preserves injected nine-byte topology key alongside 48B stream arena. Host9B key3340+2096 roundtrips; not active native cache, full 40+51B deficit34 remains if retained. Original #44/#37 dynamic diagnostics, five real states, no game work, all25/25 exact board textures each: original split30/30 262-line frames and +392c strict estimated minimum margin, EMIT12/30 and -1052c, FUSED6/30 and -2192c, unsplit FUSED0/30 and -2952c. Residual coarse/fine comparator original masks30/30, EMIT18/30; precomputed V4 proposal, zero fine wagons in full-nine fixture. Stack8/9B observed; no whole-game liveness/ROM fit. Original game injected four contact signals and SELECT path observed (18 checkpoints), not new renderer integration. Six H9 missing unchanged; no new H9 closure. DOTTED and SINGLE ROW immutable. Recommend retained DOTTED COMBINED baseline and pause repetitive compaction; separate user decision on alternative architecture or concession, no automatic changes. Independent verification separate.
