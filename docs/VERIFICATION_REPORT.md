# WRONG TRACK! NTSC reconstruction: verification report

## Candidate identity

- Platform: Atari 2600, NTSC.
- Mapper: F6, four distinct 4 KiB banks.
- ROM size: exactly 16,384 bytes.
- SHA-256: `0b9284e8b4ee878dc305885dbb6e6f84393fed95e68ef0b2c9263c628ae293e0`.
- Source candidate before this report: `6654074888a178d19b4fb01bbe92804ff9e1a782`.
- PAL development remains paused.

## Build and deterministic route checks

The four-bank DASM build completed and verified bank sizes, reset vectors, distinct bank contents, final ROM size and hash. `tools/build.py` also creates a ZIP with a SHA-256 manifest and checks the archive CRC and embedded ROM.

Gopher2600 frame-stepped route traces passed: start, route choice, freight pickup and attached-wagon state, delivery, packed-BCD scoring, streak bonus, hazard collision, life loss and route reset. Score advanced from 0 to 5 and then to 15 (packed BCD `$0015`); a collision reduced lives from 3 to 2. Logs and summary are in `build/evidence/`.

## Emulator recording and visual review

GitHub Actions Stella capture: run `46275854710`, artifact `15316111402`. The recording is 305 seconds, 800x600 H.264 video with AAC audio. It contains a title segment and multiple runs; six extracted screenshots and the input log are included in the evidence directory. The captured ROM's hash matches the candidate hash exactly. FFmpeg confirmed audio and video streams; audio is present throughout the recording.

I reviewed the title, 30-second, 90-second and 300-second emulator images plus a 30-second-interval contact sheet. They show changing palettes, multiple horizontal routes, locomotive/hazard/cargo markers and score progression. The visual result remains highly abstract and sparse by commercial arcade standards. Switch state is communicated by the selected route indicator and armed color; a detailed physical turnout animation is not implemented. This capture used a scripted controller, so it is not human playtesting.

## Resource notes

- ROM: 16,384 bytes (four distinct 4,096-byte banks).
- RIOT RAM: 52 bytes used; 76 bytes free.
- Stack: static call-depth estimate of two nested JSR levels, or four bytes; no recursion or IRQ use.
- Raster: 192 visible scanlines, 37 nominal NTSC VBLANK lines and 26 overscan lines. The kernel shortens its VBLANK wait to account for game logic. Static instruction counting estimates a worst regular track-row path near 74 of 76 CPU cycles, including indexed-read page-cross penalties.
- CPU-cycle budget is a source-level estimate, not a full cycle-by-cycle trace or physical-hardware timing proof.

## Scope and limits

Verified gameplay includes lane selection, switch arming, train movement, cargo pickup/delivery, streak scoring, hazards, collision/life loss, changing palette sets, sound effects, title, score display, high score within a power session and Game Over state. The long recording demonstrates multiple scripted rounds, not sustained human enjoyment or balance. There was no physical Atari 2600 test and no human play session. Route layouts repeat with procedural target/hazard choices; high score is session-only. The available video is evidence of the implemented candidate, not proof that all requested design goals have been met.
