# WRONG TRACK! – BALANCE VERIFICATION I
## Final independent balance review to MAIN — 2026-12-06

**Disposition: TECHNICAL_VERIFICATION_PASS / BALANCE_PASS_WITH_LIMITATIONS / PRODUCT_BALANCE_APPROVAL_WITHHELD.** Prefer Balanced F2 as the next balance candidate, not an unconditional final release. Railway A1 remains frozen fallback. No ROM, production source, release branch or tag was modified by verification. No authorization for implementation is inferred.

### 1. Scope and provenance
Mandate: independent comparison of actual play, learning, fairness, challenge and technical stability, with reproducible recommendations. The complete attached work order referred to by the user was not present in the conversation or accessible project files; the explicit current user mandate and recoverable prior work-order summary were used. Therefore exact compliance with every original subsection cannot be attested. The 16-profile/600,000-frame target was implemented. Test design, profile weights, seeds, sample rate and proposed curves are verifier decisions, not MAIN-approved design changes.

- Repository: https://github.com/Odourman/WRONG-TRACK
- Frozen A1 reference commit: `5d5132410111370dde3bed0fff9447c9cd703628` (identified in lab handoff).
- F2 lab source/evidence commit: `46fa92d087624e540f3d9fa666293f6935cbbc06`.
- Verification-only branch: `verification/balance-i-20261206`.
- Probe commit: `e2dffb9be20369c94897c6a8e0cb71f3e48938ae`; workflow commit `7f37844f6fe2ec1f9673094c345185310558d966`; run https://github.com/Odourman/WRONG-TRACK/actions/runs/47653632397.
- Source lab report https://docs.google.com/document/d/1L5Lyz0AfjUnrMES1lhqbrPQBSG7gzcSV/edit; historical CI run 47638654441, 12/12 success. Downloaded evidence ZIP SHA-256 `04aae5a8c0b44c0f749d1e7ed38cf7cb0549fb28c0ff102a6a09faeb49e2c0d4`, internal 89-file manifest checked. Historical results separately audited, not counted as new tests.
- A1 binary https://drive.google.com/open?id=155zZ8c8mlIKemXxRh3jhN7BgYONqbx-O, SHA-256 `e51893e0d5fb920ac61fdbb8e6d038d89eadafcdab60ce6f31aaa1836457fac6`.
- F2 binary https://drive.google.com/open?id=1NCnwFVzgOhp7xJfM21Kg9YdEUEvNXKpN, SHA-256 `910b41c80f3d4b25973104e007ae7b9ef44bd27fd43daa3a6a2b96223ebb05ac`.
Both 16384 bytes NTSC F6; 328 bytes differ (82 per bank); native DASM rebuilt both exact from isolated lab sources. Final rehash unchanged.

### 2. Toolchain qualification
Shared archive https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F SHA-256 `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`. X11 helper https://drive.google.com/file/d/1gRmPef2MdPmMY-9YrJYJRSOFPG-vaeNC/view SHA-256 `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`. Original bootstrap executed using approved X11 wrapper, manifest verified, actual SMOKE_PASS. DASM 2.20.14.1, Stella 6.7.1, Gopher2600 v0.55.0. Smoke's synthetic test ROM frames excluded from gameplay results. CI instrumented Gopher v0.55.0 source pinned at `184aea439dee407b67d3889501259b09d1a2731f`, independently built on Actions; CI uses repository DASM, local shared DASM additionally proves identity. See smoke.log and build logs.

### 3. New Gopher2600 campaign
32 jobs success; 16 policies per ROM, 18,750 active frames each. All 32 archives downloaded, ZIP CRC checked, ROM binary and controller input SHA-256 independently recomputed; raw compressed per-frame CSVs parsed to count exactly 600,000 active frames, verify 262 scanlines and max scores and level sets. Probe reused known project invariants, extended with pixel-only controller. All reported invariant error counters zero, boundary timing passed. Pixel coverage sampled (every 60 frames when renderer attached), not exhaustive; 452,416 pixel checks across 3,127 sampled frames, 21,481,075 HUD checks. SP minimum $FB, blanking 21, overscan 4. All nine levels reached in both. Full raw artifacts retained in CI/; new_ci_summary.csv and new_ci_raw_audit.csv.

