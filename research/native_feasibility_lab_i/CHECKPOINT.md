# ATARI 2600 NATIVE FEASIBILITY LAB I — MAIN II handoff
2026-12-10 | PARTIAL_NATIVE_FEASIBILITY / NO_PROMOTION

Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7564382092
Rev V base 53aaa147d7a9ab3cb238ac26ac06d70156d2209a; design archive 47/47 manifest checks passed.
Actual approved V1 SMOKE_PASS; native DASM, Gopher2600, Stella. Eight isolated 16384-byte NTSC F6 ROMs. No production integration, E10, or release.

- P0: A/D same-row 255/255 complete 262-line frames each; actual Stella captures 180/180 each with 7/8 PF components respectively plus both locomotives. Dynamic runtime 42-byte mask, 259/259 complete 262-line frames, 24 hardware contact samples; 276/300 frames with 8 PF components, 24 with 10–13. Table path 66 cycles, dynamic 72, GRP1 write at color clock 95 blocks arbitrary-X qualification. Full geometry/pixel/contact parity and perceptual wagon smoothness open.
- P1: 581/581 native contact union fixtures, seven interval types, 650 -> 581 table bytes and 13 -> 1 union workspace byte. P1B 32/32 isolated stable-ID and simultaneous coupling/spawn exclusion fixtures. Native motion-to-table index and integrated persistent/fatal state open.
- P2: 5400 independent BFS cells, 137700 tied distance-choice cases, zero differences. 1200/1200 native dense and packed lookups. 31–32 vs 69–151 cycles incl call/return, 480 valid timed samples. 3375 -> 1200 dense data bytes before pointers, forced-prefix host proof only. Integrated RAM/stack/bank and full AI WCET open.
- P3: native B6 active motor vs AP3 fixed-frequency motor, 33 register samples each, actual Stella PCM; nominal 15 Hz pulse, captured envelope ~14.31/14.51 Hz (unresolved difference); user listening and complete effects/gating not qualified.

Full lab report, source, ROMs, fixtures, raw logs, listings, smoke evidence and verification script: CORE ZIP (173 entries plus manifest), SHA256 0706ec22a7b64ba9cd61df74eef26cf283c1123cfc3eb5d324fbc6e9e9b17a01. Actual video/WAV/PNG MEDIA ZIP (18 entries plus manifest), SHA256 7094e763865818afe2435df9d1f03de99bcb1301a5d31119fd7efbe60784560e.
Complete archive (214 entries plus manifest, including raw PCM/lossless/negative media), SHA256 21638b610018206dae56dc5cb18400dcee1b0befcde381527d366a0463f5de63, size 7459179: https://drive.google.com/file/d/1gx4ieByPtEiwWLXsa_rsj9J31E9lt09v/view
Drive core https://drive.google.com/file/d/1uIKNY47xfnneSEtBYmTW6rrx2X4sZHw7/view
Drive media https://drive.google.com/file/d/1tuHDFoz9BuKf3g6ss30-zt_MMOSnvH0l/view
All three Drive metadata SHA256 verified; full ZIP GitHub connector transfer failed (HTTP/2). Core and media committed separately. See lab/REPORT_TO_MAIN.md in core for reproducibility and exact scope. Keep D with matched A fallback, dense junction routing and contact-type union as research candidates. No integration authority implied.