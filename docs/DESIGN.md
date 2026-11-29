# Design snapshot

## Core loop

The locomotive remains in one of four route bands. Junctions arrive automatically on a frame countdown. Up/Down changes the selected branch; Fire arms the branch for the next junction. At a junction, the route is resolved once, then compared with the freight and hazard lanes. The target freight lane and hazard lane are visible before the next junction. The next target pattern comes from a small deterministic 8-bit LFSR.

Correct freight adds five points. Four deliveries increase the round; every fourth round awards a life up to five. A wrong route into the hazard loses one life. Junction intervals shorten with the round and bottom out at 32 frames. The game has title, play, and game-over states, with Fire starting/restarting. The outcomes and progression are implemented; title/game-over text and numerical score/lives presentation are omitted from the current simple raster kernel.

## Display and sound

The kernel draws 192 scanlines. PF1/PF2 create four paired rail lines. P0 is a two-copy locomotive; P1 marks freight; the ball marks the hazard. Four precomputed 192-byte raster tables per object avoid per-line lane calculations. A short TIA tone signals route input, pickup, and collision.

The NTSC and PAL products share gameplay code. Their VBlank counts differ; gameplay currently advances once per rendered frame, so perceived speed differs between 60 Hz and 50 Hz. This is a known balancing limitation.

## Memory and cartridge

Gameplay state occupies `$80-$96` in RIOT RAM. The hardware stack grows down from `$FF`; routines are shallow and use no pushed data in normal flow. The 16 KiB image contains four identical 4 KiB banks and F6 reset vectors at the end of every bank. No hotspot writes or cartridge RAM are used.

## Main compromise

The board presents route choices as fixed track lanes and periodic junction decisions. It uses a compact logical route model instead of freely moving cars or a long train with per-car route history. This keeps the decision, pickup, hazard, score, life, and progression loop within the standard 128-byte RAM/TIA limits. Human playtesting may still show that this route model needs a different pace or clearer instructions.