|Metric|A1|F2|
|---|---:|---:|
|Active frames|300000|300000|
|Crashes|265|119|
|Game overs|82|37|
|Deliveries|793|943|
|Risk deliveries|330|367|
|Pixel checks|225800|226616|
|HUD checks|10814930|10666145|

|Policy|A1 score/crashes|F2 score/crashes|
|---|---:|---:|
|adversarial|120/53|240/40|
|aggressive|720/23|1560/12|
|balance-blue|610/23|4230/0|
|balance-expert|4670/0|5110/0|
|cautious|730/0|730/0|
|directed|750/20|1120/13|
|expert|920/2|1600/2|
|longplay|730/0|730/0|
|novice|320/15|320/15|
|random|250/24|730/21|
|strategic|300/17|1050/5|
|stress|880/19|1480/11|
|visual-blue|610/23|4230/0|
|visual-delay|610/23|4230/0|
|visual-safe|730/0|730/0|
|visual-yellow|610/23|5110/0|

Visual policies choose joystick commands from rendered TIA color signals and approximate spatial train detection, not gameplay RAM; observer still reads RAM for invariant auditing. Visual policies are deterministic heuristic controllers, calibrated to this board/palette, not independent human proxies. They genuinely generate inputs and reach levels; visual-blue/visual-delay outcomes are identical to the privileged blue policy here, so not independent statistical samples. A1 visual-blue lost 23 lives; F2 zero. F2 visual-yellow 5110 and no collision. Missing visual frames are mostly title/game-over, not a fully validated detection confusion matrix. No exhaustive visual perception or reaction-time model.

### 4. Independent restricted 6502 logic campaign
320 runs: both exact ROMs x 16 custom policies x 10 seeds x 36,000 ticks = 11,520,000 executed Update ticks (not full Atari emulator frames; no raster/cycle-accurate bus). Core and HUD oracle adapted from existing lab harness; fresh policy controller/seed design. Results `new_logic_campaign_full.csv`, `logic_summary.csv`, code `logic_profiles.c`, launcher `run_logic.py`. Compile `cc -O2 logic_profiles.c -o logic_profiles`; run `python3 run_logic.py /path/to/roms ./logic_profiles output.csv` with original filenames. Includes late input, inverted signal, random, safe, risk, oracle and error injection. Deterministic profiles repeat across seeds; no statistical population inference.

|Metric|A1|F2|
|---|---:|---:|
|All crashes|5135|1743|
|Gate crashes|3848|455|
|Outer-track crashes|1287|1288|
|Game overs|1644|557|
|Unknown crash class|0|0|

Gate crashes -88.2%; outer crashes unchanged. Median high score from blue-signal policy 610 -> 7750; fully informed oracle 9070 -> 9180 (1.2%); delayed imperfect blue 620 -> 7135; 10% signal-error profile 745 -> 3685, median crashes 32.5 -> 6; inverse signal 1380 -> 240, median crashes 14 -> 22; novice 350 -> 385. Perfect-signal F2 profiles frequently reach level 9 without loss. Safe profile 1390, no crashes in both, reaches level 9 before first GO in all repeated seeds. No high-score cap reached in this 36k-tick campaign; prior lab documents cap. Do not equate aggregate gate reduction with an isolated causal estimate: timing and predictive signal changed together.

