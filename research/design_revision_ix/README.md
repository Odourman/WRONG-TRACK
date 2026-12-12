# WRONG TRACK! | DESIGN IX | Three lives and freight competition

Order 7653001654, issue 2. HOST_RESEARCH_PASS_WITH_LIMITATIONS / NINE_OBJECT_HOST_WITNESS / NATIVE_BUDGET_PARTIAL / MAIN_DECISION_REQUIRED / NO_PROMOTION.

Recommend testing 3+3 attached and three free first. Retain the single B map, opposite station departures (53 east and 85 west decimal), no progression, no clock or target, identical laws with either control source. The simulation cutoff at 480 edges is censoring only. No fallback authorized. All prior candidates and verification remain separate.

## Rule proposal

Both start with three lives at zero. One point per attached wagon unloaded automatically, all at once. Pending is cargo awaiting safe coupling, pays nothing. Full trains leave goods. Both claiming same site get neither. New train contact affects each train independently from its pre-hit load. Lose one attached wagon or, if already empty, explode, lose one point and one life, clear pending freight. No debit for lost cargo. Removing the last wagon alone never costs a life. Re-arm only after geometric separation. Gates 66/72 use common 10 open, 3 warning, 3 closed cycle, cancel unsafe closure on occupied or committed entry, penalize only entering train at phase 12. Held occupancy after penalized entry is not another entry. Simultaneous gate and train on same phase charge once per seat. Distinct episodes in one edge are charged independently. Damage suppresses that train's service for this edge.

Process simultaneous hits before end. Last life before phase 16 ends immediately without future delivery. At arrival, include any simultaneous undamaged delivery before final comparison. Highest signed total wins even if eliminated, ties blink both. Winner blinks alone otherwise. Brief visible explosion and sound at crash point using existing pause concept, freeze both equally during effect, then resume active train while returning train waits. No immunity. No automatic rematch. SELECT rising edge discards current state even at result, retains mode and advances seed. Input debounce, sound, blink cadence and graphics are specifications, not emulated. First mode choice can retain VII's cold FIRE selection.

Release at own start and heading only if the opposite body including pending projection misses the departure lane (station plus next two nodes) and its head cannot reach that lane within two moves. Both absent can restart together. Exhaustive graph peeling with maximum length leaves no blocking cycle, at most eight consecutive blocked decisions for a continuously advancing non-reversing opponent. 1396 accepted directed fixed-load tests checked both initial edges against other train envelope. Longest measured wait seven blocked decisions. Dynamic coupling, future human inputs and native subphase behavior need further verification.

## Evidence and decisions

624 runs, 161392 edges, 23763 placements including initial, zero observed shortages. 24 seeds each group, both assignments. Self-play with identical policies repeats the same trajectory, so 48 rows in such groups are 24 distinct seed trials, not independent samples. summary columns are cap, free, debit, snapped, policy, W/L/draw/censored for indexed seat, wins after own elimination, maximum blocked decisions, runs with nine distinct nodes, detected loops. Other seat adaptive except full vs full and idle vs idle. These are scripted route heuristics, not human or native AI. See raw.jsonl for seat k, seed, score v, life l, winner w (-1 tie, null unfinished), gate entries gh, and multi additional contacts.

Default neutral vs active 0/40/1/7, camp 0/47/0/1, ram 0/33/0/15. Neutral vs neutral loops for every tested seed, e.g. seed 1 edges 34 and 178 same functional state, no damage or scoring. Straight selection depends only on geometry, so repeating the 144-edge cycle is an actual nontermination witness. Time cutoff is not a draw. Negative winner example camp seed 20 k1, -2 beats -3. Zero also wins against a negative. No finite-match or anti-passivity guarantee.

Sacrifice policy seeks danger when leading empty on last life. Debit 1 gives 15/20/7/6, including ten eliminated wins, not ten proven intentional wins. Matched seat 0 seed 22 changes 11–15 loss into 1–0 win at a gate from 2–0, seed 2 changes 25–28 loss into 25–24 win on train contact. Debit 2 gives 15/25/3/5 with two eliminated wins. Same penalty on both empty trains preserves the margin. A solo explosion wins for any lead greater than debit. Increasing it cannot solve the conflict. Keep -1 unless MAIN changes priorities. No survivor tiebreak, forced timeout or new mechanic.

Unbounded duration and delivery count have no specified numeric limit. Host uses exact integers within sampled range. Proposed biased two-byte score per train stores score+3, exact -3..65532 for debit 1. Debit 2 needs bias 6 (-6..65529). No wrap, saturation, time limit or artificial score victory is approved. A guaranteed bound or explicit overflow policy remains a design blocker. Do not silently clamp. HUD needs signed five-digit magnitude, lives, separate blink control. MAIN must accept the strategic consequences and resolve score capacity before production.

## Randomness and checks

Reuse VIII nonzero B8, jump seven per draw. Human start timing supplies 1..255, deterministic in tests. SELECT adds one jump before three draws, extending immediate reset period from 85 to 255. Each draw uses multiply-high rank over remaining legal sites, bounded scan of 16, at most 48 site inspections for three draws plus legality work, no retries. Exclude both current trains and pending history, other loose cargo, stations and gates. Opening excludes 51/54/84/87. Subsequent choices precede the next steering decision. Existing goods may be driven over by full trains. 162 distinct opening triples among 220 possible, site frequency 60..67, nearest 106/118/31. Single-draw TV at most 1.207% for uniform full state and fixed eligible set, not a bound for correlated triples or dynamic fairness. No new fairness optimizer. 31592 rotated seat and 31592 mode step comparisons agree using mirrored draws and same policies. See audit for fixtures. Simulation uses VII host silhouette approximation, not binary contact tables.

Negative control in negative/ grouped all contacts per edge. 19 runs had extra episodes. This suppresses legitimate hits and lets later arrivals resolve after an earlier terminal event. Rejected. To repeat copy the package to scratch, replace game.js there with negative/game.js, run node run.js and python3 stats.py (first 14 lines for original summary).

## Reproduce

Node 24.24.0 and Python 3, no dependencies. Run sh reproduce.sh in a clean extracted copy. Inputs and SHA in inputs.txt, full hardware discussion in TECHNICAL.md. Script rewrites generated files. No native build. No release, no promotion, no change to point 1, nine ratings or independent orders.

GitHub archive extraction: base64 -d WRONG_TRACK_DESIGN_IX.zip.b64 > IX.zip && unzip IX.zip && cd ix && sh reproduce.sh

[Drive ZIP](https://drive.google.com/file/d/1xleWe1-TEqBaCTe8Zp2Rm2EtNLfm7kuy/view?usp=drivesdk) SHA256 1f4cf71acc6dc5d6337ecb3abc182382b72cd70c14c431295817b5667b8ba816
