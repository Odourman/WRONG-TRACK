# TIMING CLOSURE INDEPENDENT VERIFICATION III

Disposition: PARTIAL_INDEPENDENT_VERIFICATION / SAMPLED_RASTER_PASS / P1_PARTIAL / P2_NOT_QUALIFIED / NO_PROMOTION.

Authority: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7672025866
Frozen candidate commit 22959e951916ddb3125d7adf2d702229922a62b0; NTSC F6 16384 bytes; SHA256 8b1a3211a8942be5136190fa13d2eae4c2c16189433114ab81c4f83237aeabcb. No product modifications.

## Fresh independent findings

* Recovered and verified development CORE 200/200, RAW 48/48, PRESENTATION 118/118 manifest entries. Official shared V1 toolchain, shared X11 helper, fresh actual SMOKE_PASS, exit 0. Native DASM builds byte-identical to both frozen binaries.
* 39 archived replay scripts executed anew: 31,578/31,578 raster262, 31,574/31,574 guards, sampled stack marker max6/10, minimum sampled INTIM1. Separate 300-frame replay: parent 299x262 + 1x263 at FR275; candidate 300x262. Same downstream ContactDone: parent SL257 CL67, candidate SL256 CL130, 55 CPU-cycle saving; WaitOver A0 vs A1. 312 19-run observations and 6,712 full-nine active samples in injected-history campaign. No natural full-nine reachability or universal WCET proof.
* Independent table oracle: 2,625 geometry, 4,080 rank, 524,288 mask checks, zero mismatches. LFSR period255, 162/220 unordered cold-start sets under archived pool model, not uniform.
* 27,495 contact observations; 54,984/54,984 score/life assertions matched after six deliberate external POKE exclusions (documented); 1,601 seed/replacement checks, zero discrepancies. No duplicate goods or overflow in observed samples. 73 positive delivery, 18 fatal debit and 18 loaded loss observations; repeated prefixes/frozen tails not independent events. 4,034 terminal freeze checks passed. HUD8/8; injected tie and score saturation exercised.
* Eight fresh Stella controller-event captures, 16,000 texture observations. Three natural terminal matches: solo 0:4 lives3:0; duo 6:1 lives0:1; duo 6:3 lives2:0. Five reset before terminal. All eight restored 0:0 lives3:3 after observed SELECT; winner blink and stable final boards observed. Actual TIA PCM capture nonzero and finite; nominal video/audio durations differ, exact synchronization and effect-specific oracle remain open. No synthesized soundtrack.
* Remaining: complete prior-negative catalogue, natural full-nine reachability, universal worst-case timing and full RAM/stack/bank/register liveness, independent RGB/collision parity across all reachable states, all rule boundaries (including blocked respawn, fallback, simultaneous final-life geometry), exact audio sync/effect oracle, hardware verification. Native replay start uses diagnostic injection because Gopher FIRE command rejected event data; Stella sessions use controller events. No unambiguous new ROM defect established. No production promotion.

## Evidence and reproduction

Core ZIP 2,136,801 bytes, SHA256 a6948dbda15f085761e379dea30ec2ccb4ba19efa484c51de13386f09805ebc7, 176 manifest entries, CRC and hashes checked. Includes full report, exclusions, scripts, logs, native build outputs and test results. Reassemble GitHub parts with `cat WRONG_TRACK_TIMING_VERIFICATION_III_CORE.zip.part-* > WRONG_TRACK_TIMING_VERIFICATION_III_CORE.zip`.

Drive CORE: https://drive.google.com/file/d/10GV1uQSlahn-RTRwChvnw4XZ1Qn-jpGI/view

Drive RAW: https://drive.google.com/file/d/1giwL_E2kuM6eOkiKka_BkqkuedP1cl_O/view

RAW ZIP 74,788,942 bytes, SHA256 cb04fe9a54644cc538483136e76b66940ec7a8c8c8738b843931c874aac62937, 16 manifest entries, CRC and hashes checked. Eight videos and actual PCM captures. Raw is stored on Drive and indexed here, not duplicated in Git history. Both Drive metadata sizes and SHA256 values verified after upload.

Main unchanged at 20e431862a82857b10c23519c4190853e09e6c1a. Verification branch contains evidence only. No source, frozen ROM or gameplay rule changes.