### 5. Difficulty progression and fairness
Open ticks per 128-tick gate cycle (level 1–9): A1 112,104,96,88,80,80,80,80,80; F2 128,120,116,112,104,100,92,84,76. F2 removes level-1 closure; gradually adds closure; level 9 closed 52 ticks vs 48 in A1. Speed unchanged, 8 ticks per cell; 60 FPS nominal. F2 is easier early but slightly harder by physical gate duty cycle late. A1 signal shows current gate phase; F2 predicts arrival during risk approach, blue if predicted arrival+31 < limit, yellow if arrival+23 < limit <= arrival+31, red otherwise; level 1 gate always open. Outside approach F2 displays actual clock phase, not prediction. Warning 32 vs 16 ticks, and forecast lookahead is not identical to reaction window. At final branch cell 8 ticks (133 ms); prearm possible. Approach begins roughly 24–32 ticks before fork, depending on board. Code uses `(Clock + (0x5E-Dest)*8 - Phase)&127`; do not interpret colors as a continuously shrinking countdown.

F2 is not merely easier: a player acting on visible blue is much less punished; an oracle already succeeds in A1. However there is also a genuine large reduction in gate difficulty, and these two changes were not independently isolated. F2's signal can be overconservative across cycle wrap, and meaning changes outside approach. The natural gate route collides with locomotive at Hist=$8A and first wagon 16 ticks later, then delivery at $8E clears cargo before collision checks; second/third wagons do not naturally traverse gate as physical collision targets before unloading. Therefore avoid claiming complete physical wagon collision coverage. Prior limitation remains.

### 6. Enjoyment, readability, exploits
Observed sampled Stella and Gopher frames show identifiable yellow train, gray railway, HUD and colored segments; rail patterns dense, risk/benefit not self-explanatory, danger state communicated by color alone (no redundant indicator) and F2 forecast meaning context-dependent. Strongest learning gap is selecting correct switches, not gate prediction. New novice profile identical on emulator, near unchanged on logic. No human playtest, so actual enjoyment, readability for first-time humans, and accessibility remain unverified. Graphics and music not changed by this verifier. Audio stream extracted from actual TIA register-derived output, not synthetic soundtrack; raw 9,876,920 samples each, identical SHA `88534faf0706a32ec560d13e460fae8bda107f39ba8a5f6a1b6b7739a314be95` for paired safe longplays. Existing capture's unsigned amplitude range 0–72 gives strong DC offset if interpreted as ordinary centered u8 PCM; audio track is not proof of faithful perceptual playback. No subjective listening claim.

Main balance issue: three deliveries advance level regardless of risk or cargo count; safe route (single wagon) reaches L9 in 6208 ticks (~103.5 s), same speed, no crashes, then deterministic repetition. Both safe longplays show 73 deliveries/730 score, 16 L9 resets, no risk or collisions. High scores are rewarded by risk (safe 10/40/90 versus risk 20/60/120 for 1/2/3 cargo), so safe loop is not optimal score/time; still allows low-skill progression and eventually repeated scoring. Prior cap 9999 and repeated L9 leave little escalation. Good mastery should not require unavoidable deaths, but decisions must remain meaningful. No evidence that maximal difficulty or easiest candidate maximizes fun.

### 7. New videos
A1-new-gopher-longplay.mp4 and F2-new-gopher-longplay.mp4: each 313.9667 s, 18,838 recorded frames, H.264 480x672 60 fps, AAC audio. SHA A1 `a04f1d774c38fce7153397b3ce712d38e7dd45e19f383a7c25d6cc12d5d06c42`, F2 `4ec7e2d2680cfb1dc7dc98cae3c4ab12ba4cd3d3e9d112c083609dc241b605d9`. Both use cautious/safe route deliberately to demonstrate progression bypass, not a representative risk-rich showreel. Paired local Stella clips 25s each, 1500 captured video frames, no audio, same wall-clock timed input; not exact frame-synchronized emulation, no active count attributed. Contact sheets and raw CI archives provided. No physical hardware test.

