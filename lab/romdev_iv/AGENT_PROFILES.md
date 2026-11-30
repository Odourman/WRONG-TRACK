# Matched-seed gameplay agents

Every profile below ran 20,000 frames against final ROM SHA-256 `cac53b81a35bbd0e8a64e09f9d481aa9ca640e4c6641ca012ae033307317c1d3`, seed 20261130. Inputs are frame-latched joystick actions. Each had 19,900 active frames except profiles with resets/Game Overs. Score is session/high score at end of run. Raw CSV.gz and JSON per frame are in `final_agents_v2/`.

| Profile | Policy distinction | Deliveries (safe/risk) | 3-wagon risk deliveries | Lives lost | Game overs | Score |
|---|---|---:|---:|---:|---:|---:|
| Novice | inconsistent switch timing/load choices | 41 (34/7) | 7 | 12 | 5 | 320 |
| Cautious | safe station, one wagon | 77 (77/0) | 0 | 0 | 0 | 770 |
| Aggressive | always risk station, full cargo | 48 (0/48) | 48 | 16 | 7 | 720 |
| Expert | two out of each three risk attempts while at least two lives | 74 (72/2) | 2 | 2 | 0 | 960 |
| Strategic | one out of each four risk attempts; uses 3-wagon bonus | 76 (70/6) | 4 | 2 | 0 | 1,220 |
| Random | seeded random route/load/timing | 32 (22/10) | 10 | 11 | 5 | 810 |
| Adversarial | oscillating choices, overload, deliberately late turns | 47 (24/23) | 23 | 13 | 6 | 520 |

These are deterministic engineering profiles, not human player statistics. Strategic vs cautious is a single matched-seed comparison. It shows a substantial earned risk bonus, with two lost lives. Aggressive all-risk play survives but repeatedly restarts; cautious play reaches level 9 without losing a life. Balance changes were not justified by this sample.
