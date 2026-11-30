# WRONG TRACK! – VIDEO & GAMEPLAY STRESS LAB I
## Independent retrospective audit, 2026-11-30
Disposition: **GAMEPLAY_STRESS_FAIL** for reference candidate. Full new execution campaign NOT_RUN.

Reference commit 4bd1ea1fd051ce9db092ee09343dce33a3712cd0. Drive ROM 16,384 bytes independently hashed before/after: f15ba0765dc471a149dec37e6d54e2a32f6365b4966b7e1b038a8bbec874a623. Source ZIP SHA-256 4aab138e09f09060ba5836571bea58445fddc6dc554632095e92d14ff9cec86e. Original video SHA-256 ac6aee02bdb167fa8def629d916794d8ea50ed6481858f60368a6dcd26155792. All match the original manifest.

Sources: [production package](https://drive.google.com/file/d/1XPN0BEIJbcOyUgcihJxgshTgru6wLH4_/view), [original longplay](https://drive.google.com/file/d/1kKXI-6afWSQS4FX5ktoks8cFb6KCki3f/view), [ROM](https://drive.google.com/file/d/1cTDtAWVbiaUZHCDlDgeRdcU1mBD6lshi/view).

### WT-VIDEO-001 — P0 release blocker
Independent machine analysis of every one of 18,694 frames of existing H.264 recording, with selective manual review, confirms 3,808 active bank-2 frames show GAME OVER and 240 active bank-3 frames show title (4,048/18,000 active frames, 22.49%). A one-row delay aligns recorded trace state with rendered frame; first video frame is unpaired. Repeated in four bank-2 active intervals and two bank-3 intervals. Original recording timestamps (zero-based video frames):
- 78.633 s/frame 4718: active level 3, bank 2, GAME OVER appears.
- 90.000 s/frame 5400: locomotive visible on Game Over text.
- 92.100 s/frame 5526: active level 4, bank 3, title appears.
- 93.000 s/frame 5580: locomotive and wagon on title text.
- Further active bank-2 recurrences 133.917, 180.533, 247.017 s; active bank-3 recurrence 205.200 s.

Root cause supported by source: production/game.asm Frame uses Bank to select F6 bank; Deliver increments Bank modulo four every three deliveries. SRow/DRow read Rail0..Rail5 directly. production/tables.inc bank 2 and bank 3 have Game Over/title playfield tables, respectively, instead of active tracks. Existing probe checks bank, sprite masks/positions and HUD data rather than full active playfield. A RAM-state level 9 does not establish visually playable level 9.

Required: decouple screen state from board selection; ensure active bank has matching rail tables and graph. Restrict active banks to valid maps if needed. Regression must inspect actual visible playfield independently of sprite positions and internal state. No title/GO glyphs in active play. Test all bank/level transitions, true title/GO and genuine gameplay to level 9. Do not approve current ROM.

### Additional findings
- WT-VIDEO-002 (P1): expert and cautious archived CSV.gz are byte-identical (SHA-256 1148421ccaaba1566898d3ebb8fa3727fcefc2aad201fa0de4d05f572ea75298). Both 16k active frames, 62 safe deliveries, score 620, no crashes. They are not independent behavioral coverage. Seven archived logs contain 204,000 active rows (previous summary incorrectly stated 202,000), of which 51,578 are active bank 2/3 (source-supported risk, not video-confirmed for other runs).
- WT-VIDEO-003 (P1): archived aggressive profile 1,056 points/active minute, max 720, 22 collisions, 7 Game Overs; expert/cautious 139.5 points/active minute, max 620, 0 crashes, level 9 at 103.467 s. Rate is sum of positive score changes divided by active time, not single-session score. No matched-seed comparisons or best strategy claim.
- WT-VIDEO-004 (P2): horizontal locomotive resembles a generic vehicle; recommend asymmetric monochrome chimney/cab/boiler/wheels; vertical profile and wagon distinction need visual-only evaluation.
- WT-VIDEO-005 (P2): README stale: claims 4 deliveries, life award, increasing movement speed, Fire arm and Reset clears high score. Source implements 3 deliveries, no life award in Deliver, fixed phase threshold 8, Up/Down set Armed, Fire toggles it, Reset path does not clear HighLo/HighHi. Static findings, not fresh execution.

### Limits
No local Gopher2600/Stella/DASM; local network/DNS unavailable, connector has no direct workflow dispatch. New ROM executions 0; new gameplay recording 0 seconds; new agents 0. No million-frame claim, no new seed/joystick replay evidence, no physical hardware or subjective audio listening. Existing video decoded audio 9,969,664 samples at 32 kHz, peak float 1.3029 (AAC overshoot possible), 522 frame intervals RMS below .001; no fresh event-aligned TIA assessment. Existing footage was not re-labelled as new. No PAL, no production changes and no merge. P0 is enough to reject release, not evidence that the full stress campaign is complete. Repeat full authorized campaign on corrected candidate.
