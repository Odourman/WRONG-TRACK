# WRONG TRACK! ROM DEVELOPMENT IV — final production-candidate report

**Disposition:** targeted correction implemented; candidate is ready for independent MAIN/VERIFICATION review, not product-approved. Branch: `production/romdev-iv-critical-bank-graphics-20261130`. No merge to main.

## Candidate and checkpoints

- Base: ROM DEV III `4bd1ea1fd051ce9db092ee09343dce33a3712cd0`, SHA-256 `f15ba0765dc471a149dec37e6d54e2a32f6365b4966b7e1b038a8bbec874a623` (retained reference).
- Reserve: P5a `8550f35e27d031ea5e0208afd8e513ae51a31c80`, SHA-256 `9ec2fa57fe9d449e187fe5a9c390c5818a9b75b10e54ef34b6d8f6880f54f928` (retained reference).
- Checkpoint A, bank fix: 16,384-byte F6 NTSC; SHA-256 `438f7f8a708cbe65f2b82beed99140373fe3c838c567e992e505766c17a3c9f4`.
- Final candidate: 16,384-byte F6 NTSC; SHA-256 `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`.

## Bank correction and independent visual control

The original frame dispatcher incremented the active cartridge bank modulo four. Once gameplay entered physical banks 2/3, the game rendered Game Over/title graphics in play. The new dispatcher chooses screen state first: title → bank 3; active → `(level-1)&1` (maps in bank 0/1); Game Over → bank 2. Level progression continues at level 9 while the active map remains bank 0. Delivery no longer increments the cartridge bank.

The pixel verifier captures actual Gopher2600 screenshots, then independently compares rail-map pixel masks rather than trusting the production bank value. It fails the ROM III negative controls: active-forced bank 2/map-0 similarity 0.598 and bank 3/map-0 similarity 0.609. It passes the corrected active forced-bank tests at 1.000 similarity for both normalized map banks. The two genuine gameplay maps differ by 13.68% of tested pixels; title and Game Over differ from active maps. Screenshots are in `tests/visual_gate_final/`.

## Graphics and play

The P0 locomotive is now an asymmetric monochrome steam silhouette (chimney, cab, long boiler, front and wheel row) mirrored for reverse travel. P0 NUSIZ duplicate-copy rendering is disabled. P1 wagon graphics have a separate roof/body/wheel pattern. The two missile-drawn trailing wagons remain slimmer because TIA missile width/positioning cannot reproduce an independent full player sprite cleanly without changing the kernel. Actual screenshots include horizontal/vertical travel, 3-wagon train, crossings, title and Game Over.

The risk/reward scoring and audio remain unchanged from ROM III: matched profiles now deliberately vary route, load size and timing. Same ROM, same seed (20261130), 20,000 emulator frames each. Results are summarized in `tests/AGENT_PROFILES.md` and raw per-frame logs/JSON are in `tests/final_agents_v2/`. The strategic profile earned 1,220 vs cautious 770 through six risk deliveries, but lost two lives vs none; all-risk aggressive earned 720 and lost 16 lives over repeated restarts. This provides a clear but costly premium. No scoring/difficulty constants were altered.

## Verification executed

- Native DASM bank builds use repeat-build comparisons; each bank is 4,096 bytes and final concatenation is exactly 16,384 bytes. (Final build log and Action run are attached after branch publication.)
- Actual Stella 8 libretro run: 105,000 frames; 104,900 active gameplay frames; all nine levels reached; eight level transitions; 98,692 frames continued at level 9; no active bank 2/3 observations; 406 safe deliveries; no crashes under cautious route. Raw trace/audio: `tests/final_100k/`.
- Seven matched-seed profiles: all seven outcome logs differ; see profile matrix.
- Actual Gopher2600 captures report 262 total scanlines in tested screen states. Stack pointer sampled at `Coord` was `$FB` (four bytes used). `INTIM` sampled at `WaitOver` ranged 1–10 on 120 frames; timing reserve is narrow and remains a review point.
- The longplay A is 18,300 NTSC emulator frames (305 seconds at 60 Hz), includes audio, reaches and continues at level 9. B–E records are generated from the exact final ROM for graphics, risk/reward, stress and comparison.
- Machine frame analysis and representative image review are stored in `deliverables/video_analysis/`; audio is present and nonzero in captured TIA PCM. This is emulator-agent play, not human hardware testing.

