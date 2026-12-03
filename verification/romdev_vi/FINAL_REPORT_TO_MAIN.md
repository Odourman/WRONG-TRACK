# WRONG TRACK! — VERIFICATION III handoff to MAIN

**Disposition: VERIFICATION_INCONCLUSIVE.** No new demonstrated P0/P1 functional defect; product approval remains blocked by incomplete new full-emulator campaign. No production edits or authorization for ROM VII.

Frozen production commit: 083d571b14f5616c02f3074871fc0daa5cbe1b02
ROM VI SHA-256: c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004
NTSC F6, 16384 bytes. Two independent clean native DASM builds (eight invocations) reproduce it exactly. ROM V remains unchanged.

## Independent results
- 29,160 archived lossless RGB frames analyzed with new oracle: III negative 3,231 active geometry failures; IV negative 543,120 yellow HUD pixels; V negative 550 clipping frames; VI positive 292,768 exact expected train-pixel checks, zero missing/extra train pixels, zero clip/HUD leakage in sampled footage. All four train objects covered, both maps, 64 rendered frames with three wagons.
- 1,242 graph-to-rail cross-section samples, all supported. Both maps' Next/Alt tables match source graph.
- 20,088 encoded longplay frames analyzed; no gross anomalies. Missing original longplay RGB prevents exact rehash. Compression differences not counted as hardware defects.
- New independent restricted NMOS6502 machine-code harness validates actual cartridge Update/HUD/AudioTick and F6 selection, but not TIA raster or cycle timing. 1,000,000 fresh logic ticks, 943,846 active states, 497,246,161 instructions, 35,000,000 HUD byte checks, 915,848 score checks. Reference replay matches 381,672 archived Gopher state values. No RAM injection. Safe run reaches 9999 at tick 258512, high 9999, 53 correct same-bank resets after saturation. Risk run 498 deliveries, 248 collisions, 82 Game Overs; adversarial/reset 27,995 resets. These are logic ticks, NOT emulator frames.
- Fresh Stella job succeeded: 45 seconds, 2700 recorded X11 samples, both maps/title/Game Over, zero unclassified. No audio, no unique active emulator count, no proven restart.
- New Gopher2600 Actions run 47062406300: four jobs target 300k+300k+250k+150k active frames, exact builds and probe builds passed, runtime still in progress at handoff. Do not count uncompleted frames or claim fresh TIA capture. https://github.com/Odourman/WRONG-TRACK/actions/runs/47062406300
- Archived 100k stress has zero actual pixel checks; not a graphic stress pass. Prior timing 262 scanlines, maximum completed CPU instruction cycles 18622, minimum blank timer21, overscan4, SP251. Fresh full timing pending.
- Archived V/VI directed actual TIA raw audio identical, 1,152,844 samples; 23 event windows assessed. No subjective listening or fresh actual TIA audio yet.
- Historical packaging defects corrected for distribution: legacy V filename contains VI, manifest self-entry invalid, original archive lacks full source and raw longplay RGB. Separate exact build-input archive and clean VI-only player package created. Original archives unchanged.
- Rail geometry and sound largely unchanged; missile fallback wagon readability is a subjective design limitation. No new development recommended.

## Permanent delivery (downloaded back and SHA-256 verified)
Full detailed report: https://drive.google.com/file/d/1kpCUNkwIQIKhgN5QbJBgDV4LKq6u_9J8/view
Report SHA-256: 49f1f2a01f57e8621db1f92d9c44ac954098aa7b3e77d716891aae50d39fec56
Independent evidence (123 files, code, logs, images, captures): https://drive.google.com/file/d/1ARtOBvanMRKWpCrjqUSOWB9qvG_7_w15/view
Evidence SHA-256: 5567e44d875f042acea73a6c0eea8d0d5ae98734dfccea1717730fc1890ac09d
Manifest: https://drive.google.com/file/d/1oV2JQ4GYXVcWpRKkaWxvLzSru2sMr8JP/view
ROM: https://drive.google.com/file/d/12yH90dL4Z7iTyfQFhDOtHuSW1p3bMxbu/view
Clean player ZIP: https://drive.google.com/file/d/1WxhovGJ2iQoHM_QaJJXcNFt2jAedzmdl/view
Exact build input source ZIP: https://drive.google.com/file/d/1-7MplI0_CautwsFC7rbxLa3tiUNj31In/view
Fresh Stella: https://drive.google.com/file/d/1jy82JPidZe5rlcUsJCSbUNzR4CVKovMU/view
Archived directed TIA review: https://drive.google.com/file/d/1GuiytsF3z3kLBonHG6GfS2GNDcyASkcB/view
Archived nine-level longplay: https://drive.google.com/file/d/1Vm_9cKeBGWqXz80Z4k1gPvcA71htNXn5/view
Primary original artifact reconstructed from four verified Drive parts, original comparison ZIP also verified. See full report and https://drive.google.com/drive/folders/1rcyq5p0wBk9-DByoxwn2_N0EPN-W7r-f.

**MAIN recommendation:** keep ROM VI frozen; inspect completed independent runtime and raw evidence before final disposition. No ROM VII, PAL or main integration.
