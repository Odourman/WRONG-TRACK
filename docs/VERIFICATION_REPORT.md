# WRONG TRACK! NTSC reconstruction verification

## Candidate identity

- Target: Atari 2600, NTSC, F6 mapper.
- ROM size: 16,384 bytes (four distinct 4,096-byte banks).
- Candidate SHA-256: `0b9284e8b4ee878dc305885dbb6e6f84393fed95e68ef0b2c9263c628ae293e0`.
- Region status: NTSC only. PAL work remains paused.

## Build and route checks

The local DASM build completed all four banks, verified each bank size and reset vector, verified all bank payloads are distinct, concatenated the image, and created a CRC-checked ZIP. The rebuilt candidate was frame-stepped in Gopher2600 HEADLESS.

The scripted safe route passed two freight pickups and deliveries. The packed-BCD score advanced from 0 to 5, then to 15 after the streak bonus; cargo attached before each depot and detached on delivery. The deliberate hazard route reduced lives from 3 to 2 and reset the route. The complete raw route traces and summary are under `build/evidence/`.

## Visual kernel change

The HUD raster was expanded from five to ten scanlines by doubling each 3x5 glyph row. It retains the five-character title and four-digit score; its fifth digit alternates between selected route and delivery streak. The title text is white for contrast; the HUD and locomotive turn gold while a switch is armed. The NTSC visible kernel remains 192 scanlines with 26 overscan lines and 37 nominal VBlank lines (11 lines are used by the game kernel's adjusted wait).

A 305-second Stella capture on the exact candidate is still required; previous video belongs to preceding ROM hashes and must not be presented as footage of this build.

## Resource budget

- ROM: 16,384 bytes total; four distinct 4,096-byte banks.
- RIOT RAM in use: 52 bytes (`$80-$9E`, `$A9-$BD`, and HUD buffers `$AA-$B8` overlap that span, so counted once). Free RIOT RAM: 76 bytes (`$A0-$A8`, `$BE-$FF`).
- Stack: page 1; code is non-recursive. A static maximum call-depth/cycle audit has not been completed, so no peak stack-byte or CPU percentage is claimed.
- Raster: 192 visible lines plus nominal NTSC blank/overscan budgets. Static instruction counting puts the worst regular track-row path at approximately 74 of 76 CPU cycles, including up to three indexed-read page-cross penalties. This is a code-level estimate, not an emulator trace or physical-hardware timing proof.

## Verification limits

Gopher2600 identifies the image as F6 and the deterministic route checks cover start, lane selection, cargo attachment/delivery, streak scoring, and hazard life loss. The checks do not establish human playability or long-term balance. Stella screenshots and the final recording must be reviewed visually; automated controls are not a human playtester. No physical Atari 2600 test or human play session was available.
