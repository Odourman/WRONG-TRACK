# WRONG TRACK! — FEASIBILITY LAB II final intake

**FEASIBILITY_PASS_WITH_CONSTRAINTS.** H4 demonstrates integrated core gameplay with legible laboratory graphics. No product approval, no main merge, no PAL; ROM DEVELOPMENT remains paused pending MAIN.

R3 baseline: 4dde0dc1adfb5a6d674b4882d8f3645ce9364ba0 (SHA-256 5bb44cafb1e44565133821e39e3d48ac54362790a29575620f6472ccf36041b3).
Exact H4 source: 5397560f0c7fd12904b4488d062e0311c4deeb58.
H4 16384-byte NTSC F6 ROM SHA-256: cf96bce3bcf6bbb456e7b82c7e04ca231d2bb8c0c58f20bf82d84f5d77113a0d.
Two native DASM bank builds identical; four artifact ROM copies identical.

| Actual emulator measurement | Directed | Stress |
|---|---:|---:|
| Active frames / exact 262-line frames | 7600/7600 | 100000/100000 |
| Temporal path checks | 53193 | 699993 |
| Render descriptor checks | 47426 | 621858 |
| Car delay checks | 3640 | 43728 |
| Expected lit TIA pixel checks | 502924 | not measured |
| Growth events | 39 | 441 |
| Deliveries / 3-car deliveries | 13/9 | 223/92 |
| Safe / risk deliveries | 3/10 | 114/109 |
| Crashes / wagon crashes | 7/2 | 54/0 |
| Min SP | 251 | 251 |
| Min blank / overscan timer | 21/29 | 21/29 |

Zero errors in all applied checks. Both runs cover six switch edges. Directed TIA lit-mask checks cover 7599 frames; they are not exhaustive full-frame image comparisons. Gopher source-built v0.55.0 at 184aea439dee407b67d3889501259b09d1a2731f. Actual Stella 125 s and Gopher 126.667 s video reviewed. Exact ROM hash confirmed in native, Stella, directed and stress artifacts.

R3 72-byte dynamic PF buffer replaced by six-byte HUD. Conservative reserved RAM 52 bytes plus measured stack use four bytes, 72 bytes outside reservations. Bank span 3170 bytes including alignment + five marker/vector bytes. Active bank switching not needed: four duplicated code/data banks with marker. Motion is 8 phases per edge, 16/32/48 frame historical wagon delays. P0 engine; P1 NUSIZ copies when straight, P1/M0/M1 individually on bends; ROM asymmetric rails. H0/H1 PF-only comparative experiments were inferior visually; H2 fixed raster, H3 corrected timing and revealed one-color-clock missile offset; H4 corrected that offset. No frame-flicker scheme.

Autonomous lab decisions: repeating pickups; max 3 wagons; 1/4/9 scoring; timed gate can hit tail, loss of life and cargo; automatic reset after last life; armed alternative routes. Limitations: coarse vertical steps, rectangular missiles, shared colors, static color-band symbols, coarse HUD, no physical console test, no full audio or balance validation. CPU counter includes wait loops; timer samples provide positive margin, not an exhaustive static worst-case analysis. No independent VERIFICATION gate. Separate Y-zone sprite repositioning was not needed/integrated.

Evidence: [H4 native/Stella](https://github.com/Odourman/WRONG-TRACK/actions/runs/46313191983), [H4 Gopher](https://github.com/Odourman/WRONG-TRACK/actions/runs/46313191968), [persistent evidence archive job](https://github.com/Odourman/WRONG-TRACK/actions/runs/46313889313). Exact ROM, source, both films, CSV and JSON and SHA256 manifest in lab2/final-evidence. [Full H0–H4 ZIP, 34 entries, 55479435 bytes, SHA-256 4e61d6cee76b6db7430b75c65910f515d8b57757b651bfdf873a5ef5e37ff4f5](https://drive.google.com/open?id=19vrele--AsLd70GjNhrVRZ2N1c3Ofxkc). [Detailed Swedish report and build instructions](https://drive.google.com/open?id=11FURsUD1GjPHVAg_tc9vQUSdreR5paj0).

Recommendation: accept H4 as lab reference, not product. Next MAIN decision should address local symbols, vehicle graphics, HUD/audio, balance and independent verification. Preserve R3 and H4 unchanged.