### 8. Recommendations to MAIN (not implemented)
P0 preserve both frozen ROMs, prefer F2 for controlled next phase. Do not revert to misleading A1 current-phase-only signal or artificially introduce unavoidable failure. Keep F2 level 1 open for learning. P1 independently vary two factors: A1 timing + A1 signal (control); A1 timing + F2 prediction; F2 timing + A1 signal; F2 timing + F2 prediction (control). Use same fixed seed/input corpus and separately evaluate adaptive strategies. Add a fifth experimental curve only if desired: open ticks 128,112,104,100,96,92,88,80,72, prediction retained. This numeric proposal is a test point, not verified or optimal. Evaluate individual L1–9 risk acceptance, gate/outer collision class, score/minute, voluntary risk, first loss and time to level 9. Avoid tightening openings if the effect is merely increasing waiting or forcing safe route.
P1 readability: establish a redundant signal shape/pattern plus distinct warning tone, located at risk approach and stable until switch choice; test color-independent image interpretation. Clarify next junction and how input commits; teach safe first run, then first risk choice. Guidance should not rely on manual alone. Compare errors before/after. Maintain 262 scanlines and timer budgets; any implementation requires MAIN authorization.
P1 progression: run an isolated variant with level advancement based on cumulative deliveries weighted by cargo/risk (e.g. safe cargo 1 =1 credit, safe cargo 2/3 =2/3 credits, risk cargo 1/2/3 =2/3/4, threshold 4–6), or optional skill objective at upper levels. Test safe progression still possible without requiring blind risk; compare score/time. Do not introduce mandatory dangerous route without an adequately reliable signal. Avoid changing score cap blindly; test an extended challenge/bonus loop if MAIN approves.
P1 human blinded, counterbalanced playtest (A/B order randomized, 6 novice + 6 arcade-experienced minimum exploratory sample, 2 x 5–10 minutes per player). Record first successful switch, first delivery, first three-wagon delivery, first loss reason, time to L3/9, color meanings without manual, perceived fairness/challenge/fun (1–7), optional replay and reason. Distinguish understanding from reflex. Pre-register target: no false-safe signals at reachable choice points, no novice regression, at least 75% novices correctly explain risk signals after short exposure, clear score/time advantage for informed risk without safe-loop dominance. Suggested acceptance gates are verifier proposals, not validated human outcomes. Design literature on avoiding color-only cues: https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ and Xbox Accessibility Guideline 103 (additional channels for visual/audio cues).

### 9. Reproducibility and archive
Verification branch contains instrumented Go probe and Actions workflow. New raw compressed traces, per-job JSON, native builds, symbols, input streams, TIA samples, videos, local logic harness/results, smoke and local build logs permanently packaged on Drive. SHA256SUMS.txt covers archive contents other than itself. CI source and results report published to verification branch; large binary evidence referenced by durable Drive archive rather than duplicated in Git history. Prior artifacts and links separate. Main production unchanged. Project archive folder https://drive.google.com/drive/folders/1-CKOCG8Rr_tziNHkWEVRjhxeKAuK3fWC.

### 10. Decision
Technical PASS within tested scope for both. F2 better action-information relationship and gentler early ramp, with evidence of a remaining novice barrier and overly predictable mastered path. BALANCE_PASS_WITH_LIMITATIONS, not unconditional product approval or proof of human enjoyment. No later implementation authorized. Work order attachment unavailable, physical hardware and human testing unavailable, sampled pixel coverage not exhaustive, agents not population, full physical wagon gate collision coverage not established, safe longplays only, audio capture caveat. MAIN should authorize a narrowly scoped factorial balance/usability lab and human test or explicitly accept limitations before product approval.


Permanent archive: https://drive.google.com/file/d/1WonwyfaEIbQ_2pD6qN9cIyP2IVDTvYhz/view
ZIP SHA-256 (verified against Drive metadata): `3a0a9324d6e00559251f1ebf03990b93298d3805b6429e09c877a1a0869ce03c`.
