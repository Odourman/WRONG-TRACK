# WRONG TRACK! – RAILWAY GRAPHICS LAB → MAIN
## Railway A1 – final micro-correction WT-RAIL-A-001
Date: 2026-12-04
Disposition: A1_MICRO_CORRECTION_PASS — ready for minimal independent VERIFICATION IV delta check. NOT independent approval, NOT product approval.

### Exact objects and sole authorized change
A base commit 94e73e321cc7eba2ef64d95a90cf75bddb62b73a; A SHA-256 6e215a26df58a719d1d6adad6e70ea3296c1cb0ae878eef1ff91d30cdbafb014. Frozen VI commit 083d571b14f5616c02f3074871fc0daa5cbe1b02; SHA-256 c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004. VERIFICATION IV report at bf4db8e1c0e9feda5b068dda358a7e19b2a40fd4 reviewed, including marked actual PNG from Drive 1RXX0BZd3Eei6QmW6KHkZy4B8Z1GzSZHq.

A1 candidate commit 5d5132410111370dde3bed0fff9447c9cd703628. Source blob a8df30b3c269090604a9c1ea159ccfa5ef94665b. ROM blob 771ffdeb2f473f7745c0cd5afd546b146ab4c214. A1 SHA-256 e51893e0d5fb920ac61fdbb8e6d038d89eadafcdab60ce6f31aaa1836457fac6. Exact 16384 bytes, NTSC F6, zero cartridge RAM.

Source A tables.inc line 225: one token $ff -> $f3, bank 1 Rail1 row 13. Column 8 maps bit 3, column 9 bit 2. Absolute ROM offset 6717 / $1A3D (bank-local $A3D, CPU address $FA3D); XOR $0C. VI byte $92: both target bits zero. Full VI byte replacement would incorrectly remove other approved A graphics. A1 equals A for every other bit. 16383 unchanged bytes; 2 cleared bits, no added bits. A1 retains 48 of the 50 A-added PF bits relative to VI, and all 31 originally altered byte positions (the corrected byte still contains other approved changes). Bank 0, 2 and 3 byte-identical to A. No graph, executable instruction, color, sprite, sound, RAM, HUD, PAL or main change. VI and A originals preserved.

### Native builds and exact runtime test
Local native DASM: fetched VERIFICATION IV A build-source archive, SHA-256 b5082924f45ae6a5292e19b2cfca93fb429dc726c3c12eb67ea509da56d33646, validated internal SHA256SUMS, reproduced A byte-for-byte, applied exact single-token delta, checked A1 source Git blob and reproduced A1 byte-for-byte. Four distinct 4096-byte banks, valid vectors. CI independently executed three native builds (VI, A, A1); each matches its frozen/published ROM. This is lab self-test, not independent VERIFICATION IV.

Successful run 47344247592 (workflow fix commit 94f70c145379824f9a3d5a7aa2e5008534ed2391, Gopher2600 v0.55.0 pinned revision 184aea439dee407b67d3889501259b09d1a2731f). Every step SUCCESS, including permanent branch archive.
Per ROM: 2000 active frames (1880 map 1, 120 map 2), 2189 recorded rows, all 262 scanlines. Three ROMs total 6000 active / 6567 recorded frames. 3 deliveries and 3 collisions per ROM. Exact same input bytes, decompressed CSV state/history/timing traces, raw TIA audio; rechecked locally from original artifact ZIP. Input SHA-256 255e3be3e8049505dc64f16b44e141dcaa51661700c6a306e25661234555f445; raw audio SHA-256 bf2e7055d92a8ac8a4d32fb433721c53265183ce70aa0691c37ff7c4186ef6cb (1152844 bytes per ROM). No errors reported by probe, zero clipped sprite pixels; 282016 expected sprite pixel checks per ROM (846048 total), min SP251, min blank21, min overscan5, max completed instruction cycles18617, sampled TIA boundary timing pass.

Lossless RGB comparison all 2189 captures per ROM: A1-vs-A differences confined to raw x32–39 y64–67. A1 ROI exactly equals VI across captures; 120 frames changed, 3840 expected and observed changed pixels, zero unexpected and zero missing. In the actual frame 1898, independently rechecked the three original PNGs locally: exactly 32 changed pixels and ROI equals VI. Representative comparison image visually inspected: erroneous horizontal link gone, surrounding sleepers remain. Original PNGs included. Actual synchronized MP4 36.48 seconds (2188 encoded frames; shortest audio/video mux trims one captured frame), H.264/AAC; lossless pixel audit ran before encoding. No subjective audio review.

### Permanent evidence
- Candidate source and ROM: https://github.com/Odourman/WRONG-TRACK/tree/5d5132410111370dde3bed0fff9447c9cd703628/lab/railway_a1
- Evidence archive commit 248fd48f2564182b5720352f0b5fe49fa3845800: https://github.com/Odourman/WRONG-TRACK/tree/248fd48f2564182b5720352f0b5fe49fa3845800/lab/railway_a1/evidence
- Successful Actions: https://github.com/Odourman/WRONG-TRACK/actions/runs/47344247592
- Drive archive folder: https://drive.google.com/drive/folders/19vxG0W8TtDTAEyZuiMGAcyPqJAchugTb
- Standalone A1 ROM: https://drive.google.com/file/d/155zZ8c8mlIKemXxRh3jhN7BgYONqbx-O/view
- Full build-source ZIP: https://drive.google.com/file/d/1ORFsGtHFd97NwkOMtmRGCi1uUisUFhPU/view SHA-256 052efa5cba6829736ab0a483e211d690ce68632fa6f32fd54d7265d996d08e52
- Original Actions evidence ZIP (48 files): https://drive.google.com/file/d/1ox5pmyciGYS_slDoN23zkwt38wzT9SK2/view SHA-256 a6061c446b342e6e2752e893d0f5e834cac484fe346903d60938f3a9d95d42f5. Original artifact 15846267743, ZIP hash matched locally and Drive; all internal file checksums verified.
- Direct lossless comparison: https://github.com/Odourman/WRONG-TRACK/blob/248fd48f2564182b5720352f0b5fe49fa3845800/lab/railway_a1/evidence/VI-A-A1-comparison.png
- Actual comparison gameplay: https://github.com/Odourman/WRONG-TRACK/blob/248fd48f2564182b5720352f0b5fe49fa3845800/lab/railway_a1/evidence/VI-A-A1.mp4
- Audit source and reports: lab/railway_a1/audit.py, evidence/delta.json, evidence/runtime.json, evidence/SHA256SUMS.txt.

### Limitations and recovery disclosure
First run 47344005976 stopped before the builds because shallow checkout could not access the old historical tree via git show. Only CI workflow changed to use the already preserved VI table in the checkout, with native rebuild hash gate retained. No A1 ROM or source change. Corrected run passed entirely. No full new million-frame campaign, Stella retest, physical hardware test or independent verification; deliberately scoped Gopher directed run on same known path, not unique new route coverage. Full raw RGB used during audit but not archived as a raw stream; representative lossless PNGs, derived reports and actual encoded video retained. Previous VERIFICATION IV limitations remain applicable beyond the narrow A1 delta.

### Handoff / minimal independent delta check
MAIN is requested to route A1 to existing VERIFICATION IV for minimal independent review: verify A1 hash, one byte / two bits only, rebuild from the published source ZIP or pinned source blob, confirm actual frame ROI and surrounding A graphics, and assess existing directed parity evidence or repeat targeted capture if needed. No new development campaign, no PAL, no main integration or product approval. Retain VI and A untouched. Do not treat this laboratory result as independent sign-off.
