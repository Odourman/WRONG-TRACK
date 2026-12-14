# B1 PLATFORM MICRO-CORRECTION

Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7711982668

B SHA256 8e7f3065c7b945713560260298641046dd4c01e97e9b91dfd58f6227d5578b12. Native DASM B1 SHA256 9514010a28cc61c08fa62c14da1240e8aa8b86fbfaef1fd41cac7a573842baa8, 16384B NTSC F6. Exactly one changed byte: bank0 Rail2[106], offset $66A, $00->$F8. Platform x60–99 y120, one scanline, gold, 4 clocks beyond roof both sides. No code, other table or RAM changes. Fresh approved shared kit SMOKE_PASS. 600 actual Stella texture callbacks, 478 visible boards; all 478 monotonic protected-pixel matches to B, all exact predicted new platform pixels, zero unexpected pixels among matched boards. Open/closed callbacks 181/343. 10s actual Stella clip with TIA audio, global tempo alignment; no completed delivery visually proven in excerpt. Three Gopher diagnostic runs interrupted by execution limit: complete identical log prefixes 3078 solo, 3006 route6, 2994 worst_duo checkpoints, total 9078 of planned 10800, 1511 complete raster samples, 1504 normal, all seven inherited exceptions and original TIMINT=true at frame462 PC f2af observed. No full regression completion or independent verification claim. WT-TIMING-001 open. No promotion or main merge.

Complete reproducible 64-entry manifest evidence archive: https://drive.google.com/file/d/1d6wO6UfXR4tyS39xx8KZLpkKJyTWhPer/view
SHA256 dc73d36541f7241f2093be6840ff8bf0302a67ba2cd40f1b76900744850dcff6
ROM: https://drive.google.com/file/d/135Ye1NFyq0us5ddoPGSItj1ONeptqmXh/view
Gameplay: https://drive.google.com/file/d/14_7nl6H7Lk2HsKaYp6FHxU0TUjwR3f3D/view