## WT-VIDEO disposition

| Finding | Result | Evidence / remaining limit |
|---|---|---|
| WT-VIDEO-001 bank/map regression | **Corrected; negative control verified** | Independent screenshot mask detects ROM III active bank 2/3 failures and passes ROM IV maps. Levels 1–9 and post-cap continuation visible in active-only banks 0/1. |
| WT-VIDEO-002 byte-identical cautious/expert logs | **Corrected in test agents** | Seven genuinely distinct matched-seed joystick/control profiles and logs. Does not change ROM gameplay code. |
| WT-VIDEO-003 risk/progression evidence | **Measured; balance retained** | Matched seed results show the risk premium costs lives. No balance constants changed because evidence shows meaningful risk reward and a valid cautious route. Single-seed agent study, not population statistics. |
| WT-VIDEO-004 locomotive/wagon identity | **Improved and screenshot checked** | Steam silhouette is asymmetric and distinct from wagon; missile cars remain less detailed than P1 wagon due to TIA resource constraints. |
| WT-VIDEO-005 stale instructions / bad totals | **Corrected** | README and this report reflect three deliveries per level, no life award, fixed movement phases, Up/Down arming, Fire toggling, and session high score retention. Historical report's 202,000 vs 204,000 row sum has been corrected here as source baseline; new profile summaries are generated directly from per-frame logs. |

## Limits / handoff

The game has two gameplay maps, not nine unique maps. No PAL work was performed. No physical console test or human subjective playtest was available. Audio was verified as actual nonzero emulator TIA output in video/WAV, but not listened to subjectively. Timing margin has only the emulator sampling described above and should remain an independent review item. The candidate is not release-approved until MAIN and independent VERIFICATION review it.

## GitHub Actions build

The first branch workflow run (`46469218393`, on the initial source commit) failed because its workflow cloned the moving upstream DASM HEAD; that assembler did not resolve the source. The failure was corrected by pinning the proven native DASM 2.20.14.1 binary and checking its SHA-256 (`cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291`). The corrected run **46470706555** completed successfully on commit `a745a2a789be4853e7cd197b97699e9b38f2da75`. Its build log reports 16,384 bytes and the exact candidate SHA-256 `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`; all four banks are 4,096 bytes and match the independent local native build. Actions artifact `wrong-track-ntsc-rom-and-source`, ID `15401614280` (339,745 bytes), was uploaded. The latest game/test commit `ebc354a117ee2e15439b84d5cd7806e59da1152c` passed Actions run `46473748685`. Its job completed successfully, verified the pinned assembler, rebuilt the ROM at exactly 16,384 bytes and reported SHA-256 `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`. The workflow artifact `wrong-track-ntsc-rom-and-source`, ID `15403164033`, is available (2,585,943 bytes). This report-only update follows that verified game/test commit; it does not alter ROM source or bytes.

## Collision regression detail

Natural agent gameplay produced collision kinds 1 (locomotive) and 2 (first wagon). Seven 18,000-frame random-seed runs and eight additional high-level gate/timing profiles are preserved under `tests/collision_search/`; the natural search did not reach kinds 3 or 4. To test every actual collision-loop slot on the exact final ROM, `tests/collision_injection.py` ran four separate Stella frames after controlled RIOT RAM setup, placing the closed crossing in history positions 0, 2, 4 and 6. The emulator returned kinds 1, 2, 3 and 4 respectively, with lives 3→2, cargo→0 and crash flash 24 in every case. This is a directed state-injection test, not evidence of normally steered gameplay naturally producing rear-wagon collisions. Results: `tests/collision_injection_results.json`.
