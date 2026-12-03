# WRONG TRACK! – VERIFICATION III final completed handoff

**Final disposition: VERIFICATION_PASS_WITH_LIMITATIONS.** This section supersedes the historical INCONCLUSIVE status below. Recommend frozen ROM VI as technical NTSC release candidate. MAIN decides product approval. No further ROM development, PAL or main integration authorized.

## Completed campaign, 2026-12-03
Run [47062406300](https://github.com/Odourman/WRONG-TRACK/actions/runs/47062406300), exact verification workflow commit d167581e799e4b27741570b508d2368a9fcb60d3, attempt 1, all five jobs SUCCESS. Frozen production commit 083d571b14f5616c02f3074871fc0daa5cbe1b02, ROM c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004. No approved jobs repeated. Actual independent CSV review of all 1,023,598 traced rows, 1,000,000 active Gopher frames; all 262 scanlines, zero bank/score bound errors, all input SHA-256 verified. Additional 2,000 active directed frames (2,189 recorded) brings actual total to 1,002,000 active. Stella smoke samples and restricted CPU ticks excluded.

| Profile | Active | Deliveries | Crashes | Game Over | Max score |
|---|---:|---:|---:|---:|---:|
| Adversarial | 150000 | 55 | 417 | 139 | 120 |
| Random | 250000 | 393 | 269 | 89 | 880 |
| Stress | 300000 | 763 | 307 | 102 | 1100 |
| Longplay | 300000 | 1160 | 0 | 0 | 9999 |

Longplay all 9 levels, first cap at recorded frame 258613, high=9999, 378 total same-bank level-9 resets including 53 independently identified after score cap, no injection. WT-TEST-001 PASS in actual emulator. Timing min SP251, blank21, overscan4, max completed instruction cycles18622, sampled TIA boundary checks PASS; WT-TIMING-001 PASS in tested scope. No exhaustive bus/hardware proof. All million-frame jobs have zero pixel checks; directed capture is separate.

Fresh directed RGB/TIA/input exactly reproduce prior VI bytes. Independent new audit of 2189 frames: 292768 exact expected sprite pixels, zero missing/extra, clipping, HUD leakage or map geometry errors. Probe 282016 pixel checks, zero errors. Three wagons simultaneously in 64 active rendered frames; safe/risk deliveries, collision, GO/restart. Actual TIA 1,152,844 samples, 571,224 nonzero, all 23 audio event windows increased RMS; bit-identical earlier VI/V waveform. New 36.483s MP4. No full nine-level new video, subjective listening or exhaustive manual inspection. Four profile input hashes differ, only random strategy uses seed; deterministic replay is not unique path coverage. Natural crash_kind in million-frame trace: 650 head, 343 first wagon, no second/third. Not evidence of malfunction; remaining coverage gap. No confirmed new P0/P1 functional defect. Retain prior visual negatives and clean player package. Accept limitations, no development VII recommended.

## Verified permanent archive
- [Updated full report](https://drive.google.com/file/d/1kpCUNkwIQIKhgN5QbJBgDV4LKq6u_9J8/view), expected SHA-256 73afde591dab10173c5df278ae9fb81ad0f2b7e9018d3a628caf6447b1f987a6.
- [Adversarial ZIP](https://drive.google.com/file/d/1gTIC65lF3UQETctgynmR5Ka7jrno7yaN/view), SHA da30e34122b7755fc2a0e159b49306d4ef7fa588820630b778212798e0a5fc1d.
- [Random ZIP](https://drive.google.com/file/d/1sxTkSlEM6fLe55wy8t0yX5yXAfdtXpUI/view), SHA b144d4cbbe81c3fb353b1e3fc0796da6944a6155f7640ca389df0f76911d3293.
- [Stress ZIP](https://drive.google.com/file/d/1mW79TZg6y0zHgihV9YXsu9WB2Dwp4LOJ/view), SHA 9f2bba07a6c7d01dcf52d7254afdb0a4cde70a7f8d96435b906c0771bd8ddc50.
- [Longplay and raw RGB/TIA ZIP](https://drive.google.com/file/d/1HOBbOjiOIZvisjtbMUiCNLspeJEzMd-f/view), SHA 75ef870d49bb8fa6a672fae399fa90b081989f3867bbc53450b978b6f9c41bce.
- [Fresh directed video](https://drive.google.com/file/d/1hTPryOPITvhdBGaXIvsH4BGN7HcT9TBJ/view), SHA bfa3abebcb3b8d6b84df3dc44dba598c5f2fab1c32c7d6b3fd2bd3a18c75143c.
- [Independent completion analysis](https://drive.google.com/file/d/1eyzfmBpfyikBli4TbwLRZX2wcZyOP-qX/view), SHA 4f183d7177d3d599cd98b2c9c5009b61cb365a14a21951a104221a383c772db3.
- [Completion checksum manifest](https://drive.google.com/file/d/1dlCzzam343JzEq5acCWCn_FcEzU5sFod/view).
- Previous independent evidence unchanged; old report bytes preserved in it. All new artifact archive bytes re-downloaded and hashed; full report updated in place.

---

## Historical interim handoff (superseded; prior evidence retained)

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
