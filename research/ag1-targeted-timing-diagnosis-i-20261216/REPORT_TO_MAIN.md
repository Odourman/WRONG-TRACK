# WRONG TRACK! | AG1 TARGETED TIMING DIAGNOSIS I
ROM DEVELOPMENT -> MAIN IV | 2026-12-16

**CAUSAL_DIAGNOSIS_WITH_LIMITATIONS / TWO_FAILURE_MECHANISMS_CONFIRMED / NO_PRODUCT_REPAIR / NO_PROMOTION.**

Binding order https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7757762810 . Parent frozen negative commit 4e67dc5b3a0d31769312644b95ecb54f12a9ae69. Diagnostic only; no third renderer, no product repair, no modified timers or hardware. User's four-phase mechanics remain binding. Two of four permitted causal ablation hypotheses used; stop with bounded causal results, not global closure.

## Complete evidence
[Drive ZIP](https://drive.google.com/file/d/1YJTYfPGdCoCA0xBlf6LkNS6u4mpazzgR/view), 26429633 B, SHA256 fecfc7caa0c169d58a064e1891db71a7f17ae2d45c56e12fb86efbf15b41d28c. CRC OK, 1019 SHA256 manifest entries. Drive metadata confirms exact size/hash and parent WRONG TRACK project folder. Contains full REPORT_TO_MAIN.md, source_reference, four exact rebuilds, diagnostic-only copy, SMOKE logs including interrupted first attempt, all native run scripts/logs/binary arrays, DATA_SUMMARY.json, FRESH_INTERVALS.json, LEDGERS.json, FAILURES.csv, host scripts and manifest. Full raw payload stored in Drive; GitHub this report and reference/reproduction instructions, not duplicate ZIP.

## D0 and D1
Actual AG1 archive SHA256 f57e9c5ba589bfaa5e9472fedf163b0101a06c96eddbebf5000c0d967f9c4cca, 1047/1047 manifest; FR1 core f7a74e367e3f8045e78e7be7169db2ae65913d298b29127a8b7b9384099dec9d, 763/763; CRC OK both. Approved kit b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b, X11 helper 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37. First smoke timeout; separate fresh smoke exit0 and actual SMOKE_PASS, 2/2 Gopher regressions and Stella input/palette. Four byte-identical actual DASM rebuilds, 16384B each:
- C2 44d80f0a5d39190f93290af74d8d9e03e80001627eb6f9006f899efa26c0125b
- W 78d12f431f79be9e49530bbd570e293b73acc8e8a1c5b530a31fcf7b34739b2e
- M 9e888b49f6f6255c19752b7b9c0929a0837bae6a6e13830603a8cb0acc00b00e
- ABS d09e654a1935cdadeb749de9bf85b85322a19575a58c22667e36ce4144d2672e

Observer A/A aligned at first active edge (indices 18 and 21; startup not aligned): 19 complete active intervals, relative edges/RAM, pixels/audio/bus/epochs all identical. Stock vs observed matched 56/56 selected detailed f26f/f29d/f2af/f2dc checkpoints excluding external frame ordinal. Observer V2 from exact prior archive.

| ROM | Original normal/total | Modified normal/total |
|---|---:|---:|
| C2 |76/76|75/76|
| W |76/76|75/76|
| M |73/76|144/152|
| ABS |73/76|144/152|

40 fresh core runs, 736/760 normal. 20/20 archived run interval sequences reproduced (363/380 normal, all 17 anomalies). Modified 438/456, original 298/304. All 17 phases sampled at 3+3 attached in all four ROMs. Count11/13/15 coherent open/closed state controls 342/342 normal. Worst_duo all normal including B hold/retry. All scripts inject RAM/CPU at f26f after timer37, even natural0/1 (names refer to prior gameplay histories). Original = unchanged injection script, NOT new controller-only natural reachability. Pair actual injection/consumer epochs, not raw callback ordinal. First falling-edge RAM may predate injection. C2/W identical route6 conditional failure; no basis to reopen closed C2 findings or call W-specific product defect.

## D2 physical deadline
All 17 archived anomalies #44 +66cc and #37 +52269cc relative falling VSYNC. First WSYNC after #37 is first of Frame's three WSYNCs; recorded falling clock14. Latest legal first WSYNC +59265cc, or 2332 CPU cycles from #37. Formula floor((first_WSYNC_offset+fall_clock)/228)+3 predicts measured lines: 760/760 fresh core, 380/380 archive, 342/342 count and 114/114 ablation intervals. At f26f INTIM36 rem64; zero starts2304c, underflow2368c. Physical deadline 36c earlier than underflow; no visible extension in matched anomalies. Flag clear is not enough.

## D2 measured phase0 ledger
Actual cumulative CPU cycles from f26f (same timer epoch), converted from debugger TV beam. Both M/ABS identical for each side; B +1 from Gate return onward. All selected phase0 failure paths skip ReleaseBank; no Goods/CanAttach/RuleBank call in phase0 here.

| Epoch | route6 C2/W | route6 M/ABS A | natural1 or natural0 second C2/W | corresponding M/ABS A |
|---|---:|---:|---:|---:|
| f28e Commit call |37|37|37|37|
| f291 Commit return |1103|1103|746|746|
| f29a Gate call |1111|1111|754|754|
| fd00 Gate entry |1117|1117|760|760|
| fd1c W / fd18 M guard |1140|1140|783|783|
| f29d Gate return |1370|1403|1013|1046|
| f2a0 Coord return |1991|2024|1658|1691|
| f2a3 Contact return |2297|2330|2224|2257|
| f2a6 UpdateEvents return |2349|2382|2276|2309|
| f2af NoSettle |2357|2390|2284|2317|
| f2dc NoEarly |2372|2399|2299|2332|
| first WSYNC bus |2391|2418|2323|2351|
| cycles beyond deadline |59|86|-9|19|

Route6 Commit1066c, Gate259/292/293c, Coord621c, Contact306c, UE52c. Natural1/second natural0 Commit709c, Gate259/292/293c, Coord645c, Contact566c, UE52c. First causal delta guard: original clear closed bit8c; new side-mask setup11/12c, 10 node checks EOR Tmp3 +3c each: +33/34c. BPL B path +1c. LengthSum FD7B->F7B0 no crossing legal index0..15. Actual route6 nodes decimal138,122,106,90,137,0,16,32,48,1; none gate nodes. C2/W modified route6 already fails263 lines; M/ABS264. W NoSettle INTIM0 remaining11 flag false then underflow at NoEarly; M/ABS already underflow at NoSettle. Tail -6c, first WSYNC +27/28c. Natural1/second natural0 no sampled underflow; late guard delays zero handling, physical WSYNC +28/29c (19/20c late),263 lines. Causality measured shared code cost plus guard ablation, not inferred from equal schedule counts.

## D2 phase16 poll anomaly
Natural0 first interval no Commit/Gate. W and M match through f2a6; Coord/Contact/UE769/515/78c. Goods path900c W vs898c M. CanAttach bank3 FD2D t1710; W FD3F t1721 vs M FD41 t1719: -2c, open gate prefix STA/LDA/AND/BEQ vs STA/BIT/BVC. CGCountLUT FE45->F2EA no crossing legal index0..15. W NoSettle2296 INTIM1 rem8, M2294 INTIM1 rem10. LDA INTIM samples0 W vs1 M. At f2dc NoEarly W2311 A0 INTIM0 rem57, M2309 A1 INTIM0 rem59; flags false. Stale accumulator causes redundant WaitOver read. W first WSYNC2330, M/ABS2333, 1c late.

## Two controlled diagnostic ablations
1. At first f2dc, force only A0 in M/ABS while actual INTIM0; eliminates first natural0 anomaly in both (17/19->18/19), later guard anomaly stays. Force A1 in W with actual INTIM0; induces first anomaly (19/19->18/19). No ROM change. Necessary/sufficient stale-A factor under this witness.
2. DIAG-M-WGUARD-NONPLAYABLE: replace bank0 offsets D00..D8E with exact W bytes (107 changed, all other bytes identical), SHA256 c968bca092b6ff8f5706c8233911d0ae103a4282c011ad2bebdf45c7aaf13eb2. Intentionally omits AG1 alternate side/hold semantics, A-only witness, never eligible for promotion. Natural1 19/19; natural0 18/19 (poll anomaly remains); route6 18/19 and remaining263 instead of264. Confirms guard factor for phase0 and independence of phase16 poll. No further ablation or product code added.

## D3 minimum proposed repair, NOT IMPLEMENTED
A. RIOT timer-tail (#21+#24): direct expired/zero to OverExpired; low positive timer directly to existing WaitOver re-read instead of rechecking stale A at NoEarly. Retain original thresholds/reloads/MarkBank and other callers/frozen path. Source-count estimate 7c zero, 2c stale-A case, 7c expired saved. Verify placement/page crossings and prescaler/beam sweep. Does not alone close inherited route6.
B. Guard quick rejection (#24): exact 256-value predicate (node & $F5)==$40 identifies union {64,66,72,74}. Nonunion may skip normalization/comparisons; union reload exact node and original side-specific test. Preserve all history/pending checks, order, hold/retry and phase semantics. Common after-load path7c vs11c; up to40c on measured 10-node clear path. Union path more costly; must test worst near-gate states. Approx +32 bytes four sites; bank0 liveness/placement not proven, no permanent RAM.
C. If B insufficient, bank1 Coord full3 specialization (#14+#24, not visible kernel): dispatch once per nonwaiting owner, call same ZCar0/1 with same inputs/stores, retain partial-load path and continuation. Existing presence checks+JMP12c/car x3=36c per owner, conservative12c extra dispatch/relocation, projected24c/owner,48c at3+3. Estimated 2 ~45B blocks; bank1 fragmented gaps require placement/access/branch proof. 40+48=88c is only 1c theoretical margin over87c miss before tail; nonlinear polling/rare union cost invalidate global guarantee. No measured repair. Avoid #4,#27-30; no flicker/special hardware/global renderer/AI/cargo changes. Separate MAIN repair mandate required. A then B then C only as needed; exact controls, union/side/occupancy/reservation/hold, all phases/prescaler offsets, real natural reachability, independent qualification.

## Reproduction
Restore exact prior AG1 archive to old/, FR1 evidence to fr1/, official kit to kit/ (kit/kit/bin), new ZIP to new/ in same parent. Verify original hashes/CRC/manifests, fresh official X11 helper smoke and preserve smoke-fresh.log/exit. Run python controls.py, count_matrix.py, extended.py, ablation.py, guard_ablation.py, recount.py, diagnosis_analysis.py from new/. Scripts contain exact debugger commands and native tool invocation, outputs under runs/. FRESH_INTERVALS, LEDGERS, DATA_SUMMARY, FAILURES derived from actual records. 18 extended ledger runs (shorter by design), 2 additional CanAttach observation runs. No exhaustive prescaler, all branch/pending/reset coverage, global WCET or controller-only natural reachability; no physical console. No repaired product, no video, no release. WT-AG1-TIMING-001 open; WT-W-TIMING-CONTROL-001 reproduced conditionally also in C2. MAIN decides repair.